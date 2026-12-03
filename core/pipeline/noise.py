"""The noise law the replicates show, and the point weights a fit reads from it.

Two replicates of one titration differ by two things: the noise of each
measurement, and an affine image ``alpha + beta·signal`` of the whole curve — a
lamp, gain or path-length difference between runs. The second is not noise
about the fitted model. An affine image of any registered forward model is a
member of the same model, because the offset and the signal coefficients absorb
it (``Signal = I0 + I_dye_free·[D_free] + I_dye_bound·[HD]`` maps to
``alpha + beta·Signal`` by moving those three coefficients), so a whole
replicate lying 3 % high says nothing about how precise its points are. The
scatter that carries the noise is therefore the scatter of each replicate about
its OWN line in the mean curve (:func:`replicate_scatter`); the raw per-point
variance of the replicates is not it. The replicated datasets in ``data/`` show
why: their replicates differ by scale factors of 0.97 to 1.03, and a scale
factor alone makes the raw spread grow with the signal.

:func:`noise_law` reads one shape parameter of the two-component law
``var(y) = a² + (b·y)²`` off that scatter — a constant floor plus a part
proportional to the signal, the standard analytical-chemistry model (Rocke and
Lorenzato 1995). It contains constant, proportional and mixed noise exactly, its
share of the two parts is bounded by construction because both variances are
non-negative, and it uses ``y²``, so a point below zero is read like one
above it. The share is estimated by the gamma pseudo-likelihood of the scatter
(Davidian and Carroll 1987, JASA 82:1079) and comes with the range of shares
the scatter is consistent with at 99 %, calibrated for the correlation the
detrending puts between the points (Chandler and Bate 2007, Biometrika 94:167).

Only the SHAPE of the variance reaches the fit, and only where the replicates
show it: the points are weighted when the 99 % range of shares excludes zero,
so the data reject constant noise, and otherwise every weight is exactly one —
the arithmetic of a fit without a noise law, to the last bit. The confidence
interval's threshold is a residual-variance F threshold, which profiles the
noise level out, so the level is reported, as the floor ``a`` in au and the
proportional part ``b`` as a fraction of the signal, and is otherwise used only
to draw the simulated replicates of the lack-of-fit test. What the fit gets is
one vector of point weights, ``NoiseLaw.weights``, read off the curve the
caller passes, which :class:`~core.pipeline.varpro.Projection` whitens its
signal rows and design with; and the range of shares the scatter is consistent
with, ``NoiseLaw.share_set``, over which the interval allows for the share
being an estimate, weighted or not. A single titration cannot show how the
noise varies with the signal, and is fitted with weights of exactly one.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from enum import Enum

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.stats import chi2

#: Replicates needed to read a noise law: a variance needs two values.
MIN_REPLICATES = 2

# Titration points that must show scatter before a law is read off them. The
# scatter gives two numbers, a level and a share, and the third point is the
# one left to judge them by.
_MIN_SCATTER_POINTS = 3

# Titration points a share needs. Detrending on ``[1, ybar]`` leaves each
# replicate ``n - 2`` directions; with one, every point's scatter is the same
# multiple of its expected shape under every share, so the level takes it all
# and the share is undetermined (the likelihood is flat in it). Two directions
# are the fewest that tell the share from the level.
_MIN_LAW_POINTS = 4

# Nodes of the share grid on [0, 1]. The pseudo-likelihood need not be
# unimodal with few replicates, so its maximum is found on a grid before it is
# refined; 101 nodes put them 0.01 apart, the last digit the law is reported
# to, and the bounded refinement closes the rest.
_SHARE_NODES = 101

# Absolute tolerance of the bounded refinement of the share: three digits
# beyond the two the law is reported to, and far below what the scatter of a
# handful of replicates resolves.
_SHARE_XATOL = 1e-5

_SHARE_GRID = np.linspace(0.0, 1.0, _SHARE_NODES)

# Confidence level of the share set. The interval takes the worst case of its
# design effect over this set, the device of Berger and Boos (1994, JASA
# 89:1012) for a nuisance parameter that is only estimated: the set misses the
# true share with probability 0.01, and the interval's level is kept as it is.
# The same set decides whether the points are weighted at all.
_SHARE_SET_LEVEL = 0.99

# A 2 x 2 information matrix whose determinant is below this fraction of the
# product of its diagonal says the scatter carries no information on the share
# apart from the level: every point's variance moves with the share alike.
_SINGULAR = 1e-12


class NoiseBasis(Enum):
    """What a noise law was read from. The values are the tokens in results files."""

    REPLICATES = 'replicates'
    SINGLE_TITRATION = 'single_titration'
    TOO_FEW_POINTS = 'too_few_points'


@dataclass(frozen=True)
class NoiseLaw:
    """The law ``var(y) = floor² + (proportional·y)²`` the replicates show.

    Attributes
    ----------
    basis : NoiseBasis
        What the law was read from. Only ``REPLICATES`` carries an estimate;
        the other two state why the noise is taken as constant instead.
    share : float
        The share of the variance, at the rms signal, that grows with the
        signal squared: ``0`` constant noise, ``1`` proportional noise.
    floor : float
        ``a``, in au: the standard deviation of the constant part of one
        replicate's noise.
    proportional : float
        ``b``: the standard deviation of the proportional part, as a fraction
        of the signal.
    reference : float
        The rms of the signal the law was read at, in au. It is where the
        law's variance is ``floor² + (proportional·reference)²`` and the
        weight is 1.
    n_replicates : int
        How many replicates the law was read from.
    u_floor : float
        The smallest ``u = signal²/reference²`` of the signal the law was read
        at, among the titration points that scatter. A point below it takes
        the weight of a point at it: the law is not extrapolated beneath the
        signals that showed it.
    share_set : tuple[float, float]
        The shares the scatter is consistent with at 99 %, ``(low, high)``,
        always containing *share* (:func:`noise_law`). ``(0.0, 0.0)`` where no
        law was read.
    """

    basis: NoiseBasis
    share: float = 0.0
    floor: float = 0.0
    proportional: float = 0.0
    reference: float = 0.0
    n_replicates: int = 1
    u_floor: float = 0.0
    share_set: tuple[float, float] = (0.0, 0.0)

    @property
    def estimated(self) -> bool:
        """Whether the replicates showed the law, rather than the noise being taken as constant."""
        return self.basis is NoiseBasis.REPLICATES

    @property
    def weighted(self) -> bool:
        """Whether the law weights the points: the replicates reject constant noise, the share set excluding zero."""
        return self.estimated and self.share_set[0] > 0.0

    @property
    def level(self) -> float:
        """The variance of one replicate's noise at the rms signal, ``floor² + (proportional·reference)²``, in au².

        A point of weight ``w`` has the variance ``level / w``.
        """
        return self.floor**2 + (self.proportional * self.reference) ** 2

    def relative_variance(self, signal: np.ndarray, share: float | None = None) -> np.ndarray:
        """The law's variance at *signal* over its variance at the rms signal, ``(1 - s) + s·max(u, u_floor)``.

        ``u = signal²/reference²`` and ``s`` is *share*, the law's own share
        when omitted; a point's variance is ``level`` times this. Another
        share is the variance the same scatter states under that share, which
        is how the interval reads the law over its :attr:`share_set`.

        Where no law was read, and where ``s`` is exactly zero, this is
        ``np.ones`` — exactly.

        Parameters
        ----------
        signal : np.ndarray
            The signal at each titration point, in au.
        share : float or None
            The share to read the variance at; the law's own when omitted.
        """
        signal = np.asarray(signal, dtype=float)
        s = self.share if share is None else share
        if not self.estimated or s == 0.0:
            return np.ones(signal.shape)
        return (1.0 - s) + s * np.maximum(signal**2 / self.reference**2, self.u_floor)

    def weights(self, signal: np.ndarray) -> np.ndarray:
        """Weight of every titration point: ``1 / relative_variance(signal)`` where the law is :attr:`weighted`, else one.

        The weights are the inverse of the law's variance, scaled to 1 at the
        rms signal, so a point the replicates show to be twice as precise
        counts four times. The caller passes the curve the weights are read
        off: the fitted curve of a first, unweighted fit, the curve the law
        was read at — two-stage generalised least squares with a variance that
        depends on the mean (Carroll and Ruppert 1988, *Transformation and
        Weighting in Regression*, ch. 2-3). The curve, and not the means,
        because a mean that its own noise pushed near zero would otherwise get
        a weight set by that same noise. The weights are then fixed: the
        conditional fit, the input-aware fit, every profile point and every
        sensitivity sample see the same ones.

        The points are weighted only where the replicates reject constant
        noise at 99 % (:attr:`weighted`). Everywhere else — no law read, or a
        share set reaching zero — this is ``np.ones``, exactly, so that
        whitening by its square root multiplies by 1.0 and the fit is the
        unweighted fit to the last bit. A share the scatter cannot tell from
        zero would otherwise weight the points by noise: two or three
        replicates of constant noise put the estimate anywhere in ``[0, 1]``,
        and a share near one on a titration whose signal falls to a small
        fraction of its top gives weight ratios of 1e4 and more.

        Size: below a share of one every weight is under ``1 / (1 - share)``;
        at one, ``max(w)/min(w) <= max(u) / u_floor``, the range of the curve
        the law was read at over the points that scatter.

        Parameters
        ----------
        signal : np.ndarray
            The curve to read the weights off at each titration point, in au.
        """
        return 1.0 / self.relative_variance(signal, self.share if self.weighted else 0.0)

    def describe(self) -> str:
        """The law in one plain sentence, for the summary, the report and the CSV.

        The law is reported to two digits: what the scatter of a handful of
        replicates shows, and no more. Where it weights the points the
        sentence says that its proportional part is read on the signal as
        entered: proportional noise follows the signal the detector saw, and a
        blank subtracted before the data were loaded moves the signal the law
        reads by a constant the replicates cannot tell from the floor.
        """
        if self.basis is NoiseBasis.SINGLE_TITRATION:
            return 'taken as constant — one titration cannot show how the noise varies with the signal.'
        if self.basis is NoiseBasis.TOO_FEW_POINTS:
            return 'taken as constant — the replicates scatter at too few titration points to show how it varies.'
        scatter = f'(scatter of {self.n_replicates} replicates about the curve)'
        if self.share == 0.0:
            law = f'constant, about {_two_digits(self.floor)} a.u. {scatter}'
        elif self.share == 1.0:
            law = f'proportional to the signal, about {100.0 * self.proportional:.1f} % of it {scatter}'
        else:
            law = f'about {100.0 * self.proportional:.1f} % of the signal plus {_two_digits(self.floor)} a.u. {scatter}'
        if self.weighted:
            return (
                f'{law}; the points are weighted by it, its proportional part read on the signal as entered — '
                'with a blank or reference subtracted beforehand, on the shifted signal.'
            )
        low, high = self.share_set
        return (
            f'{law}; the points are weighted equally, since the replicates do not tell it from constant noise '
            f'(share {low:.2g} to {high:.2g}).'
        )

    def to_dict(self) -> dict:
        """Every field, as written to a results file: the basis token and finite numbers."""
        return {**asdict(self), 'basis': self.basis.value, 'share_set': list(self.share_set)}

    @classmethod
    def from_dict(cls, d: dict) -> 'NoiseLaw':
        """The law a results file holds.

        A file without ``u_floor`` holds no floor on ``u``, and one without
        ``share_set`` holds the share alone, ``(share, share)``.
        """
        share_set = d.get('share_set', (d.get('share', 0.0),) * 2)
        return cls(**{**d, 'basis': NoiseBasis(d['basis']), 'share_set': (float(share_set[0]), float(share_set[1]))})


def _two_digits(value: float) -> str:
    """*value* to two significant digits, written out in full rather than as a power of ten."""
    return np.format_float_positional(float(f'{value:.2g}'), trim='-')


def replicate_scatter(signals: np.ndarray, weights: np.ndarray | None = None) -> tuple[np.ndarray, np.ndarray]:
    """Scatter of every replicate about its own affine image of the mean curve.

    Each replicate is regressed on the columns ``[1, ybar]`` — one intercept
    and one scale in the mean signal, the affine freedom every registered model
    already has — with the points weighted by *weights*, and what is left is the
    noise. The columns are the same for all replicates, and :func:`_scatter`
    projects every replicate off them at once. The lack-of-fit test, observed
    and simulated, reads the scatter there.

    The returned residuals are whitened, ``sqrt(w)·(y - alpha - beta·ybar)``,
    and the leverage ``h_i`` is how much of the fitted line one point carries:
    ``sum_r e_ri² / (1 - h_i)`` estimates ``(m - 1)`` times the whitened
    variance at that point, the leverage correction undoing what the line
    removed and the missing replicate being the one the mean costs.

    Parameters
    ----------
    signals : np.ndarray
        The replicates, shape ``(m, n)`` with ``m >= 2`` and ``n >= 3``.
    weights : np.ndarray or None
        Weight of each titration point; equal weights when omitted.

    Returns
    -------
    tuple[np.ndarray, np.ndarray]
        The whitened residuals, shape ``(m, n)``, and the leverages, shape ``(n,)``.

    Raises
    ------
    ValueError
        With fewer than two replicates, fewer than three points, a mean signal
        that does not vary (the two columns are then the same direction), or
        weights of the wrong shape.
    """
    y = np.asarray(signals, dtype=float)
    if y.ndim != 2 or y.shape[0] < MIN_REPLICATES:
        raise ValueError(
            f'The replicate scatter needs {MIN_REPLICATES} or more replicates; the signals have shape {y.shape}.'
        )
    m, n = y.shape
    if n < _MIN_SCATTER_POINTS:
        raise ValueError(
            f'The replicate scatter needs {_MIN_SCATTER_POINTS} or more titration points; the signals have {n}.'
        )
    mean = y.mean(axis=0)
    if np.ptp(mean) == 0.0:
        raise ValueError('The mean signal is the same at every titration point, so there is no curve to scatter about.')
    w = np.ones(n) if weights is None else np.asarray(weights, dtype=float)
    if w.shape != (n,):
        raise ValueError(f'The weights must hold one value per titration point ({n}); they have shape {w.shape}.')
    residuals, leverage = _scatter(y, w[np.newaxis])
    return residuals[0], leverage[0]


def noise_law(signals: np.ndarray | None, curve: np.ndarray | None = None) -> NoiseLaw:
    """The noise law the replicates show, or why they cannot show one.

    The law is read at *curve*, the signal at each titration point:
    ``u_i = curve_i² / mean(curve²)``, and a candidate share ``lam`` states
    the relative variance ``g_i(lam) = (1 - lam) + lam·max(u_i, u_floor)``,
    which is 1 at the rms signal. The fit passes the fitted curve of a first,
    unweighted fit: the variance function is read at the predicted means
    rather than at the sample means, whose own noise biases an estimate made
    from few replicates (Davidian and Carroll 1987, JASA 82:1079, sec. 3;
    Carroll and Ruppert 1988, ch. 3). Without a curve the law is read at the
    mean of the replicates.

    **Scatter.** Each replicate's deviation from the mean is detrended on the
    columns ``[1, ybar]`` at equal weights — a fixed projection ``P = I - H``,
    since under normal noise the deviations are independent of the mean — and
    ``s_i = sum_r e_ri²`` is what is left at point ``i``. Under the share
    ``lam`` it is ``c·d_i(lam)`` times a chi-square on ``m - 1`` degrees of
    freedom, exactly, with ``d_i(lam) = sum_j P_ij² g_j(lam)`` and ``c`` the
    level. The detrending is held at equal weights because a detrending
    weighted by ``1/g(lam)`` passes through any point that ``lam`` gives most
    of the weight, whose scatter then stays put while its variance shrinks.

    **Estimate.** With ``S`` the ``N`` points that scatter — those where the
    replicates differ at all and whose scatter stands above the rounding error
    of the projection — the gamma pseudo-likelihood with the level profiled
    out, ``c(lam) = sum_S (s_i / d_i(lam)) / (N (m - 1))``, is

    ``l(lam) = -(m - 1)/2 · [sum_S log d_i(lam) + N log c(lam)]``

    and the share is its maximum on ``[0, 1]``: the pseudo-likelihood of
    Davidian and Carroll, which uses the scatter itself rather than its log
    and is far less variable than a regression of ``log s_i`` (log chi-square
    on one or two degrees of freedom is heavily skewed). The maximum is taken
    on ``linspace(0, 1, 101)`` and refined by bounded Brent between the best
    node's neighbours, kept only if higher; a refinement within its tolerance
    of 0 is 0 and within it of 1 is 1. The level is ``c`` at the share, and
    ``floor = sqrt(c(1 - lam))``, ``proportional = sqrt(c·lam)/reference``.

    **Share set.** The likelihood treats the ``s_i`` as independent, which
    they are not: the detrending mixes the points, ``cov(s_i, s_j) =
    2(m - 1) c² V_ij²`` with ``V = P diag(g) P'``. Its ratio statistic
    ``W(lam) = 2 (l(lam_hat) - l(lam))`` is then ``mu·chi2_1`` rather than
    ``chi2_1``, with ``mu = (H⁻¹ J H⁻¹)_λλ / (H⁻¹)_λλ`` the ratio of the
    sandwich variance of the share to its naive variance, ``H`` the
    information the likelihood assumes and ``J`` the variance of its score —
    the composite-likelihood adjustment of Chandler and Bate (2007, Biometrika
    94:167) for a scalar parameter with the level profiled out. Both are known
    in closed form here: with ``a_i = (d log d_i / d lam, 1)``, ``H = sum_S
    a_i a_i'`` and ``J = sum_S,S rho_ij² a_i a_j'``, ``rho_ij = V_ij /
    sqrt(d_i d_j)``, evaluated at the estimate. The set is the hull of the
    grid shares with ``W(lam) / mu <= chi2_1(0.99)``, together with the
    estimate. At the ends of ``[0, 1]`` the regular chi-square quantile is
    conservative (Self and Liang 1987): a constant law is rejected at most 1 %
    of the time and about 0.5 % of the time.

    ``u_floor`` is the smallest ``u_i`` among the points that scatter, and
    every ``u_i`` below it is read as ``u_floor``: a point that judges
    nothing, such as a blank-subtracted point that is zero in every replicate,
    is given the variance of the smallest signal the law was read on. A share
    that makes the variance of a point that scatters zero — a share of 1 where
    the curve is zero at such a point — is outside ``[0, 1]`` for the
    estimate and the set. Nothing here draws a random number.

    No degrees of freedom are charged for the share. It comes from the scatter
    of the replicates about their own line, which under normal noise is
    independent of the mean the fit sees.

    Parameters
    ----------
    signals : np.ndarray or None
        The replicates, shape ``(m, n)``; ``None`` or one row for a single
        titration.
    curve : np.ndarray or None
        The signal to read the law at, shape ``(n,)``; the mean of the
        replicates when omitted.

    Returns
    -------
    NoiseLaw
        Basis ``REPLICATES`` with the estimate; ``SINGLE_TITRATION`` where
        there is one signal, and ``TOO_FEW_POINTS`` where two or more
        replicates cover fewer than four titration points, which leave the
        share undetermined, or scatter at fewer than three. The last two
        give weights of one, and say so in :meth:`NoiseLaw.describe`.

    Raises
    ------
    ValueError
        When *curve* is not one value per titration point.
    """
    if signals is None:
        return NoiseLaw(NoiseBasis.SINGLE_TITRATION)
    y = np.atleast_2d(np.asarray(signals, dtype=float))
    m, n = y.shape
    if m < MIN_REPLICATES:
        return NoiseLaw(NoiseBasis.SINGLE_TITRATION)
    too_few = NoiseLaw(NoiseBasis.TOO_FEW_POINTS, n_replicates=m)
    if n < _MIN_LAW_POINTS:
        return too_few
    mean = y.mean(axis=0)
    if np.ptp(mean) == 0.0:
        return too_few
    signal = mean if curve is None else np.asarray(curve, dtype=float)
    if signal.shape != (n,):
        raise ValueError(f'The curve must hold one value per titration point ({n}); it has shape {signal.shape}.')
    scatters = _scattering_points(y)
    reference = float(np.sqrt(np.mean(signal**2)))
    if scatters.sum() < _MIN_SCATTER_POINTS or not reference > 0.0:
        return too_few
    u = signal**2 / reference**2
    u_floor = float(u[scatters].min())
    relative = np.maximum(u, u_floor)
    criterion = _Criterion(y, relative, scatters)
    values = criterion.values(_SHARE_GRID)
    best = int(values.argmin())
    if not np.isfinite(values[best]):
        return too_few
    share = _refine(criterion, values, best)
    level = criterion.level(share)
    ratio = (m - 1) * (values - criterion.values(np.array([share]))[0]) / criterion.adjustment(share)
    accepted = _SHARE_GRID[ratio <= chi2.ppf(_SHARE_SET_LEVEL, 1)]
    return NoiseLaw(
        NoiseBasis.REPLICATES,
        share=share,
        floor=float(np.sqrt(level * (1.0 - share))),
        proportional=float(np.sqrt(level * share) / reference),
        reference=reference,
        n_replicates=m,
        u_floor=u_floor,
        share_set=(float(min(accepted.min(), share)), float(max(accepted.max(), share))),
    )


def read_shares(signals: np.ndarray, relative: np.ndarray, scatters: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """The share :func:`noise_law` reads off each of a stack of replicate sets, and whether it weights the points.

    The estimator on its grid, without the refinement, at *relative* and on
    the points *scatters* held as given, so every set is judged on the same
    ``u`` and points; the rule of :attr:`NoiseLaw.weighted` on the 99 % set
    of each. The lack-of-fit bootstrap reads every drawn set of replicates
    this way.

    Parameters
    ----------
    signals : np.ndarray
        A stack of replicate sets, shape ``(..., m, n)``.
    relative : np.ndarray
        ``max(u, u_floor)`` at every titration point, shape ``(n,)``.
    scatters : np.ndarray
        The points the likelihood sums over (:func:`_scattering_points` of the data).

    Returns
    -------
    tuple[np.ndarray, np.ndarray]
        The grid share of each set and whether its 99 % set excludes zero,
        shape ``(...)`` each.
    """
    y = np.asarray(signals, dtype=float)
    criterion = _Criterion(y, relative, scatters)
    values = criterion.values(_SHARE_GRID)
    best = values.argmin(axis=-1)
    share = _SHARE_GRID[best]
    lowest = np.take_along_axis(values, best[..., np.newaxis], axis=-1)[..., 0]
    ratio = (y.shape[-2] - 1) * (values[..., 0] - lowest) / criterion.adjustment(share)
    return share, ratio > chi2.ppf(_SHARE_SET_LEVEL, 1)


class _Criterion:
    """The pseudo-likelihood of :func:`noise_law` on one replicate set or a stack of them.

    Holds the equal-weight scatter ``s`` and the detrending ``P`` of every set,
    and ``d(lam) = k + lam (q - k)`` through ``k = P²·1`` and ``q = P²·relative``,
    which is linear in the share.
    """

    def __init__(self, signals: np.ndarray, relative: np.ndarray, scatters: np.ndarray):
        mean = signals.mean(axis=-2)
        n = mean.shape[-1]
        centred = mean - mean.mean(axis=-1, keepdims=True)
        self.detrend = (
            np.eye(n)
            - 1.0 / n
            - centred[..., :, np.newaxis] * centred[..., np.newaxis, :] / np.sum(centred**2, axis=-1)[..., None, None]
        )
        residuals = (signals - mean[..., np.newaxis, :]) @ self.detrend
        self.scatter = np.sum(residuals**2, axis=-2)
        kept = self.detrend**2
        self.k = kept.sum(axis=-1)
        self.q = kept @ relative
        self.relative = relative
        self.scatters = scatters
        self.m = signals.shape[-2]
        # A share of one makes the variance of a point that scatters zero
        # where the curve is zero there.
        self.open_one = bool(np.any(relative[scatters] == 0.0))

    def _d(self, shares: np.ndarray) -> np.ndarray:
        """``d_i`` at every share, shape ``(..., len(shares), n)``."""
        return self.k[..., np.newaxis, :] + shares[:, np.newaxis] * (self.q - self.k)[..., np.newaxis, :]

    def values(self, shares: np.ndarray) -> np.ndarray:
        """``A = sum_S log d_i + N log sum_S s_i / d_i``, ``-2 l / (m - 1)`` up to a constant; infinite where undefined."""
        d = self._d(shares)[..., self.scatters]
        s = self.scatter[..., np.newaxis, self.scatters]
        with np.errstate(divide='ignore', invalid='ignore'):
            a = np.sum(np.log(d), axis=-1) + int(self.scatters.sum()) * np.log(np.sum(s / d, axis=-1))
        if self.open_one:
            a = np.where(shares == 1.0, np.inf, a)
        return np.where(np.isfinite(a), a, np.inf)

    def level(self, share: float) -> float:
        """The level ``c`` the likelihood profiles out at *share*."""
        d = self._d(np.array([share]))[0, self.scatters]
        return float(np.sum(self.scatter[self.scatters] / d) / (self.scatters.sum() * (self.m - 1)))

    def adjustment(self, share: np.ndarray | float) -> np.ndarray | float:
        """``mu`` of :func:`noise_law` at *share*, one per set; 1 where the scatter carries nothing on the share.

        *share* is one value per set of the stack, shape ``(...)``.
        """
        share = np.asarray(share, dtype=float)
        s = share[..., np.newaxis]
        d = self.k + s * (self.q - self.k)
        g = (1.0 - s) + s * self.relative
        v = np.einsum('...ik,...k,...jk->...ij', self.detrend, g, self.detrend)
        on = self.scatters
        d, v = d[..., on], v[..., on, :][..., on]
        rho = v**2 / (d[..., :, np.newaxis] * d[..., np.newaxis, :])
        slope = (self.q - self.k)[..., on] / d
        h00, h01, h11 = np.sum(slope**2, axis=-1), np.sum(slope, axis=-1), float(on.sum())
        j00 = np.einsum('...i,...ij,...j->...', slope, rho, slope)
        j01 = np.einsum('...i,...ij->...', slope, rho)
        j11 = np.sum(rho, axis=(-2, -1))
        det = h00 * h11 - h01**2
        # (H⁻¹ J H⁻¹)_00 / (H⁻¹)_00 with H⁻¹ = [[h11, -h01], [-h01, h00]] / det.
        with np.errstate(divide='ignore', invalid='ignore'):
            mu = (h11**2 * j00 - 2.0 * h11 * h01 * j01 + h01**2 * j11) / (h11 * det)
        mu = np.where((det > _SINGULAR * h00 * h11) & np.isfinite(mu) & (mu > 0.0), mu, 1.0)
        return float(mu) if mu.ndim == 0 else mu


def _refine(criterion: _Criterion, values: np.ndarray, best: int) -> float:
    """The grid share *best* refined by bounded Brent between its neighbours, snapped to an end within tolerance."""

    def objective(share: float) -> float:
        return float(criterion.values(np.array([share]))[0])

    refined = minimize_scalar(
        objective,
        bounds=(_SHARE_GRID[max(best - 1, 0)], _SHARE_GRID[min(best + 1, _SHARE_NODES - 1)]),
        method='bounded',
        options={'xatol': _SHARE_XATOL},
    )
    share = float(refined.x) if refined.fun < values[best] else float(_SHARE_GRID[best])
    # Bounded Brent never evaluates an end of its bracket, so a maximum at 0
    # or 1 comes back a tolerance short of it. Within that tolerance the share
    # is the end: exactly 0, or exactly 1 where the likelihood is defined there.
    if share < _SHARE_XATOL:
        return 0.0
    if share > 1.0 - _SHARE_XATOL and np.isfinite(values[-1]):
        return 1.0
    return share


def _scattering_points(signals: np.ndarray) -> np.ndarray:
    """Which titration points the replicates scatter at, the points a noise law is read on.

    A point scatters where the replicates differ at all and their scatter
    about their own lines, at equal weights, stands above the rounding error of
    the projection that produced it. Replicates that agree to the last bit leave
    that rounding error, not zero: the residuals are accurate to about eps
    times the norm of the data, so a scatter below that square says the point
    did not scatter — the eps·norm rule a matrix rank is decided by. A point the
    line reproduces exactly (leverage 1) leaves no finite ratio and judges
    nothing either.

    Parameters
    ----------
    signals : np.ndarray
        The replicates, shape ``(m, n)``.

    Returns
    -------
    np.ndarray
        One boolean per titration point.
    """
    y = np.asarray(signals, dtype=float)
    residuals, leverage = _scatter(y, np.ones((1, y.shape[-1])))
    with np.errstate(divide='ignore', invalid='ignore'):
        t = np.sum(residuals[0] ** 2, axis=-2) / (1.0 - leverage[0])
    rounding = (np.finfo(float).eps * float(np.linalg.norm(y))) ** 2
    return (np.ptp(y, axis=0) > 0.0) & np.isfinite(t) & (t > rounding)


def _scatter(signals: np.ndarray, weights: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """The scatter of :func:`replicate_scatter`, for a stack of replicate sets and several weight vectors at once.

    The columns ``[1, ybar]`` whitened by ``sqrt(w)`` are made orthonormal by
    centring ``ybar`` on its weighted mean, and each replicate's deviation from
    the mean curve is projected off them. The deviation, and not the
    replicate, because the mean curve lies in the span and leaves nothing:
    projecting the deviation does not subtract two numbers the size of the
    signal to leave one the size of the noise.

    Parameters
    ----------
    signals : np.ndarray
        Replicates, shape ``(..., m, n)``.
    weights : np.ndarray
        Weight vectors, shape ``(k, n)``.

    Returns
    -------
    tuple[np.ndarray, np.ndarray]
        The whitened residuals, shape ``(..., k, m, n)``, and the leverages,
        shape ``(..., k, n)``; NaN where a weight is infinite.
    """
    y = np.asarray(signals, dtype=float)
    mean = y.mean(axis=-2)
    deviations = (y - mean[..., np.newaxis, :])[..., np.newaxis, :, :]
    with np.errstate(divide='ignore', invalid='ignore'):
        root = np.sqrt(weights)
        first = root / np.linalg.norm(root, axis=-1, keepdims=True)
        centred = mean[..., np.newaxis, :] - np.sum(
            root**2 * mean[..., np.newaxis, :], axis=-1, keepdims=True
        ) / np.sum(root**2, axis=-1, keepdims=True)
        second = root * centred
        second = second / np.linalg.norm(second, axis=-1, keepdims=True)
        whitened = deviations * root[:, np.newaxis, :]
        residuals = (
            whitened
            - np.sum(whitened * first[:, np.newaxis, :], axis=-1, keepdims=True) * first[:, np.newaxis, :]
            - np.sum(whitened * second[..., np.newaxis, :], axis=-1, keepdims=True) * second[..., np.newaxis, :]
        )
    return residuals, first**2 + second**2
