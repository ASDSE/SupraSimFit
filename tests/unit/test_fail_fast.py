"""Fail-fast contract tests.

Verify that assay constructors and the fit reject invalid inputs immediately
with clear error messages, rather than silently corrupting.
"""

import numpy as np
import pytest

from core.assays.dba import DBAAssay
from core.assays.gda import GDAAssay
from core.assays.ida import IDAAssay
from core.data_processing.measurement_set import MeasurementSet
from core.pipeline.fit_pipeline import FitConfig, fit_assay, fit_measurement_set_per_replica
from core.units import Q_
from tests.conftest import IDA_TRUE, _make_ida_data


class TestGDAFailFast:
    """GDA constructor rejects invalid inputs."""

    def _valid_kwargs(self):
        return dict(
            x_data=Q_(np.linspace(0, 10e-6, 5), 'M'),
            y_data=Q_(np.ones(5), 'au'),
            Ka_dye=Q_(1e6, '1/M'),
            h0=Q_(10e-6, 'M'),
            g0=Q_(5e-6, 'M'),
        )

    def test_missing_ka_dye_raises(self):
        kw = self._valid_kwargs()
        del kw['Ka_dye']
        with pytest.raises(ValueError, match='Ka_dye is required'):
            GDAAssay(**kw)

    def test_missing_h0_raises(self):
        kw = self._valid_kwargs()
        del kw['h0']
        with pytest.raises(ValueError, match='h0 is required'):
            GDAAssay(**kw)

    def test_missing_g0_raises(self):
        kw = self._valid_kwargs()
        del kw['g0']
        with pytest.raises(ValueError, match='g0 is required'):
            GDAAssay(**kw)

    def test_negative_ka_dye_raises(self):
        kw = self._valid_kwargs()
        kw['Ka_dye'] = Q_(-1e6, '1/M')
        with pytest.raises(ValueError, match='Ka_dye must be positive'):
            GDAAssay(**kw)

    def test_zero_h0_raises(self):
        kw = self._valid_kwargs()
        kw['h0'] = Q_(0.0, 'M')
        with pytest.raises(ValueError, match='h0.*must be positive'):
            GDAAssay(**kw)

    def test_negative_g0_raises(self):
        kw = self._valid_kwargs()
        kw['g0'] = Q_(-1e-6, 'M')
        with pytest.raises(ValueError, match='g0.*must be positive'):
            GDAAssay(**kw)

    def test_zero_g0_is_accepted(self):
        """g0 = 0 is legal, unlike h0 and Ka_dye.

        It is the no-competitor limit in which GDA reduces to DBA — the case
        ``test_gda_g0_zero_matches_dba`` relies on. Tightening the check to
        ``<= 0`` would make that limit unreachable through the assay.
        """
        kw = self._valid_kwargs()
        kw['g0'] = Q_(0.0, 'M')
        assay = GDAAssay(**kw)
        assert assay.g0.magnitude == 0.0

    def test_mismatched_data_shapes_raises(self):
        kw = self._valid_kwargs()
        kw['y_data'] = Q_(np.ones(3), 'au')  # Different length than x_data
        with pytest.raises(ValueError, match='same shape'):
            GDAAssay(**kw)


class TestIDAFailFast:
    """IDA constructor rejects invalid inputs."""

    def _valid_kwargs(self):
        return dict(
            x_data=Q_(np.linspace(0, 10e-6, 5), 'M'),
            y_data=Q_(np.ones(5), 'au'),
            Ka_dye=Q_(1e6, '1/M'),
            h0=Q_(10e-6, 'M'),
            d0=Q_(1e-6, 'M'),
        )

    def test_missing_ka_dye_raises(self):
        kw = self._valid_kwargs()
        del kw['Ka_dye']
        with pytest.raises(ValueError, match='Ka_dye is required'):
            IDAAssay(**kw)

    def test_missing_h0_raises(self):
        kw = self._valid_kwargs()
        del kw['h0']
        with pytest.raises(ValueError, match='h0 is required'):
            IDAAssay(**kw)

    def test_missing_d0_raises(self):
        kw = self._valid_kwargs()
        del kw['d0']
        with pytest.raises(ValueError, match='d0 is required'):
            IDAAssay(**kw)

    def test_negative_ka_dye_raises(self):
        kw = self._valid_kwargs()
        kw['Ka_dye'] = Q_(-1.0, '1/M')
        with pytest.raises(ValueError, match='Ka_dye must be positive'):
            IDAAssay(**kw)

    def test_zero_d0_raises(self):
        kw = self._valid_kwargs()
        kw['d0'] = Q_(0.0, 'M')
        with pytest.raises(ValueError, match='d0.*must be positive'):
            IDAAssay(**kw)


