"""End-to-end tests of the fitting pipeline on synthetic data with known truth.

Exercises assay construction → fit → FitResult, for every binding model the app
registers: parameter recovery, what the reported interval covers, the entered
inputs as constrained nuisance parameters, and the refusals.

Tolerance:
- Clean data:  10% for Ka, R² > 0.999
- Noisy data (5% Gaussian): 25% for Ka
"""

import json
from dataclasses import replace

import numpy as np
import pytest

from core.assays.dba import DBAAssay
from core.assays.gda import GDAAssay
from core.assays.h2g import H2GAssay
from core.assays.hg2 import HG2Assay
from core.assays.ida import IDAAssay
from core.data_processing.measurement_set import MeasurementSet
from core.pipeline.diagnostics import Verdict
from core.pipeline.fit_pipeline import (
    FitConfig,
    FitResult,
    fit_assay,
    fit_measurement_set,
)
from core.pipeline.inputs import TITRANT, ErrorModel, InputSpec
from core.pipeline.reporting import summarize_parameters
from core.units import Q_
from tests.conftest import (
    DBA_RECOVERY_BOUNDS,
    DBA_TRUE,
    GDA_IDA_RECOVERY_BOUNDS,
    H2G_NEAR_BOUNDS,
    H2G_TRUE,
    HG2_NEAR_BOUNDS,
    HG2_TRUE,
    IDA_TRUE,
    _make_dba_data,
    _make_h2g_data,
    _make_hg2_data,
    _make_ida_data,
    assert_within_tolerance,
)
from tests.unit.test_round_trip_properties import assert_same_record

CLEAN_TOL = 0.10
NOISY_TOL = 0.25


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _dba_assay(fixture_data):
    x, y, true = fixture_data
    return DBAAssay(x_data=x, y_data=y, fixed_conc=Q_(true['fixed_conc'], 'M'), mode='DtoH'), true


def _gda_assay(fixture_data):
    x, y, true = fixture_data
    return GDAAssay(
        x_data=x, y_data=y, Ka_dye=Q_(true['Ka_dye'], '1/M'), h0=Q_(true['h0'], 'M'), g0=Q_(true['g0'], 'M')
    ), true


def _ida_assay(fixture_data):
    x, y, true = fixture_data
    return IDAAssay(
        x_data=x, y_data=y, Ka_dye=Q_(true['Ka_dye'], '1/M'), h0=Q_(true['h0'], 'M'), d0=Q_(true['d0'], 'M')
    ), true


def _max_rel_err(assay, result, y):
    """Max point-wise relative error of the fitted model at the data points.

    Recomputes the model on the data grid, since ``x_fit``/``y_fit`` are a
    denser display curve not aligned 1:1 with the measured points.
    """
    params = np.array([result.parameters[k].magnitude for k in assay.parameter_keys])
    y_at_data = assay.forward_model(params)
    return np.max(np.abs((y_at_data - y).magnitude) / np.abs(y.magnitude))


def _interval_of(result: FitResult, key: str) -> tuple[float, float]:
    row = next(r for r in summarize_parameters(result) if r.key == key and not r.is_log)
    assert row.interval is not None, f'{key} must carry an interval'
    return row.interval


# ---------------------------------------------------------------------------
# DBA end-to-end
# ---------------------------------------------------------------------------


@pytest.fixture(scope='module')
def dba_clean_result():
    """One shared clean DBA fit, reused by the round-trip and structure tests."""
    x, y = _make_dba_data(DBA_TRUE)
    assay = DBAAssay(
        x_data=Q_(x, 'M'),
        y_data=Q_(y, 'au'),
        fixed_conc=Q_(DBA_TRUE['fixed_conc'], 'M'),
        mode='DtoH',
    )
    return fit_assay(assay, FitConfig(custom_bounds=DBA_RECOVERY_BOUNDS)), Q_(y, 'au'), assay


