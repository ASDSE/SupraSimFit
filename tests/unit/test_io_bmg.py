"""Tests for the BMG plate-reader XLSX importer.

The BMG reader:
    * recognises the ``Microplate End point`` sheet,
    * parses the plate grid into long-format replicas with placeholder
      concentrations ``1..N``,
    * flags the DataFrame via ``df.attrs`` so the GUI can prompt.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from openpyxl import Workbook, load_workbook

from core.io import load_measurements
from core.io.formats.bmg_reader import is_bmg_workbook, parse_bmg_workbook


def _write_structured_xlsx(path: Path) -> None:
    """Write a minimal non-BMG .xlsx so the dispatcher's fallback path is exercised."""
    wb = Workbook()
    ws = wb.active
    ws.append(['concentration', 'signal', 'replica'])
    for conc, sig, rep in [
        (0.0, 100.0, 0),
        (1e-6, 200.0, 0),
        (2e-6, 300.0, 0),
        (0.0, 102.0, 1),
        (1e-6, 198.0, 1),
        (2e-6, 305.0, 1),
    ]:
        ws.append([conc, sig, rep])
    wb.save(path)


def _write_synthetic_bmg_xlsx(path: Path, n_rows: int = 3, n_cols: int = 4) -> None:
    """A minimal BMG-shaped workbook: metadata rows, a column-number header
    row (col A empty, cols B.. = 1..N), then one row per plate-row letter.

    Signals are ``row*100 + col`` so every cell is identifiable in an assertion.
    """
    wb = Workbook()
    ws = wb.active
    ws.title = 'Microplate End point'
    ws.append(['Test ID', 1234])
    ws.append(['Test Name', 'synthetic plate'])
    ws.append([])
    ws.append([None] + list(range(1, n_cols + 1)))
    for r in range(n_rows):
        ws.append([chr(ord('A') + r)] + [float(r * 100 + c + 1) for c in range(n_cols)])
    wb.save(path)


class TestBMGParseSynthetic:
    """Parser coverage on a plate export the test writes itself."""

    def test_detects_and_parses_a_plate_grid(self, tmp_path):
        path = tmp_path / 'synthetic_bmg.xlsx'
        _write_synthetic_bmg_xlsx(path, n_rows=3, n_cols=4)

        wb = load_workbook(path, data_only=True, read_only=True)
        try:
            assert is_bmg_workbook(wb) is True
            df, meta = parse_bmg_workbook(wb)
        finally:
            wb.close()

        # One replica per plate row, one titration point per plate column.
        assert set(df['replica'].unique()) == {0, 1, 2}
        assert sorted(df['concentration'].unique().tolist()) == [1.0, 2.0, 3.0, 4.0]
        # Concentrations are positional placeholders, flagged for the GUI prompt.
        assert df.attrs.get('bmg_placeholder_concentrations') is True
        # Cell values land in the right (replica, column) slot.
        rep1 = df[df['replica'] == 1].sort_values('concentration')
        assert rep1['signal'].tolist() == pytest.approx([101.0, 102.0, 103.0, 104.0])
        assert isinstance(meta, dict)

    def test_sheet_without_a_column_header_row_raises(self, tmp_path):
        """A Microplate sheet whose header row is missing must fail loudly."""
        wb = Workbook()
        ws = wb.active
        ws.title = 'Microplate End point'
        ws.append(['Test ID', 1234])
        ws.append(['A', 1.0, 2.0])
        path = tmp_path / 'no_header.xlsx'
        wb.save(path)

        wb2 = load_workbook(path, data_only=True, read_only=True)
        try:
            with pytest.raises(ValueError, match='header row'):
                parse_bmg_workbook(wb2)
        finally:
            wb2.close()


class TestXlsxDispatcher:
    def test_structured_xlsx_still_works(self, tmp_path):
        """XlsxReader must fall back to the structured path for non-BMG files."""
        path = tmp_path / 'structured.xlsx'
        _write_structured_xlsx(path)
        df = load_measurements(path)
        assert set(df['replica'].unique()) == {0, 1}
        assert df.attrs.get('bmg_placeholder_concentrations') is not True
