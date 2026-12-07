# Core property catalogue

What must be true of SupraSimFit outside the GUI: its science, its data handling (readers,
writers, units, results files) and its fail-fast contracts, for every model the software
offers. Stage 1 of the test-suite pass (`STATUS.md`); the requirements behind it are in
`brief.md`. The catalogue states what is right, not how the code does it, and maps no
existing test.

## How to read an entry

Each property has an identifier and these fields:

- **Statement** — precise enough to write a test from without reading the implementation.
- **Holds when** — the conditions under which it holds; *always* where it is unconditional.
- **Source** — the equation, law, statistical definition or documented contract, with file
  and section.
- **Oracle** — how a test knows the right answer: *closed form*, *independent solve*,
  *relation* between the outputs of related inputs, *round trip*, *contract*, or *rate*
  over many simulated datasets.
- **Kind** — *one* computation, or a *rate* over many datasets; a rate names the
  `validation/README.md` check that claims it, or says that none does.
- **Cost** — of checking it once, on the scale below.
- **Claim** — the claim of the paper (`brief.md`, 1–8) it supports, or —.
- **Basis** — every statement is marked **[R: source]** where it is read from a named
  source, **[W#]** where it was derived or checked in Wolfram (inputs in the appendix), and
  **[I]** where it is this stage's inference.

**Cost scale.** C0: pure function, under 1 ms. C1: one equilibrium solve over a titration or
one one-Ka fit with its conditional interval, about 0.1 s [R: scientific-summary §4.1].
C2: 1–10 s — a two-Ka fit with both intervals (1 s + 3–5 s), a one-Ka input-aware fit
(median 6.3 s) [R: scientific-summary §4.1, §7.3]. C3: 10 s to minutes — a two-Ka
input-aware fit (34 s), a joint region of 64 × 64 solves (about 10 s), a Sobol' run of
`N (g + 2)` fits [R: scientific-summary §7.3, validation/README.md `joint-region`;
core/pipeline/sensitivity.py `SensitivityConfig`]. C4: a rate at 100–400 seeds per case,
hours of processor time [R: validation/README.md "Running it"].

**Paths named in Sources.** `SS` is `docs/scientific-summary.md`; `VR` is
`validation/README.md`; a module path is the docstring of that module, class or function
under `core/`.

## Decisions of the owner

Decisions 1–4 were asked in the Stage 1 session, 2026-12-07, one topic at a time; decisions
2 and 3 were revised, and 5–7 taken, on review of the pull request (relayed by the
coordinator).

1. **DBA in the paper** (the open question of `brief.md`): *the 1:1 direct-binding assay in
   both directions and both stepwise models (1:2 HG₂, 2:1 H₂G).* Every claim of the paper
   below is mapped to GDA, IDA, DBA host→dye, DBA dye→host, HG₂ and H₂G. The dye-alone
   calibration supports no claim. `brief.md` now says so.
2. **Claim 7**: *the comparison with the replicate standard deviation on measured cuvette data
   is a finding on one dataset, not a requirement of the software, and is left out.* Claim 7
   in `brief.md` reads "states a total uncertainty budget"; the catalogue supports it through
   the correctness of the budget (section J).
3. **Results files of earlier releases**: *the code stays as it is.* The catalogue states the
   present documented contract for such files — they are read and scored again against the
   loaded data (RF-4).
4. **Claim 8**: *beyond "the simulator is the fitter's own forward model" and "simulated
   noise follows the stated law", it includes predicted precision*: the interval a fit of
   simulated data reports predicts the precision a real experiment of that design reaches
   (SM-6).
5. **Accuracy of a recovered Ka on noise-free data**: 10⁻⁴ of a decade, under the conditions
   of the next section.
6. **Tolerances proposed by this stage**: FT-2's 10⁻³ of the interval's allowed rise is
   accepted; CI-12 keeps only its first statement.
7. **Rates no validation check claims**: SM-6 and NL-5 stay as properties; the checks are
   recorded as ASDSE/SupraSimFit#65 (SM-6) and ASDSE/SupraSimFit#66 (NL-5), to be done after
   the pass.

## Accuracy of a recovered Ka on noise-free data

`brief.md` leaves this tolerance to the catalogue stage and the owner's sign-off. **Owner
decision 5: a binding constant recovered from noise-free data is within 10⁻⁴ of a decade of
the truth, |log₁₀ K̂ − log₁₀ K_true| ≤ 10⁻⁴.**

**Conditions.** (a) K·c lies between 0.01 and 10⁴, with K the recovered constant and c the
concentration the binding regime refers to: the host total h₀ for GDA and IDA, the fixed
dye d₀ for DBA host→dye, the fixed host h₀ for DBA dye→host, and h₀ for both constants of
HG₂ and H₂G (SS §6.2 writes the stepwise regime as K₁h₀ and the one-Ka regime as K_a c;
`validation/scenarios.py` `Scenario.regime` defines c as "the fixed concentration the
titration is run against", which `validation/generate.py` names as "the host, or the fixed
partner of a DBA titration"). (b) No true parameter sits on a bound; a parameter pinned by
equal bounds (I_H of the stepwise models) is not fitted and does not count. (c) The data are
the model's own forward model at the stated inputs.

**Outside the conditions** no point accuracy is claimed; the reported interval holds the
truth (CI-12).

## A. Equilibrium models

`core/models/equilibrium.py` solves every speciation. The models are unit-free; constants
are association constants, `Ka = [complex] / ([A][B])` [R: `core/models/equilibrium.py`
module docstring; CLAUDE.md "Scientific Conventions"].

**EQ-1 · Mass action and mass balance, 1:1.** For H + D ⇌ HD with totals h, d > 0 and K > 0,
the returned species satisfy `h = [H] + [HD]`, `d = [D] + [HD]` and `[HD] = K [H][D]`, each to
a few machine epsilons relative to the total, and `[HD]` equals
`((h + d + 1/K) − √((h + d + 1/K)² − 4hd)) / 2`.
Holds when: both modes (host→dye, dye→host); the mode only decides which free species is
the host. Source: SS §3.1–3.2; `dba_species`. Oracle: closed form [W1], evaluated in high
precision. Kind: one. Cost: C0. Claim: 1–7 (every DBA result rests on it). Basis: [R], [W1].

**EQ-2 · 1:1 symmetry and limits.** `[HD](h, d, K) = [HD](d, h, K)`; for K → 0,
`[HD] = K h d (1 − (h + d) K) + O(K³)`; for K → ∞, `[HD] → min(h, d)`.
Holds when: h, d > 0. Source: W1. Oracle: closed form. Kind: one. Cost: C0. Claim: —.
Basis: [W1].

**EQ-3 · Homogeneity of every speciation.** Multiplying every total by c > 0 and every
constant by 1/c multiplies every species concentration by c. For 1:1 it is exact in the
closed form; for the competitive balance `f(cH; ch, cd, cg, K_d/c, K_g/c) = c f(H; …)`.
Holds when: every model (1:1, competitive, both stepwise; the stepwise case follows from the
same substitution) [I for stepwise]. Source: SS §9.6. Oracle: relation. Kind: one. Cost: C0.
Claim: 4, 7 (the scaling identity rests on it). Basis: [R], [W1], [W2].

**EQ-4 · Physical range.** Every species is ≥ 0 and ≤ the total of each partner it contains;
free plus bound forms add up to the total.
Holds when: finite non-negative totals and constants. Source: SS §4.2 "What it gives the
fit". Oracle: contract. Kind: one. Cost: C0. Claim: —. Basis: [R].

**EQ-5 · Relative accuracy at tight binding.** The solved free concentration lies within a
few eps (relative) of the exact root of its mass balance at any K and any ratio of totals
with `K · x₀ < 1.8 × 10³⁰⁸`, including free concentrations ten or more decades below the
totals. Holds when: species above the smallest normal double. Source:
`core/models/equilibrium.py` "Numerical accuracy"; SS §4.2. Oracle: independent solve — the
returned root is bracketed by the exact signs of the balance evaluated in rational
arithmetic. Kind: one. Cost: C0–C1. Claim: 1. Basis: [R].

**EQ-6 · No speciation is NaN, not an exception.** A negative or non-finite constant or
total, `K · total` beyond the range of a double, a stepwise product `K₁K₂l²` beyond it, or a
solved free concentration below the smallest normal double gives NaN species at that point
and no exception; other points are unaffected.
Holds when: always. Source: `core/models/equilibrium.py` module docstring; `dba_species`,
`hg2_species`. Oracle: contract. Kind: one. Cost: C0. Claim: —. Basis: [R].

**EQ-7 · Competitive balances (GDA, IDA).** For H + D ⇌ HD (K_d) and H + G ⇌ HG (K_g), the
species satisfy `h = [H] + [HD] + [HG]`, `d = [D] + [HD]`, `g = [G] + [HG]`,
`[HD] = K_d[H][D]`, `[HG] = K_g[H][G]`; the free-host balance is strictly increasing and
concave in [H] > 0, so the root in (0, h) is unique.
Holds when: finite positive constants, h > 0, finite d, g ≥ 0. Source: SS §3.2, §4.2;
`competitive_species_point`. Oracle: closed form (balance residuals) [W2]. Kind: one.
Cost: C0. Claim: 1–7. Basis: [R], [W2].

**EQ-8 · Competitive reductions.** (a) g = 0 gives the 1:1 host–dye speciation. (b) K_d =
K_g = K makes dye and guest one ligand of total d + g: `[HD] = [HL] · d / (d + g)` with
`[HL]` the 1:1 complex of host h and ligand d + g. (c) Exchanging (K_d, d) with (K_g, g)
exchanges D with G and HD with HG.
Holds when: finite positive constants and totals; (b) needs K_d = K_g exactly. Source: W2 for
(a), (b); (c) from the symmetry of the equations. Oracle: closed form (b) for any totals — an
independent check of the competitive solve at a non-trivial point; relation (a), (c).
Kind: one. Cost: C0. Claim: 1–7. Basis: [W2], (c) [I].

**EQ-9 · Monotone displacement.** In IDA, `[HD]` does not increase as the guest total rises;
in GDA, `[HD]` does not decrease as the dye total rises.
Holds when: fixed totals constant (no dilution). Source: assay docstrings
`core/assays/ida.py`, `gda.py` ("signal trend"); the inequality on species is [I]. Oracle:
relation. Kind: one. Cost: C0. Claim: —. Basis: [R], [I].

**EQ-10 · Array and point solves agree.** `gda_species` / `ida_species` over a titration equal
the point solve at every point, and accept one total or one total per point (broadcast).
Holds when: always. Source: `gda_species`, `ida_species`. Oracle: relation. Kind: one.
Cost: C0. Claim: 6 (per-point totals carry dilution). Basis: [R].

**EQ-11 · Stepwise 1:2 (HG₂) balances.** `h = [H] + [HG] + [HG₂]`, `g = [G] + [HG] + 2[HG₂]`,
`[HG] = K₁[H][G]`, `[HG₂] = K₂[HG][G]`; the guest balance is strictly increasing in [G].
Holds when: finite positive constants and totals. Source: SS §4.2; `hg2_species`. Oracle:
closed form (balance residuals) [W3]. Kind: one. Cost: C0. Claim: 1–7. Basis: [R], [W3].

**EQ-12 · Two identical independent sites (HG₂).** With K₁ = 2k, K₂ = k/2, the site occupancy θ
is that of a 1:1 problem of 2h sites and ligand g at constant k, and
`[HG₂] = hθ²`, `[HG] = 2hθ(1 − θ)`, `[H] = h(1 − θ)²`.
Holds when: K₁ = 2k and K₂ = k/2 exactly, k > 0, finite positive totals. Source: statistical
factors of independent sites; W3. Oracle: closed form — an independent check of the stepwise
solve at non-trivial constants. Kind: one. Cost: C0. Claim: 1–7. Basis: [W3].

**EQ-13 · HG₂ reduces to 1:1.** K₂ → 0 gives the 1:1 host–guest speciation.
Holds when: finite positive K₁ and totals. Source: W3. Oracle: relation / closed form.
Kind: one. Cost: C0. Claim: 2 (one-step test). Basis: [W3].

**EQ-14 · Stepwise 2:1 (H₂G).** `h = [H] + [HG] + 2[H₂G]`, `g = [G] + [HG] + [H₂G]`, with the
same mass action; with K₁ = 2k, K₂ = k/2 it is the two-site problem with sites on the guest
(2g sites, ligand h), `[H₂G] = gθ²`, `[HG] = 2gθ(1 − θ)`; K₂ → 0 gives 1:1.
Holds when: finite positive constants and totals; the two-site form at K₁ = 2k, K₂ = k/2
exactly. Source: `h2g_species`; W4. Oracle: closed form. Kind: one. Cost: C0. Claim: 1–7.
Basis: [R], [W4].

**EQ-15 · H₂G is HG₂ with the roles exchanged.** `h2g_species(K₁, K₂, h₀ = a, g = b)` equals
`hg2_species(K₁, K₂, h₀ = b, g = a)` with host and guest relabelled and HG₂ read as H₂G.
Holds when: always. Source: symmetry of the two balances (`h2g_species` docstring: "core =
guest, ligand = host"). Oracle: relation. Kind: one. Cost: C0. Claim: —. Basis: [R], [I].

**EQ-16 · Dye alone is linear.** `linear_signal = slope · x + intercept`; the species of a
dye-alone assay is the dye at its total.
Holds when: always. Source: `core/models/linear.py`; `DyeAloneAssay.species`. Oracle: closed
form. Kind: one. Cost: C0. Claim: —. Basis: [R].

## B. Assays, signal model, dilution

**SG-1 · Signal = offset + Σ coefficient · species, from one solve.** For every binding assay
`forward_model(p)` equals `I₀ + Σ_k I_k · species(p)[s_k]` with `s_k` the registry's
`signal_species` of coefficient k, at every point, from the same speciation; both are
evaluated at the measured points or at a passed grid `x`.
Holds when: every binding assay (not dye alone), with or without a titrant stock. Source:
SS §3.3; `BaseAssay.forward_model`, `species`; `AssayMetadata.signal_species`. Oracle:
relation (recompute the sum from `species`) and closed form via section A. Kind: one.
Cost: C0. Claim: 1–8. Basis: [R].

**SG-2 · Signal species per model.** 1:1 assays read free dye and HD
(`I_dye_free → D`, `I_dye_bound → HD`) in both DBA directions, IDA and GDA; HG₂ reads
G, H, HG, HG₂; H₂G reads G, H, HG, H₂G.
Holds when: always. Source: `core/assays/registry.py`; `dba_signal` ("uses the free dye
regardless of direction"). Oracle: contract. Kind: one. Cost: C0. Claim: —. Basis: [R].

**SG-3 · Registry contract.** Every `AssayType` has metadata; parameter order of vectors is
`parameter_keys`; binding constants are exactly `log_scale_keys`, of kind
`BINDING_CONSTANT`, unit 1/M, default box (10⁻⁸, 10¹²) M⁻¹; offsets are `au`, coefficients
`au/M`, default bounds [0, ∞); `I_H` of both stepwise models is pinned at 0 by equal bounds;
`projectable()` is true for every binding model and false for `DYE_ALONE`;
`params_from_dict(params_to_dict(p)) = p`.
Holds when: always. Source: `core/assays/registry.py`; SS §4.5; `projectable`. Oracle:
contract, round trip. Kind: one. Cost: C0. Claim: —. Basis: [R].

**SG-4 · Structural degeneracy of fixed-dye designs.** In IDA and DBA host→dye with constant
totals, `(I₀ + Δ, I_dye_free − Δ/d₀, I_dye_bound − Δ/d₀)` gives the identical curve for any
Δ; in GDA and DBA dye→host no such family exists.
Holds when: no titrant stock declared (with dilution d₀ varies by point and the family
breaks) [I]. Source: SS §5.2. Oracle: relation. Kind: one. Cost: C0. Claim: —.
Basis: [R], dilution caveat [I].

**SG-5 · Fixed totals and dilution.** Without a titrant stock, `fixed_total(key, x)` is the
entered scalar at every point. With stock `c_T`, a species the stock does not contain has
`c_k (1 − x/c_T)` at titrant concentration x; one named in `stock_contains` stays at `c_k`.
These are the totals of a sample of volume V₀ after a cumulative stock volume W:
`x = c_T W/(V₀ + W)`, `c_k V₀/(V₀ + W) = c_k (1 − x/c_T)`; the dilution fraction is the same
for one cuvette and for separately prepared samples.
Holds when: always. Source: SS §3.4; `BaseAssay.fixed_total`. Oracle: closed form [W5] and
independent solve — build totals from explicit volumes. Kind: one. Cost: C0. Claim: 6.
Basis: [R], [W5].

**SG-6 · Dilution conversions.** `φ = W/(V₀ + W) = x/c_T`; `w = W/V₀ = x/(c_T − x)`;
concentrations computed without dilution convert as `x = x_nom c_T/(c_T + x_nom)`.
Holds when: a stock declared and x < c_T. Source: SS §3.4, §9.5. Oracle: closed form [W5].
Kind: one. Cost: C0. Claim: 6. Basis: [R], [W5].

**SG-7 · A stock the data contradict is refused.** An assay whose declared stock is not above
every titrant concentration (x = c_T φ with φ < 1) is refused at construction with a message
for the user.
Holds when: a titrant stock is declared. Source: CLAUDE.md "Assays" row (`_check_dilution`
"refuses a stock the data contradict"); the condition x < c_T is [I]. Oracle: contract.
Kind: one. Cost: C0. Claim: 6. Basis: [R], [I].

**SG-8 · Moving entered inputs.** `with_inputs({TITRANT: e})` scales every titrant
concentration and the stock by 1 + e, leaving every diluted total unchanged (φ is invariant);
`with_inputs({key: e})` scales that condition by 1 + e; an empty mapping or zero offsets
reproduce the assay; `TITRANT_STOCK`, an unknown key or an offset that leaves a condition
non-positive are refused.
Holds when: always. Source: `BaseAssay.with_inputs`; SS §9.1. Oracle: relation. Kind: one.
Cost: C0. Claim: 4, 6. Basis: [R].

**SG-9 · Assay construction refuses what has no model.** Missing or non-positive fixed
conditions, x and y of different lengths, non-finite data, an unknown DBA mode, and a dye-alone
assay with a titrant stock are refused.
Holds when: always. Source: `__post_init__` of each assay ("Validate data and conditions";
dye alone: "a calibration has no concentration a titration could dilute"); the itemised list
is [I] and is to be confirmed per assay. Oracle: contract. Kind: one. Cost: C0. Claim: —.
Basis: [R], [I].

**SG-10 · Dye-alone calibration.** `fit_linear` / `linear_regression` return the ordinary
least-squares slope `cov(x, y)/var(x)`, intercept `ȳ − slope·x̄`, R² and RMSE with units
(au/M, au); noise-free linear data are recovered exactly to rounding.
Holds when: at least two distinct concentrations [I]. Source: `core/optimizer/linear_fit.py`;
`DyeAloneAssay.fit_linear`. Oracle: closed form. Kind: one. Cost: C0. Claim: —. Basis: [R].

**SG-11 · Bounds from a dye-alone fit.** `bounds_from_dye_alone(result, margin)` returns
bounds `value ± margin · |value|` for the offset (intercept) and the free-dye coefficient
(slope), each lower bound clamped at zero, in the parameter units.
Holds when: a dye-alone fit (model `linear`). Source: `bounds_from_dye_alone`; SS §4.5
("clamp lower bounds to zero"); data/Readme.md ("I₀ and I_dye,free … as bounds"); the key
mapping is [I]. Oracle: closed form. Kind: one. Cost: C0. Claim: —. Basis: [R], [I].

## C. Units and data handling

**UN-1 · Unit registry.** Concentrations convert to M by `.to('M')` (1 µM = 10⁻⁶ M);
`au` has its own dimension, so converting `au/M` to `1/M` raises a dimensionality error;
every parameter's unit agrees with its kind (`KIND_UNIT`).
Holds when: always. Source: `core/units.py`; `core/assays/registry.py` `ParamKind`. Oracle:
contract. Kind: one. Cost: C0. Claim: —. Basis: [R].

**UN-2 · Stored internally in molar.** Whatever unit a file declares or a caller converts
from, a `MeasurementSet`'s concentrations and an assay's conditions are in M and 1/M.
Holds when: always. Source: CLAUDE.md "Scientific Conventions";
`MeasurementSet.set_concentrations`. Oracle: round trip. Kind: one. Cost: C0. Claim: —.
Basis: [R].

**IO-1 · Long-format result of every reader.** `load_measurements` returns columns
`concentration`, `signal`, `replica`, concentration in M unless the reader tags the frame
with `attrs['concentration_unit']`, which `MeasurementSet.from_dataframe` converts; no unit is
guessed from column names.
Holds when: always. Source: `core/io/__init__.py` `load_measurements`. Oracle: contract.
Kind: one. Cost: C0. Claim: —. Basis: [R].

**IO-2 · TXT.** Tab-separated blocks, each starting with a header row, become one replica
each, in file order; `#` starts a comment; a comment naming `concentration=<unit>` declares
the unit, and a µM file loads 10⁻⁶ times its numbers in M.
Holds when: a `.txt` file. Source: `core/io/formats/txt.py`; `load_measurements` unit
contract; `extract_concentrations_from_file` ("stops a µM file from being read as molar");
Readme.md "Data files". Oracle: contract, closed form for the unit. Kind: one. Cost: C0.
Claim: —. Basis: [R].

**IO-3 · CSV.** Long format (`concentration,signal[,replica]`), wide format (first column
concentration, one column per replica), `;`/`,` European style, and header-less files (the
leftmost monotonic numeric column is the concentration) all load to the same long frame;
values round-trip as exact float64.
Holds when: a `.csv` file the JASCO and EnSight sniffers decline. Source:
`core/io/formats/csv_reader.py`. Oracle: contract; relation (one dataset written in each
layout loads identically). Kind: one. Cost: C0. Claim: —. Basis: [R].

**IO-4 · XLSX and BMG.** Multi-sheet workbooks give one replica per sheet named by the
sheet; a single sheet with a replica column or in wide format loads like CSV; a BMG
plate export is detected and gives placeholder concentrations 1…N with the placeholder flag
set.
Holds when: a `.xlsx` or `.xls` file. Source: `core/io/formats/xlsx_reader.py`,
`bmg_reader.py`. Oracle: contract. Kind: one. Cost: C0. Claim: —. Basis: [R].

**IO-5 · JASCO.** The unit in `XUNITS` (nmol/L, µmol/L or umol/L, mmol/L, mol/L) converts to
M; a missing or unknown unit is refused with `InvalidData` naming the units accepted; one
replica.
Holds when: a file the JASCO sniffer accepts. Source: `core/io/formats/jasco_reader.py`.
Oracle: contract. Kind: one. Cost: C0. Claim: —. Basis: [R].

**IO-6 · EnSight.** Each `Result for <name>` block is a channel (column `channel`), plate rows
are replicas, concentrations are placeholders with the placeholder flag.
Holds when: a file whose first non-empty line is the EnSight signature. Source:
`core/io/formats/ensight_reader.py`. Oracle: contract. Kind: one. Cost: C0. Claim: —.
Basis: [R].

**IO-7 · Reader dispatch.** For an extension served by several readers, the first whose
`can_read` accepts the file is used, sniffers before the fallback; an unregistered extension,
or one whose every candidate declines, raises `ValueError`.
Holds when: always. Source: `core/io/registry.py`. Oracle: contract. Kind: one. Cost: C0.
Claim: —. Basis: [R].

**IO-8 · Several files as replicas.** `load_measurements_multi` stacks files as replicas with
labels unique per file stem; files with different numbers of points, a multi-channel file or
placeholder concentrations are refused with `InvalidData` naming the file; an empty list
raises `ValueError`; differing values of the grid are refused by `from_dataframe`.
Holds when: always. Source: `load_measurements_multi`; `MeasurementSet.from_dataframe`.
Oracle: contract. Kind: one. Cost: C0. Claim: —. Basis: [R].

**IO-9 · Measurement writers round-trip exactly.** `write_measurements_txt` and
`write_measurements_csv` write every replica, active or not, as the shortest decimal that
reads back as the same float64; reading the file back gives the same concentrations, signals
and replica ids, hence the same `fingerprint()`.
Holds when: always. Source: `core/io/formats/measurement_writer.py`. Oracle: round trip.
Kind: one. Cost: C0. Claim: —. Basis: [R].

**IO-10 · Concentration vectors.** `save_concentration_vector` then `read_raw_concentrations`
returns the values at face value in the declared unit as a Quantity;
`extract_concentrations_from_file` returns the unique sorted grid of a data file in the
reader-declared unit, M when none.
Holds when: always. Source: `core/data_processing/concentration.py`. Oracle: round trip.
Kind: one. Cost: C0. Claim: —. Basis: [R].

**MS-1 · MeasurementSet invariants.** Raw arrays are read-only; switching replicas off never
changes data; `with_active` returns an independent copy with the same `id`;
`fingerprint()` ignores the mask and the `id` and changes when any concentration, signal or
replica id changes; `average_signal` is the mean over active replicas and refuses none;
`to_assay` with an inactive replica is refused; `set_concentrations` takes a concentration
Quantity of the same length, converts via pint, and on a value that is not a finite
concentration ≥ 0 raises `InvalidData` and leaves the grid unchanged; `concentration_problem`
names the first such value.
Holds when: always. Source: `core/data_processing/measurement_set.py`. Oracle: contract,
relation. Kind: one. Cost: C0. Claim: —. Basis: [R].

**MS-2 · Robust replica filter.** At each point the modified z-score
`0.6745 |x − median| / MAD` is taken over active replicas; a replica with any |z| above the
threshold (default 3.5) is switched off; with fewer than `min_replicas` (default 3) active
the step is skipped with a warning; raw data are untouched and the step is logged;
`apply_preprocessing` runs named steps in order and an unregistered name raises `KeyError`.
Holds when: always. Source: `ZScoreReplicaFilter` (Iglewicz–Hoaglin modified z-score);
`get_step`. Oracle: closed form. Kind: one. Cost: C0. Claim: —. Basis: [R].

**MS-3 · Plot data from the replicates a fit used.** `prepare_plot_data` averages the
replicates the last fit used, lists active ones it left out apart, and refuses a fit that
does not record its replicates or used one that is not active.
Holds when: always. Source: `core/data_processing/plotting.py`. Oracle: contract. Kind: one.
Cost: C0. Claim: —. Basis: [R].

## D. The fit

**FT-1 · Noise-free recovery.** A fit of noise-free data made by a model's own forward model
recovers every binding constant to 10⁻⁴ of a decade (owner decision 5), and reconstructs the
signal to the residual amplitude of SS §8.1; an individual signal coefficient is recovered
only where the design determines it (not in IDA, DBA host→dye, or stepwise with `I_H` free).
Holds when: the conditions of the section *Accuracy of a recovered Ka on noise-free data*.
Source: SS §4.1, §5.3, §8.1; CLAUDE.md "Scientific Conventions". Oracle: closed form
(simulate from section A). Kind: one. Cost: C1 (one Ka), C2 (two Ka). Claim: 1, 8.
Basis: [R], tolerance: owner decision 5.

**FT-2 · The global minimum is found (claim 1).** The fit's objective `S(K̂)` is no higher
than the minimum of an independent dense search of the same objective over the Ka box (16
points per decade and local refinement, both constants for two-Ka models) by more than 10⁻³
of the interval's allowed rise `cut − S_min`, and K̂ lies in the basin of that minimum. This
holds for objectives with several basins and for the narrow K₁·K₂ valley of the stepwise
models.
Holds when: the minimum lies inside the box. Source: SS §4.1 (search design and its
brute-force comparison); the 10⁻³ tolerance was proposed by this stage and accepted by the
owner (decision 6). Oracle: independent solve. Kind: one per design; as a rate,
`reference-agreement` (≥ 0.99, edges to 10⁻⁴ decade) covers the same engine through its
edges. Cost: C1–C3. Claim: 1. Basis: [R], tolerance: owner decision 6.

**FT-3 · Determinism.** The fit draws no random numbers: the same data, conditions and
configuration give identical results on every run and every machine; every Monte Carlo
reference inside a fit (runs test, conflict p-value, lack-of-fit bootstrap) is seeded from
fixed seeds or from the signals.
Holds when: always. Source: SS §4.1, §8.1, §8.2. Oracle: relation (run twice). Kind: one.
Cost: C1–C2. Claim: 1. Basis: [R].

**FT-4 · Order invariance.** Permuting the titration points (with their signals) leaves the
estimate, the intervals and the diagnostics unchanged where no sequential additions are
stated; permuting the replicates leaves the per-replicate fit's choice of replicates
unchanged.
Holds when: for the points, no sequential addition error stated; for the replicates,
per-replicate mode. Source: replicates: SS §4.3 ("the order of the replicates does not
matter"); points: the objective is a sum over points and the runs test orders by x [I].
Oracle: relation. Kind: one. Cost: C1–C2. Claim: —. Basis: [R], [I].

**FT-5 · Affine invariance of the signal.** Replacing y by α + βy with α ≥ 0, β > 0 leaves
every binding constant, every interval and R² unchanged, and maps the offset and the
coefficients affinely.
Holds when: default signal bounds [0, ∞) or bounds mapped with the data. Source: SS §4.4
("the same model with different signal parameters"). Oracle: relation. Kind: one. Cost: C1.
Claim: —. Basis: [R], [I].

**FT-6 · Scaling identity at the fit.** Multiplying every concentration (totals, titrant,
stock) by c and every entered binding constant by 1/c divides every fitted constant and every
closed interval edge by c.
Holds when: no fitted constant on an edge of its box and no signal coefficient at a finite
non-zero bound (bounds do not scale). Source: SS §9.6. Oracle: relation. Kind: one. Cost:
C1–C2. Claim: 4, 7. Basis: [R].

**FT-7 · Bounds are respected.** Every fitted signal parameter lies within its bounds, every
binding constant within its box, a parameter with equal bounds equals that value;
`custom_bounds` override the registry's per key and leave the others at their defaults; an
offset's lower bound may be set below zero for blank-subtracted signals.
Holds when: always. Source: SS §4.1, §4.5; `FitConfig`. Oracle: contract. Kind: one.
Cost: C1. Claim: —. Basis: [R].

**FT-8 · A constant on its edge is no estimate.** A binding constant whose objective at an end
of its box is no higher than at the search's stopping point, to 10⁻¹⁰ SS_tot, rests on that
end; it is then flagged `estimate_at_bound`, its interval is open on that side, and it does
not count in p.
Holds when: always. Source: SS §6.2; `on_ka_bound`; `ParameterSummary.estimate_at_bound`.
Oracle: contract (data built with K far outside the box). Kind: one. Cost: C1. Claim: 2.
Basis: [R].

**FT-9 · Degenerate parameters are flagged where the mathematics puts them.** At a resolved
binding: all three signal parameters of IDA and DBA host→dye; none of GDA and DBA dye→host;
none of HG₂ and H₂G with `I_H` pinned; the stepwise coefficients when `I_H` is free; and the
coefficient of a species the fitted constants leave unpopulated.
Holds when: a binding the titration resolves, for the per-model statements; always for the
unpopulated species. Source: SS §5.2–5.3 (table). Oracle: contract. Kind: one. Cost: C1–C2.
Claim: —. Basis: [R].

**FT-10 · Parameter count.** `p` = free binding constants strictly inside their box + the
numerical rank of the signal columns strictly inside their bounds; `KaInterval.dof = n − p`.
For a resolved fit with interior coefficients: IDA and DBA host→dye p = 3, GDA and DBA
dye→host p = 4, HG₂/H₂G with `I_H` pinned p = 6.
Holds when: always for the definition; the per-model values need a resolved fit with every
constant inside its box and every coefficient strictly inside its bounds. Source: SS §6.2;
the per-model values are [I] from SS §5.2. Oracle: closed form. Kind: one. Cost: C1–C2.
Claim: 2. Basis: [R], [I].

**FT-11 · Replicates are averaged.** For equal-variance replicates the joint least-squares fit
is the fit of their average; the reported fit, in either replicate mode, is the projected fit
of the average of the replicates used, and its RMSE and R² are measured against that average,
unweighted. `fit_measurement_set(…, replica_id=r)` fits replicate r alone and records it as
the one replicate used; `use_average=False` without a replicate is refused.
Holds when: equal-variance replicates for the joint-fit identity; always for what is
reported. Source: SS §4.3, §4.4 "What the reported R² measures", §6.4; `fit_measurement_set`,
`MeasurementSet.to_assay`. Oracle: relation (fit of the mean via `fit_assay` equals the
reported fit). Kind: one. Cost: C1–C2. Claim: 2. Basis: [R].

**FT-12 · Fit metrics.** `calculate_fit_metrics` returns `RMSE = √(Σ(y − ŷ)²/n)` and
`R² = 1 − Σ(y − ŷ)²/Σ(y − ȳ)²`.
Holds when: always. Source: `core/optimizer/filters.py`; standard definitions. Oracle: closed
form. Kind: one. Cost: C0. Claim: —. Basis: [R]; the RMSE denominator n is [I] to confirm.

**FT-13 · Per-replicate mode.** Every active replicate gets its own conditional fit
(`replica_fits`, no interval, no noise law); fewer than three replicates or ν < 1 are not
tested; fewer than half the replicates are ever left out; each replicate left out is named
with its reason (`'ka'` with its p, `'scatter'` with Cochran's C and the limit); a replicate
whose own fit rests on a Ka edge is left out of the replicate median and range and counted.
Holds when: per-replicate mode (`FitConfig.per_replica`). Source: SS §4.3;
`fit_measurement_set_per_replica`; `ParameterSummary.replicates`. Oracle: contract.
Kind: one. Cost: C1–C2. Claim: 2. Basis: [R].

**FT-14 · Replicate test levels (rate).** Replicates that share K and noise lose a good
replicate in at most 5 % of fits, with and without stated additions; a replicate at three
times the shared K is detected as reported.
Holds when: replicates that share K and noise, as in the named checks. Source: SS §4.3.
Oracle: rate. Kind: rate — `replicate-exclusion-null` (≤ 0.05),
`addition-replicate-exclusion-null` (≤ 0.05); `replicate-exclusion-power` reported. Cost: C4.
Claim: 2, 5. Basis: [R].

**FT-15 · Cochran limit.** A replicate is left out for scatter when
`C = s²_max/Σ s²_r > 1/(1 + (p − 1)/F⁻¹(1 − 0.01/p; ν, (p − 1)ν))`; the bound reproduces
Cochran's published tables to four decimals.
Holds when: three or more replicates kept, ν ≥ 1. Source: SS §4.3 (Cochran 1941; ISO 5725-2).
Oracle: closed form against the published table. Kind: one. Cost: C0. Claim: 2. Basis: [R].

## E. The noise law (claim 3)

**NL-1 · When a law is read.** One signal → basis `single_titration`; two or more replicates
scattering at fewer than three points → `too_few_points`; otherwise `replicates`. The first
two give weights of exactly one and say so in `describe()`.
Holds when: always. Source: SS §4.4 table; `noise_law`. Oracle: contract. Kind: one.
Cost: C0. Claim: 3. Basis: [R].

**NL-2 · The law's algebra.** `share ∈ [0, 1]`; `share_set` contains `share`;
`floor = √(c(1 − λ))`, `proportional = √(cλ)/ref`, `level = floor² + (proportional·ref)²`;
`relative_variance = (1 − λ) + λ max(u, u_floor)` with `u = signal²/ref²`; `weights = 1 /
relative_variance`, equal to 1 at the rms signal; every weight ≤ 1/(1 − λ) for λ < 1 and
`max w / min w ≤ max u / u_floor`.
Holds when: a law read from replicates (basis `replicates`). Source: SS §4.4; `NoiseLaw`.
Oracle: closed form. Kind: one. Cost: C0. Claim: 3. Basis: [R].

**NL-3 · Exact zero.** A share of exactly 0 gives weights `np.ones` exactly and no refit; a
refinement ending within its tolerance of 0 returns exactly 0.
Holds when: always. Source: SS §4.4; `NoiseLaw.weights`. Oracle: contract (bitwise).
Kind: one. Cost: C0. Claim: 3. Basis: [R].

**NL-4 · Affine differences between replicates are not noise.** Replicates that are exact
affine images `α_r + β_r ȳ` of one curve show no scatter; the scatter is read about each
replicate's own affine image of the mean, with leverages, and
`E t_i = c (m − 1)` at the true share.
Holds when: two or more replicates, three or more points, a mean signal that varies. Source:
SS §4.4; `replicate_scatter`. Oracle: relation; closed form for `t_i` on a constructed
example. Kind: one. Cost: C0. Claim: 3. Basis: [R].

**NL-5 · The share recovers the noise shape (rate).** On simulated constant noise the share
is near 0, on proportional noise near 1; the 99 % share set holds the true share in at least
97 % of datasets (m = 2–8, n = 8–30).
Holds when: simulated two-part noise, m = 2–8 replicates, n = 8–30 points. Source: SS §4.4
("0.97 to 1.00 of datasets"). Oracle: rate. Kind: rate — no check of `VR` claims it; recorded
as ASDSE/SupraSimFit#66, to be done after the pass (owner decision 7). Cost: C4 (C1 per
dataset). Claim: 3. Basis: [R].

**NL-6 · Two-stage weights.** Where the share is above zero, the weights are read off the
fitted curve of a first fit at the means and the fit is refitted once; every later
computation on the fit (conditional and input-aware fits, profiles, sensitivity samples) uses
that one weight vector, recorded as `point_weights`.
Holds when: a law of share above zero. Source: SS §4.4 "The weights"; `fit_assay`. Oracle:
contract, relation (profile minimum equals the fit's objective). Kind: one. Cost: C1.
Claim: 3. Basis: [R].

**NL-7 · Weighting reaches every downstream number.** With weights ω, the fit's objective is
`Σ ω_i (y_i − f_i)²`, `SS_tot = Σ ω_i (y_i − ȳ_ω)²`, and scaling all weights by one factor
changes no estimate, interval or test.
Holds when: always. Source: SS §4.4 "Where the whitening happens"; `lack_of_fit` docstring.
Oracle: relation. Kind: one. Cost: C1. Claim: 3. Basis: [R].

**NL-8 · Coverage and misfit level under a noise law (rate).** The conditional interval holds
its 95 % level on replicated titrations with constant, proportional and mixed noise; the
input-aware interval likewise; the lack-of-fit test and the conflict statistic hold 5 %.
Holds when: replicated titrations as in the named checks, inputs exact or entered as wrongly
as stated. Source: SS §4.4, §8.1. Oracle: rate. Kind: rate — `noise-law-coverage`,
`noise-law-aware`, `noise-law-lof-null`, `noise-law-conflict-null`. Cost: C4. Claim: 2, 3.
Basis: [R].

## F. Intervals and the profile (claim 2)

**CI-1 · The cut-off.** For each binding constant,
`cut(k) = S̃_min (1 + κ m(k) F(0.95; m(k), n − p)/(n − p))` with
`S̃_min = max(S_min, 10⁻¹⁰ SS_tot)`; `m = 1` at every k for one-Ka models; for two-Ka models
`m(k) = 1 + max(0, r(K̂) − r(K(k)))`.
Holds when: every binding constant with an interval (not one pinned by equal bounds). Source:
SS §6.2, §6.5. Oracle: closed form (recompute from n, p, S_min, κ with scipy's F quantile).
Kind: one. Cost: C0 given the fit. Claim: 2. Basis: [R].

**CI-2 · Closed edges lie on the cut-off.** At every closed edge the profile equals the
cut-off; inside the interval it is at or below it where the interval is not split; the
estimate lies inside the interval.
Holds when: a closed edge, for the first statement; an interval that is not split, for the
second; always for the third. Source: SS §6.1–6.2. Oracle: independent solve of the profile
at the edge. Kind: one. Cost: C1–C2. Claim: 2. Basis: [R].

**CI-3 · Edges agree with an independent profile (tolerance 5).** Both edges agree with an
independent profile — its own design, search and root finding — to 10⁻⁴ decade of Ka.
Holds when: the designs of `reference-agreement` for the rate; any design for one check.
Source: `brief.md` tolerance 5; VR `reference-agreement`. Oracle: independent solve. Kind:
one per design; rate — `reference-agreement` (≥ 0.99). Cost: C1–C2 each, C4 as a rate.
Claim: 1, 2. Basis: [R].

**CI-4 · Open sides.** An edge that reaches the Ka bound without crossing the cut-off is
open; a side open because the model has no solution past it is flagged `unsolvable`; in a
two-Ka model a crossing caused by the other constant reaching its bound is reported open
with `limited_by` naming that constant.
Holds when: always. Source: SS §6.2; `KaInterval`. Oracle: contract. Kind: one. Cost: C1–C2.
Claim: 2. Basis: [R].

**CI-5 · Split intervals.** Where the accepted values form separate stretches the interval
is their envelope and `split` is set.
Holds when: always. Source: SS §6.2. Oracle: contract on a constructed two-basin objective.
Kind: one. Cost: C2. Claim: 1, 2. Basis: [R].

**CI-6 · Coverage (rate).** The conditional interval holds the true constant in 95 % of
draws across every assay, regime, design and noise size, over every draw and over draws with
both sides closed; for the stepwise models also in the weak regime; with dilution declared.
Holds when: data drawn from the model at the stated inputs, as in the named checks. Source:
SS §6.2; Bradley's criterion, VR "How a rate is judged". Oracle: rate. Kind: rate —
`conditional-coverage`, `two-ka-weak`, `dilution-coverage`, `robustness`. Cost: C4. Claim: 2
(and 6 for dilution). Basis: [R].

**CI-7 · The one-step test.** For the second constant of HG₂/H₂G,
`p₁ = sf_F(((S(K₂ = 0)/S_min) − 1)(n − p)/m; m, n − p)` with K₂ = 0 exactly; where
p₁ > 0.005 the interval is open below at the lower bound; the input-aware interval applies
the same test to its penalised profile; `one_step_p` is `None` on every other constant.
Holds when: HG₂ and H₂G with the second constant free. Source: SS §6.3;
`KaInterval.one_step_p`; `SECOND_STEP_LEVEL` (tolerance 2 of `brief.md`). Oracle: closed
form given S(K₂ = 0) (which EQ-13 computes independently). Kind: one; rate —
`one-step-null` (≤ 0.0075). Cost: C2; C4 as a rate. Claim: 2. Basis: [R].

**CI-8 · The joint region.** For a two-Ka model the region is
`S(K₁, K₂) ≤ S_min (1 + κ_joint m F(0.95; m, n − p)/(n − p))`, `m = 2 + max(0, r(K̂) − r)`; it
contains the best pair; its bands are the one-dimensional intervals at the region's footing.
Holds when: a model with two free binding constants. Source: SS §6.3; `JointRegion`. Oracle:
closed form per grid point. Kind: one; rate — `joint-region`, `addition-joint-region`.
Cost: C3; C4 as a rate. Claim: 2. Basis: [R].

**CI-9 · Design effect.** κ ≥ 1 always; κ = 1.0 exactly where no law of positive share and no
addition error is stated; on one profile a larger κ gives an interval containing the one at
κ = 1; the conditional interval carries the law's κ only, the reported one the law and the
additions.
Holds when: always; the nesting compares cut-offs on one profile with the same S_min, n, p
and m. Source: SS §6.5; `core/pipeline/inflation.py`. Oracle: contract; relation (nesting
[I]). Kind: one. Cost: C1–C2. Claim: 3, 5. Basis: [R], [I].

**CI-10 · Level nesting.** On the same data an interval at a higher level contains the
interval at a lower level.
Holds when: the same data and configuration. Source: monotone F quantile [I]. Oracle:
relation (`fit_profile(level=…)`). Kind: one. Cost: C1–C2. Claim: 2. Basis: [I].

**CI-11 · Profile shape.** The profile's minimum is the fit's objective at K̂; the profile is
nowhere below it; the drawn R² curve is nowhere above `best_r2`; a K the model cannot solve
has no point.
Holds when: always. Source: SS §6.1; `ProfileResult`. Oracle: relation. Kind: one.
Cost: C1–C3. Claim: 2. Basis: [R].

**CI-12 · Interval on noise-free data.** On noise-free data of a one-Ka model the interval
holds the true constant.
Holds when: noise-free data from the model's own forward model at the stated inputs. Source:
CI-1 with S_min floored at 10⁻¹⁰ SS_tot, which keeps the interval of noise-free data finite
in width [I]. Oracle: closed form. Kind: one. Cost: C1. Claim: 2. Basis: [I].

**CI-13 · Too few points is refused.** `n − p < 1`, or `ν < 1` for the input-aware interval,
is refused in words naming the inputs to hold or the points to add.
Holds when: always. Source: SS §6.2, §7.2 "When it is refused". Oracle: contract. Kind: one.
Cost: C1. Claim: —. Basis: [R].

## G. Uncertain entered inputs (claim 4)

**IA-1 · Nothing stated, nothing changes.** With no varying source and no addition error the
reported fit is the conditional fit and `intervals` holds the very `KaInterval` objects of
`conditional.intervals`; `reports_conditional` is true.
Holds when: no varying source and no addition error stated. Source: SS §7.2 "It reduces to
the conditional interval"; `FitResult.conditional`. Oracle: contract (object identity).
Kind: one. Cost: C1. Claim: 4. Basis: [R].

**IA-2 · σ → 0 converges to the conditional interval.** Driving a stated σ to zero moves the
input-aware edges onto the conditional ones quadratically (about 3.6 × 10⁻⁴, 3.6 × 10⁻⁸,
3.5 × 10⁻¹² decade at σ = 10⁻³, 10⁻⁵, 10⁻⁷).
Holds when: an input stated with a σ, the other inputs fixed, closed edges. Source: SS §7.2.
Oracle: relation. Kind: one. Cost: C2. Claim: 4. Basis: [R].

**IA-3 · Penalised profile ≤ conditional.** At every k the penalised objective is at most the
conditional `n ln S(k)` (e = 0 is feasible), so `R²_aware(k) ≥ R²(k)`.
Holds when: always. Source: SS §7.2 "The curve that is drawn". Oracle: relation. Kind: one.
Cost: C2. Claim: 4. Basis: [R].

**IA-4 · The penalised cut-off.** `P(k) − P_min ≤ n ln(1 + κ m F(0.95; m, ν)/ν)`,
`ν = n − p − Σ w_i`, p counting a range-stated input inside its range; with no input varying
it is CI-1 exactly.
Holds when: ν ≥ 1. Source: SS §7.2; `core/pipeline/input_aware.py`. Oracle: closed form given
the profile. Kind: one. Cost: C2. Claim: 4. Basis: [R].

**IA-5 · Coverage under entry error (rate).** With every entered value drawn from its stated
distribution, the input-aware interval holds the truth at 95 % on average over the entry
errors; with ranges; with one source shared by every concentration; robust to entries half
as wrong; the coverage by largest entry z-score is reported.
Holds when: entered values drawn from their stated distributions, as in the named checks.
Source: SS §7.2 "What it delivers", "What the level means". Oracle: rate. Kind: rate —
`input-aware-coverage`, `range-spec-coverage`, `shared-source-coverage`, `robustness`;
`robustness-strained` reported. Cost: C4. Claim: 4. Basis: [R].

**IA-6 · Range-stated inputs.** The fitted offset stays inside the range; on an end it is
held (`at_edge`) and does not count in p; its shift carries no z.
Holds when: an input stated as a range. Source: SS §7.1–7.2; `InputShift`. Oracle: contract.
Kind: one. Cost: C2. Claim: 4. Basis: [R].

**IA-7 · Shared sources and powers.** A shared source moves a concentration by `(1 + e)` and a
binding constant by `(1 + e)⁻¹`; an input moved by several sources takes the product; without
a shared source `input_offsets(e)` returns `e` float for float and `loading` is `None`.
Holds when: always. Source: SS §7.1; `ErrorModel.powers`, `input_offsets`, `loading`.
Oracle: closed form. Kind: one. Cost: C0. Claim: 4. Basis: [R].

**IA-8 · A shared scale in direct binding is not narrowed by data.** A source loading every
concentration of a direct-binding assay is collinear with K: the reported interval carries
its full distribution, `P(k) = min_e [n ln S_e(k(1 + e)) + (e/s)²]`.
Holds when: DBA in either direction, a shared source loading every concentration, no
constant on an edge of its box. Source: SS §7.1, §9.6. Oracle: relation (interval width vs.
the conditional profile widened by the source's distribution, to first order) [I]; rate —
`shared-source-coverage`. Kind: one / rate. Cost: C2 / C4. Claim: 4. Basis: [R], [I].

**IA-9 · Input specifications.** A relative σ is a fraction of nominal; an absolute σ is
divided by the nominal value; a range is `[lo, hi]` of offsets (relative) or of values
(absolute); the titrant takes relative specs only; `spec_fraction` maps a quantile through the
inverse CDF of a normal truncated so the input stays positive, or of the uniform range;
`spec_bounds` of a σ spec is ±2σ by default.
Holds when: always. Source: `InputSpec`; `spec_fraction`; `spec_bounds`; SS §9.1. Oracle:
closed form. Kind: one. Cost: C0. Claim: 4, 7. Basis: [R].

**IA-10 · Refused statements.** A spec for an input the assay lacks, a titrant spec in a unit,
a negative σ, a range with hi < lo or reaching zero, a shared source without a name, with a
duplicate name, σ ≤ 0, fewer than two inputs, a repeated input or an unknown input, and an
addition error ≤ 0 are refused (`FitRefused`) in words naming the input; `source_problems`
lists every fault at once.
Holds when: always. Source: `constraints`, `validate`, `source_problems`. Oracle: contract.
Kind: one. Cost: C0. Claim: 4. Basis: [R].

**IA-11 · Perturbable inputs.** Every Quantity condition in declared order, classed by
dimension (M concentration, 1/M binding constant), then the titrant; the mode string and the
stock are not inputs.
Holds when: always. Source: `perturbable_inputs`. Oracle: contract. Kind: one. Cost: C0.
Claim: 4, 7. Basis: [R].

## H. Errors of the titrant additions (claim 5)

**AD-1 · Perturbed series.** With `w_i = x_i/(c_T − x_i)` (`w = x` without a stock),
sequential additions give `w'_i = w_i + Σ_{j≤i}(w_j − w_{j−1}) δ_j`, separate samples
`w'_i = w_i(1 + δ_i)`, and `x'_i − x_i = c_T (w'_i − w_i)/((1 + w_i)(1 + w'_i))`; δ = 0
returns x exactly; undiluted separate samples give `x(1 + δ)`; for equal aliquots the
sequential relative SD at point i is σ/√i.
Holds when: always; the σ/√i statement for equal aliquots added in sequence. Source: SS §9.5;
`perturb_titrant`. Oracle: closed form [W5]; independent solve from volumes. Kind: one.
Cost: C0. Claim: 5, 6. Basis: [R], [W5].

**AD-2 · Loading.** `addition_loading` is the Jacobian of `perturb_titrant` at δ = 0:
`L_ij = (dx/dw)_i (w_j − w_{j−1})` for j ≤ i and 0 above for sequential additions,
`diag((dx/dw)_i w_i)` for separate samples, `dx/dw = c_T/(1 + w)²`.
Holds when: always. Source: `addition_loading`. Oracle: closed form [W5]; relation (finite
difference). Kind: one. Cost: C0. Claim: 5. Basis: [R], [W5].

**AD-3 · Sequential additions need a rising series.** Sequential mode with a titrant series
that falls anywhere is refused, naming the first point that falls.
Holds when: sequential additions stated. Source: SS §9.5; `perturb_titrant`. Oracle:
contract. Kind: one. Cost: C0. Claim: 5. Basis: [R].

**AD-4 · Replicate preparation.** Separate titrations average their addition errors
(`G_w` scaled by 1/d with d the replicates averaged; the sensitivity draws δ at σ/√m);
repeated reads share them (d = 1, δ at σ).
Holds when: an addition error stated. Source: SS §6.5, §9.5; `AdditionError`. Oracle: closed
form. Kind: one. Cost: C1. Claim: 5. Basis: [R].

**AD-5 · Additions alone widen, never narrow.** With additions stated and no input varying,
the reported interval is the conditional profile cut at a larger κ, so it contains the
conditional interval.
Holds when: an addition error stated and no input varying. Source: SS §6.5; CI-9 nesting [I].
Oracle: relation. Kind: one. Cost: C1–C2. Claim: 5. Basis: [R], [I].

**AD-6 · Levels with additions (rate).** The reported interval holds 95 % with sequential and
separate additions of 1–3 %, alone and with inputs entered as wrongly as stated; the misfit
tests, the conflict statistic, the verdict and the replicate test hold their levels; the
joint region holds 95 %.
Holds when: addition errors stated as they were drawn, as in the named checks. Source: SS
§6.5, §8.1, §8.2, §4.3. Oracle: rate. Kind: rate — `addition-coverage`,
`addition-aware-coverage`, `addition-misfit-null`, `addition-verdict-null`,
`addition-replicate-exclusion-null`, `addition-joint-region`; `addition-misstated` reported.
Cost: C4. Claim: 5. Basis: [R].

## I. Model checking

**DG-1 · Lack-of-fit statistic.**
`F = [m Σ ω_i (ȳ_i − f_i)²/(n − p)] / [Σ_{r,i} e²_ri/((m − 1)(n − 2))]` on
`(n − p, (m − 1)(n − 2))` degrees of freedom; invariant to a common scaling of the weights.
Holds when: m ≥ 2 replicates, n ≥ 3, n − p ≥ 1. Source: SS §8.1; `lack_of_fit`. Oracle:
closed form. Kind: one. Cost: C0. Claim: 3. Basis: [R].

**DG-2 · Its reference.** The F distribution where no law was estimated and no addition error
is stated; otherwise a parametric bootstrap of 199 draws, `p = (1 + #{F* ≥ F})/200`, a
multiple of 1/200 with minimum 0.005, seeded from the signals.
Holds when: two or more replicates. Source: SS §8.1; `MisfitTest.reference`. Oracle:
contract. Kind: one. Cost: C1–C2. Claim: 3, 5. Basis: [R].

**DG-3 · Refusals and skips of the misfit tests.** `lack_of_fit` refuses m < 2, n < 3,
n − p < 1, an estimated law or additions without a design; scatter below 10⁻¹⁰ of the signal's
variance per point (noise-free or identical replicates) runs neither test and records
`skipped['misfit'] = 'no_scatter'`.
Holds when: always. Source: `lack_of_fit`; `no_scatter`; SS §8.1. Oracle: contract.
Kind: one. Cost: C0–C1. Claim: —. Basis: [R].

**DG-4 · Runs test.** Residuals ordered by x, exact zeros left out; the reference is the runs
of `(I − JJ⁺)e`, e standard normal (or of the stated addition covariance), 100 000 draws at a
fixed seed; the p-value is mid-p.
Holds when: one signal (a single titration). Source: SS §8.1; `runs_test`. Oracle: contract;
closed form for the count of runs. Kind: one. Cost: C0–C1. Claim: —. Basis: [R].

**DG-5 · Conflict statistic.** Weights are the eigenvalues of `V = I − [H⁻¹]_zz`, in [0, 1];
only directions of weight ≥ 0.01 enter, at most n − p of them; `q` is the squared length of z
along them; with c = 1 the null is `Σ w_i ε²_i`; the p-value is deterministic (200 000 draws,
fixed seed); a specification of ranges only, or no informed direction, has no statistic.
Holds when: at least one input stated with a σ, for the statistic to exist. Source: SS §8.2;
`conflict_reference`, `conflict_test`, `conflict_p_value`. Oracle: closed form on constructed
Jacobians (e.g. a column the data determine fully → w = 1; a column of zeros → w = 0).
Kind: one. Cost: C0. Claim: 4. Basis: [R].

**DG-6 · The verdict.** Holm at 5 % over the misfit test at the input-aware fit and the conflict
statistic (smaller p against 2.5 %, then the other against 5 %, reject at p ≤ threshold), read
in the order MODEL_AND_INPUTS, INPUTS_CONFLICT, MODEL_INADEQUATE, INPUTS_EXPLAIN, CONSISTENT; a
test not run rejects nothing; stored p-values are raw.
Holds when: always. Source: SS §8, §8.3; `verdict`, `rejections`. Oracle: contract — the full
truth table of the pure function. Kind: one. Cost: C0. Claim: 3, 4. Basis: [R].

**DG-7 · Skipped tests are named.** Every test that could not run is recorded with one of
`no_scatter`, `too_few_dof`, `no_uncertainty`, `no_informed_direction`.
Holds when: always. Source: SS §8.3; `SKIP_REASONS`. Oracle: contract. Kind: one. Cost: C1.
Claim: —. Basis: [R].

**DG-8 · Test levels (rate).** On data the model describes, with inputs entered as wrongly as
stated, each test and the verdict reject at the 5 % level.
Holds when: data the model describes, inputs entered as wrongly as stated, as in the named
checks. Source: SS §8. Oracle: rate. Kind: rate — `lof-null`, `runs-null`, `conflict-null`,
`verdict-false-alarm`, `noise-law-lof-null`, `noise-law-conflict-null`; power reported by
`misfit-power`, `conflict-power`, `conflict-single-proportional`. Cost: C4. Claim: 3, 4.
Basis: [R].

## J. Sensitivity and budget (claim 7)

**SA-1 · Saltelli design.** `sobol_design(N, k, B)` returns A and B of shape (N, k) in [0, 1),
B independently scrambled blocks; N not equal to B times a power of two ≥ 2 is refused; the
same integer seed gives the same design.
Holds when: always. Source: SS §9.3; `sobol_design`. Oracle: contract. Kind: one. Cost: C0.
Claim: 7. Basis: [R].

**SA-2 · Estimators.** First order (Saltelli 2010) and total order (Jansen 1999) on outputs
centred on the mean of A and B; a group of columns gives the closed first-order index of the
group; the jackknife SE over blocks is `√((B − 1)/B Σ (θ₍ⱼ₎ − θ̄)²)` with a t(B − 1) interval;
fewer than three usable blocks give NaN intervals.
Holds when: always. Source: SS §9.2–9.3; `sobol_indices_from_outputs`,
`sobol_indices_with_ci`. Oracle: closed form (Ishigami, g-function indices). Kind: one;
rate — `sobol-coverage`, `budget-coverage`; `sobol-blocking` reported. Cost: C0–C1; C4 as a
rate. Claim: 7. Basis: [R].

**SA-3 · Budget algebra.** `SD = √V`, `V_i = S_i V`, `SD₋ᵢ = √max(V − V_i, 0)`,
`interactions = 1 − Σ S₁` (NaN without a variance, 0 at V = 0).
Holds when: a Sobol' run. Source: SS §9.6; `Budget`, `budget_of`. Oracle: closed form.
Kind: one. Cost: C0. Claim: 7. Basis: [R].

**SA-4 · What-if.** `V' = V − V_i(1 − r²)`; r = 1 returns V, r = 0 returns `SD₋ᵢ`; the
re-weighted answer is given only with ≥ 200 effective samples, never for the additions or
r = 0; r outside [0, 1], an unknown source or a result without a budget is refused.
Holds when: a Sobol' run with a budget. Source: SS §9.6; `what_if`. Oracle: closed form;
rate — `what-if-accuracy` (reported). Kind: one. Cost: C0. Claim: 7. Basis: [R].

**SA-5 · Homogeneity identity.** For each fitted constant
`Σ_conc s_j − Σ_entered K s_j = −1` (IDA: `s_h0 + s_d0 + s_titrant − s_Kdye = −1`; GDA with g₀;
DBA `s_fixed + s_titrant = −1`; stepwise `s_h0 + s_titrant = −1`), with dilution declared too;
every Sobol' run withholds a constant whose refits miss it by more than
`homogeneity_tolerance(k) = 10 · 2k · 10⁻⁷ · ln 10 / h`, h = ln(1.001) − ln(0.999)
(≈ 9.2 × 10⁻³ for four inputs).
Holds when: `identity_applies` — every constant searched, no coefficient near a finite
non-zero bound. Source: SS §9.6; `homogeneity_sum`, `homogeneity_tolerance`. Oracle: relation
(elasticities by central differences). Kind: one. Cost: C1–C2 (two refits per input). Claim:
7. Basis: [R], [W1], [W2].

**SA-6 · A shared concentration scale.** In direct binding a source loading every concentration
has elasticity exactly −1 and contributes `Var(log₁₀(1 + e))` with `S_T = S₁`; for e normal
truncated at −1: 1.887 × 10⁻⁵ at σ = 1 %, 3.030 × 10⁻⁴ at 4 %, 1.935 × 10⁻³ at 10 %
(decades²). In a competitive assay its elasticity is `s_Kdye − 1`, and −1 when it loads
Ka_dye too.
Holds when: no fit of the analysis on an edge of the Ka box (`source-variance-exact` leaves
such draws out). Source: SS §9.6. Oracle: closed form [W6]; rate — `source-variance-exact`.
Kind: one / rate. Cost: C3 / C4. Claim: 4, 7. Basis: [R], [W6].

**SA-7 · Every sample counts; baseline is the zero-offset sample.** Each sample is a fit at its
drawn inputs held exact, on the replicates and weights of the baseline fit; no sample is
discarded for fitting poorly; the baseline equals the fit at the entered inputs.
Holds when: always. Source: SS §9.4; `run_sensitivity`. Oracle: relation. Kind: one.
Cost: C3. Claim: 7. Basis: [R].

**SA-8 · Reproducibility.** A run with `seed = seed_used` of an earlier run reproduces it; the
result does not depend on `max_workers`.
Holds when: always. Source: `SensitivityConfig.seed`, `run_sensitivity` ("Results are the
same either way"). Oracle: relation. Kind: one. Cost: C3. Claim: 7. Basis: [R].

**SA-9 · Withheld numbers.** A constant's indices, budget, what-if and elasticities are
withheld, with the reason, when its fit at the entered inputs rests on a box edge, its
conditional interval is open, or the identity misses beyond tolerance.
Holds when: a Sobol' run. Source: SS §9; `run_sensitivity` (`withheld`). Oracle: contract.
Kind: one. Cost: C3. Claim: 7. Basis: [R].

**SA-10 · Heatmap grid.** The axis sweeps ±span σ of a σ-stated input (span 2 by default) or
the ends of a range; an odd number of steps includes the zero offset; x = y, a non-perturbable
key, or an axis reaching zero is refused.
Holds when: a heatmap run. Source: `SensitivityConfig`; `axis_reaches_zero`;
`run_sensitivity`. Oracle: contract. Kind: one. Cost: C3. Claim: 7. Basis: [R].

**SA-11 · Refused runs.** `n_samples` outside (1024, 2048, 4096), nothing varying, a negative
percent, a range below zero, an unknown key, a refused source, sequential additions on a
falling series, or a dye-alone assay are refused in words for the user; a cancel before the
baseline raises `FitCancelled`, after it returns what finished (`stopped`).
Holds when: always. Source: `run_sensitivity`; `SensitivityConfig`. Oracle: contract.
Kind: one. Cost: C0–C3. Claim: 7. Basis: [R].

## K. Simulation (claim 8)

**SM-1 · The simulator is the fitter's model.** `simulate_signal` equals the assay's
`forward_model` and `simulate_species` its `species` at the same conditions, parameters and
grid, bit for bit.
Holds when: always. Source: `core/simulation.py`. Oracle: relation. Kind: one. Cost: C0.
Claim: 8. Basis: [R].

**SM-2 · Concentration grids.** `explicit`, `linear` (`linspace`), `step` (`start + step ·
arange(n)`) and `log` (log-spaced) return molar arrays; an unknown mode, n < 2, stop ≤ start,
non-positive log bounds or step, a non-finite or empty vector, or a negative concentration is
refused; zero is allowed.
Holds when: always. Source: `build_concentration_vector`. Oracle: closed form. Kind: one.
Cost: C0. Claim: 8. Basis: [R].

**SM-3 · Simulated noise follows the stated law.** `two_part_sd = √(floor² + (proportional ·
y)²)`; with no noise, or settings giving zero SD, every replicate equals the clean signal;
replicates are independent Gaussian draws, reproducible from the generator; an unknown noise
model or a negative setting is refused; `metadata` records the ground truth.
Holds when: always. Source: `two_part_sd`, `simulate_dataset`. Oracle: closed form; rate
over draws (sample variance per point against the law, a χ² test) [I]. Kind: one / rate
(none in VR). Cost: C0. Claim: 3, 8. Basis: [R], [I].

**SM-4 · Simulated data load and fit.** A simulated `MeasurementSet` fits through the
pipeline like loaded data, and its noise-free fit is FT-1.
Holds when: always. Source: `simulate_dataset` ("Loadable/fittable via the existing
pipeline"). Oracle: relation. Kind: one. Cost: C1. Claim: 8. Basis: [R].

**SM-5 · Simulate–write–read round trip.** A simulated set written by the measurement writers
reads back with the same fingerprint.
Holds when: always. Source: IO-9; `simulate_dataset` ("the measurement writers do not persist
metadata"). Oracle: round trip. Kind: one. Cost: C0. Claim: 8. Basis: [R].

**SM-6 · Simulation predicts precision (owner decision 4).** For a design (model, totals,
grid, noise law, replicates), the interval a fit of one simulated dataset reports predicts the
spread of the estimates over independent simulated datasets of that design: the median
reported half-width in log₁₀ K agrees with 1.96 times the standard deviation of log₁₀ K̂ over
the draws within sampling error, and the coverage at that design is 95 %.
Holds when: the regime where the interval is closed on both sides in most draws. Source:
owner decision 4; first-order equivalence of the profile interval and the sampling SD [I].
Oracle: rate. Kind: rate — coverage: `conditional-coverage`, `noise-law-coverage`; the width
prediction: no check of `VR` claims it, recorded as ASDSE/SupraSimFit#65, to be done after
the pass (owner decision 7). Cost: C4. Claim: 8. Basis: [I].

## L. Results files and reporting

**RF-1 · Results round trip.** `FitResult.from_dict(json(to_dict(r)))` reproduces every field a
results file records — parameters with units, both fits' intervals with every flag, the
conditional fit, input shifts, diagnostics, noise law, point weights, joint inflation,
degenerate keys, replicate fits, metadata — exactly; every number written is finite.
Holds when: a result made by the present version. Source: `FitResult.to_dict` / `from_dict`;
the `to_dict`/`from_dict` pair of `KaInterval`, `ConditionalFit`, `MisfitTest`, `Conflict`,
`InputShift`, `FitDiagnostics`, `NoiseLaw`, `ErrorModel`, specs. Oracle: round trip.
Kind: one. Cost: C1. Claim: —. Basis: [R].

**RF-2 · Imported results are re-scored (tolerance 4).** With the data loaded, a results file of
the present arithmetic is `'verified'` when every stored RMSE and R² is reproduced on its own
record (replicates, conditions, input shifts) to a relative 10⁻⁶; a file whose fingerprint
differs, or whose numbers do not reproduce, is `'different_data'` and returned unchanged; with
no data loaded it is `'unverifiable'`; the loaded data and their mask are never changed.
Holds when: always. Source: SS §4.2 "Results files"; `verify_imported_result`; `brief.md`
tolerance 4. Oracle: round trip; relation (altered data → different_data). Kind: one.
Cost: C1–C2. Claim: —. Basis: [R].

**RF-3 · Unknown layouts are refused.** A file naming a format or an equilibrium arithmetic this
version does not have is refused (`ValueError`) or `'unverifiable'`, never read as the present
one.
Holds when: always. Source: `FitResult.from_dict`; `verify_imported_result`. Oracle:
contract. Kind: one. Cost: C0. Claim: —. Basis: [R].

**RF-4 · Files of earlier releases are read and scored again (owner decision 3).** A results
file written by an earlier release is read: one without a `format` entry reads as written
before intervals were reported (no intervals); one of the current layout without a
conditional fit, input shifts or diagnostics reads with them empty; one without a noise law,
`point_weights` or `joint_inflation` reads with no law, no weights and a joint factor of one;
a file without `u_floor` or `share_set` reads with no floor and the share alone. With data
loaded it is scored again: a file that names no `model_arithmetic` is checked against the
present arithmetic within 10⁻⁶ plus the first-order slack its documented solve allows (Brent
to an absolute 10⁻¹⁴ M on the free host of GDA and IDA, 10⁻¹⁵ M on the free guest of HG₂ and
the free host of H₂G), and is `'unverifiable'` where that solve leaves a free concentration
less precise than a hundredth of itself; a per-replicate file without the `quality_scored_on`
marker whose scores reproduce against every replicate it was given is `'rescored_legacy'` —
its parameters kept, RMSE, R² and curve measured again on the replicates it used with the
present arithmetic, which its `model_arithmetic` then names.
Holds when: a results file written by an earlier release. Source: SS §4.2 "Results files";
`FitResult.from_dict`; `NoiseLaw.from_dict`; `verify_imported_result`; CLAUDE.md "Results
files" row. Oracle: contract — a present file with those entries removed, scored against the
data it was made on. Kind: one. Cost: C1–C2. Claim: —. Basis: [R].

**RF-5 · One source of reported rows.** `summarize_parameters` gives each parameter one row and
each binding constant a log₁₀ twin whose interval is the log₁₀ of the parameter's endpoints
and whose replicate statistics transform first (`describe_log10`, which refuses non-positive
values); a constant on an edge has `estimate_at_bound` and its replicate statistics leave out
replicates on an edge, counted in `replicates_at_bound`; signal parameters have no interval.
Holds when: always. Source: `summarize_parameters`; `ParameterSummary`;
`core/optimizer/ensemble.py`. Oracle: relation, contract. Kind: one. Cost: C0 given a fit.
Claim: 2. Basis: [R].

**RF-6 · Which reading heads the result.** `reports_conditional` is true exactly when no input
shifted and no addition error is stated; then the conditional columns of every row are empty;
otherwise they hold the fit at the entered inputs, its interval, flags and κ.
Holds when: always. Source: `reports_conditional`; `ParameterSummary`; CLAUDE.md "Reporting is
derived". Oracle: contract. Kind: one. Cost: C0. Claim: 4, 5. Basis: [R].

**RF-7 · Parameters held on bounds.** `parameters_on_bound` lists signal parameters on a bound
the user entered, never zero and never a parameter pinned by equal bounds;
`offsets_held_at_zero` lists offsets left on a lower bound of zero (exactly zero).
Holds when: always. Source: `parameters_on_bound`, `offsets_held_at_zero`; SS §4.5. Oracle:
contract. Kind: one. Cost: C0. Claim: —. Basis: [R].

**RF-8 · Summary statistics.** `describe` returns median, MAD, mean, SD (ddof = 1, 0 for one
value), 16th and 84th percentiles, min and max.
Holds when: always. Source: `core/optimizer/ensemble.py`. Oracle: closed form. Kind: one.
Cost: C0. Claim: —. Basis: [R].

**RF-9 · A fit records what it was made on.** `metadata` holds the loaded, active, used and
left-out replicates, the data fingerprint, `quality_scored_on` and `model_arithmetic`;
`fit_replica_ids`, `input_replica_ids` and `replica_order` read them back.
Holds when: a fit made from a `MeasurementSet`. Source: `FitResult` docstring;
`core/pipeline/reporting.py`. Oracle: contract. Kind: one. Cost: C1. Claim: —. Basis: [R].

**RF-10 · Result writers by extension.** `save_results` writes a results dictionary through the
writer registered for the path's extension (tab-separated text for `.txt`); an unregistered
extension is refused.
Holds when: always. Source: `core/io/__init__.py` `save_results`; `core/io/registry.py`
`get_writer`; `TxtWriter`. The refusal is [I]. Oracle: round trip (read the text back).
Kind: one. Cost: C0. Claim: —. Basis: [R], [I].

## M. The path with nothing stated (tolerance 3)

**BI-1 · Bit-for-bit equality.** For a titration with no stated uncertainty, no addition error,
no titrant stock and constant noise (one titration, or replicates whose share is exactly 0):
`fixed_total` hands the model the entered scalar; `input_offsets` is the identity; the weights
are `np.ones` and whitening multiplies by exactly 1.0; every κ is exactly 1.0; the conditional
and reported intervals are the same objects; the lack-of-fit reference is F (for one titration
the runs test). Every number then equals, bit for bit, the number of the same engine with no
weights, no inputs machinery and no dilution path.
Holds when: no stated uncertainty, no addition error, no titrant stock, and one titration or
replicates whose share is exactly 0. Source: `brief.md` tolerance 3; CLAUDE.md "Fitting
Pipeline Flow"; SS §4.4, §6.5. Oracle: relation — the same fit with weights passed explicitly
as ones and κ = 1 compared bitwise; and a stored reference result of this path (golden values
with the commit that produced them). Kind: one. Cost: C1. Claim: 3, 4, 5, 6. Basis: [R].

## N. Fail-fast contracts

**FF-1 · Refusals are written for users.** Every `InvalidData` and `FitRefused` names the file,
replicate, point, input or bound that stands in the way and what to change, and contains no
raw exception text, repr or traceback.
Holds when: always. Source: `core/io/base.py` `InvalidData`; `core/pipeline/varpro.py`
`FitRefused`; CLAUDE.md "GUI Conventions". Oracle: contract. Kind: one. Cost: C0–C1.
Claim: —. Basis: [R].

**FF-2 · The fit refuses.** `fit_assay` refuses: a model with no solution anywhere in the Ka
box; non-positive Ka bounds; a fitted signal that does not change across the titration; too
few points for the parameters and the inputs that may move; an unreadable input uncertainty;
sequential additions on a falling series. `fit_measurement_set_per_replica` refuses no active
replicate and a replicate whose signal is constant.
Holds when: always. Source: `fit_assay`, `fit_measurement_set_per_replica` (Raises). Oracle:
contract. Kind: one. Cost: C0–C1. Claim: —. Basis: [R].

**FF-3 · The profile refuses.** `fit_profile` refuses an assay the engine cannot project, a
level outside (0, 1), invalid or unsolvable Ka bounds, no degrees of freedom, point weights
that are not one positive number per point, and a design effect that is not finite and ≥ 1.
Holds when: always. Source: `fit_profile` (Raises). Oracle: contract. Kind: one. Cost: C0.
Claim: —. Basis: [R].

**FF-4 · Cancellation.** A `should_cancel` returning true raises `FitCancelled` from `fit_assay`,
`fit_measurement_set`, `fit_measurement_set_per_replica`, `fit_profile`, and from
`run_sensitivity` before its baseline fit finishes.
Holds when: always. Source: those docstrings; `FitCancelled`. Oracle: contract. Kind: one.
Cost: C0–C1. Claim: —. Basis: [R].

**FF-5 · An input-aware interval that does not settle** is refused with the message telling the
user to narrow the Ka bounds.
Holds when: an input that may move. Source: `core/pipeline/input_aware.py` (`_UNSETTLED`).
Oracle: contract. Kind: one. Cost: C2. Claim: —. Basis: [R].

## Claims of the paper and their support

Models: GDA, IDA, DBA host→dye, DBA dye→host, HG₂, H₂G (owner decision 1).

| Claim | Supported by | Rate checks in `VR` |
|---|---|---|
| 1. best fit with several or broad minima | EQ-1–EQ-15, FT-1, FT-2, FT-3, CI-3, CI-5 | `reference-agreement` |
| 2. 95 % interval holds the truth as often as it says | FT-8, FT-10, FT-11, FT-13–FT-15, CI-1–CI-13, RF-5 | `conditional-coverage`, `two-ka-weak`, `joint-region`, `one-step-null`, `robustness`, `replicate-exclusion-null` |
| 3. models the signal noise along the titration | NL-1–NL-8, DG-1, DG-2, CI-9, SM-3, BI-1 | `noise-law-coverage`, `noise-law-aware`, `noise-law-lof-null`; share recovery NL-5: ASDSE/SupraSimFit#66 |
| 4. carries the uncertainty of entered concentrations | IA-1–IA-11, DG-5, DG-6, RF-6, FT-6, SA-6 | `input-aware-coverage`, `range-spec-coverage`, `shared-source-coverage`, `conflict-null`, `verdict-false-alarm` |
| 5. titrant additions, sequential and separate | AD-1–AD-6, CI-9, DG-2, FT-14 | `addition-coverage`, `addition-aware-coverage`, `addition-misfit-null`, `addition-verdict-null`, `addition-replicate-exclusion-null`, `addition-joint-region` |
| 6. corrects for dilution | SG-5–SG-8, EQ-10, AD-1, CI-6 | `dilution-coverage` (`dilution-ignored` reported) |
| 7. total uncertainty budget | SA-1–SA-11, IA-9, IA-11, FT-6 | `sobol-coverage`, `budget-coverage`, `source-variance-exact` (`what-if-accuracy` reported) |
| 8. planning by forward simulation | SM-1–SM-6, FT-1 | coverage at a design: `conditional-coverage`, `noise-law-coverage`; width prediction (SM-6): ASDSE/SupraSimFit#65 |

The dye-alone calibration (EQ-16, SG-10, SG-11), units and data handling (section C) and
results files (section L) support no claim of the paper; they guard against silent unit and
data errors, which `brief.md` names as the outcome to avoid.

## Open questions for the owner

1. **Sign-off** of this catalogue and of the claim mapping above.

The **[I]**-marked statements in SG-7, SG-9, SG-11 and FT-12 list details of present contracts
read from docstrings only; the core mapping stage confirms them.

## Appendix: Wolfram derivations

Run in one Wolfram Language session, in order (W2–W4 reuse `hd` of W1). Each output is the
value recorded in the entries above.

**W1 — 1:1 closed form, limits, homogeneity, symmetry.**

```wolfram
hd[h_, d_, K_] := ((h + d + 1/K) - Sqrt[(h + d + 1/K)^2 - 4 h d])/2;
check1 = Simplify[K (h - hd[h, d, K]) (d - hd[h, d, K]) - hd[h, d, K], Assumptions -> {h > 0, d > 0, K > 0}];
yfree = d - hd[h, d, K];
check2 = Simplify[K yfree^2 + (K (h - d) + 1) yfree - d, Assumptions -> {h > 0, d > 0, K > 0}];
limLowK = Simplify[Normal[Series[hd[h, d, K], {K, 0, 2}]], Assumptions -> K > 0];
limHighK = Limit[hd[h, d, K], K -> Infinity, Assumptions -> {h > 0, d > 0}];
homog = Simplify[hd[c h, c d, K/c] - c hd[h, d, K], Assumptions -> {h > 0, d > 0, K > 0, c > 0}];
sym = Simplify[hd[h, d, K] - hd[d, h, K]];
(* -> check1 = 0, check2 = 0 (the docstring quadratic of dba_species), limLowK = d h K (1 - (d + h) K),
      limHighK = min(h, d), homog = 0, sym = 0 *)
```

**W2 — competitive balance.**

```wolfram
bal[Hf_, h_, d_, g_, Kd_, Kg_] := Hf + Kd Hf d/(1 + Kd Hf) + Kg Hf g/(1 + Kg Hf) - h;
w2a = Simplify[bal[h - hd[h, d, Kd], h, d, 0, Kd, Kg], Assumptions -> {h > 0, d > 0, Kd > 0}];
Hf2 = h - hd[h, d + g, K];
w2b = Simplify[bal[Hf2, h, d, g, K, K], Assumptions -> {h > 0, d > 0, g > 0, K > 0}];
HDb = Simplify[K Hf2 d/(1 + K Hf2) - hd[h, d + g, K] d/(d + g), Assumptions -> {h > 0, d > 0, g > 0, K > 0}];
w2c = Simplify[D[bal[x, h, d, g, Kd, Kg], x], Assumptions -> {x > 0, Kd > 0, Kg > 0, d > 0, g > 0}];
w2cc = Simplify[D[bal[x, h, d, g, Kd, Kg], {x, 2}] <= 0, Assumptions -> {x > 0, Kd > 0, Kg > 0, d > 0, g > 0}];
w2d = Simplify[bal[c x, c h, c d, c g, Kd/c, Kg/c] - c bal[x, h, d, g, Kd, Kg], Assumptions -> c > 0];
(* -> w2a = 0, w2b = 0, HDb = 0, w2c = 1 + d Kd/(1 + Kd x)^2 + g Kg/(1 + Kg x)^2 (> 0), w2cc = True, w2d = 0 *)
```

**W3 — stepwise 1:2 (HG₂).**

```wolfram
sp12[G_, h_, K1_, K2_] := Module[{H = h/(1 + K1 G + K1 K2 G^2)}, {H, K1 H G, K1 K2 H G^2}];
guestBal[G_, h_, g_, K1_, K2_] := G + sp12[G, h, K1, K2][[2]] + 2 sp12[G, h, K1, K2][[3]] - g;
bound = hd[2 h, g, k]; Gf = g - bound; th = bound/(2 h);
w3a = Simplify[guestBal[Gf, h, g, 2 k, k/2], Assumptions -> {h > 0, g > 0, k > 0}];
s = sp12[Gf, h, 2 k, k/2];
w3b = Simplify[{s[[3]] - h th^2, s[[2]] - 2 h th (1 - th), s[[1]] - h (1 - th)^2}, Assumptions -> {h > 0, g > 0, k > 0}];
w3c = Simplify[guestBal[g - hd[h, g, K1], h, g, K1, 0], Assumptions -> {h > 0, g > 0, K1 > 0}];
w3d = Simplify[Total[sp12[G, h, K1, K2]] - h];
w3e = Simplify[D[guestBal[G, h, g, K1, K2], G] > 0, Assumptions -> {G > 0, h > 0, K1 > 0, K2 > 0}];
(* -> w3a = 0, w3b = {0, 0, 0}, w3c = 0, w3d = 0, w3e = True *)
```

**W4 — stepwise 2:1 (H₂G).**

```wolfram
sp21[Hf_, g_, K1_, K2_] := Module[{Gf = g/(1 + K1 Hf + K1 K2 Hf^2)}, {Gf, K1 Gf Hf, K1 K2 Gf Hf^2}];
hostBal[Hf_, h_, g_, K1_, K2_] := Hf + sp21[Hf, g, K1, K2][[2]] + 2 sp21[Hf, g, K1, K2][[3]] - h;
b2 = hd[2 g, h, k]; Hf2b = h - b2; th2 = b2/(2 g);
w4a = Simplify[hostBal[Hf2b, h, g, 2 k, k/2], Assumptions -> {h > 0, g > 0, k > 0}];
s2 = sp21[Hf2b, g, 2 k, k/2];
w4b = Simplify[{s2[[3]] - g th2^2, s2[[2]] - 2 g th2 (1 - th2)}, Assumptions -> {h > 0, g > 0, k > 0}];
(* -> w4a = 0, w4b = {0, 0} *)
```

**W5 — dilution and addition errors.**

```wolfram
x[W_] := cT W/(V0 + W);
w5a = Simplify[ck V0/(V0 + W) - ck (1 - x[W]/cT)];
w5b = Simplify[(x[W]/(cT - x[W])) - W/V0, Assumptions -> {V0 > 0, W >= 0, cT > 0}];
w5c = Simplify[(cT W/V0) cT/(cT + cT W/V0) - x[W]];
xw[w_] := cT w/(1 + w);
w5d = Simplify[xw[wp] - xw[w] - cT (wp - w)/((1 + w) (1 + wp))];
w5e = Simplify[D[xw[w], w] - cT/(1 + w)^2];
w5f = Limit[xw[x0/(cT - x0) (1 + del)] - x0, cT -> Infinity];
Clear[sig, a];
w5g = Simplify[Variance[TransformedDistribution[a Sum[1 + e[j], {j, 1, 4}],
        Table[e[j] \[Distributed] NormalDistribution[0, sig], {j, 1, 4}]]]/(4 a)^2];
w5h = Simplify[(c x0)/(c cT) - x0/cT];
(* -> w5a..w5e = 0, w5f = del x0, w5g = sig^2/4 (= (sig/Sqrt[4])^2, point i = 4), w5h = 0 *)
```

**W6 — variance of a shared concentration scale in direct binding.**

```wolfram
v2[s_] := Module[{dist = TruncatedDistribution[{-1, Infinity}, NormalDistribution[0, s]], m1, m2},
  m1 = NIntegrate[Log10[1 + e] PDF[dist, e], {e, -1, -8 s, 0, 8 s, Infinity}, WorkingPrecision -> 30];
  m2 = NIntegrate[Log10[1 + e]^2 PDF[dist, e], {e, -1, -8 s, 0, 8 s, Infinity}, WorkingPrecision -> 30];
  N[m2 - m1^2]];
{#, v2[#]} & /@ {1/100, 4/100, 1/10}
(* -> 1.88659e-5, 3.02994e-4, 1.93542e-3 decades^2 (first order (s/ln 10)^2: 1.886e-5, 3.018e-4, 1.886e-3) *)
```
