"""Assay-level tests for the stepwise 1:2 / 2:1 binding assays (HG2, H2G).

Covers the fail-fast contract on the fixed host concentration. Recovery of both
stepwise constants runs a real two-dimensional search and lives in
``tests/integration/test_pipeline_e2e.py``.
"""

import numpy as np
import pytest

from core.assays.h2g import H2GAssay
from core.assays.hg2 import HG2Assay
from core.units import Q_


class TestStepwiseAssayContracts:
    """Fixed host concentration is required, positive, and unit-bearing."""

    @pytest.mark.parametrize('assay_cls', [HG2Assay, H2GAssay])
    def test_missing_h0_raises(self, assay_cls):
        x = Q_(np.linspace(1e-6, 1e-3, 10), 'M')
        y = Q_(np.ones(10), 'au')
        with pytest.raises(ValueError, match='h0 is required'):
            assay_cls(x_data=x, y_data=y)

    @pytest.mark.parametrize('assay_cls', [HG2Assay, H2GAssay])
    def test_nonpositive_h0_raises(self, assay_cls):
        x = Q_(np.linspace(1e-6, 1e-3, 10), 'M')
        y = Q_(np.ones(10), 'au')
        with pytest.raises(ValueError, match='h0 must be positive'):
            assay_cls(x_data=x, y_data=y, h0=Q_(0.0, 'M'))

    @pytest.mark.parametrize('assay_cls', [HG2Assay, H2GAssay])
    def test_non_quantity_h0_raises(self, assay_cls):
        x = Q_(np.linspace(1e-6, 1e-3, 10), 'M')
        y = Q_(np.ones(10), 'au')
        with pytest.raises(TypeError, match='h0 must be a pint Quantity'):
            assay_cls(x_data=x, y_data=y, h0=3e-4)