class TestDBAEndToEnd:
    def test_clean_round_trip(self, dba_clean_result):
        result, y, assay = dba_clean_result

        assert result.r_squared > 0.999
        assert_within_tolerance(result.parameters['Ka_dye'], DBA_TRUE['Ka_dye'], CLEAN_TOL, 'Ka_dye')
        # Signal reconstruction: fitted model matches the data point-wise.
        max_rel_err = _max_rel_err(assay, result, y)
        assert max_rel_err < 0.03, f'Max point-wise relative error {max_rel_err:.2%} > 3%'

    def test_fit_result_structure(self, dba_clean_result):
        result, _, assay = dba_clean_result

        # Type and model
        assert result.assay_type == 'DBA_DtoH'
        assert result.model_name == 'equilibrium_4param'

        # Every parameter reported; the binding constant carries an interval
        # around its estimate and the signal coefficients carry none.
        rows = {r.key: r for r in summarize_parameters(result) if not r.is_log}
        assert set(rows) == set(assay.parameter_keys)
        low, high = _interval_of(result, 'Ka_dye')
        assert low < float(result.parameters['Ka_dye'].magnitude) < high
        assert all(rows[k].interval is None for k in ('I0', 'I_dye_free', 'I_dye_bound'))

        # Fit curve is a dense, sorted grid spanning the data range (smooth display curve)
        assert result.x_fit.shape == result.y_fit.shape
        assert len(result.x_fit) > len(assay.x_data)
        x_mag = result.x_fit.magnitude
        assert np.all(np.diff(x_mag) > 0)
        assert x_mag[0] == pytest.approx(assay.x_data.magnitude.min())
        assert x_mag[-1] == pytest.approx(assay.x_data.magnitude.max())

        # Conditions and the configuration snapshot
        assert 'fixed_conc' in result.conditions
        assert result.fit_config['level'] == 0.95

        # UUID and timestamp populated
        assert len(result.id) > 0
        assert len(result.timestamp) > 0


# ---------------------------------------------------------------------------
# GDA / IDA end-to-end
# ---------------------------------------------------------------------------


class TestGDAEndToEnd:
    def test_clean_round_trip(self, gda_clean):
        assay, true = _gda_assay(gda_clean)
        x, y, _ = gda_clean
        result = fit_assay(assay, FitConfig(custom_bounds=GDA_IDA_RECOVERY_BOUNDS))

        assert result.r_squared > 0.999
        assert_within_tolerance(result.parameters['Ka_guest'], true['Ka_guest'], CLEAN_TOL, 'Ka_guest')
        # Reconstruction tolerance is looser for GDA (weaker identifiability).
        max_rel_err = _max_rel_err(assay, result, y)
        assert max_rel_err < 0.10, f'Max point-wise relative error {max_rel_err:.2%} > 10%'


@pytest.fixture(scope='module')
def ida_clean_result():
    """One shared clean IDA fit, reused by the round-trip and interval tests."""
    x, y = _make_ida_data(IDA_TRUE)
    assay = IDAAssay(
        x_data=Q_(x, 'M'),
        y_data=Q_(y, 'au'),
        Ka_dye=Q_(IDA_TRUE['Ka_dye'], '1/M'),
        h0=Q_(IDA_TRUE['h0'], 'M'),
        d0=Q_(IDA_TRUE['d0'], 'M'),
    )
    return fit_assay(assay, FitConfig(custom_bounds=GDA_IDA_RECOVERY_BOUNDS)), Q_(y, 'au'), assay


class TestIDAEndToEnd:
    def test_clean_round_trip(self, ida_clean_result):
        result, y, assay = ida_clean_result

        assert result.r_squared > 0.999
        assert_within_tolerance(result.parameters['Ka_guest'], IDA_TRUE['Ka_guest'], CLEAN_TOL, 'Ka_guest')
        max_rel_err = _max_rel_err(assay, result, y)
        assert max_rel_err < 0.01, f'Max point-wise relative error {max_rel_err:.2%} > 1%'

    def test_noisy_round_trip(self, ida_noisy):
        assay, true = _ida_assay(ida_noisy)
        result = fit_assay(assay, FitConfig(custom_bounds=GDA_IDA_RECOVERY_BOUNDS))

        assert_within_tolerance(result.parameters['Ka_guest'], true['Ka_guest'], NOISY_TOL, 'Ka_guest')

    def test_the_interval_covers_the_truth_and_widens_with_the_noise(self, ida_clean_result, ida_noisy):
        """The interval states what the data leave open, so noisier data must leave more open."""
        clean_result, _, _ = ida_clean_result
        noisy_result = fit_assay(_ida_assay(ida_noisy)[0], FitConfig(custom_bounds=GDA_IDA_RECOVERY_BOUNDS))

        low, high = _interval_of(noisy_result, 'Ka_guest')
        assert low < IDA_TRUE['Ka_guest'] < high
        clean_low, clean_high = _interval_of(clean_result, 'Ka_guest')
        assert clean_low < IDA_TRUE['Ka_guest'] < clean_high
        assert (high - low) > 100 * (clean_high - clean_low)


