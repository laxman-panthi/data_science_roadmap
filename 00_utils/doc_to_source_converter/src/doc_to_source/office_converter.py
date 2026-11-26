"""Convert .docx and .pptx office documents into clean plain-text (.txt) or Markdown."""

from __future__ import annotations

from pathlib import Path
from typing import List, Literal, Optional

from docx import Document as DocxDocument
from pptx import Presentation

from .formatter import ConversionResult

TextFormat = Literal["txt", "md"]


def _format_table_lines(rows: List[List[str]]) -> List[str]:
    if not rows:
        return []
    return [" | ".join(cell.replace("\n", " ").strip() for cell in row) for row in rows]


def convert_docx_to_text(
    docx_path: Path,
    output_path: Optional[Path] = None,
    fmt: TextFormat = "txt",
) -> ConversionResult:
    """Extracts paragraphs and tables from a .docx file into .txt or .md."""
    docx_path = Path(docx_path)
    if not docx_path.exists():
        raise FileNotFoundError(f"Word document not found: {docx_path}")

    resolved_output = Path(output_path) if output_path else docx_path.with_suffix(f".{fmt}")
    doc = DocxDocument(str(docx_path))

    blocks: List[str] = []
    for para in doc.paragraphs:
        txt = para.text.strip()
        if not txt:
            continue
        style_name = (para.style.name or "").lower() if para.style else ""
        if fmt == "md" and "heading" in style_name:
            level = 2 if "1" in style_name else 3
            blocks.append(f"{'#' * level} {txt}")
        else:
            blocks.append(txt)

    for tbl in doc.tables:
        table_rows = [[cell.text for cell in row.cells] for row in tbl.rows]
        lines = _format_table_lines(table_rows)
        if lines:
            blocks.append("\n".join(lines))

    header = (
        f"Source: {docx_path.name}\n" + "=" * 60 + "\n\n"
        if fmt == "txt"
        else f"<!-- Reconstructed from {docx_path.name} using doc-to-source -->\n\n"
    )
    full_text = header + "\n\n".join(blocks).strip() + "\n"
    resolved_output.parent.mkdir(parents=True, exist_ok=True)
    resolved_output.write_text(full_text, encoding="utf-8")

    return ConversionResult(
        source_path=docx_path,
        output_path=resolved_output,
        format=fmt,
        char_count=len(full_text),
        unit_count=len(blocks),
    )


def convert_pptx_to_text(
    pptx_path: Path,
    output_path: Optional[Path] = None,
    fmt: TextFormat = "txt",
) -> ConversionResult:
    """Extracts slide titles, body text, tables, and speaker notes from a .pptx deck."""
    pptx_path = Path(pptx_path)
    if not pptx_path.exists():
        raise FileNotFoundError(f"Presentation not found: {pptx_path}")

    resolved_output = Path(output_path) if output_path else pptx_path.with_suffix(f".{fmt}")
    prs = Presentation(str(pptx_path))

    slide_blocks: List[str] = []
    for idx, slide in enumerate(prs.slides, start=1):
        lines: List[str] = [f"--- Slide {idx} ---" if fmt == "txt" else f"## Slide {idx}"]
        for shape in slide.shapes:
            if shape.has_text_frame:
                for para in shape.text_frame.paragraphs:
                    text = para.text.strip()
                    if text:
                        lines.append(text)
            if shape.has_table:
                tbl_rows = [[cell.text for cell in row.cells] for row in shape.table.rows]
                lines.extend(_format_table_lines(tbl_rows))
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
            notes = slide.notes_slide.notes_text_frame.text.strip()
            if notes:
                lines.append(f"[Speaker Notes] {notes}")
        slide_blocks.append("\n".join(lines))

    header = (
        f"Source: {pptx_path.name}\n" + "=" * 60 + "\n\n"
        if fmt == "txt"
        else f"<!-- Reconstructed from {pptx_path.name} using doc-to-source -->\n\n"
    )
    full_text = header + "\n\n".join(slide_blocks).strip() + "\n"
    resolved_output.parent.mkdir(parents=True, exist_ok=True)
    resolved_output.write_text(full_text, encoding="utf-8")

    return ConversionResult(
        source_path=pptx_path,
        output_path=resolved_output,
        format=fmt,
        char_count=len(full_text),
        unit_count=len(prs.slides),
    )
