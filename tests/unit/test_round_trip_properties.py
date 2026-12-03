"""Round trips: what a field writes it reads back, a unit switch keeps the quantity, a record survives its file.

Four groups of properties, each against an oracle written independently of the code under test:

(a) a number field (``gui/plotting/labels.py``) shows a value to six significant figures, half to
    even on its exact binary value, and reads back exactly that, however the number is typed;
(b) a unit switch in the Binding model and Input uncertainty forms keeps the quantity used and
    writes it again in the new unit, and restating an uncertainty keeps its half-width (and the
    centre of a range) as the definitions of σ and range give it;
(c) every record a results file holds reads back from strict JSON field for field and bit for bit;
(d) a measurement file the app writes reads back bit for bit, and a file another program wrote
    reads as the float nearest each decimal.

A round trip closes by construction under a renaming made on both sides, so the vocabulary of the
results file (verdict and basis tokens, layouts) is pinned by the layout tests and the released
results files, not here.
"""

from __future__ import annotations

import json
import math
from dataclasses import fields, replace
from decimal import ROUND_HALF_EVEN, Decimal
from pathlib import Path

import numpy as np
import pytest
from hypothesis import assume, example, given
from hypothesis import strategies as st

from core.assays.registry import ASSAY_REGISTRY, AssayType
from core.data_processing.measurement_set import MeasurementSet
from core.io import load_measurements
from core.io.formats.measurement_writer import write_measurements_csv, write_measurements_txt
from core.pipeline.diagnostics import (
    SKIP_REASONS,
    Conflict,
    FitDiagnostics,
    InputShift,
    MisfitTest,
    Verdict,
)
from core.pipeline.fit_pipeline import ConditionalFit, FitConfig, FitResult, _config_to_dict
from core.pipeline.inputs import TITRANT, AdditionError, ErrorModel, InputSpec, SharedSource, SpecKind
from core.pipeline.noise import NoiseBasis, NoiseLaw
from core.pipeline.varpro import KaInterval
from core.units import Q_, Quantity
from gui.binding import BindingForm
from gui.plot_appearance import _MENUS, BUILT_IN, PlotAppearance
from gui.plotting.labels import (
    FIELD_FIGURES,
    THIN,
    decimal_text,
    field_text,
    parse_decimal,
    parse_number,
    superscript,
)
from gui.uncertainty import UncertaintyForm, restate, shifted_text

# =====================================================================================
# (a) A number in a field
# =====================================================================================


def shown(value: float, figures: int = FIELD_FIGURES) -> Decimal:
    """*value* rounded to *figures* significant figures, half to even, from its exact binary value.

    The independent statement of what a field shows: no string formatting, the
    exact decimal expansion of the float quantized at its own leading digit.
    """
    d = Decimal(value)
    if d == 0:
        return Decimal(0)
    return d.quantize(Decimal(1).scaleb(d.adjusted() - figures + 1), rounding=ROUND_HALF_EVEN)


def _sci(q: Decimal) -> tuple[str, int]:
    """Mantissa text (ASCII minus) and exponent of *q* as ``1.68`` and ``7``."""
    mantissa, exponent = format(q.normalize(), 'e').split('e')
    return mantissa, int(exponent)


def typings(q: Decimal) -> list[str]:
    """Every way a user may type the number *q* that the field claims to read."""
    mantissa, e = _sci(q)
    sup = superscript(e)
    out = [
        f'{mantissa}e{e}',  # 1.68e7
        f'{mantissa}E{e}',  # 1.68E7
        f'{mantissa}e+{e}' if e >= 0 else f'{mantissa}e{e}',
        format(q.normalize(), 'f'),  # 16800000
        f'{mantissa} × 10{sup}',  # ASCII spaces
        f'{mantissa}×10{sup}',  # none
        f'{mantissa}{THIN}×{THIN}10{sup}',  # as written
        f'{mantissa} × 10{sup}',  # no-break spaces
        f'{mantissa} × 10{sup}',  # thin spaces
        f'  {mantissa}e{e}  ',  # padded
        f'{mantissa.replace("-", "−")} × 10{sup}',  # a real minus sign
    ]
    if mantissa.lstrip('-') == '1':
        out.append(('−' if q < 0 else '') + f'10{sup}')  # 10⁷
    whole = format(q.normalize(), 'f')
    if '.' not in whole and len(whole.lstrip('-')) > 3:
        digits = whole.lstrip('-')
        groups = [digits[max(0, i - 3) : i] for i in range(len(digits), 0, -3)][::-1]
        out.append(('−' if q < 0 else '') + ' '.join(groups))  # 9 510
    return out


finite_floats = st.floats(allow_nan=False, allow_infinity=False)
#: Every character a field writes: digits, the point, a real minus sign, × and superscripts, thin spaces.
_FIELD_CHARS = set('0123456789.−×⁰¹²³⁴⁵⁶⁷⁸⁹⁻' + THIN)


@given(v=finite_floats, point=st.booleans())
@example(v=1.68e7, point=False)  # a binding constant as typed: 1.68 × 10⁷
@example(v=9.9999996e7, point=False)  # rounds up a decade, to 1 × 10⁸
@example(v=99999.96, point=False)  # rounds up to 10⁵, the edge of plain notation
@example(v=0.0099999996, point=False)  # rounds up to 0.01, the other edge
@example(v=0.0, point=True)
@example(v=-0.0, point=False)
@example(v=-1.23457e-12, point=False)  # the widest value a Binding field is sized for
@example(v=5e-324, point=False)  # the smallest subnormal
@example(v=1.7976931348623157e308, point=False)  # the largest float
@example(v=5.0, point=True)  # DEFAULT_SIGMA_PCT as a percent field shows it, 5.0
@example(v=1234565.0, point=False)  # an exact tie at the seventh figure: half to even
def test_a_field_reads_back_the_number_it_shows_however_it_is_typed(v, point):
    """A field shows a value to six figures in the notation of the design, and every typing of that number reads it back."""
    written = field_text(v, point=point)
    q = shown(v)

    # The number shown is the value to six significant figures, and that is what reads back.
    assert parse_decimal(written) == q
    assert parse_number(written) == float(q)
    # Writing what was read writes the same text (idempotence).
    assert field_text(parse_number(written), point=point) == written
    # The notation of the design: plain from 0.01 to below 10⁵, else a mantissa and a power of ten,
    # with a real minus sign and no e.
    plain = q == 0 or Decimal('0.01') <= abs(q) < Decimal('1e5')
    assert ('×' in written) is (not plain)
    assert set(written) <= _FIELD_CHARS and ('×' not in written or f'{THIN}×{THIN}10' in written)
    if point and plain and q == q.to_integral_value():
        assert written.endswith('.0')
    # Every other way to type the number shown reads as the same number.
    for text in typings(q):
        assert parse_number(text) == float(q), text


