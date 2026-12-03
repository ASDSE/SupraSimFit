"""The text of the Help window: one section per view of the main window.

Each section says what its view shows and how to read it, and what the settings of its side
panel do. :data:`SECTIONS` lists them in the order the window does; :func:`section_html`
writes one, the Binding model section for the model chosen. The text keeps one convention:
a topic is a ``<p class="topic">`` paragraph and a sub-head a paragraph in bold, which
:class:`gui.dialogs.help_window.HelpWindow` draws in the design's type roles.

Every section with a plot Demo IDA fills (:meth:`gui.fitting_session.FittingSession.load_demo_ida`)
ends on an example that reads the demo's numbers, held in :data:`DEMO` as the app writes
them; ``tests/integration/test_help_demo.py`` works them out again from a demo fit.
"""

from __future__ import annotations

from core.assays.registry import AssayType
from core.data_processing.measurement_set import MIN_POINTS
from core.pipeline.sensitivity import _SOBOL_BLOCKS
from gui.binding import help_html
from gui.dataset import readable_extensions
from gui.uncertainty import HELP_HTML as _INPUT_UNCERTAINTY

#: Demo IDA's numbers as the views write them: its fit, Ka profile, a Sensitivity indices run
#: at Fixed seed 0 and N = 1024, and Simulation as it opens in the demo's session.
DEMO: dict[str, str] = {
    'loaded': '8',
    'off': 'A',
    'used': '7 of 8',
    'aware': '1.59\u202f×\u202f10⁸',
    'aware_interval': '1.15 – 2.08\u202f×\u202f10⁸ M⁻¹',
    'entered': '2.82\u202f×\u202f10⁸',
    'entered_interval': '1.75 – 4.49\u202f×\u202f10⁸ M⁻¹',
    'conflict': 'Inputs conflict',
    'p_moved': 'p = 0.29',
    'p_entered': 'p ≤ 0.001',
    'depth': '44.7',
    'card_aware': '0.0',
    'card_entered': '54.2',
    'seed': '0',
    'n': '1024',
    'spread': '×/÷\u00a01.19',
    'decades': '1 SD · 0.077 decades',
    'centre': '2.82\u202f×\u202f10⁸ M⁻¹',
    'shares': 'Guest (titrant) 0.45, K<sub>a</sub>,dye 0.30, [Host]<sub>0</sub> 0.22, [Dye]<sub>0</sub> 0.036',
    'top': 'Guest (titrant)',
    'exact': '0.0573',
    'sim_x': 'Guest 3.00 µM',
    'sim_hg': '2.60',
    'sim_hd': '1.68',
    'sim_g': '0.400',
}

_MEASUREMENTS = """
<p class="topic">Files</p>
<p>The files of one experiment, each as one or more replicates on one concentration grid:
<i>Add files…</i> adds another titration of the same experiment, &times; removes a file. The
format is read from the file; SupraSimFit reads {formats}. A titration needs at least
{min_points} points, a concentration of zero or more at each, and every replicate a signal at
every concentration; data that break one of these are refused with the file, the replicate
and the point named. Another experiment belongs in a session of its own: <i>Load data into a
new session…</i></p>

<p class="topic">Titration</p>
<p>The plot shows the raw signal of every replicate against the titrant concentration, as
loaded.</p>
<ul>
<li>Dots: the replicates the fit will use, named A, B, &hellip; in the Files table.</li>
<li>Crosses: replicates switched off, by you under <i>Replicates</i> or by <i>Outlier removal</i>.
The legend names them.</li>
<li><i>Display unit</i>, in the plot header, sets the unit of the x axis only; the concentrations
are read in the unit set under <i>Concentrations</i>.</li>
</ul>
<p>Replicates that agree lie on top of each other. One that runs apart from the rest is the one to
check, or to switch off.</p>

<p class="topic">Measurement settings</p>
<p>The side panel, <i>Measurement settings</i>, decides which points and replicates reach the
fit.</p>
<p><b>Concentrations</b></p>
<p><i>Units in the file</i> states the unit the file gives its concentrations in. It is a
statement about the file: changing it reads the same numbers in another unit, so every
concentration changes. A plate export with several channels shows one at a time, chosen under
<i>Channel</i>. Each concentration in the list can be typed over; <i>Load vector…</i> reads a
list of concentrations from a file and <i>Save vector…</i> writes this one.</p>
<p><b>Replicates</b></p>
<p>One chip per replicate: a replicate switched off is left out of the fit and drawn as
crosses, but never deleted. <i>Reset all</i> switches every replicate back on.</p>
<p><b>Outlier removal</b></p>
<p>Switches off any replicate that lies unusually far from the others. At each concentration
it takes the median of the replicates in use and their median absolute deviation (MAD), and
gives each replicate the modified z-score
<i>z</i> = 0.6745 &middot; |signal &minus; median| / MAD; the factor 0.6745 puts <i>z</i> on
the scale of a standard deviation of normal noise. A replicate whose largest <i>z</i> at any
concentration is above the <i>Z-score threshold</i> is switched off, and the line under the
fields names the point and the <i>z</i> that put it out. Median and MAD are robust: one bad
replicate does not hide another.</p>
<ul>
<li><i>Z-score threshold</i>: 3.5, as the field opens, removes only clearly inconsistent
replicates; 2 to 2.5 also removes ones only slightly off, for very clean data; 5 or more
removes almost nothing.</li>
<li><i>Min replicates</i>: the fewest replicates in use the removal runs on. With fewer it does
not run and says so, so it never leaves one or two curves to fit.</li>
</ul>
<p><i>Apply</i> works on the replicates in use only, so each Apply can switch off one more:
the worst replicate goes first, and the median and MAD of the rest no longer carry it. A
replicate already off stays off at a new threshold; <i>Reset</i> (or <i>Reset all</i> under
Replicates) switches every one back on before you apply another. Look at which replicates were
switched off before you trust the fit.</p>

<p><b>Example: Demo IDA</b> (Load data &#9656; Open demo data (IDA)) loads {loaded} replicates. <i>Outlier
removal</i>, at the Z-score threshold and Min replicates the panel shows, switches {off} off, so {off} is drawn as crosses and the others as dots; Fit details then counts
{used} replicates used.</p>
"""

