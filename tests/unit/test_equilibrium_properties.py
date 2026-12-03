"""Every equilibrium solve returns the physical root of its mass balances, to rounding.

The oracle is the model's own balance written in ``fractions.Fraction``. A double converts to a
Fraction exactly, so the sign of the balance at ``x·(1 ± k·eps)`` is known with certainty: a
returned free concentration whose two neighbours give opposite signs lies within ``k·eps`` of the
root. Every balance here is strictly increasing in its free concentration, so a sign change
certifies *the* (unique, positive) physical root. Every other species is compared with its exact
value from the exact root through the laws of mass action, and every mass balance is summed
exactly, so together the checks cover the whole defining system (mass action and conservation),
not only the reduced balance. No floating-point solver is involved in the reference.

Domain: every constant from 0 and 1e-8 to 1e308 1/M, totals 1 nM to 1 mM, partners from absent to
1e3-fold excess through exact equivalence and its 1e-9 neighbours, restricted to ``Ka·x0 < 1e300``
(and ``K1·K2·L² < 1e300``), the range the module claims. There the answer is a certified root, or
NaN exactly where the root lies below the smallest normal double (the module's documented
sentinel), which the oracle confirms by the sign of the balance there.

Tolerances (eps = 2.2e-16, unit roundoff u = eps/2):

* root, 8 eps: the solves stop on a relative step of 4 eps (``_ROOT_RTOL``) and end on the sign of
  the balance; DBA's closed form is within 2 eps. 8 is that claim with a factor 2.
* species, 32 eps relative + 8·2⁻¹⁰⁷⁴ absolute: the root error (8 eps) times the largest
  log-sensitivity of a species to its free concentration (2, for the doubly bound complex
  ``C·b/D``; at most 1 for every other species), plus the rounding of the at most five operations
  forming it (2.5 eps): 18.5 eps, rounded up. A species whose exact value is subnormal carries an
  absolute rounding of half the subnormal spacing per operation.
* balances, 8 eps of the total: a partner balance (``D + HD = d0``) shares one rounded ``1 + u``
  and adds three more roundings, <= 1 eps. The balance a solve iterates on errs by
  (root error)·x·f'(x) <= 4 eps·total, since x·f'(x) <= total, plus the rounding of the species
  (2 eps): 6 eps. DBA: both frees within 2 eps, HD their product: 5 eps.
* diluted balances, 10 eps against the *exact* diluted total ``c·(1 − x/c_T)``: the code's total
  rounds three times and its cancellation is amplified by q/(1 − q) <= 1 for a final dilution
  q = x/c_T <= 1/2: <= 4u = 2 eps beyond the 8 above.
* bounds: every species >= 0 exactly (a product or quotient of non-negative numbers, so rounding
  cannot flip a sign); <= its total within the species tolerance (the exact species is <= its
  total, but its rounded value may exceed it by an eps or two).
"""

import math
import sys
from fractions import Fraction as F

import numpy as np
import pytest
from hypothesis import assume, example, given
from hypothesis import strategies as st

from core.assays.dba import DBAAssay
from core.assays.gda import GDAAssay
from core.assays.h2g import H2GAssay
from core.assays.hg2 import HG2Assay
from core.assays.ida import IDAAssay
from core.models.equilibrium import (
    competitive_signal_point,
    competitive_species_point,
    dba_species,
    gda_species,
    h2g_species,
    hg2_species,
    ida_species,
)
from core.units import Q_

EPS = F(sys.float_info.epsilon)
TINY = F(sys.float_info.min)
SUBNORMAL = 8 * F(2) ** -1074
ROOT_EPS, SPECIES_EPS, BALANCE_EPS, DILUTED_EPS = 8, 32, 8, 10

# ---------------------------------------------------------------------------
# Exact-rational oracle
# ---------------------------------------------------------------------------


def _host_balance(Kg, Kd, h0, d0, g0):
    """Competitive host balance ``[H] + [HD] + [HG] − h0`` as a function of free host."""
    Kg, Kd, h0, d0, g0 = map(F, (Kg, Kd, h0, d0, g0))
    return lambda h: h + d0 * Kd * h / (1 + Kd * h) + g0 * Kg * h / (1 + Kg * h) - h0


def _ligand_balance(K1, K2, core, ligand):
    """Stepwise 1:2 ligand balance ``l + [CL] + 2·[CL2] − L`` as a function of free ligand."""
    K1, K2, core, ligand = map(F, (K1, K2, core, ligand))
    return lambda x: x + core * (K1 * x + 2 * K1 * K2 * x * x) / (1 + K1 * x + K1 * K2 * x * x) - ligand