@st.composite
def decimals(draw, max_figures: int = 20, min_exp: int = -40, max_exp: int = 40) -> Decimal:
    """A finite decimal of up to *max_figures* significant figures, typed or written, within the float range."""
    figures = draw(st.integers(1, max_figures))
    coefficient = draw(st.integers(10 ** (figures - 1), 10**figures - 1)) if figures > 1 else draw(st.integers(0, 9))
    sign = draw(st.sampled_from((1, -1)))
    return Decimal(sign * coefficient).scaleb(draw(st.integers(min_exp, max_exp)))


@given(d=decimals(), point=st.booleans())
@example(d=Decimal('9510'), point=False)
@example(d=Decimal('0.0215'), point=False)
@example(d=Decimal('4.30025E-3'), point=False)
@example(d=Decimal('-0'), point=True)
@example(d=Decimal('12345678901234567890'), point=False)  # 20 figures, every one kept
def test_every_figure_a_field_holds_reads_back(d, point):
    """A decimal written to a field reads back exactly, every figure of it."""
    written = decimal_text(d, point=point)
    assert set(written) <= _FIELD_CHARS and ('×' not in written or f'{THIN}×{THIN}10' in written)
    assert parse_decimal(written) == d
    assert decimal_text(parse_decimal(written), point=point) == written


@given(text=st.text())
@example(text='nan')
@example(text='NaN')
@example(text='sNaN')
@example(text='inf')
@example(text='-Infinity')
@example(text='1e309')  # beyond the largest float: it would reach the fit as infinite
@example(text='')
@example(text='12,5')
@example(text='1.68 x 10^7')
def test_any_text_reads_as_a_finite_number_or_as_none(text):
    """Whatever is typed reads as a finite number or as none: never an exception, an infinity or a NaN."""
    value = parse_number(text)
    assert value is None or math.isfinite(value)


@pytest.mark.parametrize('text', ['nan', 'NaN', 'sNaN', 'inf', '-inf', 'Infinity', '1e309', '', ' ', '12,5', 'abc'])
def test_what_states_no_finite_number_is_refused(text):
    """A text that states no finite number is refused by both parsers."""
    assert parse_number(text) is None and parse_decimal(text) is None


# =====================================================================================
# (b) A unit switch keeps the quantity
# =====================================================================================

UNITS = ('nM', 'µM', 'mM', 'M')
POWER = {'nM': -9, 'µM': -6, 'mM': -3, 'M': 0}


def half_unit(x: Decimal, figures: int = FIELD_FIGURES) -> Decimal:
    """Half a unit in the last of *figures* significant figures of *x*."""
    return Decimal(5).scaleb(x.adjusted() - figures) if x != 0 else Decimal(0)


six_figure_concentrations = st.builds(
    lambda c, e: float(Decimal(c).scaleb(e)), st.integers(1, 999_999), st.integers(-20, -6)
)
concentrations = st.floats(1e-15, 1.0) | six_figure_concentrations


@given(v=concentrations, start=st.sampled_from(UNITS), chain=st.lists(st.sampled_from(UNITS), min_size=1, max_size=6))
@example(v=1e-9, start='µM', chain=['nM', 'µM', 'mM', 'M', 'µM'])  # the smallest a coarse unit could round away
@example(v=50e-6, start='µM', chain=['nM', 'µM', 'mM', 'M', 'µM'])  # a typical one
@example(v=4.30025678e-6, start='µM', chain=['M', 'nM'])  # more figures than a field shows
def test_a_concentration_the_form_wrote_is_kept_in_every_unit(v, start, chain):
    """A concentration the form wrote is used exactly through any chain of units, and shown in each to six figures."""
    form = BindingForm(AssayType.IDA)
    form.set_unit('h0', start)
    form.set_value('h0', v)
    for unit in chain:
        form.set_unit('h0', unit)
        entry = form.entry('h0')
        assert entry.unit == unit
        # The concentration used is the very number written.
        assert form.conditions()['h0'].to('M').magnitude == v
        # The field shows it in the unit to six figures: a keystroke there reads that text.
        exact = Decimal(v).scaleb(-POWER[unit])
        shown_value = parse_decimal(entry.amount.text)
        slack = Decimal(4 * 2.0**-53) * abs(exact)  # the float quotient v / scale the form writes from
        assert abs(shown_value - exact) <= half_unit(exact) + slack, (unit, entry.amount.text)
        if shown(v) == Decimal(repr(v)):  # a value of six figures or fewer shows exactly
            assert parse_number(entry.amount.text) * entry.scale() == pytest.approx(v, rel=1e-12)


@given(
    d=decimals(max_figures=12, min_exp=-6, max_exp=3).filter(lambda d: d > 0),
    start=st.sampled_from(UNITS),
    unit=st.sampled_from(UNITS),
)
@example(d=Decimal('4300.25'), start='nM', unit='mM')  # 4.30025 × 10⁻³ mM
def test_a_typed_concentration_keeps_every_figure_through_one_unit_switch(d, start, unit):
    """A typed concentration switched to another unit is written with every figure it was typed with, and used unchanged."""
    form = BindingForm(AssayType.IDA)
    form.set_unit('h0', start)
    form.edit('h0', decimal_text(d))
    used = form.conditions()['h0'].to('M').magnitude
    assert used == pytest.approx(float(d) * 10.0 ** POWER[start], rel=1e-15)

    form.set_unit('h0', unit)

    assert parse_decimal(form.entry('h0').amount.text) == d.scaleb(POWER[start] - POWER[unit])
    assert form.conditions()['h0'].to('M').magnitude == used


