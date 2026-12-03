"""Tests for assay constructors accepting pint Quantity conditions."""

import numpy as np
import pint
import pytest

from core.assays.dba import DBAAssay
from core.assays.gda import GDAAssay
from core.assays.h2g import H2GAssay
from core.assays.hg2 import HG2Assay
from core.assays.ida import IDAAssay
from core.units import Q_

# Shared dummy data
_x = Q_(np.linspace(1e-7, 50e-6, 10), 'M')
_y = Q_(np.ones(10), 'au')


# Each assay with its conditions in µM (and Ka_dye in µM⁻¹), and the values in M / M⁻¹ it must hold.
_IN_MICROMOLAR = {
    'GDA': (
        lambda: GDAAssay(x_data=_x, y_data=_y, Ka_dye=Q_(0.5, '1/µM'), h0=Q_(10, 'µM'), g0=Q_(20, 'µM')),
        {'Ka_dye': 5e5, 'h0': 10e-6, 'g0': 20e-6},
    ),
    'IDA': (
        lambda: IDAAssay(x_data=_x, y_data=_y, Ka_dye=Q_(0.5, '1/µM'), h0=Q_(10, 'µM'), d0=Q_(5, 'µM')),
        {'Ka_dye': 5e5, 'h0': 10e-6, 'd0': 5e-6},
    ),
    'DBA': (
        lambda: DBAAssay(x_data=_x, y_data=_y, fixed_conc=Q_(10, 'µM'), mode='DtoH'),
        {'fixed_conc': 10e-6},
    ),
    'HG2': (lambda: HG2Assay(x_data=_x, y_data=_y, h0=Q_(300, 'µM')), {'h0': 3e-4}),
    'H2G': (lambda: H2GAssay(x_data=_x, y_data=_y, h0=Q_(300, 'µM')), {'h0': 3e-4}),
}


@pytest.mark.parametrize('name', list(_IN_MICROMOLAR))
def test_conditions_in_another_unit_are_held_in_base_units(name):
    build, expected = _IN_MICROMOLAR[name]
    assay = build()
    for key, value in expected.items():
        held = getattr(assay, key)
        assert str(held.units) == ('1 / molar' if key == 'Ka_dye' else 'molar'), key
        assert held.magnitude == pytest.approx(value, rel=1e-12), key


class TestGDAQuantityConditions:
    """GDA assay accepts Quantity conditions with dimensional validation."""

    def test_bare_float_conditions_rejected(self):
        with pytest.raises(TypeError, match='Ka_dye must be a pint Quantity'):
            GDAAssay(
                x_data=_x,
                y_data=_y,
                Ka_dye=5e5,
                h0=10e-6,
                g0=20e-6,
            )

    def test_wrong_dimensionality_Ka_raises(self):
        with pytest.raises(pint.DimensionalityError):
            GDAAssay(
                x_data=_x,
                y_data=_y,
                Ka_dye=Q_(10, 'µM'),  # concentration, not 1/concentration
                h0=Q_(10e-6, 'M'),
                g0=Q_(20e-6, 'M'),
            )

    def test_wrong_dimensionality_h0_raises(self):
        with pytest.raises(pint.DimensionalityError):
            GDAAssay(
                x_data=_x,
                y_data=_y,
                Ka_dye=Q_(5e5, '1/M'),
                h0=Q_(10, '1/M'),  # 1/M is not a concentration
                g0=Q_(20e-6, 'M'),
            )


class TestIDAQuantityConditions:
    """IDA assay accepts Quantity conditions with dimensional validation."""

    def test_bare_float_conditions_rejected(self):
        with pytest.raises(TypeError, match='Ka_dye must be a pint Quantity'):
            IDAAssay(x_data=_x, y_data=_y, Ka_dye=5e5, h0=10e-6, d0=1e-6)

    def test_wrong_dimensionality_d0_raises(self):
        with pytest.raises(pint.DimensionalityError):
            IDAAssay(
                x_data=_x,
                y_data=_y,
                Ka_dye=Q_(5e5, '1/M'),
                h0=Q_(10e-6, 'M'),
                d0=Q_(5, '1/M'),  # wrong: should be concentration
            )


class TestDBAQuantityConditions:
    """DBA assay accepts Quantity fixed_conc with dimensional validation."""

    def test_bare_float_fixed_conc_rejected(self):
        with pytest.raises(TypeError, match='fixed_conc must be a pint Quantity'):
            DBAAssay(x_data=_x, y_data=_y, fixed_conc=10e-6, mode='DtoH')

    def test_wrong_dimensionality_fixed_conc_raises(self):
        with pytest.raises(pint.DimensionalityError):
            DBAAssay(
                x_data=_x,
                y_data=_y,
                fixed_conc=Q_(10, '1/M'),  # wrong: should be concentration
                mode='DtoH',
            )
