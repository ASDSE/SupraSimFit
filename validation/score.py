"""One stored row per (scenario, seed): the fit the application performs, scored against the truth.

Every row goes through the calls the interface makes —
:func:`~core.pipeline.fit_pipeline.fit_measurement_set` on a
:class:`~core.data_processing.measurement_set.MeasurementSet` built from the
entered titrant series and the measured replicates — so what is scored is what
ships. The row holds the truth, both intervals, where the fit put the inputs,
what the diagnostics say, and the wall time of the fit.

A fit the application refuses is stored with its message and counted as
refused; anything else that escapes is stored with its type and counted as an
error. Neither is dropped, and both are shown by ``python -m validation tables``.
"""

from __future__ import annotations

import time
from typing import Any, Callable

import numpy as np

from core.assays import ASSAY_CLASSES
from core.assays.registry import AssayType
from core.data_processing.measurement_set import MeasurementSet
from core.pipeline.fit_pipeline import FitConfig, FitResult, fit_measurement_set, fit_measurement_set_per_replica
from core.pipeline.profile import JointRegion, fit_profile
from core.pipeline.reporting import reports_conditional
from core.pipeline.varpro import FitRefused, KaInterval, Projection
from core.units import Q_
from validation.generate import Dataset, dataset
from validation.scenarios import Scenario

__all__ = ['guard', 'interval_facts', 'joint_region_row', 'region_excess', 'score', 'score_replicates']


def guard(work) -> dict[str, Any]:
    """Run *work* and turn a refusal or an unexpected exception into row fields.

    A :class:`~core.pipeline.varpro.FitRefused` and a ``ValueError`` are the
    application's own way of declining a fit — bounds that hold no solution,
    too few points for the parameters, an uncertainty it cannot read — and are
    stored as ``refused`` with the message a user would see. Anything else is
    stored as ``error`` with its type, which is a defect to chase rather than a
    result.
    """
    try:
        return {**work(), 'refused': None, 'error': None}
    except (FitRefused, ValueError) as refusal:
        return {'refused': f'{type(refusal).__name__}: {refusal}', 'error': None}
    except Exception as failure:  # noqa: BLE001 - a row records what went wrong instead of ending the run
        return {'refused': None, 'error': f'{type(failure).__name__}: {failure}'}


def interval_facts(
    interval: KaInterval | None,
    truth: float,
    estimate: float,
    accepts: Callable[[float], bool] | None = None,
) -> dict[str, Any]:
    """What one interval says about one binding constant.

    ``covers`` is whether the interval accepts the truth. For a connected
    interval that is the truth lying between the edges. A split interval spans
    a gap of Ka values the fit rejects, so there *accepts* — the profile the
    interval was cut from, asked at one Ka — decides, and the truth in the gap
    is recorded as not covered.

    Parameters
    ----------
    interval : KaInterval or None
        The interval; ``None`` where the fit carries none for this constant.
    truth : float
        True Ka in 1/M.
    estimate : float
        The fit's own Ka in 1/M.
    accepts : Callable[[float], bool], optional
        Whether the profile accepts a Ka. Consulted only for a split
        interval; without it a split interval is scored on its edges.

    Returns
    -------
    dict
        ``covers``, ``width`` in decades of Ka, the ``open``/``split``/
        ``limited`` flags, ``open_low`` — the lower side runs to the Ka bound —
        and the two edges, with ``estimate`` beside them, ``one_step_p``, the
        p-value of the one-step model the second constant of a two-step model
        is tested against (``None`` for every other constant), and
        ``inflation``, the factor the interval's cut-off was widened by
        (exactly 1 where nothing widened it). ``None`` fields where there is no
        interval.
    """
    if interval is None:
        return {
            'covers': None,
            'width': None,
            'open': None,
            'open_low': None,
            'split': None,
            'limited': None,
            'estimate': estimate,
            'one_step_p': None,
            'inflation': None,
        }
    covers = bool(interval.low <= truth <= interval.high)
    if covers and interval.split and accepts is not None:
        covers = bool(accepts(truth))
    return {
        'covers': covers,
        'width': float(np.log10(interval.high / interval.low)),
        'open': bool(interval.open_low or interval.open_high),
        'open_low': bool(interval.open_low),
        'split': bool(interval.split),
        'limited': bool(interval.limited_by_low or interval.limited_by_high),
        'low': float(interval.low),
        'high': float(interval.high),
        'estimate': estimate,
        'one_step_p': interval.one_step_p,
        'inflation': float(interval.inflation),
    }


