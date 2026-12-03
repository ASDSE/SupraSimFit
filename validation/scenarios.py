"""What a synthetic titration is made of, and the named grids of them.

A :class:`Scenario` fixes everything about a family of datasets except the
draw: the model, the binding regime, the design, the noise, how well the
entered inputs are said to be known and how wrongly they are entered, and any
planted misfit. The truth itself — the concentration scale, the titrant span,
the signal coefficients and the exact binding constants inside the regime — is
drawn per seed in :mod:`validation.generate`, so a scenario stands for a family
of titrations rather than one hand-picked curve.

:attr:`Scenario.id` is the store key: a stable string built from the fields, so
a row keeps its meaning across runs and across machines.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Iterator

from core.pipeline.inputs import TITRANT, AdditionError, ErrorModel, InputSpec, SharedSource

__all__ = [
    'ASSAYS',
    'COMPETITIVE',
    'DILUTION',
    'NOISY_FACTOR',
    'NO_SECOND_STEP',
    'ONE_KA',
    'SHARED_STOCK',
    'STATED_SIGMA',
    'TWO_KA',
    'Scenario',
    'SharedEntry',
    'SpecEntry',
    'addition_aware_grid',
    'addition_grid',
    'addition_joint_grid',
    'addition_misstated_grid',
    'addition_replicate_grid',
    'concentration_inputs',
    'conflict_grid',
    'dilution_grid',
    'dilution_ignored_grid',
    'fixed_concentrations',
    'input_aware_grid',
    'joint_grid',
    'lof_null_grid',
    'misfit_power_grid',
    'noise_law_aware_grid',
    'noise_law_grid',
    'one_step_null_grid',
    'owner_grid',
    'pooling_grid',
    'range_spec_grid',
    'reference_grid',
    'replicate_grid',
    'robustness_grid',
    'robustness_strained_grid',
    'runs_null_grid',
    'shared_source_grid',
    'stated_specs',
    'two_ka_weak_grid',
]

#: Assays with one binding constant and a dye whose free and bound forms both
#: emit, in the order the tables list them.
ONE_KA = ('GDA', 'IDA', 'DBA_HtoD', 'DBA_DtoH')

#: Assays with two stepwise binding constants and a dark host (``I_H`` is
#: pinned to zero by the registry, so the host contributes no signal).
TWO_KA = ('DBA_HG2', 'DBA_H2G')

#: Assays where a guest displaces a dye from the host, so the fit is given a
#: host–dye binding constant beside the concentrations.
COMPETITIVE = ('GDA', 'IDA')

ASSAYS = ONE_KA + TWO_KA

#: How much noisier than the others a replicate :attr:`Scenario.noisy_replicates`
#: names is: three times the standard deviation, a replicate measured with a
#: lamp or a detector out of its usual state.
NOISY_FACTOR = 3.0

#: Stated standard deviation of each entered input, in percent of the entered
#: value: a binding constant carried over from an earlier fit is known to about
#: 10 %, and a concentration made up by weighing and pipetting to about 3 %.
#: These are the figures the shipped panel offers, and the ones every check
#: that states an uncertainty uses.
STATED_SIGMA: dict[str, float] = {'binding_constant': 10.0, 'concentration': 3.0, 'titrant': 3.0}

#: The entered inputs of each assay: the conditions the fit receives, and the
#: titrant series, which moves as one scale factor.
INPUT_KEYS: dict[str, tuple[str, ...]] = {
    'GDA': ('Ka_dye', 'h0', 'g0', TITRANT),
    'IDA': ('Ka_dye', 'h0', 'd0', TITRANT),
    'DBA_HtoD': ('fixed_conc', TITRANT),
    'DBA_DtoH': ('fixed_conc', TITRANT),
    'DBA_HG2': ('h0', TITRANT),
    'DBA_H2G': ('h0', TITRANT),
}

#: How each input key is named in an id, and which stated standard deviation it takes.
_INPUT_KIND: dict[str, str] = {'Ka_dye': 'binding_constant', TITRANT: 'titrant'}


def _kind(key: str) -> str:
    """The kind of input *key* is, which fixes its stated standard deviation."""
    return _INPUT_KIND.get(key, 'concentration')


def _short(key: str) -> str:
    """The input key as an id writes it."""
    return 'titrant' if key == TITRANT else key


@dataclass(frozen=True)
class SpecEntry:
    """One entered input and the uncertainty stated for it, in percent of the entered value.

    A positive *sigma* states a standard deviation; otherwise the entry states
    the range ``lo`` to ``hi``, which may be asymmetric. The pair is what
    :meth:`to_spec` hands the application as an
    :class:`~core.pipeline.inputs.InputSpec`.

    Attributes
    ----------
    key : str
        Input key, ``TITRANT`` for the titrant series.
    sigma : float
        Standard deviation in percent of the entered value.
    lo, hi : float
        Range in percent of the entered value.
    """

    key: str
    sigma: float = 0.0
    lo: float = 0.0
    hi: float = 0.0

    def to_spec(self) -> InputSpec:
        """The application's spec for this entry."""
        if self.sigma > 0:
            return InputSpec.sigma_pct(self.sigma)
        return InputSpec.interval_pct(self.lo, self.hi)

    @property
    def token(self) -> str:
        """This entry as an id writes it."""
        if self.sigma > 0:
            return f'{_short(self.key)}={self.sigma:g}'
        return f'{_short(self.key)}={self.lo:g}:{self.hi:g}'


def stated_specs(assay: str) -> tuple[SpecEntry, ...]:
    """Every input of *assay* stated with the standard deviation of its kind (:data:`STATED_SIGMA`)."""
    return tuple(SpecEntry(key, sigma=STATED_SIGMA[_kind(key)]) for key in INPUT_KEYS[assay])


def concentration_inputs(assay: str) -> tuple[str, ...]:
    """The inputs of *assay* that are concentrations, the titrant series last."""
    return tuple(key for key in INPUT_KEYS[assay] if _kind(key) != 'binding_constant')


def fixed_concentrations(assay: str) -> tuple[str, ...]:
    """The conditions of *assay* that hold a concentration made up before the titration starts.

    These are the totals a titrant addition dilutes, unless the titrant stock
    was made up to carry one of them at the sample's own concentration.
    """
    return tuple(key for key in concentration_inputs(assay) if key != TITRANT)