_FIT_RESULTS = """
<p>The headline gives each binding constant with its 95&thinsp;% interval: the range of
K<sub>a</sub> the data do not reject. It is <i>Input-aware</i> where you stated an uncertainty
under Input uncertainty &mdash; the fit may then move the inputs inside it, and the interval
covers that &mdash; and <i>Inputs as entered</i> where every input is fixed. The interval chart
draws both readings on one K<sub>a</sub> axis; <i>Split</i> marks an interval whose accepted
K<sub>a</sub> come in separate stretches.</p>

<p class="topic">Titration</p>
<ul>
<li>Dots: the replicates the fit used.</li>
<li>Crosses: replicates the fit did not use &mdash; switched off, or left out by the fit when each
replicate is fitted separately. The legend says which.</li>
<li>Points with bars: the mean &plusmn; SD of the replicates the fit used.</li>
<li>Solid curve: the fit. Where the fit moved the inputs, the curve is drawn at the moved inputs
and the plot header says so.</li>
<li>Dashed curves: other fits shown with the reported one, such as those of an imported results
file.</li>
</ul>
<p>Good: the points scatter on both sides of the curve everywhere. Worrying: a run of points on
one side &mdash; the model misses something the data contain, however high R&sup2; is. How
precisely the data fix K<sub>a</sub> is the interval, not R&sup2;.</p>

<p class="topic">Fit details</p>
<p>The side panel, <i>Fit details</i>, holds everything else the fit reports.</p>
<ul>
<li><i>Fit quality</i>: R&sup2;, RMSE, the replicates used, and the noise the replicates show
&mdash; a constant part in a.u. plus a part proportional to the signal. The fit weights the points
by it only where the replicates show clearly that the noise grows with the signal; otherwise it
counts every point equally, since two or three replicates rarely tell the two kinds of noise
apart. Either way the interval allows for every mix of the two the replicates leave open. The
proportional part is read on the signal as you loaded it: if you subtracted a blank or reference
first, it is read on the shifted signal, not on what the detector saw, and the weights follow
that.</li>
<li><i>Replicates</i>: each replicate&rsquo;s own fit, where each is fitted separately.</li>
<li><i>Diagnostics</i>: whether the curve misses the data by more than their scatter allows, and
whether the inputs together moved further than you stated. A test that could not run gives its
reason.</li>
<li><i>Parameters</i>: every fitted value with its unit. A starred value is fixed by the data only
together with the others starred.</li>
<li><i>Input shifts</i>: where the fit put each input it could move, in &sigma; and in percent of
the entered value. A shift says where the fit put the correction, not which input is wrong:
several inputs move the curve almost alike.</li>
</ul>

<p><b>Example: Demo IDA.</b> The headline reads K<sub>a</sub> guest {aware} M⁻¹, 95&thinsp;%
interval {aware_interval}, <i>Input-aware</i>; <i>Inputs as entered</i> gives {entered}
M⁻¹, {entered_interval}. The callout <i>{conflict}</i> says the inputs
together moved further than you stated. Under Diagnostics the curve fits the data with the inputs
moved ({p_moved}) and misses them at the inputs as entered ({p_entered}).</p>
"""

