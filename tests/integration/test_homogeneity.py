"""The homogeneity identity of the binding models, at fit level.

Every registered binding model is built from mass balances and association constants in 1/M
only. Multiplying every concentration of an experiment (the fixed totals, the titrant and the
titrant stock) by ``c`` and dividing every entered binding constant by ``c`` is therefore a change
of the concentration unit and nothing else (``tests/unit/test_homogeneity_properties.py``): the
signal coefficients take up ``1/c``, the least-squares problem is the same, and every fitted
constant is divided by ``c``. Two consequences are checked here:

- the finite scaling, as a property over drawn titrations of every binding assay: a fit of the
  scaled experiment, directly and the way the sensitivity analysis' refits make it, divides every
  fitted constant by ``c`` and leaves R² and the curve where they were; where the Ka box is divided
  by ``c`` as well, the log10 interval moves by ``-log10 c`` with the same open flags, degrees of
  freedom and split. Where the box stays a pair of numbers in 1/M, it holds while the fitted
  constants lie strictly inside it;
- its derivative at ``c = 1`` (Euler): the elasticities of each fitted constant add up to ``-1``
  over the concentrations, minus the entered binding constants (``homogeneity_sum``), for the six
  binding assays with constant totals and with totals a titrant stock dilutes by 10 %. With a
  stock declared this holds only if the titrant's elasticity moves the stock with the titrant,
  which is how the refits treat it.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np
import pytest
from hypothesis import HealthCheck, assume, event, example, given, note, settings
from hypothesis import strategies as st

import core.pipeline.sensitivity as sens
from core.assays.registry import ASSAY_REGISTRY, ParamKind
from core.data_processing.measurement_set import MeasurementSet
from core.pipeline.budget import elasticities, elasticity_perturbations, homogeneity_sum, homogeneity_tolerance
from core.pipeline.fit_pipeline import FitConfig, _resolve_bounds
from core.pipeline.inputs import TITRANT, TITRANT_STOCK, ErrorModel, InputSpec, perturbable_inputs
from core.pipeline.sensitivity import SensitivityConfig, SensitivityMode, _fit_perturbed, run_sensitivity
from core.pipeline.varpro import _LOG_KA_XTOL, Projection, on_ka_bound
from core.units import Q_
from tests.conftest import (
    DBA_TRUE,
    GDA_TRUE,
    H2G_TRUE,
    HG2_TRUE,
    HYPOTHESIS_PROFILE,
    IDA_TRUE,
    _make_dba_data,
    _make_gda_data,
    _make_h2g_data,
    _make_hg2_data,
    _make_ida_data,
)
from tests.unit.test_homogeneity_properties import (
    CLASSES,
    ENTERED_KA,
    FIXED,
    TWO_KA,
    Experiment,
    build,
    conditions_of,
    log_uniform,
    params_of,
    scaled,
)

EPS = np.finfo(float).eps
SQRT_EPS = math.sqrt(EPS)

# A fit costs up to a second, so the fast profile draws ten titrations per property.
FIT = settings(
    max_examples=10 if HYPOTHESIS_PROFILE == 'fast' else settings.default.max_examples,
    suppress_health_check=[HealthCheck.too_slow, HealthCheck.filter_too_much],
)

# ---------------------------------------------------------------------------
# The finite scaling
# ---------------------------------------------------------------------------


def _search_tol(projections, key: str, kas, half_width: float) -> float:
    """Largest |Δ log10 Ka| two one-Ka searches of the same problem may differ by.

    Each bounded Brent refinement stops with its estimate within ``2·tol1`` of the minimiser of what
    it evaluates, ``tol1 = sqrt(eps)·|t| + xatol/3`` (scipy's ``fminbound``), so two differ by up to
    ``4·tol1``. The minimiser itself is fixed only where the profile rises above the rounding of the
    objective: within ``δ = sqrt(2·noise/S'')`` of it every value is the minimum to rounding, and
    either search may stop anywhere there. The noise is read off each projection — the spread of its
    SSR over nine points 1e-10 decades apart at its estimate, where the true profile changes by under
    1e-19 of itself — and ``S''`` from the profile ``w/4`` either side, ``w`` the interval's
    half-width. Twice the larger noise, for both searches.
    """
    deltas, tol1 = [], 0.0
    for projection, ka in zip(projections, kas):
        t = math.log10(ka)
        tol1 = max(tol1, SQRT_EPS * abs(t) + _LOG_KA_XTOL / 3.0)

        def ssr(tt):
            return float(projection.row_ssr({key: 10.0**tt})[0])

        near = [ssr(t + j * 1e-10) for j in range(-4, 5)]
        h = half_width / 4.0
        curvature = (ssr(t - h) + ssr(t + h) - 2.0 * ssr(t)) / h**2
        deltas.append(math.sqrt(2.0 * 2.0 * (max(near) - min(near)) / curvature) if curvature > 0 else math.inf)
    return 4.0 * tol1 + 2.0 * max(deltas)


#: |Δ log10 Ka| of a two-Ka search: the trust-region solve stops up to 1.3e-5 decades short of a
#: minimiser along the K1·K2 valley (varpro ``_FACE_REACH``), so two searches differ by up to 2.6e-5;
#: 1e-4 holds that with room.
TWO_KA_TOL = 1e-4


def _edge_tol(t: float) -> float:
    """|Δ log10 edge| of an interval: brentq to ``_LOG_KA_XTOL`` absolute (+4 eps relative) on each, twice."""
    return 2.0 * (_LOG_KA_XTOL + 4 * EPS * abs(t)) + 1e-9


#: R² is read at the resolution the engine reads it (``_R2_RESOLUTION``).
R2_TOL = 1e-10


@dataclass(frozen=True)
class FitCase:
    e: Experiment
    coefs: tuple[float, ...]  # truth of the signal parameters, registry order
    noise: float  # Gaussian noise, as a fraction of the signal range
    seed: int
    box: tuple[tuple[float, float], ...] | None  # Ka box (None: the registry's)
    coef_width: float | None  # finite signal bounds at truth·(1 ± width), else the registry's 0 / inf


@st.composite
def fit_cases(draw, names):
    name = draw(st.sampled_from(names))
    two = name in TWO_KA
    if two:
        # Both steps resolved: K1·s from 3 to 1e3, the second step 0.03 to 1 times the first, the guest
        # titrated to 1.5–3 times the sites it fills (2·h0 in HG2, h0/2 in H2G).
        log_ka = draw(st.floats(2.5, 10.0))
        log_s = draw(st.floats(max(-9.0, 0.5 - log_ka), min(-2.0, 3.0 - log_ka)))
        ka1 = 10.0**log_ka
        ka = (ka1, ka1 * draw(log_uniform(-1.5, 0.0)))
    else:
        # K·s from 1e-1 (barely curved) to 1e5 (stoichiometric), s inside 1e-9 .. 1e-2 M.
        log_ka = draw(st.floats(1.0, 10.0))
        log_s = draw(st.floats(max(-9.0, -1.0 - log_ka), min(-2.0, 5.0 - log_ka)))
        ka = (10.0**log_ka,)
    s = 10.0**log_s
    ka_dye = draw(log_uniform(-1.0, 4.0)) / s if name in ENTERED_KA else None
    totals = tuple(s * draw(log_uniform(-0.5, 0.5)) for _ in FIXED[name])
    if two:
        sites = 2.0 * totals[0] if name == 'HG2' else 0.5 * totals[0]
        x_max = sites * draw(st.floats(1.5, 3.0))
    else:
        x_max = s * draw(log_uniform(0.0, 1.5))
    x = tuple(np.linspace(0.0, x_max, draw(st.integers(8, 25))).tolist())
    stock, contains = None, ()
    if draw(st.booleans()):
        stock = x_max / draw(st.floats(0.02, 0.5))
        fixed = FIXED[name]
        if len(fixed) > 1:
            contains = draw(st.sampled_from([(), (fixed[0],), (fixed[1],)]))
    e = Experiment(name, x, totals, ka, ka_dye, stock, contains)
    assay = build(e)
    meta = assay.registry_metadata
    coefs = []
    for key in assay.parameter_keys:
        if meta.param_kinds[key] is ParamKind.BINDING_CONSTANT:
            continue
        if meta.default_bounds[key][1].magnitude == 0:  # I_H, pinned at zero by the registry
            coefs.append(0.0)
        elif meta.units[key] == 'au':
            coefs.append(draw(st.floats(0.0, 200.0)))
        else:  # every species its own brightness, so the titration changes the signal
            coefs.append(draw(st.floats(50.0, 3000.0)) * (1 + 2 * len(coefs)) / s)
    box = None
    if two:  # the registry's two-Ka box costs ~2 s a fit; a box of 3 to 6 decades around the truth is the same search
        box = tuple((k * 10.0 ** -draw(st.floats(1.5, 3.0)), k * 10.0 ** draw(st.floats(1.5, 3.0))) for k in ka)
    coef_width = draw(st.one_of(st.none(), st.floats(0.05, 0.5)))
    noise = draw(log_uniform(-3.0, -2.0 if two else -1.3))
    return FitCase(e, tuple(coefs), noise, draw(st.integers(0, 2**31)), box, coef_width)


def _bounds(assay, case: FitCase, c: float, scale_box: bool) -> dict:
    """The bounds of *case* in the unit 1/c: signal bounds in au/M over c, those in au as they are."""
    meta = assay.registry_metadata
    bounds = dict(_resolve_bounds(assay, None))
    ka_keys = [k for k in assay.parameter_keys if meta.param_kinds[k] is ParamKind.BINDING_CONSTANT]
    if case.box is not None:
        for key, (lo, hi) in zip(ka_keys, case.box):
            bounds[key] = (Q_(lo, '1/M'), Q_(hi, '1/M'))
    if scale_box:
        for key in ka_keys:
            lo, hi = bounds[key]
            bounds[key] = (lo / c, hi / c)
    coef_keys = [k for k in assay.parameter_keys if k not in ka_keys]
    for key, truth in zip(coef_keys, case.coefs):
        unit = meta.units[key]
        lo, hi = bounds[key]
        if case.coef_width is not None and hi.magnitude != 0:
            if unit == 'au':
                lo, hi = Q_(truth - 100.0, 'au'), Q_(truth + 100.0, 'au')
            else:
                lo, hi = Q_(truth * (1 - case.coef_width), unit), Q_(truth * (1 + case.coef_width), unit)
        if unit != 'au':
            lo, hi = lo / c, hi / c
        bounds[key] = (lo, hi)
    return bounds


def _data(case: FitCase) -> np.ndarray:
    assay = build(case.e)
    clean = assay.forward_model(params_of(assay, case.e.ka, case.coefs)).magnitude
    rng = np.random.default_rng(case.seed)
    return clean + rng.normal(0.0, case.noise * max(np.ptp(clean), 1e-300), clean.size)


def _fit(e: Experiment, y, bounds, intervals: bool):
    assay = build(e, y)
    projection = Projection(assay, bounds)
    fit = projection.fit()
    found = {key: projection.interval(key, fit) for key in projection.free_ka} if intervals else {}
    curve = assay.forward_model(projection.params(fit)).magnitude
    r2 = 1.0 - fit.objective / float(projection.ss_tot[0])
    return projection, fit, found, curve, r2


def _check_fit_pair(case: FitCase, c: float, scale_box: bool) -> None:
    e = case.e
    y = _data(case)
    assume(np.ptp(y) > 0)
    one = e.name not in TWO_KA
    base_assay = build(e, y)
    p0, f0, i0, curve0, r2_0 = _fit(e, y, _bounds(base_assay, case, 1.0, False), intervals=one)
    b1 = _bounds(base_assay, case, c, scale_box)
    p1, f1, i1, curve1, r2_1 = _fit(scaled(e, c), y, b1, intervals=one)
    # The same change of unit as the sensitivity analysis' refits make it: one offset per perturbable input,
    # 1 + e on a concentration and the titrant (with its stock), 1/(1 + e) on an entered binding constant.
    conditions = conditions_of(e)
    offsets = {
        key: (1.0 / c - 1.0 if kind == 'binding_constant' else c - 1.0) for key, kind in perturbable_inputs(conditions)
    }
    ms = MeasurementSet(concentrations=np.asarray(e.x), signals=y.reshape(1, -1), replica_ids=('r0',))
    refit = _fit_perturbed(ms, CLASSES[e.name], np.asarray(e.x), conditions, offsets, FitConfig(custom_bounds=b1))
    assert refit is not None
    refit_ka, refit_r2 = refit
    span = float(np.ptp(y))
    note(f'ka0={f0.ka} ka1={f1.ka} refit={refit_ka} r2={r2_0} {r2_1} {refit_r2} i0={i0} i1={i1}')

    on_bound0 = {k: on_ka_bound(f0.ka[k], p0.ka_bounds[k]) for k in p0.free_ka}
    moved_fits = {'direct': (f1.ka, r2_1), 'refit': (refit_ka, refit_r2)}
    on_bound = {
        how: {k: on_ka_bound(ka[k], p1.ka_bounds[k]) for k in p1.free_ka} for how, (ka, _) in moved_fits.items()
    }
    if not scale_box:
        # The box is a pair of numbers in 1/M: the identity holds while the optimum is strictly inside both boxes.
        assume(not any(on_bound0.values()) and not any(v for b in on_bound.values() for v in b.values()))
    closed = one and all(not (iv.open_low or iv.open_high) for iv in i0.values())
    event(f'{e.name} box={"scaled" if scale_box else "fixed"} on_bound={any(on_bound0.values())} closed={closed}')
    for how, (ka, r2) in moved_fits.items():
        assert on_bound[how] == on_bound0, how
        assert abs(r2 - r2_0) <= R2_TOL, how
        for key in p0.free_ka:
            moved = math.log10(ka[key]) - math.log10(f0.ka[key]) + math.log10(c)
            if on_bound0[key]:
                # On a bound of a box that moved with the unit: the same bound.
                assert abs(moved) <= 4 * EPS * max(abs(math.log10(f0.ka[key])), 1.0) + 1e-12, (how, key, moved)
            elif one and closed:
                iv = i0[key]
                w = 0.5 * (math.log10(iv.high) - math.log10(iv.low))
                tol = _search_tol((p0, p1), key, (f0.ka[key], ka[key]), w)
                assert abs(moved) <= tol, (how, key, moved, tol)
            elif not one:
                assert abs(moved) <= TWO_KA_TOL, (how, key, moved)

    # Where the binding constants agree, so do the curves, to their sensitivity: a curve moves by at
    # most ln(10)·range per decade of Ka.
    if (one and closed) or not one or any(on_bound0.values()):
        dk = max((abs(math.log10(f1.ka[k]) - math.log10(f0.ka[k]) + math.log10(c)) for k in p0.free_ka), default=0.0)
        assert np.max(np.abs(curve1 - curve0)) <= 10 * math.log(10) * max(dk, 1e-9) * span + 1e-9 * span

    for key in i0:
        a, b = i0[key], i1[key]
        if scale_box:
            assert (a.open_low, a.open_high, a.split, a.dof) == (b.open_low, b.open_high, b.split, b.dof)
            assert (a.unsolvable_low, a.unsolvable_high, a.limited_by_low, a.limited_by_high) == (
                b.unsolvable_low,
                b.unsolvable_high,
                b.limited_by_low,
                b.limited_by_high,
            )
            ends = ((a.low, b.low), (a.high, b.high))
        else:
            assert a.dof == b.dof
            ends = [
                (u, v)
                for u, v, opened in (
                    (a.low, b.low, a.open_low or b.open_low),
                    (a.high, b.high, a.open_high or b.open_high),
                )
                if not opened
            ]
        for u, v in ends:
            t = math.log10(u)
            assert abs(math.log10(v) - t + math.log10(c)) <= _edge_tol(t), (key, u, v)


def _case(name, x, totals, ka, coefs, *, ka_dye=None, stock=None, noise=0.01, seed=1, box=None, coef_width=None):
    return FitCase(Experiment(name, tuple(x.tolist()), totals, ka, ka_dye, stock), coefs, noise, seed, box, coef_width)


_SIGNAL = (0.0, 5e7, 3e8)


@FIT
@given(case=fit_cases(('IDA', 'GDA', 'DBA_HtoD', 'DBA_DtoH')), log_c=st.floats(-2.0, 2.0), scale_box=st.booleans())
@example(
    case=_case('IDA', np.linspace(0.0, 50e-6, 20), (10e-6, 5e-6), (2e6,), _SIGNAL, ka_dye=5e5, stock=5e-4),
    log_c=math.log10(1.25),
    scale_box=False,
)
@example(
    case=_case('DBA_HtoD', np.linspace(1e-7, 50e-6, 20), (10e-6,), (5e5,), _SIGNAL),
    log_c=math.log10(0.5),
    scale_box=False,
)
@example(
    case=_case('GDA', np.linspace(1e-7, 30e-6, 20), (10e-6, 20e-6), (1.5e6,), _SIGNAL, ka_dye=5e5),
    log_c=math.log10(2.0),
    scale_box=True,
)
# A fit on the upper bound of its box (Ka far above what the design resolves): in the new unit, the same bound.
@example(
    case=_case(
        'DBA_DtoH', np.linspace(0.0, 20e-6, 12), (10e-6,), (1e14,), _SIGNAL, noise=0.003, seed=2, box=((1e3, 1e9),)
    ),
    log_c=1.3,
    scale_box=True,
)
# Finite signal bounds that hold a coefficient: they move with the unit too.
@example(
    case=_case(
        'IDA',
        np.linspace(0.0, 50e-6, 20),
        (10e-6, 5e-6),
        (2e6,),
        _SIGNAL,
        ka_dye=5e5,
        noise=0.05,
        seed=42,
        coef_width=0.2,
    ),
    log_c=0.37,
    scale_box=False,
)
# Barely curved IDA (K·s = 0.1), eight points: the minimum is flat to the rounding of the SSR (±3e-11 of
# it, ill-conditioned columns), so the searches part by 4.2e-6 decades, inside the tolerance read off the
# objective's own noise.
@example(
    case=_case(
        'IDA',
        np.linspace(0.0, 0.01, 8),
        (0.01, 0.0031622776601683794),
        (10.0,),
        (0.0, 15000.0, 25000.0),
        ka_dye=10000.0,
        seed=4,
    ),
    log_c=1.0,
    scale_box=False,
)
def test_one_ka_fits_follow_the_concentration_unit(case, log_c, scale_box):
    """A change of the concentration unit by c divides the fitted Ka by c and moves nothing else."""
    _check_fit_pair(case, 10.0**log_c, scale_box)


@FIT
@given(case=fit_cases(TWO_KA), log_c=st.floats(-1.0, 1.0), scale_box=st.booleans())
# HG2 diluted 10 % on the registry's own two-Ka box (1e-8 to 1e12 1/M each): ~6 s.
@example(
    case=_case('HG2', np.linspace(0.0, 1.2e-3, 20), (3e-4,), (1e6, 2e5), (0.0, 1e6, 0.0, 1e7, 5e6), stock=1.2e-2),
    log_c=math.log10(1.25),
    scale_box=False,
)
def test_two_ka_fits_follow_the_concentration_unit(case, log_c, scale_box):
    """Both fitted constants of a stepwise model are divided by c, and R² and the curve stay."""
    _check_fit_pair(case, 10.0**log_c, scale_box)


# ---------------------------------------------------------------------------
# The derivative at c = 1: the elasticities of the refits
# ---------------------------------------------------------------------------

_N_POINTS = 20
#: Fraction of the last point's volume that is titrant stock in the diluted cases.
_DILUTION = 0.10
#: Relative noise on the signal range. It keeps the optimum off an exactly reproducible curve, so it
#: moves with every input like a measured one does.
_NOISE = 0.01


def _conditions(true: dict, keys: tuple[str, ...], **extra) -> dict:
    units = {'Ka_dye': '1/M'}
    return {**{key: Q_(true[key], units.get(key, 'M')) for key in keys}, **extra}


_CASES = {
    'IDA': (CLASSES['IDA'], _make_ida_data, IDA_TRUE, _conditions(IDA_TRUE, ('Ka_dye', 'h0', 'd0'))),
    'GDA': (CLASSES['GDA'], _make_gda_data, GDA_TRUE, _conditions(GDA_TRUE, ('Ka_dye', 'h0', 'g0'))),
    'DBA_HtoD': (
        CLASSES['DBA_HtoD'],
        lambda true, n_points: _make_dba_data(true, n_points=n_points, mode='HtoD'),
        DBA_TRUE,
        _conditions(DBA_TRUE, ('fixed_conc',), mode='HtoD'),
    ),
    'DBA_DtoH': (CLASSES['DBA_DtoH'], _make_dba_data, DBA_TRUE, _conditions(DBA_TRUE, ('fixed_conc',), mode='DtoH')),
    'HG2': (CLASSES['HG2'], _make_hg2_data, HG2_TRUE, _conditions(HG2_TRUE, ('h0',))),
    'H2G': (CLASSES['H2G'], _make_h2g_data, H2G_TRUE, _conditions(H2G_TRUE, ('h0',))),
}


def _experiment(name: str, diluted: bool):
    """``(ms, assay_cls, conditions)`` of one case, with noise on the conftest ground truth."""
    assay_cls, make, true, conditions = _CASES[name]
    x, y = make(true, n_points=_N_POINTS)
    if diluted:
        conditions = {**conditions, TITRANT_STOCK: Q_(float(x.max()) / _DILUTION, 'M')}
        blank = MeasurementSet(concentrations=x, signals=np.zeros((1, x.size)), replica_ids=('r0',))
        assay = blank.to_assay(assay_cls, conditions=conditions)
        y = assay.forward_model(np.array([true[key] for key in assay.parameter_keys])).magnitude
    rng = np.random.default_rng(1)
    y = y + rng.normal(0.0, _NOISE * np.ptp(y), y.size)
    return MeasurementSet(concentrations=x, signals=y.reshape(1, -1), replica_ids=('r0',)), assay_cls, conditions


def _elasticities_of_a_run(ms, assay_cls, conditions, fit_config, ka_keys, monkeypatch) -> dict:
    """The elasticities a sensitivity run works out, and that it checks them and holds nothing back."""
    # The smallest design a run takes: the elasticities do not depend on it.
    monkeypatch.setattr(sens, '_SOBOL_BLOCKS', 2)
    monkeypatch.setattr(sens, '_SOBOL_SAMPLE_SIZES', (4,))
    errors = ErrorModel(specs={TITRANT: InputSpec.sigma_pct(1.0)})
    config = SensitivityConfig(SensitivityMode.SOBOL, 4, errors, seed=1)
    result = run_sensitivity(ms, assay_cls, conditions, fit_config, config, max_workers=1)
    kinds = dict(perturbable_inputs(conditions))
    assert set(result.elasticity) == set(ka_keys)
    for key in ka_keys:
        assert result.homogeneity[key] == homogeneity_sum(result.elasticity[key], kinds)
        # The identity holds, so the run holds nothing back over it (GDA's interval is open here, which it may).
        assert result.withheld[key] != 'homogeneity', (key, result.homogeneity[key])
    return result.elasticity


def _elasticities_of_the_refits(ms, assay_cls, conditions, fit_config, ka_keys) -> dict:
    """The elasticities from the refits a run makes for them, with no run around them.

    A run of a two-Ka model spends most of a minute on its baseline intervals; the identity reads
    only these refits, and the wiring of a run is the one-Ka cases' and the unit tests'.
    """
    x = np.asarray(ms.concentrations)
    refits = [
        _fit_perturbed(ms, assay_cls, x, conditions, offsets, fit_config)
        for offsets, _ in elasticity_perturbations(conditions)
    ]
    assert all(refit is not None for refit in refits)
    return elasticities(conditions, {key: np.array([params[key] for params, _ in refits]) for key in ka_keys})


@pytest.mark.parametrize('diluted', [False, True], ids=['constant-totals', 'diluted'])
@pytest.mark.parametrize('name', list(_CASES))
def test_the_elasticities_obey_the_homogeneity_identity(name, diluted, monkeypatch):
    """The elasticities of every fitted constant sum to −1 (Euler), inside the tolerance a run withholds beyond."""
    ms, assay_cls, conditions = _experiment(name, diluted)
    fit_config = FitConfig()
    assay = ms.to_assay(assay_cls, conditions=conditions)
    ka_keys = ASSAY_REGISTRY[assay.assay_type].log_scale_keys
    one_ka = len(ka_keys) == 1

    # The premise of the identity: the fitted constants are inside their box, and every other bound
    # reads the same in any concentration unit.
    bounds = _resolve_bounds(assay, fit_config.custom_bounds)
    fit = Projection(assay, bounds).fit()
    for key, (low, high) in bounds.items():
        if key in ka_keys:
            assert low.magnitude < fit.ka[key] < high.magnitude, key
        else:
            assert low.magnitude == 0 and high.magnitude in (0, np.inf), key

    if one_ka:
        elasticity = _elasticities_of_a_run(ms, assay_cls, conditions, fit_config, ka_keys, monkeypatch)
    else:
        elasticity = _elasticities_of_the_refits(ms, assay_cls, conditions, fit_config, ka_keys)
    kinds = dict(perturbable_inputs(conditions))
    for key in ka_keys:
        assert set(elasticity[key]) == set(kinds)
        total = homogeneity_sum(elasticity[key], kinds)
        size = 1.0 if one_ka else sum(abs(value) for value in elasticity[key].values())
        assert total == pytest.approx(-1.0, abs=1e-3 * size), (key, elasticity[key])
        assert abs(total + 1.0) <= homogeneity_tolerance(len(kinds)), (key, total)
