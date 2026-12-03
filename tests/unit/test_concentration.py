"""Tests for concentration vector save/load with unit handling."""

import numpy as np
import pytest

from core.data_processing.concentration import (
    extract_concentrations_from_file,
    read_raw_concentrations,
)
from core.units import Q_


class TestReadRawConcentrations:
    """A file that holds no concentrations is refused. A saved series reads back in its unit: a property in
    test_round_trip_properties.py."""

    def test_missing_concentrations_raises(self, tmp_path):
        path = tmp_path / 'bad.json'
        path.write_text('{"unit": "M"}')
        with pytest.raises(ValueError, match='concentrations'):
            read_raw_concentrations(path)

    def test_empty_list_raises(self, tmp_path):
        path = tmp_path / 'bad.json'
        path.write_text('{"concentrations": [], "unit": "M"}')
        with pytest.raises(ValueError, match='non-empty'):
            read_raw_concentrations(path)


class TestExtractConcentrations:
    def test_extract_from_txt_file(self, tmp_path):
        """Extracts unique sorted concentrations as a Quantity, molar by default."""
        data = 'var\tsignal\n0.0\t100\n1e-6\t200\n2e-6\t300\nvar\tsignal\n0.0\t110\n1e-6\t210\n2e-6\t310\n'
        p = tmp_path / 'extract.txt'
        p.write_text(data)

        conc = extract_concentrations_from_file(p)

        assert conc.units == Q_(1, 'M').units
        np.testing.assert_allclose(conc.to('M').magnitude, [0.0, 1e-6, 2e-6])

    def test_extract_honors_declared_uM_unit(self, tmp_path):
        """A '# units: concentration=uM' header is honored: face values stay µM and
        convert to the correct molar grid — no silent 1e6 error (H1)."""
        data = '# units: concentration=uM\nvar\tsignal\n1\t100\n2\t200\n5\t500\n'
        p = tmp_path / 'um.txt'
        p.write_text(data)

        conc = extract_concentrations_from_file(p)

        assert conc.units == Q_(1, 'µM').units
        np.testing.assert_allclose(conc.magnitude, [1.0, 2.0, 5.0])
        np.testing.assert_allclose(conc.to('M').magnitude, [1e-6, 2e-6, 5e-6])
