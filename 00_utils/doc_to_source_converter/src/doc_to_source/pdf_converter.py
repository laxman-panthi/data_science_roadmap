"""Font-aware PDF to Markdown / Quarto / RMarkdown converter backed by PyMuPDF."""

from __future__ import annotations

import statistics
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import fitz  # PyMuPDF

from .formatter import ConversionResult, SourceFormat, build_frontmatter, clean_markdown_text

_MONO_FONT_HINTS = ("courier", "consolas", "mono", "menlo", "inconsolata", "dejavusansmono")


def _detect_body_font_size(doc: fitz.Document) -> float:
    """Estimates the dominant body font size weighted by character count."""
    weights: Counter[float] = Counter()
    for page in doc:
        for block in page.get_text("dict").get("blocks", []):
            for line in block.get("lines", []):
                for span in line.get("spans", []):
                    text = span.get("text", "").strip()
                    if text:
                        weights[round(float(span["size"]), 1)] += len(text)
    if not weights:
        return 11.0
    return weights.most_common(1)[0][0]


def _classify_line(line: Dict[str, Any], body_size: float) -> Tuple[str, str]:
    """Classifies a PyMuPDF line dict into ('heading2'|'heading3'|'code'|'text', content)."""
    spans = [sp for sp in line.get("spans", []) if sp.get("text", "")]
    if not spans:
        return "text", ""

    raw_text = "".join(sp["text"] for sp in spans).replace("\u200b", "").rstrip()
    stripped = raw_text.strip()
    if not stripped:
        return "text", ""

    sizes = [float(sp["size"]) for sp in spans]
    weighted_size = statistics.median(sizes)
    all_bold = all((int(sp.get("flags", 0)) & 16) != 0 for sp in spans if sp["text"].strip())
    all_mono = all(
        any(hint in sp.get("font", "").lower() for hint in _MONO_FONT_HINTS)
        for sp in spans
        if sp["text"].strip()
    )

    if all_mono:
        return "code", raw_text

    if weighted_size >= body_size + 3.0 and len(stripped) <= 120:
        return "heading2", stripped

    if (
        (weighted_size >= body_size + 1.4 or (all_bold and weighted_size >= body_size - 0.2))
        and len(stripped) <= 95
        and not stripped.endswith((".", ",", ";", ":"))
        and not stripped.startswith(("-", "*", "•", "●", "▪", "◦"))
    ):
        return "heading3", stripped

    return "text", stripped


def convert_pdf_to_source(
    pdf_path: Path,
    output_path: Optional[Path] = None,
    fmt: SourceFormat = "md",
) -> ConversionResult:
    """Extracts structured text from a PDF and writes a .md, .qmd, or .Rmd file."""
    pdf_path = Path(pdf_path)
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    target_ext = ".Rmd" if fmt == "rmd" else f".{fmt}"
    resolved_output = Path(output_path) if output_path else pdf_path.with_suffix(target_ext)

    doc = fitz.open(str(pdf_path))
    try:
        body_size = _detect_body_font_size(doc)
        meta_title = (doc.metadata or {}).get("title", "").strip()
        inferred_title: Optional[str] = meta_title or None

        output_blocks: List[str] = []
        code_buffer: List[str] = []
        para_buffer: List[str] = []

        def flush_para() -> None:
            if para_buffer:
                output_blocks.append(" ".join(para_buffer))
                para_buffer.clear()

        def flush_code() -> None:
            if code_buffer:
                output_blocks.append("```\n" + "\n".join(code_buffer) + "\n```")
                code_buffer.clear()

        page_count = len(doc)
        for page in doc:
            for block in page.get_text("dict").get("blocks", []):
                if "lines" not in block:
                    continue
                for line in block["lines"]:
                    kind, content = _classify_line(line, body_size)
                    if not content:
                        continue
                    # Drop isolated page numbers
                    if content.isdigit() and len(content) <= 3:
                        continue

                    if kind == "code":
                        flush_para()
                        code_buffer.append(content)
                    elif kind in ("heading2", "heading3"):
                        flush_code()
                        flush_para()
                        if inferred_title is None:
                            inferred_title = content
                        prefix = "##" if kind == "heading2" else "###"
                        output_blocks.append(f"{prefix} {content}")
                    else:
                        flush_code()
                        if content.startswith(("-", "*", "•", "●", "▪", "◦")) or (
                            len(content) > 2 and content[0].isdigit() and content[1] in (".", ")")
                        ):
                            flush_para()
                            output_blocks.append(content)
                        else:
                            para_buffer.append(content)
                flush_code()
            flush_para()
    finally:
        doc.close()

    title = inferred_title or pdf_path.stem.replace("_", " ")
    body = clean_markdown_text("\n\n".join(output_blocks))
    frontmatter = build_frontmatter(title=title, source_filename=pdf_path.name, fmt=fmt)
    full_text = frontmatter + body

    resolved_output.parent.mkdir(parents=True, exist_ok=True)
    resolved_output.write_text(full_text, encoding="utf-8")

    return ConversionResult(
        source_path=pdf_path,
        output_path=resolved_output,
        format=fmt,
        char_count=len(full_text),
        unit_count=page_count,
    )
