"""Convert .xlsx and .xls spreadsheets into UTF-8 .csv files."""

from __future__ import annotations

import csv
import datetime as dt
import re
from pathlib import Path
from typing import Any, List, Optional, Sequence

import openpyxl
import xlrd

from .formatter import ConversionResult


def _format_cell(value: Any) -> str:
    """Formats scalar, date, and datetime cell values consistently for CSV output."""
    if value is None:
        return ""
    if isinstance(value, dt.datetime):
        if value.hour == 0 and value.minute == 0 and value.second == 0:
            return value.strftime("%Y-%m-%d")
        return value.strftime("%Y-%m-%d %H:%M:%S")
    if isinstance(value, dt.date):
        return value.strftime("%Y-%m-%d")
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def _sanitize_sheet_name(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "_", name.strip()).strip("_")


def _trim_sparse_rows(rows: List[List[str]]) -> List[List[str]]:
    """Removes leading/trailing completely empty rows and completely empty trailing columns."""
    non_empty = [r for r in rows if any(cell != "" for cell in r)]
    if not non_empty:
        return []
    max_col = max(
        (idx + 1 for r in non_empty for idx, cell in enumerate(r) if cell != ""),
        default=0,
    )
    return [r[:max_col] for r in non_empty]


def _write_csv(path: Path, rows: Sequence[Sequence[str]]) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerows(rows)
    return path.stat().st_size


def convert_spreadsheet_to_csv(
    spreadsheet_path: Path,
    output_dir: Optional[Path] = None,
) -> List[ConversionResult]:
    """Converts every non-empty sheet of an .xlsx or .xls file into UTF-8 CSV(s)."""
    spreadsheet_path = Path(spreadsheet_path)
    if not spreadsheet_path.exists():
        raise FileNotFoundError(f"Spreadsheet not found: {spreadsheet_path}")

    target_dir = Path(output_dir) if output_dir else spreadsheet_path.parent
    suffix = spreadsheet_path.suffix.lower()

    sheets_data: List[tuple[str, List[List[str]]]] = []
    if suffix == ".xlsx":
        wb = openpyxl.load_workbook(str(spreadsheet_path), read_only=True, data_only=True)
        try:
            for name in wb.sheetnames:
                ws = wb[name]
                raw_rows = [[_format_cell(v) for v in row] for row in ws.iter_rows(values_only=True)]
                trimmed = _trim_sparse_rows(raw_rows)
                if trimmed:
                    sheets_data.append((name, trimmed))
        finally:
            wb.close()
    elif suffix == ".xls":
        wb = xlrd.open_workbook(str(spreadsheet_path))
        for name in wb.sheet_names():
            sh = wb.sheet_by_name(name)
            raw_rows: List[List[str]] = []
            for r_idx in range(sh.nrows):
                row_vals: List[str] = []
                for c_idx in range(sh.ncols):
                    cell = sh.cell(r_idx, c_idx)
                    if cell.ctype == xlrd.XL_CELL_DATE:
                        dt_val = xlrd.xldate_as_datetime(cell.value, wb.datemode)
                        row_vals.append(_format_cell(dt_val))
                    elif cell.ctype == xlrd.XL_CELL_EMPTY:
                        row_vals.append("")
                    else:
                        row_vals.append(_format_cell(cell.value))
                raw_rows.append(row_vals)
            trimmed = _trim_sparse_rows(raw_rows)
            if trimmed:
                sheets_data.append((name, trimmed))
    else:
        raise ValueError(f"Unsupported spreadsheet extension: {suffix}")

    results: List[ConversionResult] = []
    multi = len(sheets_data) > 1
    for sheet_name, rows in sheets_data:
        if multi:
            safe_sheet = _sanitize_sheet_name(sheet_name)
            out_path = target_dir / f"{spreadsheet_path.stem}_{safe_sheet}.csv"
        else:
            out_path = target_dir / f"{spreadsheet_path.stem}.csv"
        byte_count = _write_csv(out_path, rows)
        results.append(
            ConversionResult(
                source_path=spreadsheet_path,
                output_path=out_path,
                format="csv",
                char_count=byte_count,
                unit_count=len(rows),
            )
        )
    return results
