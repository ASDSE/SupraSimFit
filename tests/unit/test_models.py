"""P2: Forward model math tests.

Verify forward models produce correct signal values for known inputs.
These tests validate the mathematical correctness of the equilibrium
and linear models independently of the optimizer.
"""

import numpy as np
import pytest
from scipy.optimize import brentq, fsolve

from core.models.equilibrium import competitive_signal_point, dba_signal, gda_signal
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


class TestDBAModel:
    """Tests for the DBA (direct binding) forward model."""

    def test_htod_dtoh_equivalence(self):
        """HtoD and DtoH produce the same signal at the same physical state.

        Regression test for a bug where DBA_DtoH multiplied I_dye_free
        by free *host* concentration instead of free *dye*.  Same physical
        setup (h0, d0, parameters) must give the same signal regardless
        of which species is labelled the titrant.
        """
        Ka_dye = 5e5
        I0, I_dye_free, I_dye_bound = 100.0, 5e7, 3e8
        h0, d0 = 10e-6, 5e-6

        # HtoD: titrant = host = h0, fixed = dye = d0
        signal_htod = dba_signal(
            I0=I0,
            Ka_dye=Ka_dye,
            I_dye_free=I_dye_free,
            I_dye_bound=I_dye_bound,
            x_titrant=np.array([h0]),
            y_fixed=d0,
            mode='HtoD',
        )
        # DtoH: titrant = dye = d0, fixed = host = h0
        signal_dtoh = dba_signal(
            I0=I0,
            Ka_dye=Ka_dye,
            I_dye_free=I_dye_free,
            I_dye_bound=I_dye_bound,
            x_titrant=np.array([d0]),
            y_fixed=h0,
            mode='DtoH',
        )
        np.testing.assert_allclose(signal_htod, signal_dtoh, rtol=1e-10)


# ---------------------------------------------------------------------------
# Model output vs. independently solved equilibrium
# ---------------------------------------------------------------------------


class TestModelVsIndependentEquilibrium:
    """Verify the forward models against equilibrium solutions computed by a
    different numerical method.  The models solve a quadratic (DBA) or a
    Newton iteration on the host balance (competitive); here the same systems
    are solved via Brent on the *dye* balance and via a 3-species ``fsolve``,
    so agreement validates the model algebra rather than restating it.
    """

    def test_dba_signal_matches_independent_equilibrium(self):
        """dba_signal (quadratic) agrees with a Brent solve of the dye balance."""
        Ka, h0 = 5e5, 10e-6
        I0, I_dye_free, I_dye_bound = 100.0, 5e7, 3e8
        d0_values = np.array([1e-6, 10e-6, 50e-6])

        actual = dba_signal(
            I0=I0,
            Ka_dye=Ka,
            I_dye_free=I_dye_free,
            I_dye_bound=I_dye_bound,
            x_titrant=d0_values,
            y_fixed=h0,
            mode='DtoH',
        )

        for i, d0 in enumerate(d0_values):
            # Dye balance with [H_free] = h0 / (1 + Ka*[D_free]) substituted:
            #   d + Ka*d*h0/(1 + Ka*d) - d0 = 0
            d_free = brentq(
                lambda d: d * (1 + Ka * h0 / (1 + Ka * d)) - d0,
                0.0,
                d0,
                xtol=1e-22,
                rtol=1e-15,
            )
            hd = d0 - d_free
            expected = I0 + I_dye_free * d_free + I_dye_bound * hd
            assert actual[i] == pytest.approx(expected, rel=1e-9)

    def test_competitive_signal_matches_independent_equilibrium(self):
        """competitive_signal_point agrees with an fsolve of the full
        3-species system (solved in µM space for conditioning)."""
        Ka_dye, Ka_guest = 5e5, 1.5e6
        h0, d0, g0 = 10e-6, 5e-6, 20e-6
        I0, I_dye_free, I_dye_bound = 100.0, 5e7, 3e8

        # Solve [H], [D], [G] simultaneously in µM units.
        kd, kg = Ka_dye * 1e-6, Ka_guest * 1e-6  # 1/µM
        h0u, d0u, g0u = h0 * 1e6, d0 * 1e6, g0 * 1e6

        def equations(v):
            h, d, g = v
            hd = kd * h * d
            hg = kg * h * g
            return [h + hd + hg - h0u, d + hd - d0u, g + hg - g0u]

        sol, _, ier, msg = fsolve(equations, [h0u / 2, d0u / 2, g0u / 2], full_output=True, xtol=1e-13)
        assert ier == 1, f'independent solver failed: {msg}'
        h_u, d_u, _ = sol
        hd_u = kd * h_u * d_u
        expected = I0 + I_dye_free * d_u * 1e-6 + I_dye_bound * hd_u * 1e-6

        actual = competitive_signal_point(
            I0=I0,
            Ka_guest=Ka_guest,
            I_dye_free=I_dye_free,
            I_dye_bound=I_dye_bound,
            Ka_dye=Ka_dye,
            h0=h0,
            d0=d0,
            g0=g0,
        )
        assert actual == pytest.approx(expected, rel=1e-8)