@pytest.mark.xfail(
    strict=True,
    reason='BindingForm.set_unit writes the concentration it keeps to six figures from the second switch on',
)
def test_a_typed_concentration_keeps_every_figure_through_any_unit_switches():
    """``set_unit`` promises the same concentration "with every figure kept", through any number of switches.

    The value used stays exact; the field shows six figures from the second switch, so a keystroke there
    changes the concentration. Once fixed, drop the marker and draw the chain of the one-switch property.
    """
    form = BindingForm(AssayType.IDA)
    form.set_unit('h0', 'nM')
    form.edit('h0', '4300.25678')
    for unit in ('mM', 'M', 'nM'):
        form.set_unit('h0', unit)
        assert parse_decimal(form.entry('h0').amount.text) == Decimal('4300.25678').scaleb(POWER['nM'] - POWER[unit])


@given(text=st.sampled_from(['12,5', 'abc', '', '1.2.3']), chain=st.lists(st.sampled_from(UNITS), max_size=4))
def test_a_concentration_that_cannot_be_read_keeps_its_text_in_every_unit(text, chain):
    """A text that is not a number stays as typed in every unit, and the condition is no number."""
    form = BindingForm(AssayType.IDA)
    form.edit('h0', text)
    for unit in chain:
        form.set_unit('h0', unit)
        assert form.entry('h0').amount.text == text
        assert math.isnan(form.conditions()['h0'].magnitude)


def _factor(a: str, b: str) -> float:
    """The factor the forms shift an amount by from unit *a* to unit *b*: one *a* over one *b*, in floats."""
    return float(Q_(1, a).to('M').magnitude) / float(Q_(1, b).to('M').magnitude)


@given(d=decimals(max_figures=17), a=st.sampled_from(UNITS), b=st.sampled_from(UNITS))
@example(d=Decimal('0.215'), a='µM', b='nM')
@example(d=Decimal('123.456'), a='nM', b='M')
def test_a_shift_between_units_moves_the_point_and_loses_no_figure(d, a, b):
    """Between two units a power of ten apart, an amount moves its decimal point and keeps every figure, both ways."""
    there = shifted_text(decimal_text(d), _factor(a, b))
    assert parse_decimal(there) == d.scaleb(POWER[a] - POWER[b])
    assert shifted_text(there, _factor(b, a)) == decimal_text(d)


@given(d=decimals(max_figures=17, min_exp=-10, max_exp=10).filter(lambda d: d != 0), factor=st.floats(0.01, 100))
def test_a_shift_by_another_factor_is_written_to_a_field_s_figures(d, factor):
    """A factor that is no power of ten writes the product to a field's six figures."""
    assume(not math.isclose(factor, 10.0 ** round(math.log10(factor)), rel_tol=1e-12))
    there = parse_decimal(shifted_text(decimal_text(d), factor))
    assert there == shown(float(d) * factor)


# -- restate: σ ↔ range, percent ↔ the input's unit -------------------------------------

nominals = st.floats(1e-12, 1e12)
percents = st.floats(0.001, 200.0)


@st.composite
def specs(draw, nominal: float):
    kind = draw(st.sampled_from(SpecKind))
    relative = draw(st.booleans())
    if kind is SpecKind.SIGMA:
        s = draw(percents)
        return InputSpec.sigma_pct(s) if relative else InputSpec.sigma_abs(nominal * s / 100)
    lo, hi = sorted(draw(st.lists(st.floats(-99.0, 300.0), min_size=2, max_size=2, unique=True)))
    return (
        InputSpec.interval_pct(lo, hi)
        if relative
        else InputSpec.interval_abs(nominal * (1 + lo / 100), nominal * (1 + hi / 100))
    )


def _pct(spec: InputSpec, nominal: float) -> tuple[str, float, float]:
    """The spec as (kind, half-width %, centre %), from its definition: the oracle restate must agree with."""
    if spec.kind is SpecKind.SIGMA:
        return 'sigma', (spec.sigma if spec.relative else 100 * spec.sigma / nominal), 0.0
    lo, hi = (spec.lo, spec.hi) if spec.relative else (100 * (spec.lo / nominal - 1), 100 * (spec.hi / nominal - 1))
    return 'interval', (hi - lo) / 2, (hi + lo) / 2


#: The carry-overs of σ = 5 % of Kₐ,dye = 16.8e6 M⁻¹ stated four ways, and of a lopsided range: (spec, kind, relative).
KA_DYE_CARRIED_OVER = [
    (InputSpec.sigma_pct(5.0), SpecKind.INTERVAL, True),
    (InputSpec.sigma_pct(5.0), SpecKind.SIGMA, False),
    (InputSpec.sigma_abs(0.84e6), SpecKind.SIGMA, True),
    (InputSpec.interval_abs(15.96e6, 17.64e6), SpecKind.INTERVAL, True),
    (InputSpec.interval_pct(-6.0, 4.0), SpecKind.INTERVAL, False),
    (InputSpec.interval_pct(-6.0, 4.0), SpecKind.SIGMA, True),
    (InputSpec.interval_abs(15.792e6, 17.472e6), SpecKind.SIGMA, False),
]