_KA_CONFIDENCE = """
<p>One profile plot per binding constant: how far K<sub>a</sub> can move before the data reject
the fit.</p>
<ul>
<li>Curves: <i>Input-aware</i> in the accent colour, <i>Inputs as entered</i> in grey, each
estimate a diamond.</li>
<li>Up the plot, <b>Loss of Fit</b>: how much worse the data are explained at that K<sub>a</sub> than by
the best fit on the plot, which stands at 0. It is the likelihood-ratio statistic,
&Delta;(&minus;2&nbsp;ln&nbsp;L), the scale the 95&thinsp;% test is read on. Both curves share this axis, so the lower curve explains the data better, and the gap
between their lowest points shows how much letting the inputs move helps.</li>
<li>Dotted lines (<i>95&thinsp;% cut-off</i> in the legend): the cut-off of each reading, in its colour. Where a curve is at or below its own
line, that reading accepts the K<sub>a</sub>, so each curve meets its line where its interval ends.
With two binding constants a line steps up where the fit at a K<sub>a</sub> holds a signal parameter
on its bound: the test then allows a larger rise.</li>
<li>Shaded bands: each reading&rsquo;s interval, in its colour. Strip under the plot: the K<sub>a</sub> each reading
accepts, one bar per stretch.</li>
<li>Card at the top right: each curve&rsquo;s loss of fit at the K<sub>a</sub> under the pointer,
and whether each reading accepts it; without the pointer, at the reported estimate.</li>
<li>Joint region, with two binding constants: the pairs the data accept together, the best fit
marked and each constant&rsquo;s own interval a faint band. It reaches beyond the bands where the
two constants trade off against each other.</li>
</ul>
<p>Good: a curve that climbs steeply on both sides of its diamond. Worrying: a curve that stays
under its cut-off line to the edge of the plot &mdash; the data do not limit K<sub>a</sub> on that side, and the
reading says <i>not limited below</i> or <i>above</i>. <i>Notes</i>, the side panel, says what
the intervals rest on and what would close an open side.</p>

<p><b>Example: Demo IDA.</b> The <i>Input-aware</i> curve has its diamond at {aware} M⁻¹, at 0, and meets
its cut-off line at the ends of its interval, {aware_interval}. The <i>Inputs as entered</i> curve, diamond at
{entered} M⁻¹, lies {depth} higher at its lowest point: with every input held where it was entered, the data
are explained much less well. Without the pointer the card reads {card_aware} for Input-aware and
{card_entered} for Inputs as entered: at the reported estimate one reading accepts K<sub>a</sub> and the other
rejects it.</p>
"""