# ---------------------------------------------------------------------------
# Stepwise 1:2 and 2:1 end-to-end
# ---------------------------------------------------------------------------


class TestStepwiseRecovery:
    """Clean-data recovery of both stepwise constants under calibrated signal bounds.

    Both constants are searched at once, so each interval is the profile of one
    with the other minimised over — the spread the trade-off between the two
    steps leaves.
    """

    def test_hg2_recovers_both_constants(self):
        x, y = _make_hg2_data(HG2_TRUE)
        assay = HG2Assay(x_data=Q_(x, 'M'), y_data=Q_(y, 'au'), h0=Q_(HG2_TRUE['h0'], 'M'))
        result = fit_assay(assay, FitConfig(custom_bounds=HG2_NEAR_BOUNDS, per_replica=False))

        assert_within_tolerance(result.parameters['Ka_HG'], HG2_TRUE['Ka_HG'], CLEAN_TOL, 'Ka_HG')
        assert_within_tolerance(result.parameters['Ka_HG2'], HG2_TRUE['Ka_HG2'], CLEAN_TOL, 'Ka_HG2')
        for key in ('Ka_HG', 'Ka_HG2'):
            low, high = _interval_of(result, key)
            assert low <= HG2_TRUE[key] <= high

    def test_h2g_recovers_both_constants(self):
        x, y = _make_h2g_data(H2G_TRUE)
        assay = H2GAssay(x_data=Q_(x, 'M'), y_data=Q_(y, 'au'), h0=Q_(H2G_TRUE['h0'], 'M'))
        result = fit_assay(assay, FitConfig(custom_bounds=H2G_NEAR_BOUNDS, per_replica=False))

        assert_within_tolerance(result.parameters['Ka_HG'], H2G_TRUE['Ka_HG'], CLEAN_TOL, 'Ka_HG')
        assert_within_tolerance(result.parameters['Ka_H2G'], H2G_TRUE['Ka_H2G'], CLEAN_TOL, 'Ka_H2G')
        for key in ('Ka_HG', 'Ka_H2G'):
            low, high = _interval_of(result, key)
            assert low <= H2G_TRUE[key] <= high


# ---------------------------------------------------------------------------
# Bounds that hold no fit
# ---------------------------------------------------------------------------


class TestBoundsFarFromTheTruth:
    def test_a_ka_box_far_from_the_truth_fits_its_edge_and_says_the_data_reject_it(self, dba_clean):
        """The box is the user's claim about Ka; the fit stays inside it and the interval shows it fails."""
        assay, _ = _dba_assay(dba_clean)
        wrong_bounds = {**DBA_RECOVERY_BOUNDS, 'Ka_dye': (Q_(1e-15, '1/M'), Q_(1e-14, '1/M'))}

        result = fit_assay(assay, FitConfig(custom_bounds=wrong_bounds))

        assert 1e-15 <= float(result.parameters['Ka_dye'].magnitude) <= 1e-14
        assert result.r_squared < 0.9  # no binding constant in that box describes the titration
        low, high = _interval_of(result, 'Ka_dye')
        # Nothing in the box is rejected relative to the (equally bad) best fit,
        # so the interval is the whole box and open on both sides.
        row = next(r for r in summarize_parameters(result) if r.key == 'Ka_dye' and not r.is_log)
        assert (low, high) == (1e-15, 1e-14)
        assert row.interval_open == (True, True)