def _one_to_one_balance(K, total, partner):
    """1:1 balance ``z + [complex] − total`` times ``1 + K·z``: a quadratic in the free ``z``."""
    K, total, partner = map(F, (K, total, partner))
    return lambda z: K * z * z + (K * (partner - total) + 1) * z - total


def _below_tiny(f, total):
    """The root of the increasing balance *f* lies below the smallest normal double."""
    return total > 0 and f(TINY) > 0


def _certify(f, x, total, what):
    """*x* is within ROOT_EPS of the unique root of the increasing balance *f* (0 when the total is 0)."""
    if total == 0.0:
        assert x == 0.0, f'{what}: free {x!r} with a zero total'
        return F(0)
    assert math.isfinite(x) and x > 0.0, f'{what}: free concentration {x!r}'
    lo, hi = F(x) * (1 - ROOT_EPS * EPS), F(x) * (1 + ROOT_EPS * EPS)
    assert f(lo) < 0 < f(hi), f'{what}: {x!r} is not within {ROOT_EPS} eps of the root'
    for _ in range(20):  # exact bisection of the certified bracket: the root to 1e-20 relative
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return (lo + hi) / 2


def _close(got, exact, k_eps, what):
    assert abs(F(got) - exact) <= k_eps * EPS * abs(exact) + SUBNORMAL, f'{what}: {got!r} against {float(exact)!r}'


def _non_negative(species, what):
    for k, v in species.items():
        assert v >= 0.0, f'{what}: [{k}] = {v!r}'  # NaN fails too


def _at_most(value, total, what):
    assert F(value) <= F(total) * (1 + SPECIES_EPS * EPS), f'{what}: {value!r} above its total {total!r}'


def _no_speciation(species, documented, what):
    """NaN is reported only where the root lies below the smallest normal double, and then for every species."""
    assert documented, f'{what}: NaN, but the root is a normal double'
    assert all(math.isnan(v) for v in species.values()), f'{what}: partly NaN {species}'


def check_competitive(got, Kg, Kd, h0, d0, g0):
    """Root, species, bounds and the three balances of one competitive point (*got*: floats)."""
    what = f'competitive Kg={Kg!r} Kd={Kd!r} h0={h0!r} d0={d0!r} g0={g0!r}'
    f = _host_balance(Kg, Kd, h0, d0, g0)
    if math.isnan(got['H']):
        return _no_speciation(got, _below_tiny(f, h0), what)
    _non_negative(got, what)
    h = _certify(f, got['H'], h0, what)
    d, g = F(d0) / (1 + F(Kd) * h), F(g0) / (1 + F(Kg) * h)
    exact = {'H': h, 'D': d, 'G': g, 'HD': F(Kd) * h * d, 'HG': F(Kg) * h * g}
    for k in exact:
        _close(got[k], exact[k], SPECIES_EPS, f'[{k}] at {what}')
    _close(F(got['H']) + F(got['HD']) + F(got['HG']), F(h0), BALANCE_EPS, f'host balance at {what}')
    _close(F(got['D']) + F(got['HD']), F(d0), BALANCE_EPS, f'dye balance at {what}')
    _close(F(got['G']) + F(got['HG']), F(g0), BALANCE_EPS, f'guest balance at {what}')
    for k, total in (('H', h0), ('D', d0), ('G', g0), ('HD', min(h0, d0)), ('HG', min(h0, g0))):
        _at_most(got[k], total, f'[{k}] at {what}')


def check_stepwise(free_ligand, free_core, single, double, K1, K2, core, ligand, what):
    """Root, species, bounds and both balances of one stepwise 1:2 point (the core binds two ligands)."""
    what = f'{what} K1={K1!r} K2={K2!r} core={core!r} ligand={ligand!r}'
    species = {'free ligand': free_ligand, 'free core': free_core, 'CL': single, 'CL2': double}
    f = _ligand_balance(K1, K2, core, ligand)
    if math.isnan(free_ligand):
        return _no_speciation(species, _below_tiny(f, ligand), what)
    _non_negative(species, what)
    x = _certify(f, free_ligand, ligand, what)
    c = F(core) / (1 + F(K1) * x + F(K1) * F(K2) * x * x)
    for name, got, exact in (
        ('free ligand', free_ligand, x),
        ('free core', free_core, c),
        ('CL', single, F(K1) * c * x),
        ('CL2', double, F(K1) * F(K2) * c * x * x),
    ):
        _close(got, exact, SPECIES_EPS, f'{name} at {what}')
    _close(F(free_ligand) + F(single) + 2 * F(double), F(ligand), BALANCE_EPS, f'ligand balance at {what}')
    _close(F(free_core) + F(single) + F(double), F(core), BALANCE_EPS, f'core balance at {what}')
    for name, value, total in (
        ('free ligand', free_ligand, ligand),
        ('free core', free_core, core),
        ('CL', single, min(core, ligand)),
        ('CL2', double, min(core, ligand / 2)),
    ):
        _at_most(value, total, f'{name} at {what}')


