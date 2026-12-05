"""Tests for the JASCO Spectra Manager CSV reader.

Covers the parts of the format that vary file-to-file (NPOINTS, x-axis
unit) and the structural
anchors the reader leans on (``XYDATA`` marker, blank-line data
terminator). Includes a golden-file check against the bundled
``cb7in30umbc_1-1.csv`` titration fixture.
"""

from pathlib import Path
from textwrap import dedent

import pytest

from core.io import load_measurements
from core.io.formats.jasco_reader import JascoReader
from core.io.registry import get_reader

REAL_FIXTURE = Path(__file__).parent.parent / 'data' / 'jasco' / 'cb7in30umbc_1-1.csv'


def _minimal_jasco(
    n_points: int = 3,
    x_unit: str = 'umol/L',
    npoints_header: int | None = None,
) -> str:
    """Build a minimal JASCO-shaped CSV. n_points = real data rows; header
    NPOINTS defaults to n_points unless ``npoints_header`` overrides it."""
    declared = n_points if npoints_header is None else npoints_header
    body = '\n'.join(f'{i:.4f},{(i + 1) * 10:.4f}' for i in range(n_points))
    return (
        dedent(
            f"""\
        TITLE,minimal
        DATA TYPE,FLUORESCENCE SPECTRUM
        ORIGIN,JASCO
        XUNITS,Concentration [{x_unit}]
        YUNITS,INTENSITY
        NPOINTS,{declared}
        XYDATA
        """
        )
        + body
        + ('\n' if not body.endswith('\n') else '')
    )


class TestSniffing:
    def test_can_read_minimal(self, tmp_path):
        p = tmp_path / 'jasco.csv'
        p.write_text(_minimal_jasco())
        assert JascoReader.can_read(p)

    def test_can_read_with_bom(self, tmp_path):
        p = tmp_path / 'jasco_bom.csv'
        p.write_bytes(b'\xef\xbb\xbf' + _minimal_jasco().encode())
        assert JascoReader.can_read(p)

    def test_rejects_non_jasco_csv(self, tmp_path):
        p = tmp_path / 'plain.csv'
        p.write_text('concentration,signal\n0,100\n1e-6,200\n')
        assert not JascoReader.can_read(p)


class TestParsing:
    def test_real_file_golden(self):
        """Real titration fixture via the public API — exercises sniffer +
        registry dispatch end-to-end, with known counts and golden values."""
        if not REAL_FIXTURE.exists():
            pytest.skip('Real JASCO fixture missing')
        df = load_measurements(REAL_FIXTURE)
        assert list(df.columns) == ['concentration', 'signal', 'replica']
        assert len(df) == 31
        assert (df['replica'] == 0).all()
        # First row: x=0 µM → 0 M
        assert df['concentration'].iloc[0] == pytest.approx(0.0, abs=1e-12)
        # Last row: x=46.1739 µM → 4.61739e-5 M
        assert df['concentration'].iloc[-1] == pytest.approx(46.1739e-6, rel=1e-6)
        assert df['signal'].iloc[0] == pytest.approx(11.4842)
        assert df['signal'].iloc[-1] == pytest.approx(1594.92)

    @pytest.mark.parametrize(
        'unit,expected_first_step_M',
        [
            ('umol/L', 1e-6),
            ('µmol/L', 1e-6),
            ('mmol/L', 1e-3),
            ('nmol/L', 1e-9),
            ('mol/L', 1.0),
        ],
    )
    def test_unit_conversion(self, tmp_path, unit, expected_first_step_M):
        p = tmp_path / f'{unit.replace("/", "_")}.csv'
        p.write_text(_minimal_jasco(n_points=3, x_unit=unit))
        df = JascoReader().read(p)
        # Row index 1 has x=1.0 in declared unit → expected_first_step_M in M
        assert df['concentration'].iloc[1] == pytest.approx(expected_first_step_M)

    def test_missing_xydata_marker_raises(self, tmp_path):
        p = tmp_path / 'no_marker.csv'
        p.write_text('ORIGIN,JASCO\nNPOINTS,3\n0,1\n1,2\n2,3\n')
        with pytest.raises(ValueError, match='XYDATA'):
            JascoReader().read(p)

    def test_npoints_mismatch_raises(self, tmp_path):
        p = tmp_path / 'mismatch.csv'
        # header claims 5 rows but body has 3
        p.write_text(_minimal_jasco(n_points=3, npoints_header=5))
        with pytest.raises(ValueError, match='NPOINTS=5'):
            JascoReader().read(p)

    def test_unknown_unit_raises(self, tmp_path):
        p = tmp_path / 'weird_unit.csv'
        p.write_text(_minimal_jasco(x_unit='floops'))
        with pytest.raises(ValueError, match='floops'):
            JascoReader().read(p)


class TestDispatch:
    def test_plain_csv_still_uses_generic_reader(self, tmp_path):
        p = tmp_path / 'plain.csv'
        p.write_text('concentration,signal\n0,100\n1e-6,200\n')
        reader = get_reader(p)
        assert type(reader).__name__ == 'CsvReader'