# ---------------------------------------------------------------------------
# The entered inputs as constrained nuisance parameters
# ---------------------------------------------------------------------------


def _ida_replicates(h0_factor: float, n_points: int = 12, noise: float = 0.005, seed: int = 5):
    """Three IDA replicates of the ground truth, with the host concentration entered *h0_factor* times too high."""
    x, y = _make_ida_data(IDA_TRUE, n_points=n_points)
    rng = np.random.default_rng(seed)
    signals = np.vstack([y + rng.normal(0.0, noise * np.ptp(y), y.size) for _ in range(3)])
    ms = MeasurementSet(concentrations=x, signals=signals, replica_ids=('a', 'b', 'c'))
    conditions = {
        'Ka_dye': Q_(IDA_TRUE['Ka_dye'], '1/M'),
        'h0': Q_(IDA_TRUE['h0'] * h0_factor, 'M'),
        'd0': Q_(IDA_TRUE['d0'], 'M'),
    }
    return ms, conditions


class TestInputsFreeWithinTheirUncertainty:
    """A fit whose entered inputs are only as exact as they were stated to be.

    The host concentration is entered 8 % too high, which the fit can only
    absorb by raising Ka.
    """

    @pytest.fixture(scope='class')
    def wrong_h0(self):
        return _ida_replicates(h0_factor=1.08)

    @pytest.fixture(scope='class')
    def uncertain(self, wrong_h0):
        """That data fitted with the host stock stated to 10 % and the titrant to 3 %."""
        ms, conditions = wrong_h0
        specs = {'h0': InputSpec.sigma_pct(10), TITRANT: InputSpec.sigma_pct(3)}
        config = FitConfig(custom_bounds=GDA_IDA_RECOVERY_BOUNDS, per_replica=False, errors=ErrorModel(specs=specs))
        return fit_measurement_set(ms, IDAAssay, conditions, config)

    def test_the_replicates_give_the_scatter_the_misfit_is_judged_against(self, uncertain):
        """Three replicates give the scatter the misfit is judged against."""
        diagnostics = uncertain.diagnostics
        # n - p against (m - 1)(n - 2): 12 points, 3 parameters the data
        # determine, and the scatter of three replicates about their own line
        # in the mean curve, which the line costs two points and the mean one
        # replicate.
        assert diagnostics.conditional_misfit.dof == (12 - 3, 2 * 10)
        # The point weights come from the noise law these replicates show, so
        # the p-value is simulated.
        assert diagnostics.conditional_misfit.reference == 'bootstrap'

    def test_with_the_inputs_entered_as_exact_the_misfit_is_the_models_own(self, wrong_h0):
        """Nothing may move, so the same misfit is reported and no shift can explain it."""
        ms, conditions = wrong_h0
        result = fit_measurement_set(
            ms, IDAAssay, conditions, FitConfig(custom_bounds=GDA_IDA_RECOVERY_BOUNDS, per_replica=False)
        )

        assert result.input_shifts == {}
        assert result.diagnostics.misfit is result.diagnostics.conditional_misfit
        assert result.diagnostics.conflict is None

    def test_a_fit_that_moved_no_input_reports_one_interval_twice_over(self, ida_clean):
        """With nothing free to move the two fits are one fit, down to the interval object."""
        assay, _ = _ida_assay(ida_clean)
        result = fit_assay(assay, FitConfig(custom_bounds=GDA_IDA_RECOVERY_BOUNDS))

        assert result.intervals['Ka_guest'] is result.conditional.intervals['Ka_guest']
        assert result.parameters == result.conditional.parameters
        assert (result.rmse, result.r_squared) == (result.conditional.rmse, result.conditional.r_squared)
        # One signal and no replicates: the residuals are all there is to test the model with.
        x, y, true = ida_clean
        noisy = Q_(y.magnitude + np.random.default_rng(2).normal(0.0, 0.01 * np.ptp(y.magnitude), y.size), 'au')
        tested = fit_assay(
            _ida_assay((x, noisy, true))[0], FitConfig(custom_bounds=GDA_IDA_RECOVERY_BOUNDS)
        ).diagnostics
        assert tested.conditional_misfit.kind == 'runs' and 'misfit' not in tested.skipped

    def test_the_inputs_are_whichever_ones_the_assay_has(self, gda_clean):
        """Nothing here knows an assay by name: a GDA states a guest stock, and that is what moves.

        The guest stock is entered 10 % too high and stated to 10 %. Its
        uncertainty leaves more room for Ka than holding it exact does, which
        is what a wider interval around the same truth says.
        """
        x, y, true = gda_clean
        noisy = Q_(y.magnitude + np.random.default_rng(3).normal(0.0, 0.005 * np.ptp(y.magnitude), y.size), 'au')
        assay = GDAAssay(
            x_data=x,
            y_data=noisy,
            Ka_dye=Q_(true['Ka_dye'], '1/M'),
            h0=Q_(true['h0'], 'M'),
            g0=Q_(true['g0'] * 1.1, 'M'),
        )
        config = FitConfig(
            custom_bounds=GDA_IDA_RECOVERY_BOUNDS,
            per_replica=False,
            errors=ErrorModel(specs={'g0': InputSpec.sigma_pct(10)}),
        )

        result = fit_assay(assay, config)

        assert set(result.input_shifts) == {'g0'}
        low, high = _interval_of(result, 'Ka_guest')
        assert low < true['Ka_guest'] < high
        conditional = result.conditional.intervals['Ka_guest']
        assert (low, high) != (conditional.low, conditional.high)
        assert np.log10(high / low) > np.log10(conditional.high / conditional.low)


