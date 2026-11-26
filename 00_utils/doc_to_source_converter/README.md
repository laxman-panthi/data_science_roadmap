# `doc-to-source`: Custom Document & Spreadsheet Converter Package

A modular Python CLI and library built to reconstruct editable plain-text sources (`.md`, `.qmd`, `.Rmd`, `.csv`, `.txt`) from `.pdf`, `.html`, `.xlsx`/`.xls`, `.docx`, and `.pptx` files across this repository.

## Features

- **Font-Aware PDF Extraction (`pdf_converter.py`)**: Uses PyMuPDF font-size distributions, bold flags, and monospace font detection to infer `#`/`##`/`###` headings, bullet lists, and fenced code blocks.
- **Reveal.js & General HTML Conversion (`html_converter.py`)**: Deduplicates nested Reveal.js `<section>` slides by extracting leaf slides, preserves `<pre><code>` blocks with language tags, and handles standard HTML via `html2text`.
- **Spreadsheet Export (`spreadsheet_converter.py`)**: Converts `.xlsx` and `.xls` sheets into UTF-8 `.csv` files with Excel serial date normalization (`YYYY-MM-DD`).
- **Office Document Extraction (`office_converter.py`)**: Extracts `.docx` paragraphs/tables and `.pptx` slides/tables/speaker notes into `.txt` or `.md`.
- **Multi-Target Formatter (`formatter.py`)**: Emits clean Markdown (`.md`), Quarto (`.qmd` including Reveal.js YAML), or RMarkdown (`.Rmd`) with source provenance metadata.

## Usage

```bash
# Run unit tests
.venv/bin/python -m unittest discover -s 00_utils/doc_to_source_converter/tests -p "test_*.py" -v

# Convert PDF, HTML, Excel, Word, or PowerPoint files
.venv/bin/python -m doc_to_source convert path/to/file.pdf --format md
.venv/bin/python -m doc_to_source convert path/to/slides.html --format qmd
.venv/bin/python -m doc_to_source convert path/to/workbook.xlsx --format csv
.venv/bin/python -m doc_to_source convert path/to/deck.pptx --format txt
```
