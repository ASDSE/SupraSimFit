"""Homogeneity of the binding models: a change of the concentration unit is nothing else.

Every registered binding model is built from mass balances and association constants in 1/M.
Multiplying every concentration of an experiment (the titrant, the fixed totals and the titrant
stock) by ``c`` and dividing every entered binding constant by ``c`` therefore multiplies every
species of ``assay.species()`` by ``c``, and leaves the signal of ``forward_model`` unchanged once
every signal coefficient in au/M is divided by ``c``. The fits that follow from it are the property
of ``tests/integration/test_homogeneity.py``, which builds its experiments with the helpers here.

The scaling factors are powers of two, so the scaled inputs are the exact scaled numbers in
floating point: the only difference between the two solves is where each iteration stops, and the
tolerance is the solvers' own accuracy.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from hypothesis import example, given
from hypothesis import strategies as st

from core.assays.base import TITRANT
from core.assays.dba import DBAAssay
from core.assays.gda import GDAAssay
from core.assays.h2g import H2GAssay
from core.assays.hg2 import HG2Assay
from core.assays.ida import IDAAssay
from core.assays.registry import ParamKind
from core.units import Q_

EPS = np.finfo(float).eps

#: Fixed totals of each assay, in the order its constructor names them.
FIXED = {
    'IDA': ('h0', 'd0'),
    'GDA': ('h0', 'g0'),
    'DBA_HtoD': ('fixed_conc',),
    'DBA_DtoH': ('fixed_conc',),
    'HG2': ('h0',),
    'H2G': ('h0',),
}
CLASSES = {
    'IDA': IDAAssay,
    'GDA': GDAAssay,
    'DBA_HtoD': DBAAssay,
    'DBA_DtoH': DBAAssay,
    'HG2': HG2Assay,
    'H2G': H2GAssay,
}
ENTERED_KA = ('IDA', 'GDA')
TWO_KA = ('HG2', 'H2G')

#: Relative accuracy of every species of one solve: each returned root lies within 8 eps of the
#: exact root of its balance (``test_equilibrium_properties.py``), a species depends on the root with
#: an elasticity of at most 2 (``b/D`` and ``1/D`` of the stepwise models; 1 for the 1:1 and
#: competitive ones), and forming it takes a handful of roundings: 2·8 + 8 = 24 eps. Two solves
#: differ by twice that.
SPECIES_RTOL = 2 * 24 * EPS


@dataclass(frozen=True)
class Experiment:
    """One titration's inputs in M and 1/M; a model-independent description the property scales."""

    name: str
    x: tuple[float, ...]
    totals: tuple[float, ...]  # in FIXED[name] order
    ka: tuple[float, ...]  # the fitted constants, registry order
    ka_dye: float | None = None
    stock: float | None = None
    contains: tuple[str, ...] = ()


def build(e: Experiment, y=None):
    """The assay of *e* with signal *y* (a placeholder where the property reads no signal)."""
    x = Q_(np.asarray(e.x, dtype=float), 'M')
    y = Q_(np.linspace(1.0, 2.0, len(e.x)) if y is None else np.asarray(y, dtype=float), 'au')
    dilution = {} if e.stock is None else {'titrant_stock': Q_(e.stock, 'M'), 'stock_contains': e.contains}
    totals = {key: Q_(value, 'M') for key, value in zip(FIXED[e.name], e.totals)}
    if e.name in ENTERED_KA:
        totals['Ka_dye'] = Q_(e.ka_dye, '1/M')
    if e.name.startswith('DBA'):
        return DBAAssay(x_data=x, y_data=y, mode=e.name[4:], **totals, **dilution)
    return CLASSES[e.name](x_data=x, y_data=y, **totals, **dilution)


def conditions_of(e: Experiment) -> dict:
    """*e*'s conditions as a session hands them to a fit (``MeasurementSet.to_assay``)."""
    conditions = {key: Q_(value, 'M') for key, value in zip(FIXED[e.name], e.totals)}
    if e.ka_dye is not None:
        conditions = {'Ka_dye': Q_(e.ka_dye, '1/M'), **conditions}
    if e.name.startswith('DBA'):
        conditions['mode'] = e.name[4:]
    if e.stock is not None:
        conditions.update(titrant_stock=Q_(e.stock, 'M'), stock_contains=e.contains)
    return conditions


def scaled(e: Experiment, c: float) -> Experiment:
    """*e* in a concentration unit ``1/c`` times as large: every concentration times c, every entered Ka over c."""
    return Experiment(
        name=e.name,
        x=tuple(v * c for v in e.x),
        totals=tuple(v * c for v in e.totals),
        ka=tuple(k / c for k in e.ka),
        ka_dye=None if e.ka_dye is None else e.ka_dye / c,
        stock=None if e.stock is None else e.stock * c,
        contains=e.contains,
    )


def params_of(assay, ka, coefficients=None) -> np.ndarray:
    """Parameter vector with the binding constants *ka* and the signal parameters *coefficients* (zeros)."""
    meta = assay.registry_metadata
    kas, coefs = iter(ka), iter(coefficients if coefficients is not None else [])
    return np.array(
        [
            next(kas) if meta.param_kinds[key] is ParamKind.BINDING_CONSTANT else next(coefs, 0.0)
            for key in assay.parameter_keys
        ],
        dtype=float,
    )


def log_uniform(lo: float, hi: float):
    return st.floats(lo, hi).map(lambda t: 10.0**t)