class TestInputsTooFreeForTheData:
    """A fit that cannot be made with the inputs as free as they were stated to be is refused, not quietly narrowed."""

    @staticmethod
    def _assay() -> IDAAssay:
        """The IDA ground truth at six points: a signal the inputs really do act on."""
        x, y = _make_ida_data(IDA_TRUE, n_points=6)
        return _ida_assay((Q_(x, 'M'), Q_(y, 'au'), IDA_TRUE))[0]

    _LABELS = {'h0': '[Host]₀', 'd0': '[Dye]₀', TITRANT: 'Guest (titrant)'}

    def test_too_few_points_for_the_model_and_the_ranges_is_refused_and_names_the_inputs(self):
        """Six points, three parameters and three inputs free within a range leave nothing to judge Ka by."""
        config = FitConfig(
            per_replica=False,
            errors=ErrorModel(
                specs={
                    'h0': InputSpec.interval_pct(-20, 20),
                    'd0': InputSpec.interval_pct(-20, 20),
                    TITRANT: InputSpec.interval_pct(-5, 5),
                }
            ),
            input_labels=self._LABELS,
        )

        with pytest.raises(ValueError, match='too few to fit this model') as refused:
            fit_assay(self._assay(), config)

        message = str(refused.value)
        assert '[Host]₀' in message and 'Guest (titrant)' in message
        assert 'Input uncertainty' in message, 'the message has to say where to change it'
        assert 'h0' not in message, 'a message shows the labels the panel writes, never a dict key'

    def test_inputs_the_data_determine_take_the_same_room_and_the_fit_is_refused(self):
        """Falling back to the interval that holds the inputs exact would report a claim nobody asked for.

        Four inputs stated to 50 % are free enough that the data, not the
        stated uncertainty, decide where they go: they use up what the six
        points had left to judge Ka by.
        """
        specs = {key: InputSpec.sigma_pct(50) for key in ('h0', 'd0', 'Ka_dye', TITRANT)}
        config = FitConfig(per_replica=False, errors=ErrorModel(specs=specs), input_labels=self._LABELS)

        with pytest.raises(ValueError, match='too few to fit this model'):
            fit_assay(self._assay(), config)

        # The same data fit once the inputs are held as entered, so the refusal is about them.
        assert fit_assay(self._assay(), FitConfig(per_replica=False)).intervals['Ka_guest'] is not None


# ---------------------------------------------------------------------------
# Tests the data cannot carry
# ---------------------------------------------------------------------------