_SENSITIVITY = """
<p>Each sample refits your data with the inputs moved by the error sources stated under Input
uncertainty: a &sigma; drawn from a normal distribution, a range evenly between its ends. Every
sample counts the same however well it fits, so the spread shows how far the stated inputs move
K<sub>a</sub>; it is not a confidence interval.</p>

<p class="topic">Sensitivity indices</p>
<ul>
<li>Spread from the stated inputs: one standard deviation of log<sub>10</sub> K<sub>a</sub>, as a
&times;/&divide; factor and in decades, centred on the fit at the inputs as entered.</li>
<li>Histogram: every sample&rsquo;s K<sub>a</sub>, the middle 90&thinsp;% solid; the
<i>Input-aware</i> reading as the accent line and band, <i>Inputs as entered</i> as the dashed
line and bracket.</li>
<li>Share of the variance, by source: S<sub>1</sub> (solid bar) is what a source explains alone,
S<sub>T</sub> (outlined bar) alone and together with the others; the whiskers are their
95&thinsp;% intervals. S<sub>T</sub> close to S<sub>1</sub>: the source acts alone. Near 0,
whisker included: too small to measure at this sample size.</li>
<li>Variance budget, one row per source: <i>Stated</i>, what you entered, in percent;
<i>Elasticity</i>, the percent K<sub>a</sub> moves per percent the source moves;
<i>Variance</i>, what the source explains alone, in decades&sup2;; <i>Spread if exact</i>, what
would be left were the source known exactly. <i>Interactions</i> is what no source explains
alone, <i>All sources</i> the whole variance.</li>
<li>What if one source were known better: the spread before and after reducing one source, read
from the samples already drawn.</li>
<li><i>Plot against each source &rarr;</i>: each sample&rsquo;s K<sub>a</sub> against that
source&rsquo;s draw. A trend marks a source that matters.</li>
</ul>

<p class="topic">Heatmap</p>
<p>Two inputs stepped on a grid, one fit per cell, K<sub>a</sub> coloured from
dark violet (low) to yellow (high) with its colour bar. The diamond marks the inputs as entered;
the card reads the cell under the pointer. An empty cell is one the binding model has no solution
for. Worrying: a sharp edge, where K<sub>a</sub> jumps between neighbouring cells.</p>

<p class="topic">Analysis settings</p>
<p>The side panel, <i>Analysis settings</i>, sets up the next run; the settings that feed a run
lock while it runs.</p>
<p><b>Run</b></p>
<ul>
<li><i>Mode</i>: <i>Sensitivity indices</i> varies every error source together and measures
how much of the spread of K<sub>a</sub> each one is responsible for; <i>Heatmap</i> sweeps two
inputs on a grid.</li>
<li><i>Sample size (N)</i>: how thoroughly the inputs are explored. A run fits N &times; (k + 2)
samples for k sources that vary, plus two refits per input for the elasticities, so every step
up doubles the time; the menu counts the fits. The whiskers of the indices come from
{blocks} separate sample sets and narrow as N grows. Whiskers that stand apart settle which of
two sources matters more; overlapping ones do not settle it, and a larger N may.</li>
<li><i>Fixed seed</i>: the same seed draws the same samples, so a run can be repeated exactly;
off, every run draws afresh.</li>
<li><i>X axis</i> and <i>Y axis</i> of a heatmap: two different inputs, each stated as a
&sigma; or a range under Input uncertainty, never <i>Fixed</i>. An axis stated as a range runs
over its range; one stated as a &sigma; runs &plusmn;1, 2 or 3 &sigma; either side of the
entered value, and must stay above zero there. Every other input keeps its entered value.</li>
<li><i>Grid</i>: the steps per axis, one fit per cell, so the cost grows with the square;
11 &times; 11 is a good start.</li>
</ul>
<p><b>Error sources</b></p>
<p>The sources the run varies, as stated under Input uncertainty, where <i>Edit in Input
uncertainty</i> changes them. A source shared by several inputs is one item: its share is what
re-making that stock, or recalibrating that pipette, would take away.</p>
<p><b>This run</b></p>
<p>What the result on screen was made with: the samples and fits, the sample blocks or the
grid, the median R&sup2; of the samples, how long it took on how many processor cores, the
seed, and whether it was stopped.</p>
<p><b>Display</b></p>
<p><i>K<sub>a</sub> axis</i>: K<sub>a</sub> on a log<sub>10</sub> or a linear axis in the
plots.</p>

<p><b>Example: Demo IDA</b>, <i>Sensitivity indices</i> with <i>Fixed seed</i> on at {seed} and
N = {n}. The spread of K<sub>a</sub> guest from the stated inputs is {spread} ({decades}) around
{centre}, the fit at the inputs as entered. S<sub>1</sub> ranks the sources {shares}. Were the
first, {top}, known exactly, <i>Spread if exact</i> says {exact} decades would be left.</p>
"""

_PLOT_APPEARANCE = """
<p>The titration plot as Fit results draws it, styled by this session&rsquo;s settings in the
side panel, <i>Titration plot</i>. They apply to the titration plot in Measurements and Fit
results, and to a figure saved from it, and every choice redraws the plots at once.
<i>Reset to defaults</i> goes back to the built-in appearance.</p>
<ul>
<li><b>Markers</b>: the size of the replicate and of the mean points, and the replicates&rsquo;
mark.</li>
<li><b>Lines</b>: the width of the fitted curve and of the error bars.</li>
<li><b>Colour</b>: the replicates <i>By replicate</i>, each in its own colour, or all in
<i>Grey</i>; and the colour of the fitted curve. The means and their error bars keep the colour
of the text.</li>
<li><b>Text</b>: the size of the plot text, which applies to every plot of the session &mdash;
the profiles and joint region of Ka confidence, the samples, heatmap and plots against each
source of Sensitivity, the titration and species of Simulation &mdash; and to the figures saved
from them.</li>
<li><b>New sessions</b>: <i>Use for new sessions</i> stores this appearance, and every new
session starts from it; Settings can go back to the built-in one.</li>
</ul>
"""