@dataclass(frozen=True)
class SharedEntry:
    """One error several entered inputs carry together, as the panel states it.

    A stock, a balance or a pipette behind several inputs: one relative error
    of *sigma* percent that moves every input of *keys*, beside whatever each
    of them carries on its own.

    Attributes
    ----------
    name : str
        What the source is called, in a report and in an id.
    sigma : float
        Standard deviation in percent of each entered value.
    keys : tuple[str, ...]
        Input keys the source moves, two or more.
    """

    name: str
    sigma: float
    keys: tuple[str, ...]

    def to_source(self) -> SharedSource:
        """The application's object for this source."""
        return SharedSource(self.name, self.sigma, self.keys)

    @property
    def token(self) -> str:
        """This source as an id writes it."""
        return f'{self.name}={self.sigma:g}(' + '/'.join(_short(key) for key in self.keys) + ')'


@dataclass(frozen=True)
class Scenario:
    """One family of synthetic titrations.

    Attributes
    ----------
    assay : str
        Assay type name, one of :data:`ASSAYS`.
    regime : float
        Binding regime: the first binding constant times the fixed
        concentration the titration is run against. 0.1 is weak, 10 medium and
        1000 strong.
    n_points : int
        Titration points.
    noise : float
        Noise size as a fraction of the clean signal's range (constant) or of
        each point's own value (*proportional*).
    proportional : bool
        Noise scales with the signal instead of being constant across the
        titration.
    noise_floor : float
        Constant part of the noise, as a fraction of the clean signal's range,
        added in quadrature to the proportional part: a titration whose noise
        neither vanishes with the signal nor stays flat along it. It says
        nothing without *proportional* and is refused there.
    replicates : int
        Titrations measured; the fit is given their average and their scatter.
    replicate_scale : float
        Standard deviation of one scale factor per replicate, which multiplies
        that replicate's whole clean signal — a lamp, gain or path-length
        difference between runs. It is a difference between replicates rather
        than noise within one, so it is not part of
        :attr:`~validation.generate.Dataset.noise_sigma`.
    shifted_replicates : int
        Replicates measured on other binding constants than the rest: every
        binding constant the fit is free to move is *replicate_shift* times its
        truth in them. They are the last replicates (:attr:`shifted_rows`).
    replicate_shift : float
        The factor those replicates' binding constants carry; 1 unless some
        replicate is shifted.
    noisy_replicates : int
        Replicates whose noise is :data:`NOISY_FACTOR` times the others', the
        ones just before the shifted ones (:attr:`noisy_rows`). Shifted and
        noisy replicates together are fewer than half, so the rest are a
        majority the replicate test can hold them against.
    ratio : float | None
        Guest to dye binding constant of a competitive assay; drawn per seed
        from ``0.01, 1, 100`` when ``None``.
    k_ratio : float | None
        First to second binding constant of a two-Ka model; drawn per seed from
        ``0.01, 1, 100`` when ``None``.
    titrant_span : float | None
        Last titrant concentration as a multiple of the fixed concentration;
        drawn per seed between 1.5 and 20 when ``None``.
    titrant_decades : float
        Spaces the titrant concentrations evenly in the log over this many
        decades below the last one; 0 spaces them evenly from the last over
        the number of points. Where the dye is titrated a log series takes the
        signal down to a small fraction of its top.
    i0 : bool | None
        Whether the truth carries a signal offset; drawn per seed when ``None``.
    offset : float | None
        The truth's signal offset as a fraction of the offset-free signal's
        range, set rather than drawn, and negative where a blank or a
        reference was subtracted; ``None`` leaves it to *i0*.
    offset_floor : bool
        The fit is given a lower bound of zero under the offset — the choice
        for a raw signal that includes its blank — instead of the default,
        which bounds it on neither side. A statement about the fit, so the
        titration is the same as without it.
    dark_free_dye : bool
        The free dye emits nothing, so its coefficient's lower bound is the
        truth and the fit meets an active bound.
    specs : tuple[SpecEntry, ...]
        Stated uncertainty of each entered input. Empty: every input is taken
        as exact, and the reported interval is the conditional one.
    entry_multiple : float
        Multiplies every entry error: 0 enters the inputs exactly, 1 as wrongly
        as stated, above 1 more wrongly than stated.
    shared_entries : tuple[str, ...]
        Inputs whose entry errors come from one common draw although each is
        stated on its own — a shared stock solution, stated as independent.
    misfit_sine : float
        Half-wave sine added to the clean signal of every replicate, as a
        fraction of the signal range: a departure from the model the data
        share.
    titrant_error : float
        Scale error of the entered titrant series, as a fraction, planted
        whatever the specs state.
    dilution : tuple[float, float] | None
        Range the final dilution is drawn log-uniformly from, per seed: the
        last titrant concentration as a fraction of the titrant stock, so 0.1
        is a sample a tenth of which is stock by the end. ``None``: the totals
        stay constant, which is a titrant stock made up in the sample solution.
    stock_contains : tuple[str, ...]
        Fixed concentrations the titrant stock carries at the sample's own
        concentration, so a titrant addition does not dilute them.
    declare_stock : bool
        Whether the fit is told the titrant stock. ``False`` fits a diluted
        titration as if its totals stayed constant, which is what the dilution
        option costs when it is left off.
    shared_sources : tuple[SharedEntry, ...]
        Errors several entered inputs carry together. Each is drawn once per
        dataset and multiplies into every input it loads, and the fit is told
        the same sources.
    additions : float
        Standard deviation of the random relative error of each titrant
        addition, in percent: the true titrant series of a replicate is the
        planned one moved by one error per addition
        (:func:`~core.pipeline.inputs.perturb_titrant`). 0 draws none.
    sequential : bool
        The additions go into one cuvette one after another, so every point
        carries the errors of the additions before it; otherwise every point
        is a sample prepared on its own. It describes both the additions drawn
        and the ones stated, and says nothing where neither is.
    repeated_reads : bool
        The replicates are repeated reads of one titration and carry one set
        of addition errors between them; otherwise every replicate is a
        titration of its own with its own errors.
    stated_additions : float
        Standard deviation of each addition's error the fit is told, in
        percent; 0 tells it nothing. What is stated is independent of what is
        drawn, so a scenario can state more or less than its data carry.
    stated_repeated_reads : bool
        The fit is told the replicates are repeated reads of one titration
        rather than separate titrations.
    """

    assay: str
    regime: float = 10.0
    n_points: int = 12
    noise: float = 0.01
    proportional: bool = False
    noise_floor: float = 0.0
    replicates: int = 1
    replicate_scale: float = 0.0
    shifted_replicates: int = 0
    replicate_shift: float = 1.0
    noisy_replicates: int = 0
    ratio: float | None = None
    k_ratio: float | None = None
    titrant_span: float | None = None
    titrant_decades: float = 0.0
    i0: bool | None = None
    offset: float | None = None
    offset_floor: bool = False
    dark_free_dye: bool = False
    specs: tuple[SpecEntry, ...] = ()
    entry_multiple: float = 1.0
    shared_entries: tuple[str, ...] = ()
    misfit_sine: float = 0.0
    titrant_error: float = 0.0
    dilution: tuple[float, float] | None = None
    stock_contains: tuple[str, ...] = ()
    declare_stock: bool = True
    shared_sources: tuple[SharedEntry, ...] = ()
    additions: float = 0.0
    sequential: bool = True
    repeated_reads: bool = False
    stated_additions: float = 0.0
    stated_repeated_reads: bool = False

    def __post_init__(self) -> None:
        if self.assay not in ASSAYS:
            raise ValueError(f'{self.assay!r} is not a validated assay; they are {", ".join(ASSAYS)}.')
        if self.noise_floor > 0 and not self.proportional:
            raise ValueError(
                'noise_floor is the constant part of a noise that grows with the signal, so it says nothing '
                'with proportional=False; state the size of a constant noise in noise itself.'
            )
        keys = set(INPUT_KEYS[self.assay])
        unknown = {e.key for e in self.specs} - keys
        if unknown:
            raise ValueError(f'{self.assay} has no input {sorted(unknown)}; its inputs are {INPUT_KEYS[self.assay]}.')
        if set(self.shared_entries) - {e.key for e in self.specs}:
            raise ValueError('shared_entries names an input that carries no spec.')
        for source in self.shared_sources:
            if set(source.keys) - keys:
                raise ValueError(f'{source.name} loads an input {self.assay} does not have: {sorted(source.keys)}.')
            if len(set(source.keys)) < 2:
                raise ValueError(f'{source.name} loads fewer than two inputs; state it on the input itself.')
            if not source.sigma > 0:
                raise ValueError(f'{source.name} states a standard deviation of {source.sigma}.')
        if len({source.name for source in self.shared_sources}) != len(self.shared_sources):
            raise ValueError('two shared sources carry the same name.')
        if self.dilution is not None and not 0 < self.dilution[0] <= self.dilution[1] < 1:
            raise ValueError(f'the final dilution has to lie between 0 and 1; {self.dilution} was given.')
        fixed = fixed_concentrations(self.assay)
        if set(self.stock_contains) - set(fixed):
            raise ValueError(
                f'{self.assay} has no fixed concentration {sorted(set(self.stock_contains) - set(fixed))}.'
            )
        if set(self.stock_contains) == set(fixed):
            raise ValueError('a stock carrying every fixed concentration dilutes nothing; leave the dilution out.')
        if self.dilution is None and (self.stock_contains or not self.declare_stock):
            raise ValueError('a titrant stock is stated only where the scenario states a dilution.')
        if (self.shifted_replicates > 0) != (self.replicate_shift != 1.0):
            raise ValueError(
                'a shifted replicate needs a shift other than 1, and a shift other than 1 needs a shifted replicate.'
            )
        if 2 * (self.shifted_replicates + self.noisy_replicates) >= self.replicates:
            raise ValueError(
                'shifted and noisy replicates have to be fewer than half of the replicates, so that the rest are '
                'a majority to hold them against.'
            )
        if self.titrant_decades < 0:
            raise ValueError('a log-spaced titrant series spans a positive number of decades; 0 spaces it evenly.')
        if self.offset is not None and self.i0 is not None:
            raise ValueError('the offset is either set (offset) or drawn (i0), not both.')
        if self.dark_free_dye and self.assay not in ONE_KA:
            raise ValueError(f'{self.assay} has no dye whose free form could be dark.')
        if self.additions < 0 or self.stated_additions < 0:
            raise ValueError('the error of an addition is a standard deviation and cannot be negative.')
        if not self.sequential and not (self.additions or self.stated_additions):
            raise ValueError('how the additions were made says nothing where no addition error is drawn or stated.')
        if self.repeated_reads and not (self.additions and self.replicates > 1):
            raise ValueError(
                'repeated reads share the addition errors of several replicates; draw some, on two or more.'
            )
        if self.stated_repeated_reads and not (self.stated_additions and self.replicates > 1):
            raise ValueError('repeated reads are stated of two or more replicates whose addition error is stated.')

    @property
    def data_id(self) -> str:
        """Key of the titration itself: every field that fixes the truth and the measurement.

        Two scenarios that differ only in how their inputs are stated and
        entered share this key, and therefore share their truth and their
        noise: what a stated uncertainty or a wronger entry does to the fit is
        then read off the same measurements rather than off another draw.
        :attr:`entry_id` carries the same pairing into the entry errors.
        """
        parts = [self.assay, f'K={self.regime:g}', f'n={self.n_points}', f'noise={self.noise:g}']
        if self.proportional:
            parts.append('prop')
        if self.noise_floor:
            parts.append(f'floor={self.noise_floor:g}')
        if self.replicates != 1:
            parts.append(f'm={self.replicates}')
        if self.replicate_scale:
            parts.append(f'rscale={self.replicate_scale:g}')
        if self.shifted_replicates:
            parts.append(f'shift={self.shifted_replicates}x{self.replicate_shift:g}')
        if self.noisy_replicates:
            parts.append(f'noisy={self.noisy_replicates}')
        if self.ratio is not None:
            parts.append(f'ratio={self.ratio:g}')
        if self.k_ratio is not None:
            parts.append(f'kr={self.k_ratio:g}')
        if self.titrant_span is not None:
            parts.append(f'span={self.titrant_span:g}')
        if self.titrant_decades:
            parts.append(f'log={self.titrant_decades:g}')
        if self.i0 is not None:
            parts.append('I0' if self.i0 else 'noI0')
        if self.offset is not None:
            parts.append(f'off={self.offset:g}')
        if self.dark_free_dye:
            parts.append('dark')
        if self.misfit_sine:
            parts.append(f'sine={self.misfit_sine:g}')
        if self.dilution is not None:
            parts.append(f'dil={self.dilution[0]:g}:{self.dilution[1]:g}')
        if self.stock_contains:
            parts.append('instock(' + '/'.join(self.stock_contains) + ')')
        if self.additions:
            parts.append(_additions_token('add', self.additions, self.sequential, self.repeated_reads))
        return ','.join(parts)

    @property
    def entry_id(self) -> str:
        """Key of the entry-error stream: the titration and the uncertainties stated for its inputs.

        The multiple is left out, so the standardised entry errors of the same
        titration are one draw and the entries at 2 or 5 times the stated
        uncertainty are that draw scaled. A difference between two multiples is
        then the multiple and not another draw.
        """
        parts = [self.data_id]
        if self.specs:
            parts.append('spec(' + '/'.join(e.token for e in self.specs) + ')')
            if self.shared_entries:
                parts.append('shared(' + '/'.join(_short(k) for k in self.shared_entries) + ')')
        if self.shared_sources:
            parts.append('src(' + '/'.join(s.token for s in self.shared_sources) + ')')
        return ','.join(parts)

    @property
    def id(self) -> str:
        """Stable, human-readable key of this scenario — the key its rows are stored under.

        The titration's own key (:attr:`data_id`), then how its inputs are
        stated and entered. ``sig`` alone stands for the assay's stated
        uncertainties (:func:`stated_specs`); anything else is spelled out
        input by input.
        """
        parts = [self.data_id]
        if self.specs:
            if self.specs == stated_specs(self.assay):
                parts.append('sig')
            else:
                parts.append('spec(' + '/'.join(e.token for e in self.specs) + ')')
            if self.entry_multiple != 1.0:
                parts.append(f'ent={self.entry_multiple:g}')
            if self.shared_entries:
                parts.append('shared(' + '/'.join(_short(k) for k in self.shared_entries) + ')')
        if self.titrant_error:
            parts.append(f'titr={self.titrant_error:g}')
        if not self.declare_stock:
            parts.append('nostock')
        if self.offset_floor:
            parts.append('I0>=0')
        if self.shared_sources:
            parts.append('src(' + '/'.join(s.token for s in self.shared_sources) + ')')
        if self.stated_additions:
            parts.append(
                _additions_token('stated_add', self.stated_additions, self.sequential, self.stated_repeated_reads)
            )
        return ','.join(parts)

    @property
    def shifted_rows(self) -> tuple[int, ...]:
        """Replicate rows measured on shifted binding constants: the last :attr:`shifted_replicates`."""
        return tuple(range(self.replicates - self.shifted_replicates, self.replicates))

    @property
    def noisy_rows(self) -> tuple[int, ...]:
        """Replicate rows carrying :data:`NOISY_FACTOR` times the noise: the ones just before the shifted rows."""
        end = self.replicates - self.shifted_replicates
        return tuple(range(end - self.noisy_replicates, end))

    @property
    def input_specs(self) -> dict[str, InputSpec]:
        """The stated uncertainties, as the fit configuration takes them."""
        return {e.key: e.to_spec() for e in self.specs}

    @property
    def error_model(self) -> ErrorModel:
        """Every stated error source, as the fit configuration and the sensitivity analysis take them."""
        return ErrorModel(
            specs=self.input_specs,
            shared=tuple(source.to_source() for source in self.shared_sources),
            additions=(
                AdditionError(
                    self.stated_additions, self.sequential, separate_titrations=not self.stated_repeated_reads
                )
                if self.stated_additions
                else None
            ),
        )


