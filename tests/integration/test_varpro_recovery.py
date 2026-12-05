"""Variable projection engine — recovery on seeded synthetic data.

A slow check that the fitted binding constants of the stepwise 1:2 and 2:1
models land near the truth on noisy data across the default Ka box. The
rates themselves are measured by the validation package (``two-ka-weak``).
"""

import numpy as np
import pytest

from core.assays.h2g import H2GAssay
from core.assays.hg2 import HG2Assay
from core.pipeline.varpro import Projection
from core.units import Q_
from tests.conftest import (
    H2G_RECOVERY_BOUNDS,
    H2G_TRUE,
    HG2_RECOVERY_BOUNDS,
    HG2_TRUE,
    _make_h2g_data,
    _make_hg2_data,
)


@pytest.mark.parametrize(
    'assay_cls, true, bounds, make',
    [
        (HG2Assay, HG2_TRUE, HG2_RECOVERY_BOUNDS, _make_hg2_data),
        (H2GAssay, H2G_TRUE, H2G_RECOVERY_BOUNDS, _make_h2g_data),
    ],
    ids=['HG2', 'H2G'],
)
def test_stepwise_constants_are_recovered_from_noisy_data_across_the_default_box(assay_cls, true, bounds, make):
    # Eight datasets at 30 points and 1 % noise: every stepwise constant within
    # half a decade of the truth on each, and within 0.35 decades in the median.
    errors = []
    for seed in range(8):
        x, y = make(true, 30, 0.01, np.random.default_rng(seed))
        projection = Projection(assay_cls(x_data=Q_(x, 'M'), y_data=Q_(y, 'au'), h0=Q_(true['h0'], 'M')), bounds)
        fit = projection.fit()
        errors.append([abs(np.log10(fit.ka[k]) - np.log10(true[k])) for k in projection.ka_keys])
    errors = np.array(errors)
    assert (np.median(errors, axis=0) <= 0.35).all(), errors
    assert (errors <= 0.5).all(), errors