_SIMULATION = """
<p>The titration a binding model predicts, with the equations the fit uses. Simulation keeps a
copy of the binding model of its own: it opens on the model and conditions this session states
in Binding model, and nothing you change here changes what the fit uses. <i>Use this
session&rsquo;s model</i> takes them again.</p>
<ul>
<li><b>Titration</b>: the model as a continuous curve, the simulated replicates as dots at the
measurement points, this session&rsquo;s data as rings where they are laid over it.</li>
<li><b>Species</b>: the concentration of each species on the same x axis, one colour per binding
partner &mdash; solid for a complex, dashed for a free species. The row above it reads each
species at the concentration under the pointer.</li>
</ul>
<p class="topic">Noise</p>
<p>Each simulated point gets random noise with
&sigma; = &radic;(floor&sup2; + (proportional &times; signal)&sup2;) &mdash; a constant part in
a.u. and a part that grows with the signal, the law the fit reads off measured replicates.
<i>Read from session data</i> takes both parts from this session&rsquo;s replicates
in use, two or more. Without noise, one noise-free replicate is simulated.</p>
<p class="topic">Fixed totals</p>
<p>The fixed totals stay constant until you choose <i>Are diluted</i>: each addition then
dilutes every total the titrant stock does not hold by the titrant concentration over the
stock, as the fit does with the same stock.</p>
<p class="topic">Simulation settings</p>
<p>The side panel, <i>Simulation settings</i>, holds the model and what it is simulated at;
every change redraws the plots, and a value it cannot take is said at its top. Each
slider&rsquo;s end values can be typed over, and the &#8943; menu saves, loads and resets the
settings.</p>
<ul>
<li><b>Model</b>: the category and model, as in the Binding model view, and <i>Use this
session&rsquo;s model</i>.</li>
<li><b>Binding constants</b>: on log sliders, in M<sup>&minus;1</sup>.</li>
<li><b>Fixed totals</b>: each total in the cuvette with its unit, and whether the totals stay
constant or are diluted by the titrant stock.</li>
<li><b>Concentrations</b>: the titrant concentrations measured at, in even steps or as a list
of your own. <i>Overlay this session&rsquo;s data</i> draws its replicates in use over the
simulation and simulates at their concentrations.</li>
<li><b>Noise</b>: the floor and the proportional part, the number of replicates, the seed and
<i>New draw</i>.</li>
<li><b>Signal</b>: the signal coefficients of the model.</li>
</ul>
<p><i>Fit the data</i> fits the data as shown with the model simulated: in this session while it
holds no data, else in a new session, so measured data are never replaced. The values you
simulated with are not passed to the fit, so it searches as it does on measured data.</p>

<p><b>Example: Demo IDA.</b> In the demo&rsquo;s session Simulation opens on IDA at its conditions
and at Demo IDA&rsquo;s <i>Inputs as entered</i> fit, K<sub>a</sub> guest {entered} M⁻¹. The species
row opens at {sim_x}: HG {sim_hg}, HD {sim_hd} and G {sim_g} µM, so most of the guest added is
bound.</p>
"""

#: The sections of the Help window, in the order it lists them: the views of the main window
#: (:data:`gui.fitting_session.NAVIGATION`).
SECTIONS = (
    'Simulation',
    'Measurements',
    'Binding model',
    'Input uncertainty',
    'Fit results',
    'Ka confidence',
    'Sensitivity',
    'Plot appearance',
)

_STATIC: dict[str, str] = {
    'Measurements': _MEASUREMENTS.format(formats=', '.join(readable_extensions()), min_points=MIN_POINTS, **DEMO),
    'Input uncertainty': _INPUT_UNCERTAINTY,
    'Fit results': _FIT_RESULTS.format(**DEMO),
    'Ka confidence': _KA_CONFIDENCE.format(**DEMO),
    'Sensitivity': _SENSITIVITY.format(blocks=_SOBOL_BLOCKS, **DEMO),
    'Plot appearance': _PLOT_APPEARANCE,
    'Simulation': _SIMULATION.format(**DEMO),
}


def section_html(section: str, assay_type: AssayType) -> str:
    """The text of *section*, a name in :data:`SECTIONS`; Binding model's describes *assay_type*."""
    if section == 'Binding model':
        return help_html(assay_type)
    return _STATIC[section]