def _additions_token(name: str, sigma: float, sequential: bool, repeated_reads: bool) -> str:
    """An addition error as an id writes it: its size, how the additions were made, and whether replicates share it."""
    return f'{name}={sigma:g}:' + ('seq' if sequential else 'sep') + (':reads' if repeated_reads else '')


# --------------------------------------------------------------------------
# Named grids. Each is a plain function returning a list of scenarios; a check
# names one, and the check's claim is about exactly these scenarios.
# --------------------------------------------------------------------------

#: The two noise sizes every grid spans: half a percent of the signal range is
#: a clean plate reader, three percent a demanding measurement.
NOISE = (0.005, 0.03)


def owner_grid() -> list[Scenario]:
    """Every assay across the three regimes, five designs and both noise sizes, inputs exact.

    The grid the conditional interval is claimed on: 6 assays x weak, medium
    and strong binding x 5, 8, 12, 20 and 30 points x low and high noise.
    """
    return [
        Scenario(assay=assay, regime=regime, n_points=n, noise=noise)
        for assay in ASSAYS
        for regime in (0.1, 10.0, 1000.0)
        for n in (5, 8, 12, 20, 30)
        for noise in NOISE
    ]


def two_ka_weak_grid() -> list[Scenario]:
    """The weak two-Ka regime: both stepwise models, a dark host, inputs exact.

    ``K1*h0`` of 0.3, 1 and 3 against first-to-second ratios of 10, 100 and
    1000, at 12 and 30 points and three noise sizes: the regime where the
    data limit a constant on both sides least often, and where a closed
    interval is the hardest to trust.
    """
    return [
        Scenario(assay=assay, regime=regime, k_ratio=k_ratio, n_points=n, noise=noise)
        for assay in TWO_KA
        for regime in (0.3, 1.0, 3.0)
        for k_ratio in (10.0, 100.0, 1000.0)
        for n in (12, 30)
        for noise in (0.005, 0.01, 0.03)
    ]