def _profile_accepts(profile) -> Callable[[float], bool]:
    """Whether the penalised profile of one binding constant accepts a Ka.

    The profile was solved on a grid and the interval cut from it, each point
    against the cut-off of its own solution (``cut``, the flat ``threshold``
    where the profile carries none); the same grid, its excess over that
    cut-off read between the nodes, answers one Ka. A Ka past the grid, or
    between two nodes the model could not be solved at, is not accepted.
    """
    grid = np.log10(profile.grid)
    cut = getattr(profile, 'cut', None)
    values = np.asarray(profile.objective, dtype=float) - (profile.threshold if cut is None else np.asarray(cut))

    def accepts(ka: float) -> bool:
        t = float(np.log10(ka))
        if not grid.size or t < grid[0] or t > grid[-1]:
            return False
        i = int(np.clip(np.searchsorted(grid, t), 1, grid.size - 1))
        left, right = values[i - 1], values[i]
        if not (np.isfinite(left) and np.isfinite(right)):
            return False
        span = grid[i] - grid[i - 1]
        value = right if span == 0 else left + (right - left) * (t - grid[i - 1]) / span
        return bool(value <= 0.0)

    return accepts


def _reported_accepts(
    data: Dataset, result: FitResult, signals: np.ndarray | None = None
) -> dict[str, Callable[[float], bool]]:
    """One acceptance test per binding constant of the reported interval: the interval's own definition.

    Where an input may move or an error of the additions is stated, the
    reported interval is cut from the penalised profile the fit carries. Where
    neither is, it is the conditional interval itself and is judged by the
    conditional test (:func:`_entered_accepts`) of the signals the fit was made
    from, *signals* where given.
    """
    if reports_conditional(result):
        entered = _entered_accepts(data, result, signals)
        return {key: entered(key) for key in result.intervals or {}}
    aware = result.aware
    return {} if aware is None else {key: _profile_accepts(profile) for key, profile in aware.profiles.items()}


def _entered_accepts(
    data: Dataset, result: FitResult, signals: np.ndarray | None = None
) -> Callable[[str], Callable[[float], bool]]:
    """A factory of acceptance tests for the interval at the inputs as entered.

    That interval is the profile interval of the entered inputs, so a
    projection of the same assay and bounds re-cuts the profile it came from,
    of *signals* where given — the average of the replicates a fit kept — and
    of the average of every replicate otherwise.
    The projection carries the point weights *result* was fitted with, and a
    Ka is judged against the cut-off of its own profile point's fit
    (:meth:`~core.pipeline.varpro.Projection.cut_off`), which steps up where
    that fit holds a signal coefficient on a bound the best fit leaves free,
    widened by the factor the interval of that constant carries: what is
    re-cut is the profile the judged interval was cut from, by the test it
    was cut with. It is built on the first call, which only a split interval
    makes.
    """
    held: dict[str, Any] = {}

    def for_key(key: str) -> Callable[[float], bool]:
        def accepts(ka: float) -> bool:
            if not held:
                projection = Projection(
                    data.assay,
                    data.assay.get_default_bounds(),
                    point_weights=result.point_weights,
                    signals=None if signals is None else signals[np.newaxis, :],
                )
                held['projection'] = projection
                held['fit'] = projection.fit()
            projection = held['projection']
            cut = projection.cut_off(held['fit'], inflation=result.conditional.intervals[key].inflation)
            _, value, fitted = projection.profile_point(key, ka)
            return bool(value <= cut(fitted))

        return accepts

    return for_key


def measurement_set(data: Dataset) -> MeasurementSet:
    """The measured data as the application loads them: the entered titrant series and every replicate."""
    return MeasurementSet(
        concentrations=data.entered_x,
        signals=data.signals,
        replica_ids=tuple(f'r{i}' for i in range(data.signals.shape[0])),
    )


def _bound_active(result, data: Dataset) -> bool:
    """Whether a signal parameter the data determine sits on a bound at the reported fit."""
    bounds = data.assay.get_default_bounds()
    units = data.assay.registry_metadata.units
    for key, value in result.parameters.items():
        if key.startswith('Ka') or key in result.degenerate_keys:
            continue
        low, high = (float(b.to(units[key]).magnitude) for b in bounds[key])
        if low == high:
            continue
        magnitude = float(value.to(units[key]).magnitude)
        if magnitude <= low or magnitude >= high:
            return True
    return False