def check_dba(free_fixed, free_titrant, hd, K, fixed, x, what):
    """Both frees certified, [HD], bounds and both balances of one 1:1 point."""
    what = f'{what} K={K!r} titrant={x!r} fixed={fixed!r}'
    species = {'free fixed': free_fixed, 'free titrant': free_titrant, 'HD': hd}
    f_fixed, f_titrant = _one_to_one_balance(K, fixed, x), _one_to_one_balance(K, x, fixed)
    if any(math.isnan(v) for v in species.values()):
        return _no_speciation(species, _below_tiny(f_fixed, fixed) or _below_tiny(f_titrant, x), what)
    _non_negative(species, what)
    y = _certify(f_fixed, free_fixed, fixed, what)
    z = _certify(f_titrant, free_titrant, x, what)
    _close(hd, F(K) * y * z, SPECIES_EPS, f'[HD] at {what}')
    _close(F(free_fixed) + F(hd), F(fixed), BALANCE_EPS, f'fixed balance at {what}')
    _close(F(free_titrant) + F(hd), F(x), BALANCE_EPS, f'titrant balance at {what}')
    for name, value, total in (
        ('free fixed', free_fixed, fixed),
        ('free titrant', free_titrant, x),
        ('HD', hd, min(fixed, x)),
    ):
        _at_most(value, total, f'{name} at {what}')


# ---------------------------------------------------------------------------
# Strategies
# ---------------------------------------------------------------------------


def log_uniform(lo, hi):
    return st.floats(lo, hi).map(lambda e: 10.0**e)


def log10_product(*factors):
    """log10 of a product of non-negative doubles, without overflowing (-inf when one is zero)."""
    return sum(math.log10(v) if v > 0 else -math.inf for v in factors)


# Zero, the default Ka box ends (1e-8, 1e12), an ordinary value, and constants far beyond the box, up to
# where a constant times a total, or the start h0/(1 + Kd·d0 + Kg·g0), leaves the normal doubles: below
# Ka·c ≈ 1e298 the competitive solve's underflowed-start branch is never reached.
CONSTANT_EDGES = (0.0, 1e-8, 1.0, 1e6, 1e12, 1e20, 1e100, 1e200, 1e300, 1e305, 1e308)
CONSTANTS = st.one_of(st.sampled_from(CONSTANT_EDGES), log_uniform(-8, 12), log_uniform(12, 308))
TOTALS = st.one_of(st.sampled_from((1e-9, 1e-6, 1e-3)), log_uniform(-9, -3))
# Partner / reference ratios: absent, 1e3 deficit, either side of equivalence at 1e-9, exact
# equivalence, two-fold, 1e3 excess, and anything in between.
RATIO_EDGES = (0.0, 1e-3, 1 - 1e-9, 1.0, 1 + 1e-9, 2.0, 1e3)
RATIOS = st.one_of(st.sampled_from(RATIO_EDGES), log_uniform(-3, 3))
# Ligand per core: both stoichiometric points of a 1:2 system (L = C, L = 2C) and their 1e-9 neighbours.
STEPWISE_EDGES = (0.0, 1e-3, 1 - 1e-9, 1.0, 1 + 1e-9, 2 * (1 - 1e-9), 2.0, 2 * (1 + 1e-9), 1e3)
STEPWISE_RATIOS = st.one_of(st.sampled_from(STEPWISE_EDGES), log_uniform(-3, 3))
# log10 of the largest Ka·x0 (and K1·K2·L²) drawn: beyond it is the sentinel tests' territory
# (tests/unit/test_equilibrium_precision.py).
IN_RANGE = 300
# The second step is drawn below a quarter of the largest double, where 4·K2 still is one: above it the
# stepwise solve has no speciation, a bug the strict xfail below pins. Drop this bound with that marker.
K2_SOLVED = sys.float_info.max / 4


@st.composite
def competitive_points(draw):
    """(Kg, Kd, h0, d0, g0); a quarter of the points at the joint equivalence d0 + g0 = h0."""
    Kg, Kd, h0 = draw(CONSTANTS), draw(CONSTANTS), draw(TOTALS)
    d0, g0 = h0 * draw(RATIOS), h0 * draw(RATIOS)
    joint = draw(st.sampled_from(('none', 'none', 'g0', 'd0')))
    if joint == 'g0':
        g0 = max(h0 - d0, 0.0)
    elif joint == 'd0':
        d0 = max(h0 - g0, 0.0)
    top = max(h0, d0, g0)
    assume(log10_product(Kd, top) < IN_RANGE and log10_product(Kg, top) < IN_RANGE)
    return Kg, Kd, h0, d0, g0