def input_aware_grid() -> list[Scenario]:
    """Every assay with its inputs stated and entered as wrongly as stated."""
    return [
        Scenario(assay=assay, regime=regime, n_points=n, noise=noise, specs=stated_specs(assay))
        for assay in ASSAYS
        for regime in (0.1, 10.0, 1000.0)
        for n in (8, 12, 20, 30)
        for noise in NOISE
    ]


def range_spec_grid() -> list[Scenario]:
    """Inputs stated as a range rather than a standard deviation.

    A binding constant carried over from an earlier fit arrives as a range; the
    concentration beside it is stated narrowly. The entered values are drawn
    uniformly over the stated range, which is what the range claims.
    """
    grid = []
    for assay in ASSAYS:
        keys = INPUT_KEYS[assay]
        wide = keys[0]
        narrow = keys[1] if len(keys) > 2 else TITRANT
        specs = (SpecEntry(wide, lo=-20.0, hi=20.0), SpecEntry(narrow, lo=-5.0, hi=5.0))
        for regime in (0.1, 10.0, 1000.0):
            for n in (12, 30):
                grid.append(Scenario(assay=assay, regime=regime, n_points=n, noise=0.01, specs=specs))
    return grid


def conflict_grid(multiples: tuple[float, ...]) -> list[Scenario]:
    """Inputs stated and entered at each of *multiples* times the stated uncertainty.

    At 1 the inputs are entered as wrongly as stated and a rejection is a false
    alarm; above 1 the stated uncertainty is too small and a rejection is the
    test doing its job. The null rate and the power curve are read off this one
    grid, so the rows they compare are the same designs at different multiples.
    Its designs at multiple 1 are also designs of :func:`input_aware_grid`, and
    the two carry the same ids, so ``conflict-null`` reads them from there.
    """
    return [
        Scenario(
            assay=assay,
            regime=regime,
            n_points=n,
            noise=noise,
            specs=stated_specs(assay),
            entry_multiple=multiple,
        )
        for multiple in multiples
        for assay in ASSAYS
        for regime in (0.1, 10.0, 1000.0)
        for n in (8, 20)
        for noise in NOISE
    ]


