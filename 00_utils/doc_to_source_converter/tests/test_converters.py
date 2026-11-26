"""Unit tests for the doc_to_source package."""

from __future__ import annotations

import csv
import datetime as dt
import tempfile
import unittest
from pathlib import Path

import fitz
import openpyxl
from docx import Document as DocxDocument
from pptx import Presentation

from doc_to_source.cli import convert_file
from doc_to_source.formatter import clean_markdown_text
from doc_to_source.html_converter import convert_html_to_source
from doc_to_source.office_converter import convert_docx_to_text, convert_pptx_to_text
from doc_to_source.pdf_converter import convert_pdf_to_source
from doc_to_source.spreadsheet_converter import convert_spreadsheet_to_csv


class TestDocToSource(unittest.TestCase):
    def test_clean_markdown_text_fixes_hyphenation_and_bullets(self) -> None:
        raw = "• First item with wrap-\nped word\n\n\n\n●\u200b E\ufb00orts and \ufb01ndings"
        cleaned = clean_markdown_text(raw)
        self.assertIn("- First item with wrapped word", cleaned)
        self.assertIn("- Efforts and findings", cleaned)
        self.assertNotIn("\u200b", cleaned)
        self.assertNotIn("\n\n\n", cleaned)

    def test_convert_html_revealjs_deduplicates_nested_sections(self) -> None:
        html = """<!doctype html>
        <html>
          <head><title>Deck Title</title></head>
          <body>
            <div class="reveal">
              <div class="slides">
                <section>
                  <section><h2>Slide One</h2><p>First slide body.</p></section>
                  <section>
                    <h2>Slide Two</h2>
                    <ul><li>Alpha</li><li>Beta</li></ul>
                    <pre><code class="r"><span class="kw">x</span> &lt;- <span class="kw">c</span>(1, 2, 3)</code></pre>
                  </section>
                </section>
              </div>
            </div>
          </body>
        </html>"""
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "deck.html"
            src.write_text(html, encoding="utf-8")
            result = convert_html_to_source(src, fmt="qmd")
            content = result.output_path.read_text(encoding="utf-8")
            self.assertEqual(result.unit_count, 2)
            self.assertEqual(content.count("## Slide One"), 1)
            self.assertIn("revealjs:", content)
            self.assertIn("```{r}\nx <- c(1, 2, 3)\n```", content)
            self.assertIn("- Alpha", content)

    def test_convert_pdf_extracts_headings_and_body(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            pdf_path = Path(tmp) / "sample.pdf"
            doc = fitz.open()
            page = doc.new_page()
            page.insert_text((72, 72), "Executive Summary", fontsize=18)
            page.insert_text((72, 110), "This report analyzes automated claims.", fontsize=11)
            doc.save(str(pdf_path))
            doc.close()

            result = convert_pdf_to_source(pdf_path, fmt="md")
            text = result.output_path.read_text(encoding="utf-8")
            self.assertEqual(result.unit_count, 1)
            self.assertIn("## Executive Summary", text)
            self.assertIn("This report analyzes automated claims.", text)

    def test_convert_multisheet_xlsx_to_csv_with_iso_dates(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            xlsx_path = Path(tmp) / "tables.xlsx"
            wb = openpyxl.Workbook()
            ws1 = wb.active
            ws1.title = "CaseTable"
            ws1.append(["MemberID", "Date", "Amount"])
            ws1.append([101, dt.datetime(2024, 5, 1), 42.5])
            ws2 = wb.create_sheet("MemberTable")
            ws2.append(["MemberID", "Gender"])
            ws2.append([101, "F"])
            wb.save(str(xlsx_path))
            wb.close()

            results = convert_spreadsheet_to_csv(xlsx_path)
            self.assertEqual(len(results), 2)
            case_csv = Path(tmp) / "tables_CaseTable.csv"
            self.assertTrue(case_csv.exists())
            with case_csv.open(encoding="utf-8") as f:
                rows = list(csv.reader(f))
            self.assertEqual(rows, [["MemberID", "Date", "Amount"], ["101", "2024-05-01", "42.5"]])

    def test_convert_docx_and_pptx_to_txt(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            docx_path = Path(tmp) / "notes.docx"
            d = DocxDocument()
            d.add_paragraph("Project Findings")
            d.add_paragraph("Accuracy reached 87%.")
            d.save(str(docx_path))

            res_docx = convert_docx_to_text(docx_path, fmt="txt")
            self.assertIn("Accuracy reached 87%.", res_docx.output_path.read_text(encoding="utf-8"))

            pptx_path = Path(tmp) / "slides.pptx"
            prs = Presentation()
            slide = prs.slides.add_slide(prs.slide_layouts[1])
            slide.shapes.title.text = "Overview"
            slide.placeholders[1].text = "Key takeaway"
            prs.save(str(pptx_path))

            res_pptx = convert_pptx_to_text(pptx_path, fmt="txt")
            pptx_txt = res_pptx.output_path.read_text(encoding="utf-8")
            self.assertIn("--- Slide 1 ---", pptx_txt)
            self.assertIn("Overview", pptx_txt)
            self.assertIn("Key takeaway", pptx_txt)

    def test_cli_dispatch_rejects_unknown_extension(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "notes.unknown"
            bad.write_text("hi", encoding="utf-8")
            with self.assertRaises(ValueError):
                convert_file(bad)


if __name__ == "__main__":
    unittest.main()