def second_constants(K1):
    """The second step equal to the first, statistical (K1/4, the edge of concavity), absent, or anywhere."""
    return st.one_of(st.sampled_from((K1, K1 / 4, 0.0, 1e3)), CONSTANTS, log_uniform(-6, 6).map(lambda r: K1 * r))


@st.composite
def stepwise_points(draw):
    """(K1, K2, core, ligand)."""
    K1 = draw(CONSTANTS)
    K2, core = draw(second_constants(K1)), draw(TOTALS)
    ligand = core * draw(STEPWISE_RATIOS)
    top = max(core, ligand)
    assume(K2 <= K2_SOLVED)
    assume(log10_product(K1, K2, ligand, ligand) < IN_RANGE)
    assume(log10_product(K1, top) < IN_RANGE and log10_product(K2, top) < IN_RANGE)
    return K1, K2, core, ligand


@st.composite
def dba_points(draw):
    """(K, fixed, titrant)."""
    K, fixed = draw(CONSTANTS), draw(TOTALS)
    x = fixed * draw(RATIOS)
    assume(log10_product(K, max(x, fixed)) < IN_RANGE)
    return K, fixed, x


# ---------------------------------------------------------------------------
# Examples: structured regimes, regression pins and hand-picked cases
# ---------------------------------------------------------------------------

GRID_CONSTANTS = (1e-8, 1e6, 1e12, 1e20, 1e100)
GRID_TOTALS = (1e-9, 1e-6, 1e-3)
GRID_RATIOS = (0.0, 1e-3, 1 - 1e-9, 1.0, 1 + 1e-9, 1e3)


def _competitive_grid(Kg):
    """Weak to 1e100, nM to mM, every partner ratio, in both the GDA and the IDA arrangement.

    The point ``titrant = h0 − fixed`` is the joint equivalence ``d0 + g0 = h0``, where free host
    is smallest against the totals.
    """
    points = []
    for h0 in GRID_TOTALS:
        for fixed_ratio in (0.25, 1.0, 1e3):
            fixed = fixed_ratio * h0
            for x in [r * h0 for r in GRID_RATIOS] + [max(h0 - fixed, 0.0)]:
                points += [(Kg, 1e7, h0, x, fixed), (Kg, 1e7, h0, fixed, x)]
    return points


def _stepwise_grid(K1):
    """Both stoichiometric points and their 1e-9 neighbours, 1e3 excess either way, for K2 = K1 and K2 = 1e3."""
    per_core = (1e-3, 1 - 1e-9, 1.0, 1 + 1e-9, 2 * (1 - 1e-9), 2.0, 2 * (1 + 1e-9), 1e3)
    points = []
    for K2 in (K1, 1e3):
        for fixed in GRID_TOTALS:
            points += [(K1, K2, fixed, r * fixed) for r in per_core]  # HG2: the fixed host is the core
            points += [(K1, K2, fixed / r, fixed) for r in per_core]  # H2G: the fixed host is the ligand
    return points


# Both directions up to 1e200 1/M, where the square of the linear coefficient exceeds a double.
DBA_GRID = [(K, fixed, r * fixed) for K in (*GRID_CONSTANTS, 1e200) for fixed in GRID_TOTALS for r in GRID_RATIOS]

# The rounding error of the balance is 9.0e-16 relative here, just above the 8.9e-16 step the solve
# stops at, so only the sign of the balance can say the root has been reached.
ROUNDING_FLOOR = [
    (104712854.80508985, 1e7, 1e-6, 1.379310344827586e-07, 2e-6),
    (77.9730038274983, 24236.917072128028, 0.0032810889114772805, 0.006370894921627029, 0.0026660639949532853),
]
# The bound h0/(1 + Kd·d0 + Kg·g0) underflows a factor sqrt(Ka·c) below the root at an equivalence
# point, which says nothing about the root: at Ka·c ≈ 1e302 the root is 1e-157 M.
FAR_ABOVE_LOWER_BOUND = [(0.0, 1e308, 1e-6, 1e-6, 0.0), (0.0, 5e307, 1e-6, 1e-6, 0.0)]
EXTREME = [(1e50, 1e50, 1e-30, 1e-6, 1.0), (1e50, 1e50, 1e-30, 1e-5, 1.0)]  # free host near 1e-80 M
ROOT_ROBUSTNESS = [  # the weak and strong limit of each constant at h0, d0, g0 = 10, 5, 20 µM
    (Kg, Kd, 10e-6, 5e-6, 20e-6) for Kd, Kg in ((1.0, 1.0), (1.0, 1e10), (1e10, 1.0), (1e10, 1e10), (1e4, 1e7))
]
INDEPENDENT = [(1.5e6, 5e5, 10e-6, 5e-6, 20e-6)]