def lof_null_grid() -> list[Scenario]:
    """Replicated titrations the model does describe: the lack-of-fit F test should not fire.

    With two or more replicates the fit is measured against the scatter of the
    data themselves, which is the test with power to see a departure.
    """
    return [
        Scenario(assay=assay, regime=regime, n_points=n, noise=0.01, replicates=m, specs=stated_specs(assay))
        for assay in ONE_KA
        for regime in (0.1, 10.0, 1000.0)
        for m in (2, 3, 8)
        for n in (8, 20)
    ]


#: The noise along a titration whose law the fit reads off its replicates:
#: constant, proportional to the signal, and two percent of the signal with a
#: constant floor of half a percent of the range under it.
_NOISE_LAW_SHAPES: tuple[dict[str, Any], ...] = (
    {'noise': 0.02},
    {'noise': 0.02, 'proportional': True},
    {'noise': 0.02, 'proportional': True, 'noise_floor': 0.005},
)

#: Constant noise measured on four replicates that differ by a scale factor of
#: three percent — a lamp or gain difference, which is not noise about the
#: curve and must not be weighted as if it were.
_LAMP: dict[str, Any] = {'noise': 0.01, 'replicates': 4, 'replicate_scale': 0.03}

#: The scatter the two-step model is read under, at 12 points: each shape at
#: four replicates, the proportional one at the two smallest replicate counts a
#: law can be read from, and the lamp case.
_TWO_STEP_SCATTER: tuple[dict[str, Any], ...] = (
    {'noise': 0.02, 'replicates': 4},
    {'noise': 0.02, 'proportional': True, 'replicates': 4},
    {'noise': 0.02, 'proportional': True, 'noise_floor': 0.005, 'replicates': 4},
    {'noise': 0.02, 'proportional': True, 'replicates': 2},
    {'noise': 0.02, 'proportional': True, 'replicates': 3},
    _LAMP,
)


#: Replicate counts and point counts the noise law is read under: two, three
#: and eight replicates at 8 and 20 points, and four replicates at 12 points.
_NOISE_LAW_DESIGNS: tuple[tuple[int, int], ...] = ((2, 8), (2, 20), (3, 8), (3, 20), (8, 8), (8, 20), (4, 12))


def noise_law_grid() -> list[Scenario]:
    """Replicated titrations whose noise the fit reads a law off, inputs exact.

    Every one-Ka assay in the medium and strong regimes, against each shape of
    :data:`_NOISE_LAW_SHAPES` at the designs of :data:`_NOISE_LAW_DESIGNS` —
    two replicates of constant noise are where a law read off their scatter
    can spread the weights furthest — and against the lamp case
    (:data:`_LAMP`) at 12 points. Beside them the two-step model in the same
    regimes under :data:`_TWO_STEP_SCATTER` at 12 points. The inputs are
    exact, so the reported interval is the conditional one and what the rows
    measure is the weighting alone.
    """
    grid = [
        Scenario(assay=assay, regime=regime, n_points=n, replicates=m, **shape)
        for assay in ONE_KA
        for regime in (10.0, 1000.0)
        for shape in _NOISE_LAW_SHAPES
        for m, n in _NOISE_LAW_DESIGNS
    ]
    grid += [
        Scenario(assay=assay, regime=regime, n_points=12, **_LAMP) for assay in ONE_KA for regime in (10.0, 1000.0)
    ]
    grid += [
        Scenario(assay='DBA_HG2', regime=regime, n_points=12, **scatter)
        for regime in (10.0, 1000.0)
        for scatter in _TWO_STEP_SCATTER
    ]
    return grid


#: The shapes of noise the efficiency of the weights is read under: constant,
#: growing with the signal, and the two together, 2 % in each part's own scale
#: and 0.5 % for the floor of the mixed one.
_EFFICIENCY_NOISE: tuple[dict[str, Any], ...] = (
    {'noise': 0.02},
    {'noise': 0.02, 'proportional': True, 'noise_floor': 0.005},
    {'noise': 0.02, 'proportional': True},
)

#: The two signal ranges. Wide: no offset and a titrant series over two and a
#: half decades, so where the dye is titrated (GDA, DBA dye-to-host) the
#: signal falls to a fraction of a percent of its top; in IDA, where the dye
#: is held, the free dye is dark and the guest binds a hundred times more
#: strongly than the dye, so it displaces the dye almost wholly. Moderate: an
#: offset of 30 % of the signal range under an even series. Elsewhere the
#: guest of a competitive assay binds as strongly as the dye: at a ratio of
#: 0.01 or 100 the competition leaves the guest's constant undetermined in
#: many draws, and a Ka on the edge of its box, the same for both fits, would
#: swamp what the weights do.
_EFFICIENCY_RANGES: dict[str, dict[str, dict[str, Any]]] = {
    'wide': {
        'GDA': {'i0': False, 'titrant_decades': 2.5, 'ratio': 1.0},
        'IDA': {'i0': False, 'titrant_decades': 2.5, 'dark_free_dye': True, 'ratio': 100.0},
        'DBA_DtoH': {'i0': False, 'titrant_decades': 2.5},
    },
    'moderate': {
        'GDA': {'i0': True, 'ratio': 1.0},
        'IDA': {'i0': True, 'ratio': 1.0},
        'DBA_DtoH': {'i0': True},
    },
}


def noise_efficiency_grid() -> list[Scenario]:
    """Replicated titrations for what weighting by the noise law the replicates show costs or gains in Ka.

    GDA, IDA and DBA dye-to-host in the medium regime at 15 points, each at the
    two signal ranges of :data:`_EFFICIENCY_RANGES`, under every shape of
    :data:`_EFFICIENCY_NOISE`, at two, three, five and eight replicates; the
    inputs exact, so what the rows measure is the weighting alone.
    """
    return [
        Scenario(assay=assay, regime=10.0, n_points=15, replicates=m, **shape, **ranges[assay])
        for ranges in _EFFICIENCY_RANGES.values()
        for assay in ('GDA', 'IDA', 'DBA_DtoH')
        for shape in _EFFICIENCY_NOISE
        for m in (2, 3, 5, 8)
    ]


def noise_law_aware_grid() -> list[Scenario]:
    """The same weighting with the inputs stated and entered as wrongly as stated.

    Four replicates of a titration whose noise grows with the signal, with and
    without a constant floor under it, so the reported interval and the check
    on the entered inputs are both read on data that carry a noise law.
    """
    return [
        Scenario(
            assay=assay,
            regime=regime,
            n_points=12,
            noise=0.02,
            proportional=True,
            noise_floor=floor,
            replicates=4,
            specs=stated_specs(assay),
        )
        for assay in ONE_KA
        for regime in (10.0, 1000.0)
        for floor in (0.0, 0.005)
    ]