@given(data=st.data(), nominal=nominals, kind=st.sampled_from(SpecKind), relative=st.booleans(), stated=st.none())
@example(data=None, nominal=16.8e6, kind=KA_DYE_CARRIED_OVER[0][1], relative=True, stated=KA_DYE_CARRIED_OVER[0][0])
@example(data=None, nominal=16.8e6, kind=KA_DYE_CARRIED_OVER[1][1], relative=False, stated=KA_DYE_CARRIED_OVER[1][0])
@example(data=None, nominal=16.8e6, kind=KA_DYE_CARRIED_OVER[2][1], relative=True, stated=KA_DYE_CARRIED_OVER[2][0])
@example(data=None, nominal=16.8e6, kind=KA_DYE_CARRIED_OVER[3][1], relative=True, stated=KA_DYE_CARRIED_OVER[3][0])
@example(data=None, nominal=16.8e6, kind=KA_DYE_CARRIED_OVER[4][1], relative=False, stated=KA_DYE_CARRIED_OVER[4][0])
@example(data=None, nominal=16.8e6, kind=KA_DYE_CARRIED_OVER[5][1], relative=True, stated=KA_DYE_CARRIED_OVER[5][0])
@example(data=None, nominal=16.8e6, kind=KA_DYE_CARRIED_OVER[6][1], relative=False, stated=KA_DYE_CARRIED_OVER[6][0])
def test_restating_an_uncertainty_keeps_its_half_width_and_its_centre_where_the_kind_has_one(
    data, nominal, kind, relative, stated
):
    """σ ↔ range and percent ↔ the input's unit, against the definitions: σ is a half-width centred on the value."""
    spec = stated if stated is not None else data.draw(specs(nominal))
    out = restate(spec, kind, relative, nominal)
    assert (out.kind, out.relative) == (kind, relative)
    _, half, centre = _pct(spec, nominal)
    _, half_out, centre_out = _pct(out, nominal)
    # ~10 roundings of eps = 1.1e-16 on numbers of size (1 + |pct|/100)·100 %: 1e-12 % absolute is honest.
    assert half_out == pytest.approx(half, rel=1e-12, abs=1e-12)
    if kind is SpecKind.INTERVAL and spec.kind is SpecKind.INTERVAL:
        assert centre_out == pytest.approx(centre, rel=1e-12, abs=1e-11)  # a range keeps its centre
    elif kind is SpecKind.INTERVAL:
        assert centre_out == pytest.approx(0.0, abs=1e-11)  # a σ becomes a range centred on the value
    # Back to where it started: σ and %/unit are exact inverses; a range through a σ comes back centred.
    back = restate(out, spec.kind, spec.relative, nominal)
    _, half_back, centre_back = _pct(back, nominal)
    assert half_back == pytest.approx(half, rel=1e-12, abs=1e-12)
    if spec.kind is SpecKind.INTERVAL and kind is SpecKind.INTERVAL:
        assert centre_back == pytest.approx(centre, rel=1e-12, abs=1e-11)


@given(
    data=st.data(), nominal=st.sampled_from([None, 0.0, -1.0]), kind=st.sampled_from(SpecKind), relative=st.booleans()
)
def test_a_conversion_between_percent_and_the_unit_needs_a_value_above_zero(data, nominal, kind, relative):
    """A conversion between percent and the input's unit needs an entered value above zero; the others do not."""
    spec = data.draw(specs(1.0))
    out = restate(spec, kind, relative, nominal)
    assert (out is None) is (not (spec.relative and relative) and (spec.kind, spec.relative) != (kind, relative))


_KA_DYE = 16.8e6
_H0 = 4.3e-6
_UNITS = {'Ka_dye': 'M⁻¹', 'h0': 'µM', 'd0': 'µM'}


def _conditions(h0: float = _H0) -> dict:
    return {'Ka_dye': Q_(_KA_DYE, '1/M'), 'h0': Q_(h0, 'M'), 'd0': Q_(6e-6, 'M')}


def _ida(units=_UNITS) -> UncertaintyForm:
    form = UncertaintyForm()
    form.set_assay(AssayType.IDA)
    form.set_conditions(_conditions(), units)
    return form


def _check_shown(form: UncertaintyForm, key: str, wanted: InputSpec) -> None:
    """The form states *wanted* to a field's six figures, and the number it uses is the number it shows."""
    got, entry = form.spec(key), form.entry(key)
    assert (got.kind, got.relative) == (wanted.kind, wanted.relative)
    scale = 1.0 if got.relative else form._scale(entry, entry.unit)
    used = [got.sigma] if got.kind is SpecKind.SIGMA else [got.lo, got.hi]
    meant = [wanted.sigma] if got.kind is SpecKind.SIGMA else [wanted.lo, wanted.hi]
    for text, u, m in zip(entry.texts, used, meant, strict=True):
        assert u == pytest.approx(parse_number(text) * scale, rel=1e-15)  # the number used is the number shown
        exact = Decimal(m) / Decimal(scale)  # what the field should show, before rounding
        assert abs(parse_decimal(text) - exact) <= half_unit(exact) + Decimal(4 * 2.0**-53) * abs(exact), text


