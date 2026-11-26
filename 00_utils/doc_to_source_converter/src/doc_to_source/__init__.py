"""doc_to_source: Convert PDF, HTML, spreadsheet, and office files into plain-text sources."""

from .formatter import ConversionResult, SourceFormat
from .html_converter import convert_html_to_source
from .office_converter import convert_docx_to_text, convert_pptx_to_text
from .pdf_converter import convert_pdf_to_source
from .spreadsheet_converter import convert_spreadsheet_to_csv

__all__ = [
    "ConversionResult",
    "SourceFormat",
    "convert_docx_to_text",
    "convert_html_to_source",
    "convert_pdf_to_source",
    "convert_pptx_to_text",
    "convert_spreadsheet_to_csv",
]
