"""Fit quality and the dye-alone linear fit.

Both are measured against hand-computed values rather than against the
formulas the code uses.
"""

import numpy as np
import pytest

from core.assays.dye_alone import DyeAloneAssay
from core.optimizer.filters import calculate_fit_metrics
from core.optimizer.linear_fit import linear_regression
from core.pipeline.fit_pipeline import FitResult, bounds_from_dye_alone, fit_linear_assay
from core.units import Q_
from tests.conftest import DYE_ALONE_TRUE, _make_dye_alone_data, assert_within_tolerance

# ---------------------------------------------------------------------------
# calculate_fit_metrics
# ---------------------------------------------------------------------------


class TestCalculateFitMetrics:
    def test_constant_y_observed(self):
        """When all y_observed are identical, ss_tot=0 → R²=0."""
        y_obs = np.array([5.0, 5.0, 5.0])
        y_pred = np.array([4.0, 5.0, 6.0])
        rmse, r2 = calculate_fit_metrics(y_obs, y_pred)
        assert r2 == 0.0
        assert rmse > 0

    def test_known_values(self):
        """Hand-computed RMSE and R² for simple data.

        residuals = [-0.1, 0, +0.1] → ss_res = 0.02, RMSE = sqrt(0.02/3);
        mean(y_obs) = 2 → ss_tot = 2, so R² = 1 − 0.02/2 = 0.99.
        """
        rmse, r2 = calculate_fit_metrics(np.array([1.0, 2.0, 3.0]), np.array([1.1, 2.0, 2.9]))
        assert rmse == pytest.approx(0.081649658092772, rel=1e-9)
        assert r2 == pytest.approx(0.99, rel=1e-12)

    def test_nan_prediction_propagates_nan(self):
        """A NaN anywhere in y_predicted (a binding model with no solution there)
        must yield NaN metrics, never a finite number reported as a fit's quality."""
        y_obs = np.array([1.0, 2.0, 3.0])
        y_pred = np.array([1.0, np.nan, 3.0])
        rmse, r2 = calculate_fit_metrics(y_obs, y_pred)
        assert np.isnan(rmse)
        assert np.isnan(r2)


# ---------------------------------------------------------------------------
# linear_regression
# ---------------------------------------------------------------------------


class TestLinearRegression:
    """Edge cases for the linear regression helper."""

    def test_fewer_than_2_points_raises(self):
        with pytest.raises(ValueError):
            linear_regression(np.array([1.0]), np.array([2.0]))
        with pytest.raises(ValueError):
            linear_regression(np.array([]), np.array([]))

    def test_perfect_fit(self):
        x = np.array([0.0, 1.0, 2.0])
        y = np.array([3.0, 5.0, 7.0])  # slope=2, intercept=3
        slope, intercept, r2, rmse = linear_regression(x, y)

        assert slope == pytest.approx(2.0)
        assert intercept == pytest.approx(3.0)
        assert r2 == pytest.approx(1.0)
        assert rmse == pytest.approx(0.0, abs=1e-12)


# ---------------------------------------------------------------------------
# The dye-alone fit and the signal bounds of its calibration line
# ---------------------------------------------------------------------------


class TestDyeAloneFit:
    def test_linear_fit_round_trip(self, dye_alone_clean):
        x, y, true = dye_alone_clean
        result = fit_linear_assay(DyeAloneAssay(x_data=x, y_data=y))

        assert result.r_squared > 0.999
        assert_within_tolerance(result.parameters['slope'], true['slope'], 0.10, 'slope')
        assert_within_tolerance(result.parameters['intercept'], true['intercept'], 0.10, 'intercept')

    def test_noisy_linear_fit(self):
        x, y = _make_dye_alone_data(DYE_ALONE_TRUE, noise_frac=0.05)
        result = fit_linear_assay(DyeAloneAssay(x_data=Q_(x, 'M'), y_data=Q_(y, 'au')))

        assert_within_tolerance(result.parameters['slope'], DYE_ALONE_TRUE['slope'], 0.25, 'slope')


class TestBoundsFromDyeAlone:
    """Signal bounds derived from a dye-alone calibration line."""

    def test_bounds_from_dye_alone_values(self, dye_alone_clean):
        """Verify derived bounds bracket the known truth."""
        x, y, true = dye_alone_clean
        bounds = bounds_from_dye_alone(fit_linear_assay(DyeAloneAssay(x_data=x, y_data=y)), margin=0.2)

        # I_dye_free bounds should bracket the true slope (≈ I_dye_free)
        lo, hi = bounds['I_dye_free']
        assert lo.magnitude > 0
        assert lo.magnitude < true['slope'] < hi.magnitude

        # I0 bounds should bracket the true intercept
        lo, hi = bounds['I0']
        assert lo.magnitude <= true['intercept'] <= hi.magnitude

    def test_bounds_from_dye_alone_rejects_nonlinear(self):
        """bounds_from_dye_alone raises on a result that is not a calibration line."""
        result = FitResult(
            parameters={'Ka_dye': Q_(5e5, '1/M'), 'I0': Q_(0.0, 'au')},
            rmse=0.01,
            r_squared=0.999,
            x_fit=Q_(np.array([1e-6]), 'M'),
            y_fit=Q_(np.array([100.0]), 'au'),
            assay_type='DBA_DtoH',
            model_name='equilibrium_4param',
        )
        with pytest.raises(ValueError, match='linear'):
            bounds_from_dye_alone(result)