def _weight_ratio(weights: np.ndarray | None) -> float:
    """The largest of *weights* over the smallest; exactly 1 where there are none, which is every weight one."""
    return 1.0 if weights is None else float(weights.max() / weights.min())


def _offset_floor(scenario: Scenario) -> dict[str, tuple] | None:
    """The bounds a fit of *scenario* is given beside the defaults: a floor of zero under the offset, where it states one."""
    return {'I0': (Q_(0.0, 'au'), Q_(np.inf, 'au'))} if scenario.offset_floor else None


def score(scenario: Scenario, seed: int) -> dict[str, Any]:
    """Generate one dataset, fit it as the application does, and score the fit against its truth.

    Returns
    -------
    dict
        One JSON row: ``truth`` per binding constant, ``aware`` and ``cond``
        holding :func:`interval_facts` of the reported and the conditional
        interval, ``z`` per input the fit was free to move, the diagnostics,
        and the wall time. ``refused`` or ``error`` instead of the fit's fields
        when the fit did not happen.

    A scenario that states a dilution or a shared error source carries ``err``
    as well: the signed error of log₁₀ of each binding constant, in decades,
    which is what the dilution checks report beside the coverage. A scenario
    that states an uncertainty carries ``z_true``, the standard score each
    entry error was drawn at (:attr:`~validation.generate.Dataset.entry_z`),
    which the coverage is read against beside the fit's own shifts ``z``.

    ``noise_share`` and ``noise_basis`` say what the replicates showed about
    the noise and therefore how the fit was weighted; a single titration
    carries no law and reads ``single_titration`` with a share of zero.
    ``share_set`` is the range of shares the replicates allow, which the
    interval is widened to hold for. ``weight_ratio`` is the largest weight
    the law gives at the mean signal of the replicates over its smallest —
    exactly 1 where the weights are all one, which is wherever the law does
    not weight the points; ``fit_weight_ratio`` is the same of the weights the
    fit ran with, and ``refit`` whether the law weighted the points — its 99 %
    share set excludes zero — so that the fit was made again with weights read
    off the curve of a first, unweighted fit.

    ``misfit_reference`` names what the misfit test's p-value was read against:
    for the lack-of-fit test ``'F'``, the F distribution, or ``'bootstrap'``
    where the law was estimated; ``'simulated'`` for the runs test of a single
    titration.

    ``truth``, ``z``, ``rmse``, ``r_squared``, ``noise_basis``,
    ``cond_misfit_p``, ``misfit_reference`` and ``conflict_k`` are provenance:
    they are stored so a row can be read back and questioned, and no check
    reads them today.
    """
    started = time.perf_counter()
    data = dataset(scenario, seed)

    def work() -> dict[str, Any]:
        config = FitConfig(per_replica=False, errors=scenario.error_model, custom_bounds=_offset_floor(scenario))
        fit_started = time.perf_counter()
        result = fit_measurement_set(
            measurement_set(data),
            ASSAY_CLASSES[AssayType[scenario.assay]],
            {k: v for k, v in data.conditions.items()},
            config,
        )
        t_fit = time.perf_counter() - fit_started
        truth = data.ka_truth
        conditional = result.conditional
        reported_accepts = _reported_accepts(data, result)
        entered_accepts = _entered_accepts(data, result)
        row: dict[str, Any] = {
            'truth': truth,
            'aware': {
                key: interval_facts(
                    (result.intervals or {}).get(key),
                    value,
                    float(result.parameters[key].to('1/M').magnitude),
                    reported_accepts.get(key),
                )
                for key, value in truth.items()
            },
            'cond': {
                key: interval_facts(
                    None if conditional is None else conditional.intervals.get(key),
                    value,
                    float(conditional.parameters[key].to('1/M').magnitude) if conditional else float('nan'),
                    entered_accepts(key),
                )
                for key, value in truth.items()
            },
            'z': {key: shift.z for key, shift in result.input_shifts.items()},
            'at_edge': any(shift.at_edge for shift in result.input_shifts.values()),
            'bound_active': _bound_active(result, data),
            'rmse': result.rmse,
            'r_squared': result.r_squared,
            # The noise law the replicates showed, which is what the fit was
            # weighted by: the share of the variance at the rms signal that
            # grows with the signal, and what the law was read from.
            'noise_share': None if result.noise is None else float(result.noise.share),
            'noise_basis': None if result.noise is None else result.noise.basis.value,
            'share_set': None if result.noise is None else [float(share) for share in result.noise.share_set],
            'weight_ratio': (
                None if result.noise is None else _weight_ratio(result.noise.weights(data.assay.y_data.magnitude))
            ),
            'fit_weight_ratio': _weight_ratio(result.point_weights),
            'refit': result.point_weights is not None,
            't_fit': t_fit,
        }
        if scenario.dilution is not None or scenario.shared_sources or scenario.offset is not None:
            # What a titration measured with diluted totals, or with one error
            # common to several inputs, does to the estimate itself: the signed
            # error of log10 Ka, in decades, beside the interval's coverage.
            row['err'] = {
                key: float(np.log10(float(result.parameters[key].to('1/M').magnitude) / value))
                for key, value in truth.items()
            }
        if scenario.specs or scenario.shared_sources:
            row['z_true'] = data.entry_z
        diagnostics = result.diagnostics
        misfit = None if diagnostics is None else diagnostics.misfit
        conditional_misfit = None if diagnostics is None else diagnostics.conditional_misfit
        inputs = None if diagnostics is None else diagnostics.conflict
        row.update(
            {
                'misfit_kind': None if misfit is None else misfit.kind,
                'misfit_p': None if misfit is None else misfit.p_value,
                'cond_misfit_p': None if conditional_misfit is None else conditional_misfit.p_value,
                'misfit_reference': None if misfit is None else misfit.reference,
                'conflict_p': None if inputs is None else inputs.p_value,
                'conflict_q': None if inputs is None else inputs.q,
                'conflict_k': None if inputs is None else inputs.k,
                'verdict': None if diagnostics is None else diagnostics.verdict.value,
            }
        )
        return row

    row = guard(work)
    row['t_total'] = time.perf_counter() - started
    return row