def runs_null_grid() -> list[Scenario]:
    """Single titrations the model does describe: the runs test should not fire.

    With one signal there is no scatter to measure against, and what is left is
    whether the residuals change sign as often as a fit of this model to noise
    would.
    """
    return [
        Scenario(assay=assay, regime=regime, n_points=n, noise=0.01, specs=stated_specs(assay))
        for assay in ONE_KA
        for regime in (0.1, 10.0, 1000.0)
        for n in (8, 12, 20, 30)
    ]


def misfit_power_grid() -> list[Scenario]:
    """Data the model does not describe: a smooth departure, and a titrant series off by 15 %.

    The sine is two percent of the signal range and shared by every replicate,
    which is what a systematic departure looks like; the titrant error scales
    the whole series, which no signal parameter can absorb.
    """
    grid = [
        Scenario(
            assay=assay,
            regime=regime,
            n_points=n,
            noise=0.01,
            replicates=m,
            misfit_sine=0.02,
            specs=stated_specs(assay),
        )
        for assay in ONE_KA
        for regime in (0.1, 10.0, 1000.0)
        for n, m in ((12, 4), (20, 4), (20, 1), (30, 1))
    ]
    grid += [
        Scenario(
            assay=assay,
            regime=regime,
            n_points=n,
            noise=0.005,
            titrant_error=0.15,
            specs=stated_specs(assay),
        )
        for assay in ONE_KA
        for regime in (0.1, 10.0, 1000.0)
        for n in (12, 20, 30)
    ]
    return grid


def robustness_grid() -> list[Scenario]:
    """Strains the interval is still claimed to hold under.

    Entries half as wrong as stated, a truth whose free dye is dark and whose
    offset is zero so the coefficient bounds are active, and noise that scales
    with the signal instead of being constant. In each the stated uncertainty
    still covers the entry error, so the interval's premise holds.
    """
    grid = [
        Scenario(assay=assay, regime=regime, n_points=12, noise=noise, specs=stated_specs(assay), entry_multiple=0.5)
        for assay in ASSAYS
        for regime in (0.1, 10.0, 1000.0)
        for noise in NOISE
    ]
    grid += [
        Scenario(
            assay=assay,
            regime=regime,
            n_points=12,
            noise=0.01,
            i0=False,
            dark_free_dye=True,
            specs=stated_specs(assay),
        )
        for assay in ONE_KA
        for regime in (0.1, 10.0, 1000.0)
    ]
    grid += [
        Scenario(
            assay=assay,
            regime=regime,
            n_points=12,
            noise=0.02,
            proportional=True,
            specs=stated_specs(assay),
        )
        for assay in ASSAYS
        for regime in (0.1, 10.0, 1000.0)
    ]
    return grid


def robustness_strained_grid() -> list[Scenario]:
    """Strains that break the interval's premise, so its behaviour is described rather than judged.

    Entries twice as wrong as stated, and one stock error shared by two inputs
    that were each stated on their own: in both the stated uncertainty is not
    the uncertainty the entries actually carry.
    """
    grid = [
        Scenario(assay=assay, regime=regime, n_points=12, noise=noise, specs=stated_specs(assay), entry_multiple=2.0)
        for assay in ASSAYS
        for regime in (0.1, 10.0, 1000.0)
        for noise in NOISE
    ]
    for assay in ASSAYS:
        keys = INPUT_KEYS[assay]
        shared = (keys[1], TITRANT) if len(keys) > 2 else (keys[0], TITRANT)
        for regime in (0.1, 10.0, 1000.0):
            for noise in NOISE:
                grid.append(
                    Scenario(
                        assay=assay,
                        regime=regime,
                        n_points=12,
                        noise=noise,
                        specs=stated_specs(assay),
                        shared_entries=shared,
                    )
                )
    return grid


#: Range the final dilution of a diluted scenario is drawn from: the last
#: titrant concentration as a fraction of the stock. Two percent is a titration
#: whose dilution a fit can ignore; twenty percent is one it cannot, and the
#: largest a titration into one cuvette usually reaches.
DILUTION = (0.02, 0.20)

#: What the shared error source of :func:`shared_source_grid` is called: one
#: stock solution behind every concentration of the sample.
SHARED_STOCK = 'Stock'


def dilution_grid() -> list[Scenario]:
    """Titrations whose fixed totals the titrant dilutes, fitted with the stock declared.

    Every assay across the three regimes and both noise sizes, the final
    dilution drawn per seed inside :data:`DILUTION`; the inputs are exact, so
    the reported interval is the conditional one and what is measured is the
    model. Beside them the two competitive assays with the second fixed
    species carried by the stock, which dilutes the host alone.
    """
    grid = [
        Scenario(assay=assay, regime=regime, n_points=12, noise=noise, dilution=DILUTION)
        for assay in ASSAYS
        for regime in (0.1, 10.0, 1000.0)
        for noise in NOISE
    ]
    grid += [
        Scenario(
            assay=assay,
            regime=10.0,
            n_points=12,
            noise=noise,
            dilution=DILUTION,
            stock_contains=(fixed_concentrations(assay)[1],),
        )
        for assay in COMPETITIVE
        for noise in NOISE
    ]
    return grid


def dilution_ignored_grid() -> list[Scenario]:
    """The medium-regime titrations of :func:`dilution_grid`, fitted as if their totals stayed constant.

    The scenarios carry the same :attr:`~Scenario.data_id` as their declared
    twins, so they are the same measurements: what the rows show is the price
    of leaving the titrant stock out, read off the titrations that were run
    with it.
    """
    return [
        Scenario(assay=assay, regime=10.0, n_points=12, noise=noise, dilution=DILUTION, declare_stock=False)
        for assay in ASSAYS
        for noise in NOISE
    ]


def shared_source_grid() -> list[Scenario]:
    """One error common to every concentration of the sample, stated as such and drawn as such.

    Every input carries the standard deviation of its kind on its own, and one
    source of four percent moves every concentration — the host, the fixed
    partner and the titrant — together, as one stock solution behind all of
    them does. The entries are drawn from exactly that model and the fit is
    told it, so the reported interval is judged on its own premise.
    """
    return [
        Scenario(
            assay=assay,
            regime=regime,
            n_points=12,
            noise=noise,
            specs=stated_specs(assay),
            shared_sources=(SharedEntry(SHARED_STOCK, 4.0, concentration_inputs(assay)),),
        )
        for assay in ASSAYS
        for regime in (0.1, 10.0, 1000.0)
        for noise in NOISE
    ]