@given(
    data=st.data(),
    key=st.sampled_from(['Ka_dye', 'h0']),
    scale=st.floats(0.01, 100.0),
    kind=st.sampled_from(SpecKind),
    relative=st.booleans(),
    stated=st.none(),
)
# A σ written rounded (1.00432 × 10⁷ M⁻¹), then restated as a range from what is shown.
@example(
    data=None, key='Ka_dye', scale=1.0, kind=SpecKind.INTERVAL, relative=False, stated=InputSpec.sigma_abs(10043250.0)
)
# σ = 5 % of the 10 µM entered is 0.5 µM, not 5 % of the form's default 4.3 µM, and as a range 9.5 to 10.5 µM.
@example(data=None, key='h0', scale=10e-6 / _H0, kind=SpecKind.SIGMA, relative=False, stated=InputSpec.sigma_pct(5.0))
@example(
    data=None, key='h0', scale=10e-6 / _H0, kind=SpecKind.INTERVAL, relative=False, stated=InputSpec.sigma_pct(5.0)
)
# 2 nM of 4.3 µM is written 0.0465116 %, and 0.0465116 % is the σ used.
@example(data=None, key='h0', scale=1.0, kind=SpecKind.SIGMA, relative=True, stated=InputSpec.sigma_abs(2e-9))
# σ = 5 % of Kₐ,dye four ways, and a lopsided range kept in the other unit (15.792 to 17.472 × 10⁶ M⁻¹).
@example(data=None, key='Ka_dye', scale=1.0, kind=SpecKind.INTERVAL, relative=True, stated=KA_DYE_CARRIED_OVER[0][0])
@example(data=None, key='Ka_dye', scale=1.0, kind=SpecKind.SIGMA, relative=False, stated=KA_DYE_CARRIED_OVER[1][0])
@example(data=None, key='Ka_dye', scale=1.0, kind=SpecKind.SIGMA, relative=True, stated=KA_DYE_CARRIED_OVER[2][0])
@example(data=None, key='Ka_dye', scale=1.0, kind=SpecKind.INTERVAL, relative=True, stated=KA_DYE_CARRIED_OVER[3][0])
@example(data=None, key='Ka_dye', scale=1.0, kind=SpecKind.INTERVAL, relative=False, stated=KA_DYE_CARRIED_OVER[4][0])
@example(data=None, key='Ka_dye', scale=1.0, kind=SpecKind.SIGMA, relative=True, stated=KA_DYE_CARRIED_OVER[5][0])
@example(data=None, key='Ka_dye', scale=1.0, kind=SpecKind.SIGMA, relative=False, stated=KA_DYE_CARRIED_OVER[6][0])
def test_every_switch_restates_the_uncertainty_shown_and_uses_what_it_writes(data, key, scale, kind, relative, stated):
    """set_spec, choose_kind, state_in: each writes the restated spec to six figures and uses what it wrote.

    The value it is restated against is the one entered in the conditions, never the form's default.
    Each switch restates what the field shows, not what was stated before it: a σ of 59.78 % of
    Kₐ,dye written as 1.00432 × 10⁷ M⁻¹ becomes the range from 6 756 800, not from 6 756 750.
    """
    entered = {k: v * scale if k == key else v for k, v in _conditions().items()}
    nominal = entered[key].magnitude
    spec = stated if stated is not None else data.draw(specs(nominal))
    form = UncertaintyForm()
    form.set_assay(AssayType.IDA)
    form.set_conditions(entered, _UNITS)
    form.set_spec(key, spec)
    _check_shown(form, key, spec)
    shown_spec = form.spec(key)
    form.choose_kind(key, kind)
    _check_shown(form, key, restate(shown_spec, kind, shown_spec.relative, nominal))
    shown_spec = form.spec(key)
    form.state_in(key, relative)
    _check_shown(form, key, restate(shown_spec, kind, relative, nominal))


@given(
    d=decimals(max_figures=12, min_exp=-6, max_exp=3).filter(lambda d: d > 0),
    kind=st.sampled_from(SpecKind),
    start=st.sampled_from(UNITS),
    chain=st.lists(st.sampled_from(UNITS), min_size=1, max_size=6),
)
@example(d=Decimal('0.215'), kind=SpecKind.SIGMA, start='µM', chain=['nM'])
@example(d=Decimal('123.456'), kind=SpecKind.SIGMA, start='nM', chain=['µM', 'M', 'nM'])
def test_an_uncertainty_in_the_unit_is_the_very_number_typed_in_every_unit(d, kind, start, chain):
    """An uncertainty typed in the input's unit is the same uncertainty, bit for bit, whatever unit the condition is shown in."""
    form = _ida({**_UNITS, 'h0': start})
    form.choose_kind('h0', kind)
    form.state_in('h0', False)
    texts = (decimal_text(d),) if kind is SpecKind.SIGMA else (decimal_text(d), decimal_text(d * 2))
    for i, text in enumerate(texts):
        form.edit('h0', i, text)
    before = form.errors()
    for unit in chain:
        form.set_conditions(_conditions(), {**_UNITS, 'h0': unit})
        assert form.errors() == before  # bit for bit
        for text, typed in zip(form.entry('h0').texts, texts, strict=True):
            assert parse_decimal(text) == parse_decimal(typed).scaleb(POWER[start] - POWER[unit])


# =====================================================================================
# (c) A record survives its file
# =====================================================================================


def through_json(d):
    """What a results file gives back: strict JSON, as other programs read it."""
    return json.loads(json.dumps(d, allow_nan=False))


fin = st.floats(allow_nan=False, allow_infinity=False)
pos = st.floats(0.0, 1e12)
prob = st.floats(0.0, 1.0)
ka_keys = st.sampled_from(['Ka_guest', 'Ka_dye', 'Ka_HG', 'Ka_HG2', 'Ka_H2G'])

ka_intervals = st.builds(
    KaInterval,
    low=pos,
    high=pos,
    open_low=st.booleans(),
    open_high=st.booleans(),
    level=st.floats(0.5, 0.999),
    dof=st.integers(1, 500) | st.floats(1.0, 500.0),
    split=st.booleans(),
    unsolvable_low=st.booleans(),
    unsolvable_high=st.booleans(),
    limited_by_low=st.sampled_from(['', 'Ka_HG', 'Ka_HG2']),
    limited_by_high=st.sampled_from(['', 'Ka_HG', 'Ka_HG2']),
    one_step_p=st.none() | prob,
    inflation=st.floats(1.0, 50.0),
)


@st.composite
def noise_laws(draw):
    basis = draw(st.sampled_from(NoiseBasis))
    if basis is not NoiseBasis.REPLICATES:
        return NoiseLaw(basis, n_replicates=draw(st.integers(1, 12)))
    share = draw(prob)
    lo, hi = draw(st.floats(0.0, share)), draw(st.floats(share, 1.0))
    return NoiseLaw(
        basis,
        share=share,
        floor=draw(pos),
        proportional=draw(st.floats(0.0, 1.0)),
        reference=draw(pos),
        n_replicates=draw(st.integers(2, 12)),
        u_floor=draw(st.floats(0.0, 1.0)),
        share_set=(lo, hi),
    )