# K1·K2 passes 1e308 far below where the balance does: the root sits near 1/sqrt(K1·K2), so K1·K2·l²
# is of order one there and the speciation is an ordinary double.
STEPWISE_OVERFLOWING_PRODUCT = [(1e200, 1e200, 4e-6, 2e-6), (1e200, 1e200, 4e-6, 4e-6), (1e160, 1e160, 1e-6, 1e-6)]
_G_HG2 = np.linspace(1e-6, 1.2e-3, 25).tolist()
_G_H2G = np.linspace(1e-6, 6e-4, 25).tolist()
_G_ROBUST = np.linspace(1e-6, 1e-3, 15).tolist()
STEPWISE_CONSERVATION = [(1e6, 2e5, 3e-4, g) for g in _G_HG2] + [(1e6, 2e5, g, 3e-4) for g in _G_H2G]
STEPWISE_FULL_SYSTEM = [(1e6, 2e5, 3e-4, 4e-4), (1e6, 2e5, 1e-4, 4e-4)]  # HG2 h0 = 0.3 mM; H2G h0 = 0.4 mM
STEPWISE_ROBUSTNESS = [  # h0 = 0.3 mM, the guest from 1 µM to 1 mM, as HG2 and as H2G
    point
    for K1, K2 in ((1.0, 1.0), (1e8, 1.0), (1.0, 1e8), (1e8, 1e8), (1e6, 2e5))
    for g in _G_ROBUST
    for point in ((K1, K2, 3e-4, g), (K1, K2, g, 3e-4))
]

# Strong binding leaves the fixed species many orders below the totals; written as (−b + √(b² + 4ac))/2a
# its free concentration would be the difference of two numbers equal to every digit once Ka·c > 1e12.
DBA_DIGITS = [(K, 6e-6, x) for K in (1e6, 1e12, 1e18) for x in (9e-6, 30e-6)]
DBA_PHYSICAL = [(1.0, 1e-5, 5e-6), (1e10, 1e-5, 5e-6)]  # DtoH: fixed host 10 µM, titrated dye 5 µM
DBA_INDEPENDENT = [(5e5, 10e-6, d) for d in (1e-6, 10e-6, 50e-6)]

# ---------------------------------------------------------------------------
# The solves
# ---------------------------------------------------------------------------

SIGNAL = (100.0, 5e7, 3e8)  # I0, I_dye_free, I_dye_bound


@given(points=st.lists(competitive_points(), min_size=1, max_size=12))
@example(points=_competitive_grid(GRID_CONSTANTS[0]))
@example(points=_competitive_grid(GRID_CONSTANTS[1]))
@example(points=_competitive_grid(GRID_CONSTANTS[2]))
@example(points=_competitive_grid(GRID_CONSTANTS[3]))
@example(points=_competitive_grid(GRID_CONSTANTS[4]))
@example(points=ROUNDING_FLOOR)
@example(points=FAR_ABOVE_LOWER_BOUND)
@example(points=EXTREME)
@example(points=ROOT_ROBUSTNESS + INDEPENDENT)
def test_competitive_speciation_is_the_certified_root(points):
    """GDA, IDA and the scalar solve give one physical root, with every species and balance to rounding."""
    for Kg, Kd, h0, d0, g0 in points:
        point = {k: float(v) for k, v in competitive_species_point(Kg, Kd, h0, d0, g0).items()}
        check_competitive(point, Kg, Kd, h0, d0, g0)
        # The titration solves are the scalar solve, bit for bit, and so is the scalar signal.
        for sp in (gda_species(Kg, Kd, h0, np.array([d0]), g0), ida_species(Kg, Kd, h0, d0, np.array([g0]))):
            assert list(sp) == ['H', 'D', 'G', 'HD', 'HG']
            grid = np.array([float(sp[k][0]) for k in sp])
            assert np.array_equal(grid, np.array([point[k] for k in sp]), equal_nan=True), (Kg, Kd, h0, d0, g0)
        I0, I_free, I_bound = SIGNAL
        signal = competitive_signal_point(I0, Kg, I_free, I_bound, Kd, h0, d0, g0)
        expected = I0 + I_free * point['D'] + I_bound * point['HD']
        assert signal == expected or (math.isnan(signal) and math.isnan(expected))