def reference_grid() -> list[Scenario]:
    """Small designs solved twice: by the engine and by an independent profile.

    Short titrations of every assay, inputs exact, where the reference's own
    grid-and-root-finding profile is cheap enough to run on every seed. Beside
    them six replicated titrations whose noise grows with the signal, where
    both computations carry the law the replicates show: the agreement is then
    stated for a weighted fit as well as for an unweighted one.
    """
    grid = [
        Scenario(assay=assay, regime=regime, n_points=n, noise=0.01)
        for assay in ASSAYS
        for regime in (0.1, 10.0, 1000.0)
        for n in (8, 12)
    ]
    grid += [
        Scenario(assay=assay, regime=regime, n_points=12, noise=0.02, proportional=True, replicates=4)
        for assay in ('GDA', 'IDA', 'DBA_HG2')
        for regime in (10.0, 1000.0)
    ]
    return grid


def pooling_grid() -> list[Scenario]:
    """Replicated titrations, for the interval of their average against the interval of their points pooled.

    Three kinds of scatter: independent noise of constant size, which the F
    test assumes; noise that grows with the signal; and four replicates sharing
    one smooth departure from the model, which is the case the averaging is
    there for.
    """
    grid = []
    for assay in ONE_KA:
        for regime in (0.1, 10.0, 1000.0):
            common = dict(assay=assay, regime=regime, n_points=12, replicates=4)
            grid.append(Scenario(noise=0.02, **common))
            grid.append(Scenario(noise=0.02, proportional=True, **common))
            grid.append(Scenario(noise=0.02, misfit_sine=0.02, **common))
    return grid


def replicate_grid(shifted: bool) -> list[Scenario]:
    """Replicated titrations fitted replicate by replicate, some replicates departing from the rest.

    Three, five and eight replicates of every one-Ka assay across the three
    regimes, inputs exact. With *shifted* false, either every replicate is
    measured alike or one carries three times the noise of the others: a
    replicate measured like the others that the test leaves out of the average
    is a false exclusion, and how often the noisy one is left out is the power
    of Cochran's test to exclude a replicate whose scatter is out of line.
    With *shifted* true, one replicate measured at three times or a third of
    the true binding constant, and at five and eight replicates two at three
    times: how often the test finds them is its power.
    """
    if shifted:
        departures = [
            (m, {'shifted_replicates': count, 'replicate_shift': factor})
            for m in (3, 5, 8)
            for count, factor in ((1, 3.0), (1, 1 / 3), (2, 3.0))
            if 2 * count < m
        ]
    else:
        departures = [(m, {'noisy_replicates': noisy}) for m in (3, 5, 8) for noisy in (0, 1)]
    return [
        Scenario(assay=assay, regime=regime, n_points=12, noise=0.01, replicates=m, **departure)
        for assay in ONE_KA
        for regime in (0.1, 10.0, 1000.0)
        for m, departure in departures
    ]


#: First to second binding constant of a two-step titration whose second step
#: is absent: at a millionth of the first, the second constant binds nothing a
#: titration can see.
NO_SECOND_STEP = 1e6


def one_step_null_grid() -> list[Scenario]:
    """Two-step models fitted to titrations with no second step, inputs exact.

    Both stepwise models with the second constant at
    1/:data:`NO_SECOND_STEP` of the first, the first step at ``K1·h0`` of 1
    and 3, 12 and 30 points, one titration of constant noise and three
    replicates of noise that grows with the signal. A lower edge on the second
    constant here claims a step the data do not carry.
    """
    return [
        Scenario(assay=assay, regime=regime, k_ratio=NO_SECOND_STEP, n_points=n, **noise)
        for assay in TWO_KA
        for regime in (1.0, 3.0)
        for n in (12, 30)
        for noise in ({'noise': 0.01}, {'noise': 0.02, 'proportional': True, 'replicates': 3})
    ]


def joint_grid() -> list[Scenario]:
    """Two-constant models across the regimes, for the joint region of the pair."""
    return [
        Scenario(assay=assay, regime=regime, k_ratio=k_ratio, n_points=n, noise=0.01)
        for assay in TWO_KA
        for regime in (0.3, 1.0, 10.0, 1000.0)
        for k_ratio in (10.0, 100.0, 1000.0)
        for n in (12, 30)
    ]


def before_after_grid() -> list[Scenario]:
    """Designs run through both the present engine and the previous release's search."""
    return [
        Scenario(assay=assay, regime=regime, n_points=n, noise=noise)
        for assay in ONE_KA
        for regime in (0.1, 10.0, 1000.0)
        for n in (8, 12, 20)
        for noise in NOISE
    ]


#: The one-Ka assays the addition checks span.
_ADDITION_ASSAYS = ('DBA_HtoD', 'DBA_DtoH', 'IDA', 'GDA')


def _additions(sigma: float, sequential: bool, **design: Any) -> Scenario:
    """One titration whose additions carry an error of *sigma* percent, stated to the fit as exactly that."""
    return Scenario(additions=sigma, stated_additions=sigma, sequential=sequential, **design)


def addition_grid() -> list[Scenario]:
    """Titrations whose every addition carries a random error, stated to the fit as it was drawn, inputs exact.

    Every one-Ka assay, the additions made one after another into one cuvette
    or each sample prepared on its own, at 1 % and 3 %:

    - one titration of 12 points with constant noise of 0.2 % of the signal
      range, in the medium and strong regimes;
    - three replicates, each a titration of its own, of 12 points with
      constant noise of 0.5 %, in both regimes;
    - one titration of 8 and of 30 points with constant noise of 0.5 % and
      additions of 1 %, in the medium regime;
    - three separate titrations of 12 points whose noise is 1 % of the signal
      itself, additions of 3 %, in the medium regime;
    - one titration of 12 points, sequential additions of 3 %, at a final
      dilution of two to twenty percent with the titrant stock declared, in
      the medium regime;
    - three replicates that are repeated reads of one titration, sharing its
      additions of 3 % and stated so, constant noise of 0.5 %, in the medium
      regime.

    Beside them both two-step models, one titration of 12 points with
    sequential additions of 3 % and constant noise of 0.2 %, in both regimes.
    """
    grid = []
    for assay in _ADDITION_ASSAYS:
        for sequential in (True, False):
            for sigma in (1.0, 3.0):
                for regime in (10.0, 1000.0):
                    grid.append(_additions(sigma, sequential, assay=assay, regime=regime, n_points=12, noise=0.002))
                    grid.append(
                        _additions(
                            sigma, sequential, assay=assay, regime=regime, n_points=12, noise=0.005, replicates=3
                        )
                    )
            for n in (8, 30):
                grid.append(_additions(1.0, sequential, assay=assay, regime=10.0, n_points=n, noise=0.005))
            grid.append(
                _additions(
                    3.0, sequential, assay=assay, regime=10.0, n_points=12, noise=0.01, proportional=True, replicates=3
                )
            )
            grid.append(
                Scenario(
                    assay=assay,
                    regime=10.0,
                    n_points=12,
                    noise=0.005,
                    replicates=3,
                    additions=3.0,
                    sequential=sequential,
                    repeated_reads=True,
                    stated_additions=3.0,
                    stated_repeated_reads=True,
                )
            )
        grid.append(_additions(3.0, True, assay=assay, regime=10.0, n_points=12, noise=0.002, dilution=DILUTION))
    grid += [
        _additions(3.0, True, assay=assay, regime=regime, n_points=12, noise=0.002)
        for assay in TWO_KA
        for regime in (10.0, 1000.0)
    ]
    return grid