@st.composite
def experiments(draw):
    name = draw(st.sampled_from(tuple(FIXED)))
    s = draw(log_uniform(-9.0, -2.0))  # concentration scale (M): nanomolar to 10 mM
    totals = tuple(s * draw(log_uniform(-1.0, 1.0)) for _ in FIXED[name])
    ka1 = draw(log_uniform(-3.0, 9.0)) / s  # K·c from barely binding to saturated long before the first point
    ka = (ka1, ka1 * draw(log_uniform(-3.0, 1.0))) if name in TWO_KA else (ka1,)
    ka_dye = draw(log_uniform(-3.0, 9.0)) / s if name in ENTERED_KA else None
    x_max = s * draw(log_uniform(-1.0, 2.0))
    x = tuple(np.linspace(0.0, x_max, draw(st.integers(2, 12))).tolist())  # from zero titrant on
    stock, contains = None, ()
    if draw(st.booleans()):
        stock = x_max / draw(st.floats(0.01, 0.9))  # 1 % to 90 % of the final volume is titrant stock
        fixed = FIXED[name]
        if len(fixed) > 1:
            contains = draw(st.sampled_from([(), (fixed[0],), (fixed[1],)]))
    return Experiment(name, x, totals, ka, ka_dye, stock, contains)


_X = tuple(np.linspace(0.0, 50e-6, 20).tolist())
DILUTED_IDA = Experiment('IDA', _X, (10e-6, 5e-6), (2e6,), ka_dye=5e5, stock=5e-4)
DILUTED_HG2 = Experiment('HG2', _X, (3e-4,), (1e6, 2e5), stock=5e-4)
#: Tight binding (K·c = 1e9) with a point exactly at the equivalence point, where the free
#: concentration is ill-conditioned in the totals: the regime a non-relative stopping rule shows in.
TIGHT_DBA = Experiment('DBA_DtoH', (0.0, 1e-6, 2e-6), (1e-6,), (1e15,))
TIGHT_IDA = Experiment('IDA', (0.0, 5e-6, 1e-5), (1e-5, 5e-6), (1e15,), ka_dye=1e14)
TIGHT_H2G = Experiment('H2G', (0.0, 5e-7, 1e-6), (1e-6,), (1e15, 1e15), stock=1e-5)
#: Weak binding at nanomolar totals: K·c = 1e-3.
WEAK_GDA = Experiment('GDA', (0.0, 1e-9, 1e-8), (1e-9, 2e-9), (1e6,), ka_dye=1e6, stock=1e-7, contains=('g0',))


def _assert_scaled(base: dict, moved: dict, c: float) -> None:
    assert base.keys() == moved.keys()
    for key in base:
        b, m = np.asarray(base[key]), np.asarray(moved[key])
        assert np.array_equal(np.isnan(b), np.isnan(m)), key
        expected = c * b[~np.isnan(b)]
        err = np.abs(m[~np.isnan(b)] - expected)
        assert np.all(err <= SPECIES_RTOL * np.abs(expected)), (key, float(np.max(err)))


@given(e=experiments(), k=st.integers(-20, 20))
@example(e=DILUTED_IDA, k=-1)
@example(e=DILUTED_IDA, k=1)
@example(e=DILUTED_HG2, k=-1)
@example(e=DILUTED_HG2, k=1)
@example(e=TIGHT_DBA, k=-17)
@example(e=TIGHT_IDA, k=19)
@example(e=TIGHT_H2G, k=-9)
@example(e=WEAK_GDA, k=20)
def test_species_and_signal_follow_the_concentration_unit(e, k):
    """Every species scales by c = 2^k, built directly and through ``with_inputs``; the signal does not move.

    k reaches 2^±20, so the scaled concentrations span about 1e-16 to 1e5 M, where any absolute
    constant in the arithmetic of a solve would show.
    """
    c = 2.0**k
    assay = build(e)
    base = assay.species(params_of(assay, e.ka))

    direct = build(scaled(e, c))
    _assert_scaled(base, direct.species(params_of(direct, scaled(e, c).ka)), c)

    # The route of every refit: offsets on the inputs, the titrant's carrying the stock (x = c_T·phi).
    offsets = {TITRANT: c - 1.0, **{key: c - 1.0 for key in FIXED[e.name]}}
    if e.ka_dye is not None:
        offsets['Ka_dye'] = 1.0 / c - 1.0
    via = assay.with_inputs(offsets)
    _assert_scaled(base, via.species(params_of(via, scaled(e, c).ka)), c)

    # The signal: coefficients in au/M over c, the offset in au as it is, at the data and on a display grid.
    meta = assay.registry_metadata
    signal_keys = [key for key in assay.parameter_keys if meta.param_kinds[key] is not ParamKind.BINDING_CONSTANT]
    per_molar = [meta.units[key] != 'au' for key in signal_keys]
    coefs = [(100.0 + 37.0 * i) / (e.totals[0] if pm else 1.0) for i, pm in enumerate(per_molar)]
    scaled_coefs = [v / c if pm else v for v, pm in zip(coefs, per_molar)]
    # The size of the sum the signal is: no term exceeds its coefficient times the largest total. Each term
    # moves by at most SPECIES_RTOL of itself and the two sums of five terms round by a few eps of that size,
    # so 4·SPECIES_RTOL·terms holds the difference with room.
    biggest = max(e.totals + (max(e.x),))
    terms = sum(abs(v) * (biggest if pm else 1.0) for v, pm in zip(coefs, per_molar))
    grid = np.linspace(0.0, max(e.x), 7)
    for xs, xs_scaled in ((None, None), (grid, grid * c)):
        signal = assay.forward_model(params_of(assay, e.ka, coefs), xs).magnitude
        moved = direct.forward_model(params_of(direct, scaled(e, c).ka, scaled_coefs), xs_scaled).magnitude
        ok = ~np.isnan(signal)
        assert np.array_equal(ok, ~np.isnan(moved))
        assert np.all(np.abs(moved[ok] - signal[ok]) <= 4 * SPECIES_RTOL * terms)