input_keys = st.sampled_from(['Ka_dye', 'h0', 'g0', 'd0', 'fixed_conc', TITRANT])
input_specs = st.one_of(
    st.builds(InputSpec.sigma_pct, pos),
    st.builds(InputSpec.sigma_abs, pos),
    st.builds(InputSpec.interval_pct, fin, fin),
    st.builds(InputSpec.interval_abs, fin, fin),
)
error_models = st.builds(
    ErrorModel,
    specs=st.dictionaries(input_keys, input_specs, max_size=4),
    shared=st.lists(
        st.builds(
            SharedSource,
            st.text(max_size=12),
            pos,
            st.lists(input_keys, min_size=2, max_size=4, unique=True).map(tuple),
        ),
        max_size=3,
    ).map(tuple),
    additions=st.none() | st.builds(AdditionError, pos, st.booleans(), st.booleans()),
)

misfit_tests = st.one_of(
    st.builds(
        MisfitTest,
        st.just('lack_of_fit'),
        pos,
        prob,
        dof=st.tuples(st.integers(1, 99), st.integers(1, 999)),
        reference=st.sampled_from(['F', 'bootstrap']),
    ),
    st.builds(MisfitTest, st.just('runs'), pos, prob, expected=pos, reference=st.just('simulated')),
)
conflicts = st.builds(
    Conflict, pos, st.integers(1, 6), prob, st.lists(prob, max_size=6).map(lambda w: tuple(sorted(w)))
)
diagnostics = st.builds(
    FitDiagnostics,
    st.none() | misfit_tests,
    st.none() | misfit_tests,
    st.none() | conflicts,
    st.sampled_from(Verdict),
    st.dictionaries(st.sampled_from(['misfit', 'conflict']), st.sampled_from(SKIP_REASONS)),
)
shifts = st.builds(InputShift, st.text(max_size=8), fin, st.none() | fin, st.booleans())
appearances = st.builds(
    PlotAppearance, **{name: st.sampled_from(list(options)) for name, (options, _) in _MENUS.items()}
)


@given(ka_intervals)
@example(KaInterval(1.5e6, 2.5e6, False, True, 0.95, 12, split=True, unsolvable_high=True))
@example(KaInterval(1e-8, 2.5e6, True, False, 0.95, 6, one_step_p=0.03))
@example(KaInterval(1.2e6, 3.1e6, False, False, 0.95, 12, inflation=2.75))
@example(KaInterval(1.0, 2.0, True, True, 0.95, 25.4, limited_by_low='Ka_HG', limited_by_high='Ka_HG2'))
def test_an_interval_survives_its_file(interval):
    """A Ka interval reads back from strict JSON as the interval it was."""
    assert KaInterval.from_dict(through_json(interval.to_dict())) == interval


@given(noise_laws())
@example(NoiseLaw(NoiseBasis.SINGLE_TITRATION))
@example(NoiseLaw(NoiseBasis.TOO_FEW_POINTS, n_replicates=3))
def test_a_noise_law_survives_its_file(law):
    """A noise law of every basis reads back from strict JSON as the law it was, its share set a tuple."""
    read = NoiseLaw.from_dict(through_json(law.to_dict()))
    assert read == law
    assert type(read.share_set) is tuple and read.basis is law.basis


@given(error_models, st.dictionaries(st.sampled_from(['custom_bounds', 'per_replicate', 'level']), st.none()))
@example(ErrorModel(additions=AdditionError(0.8, True, separate_titrations=False)), {})
def test_an_error_model_survives_its_file_alone_or_inside_a_fit_config(errors, config):
    """An error model reads back from its own record and from a fit config, its sources in the order stated."""
    for record in (errors.to_dict(), {**config, **errors.to_dict()}):
        read = ErrorModel.from_dict(through_json(record))
        assert read == errors
        assert list(read.specs) == list(errors.specs)  # the order the sources are reported in
        assert all(type(s.inputs) is tuple for s in read.shared)


@given(diagnostics, st.lists(shifts, max_size=4))
def test_the_diagnostics_and_the_shifts_survive_their_file(record, moved):
    """The diagnostics and the input shifts read back from strict JSON as they were."""
    assert FitDiagnostics.from_dict(through_json(record.to_dict())) == record
    for shift in moved:
        assert InputShift.from_dict(through_json(shift.to_dict())) == shift


@given(appearances, st.data())
def test_an_appearance_survives_its_file_and_a_partial_record_keeps_the_built_in_rest(look, data):
    """An appearance writes every field and reads back; a record that leaves fields out keeps the built-in choice for them."""
    written = through_json(look.to_dict())
    assert set(written) == {f.name for f in fields(PlotAppearance)}
    assert PlotAppearance.from_dict(written) == look
    part = data.draw(st.sets(st.sampled_from(sorted(written))))
    assert PlotAppearance.from_dict({k: written[k] for k in part}) == replace(BUILT_IN, **{k: written[k] for k in part})


# -- FitResult --------------------------------------------------------------------------------

_ASSAYS = [at.name for at in ASSAY_REGISTRY] + ['LEGACY_UNKNOWN']
_CONDITION_UNITS = {'Ka_dye': '1/M', 'h0': 'M', 'g0': 'M', 'd0': 'M', 'fixed_conc': 'M'}
_PARAM_UNITS = {'Ka_guest': '1/M', 'Ka_dye': '1/M', 'I0': 'au', 'I_dye_free': 'au/M', 'I_dye_bound': 'au/M'}
arrays = st.lists(fin, min_size=0, max_size=12).map(lambda v: np.asarray(v, dtype=float))


@st.composite
def quantities(draw, unit):
    return Q_(draw(fin), unit)


@st.composite
def conditions(draw):
    out = {k: Q_(draw(pos), u) for k, u in _CONDITION_UNITS.items() if draw(st.booleans())}
    if draw(st.booleans()):
        out['titrant_stock'] = Q_(draw(pos), draw(st.sampled_from(['M', 'mM', 'µM'])))
        out['stock_contains'] = tuple(draw(st.lists(st.sampled_from(['h0', 'd0', 'g0']), unique=True)))
    if draw(st.booleans()):
        out['mode'] = draw(st.sampled_from(['HtoD', 'DtoH']))
    return out


