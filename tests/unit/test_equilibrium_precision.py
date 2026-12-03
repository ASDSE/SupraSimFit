"""Equilibrium solves at their limits: the app's profile grid, closed-form limits and the NaN sentinel.

The certified accuracy of every solve over its whole domain is the property of
``tests/unit/test_equilibrium_properties.py``. Here: every solve of the app's own
profile grid terminates; the limits where two different solves describe the same
chemistry agree to 16 eps (8 eps each); and an input no speciation exists for gives
NaN, never an exception and never a wrong number.
"""

import math
import sys

import numpy as np
import pytest

from core.models.equilibrium import dba_species, gda_species, h2g_species, hg2_species, ida_species

EPS = sys.float_info.epsilon


# ---------------------------------------------------------------------------
# Termination: an iteration that never stops is a point with no speciation
# ---------------------------------------------------------------------------


def test_every_solve_of_a_profiled_titration_returns_a_number():
    """A Ka profile solves the balance at every titration point of every Ka on its grid, so one
    input the iteration does not terminate at puts a hole in the curve. This design and grid are
    the app's own: 401 constants across the default bounds, 15 dye concentrations to 2·h0."""
    h0, Ka_dye, g0 = 5e-7, 1e8, 1e-6
    d0_values = np.linspace(0.0, 2 * h0, 15)
    for Ka_guest in np.geomspace(1e-8, 1e12, 401):
        species = gda_species(Ka_guest, Ka_dye, h0, d0_values, g0)
        assert np.all(np.isfinite(species['H'])), f'no free host at Ka_guest={Ka_guest!r}'
        assert np.all(np.isfinite(species['HD'])), f'no host-dye complex at Ka_guest={Ka_guest!r}'


# ---------------------------------------------------------------------------
# Closed-form limits: two different solves of the same chemistry
# ---------------------------------------------------------------------------


def _assert_same(a, b, what):
    assert abs(a - b) <= 16 * EPS * abs(b), f'{what}: {a!r} against {b!r}'


@pytest.mark.parametrize('K', [1e4, 1e12])
class TestClosedFormLimits:
    h0 = 4e-6
    x = np.array([1e-7, 2e-6, 4e-6, 8e-6, 5e-5])  # includes both stoichiometric points of each limit

    def test_equal_constants_make_dye_and_guest_one_ligand(self, K):
        """Ka_dye = Ka_guest: the host sees one ligand of total d0 + g0 (d0 = g0, so the sum is exact)."""
        half = self.x / 2
        for i, half_i in enumerate(half):
            sp = gda_species(K, K, self.h0, np.array([half_i]), half_i)
            one = dba_species(K, np.array([2 * half_i]), self.h0, mode='DtoH')
            _assert_same(sp['H'][0], one['H'][0], f'[H] at point {i}')
            _assert_same(sp['HD'][0] + sp['HG'][0], one['HD'][0], f'bound host at point {i}')

    @pytest.mark.parametrize('absent', ['g0', 'Ka_guest'])
    def test_no_competitor_is_direct_binding(self, K, absent):
        g0, Kg = (0.0, 1e6) if absent == 'g0' else (3e-6, 0.0)
        sp = gda_species(Kg, K, self.h0, self.x, g0)
        one = dba_species(K, self.x, self.h0, mode='DtoH')
        for k in ('H', 'D', 'HD'):
            for a, b in zip(sp[k], one[k]):
                _assert_same(a, b, f'[{k}]')
        np.testing.assert_array_equal(sp['HG'], 0.0)

    def test_no_second_step_is_one_to_one(self, K):
        one = dba_species(K, self.x, self.h0, mode='DtoH')  # 'dye' stands for the guest
        for sp, second in (
            (hg2_species(K, 0.0, self.h0, self.x), 'HG2'),
            (h2g_species(K, 0.0, self.h0, self.x), 'H2G'),
        ):
            for a, b in zip(sp['G'], one['D']):
                _assert_same(a, b, '[G]')
            for a, b in zip(sp['HG'], one['HD']):
                _assert_same(a, b, '[HG]')
            np.testing.assert_array_equal(sp[second], 0.0)

    def test_statistical_constants_are_two_independent_sites(self, K):
        """K1 = 4·K2: two identical independent sites of constant K1/2, i.e. 1:1 binding to 2·C sites."""
        K1, K2 = 4 * K, K
        for ligand in self.x:
            sites = dba_species(K1 / 2, np.array([ligand]), 2 * self.h0, mode='DtoH')  # 'dye' is the ligand
            hg2 = hg2_species(K1, K2, self.h0, np.array([ligand]))
            _assert_same(hg2['G'][0], sites['D'][0], 'HG2 free guest')
            _assert_same(hg2['HG'][0] + 2 * hg2['HG2'][0], sites['HD'][0], 'HG2 bound guest')
            h2g = h2g_species(K1, K2, ligand, np.array([self.h0]))
            _assert_same(h2g['H'][0], sites['D'][0], 'H2G free host')