def efficiency_row(scenario: Scenario, seed: int) -> dict[str, Any]:
    """:func:`score`, and the same average of the replicates fitted with every point counted equally.

    The second fit is the engine's own projection with no weights and its
    interval at the plain F test: what the same data give where no noise law
    is read. Wherever the law does not weight the points the shipped fit is
    that fit, so the two estimates differ only on the rows the law weighted.

    Returns
    -------
    dict
        The row of :func:`score`, with ``equal`` — the facts of the unweighted
        interval of every binding constant, its estimate among them, as
        :func:`interval_facts` writes them — and ``signal_range``, the
        smallest true signal over the largest, in absolute value.
    """
    row = score(scenario, seed)
    data = dataset(scenario, seed)

    def work() -> dict[str, Any]:
        equal = Projection(data.assay, data.assay.get_default_bounds())
        fit = equal.fit()
        return {
            'equal': {
                key: interval_facts(equal.interval(key, fit), value, float(fit.ka[key]))
                for key, value in data.ka_truth.items()
            },
            'signal_range': float(np.min(np.abs(data.clean)) / np.max(np.abs(data.clean))),
        }

    found = guard(work)
    row.update({'equal': found.get('equal'), 'signal_range': found.get('signal_range')})
    return row


def score_replicates(scenario: Scenario, seed: int) -> dict[str, Any]:
    """Fit one replicated dataset replicate by replicate, as the application does, and score what it left out.

    The fit is :func:`~core.pipeline.fit_pipeline.fit_measurement_set_per_replica`,
    the call the per-replicate mode makes: every replicate's own fit, the test
    of whether they share their binding constants, and the fit of the average
    of the ones kept.

    Returns
    -------
    dict
        ``replicates`` given, ``departed`` — the ids of the replicates the
        scenario measured on shifted binding constants or at raised noise —
        ``excluded``, the ids the fit left out of the average, ``aware``
        holding :func:`interval_facts` of the reported interval, and the wall
        time.
    """
    started = time.perf_counter()
    data = dataset(scenario, seed)

    def work() -> dict[str, Any]:
        fit_started = time.perf_counter()
        result = fit_measurement_set_per_replica(
            measurement_set(data),
            ASSAY_CLASSES[AssayType[scenario.assay]],
            dict(data.conditions),
            FitConfig(per_replica=True, errors=scenario.error_model),
        )
        t_fit = time.perf_counter() - fit_started
        used = set(result.metadata['replica_ids_fit'])
        given = list(result.metadata['active_replica_ids'])
        kept = data.signals[[int(rid[1:]) for rid in sorted(used)]].mean(axis=0)
        reported_accepts = _reported_accepts(data, result, kept)
        return {
            'replicates': len(given),
            'departed': [f'r{row}' for row in (*scenario.noisy_rows, *scenario.shifted_rows)],
            'excluded': [rid for rid in given if rid not in used],
            'aware': {
                key: interval_facts(
                    (result.intervals or {}).get(key),
                    value,
                    float(result.parameters[key].to('1/M').magnitude),
                    reported_accepts.get(key),
                )
                for key, value in data.ka_truth.items()
            },
            't_fit': t_fit,
        }

    row = guard(work)
    row['t_total'] = time.perf_counter() - started
    return row