@st.composite
def fit_configs(draw):
    bounds = draw(
        st.none()
        | st.dictionaries(
            st.sampled_from(sorted(_PARAM_UNITS)),
            st.tuples(st.floats(allow_nan=False), st.floats(allow_nan=False)),
            max_size=3,
        )
    )
    custom = (
        None
        if bounds is None
        else {k: (Q_(lo, _PARAM_UNITS[k]), Q_(hi, _PARAM_UNITS[k])) for k, (lo, hi) in bounds.items()}
    )
    record = _config_to_dict(FitConfig(custom_bounds=custom, errors=draw(error_models)))
    record['per_replicate'] = draw(st.booleans())
    return record


@st.composite
def fit_results(draw, depth: int = 1) -> FitResult:
    params = {k: Q_(draw(fin), u) for k, u in _PARAM_UNITS.items() if draw(st.booleans())}
    kas = [k for k in params if k.startswith('Ka')]
    replicas = None
    if depth and draw(st.booleans()):
        replicas = draw(st.lists(fit_results(depth=0), max_size=3))
    return FitResult(
        parameters=params,
        rmse=draw(fin),
        r_squared=draw(fin),
        x_fit=Q_(draw(arrays), draw(st.sampled_from(['M', 'µM']))),
        y_fit=Q_(draw(arrays), 'au'),
        assay_type=draw(st.sampled_from(_ASSAYS)),
        model_name=draw(st.sampled_from(['equilibrium_4param', 'equilibrium_stepwise', 'linear'])),
        conditions=draw(conditions()),
        fit_config=draw(fit_configs()),
        measurement_set_id=draw(st.none() | st.text(max_size=8)),
        source_file=draw(st.none() | st.text(max_size=16)),
        metadata=draw(
            st.dictionaries(
                st.sampled_from(['replica_id', 'active_replica_ids', 'data_fingerprint', 'quality_scored_on']),
                st.text(max_size=6) | st.lists(st.text(max_size=4), max_size=3),
                max_size=3,
            )
        ),
        intervals=draw(st.none() | st.fixed_dictionaries({k: ka_intervals for k in kas})),
        degenerate_keys=tuple(draw(st.lists(st.sampled_from(sorted(_PARAM_UNITS)), unique=True))),
        replica_fits=replicas,
        conditional=draw(
            st.none()
            | st.builds(
                ConditionalFit,
                st.just({k: Q_(float(v.magnitude) * 0.9, v.units) for k, v in params.items()}),
                st.fixed_dictionaries({k: ka_intervals for k in kas}),
                fin,
                fin,
            )
        ),
        input_shifts=draw(st.dictionaries(st.text(max_size=8), shifts, max_size=3)),
        diagnostics=draw(st.none() | diagnostics),
        noise=draw(st.none() | noise_laws()),
        point_weights=draw(st.none() | arrays),
        joint_inflation=draw(st.floats(1.0, 50.0)),
    )


def assert_same_record(read: FitResult, original: FitResult) -> None:
    """Field for field, bit for bit: a Quantity keeps its unit and every float; a tuple stays a tuple."""
    for f in fields(FitResult):
        a, b = getattr(read, f.name), getattr(original, f.name)
        if f.name == 'aware':
            assert a is None  # working curves, never written
        elif f.name in ('x_fit', 'y_fit'):
            assert a.units == b.units and np.array_equal(a.magnitude, b.magnitude), f.name
            assert a.magnitude.dtype == np.float64 or a.magnitude.size == 0, f.name
        elif f.name == 'point_weights':
            assert (a is None) is (b is None) and (a is None or (np.array_equal(a, b) and a.dtype == np.float64))
        elif f.name == 'replica_fits':
            assert (a is None) is (b is None) and len(a or ()) == len(b or ())
            for ra, rb in zip(a or (), b or (), strict=True):
                assert_same_record(ra, rb)
        elif f.name in ('parameters', 'conditions'):
            assert list(a) == list(b), f.name
            for k in b:
                if isinstance(b[k], Quantity):
                    assert isinstance(a[k], Quantity) and a[k].units == b[k].units, (f.name, k)
                    assert float(a[k].magnitude) == float(b[k].magnitude), (f.name, k)
                else:
                    assert type(a[k]) is type(b[k]) and a[k] == b[k], (f.name, k)
        elif f.name == 'conditional' and b is not None:
            assert a.intervals == b.intervals and (a.rmse, a.r_squared) == (b.rmse, b.r_squared)
            assert {k: (float(v.magnitude), v.units) for k, v in a.parameters.items()} == {
                k: (float(v.magnitude), v.units) for k, v in b.parameters.items()
            }
        elif f.name == 'degenerate_keys':
            assert type(a) is tuple and a == b
        else:
            assert a == b, f.name


@given(fit_results())
def test_a_fit_result_survives_its_file(result):
    """A fit result reads back from strict JSON field for field and bit for bit, and is written again as the same text."""
    written = result.to_dict()
    text = json.dumps(written, allow_nan=False)  # strict JSON: other programs read results files
    read = FitResult.from_dict(json.loads(text))
    assert_same_record(read, result)
    # Importing and exporting again writes the very same record.
    assert json.dumps(read.to_dict(), allow_nan=False) == text


# =====================================================================================
# (d) A measurement file written and read again
# =====================================================================================

WRITERS = {'txt': write_measurements_txt, 'csv': write_measurements_csv}
_SHIPPED = Path(__file__).resolve().parents[2] / 'data'


def _shipped(name: str) -> MeasurementSet:
    return MeasurementSet.from_dataframe(load_measurements(_SHIPPED / name))


_SHIPPED_SETS = {
    n: _shipped(n) for n in ('GDA_system.txt', 'IDA_system.txt', 'DBA_system_host_to_dye.txt', 'Dye_alone.txt')
}