# ---------------------------------------------------------------------------
# Sentinel contract: NaN, never an exception and never a wrong number
# ---------------------------------------------------------------------------

_X = np.array([1e-6, 5e-6])
_MODELS = {
    'gda': (lambda Kg, Kd, h0, g0, x=_X: gda_species(Kg, Kd, h0, x, g0), (1e6, 1e7, 4e-6, 2e-6)),
    'ida': (lambda Kg, Kd, h0, d0, x=_X: ida_species(Kg, Kd, h0, d0, x), (1e6, 1e7, 4e-6, 2e-6)),
    'hg2': (lambda K1, K2, h0, x=_X: hg2_species(K1, K2, h0, x), (1e6, 1e5, 4e-6)),
    'h2g': (lambda K1, K2, h0, x=_X: h2g_species(K1, K2, h0, x), (1e6, 1e5, 4e-6)),
    'dba_htod': (lambda K, y, x=_X: dba_species(K, x, y, mode='HtoD'), (1e6, 4e-6)),
    'dba_dtoh': (lambda K, y, x=_X: dba_species(K, x, y, mode='DtoH'), (1e6, 4e-6)),
}


@pytest.mark.parametrize('model', _MODELS)
@pytest.mark.parametrize('bad', [-1.0, math.nan, math.inf])
def test_a_negative_or_non_finite_input_gives_nan_species(model, bad):
    species, nominal = _MODELS[model]
    assert all(np.all(np.isfinite(v)) for v in species(*nominal).values())
    for position in range(len(nominal)):
        args = list(nominal)
        args[position] = bad
        for key, values in species(*args).items():
            assert np.all(np.isnan(values)), f'{model} argument {position} = {bad}: [{key}] = {values}'
    # A bad titrant point is NaN on its own; its neighbour keeps its speciation.
    for key, values in species(*nominal, x=np.array([1e-6, bad])).items():
        assert np.isfinite(values[0]) and np.isnan(values[1]), f'{model} titrant {bad}: [{key}] = {values}'


def test_zero_totals_give_the_unbound_state():
    x = np.array([0.0, 3e-6])
    sp = gda_species(1e6, 1e7, 0.0, x, 2e-6)  # no host: dye and guest stay free
    assert [list(sp[k]) for k in ('H', 'D', 'G', 'HD', 'HG')] == [[0, 0], list(x), [2e-6, 2e-6], [0, 0], [0, 0]]
    sp = ida_species(1e6, 1e7, 4e-6, 0.0, np.array([0.0]))  # host alone
    assert [sp[k][0] for k in ('H', 'D', 'G', 'HD', 'HG')] == [4e-6, 0, 0, 0, 0]
    for species, second in ((hg2_species, 'HG2'), (h2g_species, 'H2G')):
        sp = species(1e6, 1e5, 4e-6, np.array([0.0]))  # no guest
        assert [sp[k][0] for k in ('H', 'G', 'HG', second)] == [4e-6, 0, 0, 0]
        sp = species(1e6, 1e5, 0.0, np.array([3e-6]))  # no host
        assert [sp[k][0] for k in ('H', 'G', 'HG', second)] == [0, 3e-6, 0, 0]
    sp = dba_species(1e6, x, 0.0, mode='HtoD')  # no dye: the titrated host stays free
    assert [list(sp[k]) for k in ('H', 'D', 'HD')] == [list(x), [0, 0], [0, 0]]
    sp = dba_species(1e6, np.array([0.0]), 4e-6, mode='DtoH')
    assert [sp[k][0] for k in ('H', 'D', 'HD')] == [4e-6, 0, 0]


def test_a_speciation_beyond_the_range_of_a_double_is_nan_not_a_wrong_number():
    """No species is reported where K1·K2·l² exceeds 1e308, where a constant times a total does —
    the derivative of the balance is then infinite wherever the iteration stands, so no step can
    reach the root — or where the concentration the solve looks for falls below the smallest
    normal double (2e-308 M) and has no digits left to find."""
    for sp in (
        hg2_species(1e200, 1e200, 4e-6, np.array([1e-5])),  # free guest 1e-5 M: K1·K2·g² = 1e390
        h2g_species(1e200, 1e200, 4e-6, np.array([1e-12])),  # free host 4e-6 M: K1·K2·h² = 1.6e389
        ida_species(1.0, 1e290, 1e19, 1e19, np.array([0.0])),  # Ka_dye·d0 = 1e309, root at 1.9e-102 M
        hg2_species(1e300, 1.0, 1e19, np.array([1e19])),  # K1·h0 = 1e319
        ida_species(1e305, 1e7, 1e-12, 0.0, np.array([1.0])),  # free host 1e-317 M
        dba_species(1e305, np.array([1e-12]), 1.0, mode='HtoD'),
    ):
        assert all(np.all(np.isnan(v)) for v in sp.values())