def _noise_free_assays():
    """One noise-free titration of every binding model the app registers, with its recovery bounds."""
    dba_x, dba_y = _make_dba_data(DBA_TRUE, n_points=12)
    ida_x, ida_y = _make_ida_data(IDA_TRUE, n_points=12)
    hg2_x, hg2_y = _make_hg2_data(HG2_TRUE)
    h2g_x, h2g_y = _make_h2g_data(H2G_TRUE)
    return {
        'DBA': (
            DBAAssay(
                x_data=Q_(dba_x, 'M'), y_data=Q_(dba_y, 'au'), fixed_conc=Q_(DBA_TRUE['fixed_conc'], 'M'), mode='DtoH'
            ),
            DBA_RECOVERY_BOUNDS,
        ),
        'IDA': (_ida_assay((Q_(ida_x, 'M'), Q_(ida_y, 'au'), IDA_TRUE))[0], GDA_IDA_RECOVERY_BOUNDS),
        'HG2': (
            HG2Assay(x_data=Q_(hg2_x, 'M'), y_data=Q_(hg2_y, 'au'), h0=Q_(HG2_TRUE['h0'], 'M')),
            HG2_NEAR_BOUNDS,
        ),
        'H2G': (
            H2GAssay(x_data=Q_(h2g_x, 'M'), y_data=Q_(h2g_y, 'au'), h0=Q_(H2G_TRUE['h0'], 'M')),
            H2G_NEAR_BOUNDS,
        ),
    }


class TestDataWithoutScatter:
    """Data with no noise carry nothing to judge a curve against, so no misfit test is run on them.

    A noise-free titration leaves the residual of the search's own resolution,
    1e-12 to 1e-8 of the signal's spread; its signs are those of where the
    search stopped, and a runs test on them rejects a model that is exact.
    Identical replicates leave a pure error of zero, over which the lack-of-fit
    ratio is infinite. Neither is evidence against the model: the verdict is
    that nothing was found, and the skipped test is named with its reason.
    """

    @pytest.mark.parametrize('name', ['DBA', 'IDA', 'HG2', 'H2G'])
    def test_a_noise_free_titration_is_consistent_with_its_misfit_test_skipped(self, name):
        assay, bounds = _noise_free_assays()[name]
        diagnostics = fit_assay(assay, FitConfig(custom_bounds=bounds, per_replica=False)).diagnostics
        assert diagnostics.verdict is Verdict.CONSISTENT
        assert diagnostics.misfit is None and diagnostics.conditional_misfit is None
        assert diagnostics.skipped == {'misfit': 'no_scatter', 'conflict': 'no_uncertainty'}

    def test_identical_replicates_are_consistent_with_the_lack_of_fit_test_skipped(self):
        x, y = _make_ida_data(IDA_TRUE, n_points=12)
        ms = MeasurementSet(concentrations=x, signals=np.vstack([y, y, y]), replica_ids=('a', 'b', 'c'))
        conditions = {k: Q_(IDA_TRUE[k], u) for k, u in (('Ka_dye', '1/M'), ('h0', 'M'), ('d0', 'M'))}
        config = FitConfig(custom_bounds=GDA_IDA_RECOVERY_BOUNDS, per_replica=False)
        diagnostics = fit_measurement_set(ms, IDAAssay, conditions, config).diagnostics
        assert diagnostics.verdict is Verdict.CONSISTENT and diagnostics.misfit is None
        assert diagnostics.skipped['misfit'] == 'no_scatter'

    def test_a_titration_with_too_few_points_for_the_runs_test_says_so(self):
        """Five points and three fitted parameters leave two residual degrees of freedom, below the three the
        runs test needs."""
        x, y = _make_ida_data(IDA_TRUE, n_points=5)
        noisy = y + np.random.default_rng(4).normal(0.0, 0.01 * np.ptp(y), y.size)
        assay = _ida_assay((Q_(x, 'M'), Q_(noisy, 'au'), IDA_TRUE))[0]
        diagnostics = fit_assay(assay, FitConfig(custom_bounds=GDA_IDA_RECOVERY_BOUNDS)).diagnostics
        assert diagnostics.misfit is None and diagnostics.skipped['misfit'] == 'too_few_dof'
        assert diagnostics.verdict is Verdict.CONSISTENT


