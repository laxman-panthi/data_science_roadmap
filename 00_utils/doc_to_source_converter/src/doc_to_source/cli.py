"""Command-line interface for doc_to_source."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import List, Optional

from .formatter import ConversionResult, SourceFormat
from .html_converter import convert_html_to_source
from .office_converter import convert_docx_to_text, convert_pptx_to_text
from .pdf_converter import convert_pdf_to_source
from .spreadsheet_converter import convert_spreadsheet_to_csv


def convert_file(
    input_path: Path,
    output_path: Optional[Path] = None,
    fmt: Optional[SourceFormat] = None,
) -> List[ConversionResult]:
    """Dispatches PDF, HTML, Excel, Word, and PowerPoint files to their converters."""
    suffix = input_path.suffix.lower()
    if suffix == ".pdf":
        target_fmt: SourceFormat = fmt or "md"
        return [convert_pdf_to_source(input_path, output_path=output_path, fmt=target_fmt)]
    if suffix in {".html", ".htm"}:
        target_fmt = fmt or "qmd"
        return [convert_html_to_source(input_path, output_path=output_path, fmt=target_fmt)]
    if suffix in {".xlsx", ".xls"}:
        out_dir = output_path.parent if output_path else None
        return convert_spreadsheet_to_csv(input_path, output_dir=out_dir)
    if suffix == ".docx":
        office_fmt = "md" if fmt == "md" else "txt"
        return [convert_docx_to_text(input_path, output_path=output_path, fmt=office_fmt)]
    if suffix == ".pptx":
        office_fmt = "md" if fmt == "md" else "txt"
        return [convert_pptx_to_text(input_path, output_path=output_path, fmt=office_fmt)]
    raise ValueError(
        f"Unsupported input extension '{suffix}'. Expected .pdf, .html, .xlsx, .xls, .docx, or .pptx"
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="doc-to-source",
        description="Reconstruct plain-text .md, .qmd, .Rmd, .csv, or .txt files from binary docs.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    convert_cmd = sub.add_parser("convert", help="Convert a document or spreadsheet file.")
    convert_cmd.add_argument("input", type=Path, help="Input file path")
    convert_cmd.add_argument("--output", "-o", type=Path, default=None, help="Optional output file path")
    convert_cmd.add_argument(
        "--format",
        "-f",
        choices=["md", "qmd", "rmd", "csv", "txt"],
        default=None,
        help="Target format",
    )
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "convert":
        results = convert_file(args.input, output_path=args.output, fmt=args.format)
        for result in results:
            print(
                f"Converted {result.source_path} -> {result.output_path} "
                f"({result.format}, {result.unit_count} units, {result.char_count} chars)"
            )
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