def region_excess(region: JointRegion, pair: tuple[float, float]) -> float:
    """Residual excess of the drawn region at one Ka pair, read off its grid as the region is drawn.

    The region is the set of grid cells with ``r2 >= r2_cut``, the cut-off
    taking one value per cell. In residual sum of squares, which is what the
    cut-off cuts, that reads ``(1 - r2) / (1 - r2_cut) <= 1``; this ratio is
    the surface read here. A pair inside the box takes the bilinear value of
    its cell; a pair outside the box, or in a cell the equilibrium model could
    not be solved in, is outside the region and comes back as ``nan``.

    Parameters
    ----------
    region : JointRegion
        The region the profiles were cut into.
    pair : tuple[float, float]
        Ka of the two constants in 1/M, in ``region.ka_keys`` order.

    Returns
    -------
    float
        The excess at *pair* (at most 1 inside the region), or ``nan``.
    """
    surface = (1.0 - region.r2) / (1.0 - region.r2_cut)
    axes = (np.log10(region.x), np.log10(region.y))
    at = (float(np.log10(pair[0])), float(np.log10(pair[1])))
    cell = []
    for axis, value in zip(axes, at):
        if value < axis[0] or value > axis[-1]:
            return float('nan')
        i = int(np.clip(np.searchsorted(axis, value), 1, axis.size - 1))
        span = axis[i] - axis[i - 1]
        cell.append((i, 0.0 if span == 0 else (value - axis[i - 1]) / span))
    (i, s), (j, t) = cell
    corners = np.array([[surface[i - 1, j - 1], surface[i - 1, j]], [surface[i, j - 1], surface[i, j]]])
    if not np.isfinite(corners).all():
        return float('nan')
    weights = np.array([[(1 - s) * (1 - t), (1 - s) * t], [s * (1 - t), s * t]])
    return float((corners * weights).sum())


def joint_region_row(scenario: Scenario, seed: int) -> dict[str, Any]:
    """Whether the joint region of a two-constant model holds the true pair.

    The row fits the data as the application does and profiles that fit
    through :func:`~core.pipeline.profile.fit_profile` with the fit's own
    point weights and design effects
    (:meth:`~core.pipeline.fit_pipeline.FitResult.profile_arguments`), the
    call Ka confidence makes, and asks the
    :class:`~core.pipeline.profile.JointRegion` it returns whether the true
    pair lies in it — the same surface, the same cut-off per cell and the same
    bounding box the tab draws, so a region the tab would draw wrongly is a
    region this check scores wrongly.

    Returns
    -------
    dict
        ``inside`` — the true pair lies in the region — with the pair's excess
        over the threshold in residual sum of squares beside it, and whether
        each one-dimensional interval drawn under the region holds its own truth.
    """
    started = time.perf_counter()
    data = dataset(scenario, seed)

    def work() -> dict[str, Any]:
        ms, assay_cls, conditions = (
            measurement_set(data),
            ASSAY_CLASSES[AssayType[scenario.assay]],
            dict(data.conditions),
        )
        config = FitConfig(per_replica=False, errors=scenario.error_model)
        result = fit_measurement_set(ms, assay_cls, conditions, config)
        profiles = fit_profile(ms, assay_cls, conditions, config, **result.profile_arguments())
        region = profiles.region
        if region is None:
            return {'inside': None}
        pair = tuple(data.truth[key] for key in region.ka_keys)
        excess = region_excess(region, pair)
        # The two intervals drawn as bands under the region, at its own footing.
        intervals = region.intervals
        return {
            'inside': bool(np.isfinite(excess) and excess <= 1.0),
            'excess': None if not np.isfinite(excess) else excess,
            # A region whose one-dimensional shadow reaches a Ka bound is
            # unbounded in that direction, as an open interval is.
            'open': any(ci is not None and (ci.open_low or ci.open_high) for ci in intervals.values()),
            'both_intervals': all(
                ci is not None and ci.low <= data.truth[key] <= ci.high for key, ci in intervals.items()
            ),
        }

    row = guard(work)
    row['t_total'] = time.perf_counter() - started
    return row