@given(points=st.lists(stepwise_points(), min_size=1, max_size=12))
@example(points=_stepwise_grid(GRID_CONSTANTS[0]))
@example(points=_stepwise_grid(GRID_CONSTANTS[1]))
@example(points=_stepwise_grid(GRID_CONSTANTS[2]))
@example(points=_stepwise_grid(GRID_CONSTANTS[3]))
@example(points=_stepwise_grid(GRID_CONSTANTS[4]))
@example(points=STEPWISE_OVERFLOWING_PRODUCT)
@example(points=STEPWISE_CONSERVATION + STEPWISE_FULL_SYSTEM)
@example(points=STEPWISE_ROBUSTNESS)
def test_stepwise_speciation_is_the_certified_root(points):
    """HG2 (core = host, ligand = guest) and H2G (core = guest, ligand = host) of the same system."""
    for K1, K2, core, ligand in points:
        sp = hg2_species(K1, K2, core, np.array([ligand]))
        assert list(sp) == ['H', 'G', 'HG', 'HG2']
        check_stepwise(*(float(sp[k][0]) for k in ('G', 'H', 'HG', 'HG2')), K1, K2, core, ligand, 'HG2')
        sp = h2g_species(K1, K2, ligand, np.array([core]))
        assert list(sp) == ['H', 'G', 'HG', 'H2G']
        check_stepwise(*(float(sp[k][0]) for k in ('H', 'G', 'HG', 'H2G')), K1, K2, core, ligand, 'H2G')


@pytest.mark.xfail(
    strict=True,
    reason='_solve_free_ligand_12 computes 4.0 * K2 * x left to right, which overflows for any K2 > 4.5e307',
)
def test_a_second_step_beyond_a_quarter_of_the_largest_double_still_has_its_speciation():
    """The root is an ordinary double here (free guest 1.5e-154 M in the first case) and no sentinel applies.

    Once ``4.0 * (K2 * x)`` is written, drop the marker and ``K2_SOLVED``, and add these points to the
    stepwise property as an example.
    """
    for K1, K2, core, ligand in ((1.0, 5e307, 1e-6, 1e-6), (0.0, 1e308, 1e-9, 1e-12)):
        sp = hg2_species(K1, K2, core, np.array([ligand]))
        check_stepwise(*(float(sp[k][0]) for k in ('G', 'H', 'HG', 'HG2')), K1, K2, core, ligand, 'HG2')


@given(points=st.lists(dba_points(), min_size=1, max_size=12), mode=st.sampled_from(('HtoD', 'DtoH')))
@example(points=DBA_GRID, mode='HtoD')
@example(points=DBA_GRID, mode='DtoH')
@example(points=DBA_DIGITS + DBA_PHYSICAL + DBA_INDEPENDENT + [(5e5, 10e-6, 5e-6)], mode='DtoH')
# With the DtoH point (5e5, 10 µM, 5 µM): one physical state labelled both ways, where DtoH once
# read the free host for the free dye.
@example(points=[(5e5, 5e-6, 10e-6)], mode='HtoD')
def test_dba_speciation_is_the_certified_root(points, mode):
    """Both frees of the 1:1 closed form are certified roots, in either direction of titration."""
    fixed_key, titrant_key = ('D', 'H') if mode == 'HtoD' else ('H', 'D')
    for K, fixed, x in points:
        sp = dba_species(K, np.array([x]), fixed, mode=mode)
        assert list(sp) == ['H', 'D', 'HD']
        check_dba(float(sp[fixed_key][0]), float(sp[titrant_key][0]), float(sp['HD'][0]), K, fixed, x, mode)


# ---------------------------------------------------------------------------
# The assays: species() and forward_model() are one solve, diluted or not
# ---------------------------------------------------------------------------

_SPECIES_KEYS = {
    'DBA_HtoD': ['H', 'D', 'HD'],
    'DBA_DtoH': ['H', 'D', 'HD'],
    'GDA': ['H', 'D', 'G', 'HD', 'HG'],
    'IDA': ['H', 'D', 'G', 'HD', 'HG'],
    'HG2': ['H', 'G', 'HG', 'HG2'],
    'H2G': ['H', 'G', 'HG', 'H2G'],
}
_FIXED_KEYS = {
    'DBA_HtoD': ('fixed_conc',),
    'DBA_DtoH': ('fixed_conc',),
    'GDA': ('h0', 'g0'),
    'IDA': ('h0', 'd0'),
    'HG2': ('h0',),
    'H2G': ('h0',),
}