# ---------------------------------------------------------------------------
# A binding constant the data do not limit
# ---------------------------------------------------------------------------


class TestWeakBinding:
    """Ka·c of 0.05 at the top of the titration: the data put no lower limit on Ka, and the fit runs to the bottom
    of its box.

    Where the search stopped is not an estimate. The rows every display renders
    from say so, on both of the constant's rows, and a replicate whose own fit
    ran to an edge is left out of the replicate statistics.
    """

    @pytest.fixture(scope='class')
    def weak(self):
        true = dict(DBA_TRUE, Ka_dye=1e3)
        x, y = _make_dba_data(true, n_points=15, mode='HtoD')
        signals = np.vstack([y + np.random.default_rng(30 + i).normal(0, 0.01 * np.abs(y)) for i in range(3)])
        ms = MeasurementSet(concentrations=x, signals=signals, replica_ids=('a', 'b', 'c'))
        return ms, {'fixed_conc': Q_(true['fixed_conc'], 'M'), 'mode': 'HtoD'}

    @pytest.fixture(scope='class')
    def fits(self, weak):
        """The fit of the average and the per-replicate fit of that data, by replicate mode."""
        ms, conditions = weak
        return {
            mode: fit_measurement_set(ms, DBAAssay, conditions, FitConfig(per_replica=mode)) for mode in (False, True)
        }

    @pytest.mark.parametrize('per_replica', [False, True], ids=['average', 'per-replicate'])
    def test_an_estimate_on_the_lower_edge_is_flagged_and_its_interval_is_open_below(self, fits, per_replica):
        result = fits[per_replica]
        rows = [r for r in summarize_parameters(result) if r.key == 'Ka_dye']
        assert {(r.estimate_at_bound, r.interval_open) for r in rows} == {('low', (True, False))}
        assert all(r.estimate_at_bound == '' for r in summarize_parameters(result) if r.key != 'Ka_dye')
        # The upper end is a real limit, far above the edge the search stopped on.
        assert 1e2 < result.intervals['Ka_dye'].high < 1e5

    def test_replicate_statistics_leave_out_the_replicate_whose_own_fit_ran_to_the_edge(self, fits):
        result = fits[True]
        own = [float(fit.parameters['Ka_dye'].magnitude) for fit in result.replica_fits]
        edge = [ka for ka in own if ka <= 1e-8 * (1 + 1e-6)]
        assert len(edge) == 1, 'one replicate of this dataset runs to the edge on its own'
        row = next(r for r in summarize_parameters(result) if r.key == 'Ka_dye' and not r.is_log)
        kept = sorted(ka for ka in own if ka not in edge)
        assert row.replicates_at_bound == 1
        assert (row.replicates['min'], row.replicates['max']) == (kept[0], kept[-1])


@pytest.mark.parametrize('per_replica', [False, True], ids=['average', 'per-replicate'])
def test_a_real_fit_survives_its_results_file(per_replica):
    """What the pipeline itself writes into a fit result, noise law, weights and replicate fits included,
    reads back from strict JSON field for field and is written again as the same text.

    The property of ``tests/unit/test_round_trip_properties.py`` draws records by hand; this one holds the
    fields only a real fit fills (a numpy scalar in the metadata, say).
    """
    x, y = _make_ida_data(IDA_TRUE, noise_frac=0.0)
    rng = np.random.default_rng(3)
    signals = y + rng.normal(0.0, 0.01 * np.abs(y) + 20.0, size=(3, y.size))
    ms = MeasurementSet(x, signals, ('a', 'b', 'c'))
    conditions = {k: Q_(IDA_TRUE[k], u) for k, u in (('Ka_dye', '1/M'), ('h0', 'M'), ('d0', 'M'))}
    result = fit_measurement_set(ms, IDAAssay, conditions, FitConfig(per_replica=per_replica))
    assert result.noise is not None and (result.replica_fits is not None) is per_replica

    text = json.dumps(result.to_dict(), allow_nan=False)
    read = FitResult.from_dict(json.loads(text))

    assert_same_record(read, replace(result, aware=None))
    assert json.dumps(read.to_dict(), allow_nan=False) == text