def addition_misstated_grid() -> list[Scenario]:
    """Addition errors stated otherwise than they were drawn, inputs exact, in the medium regime at 12 points.

    Every one-Ka assay, sequential and separate additions:

    - 3 % stated where the additions carry none, on one titration with
      constant noise of 0.2 % and on three separate titrations with 0.5 %;
    - 1 % stated where they carry 3 %, on one titration with 0.2 %;
    - 3 % drawn once and shared by three replicates that are repeated reads of
      one titration, with 0.5 %, stated as three separate titrations.

    Each understated and each shared case is the measurement of a case of
    :func:`addition_grid` stated otherwise: the two share their
    :attr:`~Scenario.data_id`, so what the rows show is the statement alone.
    """
    grid = []
    for assay in _ADDITION_ASSAYS:
        for sequential in (True, False):
            common = dict(assay=assay, regime=10.0, n_points=12, sequential=sequential)
            grid.append(Scenario(noise=0.002, stated_additions=3.0, **common))
            grid.append(Scenario(noise=0.005, replicates=3, stated_additions=3.0, **common))
            grid.append(Scenario(noise=0.002, additions=3.0, stated_additions=1.0, **common))
            grid.append(
                Scenario(noise=0.005, replicates=3, additions=3.0, repeated_reads=True, stated_additions=3.0, **common)
            )
    return grid


def addition_aware_grid() -> list[Scenario]:
    """Inputs stated and entered as wrongly as stated, and every addition in error, stated as it was drawn.

    Every one-Ka assay, sequential and separate additions of 3 %, 12 points:
    one titration with constant noise of 0.2 % in the medium and strong
    regimes, and three separate titrations with 0.5 % in the medium regime;
    additions of 1 % on one titration in the medium regime beside them. The
    additions move the curve much as an input does, so these are the cases in
    which the fit may put addition errors into the inputs.
    """
    grid = []
    for assay in _ADDITION_ASSAYS:
        for sequential in (True, False):
            common = dict(assay=assay, n_points=12, specs=stated_specs(assay))
            for regime in (10.0, 1000.0):
                grid.append(_additions(3.0, sequential, regime=regime, noise=0.002, **common))
            grid.append(_additions(3.0, sequential, regime=10.0, noise=0.005, replicates=3, **common))
            grid.append(_additions(1.0, sequential, regime=10.0, noise=0.002, **common))
    return grid


def addition_replicate_grid() -> list[Scenario]:
    """Replicates fitted replicate by replicate whose every addition is in error, stated as it was drawn, inputs exact.

    Every one-Ka assay, three and five replicates of 12 points with constant
    noise of 0.5 %, additions of 3 %, in the medium and strong regimes:
    separate titrations with sequential and with separate additions, each
    replicate its own errors; and in the medium regime three repeated reads of
    one titration sharing its sequential additions. Every replicate is
    measured alike, so a replicate the test leaves out is a false exclusion.
    """
    grid = []
    for assay in _ADDITION_ASSAYS:
        for regime in (10.0, 1000.0):
            for m in (3, 5):
                for sequential in (True, False):
                    grid.append(
                        _additions(3.0, sequential, assay=assay, regime=regime, n_points=12, noise=0.005, replicates=m)
                    )
        grid.append(
            Scenario(
                assay=assay,
                regime=10.0,
                n_points=12,
                noise=0.005,
                replicates=3,
                additions=3.0,
                repeated_reads=True,
                stated_additions=3.0,
                stated_repeated_reads=True,
            )
        )
    return grid


def addition_joint_grid() -> list[Scenario]:
    """Both two-step models, one titration of 12 points with sequential additions of 3 %, stated, inputs exact.

    Constant noise of 0.2 %, the first step at ``K1·h0`` of 1, 10 and 1000
    and the second constant a tenth and a hundredth of the first: the joint
    region of the pair, widened by the additions as the two intervals are.
    """
    return [
        _additions(3.0, True, assay=assay, regime=regime, k_ratio=k_ratio, n_points=12, noise=0.002)
        for assay in TWO_KA
        for regime in (1.0, 10.0, 1000.0)
        for k_ratio in (10.0, 100.0)
    ]


#: True signal offsets of :func:`offset_floor_grid`, as fractions of the
#: offset-free signal's range: none, and the small negative baseline a blank or
#: reference subtraction leaves.
OFFSETS = (0.0, -0.03)


def offset_floor_grid() -> list[Scenario]:
    """Every assay across the three regimes and both noise sizes, its offset at zero or below, fitted twice.

    Once with the default bounds, which leave the offset free, and once with a
    floor of zero under it. The two share their :attr:`~Scenario.data_id`, so
    what the rows show is the floor alone. Where the dye's total is held fixed
    (IDA, DBA host-to-dye) its mass balance folds the free dye's signal into
    the baseline, so there the free dye is dark and the true offset is the
    baseline the floor acts on.
    """
    return [
        Scenario(
            assay=assay,
            regime=regime,
            n_points=12,
            noise=noise,
            offset=offset,
            offset_floor=floor,
            dark_free_dye=assay in ('IDA', 'DBA_HtoD'),
        )
        for assay in ASSAYS
        for regime in (0.1, 10.0, 1000.0)
        for noise in NOISE
        for offset in OFFSETS
        for floor in (False, True)
    ]


def all_scenarios() -> Iterator[Scenario]:
    """Every scenario of every named grid, for the uniqueness check."""
    for grid in (
        owner_grid,
        two_ka_weak_grid,
        input_aware_grid,
        range_spec_grid,
        lof_null_grid,
        noise_law_grid,
        noise_law_aware_grid,
        runs_null_grid,
        misfit_power_grid,
        robustness_grid,
        robustness_strained_grid,
        reference_grid,
        pooling_grid,
        joint_grid,
        one_step_null_grid,
        before_after_grid,
        dilution_grid,
        dilution_ignored_grid,
        shared_source_grid,
        addition_grid,
        addition_misstated_grid,
        addition_aware_grid,
        addition_replicate_grid,
        addition_joint_grid,
        offset_floor_grid,
    ):
        yield from grid()
    yield from conflict_grid((1.0,))
    yield from conflict_grid((2.0, 3.0, 5.0))
    yield from replicate_grid(shifted=False)
    yield from replicate_grid(shifted=True)