class TestDBAFailFast:
    """DBA constructor rejects invalid inputs."""

    def _valid_kwargs(self):
        return dict(
            x_data=Q_(np.linspace(0, 10e-6, 5), 'M'),
            y_data=Q_(np.ones(5), 'au'),
            fixed_conc=Q_(10e-6, 'M'),
            mode='DtoH',
        )

    def test_missing_fixed_conc_raises(self):
        kw = self._valid_kwargs()
        del kw['fixed_conc']
        with pytest.raises(ValueError, match='fixed_conc is required'):
            DBAAssay(**kw)

    def test_negative_fixed_conc_raises(self):
        kw = self._valid_kwargs()
        kw['fixed_conc'] = Q_(-1e-6, 'M')
        with pytest.raises(ValueError, match='fixed_conc must be positive'):
            DBAAssay(**kw)

    def test_invalid_mode_raises(self):
        kw = self._valid_kwargs()
        kw['mode'] = 'invalid'
        with pytest.raises(ValueError, match='mode must be'):
            DBAAssay(**kw)


class TestFitRefusals:
    """The fit refuses what it cannot do, in words that name the input and the fix.

    Each refusal replaces a number the app would otherwise have to invent: a
    binding constant with no speciation, a confidence interval with no degrees
    of freedom, a search range that is not a range of binding constants.
    """

    def _ida_assay(self, n_points: int = 15, cls=IDAAssay):
        x = np.linspace(0, 50e-6, n_points)
        return cls(
            x_data=Q_(x, 'M'),
            y_data=Q_(np.linspace(3000.0, 500.0, n_points), 'au'),
            Ka_dye=Q_(5e5, '1/M'),
            h0=Q_(10e-6, 'M'),
            d0=Q_(5e-6, 'M'),
        )

    def test_a_model_with_no_solution_anywhere_in_the_bounds_is_refused(self):
        """A binding constant the model returns no speciation for has no fit at all.

        The speciation is stubbed out so the refusal is pinned on the sentinel
        itself rather than on where one arithmetic happens to give out.
        """

        class UnsolvableIDA(IDAAssay):
            def species(self, params):
                return {k: np.full(self.n_points, np.nan) for k in ('H', 'D', 'G', 'HD', 'HG')}

        with pytest.raises(ValueError, match='no solution at any association constant'):
            fit_assay(self._ida_assay(cls=UnsolvableIDA))

    def test_too_few_points_to_judge_the_fit_is_refused_with_the_counts(self):
        """Three points and four parameters leave nothing to measure a confidence interval by."""
        with pytest.raises(ValueError, match='too few to judge'):
            fit_assay(self._ida_assay(n_points=3))

    @pytest.mark.parametrize(
        'bounds, says',
        [
            ((0.0, 1e12), 'lower bound 0 M⁻¹ under Binding model'),
            ((-1e6, 1e12), 'lower bound -1e\\+06 M⁻¹ under Binding model'),
            ((1e9, 1e6), 'lower bound of 1×10⁹ M⁻¹ above its upper bound of 1×10⁶ M⁻¹'),
        ],
        ids=['zero', 'negative', 'inverted'],
    )
    def test_ka_bounds_that_are_not_a_range_of_binding_constants_are_refused_by_the_value_entered(self, bounds, says):
        """The refusal names the bound as the user entered it, in the panel's words and units."""
        lo, hi = bounds
        config = FitConfig(custom_bounds={'Ka_guest': (Q_(lo, '1/M'), Q_(hi, '1/M'))})

        with pytest.raises(ValueError, match=says) as refused:
            fit_assay(self._ida_assay(), config)
        assert 'Ka_guest' not in str(refused.value)


class TestPerReplicateRefusals:
    """A per-replicate fit refuses a replicate set it cannot fit, before any fit is made."""

    _CONDITIONS = {
        'Ka_dye': Q_(IDA_TRUE['Ka_dye'], '1/M'),
        'h0': Q_(IDA_TRUE['h0'], 'M'),
        'd0': Q_(IDA_TRUE['d0'], 'M'),
    }

    @staticmethod
    def _replicates(n: int) -> MeasurementSet:
        """*n* IDA replicates of the ground truth with 2 % noise."""
        x, _ = _make_ida_data(IDA_TRUE)
        signals = np.stack(
            [_make_ida_data(IDA_TRUE, noise_frac=0.02, rng=np.random.default_rng(seed))[1] for seed in range(n)]
        )
        return MeasurementSet(concentrations=x, signals=signals, replica_ids=tuple(f'r{i}' for i in range(n)))

    def test_a_replicate_with_no_signal_variation_is_refused_by_name(self):
        """It says nothing about Ka, and its scatter is the weight of every other replicate."""
        ms = self._replicates(3)
        signals = np.array(ms.signals, dtype=np.float64)
        signals[1] = 0.0
        ms = MeasurementSet(concentrations=ms.concentrations, signals=signals, replica_ids=ms.replica_ids)

        with pytest.raises(ValueError, match='r1'):
            fit_measurement_set_per_replica(ms, IDAAssay, self._CONDITIONS, FitConfig(per_replica=True))

    def test_no_active_replicate_is_refused(self):
        ms = self._replicates(2)
        for rid in ms.replica_ids:
            ms.set_active(rid, False)

        with pytest.raises(ValueError, match='Switch at least one on'):
            fit_measurement_set_per_replica(ms, IDAAssay, self._CONDITIONS, FitConfig(per_replica=True))