@st.composite
def assay_cases(draw):
    """(kind, titrant, conditions, binding constants, signal coefficients, (stock, contains) or None)."""
    kind = draw(st.sampled_from(list(_SPECIES_KEYS)))
    stepwise = kind in ('HG2', 'H2G')
    scale = draw(TOTALS)
    ratios = draw(st.lists(STEPWISE_RATIOS if stepwise else RATIOS, min_size=1, max_size=8))
    x = np.array(sorted(scale * r for r in ratios))
    positive = st.one_of(st.sampled_from(RATIO_EDGES[1:]), log_uniform(-3, 3))
    conditions = {key: scale * draw(positive) for key in _FIXED_KEYS[kind]}
    if kind == 'GDA':
        conditions['g0'] = scale * draw(RATIOS)  # GDA allows no guest
    if kind in ('GDA', 'IDA'):
        conditions['Ka_dye'] = draw(CONSTANTS.filter(lambda k: k > 0))
    kas = [draw(CONSTANTS)]
    if stepwise:
        kas.append(draw(second_constants(kas[0])))
        assume(kas[1] <= K2_SOLVED)
    coefficients = [draw(st.floats(-1e3, 1e3))] + [
        draw(st.sampled_from((-1, 1))) * draw(log_uniform(4, 10)) for _ in range(4 if stepwise else 2)
    ]
    dilution = None
    if draw(st.booleans()):
        final = draw(st.floats(0.01, 0.5))  # the largest fraction of the cuvette that came from the stock
        stock = float(x.max()) / final if x.max() > 0 else scale
        keys = _FIXED_KEYS[kind]
        contains = tuple(k for k in keys if len(keys) > 1 and draw(st.booleans()))
        dilution = (stock, contains[: len(keys) - 1])  # never every fixed concentration (refused by the assay)
    top = max([float(x.max())] + [v for k, v in conditions.items() if k != 'Ka_dye'])
    assume(all(log10_product(k, top) < IN_RANGE for k in [*kas, conditions.get('Ka_dye', 0.0)]))
    if stepwise:
        assume(log10_product(kas[0], kas[1], top, top) < IN_RANGE)
    return kind, x, conditions, kas, coefficients, dilution


def _build(kind, x, conditions, dilution):
    common = dict(x_data=Q_(x, 'M'), y_data=Q_(np.zeros_like(x), 'au'))
    if dilution is not None:
        common.update(titrant_stock=Q_(dilution[0], 'M'), stock_contains=dilution[1])
    q = {k: Q_(v, '1/M' if k == 'Ka_dye' else 'M') for k, v in conditions.items()}
    if kind.startswith('DBA'):
        return DBAAssay(**common, mode=kind[4:], **q)
    return {'GDA': GDAAssay, 'IDA': IDAAssay, 'HG2': HG2Assay, 'H2G': H2GAssay}[kind](**common, **q)


def _exact_total(value, x, dilution, key):
    """c·(1 − x/c_T) in exact arithmetic for a species the stock does not contain; c otherwise."""
    if dilution is None or key in dilution[1]:
        return F(value)
    return F(value) * (1 - F(x) / F(dilution[0]))


def _rebuild(kind, coefficients, sp):
    """The signal of each assay from its species, written from the registry's signal model."""
    if kind in ('HG2', 'H2G'):
        I0, I_G, I_H, I_c1, I_c2 = coefficients
        return I0 + I_G * sp['G'] + I_H * sp['H'] + I_c1 * sp['HG'] + I_c2 * sp['HG2' if kind == 'HG2' else 'H2G']
    I0, I_dye_free, I_dye_bound = coefficients
    return I0 + I_dye_free * sp['D'] + I_dye_bound * sp['HD']


_X = np.linspace(0.0, 30e-6, 8)
_DILUTED_X = np.linspace(1e-7, 50e-6, 25)
SPECIATION_CASES = [  # every assay on 0 to 30 µM, undiluted
    ('DBA_HtoD', _X, {'fixed_conc': 6e-6}, [1e6], [12.0, 5e7, 3e8], None),
    ('DBA_DtoH', _X, {'fixed_conc': 6e-6}, [1e6], [12.0, 5e7, 3e8], None),
    ('GDA', _X, {'h0': 4.3e-6, 'g0': 6e-6, 'Ka_dye': 1e5}, [1e6], [5.0, 4e7, 2e8], None),
    ('IDA', _X, {'h0': 4.3e-6, 'd0': 6e-6, 'Ka_dye': 1e5}, [1e6], [5.0, 4e7, 2e8], None),
    ('HG2', _X, {'h0': 5e-6}, [1e6, 2e5], [3.0, 1e6, 0.0, 1e7, 5e6], None),
    ('H2G', _X, {'h0': 5e-6}, [1e6, 2e5], [3.0, 1e6, 0.0, 1e7, 5e6], None),
]
DILUTION_CASES = [  # 10 % final dilution, and a stock that holds one of GDA's fixed species
    ('IDA', _DILUTED_X, {'h0': 10e-6, 'd0': 5e-6, 'Ka_dye': 5e5}, [2e6], [0.0, 1.0, 1.0], (5e-4, ())),
    ('DBA_DtoH', _DILUTED_X, {'fixed_conc': 10e-6}, [5e5], [0.0, 1.0, 1.0], (5e-4, ())),
    ('HG2', np.linspace(1e-7, 1.2e-3, 25), {'h0': 3e-4}, [1e6, 2e5], [0.0, 1.0, 0.0, 1.0, 1.0], (1.2e-2, ())),
    ('GDA', _X, {'h0': 4.3e-6, 'g0': 6e-6, 'Ka_dye': 1e5}, [1e6], [5.0, 4e7, 2e8], (1e-4, ('g0',))),
    ('H2G', _X, {'h0': 5e-6}, [1e6, 2e5], [3.0, 1e6, 0.0, 1e7, 5e6], (1e-4, ())),
]


