"""Shared formatting, YAML frontmatter, and Markdown normalization utilities."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Literal, Optional

SourceFormat = Literal["md", "qmd", "rmd", "csv", "txt"]

_BULLET_PREFIX_RE = re.compile(r"^[\u2022\u25aa\u25e6\u2023\u2043\u00b7\u25cf\u25cb\*]\s+")
_ZERO_WIDTH_RE = re.compile(r"[\u200b\u200c\u200d\ufeff]")
_LIGATURE_MAP = str.maketrans({
    "\ufb00": "ff",
    "\ufb01": "fi",
    "\ufb02": "fl",
    "\ufb03": "ffi",
    "\ufb04": "ffl",
})


@dataclass(frozen=True)
class ConversionResult:
    """Metadata describing a completed document-to-source conversion."""

    source_path: Path
    output_path: Path
    format: SourceFormat
    char_count: int
    unit_count: int


def normalize_bullet_line(line: str) -> str:
    """Converts common Unicode bullet glyphs into standard Markdown list items."""
    stripped = line.lstrip()
    indent = line[: len(line) - len(stripped)]
    normalized = _BULLET_PREFIX_RE.sub("- ", stripped)
    return f"{indent}{normalized}"


def clean_markdown_text(text: str) -> str:
    """Cleans line endings, ligatures, zero-width spaces, hyphenation, and blank lines."""
    text = text.translate(_LIGATURE_MAP)
    text = _ZERO_WIDTH_RE.sub("", text)
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    # Rejoin words hyphenated across line wraps (letters only, avoiding markdown list hyphens)
    text = re.sub(r"([A-Za-z]{2,})-\n([a-z]{2,})", r"\1\2", text)
    lines = [normalize_bullet_line(line.rstrip()) for line in text.split("\n")]
    cleaned = "\n".join(lines)
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned).strip()
    return cleaned + "\n" if cleaned else ""


def build_frontmatter(
    title: str,
    source_filename: str,
    fmt: SourceFormat,
    is_revealjs: bool = False,
    subtitle: Optional[str] = None,
) -> str:
    """Builds YAML frontmatter for .qmd/.Rmd or a clean Markdown provenance header."""
    safe_title = title.replace('"', '\\"').strip() or source_filename
    if fmt == "md":
        header = f"# {safe_title}\n\n"
        if subtitle:
            header += f"_{subtitle.strip()}_\n\n"
        header += f"> Reconstructed from `{source_filename}` using `doc-to-source`.\n\n---\n\n"
        return header

    lines = ["---", f'title: "{safe_title}"']
    if subtitle:
        safe_sub = subtitle.replace('"', '\\"').strip()
        lines.append(f'subtitle: "{safe_sub}"')

    if fmt == "qmd":
        if is_revealjs:
            lines.extend(["format:", "  revealjs:", "    theme: simple", "    slide-number: true"])
        else:
            lines.extend(["format:", "  html:", "    toc: true"])
    elif fmt == "rmd":
        if is_revealjs:
            lines.extend(["output: revealjs::revealjs_presentation"])
        else:
            lines.extend(["output:", "  html_document:", "    toc: true"])

    lines.extend(["---", "", f"<!-- Reconstructed from {source_filename} using doc-to-source -->", ""])
    return "\n".join(lines)