@st.composite
def measurement_sets(draw):
    n_points = draw(st.integers(5, 20))
    # Strictly increasing, from zero up: what a titration is, with every float of the range possible,
    # 17-figure decimals of a serial dilution included.
    steps = draw(st.lists(st.floats(1e-12, 1e-3), min_size=n_points - 1, max_size=n_points - 1))
    start = draw(st.sampled_from([0.0]) | st.floats(0.0, 1e-3))
    conc = np.cumsum([start, *steps])
    assume(np.all(np.diff(conc) > 0) and np.all(np.diff(conc) > conc[1:] * 2e-9))  # a grid, not one point twice
    n_rep = draw(st.integers(1, 12))
    signals = draw(st.lists(st.lists(fin, min_size=n_points, max_size=n_points), min_size=n_rep, max_size=n_rep))
    rid = tuple(str(i) for i in range(n_rep))
    ms = MeasurementSet(conc, np.asarray(signals), rid)
    for r in draw(st.sets(st.sampled_from(rid), max_size=n_rep - 1)):
        ms.set_active(r, False)
    return ms


@given(ms=measurement_sets(), fmt=st.sampled_from(sorted(WRITERS)))
@example(ms=_SHIPPED_SETS['GDA_system.txt'], fmt='txt')  # 17-figure concentrations of a serial dilution
@example(ms=_SHIPPED_SETS['GDA_system.txt'], fmt='csv')
@example(ms=_SHIPPED_SETS['IDA_system.txt'], fmt='txt')
@example(ms=_SHIPPED_SETS['IDA_system.txt'], fmt='csv')
@example(ms=_SHIPPED_SETS['DBA_system_host_to_dye.txt'], fmt='txt')
@example(ms=_SHIPPED_SETS['DBA_system_host_to_dye.txt'], fmt='csv')
@example(ms=_SHIPPED_SETS['Dye_alone.txt'], fmt='txt')
@example(ms=_SHIPPED_SETS['Dye_alone.txt'], fmt='csv')
def test_a_written_measurement_reads_back_bit_for_bit(ms, fmt, tmp_path_factory):
    """An exported measurement reads back as the same bytes, every replicate, so it keeps its fingerprint."""
    path = tmp_path_factory.mktemp('w') / f'export.{fmt}'
    WRITERS[fmt](ms, path)
    read = MeasurementSet.from_dataframe(load_measurements(path))
    assert read.concentrations.tobytes() == ms.concentrations.tobytes()
    assert read.signals.tobytes() == ms.signals.tobytes()  # every replicate, those left out of the fit too
    assert read.replica_ids == ms.replica_ids
    assert read.fingerprint() == ms.fingerprint()


@pytest.mark.xfail(strict=True, reason='the measurement writers write the position of each replicate, not its name')
def test_a_written_measurement_keeps_the_names_of_its_replicates(tmp_path):
    """Replicates named as the app names them (simulated, file stems) keep their names and the data their fingerprint.

    The property above draws replicates named by their position, the only names the writers keep now.
    """
    ms = MeasurementSet(np.linspace(0.0, 4e-6, 5), np.arange(10.0).reshape(2, 5), ('sim1', 'sim2'))
    for fmt, write in WRITERS.items():
        path = tmp_path / f'export.{fmt}'
        write(ms, path)
        read = MeasurementSet.from_dataframe(load_measurements(path))
        assert read.replica_ids == ms.replica_ids, fmt
        assert read.fingerprint() == ms.fingerprint(), fmt


@given(
    values=st.lists(st.floats(0.0, 1e3), min_size=1, max_size=30).map(np.asarray),
    unit=st.sampled_from(UNITS),
    label=st.text(max_size=20),
)
def test_a_saved_concentration_series_reads_back_in_its_unit(values, unit, label, tmp_path_factory):
    """A saved concentration series reads back in its unit, bit for bit."""
    from core.data_processing.concentration import read_raw_concentrations, save_concentration_vector

    path = tmp_path_factory.mktemp('c') / 'series.json'
    save_concentration_vector(values, path, unit=unit, label=label)
    read = read_raw_concentrations(path)
    assert read.units == Q_(1, unit).units
    assert read.magnitude.tobytes() == values.astype(float).tobytes()


@given(
    values=st.lists(st.floats(0.0, 1e-2, exclude_min=True), min_size=5, max_size=12, unique=True).map(sorted),
    signal=st.lists(finite_floats, min_size=12, max_size=12),
    figures=st.integers(17, 25),
    fmt=st.sampled_from(['txt', 'csv']),
)
@example(  # the long decimals of data/GDA_system.txt, written by other software
    values=[5.9409999999999995e-05, 0.00011765, 0.00028571000000000002, 0.0004, 0.0005],
    signal=[506.24600000000004, 1914.7199999999998, 3421.9899999999998, 6475.1599999999999, 7000.0] + [0.0] * 7,
    figures=20,
    fmt='txt',
)
def test_the_readers_take_every_decimal_as_the_nearest_float(values, signal, figures, fmt, tmp_path_factory):
    """A file another program wrote may carry more figures than a float needs; each reads as the float nearest it."""
    assume(np.all(np.diff(values) > np.asarray(values[1:]) * 2e-9))

    def text(v):
        # Positional where another program would write it so; a mantissa and an exponent beyond 10¹⁵ (an
        # integer of more figures than an int64 holds is read by pandas as a Python int, a boundary of its own).
        d = Decimal(v).quantize(Decimal(1).scaleb(Decimal(v).adjusted() - figures + 1)) if v else Decimal(0)
        return format(d, 'f') if abs(v) < 1e15 else format(d, 'e')

    conc = [text(v) for v in values]
    sig = [text(v) for v in signal[: len(values)]]
    path = tmp_path_factory.mktemp('r') / f'long.{fmt}'
    if fmt == 'txt':
        path.write_text('var\tsignal\n' + ''.join(f'{c}\t{s}\n' for c, s in zip(conc, sig)))
    else:
        path.write_text('concentration,signal,replica\n' + ''.join(f'{c},{s},0\n' for c, s in zip(conc, sig)))
    read = MeasurementSet.from_dataframe(load_measurements(path))
    assert read.concentrations.tolist() == [float(Decimal(c)) for c in conc]
    assert read.signals[0].tolist() == [float(Decimal(s)) for s in sig]
