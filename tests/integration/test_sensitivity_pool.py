"""A sensitivity run spread over real worker processes reports what the serial run does.

Each test starts a genuine process pool, which costs about a second before the first
fit: the fast layer runs the same analyses serially (``tests/unit/test_sensitivity.py``).
"""

import numpy as np
import pytest

import core.pipeline.sensitivity as sens
from core.assays.ida import IDAAssay
from core.data_processing.measurement_set import MeasurementSet
from core.pipeline.fit_pipeline import FitConfig
from core.pipeline.inputs import TITRANT, ErrorModel, InputSpec, perturbable_inputs
from core.pipeline.sensitivity import SensitivityConfig, SensitivityMode, estimated_fit_count, run_sensitivity
from tests.conftest import GDA_IDA_RECOVERY_BOUNDS, IDA_TRUE, _make_ida_data
from tests.unit.test_sensitivity import _IDA_CONDITIONS, _cost_config, _use_small_design


@pytest.fixture
def ida_setup():
    """(ms, assay_cls, conditions, fit_config) for a clean IDA sensitivity run."""
    x, y = _make_ida_data(IDA_TRUE, n_points=20)
    ms = MeasurementSet(concentrations=x, signals=y.reshape(1, -1), replica_ids=('r0',))
    return ms, IDAAssay, dict(_IDA_CONDITIONS), FitConfig(custom_bounds=GDA_IDA_RECOVERY_BOUNDS)


def test_the_advertised_fit_count_matches_the_fits_the_pool_runs(ida_setup):
    """Counted from the progress reports, which the run makes in this process for every fit a worker finishes."""
    ms, assay_cls, conditions, fit_config = ida_setup
    cfg = _cost_config()
    reports: list[tuple[int, int]] = []

    run_sensitivity(
        ms,
        assay_cls,
        conditions,
        fit_config,
        cfg,
        progress=lambda done, total: reports.append((done, total)),
        max_workers=2,
    )

    expected = estimated_fit_count(cfg, len(perturbable_inputs(conditions))) + 1  # perturbations + the baseline
    assert len(reports) == expected
    assert reports[-1] == (expected, expected)


def _assert_identical(a, b) -> None:
    """Every reported number of two SOBOL results is bit-identical."""
    for field in ('sobol_s1', 'sobol_st', 'sobol_s1_ci', 'sobol_st_ci'):
        assert getattr(a, field) == getattr(b, field), field
    assert a.sample_offsets_pct.keys() == b.sample_offsets_pct.keys()
    for key in a.sample_offsets_pct:
        assert np.array_equal(a.sample_offsets_pct[key], b.sample_offsets_pct[key])
    assert np.array_equal(a.sample_ka['Ka_guest'], b.sample_ka['Ka_guest'], equal_nan=True)
    assert np.array_equal(a.sample_r2, b.sample_r2, equal_nan=True)
    assert (a.n_success, a.n_total) == (b.n_success, b.n_total)
    assert a.sample_params.keys() == b.sample_params.keys()
    for key in a.sample_params:
        assert np.array_equal(a.sample_params[key], b.sample_params[key], equal_nan=True)
    assert a.degenerate_keys == b.degenerate_keys
    assert a.sobol_rows_left_out == b.sobol_rows_left_out
    assert a.baseline_fit.parameters == b.baseline_fit.parameters
    assert a.baseline_fit.r_squared == b.baseline_fit.r_squared


def test_parallel_and_serial_produce_the_same_answer(ida_setup, monkeypatch):
    """Spreading the fits over processes must not change the result.

    A perturbation has one fit, so the outcome cannot depend on which worker
    happened to run it or in what order the results came back. Twenty-four
    perturbations clear the minimum batch size, so the worker pool really runs,
    and four scrambles give every index a finite interval to compare.
    """
    _use_small_design(monkeypatch, 4)
    ms, assay_cls, conditions, fit_config = ida_setup
    cfg = SensitivityConfig(
        mode=SensitivityMode.SOBOL,
        n_samples=8,
        errors=ErrorModel(specs={TITRANT: InputSpec.sigma_pct(5.0)}),
        seed=21,
    )
    assert estimated_fit_count(cfg, 4) >= sens._PARALLEL_MIN_JOBS

    serial = run_sensitivity(ms, assay_cls, conditions, fit_config, cfg, max_workers=1)
    parallel = run_sensitivity(ms, assay_cls, conditions, fit_config, cfg, max_workers=2)

    assert np.all(np.isfinite(list(serial.sobol_s1_ci['Ka_guest'][TITRANT])))
    _assert_identical(serial, parallel)