@given(case=assay_cases())
@example(case=SPECIATION_CASES[0])
@example(case=SPECIATION_CASES[1])
@example(case=SPECIATION_CASES[2])
@example(case=SPECIATION_CASES[3])
@example(case=SPECIATION_CASES[4])
@example(case=SPECIATION_CASES[5])
@example(case=DILUTION_CASES[0])
@example(case=DILUTION_CASES[1])
@example(case=DILUTION_CASES[2])
@example(case=DILUTION_CASES[3])
@example(case=DILUTION_CASES[4])
def test_assay_species_rebuild_the_signal_and_close_the_diluted_balances(case):
    """The curve the app plots is the speciation it shows, and each point is solved at its own diluted totals.

    Every point is certified at the totals the solve was handed (``fixed_total``), and the fixed
    species' balances close against the diluted totals computed here exactly, independently of it.
    """
    kind, x, conditions, kas, coefficients, dilution = case
    assay = _build(kind, x, conditions, dilution)
    params = np.array([*kas, *coefficients])
    sp = assay.species(params)
    assert list(sp) == _SPECIES_KEYS[kind]
    signal = assay.forward_model(params).magnitude
    assert np.array_equal(signal, _rebuild(kind, coefficients, sp), equal_nan=True), (
        f'{kind}: signal is not its species'
    )

    totals = {key: assay.fixed_total(key, x) for key in _FIXED_KEYS[kind]}  # what the solve was handed
    for i, xi in enumerate(x.tolist()):
        used = {key: float(np.broadcast_to(t, x.shape)[i]) for key, t in totals.items()}
        exact = {key: _exact_total(conditions[key], xi, dilution, key) for key in _FIXED_KEYS[kind]}
        got = {k: float(v[i]) for k, v in sp.items()}
        what = f'{kind} point {i} dilution={dilution}'
        nan = math.isnan(got['H'])  # the documented sentinel, which the model check confirms
        if kind.startswith('DBA'):
            fixed_key, titrant_key = ('D', 'H') if kind == 'DBA_HtoD' else ('H', 'D')
            check_dba(got[fixed_key], got[titrant_key], got['HD'], kas[0], used['fixed_conc'], xi, what)
            balances = [] if nan else [(F(got[fixed_key]) + F(got['HD']), exact['fixed_conc'])]
        elif kind in ('GDA', 'IDA'):
            other = 'g0' if kind == 'GDA' else 'd0'
            d0, g0 = (xi, used['g0']) if kind == 'GDA' else (used['d0'], xi)
            check_competitive(got, kas[0], conditions['Ka_dye'], used['h0'], d0, g0)
            if nan:
                continue
            partner = F(got['G']) + F(got['HG']) if kind == 'GDA' else F(got['D']) + F(got['HD'])
            balances = [(F(got['H']) + F(got['HD']) + F(got['HG']), exact['h0']), (partner, exact[other])]
        elif kind == 'HG2':
            check_stepwise(got['G'], got['H'], got['HG'], got['HG2'], *kas, used['h0'], xi, what)
            balances = [] if nan else [(F(got['H']) + F(got['HG']) + F(got['HG2']), exact['h0'])]
        else:
            check_stepwise(got['H'], got['G'], got['HG'], got['H2G'], *kas, xi, used['h0'], what)
            balances = [] if nan else [(F(got['H']) + F(got['HG']) + 2 * F(got['H2G']), exact['h0'])]
        for k, (total, exact_total) in enumerate(balances):
            _close(total, exact_total, DILUTED_EPS, f'diluted balance {k} at {what}')
