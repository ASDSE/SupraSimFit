"""The linear (dye-alone) forward model.

The equilibrium models are certified against exact arithmetic by
``tests/unit/test_equilibrium_properties.py``.
"""

import numpy as np

from core.models.linear import linear_signal


class TestLinearModel:
    """Tests for the linear (dye-alone) forward model."""

    def test_linearity(self):
        """Signal is strictly linear with concentration.

        Expected values are arithmetic, not a restatement of the formula:
        slope 5e10 over 0/1/2 µM adds 0 / 50 000 / 100 000 to the 100 baseline.
        """
        result = linear_signal(5e10, 100.0, np.array([0.0, 1e-6, 2e-6]))
        np.testing.assert_allclose(result, [100.0, 50_100.0, 100_100.0], rtol=1e-12)