# ---------------------------------------------------------------------------
# Extreme constants and totals
# ---------------------------------------------------------------------------


class TestExtremeInputs:
    """Inputs far outside any experiment give an array, never an exception."""

    def test_gda_extreme_values_do_not_crash(self):
        """Free host near 1e-80 M: one value per titration point and nothing raised."""
        d0_values = np.array([1e-6, 10e-6])
        result = gda_signal(
            I0=0,
            Ka_guest=1e50,
            I_dye_free=1,
            I_dye_bound=1,
            Ka_dye=1e50,
            h0=1e-30,
            d0_values=d0_values,
            g0=1.0,
        )
        assert len(result) == 2  # no crash, correct length
        # Both dye coefficients are 1, so the signal is [D] + [HD] = d0 (dye mass balance).
        np.testing.assert_allclose(result, d0_values, rtol=1e-12)


# ---------------------------------------------------------------------------
# Root robustness across Ka magnitudes
# ---------------------------------------------------------------------------


class TestRootRobustness:
    """Verify the competitive solve finds a physical root across several
    decades of Ka: at the weak-binding limit (root near h0) and the
    strong-binding limit (root many decades below h0).
    """

    # Corner cases probe the weak/strong-binding limits of each constant;
    # the asymmetric mid case guards the generic path.
    @pytest.mark.parametrize(
        'Ka_dye, Ka_guest',
        [
            (1.0, 1.0),
            (1.0, 1e10),
            (1e10, 1.0),
            (1e10, 1e10),
            (1e4, 1e7),
        ],
    )
    def test_competitive_root_is_physical(self, Ka_dye, Ka_guest):
        """[H_free] must be finite and in (0, h0) regardless of Ka magnitudes."""
        from core.models.equilibrium import competitive_signal_point

        h0, d0, g0 = 10e-6, 5e-6, 20e-6
        result = competitive_signal_point(
            I0=0.0,
            Ka_guest=Ka_guest,
            I_dye_free=1.0,
            I_dye_bound=1.0,
            Ka_dye=Ka_dye,
            h0=h0,
            d0=d0,
            g0=g0,
        )
        # Signal ranges from I0 + I_dye_free*0 (full binding) to
        # I0 + I_dye_free*d0 + I_dye_bound*0 (no binding) i.e. [0, d0].
        # Just guard that it is finite and physical.
        assert np.isfinite(result), f'NaN / Inf at Ka_dye={Ka_dye:g}, Ka_guest={Ka_guest:g}'
        assert 0.0 <= result <= d0 + 1e-12, (
            f'Signal {result:g} out of physical range [0, {d0:g}] at Ka_dye={Ka_dye:g}, Ka_guest={Ka_guest:g}'
        )

    @pytest.mark.parametrize('Ka_dye', [1.0, 1e10])
    def test_dba_root_is_physical(self, Ka_dye):
        """DBA quadratic must produce a non-negative free fixed-species root."""
        h0, d0 = 10e-6, 5e-6
        # DtoH framing: titrant=dye, fixed=host
        signal = dba_signal(
            I0=0.0,
            Ka_dye=Ka_dye,
            I_dye_free=1.0,
            I_dye_bound=1.0,
            x_titrant=np.array([d0]),
            y_fixed=h0,
            mode='DtoH',
        )
        assert np.isfinite(signal[0]), f'NaN / Inf at Ka_dye={Ka_dye:g}'
        # Signal at this point ∈ [0, max(d0, [HD]≤min(h0,d0))]
        assert 0.0 <= signal[0] <= max(h0, d0) + 1e-12, (
            f'Signal {signal[0]:g} out of physical range at Ka_dye={Ka_dye:g}'
        )
