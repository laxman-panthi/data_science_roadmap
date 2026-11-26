"""HTML (including Reveal.js slides) to Markdown / Quarto / RMarkdown converter."""

from __future__ import annotations

from pathlib import Path
from typing import List, Optional

import html2text
from bs4 import BeautifulSoup, Tag

from .formatter import ConversionResult, SourceFormat, build_frontmatter, clean_markdown_text


def _strip_noise(soup: BeautifulSoup) -> None:
    for tag in soup.find_all(["script", "style", "noscript", "svg"]):
        tag.decompose()


def _detect_code_language(code_tag: Tag) -> str:
    classes = code_tag.get("class") or []
    for cls in classes:
        low = str(cls).lower().replace("language-", "").replace("sourcecode", "").strip()
        if low in {"r", "python", "sql", "bash", "sh", "json", "yaml"}:
            return low
    text = code_tag.get_text()
    if "<-" in text or "library(" in text or "ggplot(" in text:
        return "r"
    if "def " in text or "import " in text:
        return "python"
    return ""


def _render_element_markdown(el: Tag, fmt: SourceFormat) -> str:
    """Converts common semantic HTML blocks inside a Reveal.js slide to Markdown."""
    chunks: List[str] = []
    for child in el.children:
        if not isinstance(child, Tag):
            txt = str(child).strip()
            if txt:
                chunks.append(txt)
            continue

        name = child.name.lower()
        if name in {"h1", "h2", "h3", "h4"}:
            level = int(name[1])
            heading_text = child.get_text(" ", strip=True)
            if heading_text:
                chunks.append(f"{'#' * level} {heading_text}")
        elif name == "pre":
            code_tag = child.find("code")
            # Avoid injecting newlines between inline syntax-highlight <span> elements
            code_text = (code_tag or child).get_text().strip("\n").rstrip()
            lang = _detect_code_language(code_tag) if code_tag else ""
            if fmt in {"qmd", "rmd"} and lang == "r":
                chunks.append(f"```{{r}}\n{code_text}\n```")
            else:
                chunks.append(f"```{lang}\n{code_text}\n```")
        elif name in {"ul", "ol"}:
            list_lines: List[str] = []
            for idx, li in enumerate(child.find_all("li", recursive=False), start=1):
                prefix = f"{idx}." if name == "ol" else "-"
                item_text = li.get_text(" ", strip=True)
                if item_text:
                    list_lines.append(f"{prefix} {item_text}")
            if list_lines:
                chunks.append("\n".join(list_lines))
        elif name == "blockquote":
            quote_text = child.get_text(" ", strip=True)
            if quote_text:
                chunks.append(f"> {quote_text}")
        elif name == "p":
            para_text = child.get_text(" ", strip=True)
            if para_text:
                chunks.append(para_text)
        else:
            nested = _render_element_markdown(child, fmt=fmt)
            if nested:
                chunks.append(nested)

    return "\n\n".join(c for c in chunks if c)


def convert_html_to_source(
    html_path: Path,
    output_path: Optional[Path] = None,
    fmt: SourceFormat = "qmd",
) -> ConversionResult:
    """Converts an HTML document or Reveal.js presentation into .md, .qmd, or .Rmd."""
    html_path = Path(html_path)
    if not html_path.exists():
        raise FileNotFoundError(f"HTML not found: {html_path}")

    target_ext = ".Rmd" if fmt == "rmd" else f".{fmt}"
    resolved_output = Path(output_path) if output_path else html_path.with_suffix(target_ext)

    raw_html = html_path.read_text(encoding="utf-8", errors="ignore")
    soup = BeautifulSoup(raw_html, "html.parser")
    _strip_noise(soup)

    title_tag = soup.find("title")
    title = title_tag.get_text(" ", strip=True) if title_tag else html_path.stem

    slides_container = soup.select_one("div.reveal div.slides")
    is_revealjs = slides_container is not None

    if is_revealjs and slides_container is not None:
        # Leaf sections avoid duplicating parent vertical-slide wrappers
        leaf_sections = [
            sec for sec in slides_container.find_all("section") if not sec.find("section")
        ]
        rendered_slides: List[str] = []
        for sec in leaf_sections:
            # Skip title slide if it only repeats the top-level document title
            slide_md = _render_element_markdown(sec, fmt=fmt).strip()
            if slide_md:
                rendered_slides.append(slide_md)
        body = clean_markdown_text("\n\n---\n\n".join(rendered_slides))
        unit_count = len(rendered_slides)
    else:
        converter = html2text.HTML2Text()
        converter.body_width = 0
        converter.ignore_images = False
        body = clean_markdown_text(converter.handle(str(soup.body or soup)))
        unit_count = 1

    frontmatter = build_frontmatter(
        title=title,
        source_filename=html_path.name,
        fmt=fmt,
        is_revealjs=is_revealjs,
    )
    full_text = frontmatter + body

    resolved_output.parent.mkdir(parents=True, exist_ok=True)
    resolved_output.write_text(full_text, encoding="utf-8")

    return ConversionResult(
        source_path=html_path,
        output_path=resolved_output,
        format=fmt,
        char_count=len(full_text),
        unit_count=unit_count,
    )
