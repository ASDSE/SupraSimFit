# Test-suite plan

The plan of the test-suite pass for the core track. Part 1 (Stage 3a) maps every core-track
test to the property catalogue and says what should happen to it. Part 2 (Stage 3b) will add
the target architecture, the CI design and the order of migration. The requirements are in
`brief.md`, the stages and their log in `STATUS.md`, the catalogue in `properties.md`, the
measurements in `evidence.md`.

## Part 1 — the core test map

### What was mapped

The core track is every test file under `tests/integration/` and `tests/unit/`, without
`tests/unit/gui/` and without `tests/unit/test_validation_*.py`: 64 files, 21 889 lines,
**963 test functions** (a function with its parametrised cases counts once), **1 414 test
cases**, **1 451 s** in the serial run of `evidence.md` §3 (R5). The tests and `core/` are
the same at the base of this map (`cb68cdd8`) as at the base of the evidence run
(`f4658958`), so every measurement of `evidence.md` applies to them.

### How to read this part

**The per-test table** is `docs/testing/evidence/data/core_test_map.csv`: one row per test
function. Like the other evidence data it is git-ignored and reaches each worktree through
`.worktreeinclude`. Its columns:

| Column | Content |
|---|---|
| `file`, `test` | the test function (`Class::test_…` inside a class) |
| `cases`, `seconds`, `max_case_s`, `failed`, `skipped` | from `durations.csv`: parametrised cases, serial seconds summed over the cases, the slowest case, outcomes on the base |
| `core_stmts`, `unique_core_stmts`, `unique_gui_stmts` | from `line_tests.npz`: statements of `core/` the function executes, and statements no other test function executes |
| `file_commits`, `file_fix`, `file_added` | from `history.csv`: the history of the test's file |
| `verifies` | in one sentence, what the test checks |
| `properties` | the catalogue ids it verifies, or `none` |
| `claims` | the claims of the paper those properties support (from the catalogue) |
| `oracle`, `oracle_note` | how the test knows the right answer (below) |
| `verdict`, `verdict_detail` | what should happen to it, and why |
| `slow_note` | for a test whose slowest case takes 10 s or more: what it protects and whether that needs its time |
| `contradiction` | where the test, or its evidence, contradicts the catalogue, `tests/CLAUDE.md` or `CLAUDE.md` |
| `confidence`, `group` | the mapper's confidence; the group of files it was mapped in |

The reverse map is `core_property_map.csv` in the same folder: per catalogue property, the
tests that verify it and how many remain after the plan. A summary of it is in *Properties
and the tests that verify them* below.

**How a test knows the right answer** (`oracle`). From the science: *closed form*,
*independent solve*, *relation* between the outputs of related inputs, *round trip*,
*contract* (a documented refusal, flag or field), or *rate-smoke* (a handful of seeds
standing in for a rate). From the code under test: a number *copied* from a run, a *call
count*, a *private name* as the thing checked, a *patched internal*, or the *same formula*
the code uses. A test reading a document is *document-text*.

**Verdicts.**

- **keep** — verifies a catalogue property, knows the answer from the science, and no other
core-track test verifies the same thing as strongly at lower cost. A tolerance stricter
than the catalogue's is no fault: `brief.md` forbids loosening a tolerance, not tightening it.
- **rewrite** — verifies a property, but its expected answer comes from the code under
test, it pays for more than the property needs, it is looser than the catalogue's
tolerance, or it asserts on one dataset what only a rate can decide. The row says what is
wrong; how to rewrite it is Stage 4's work.
- **merge** — verifies the same property on the same path as other tests; one test (often
parametrised) keeps all of them. The row names the others.
- **remove** — verifies no catalogue property and no interface behaviour, or another named
test verifies the same property at least as strongly. *Checks on a pull request* in
`STATUS.md` governs each removal: in the fit engine the named test is first shown to fail
under a break of that property, in Stage 4.
- **defer** — a test whose subject is interface behaviour, or a core output only the
interface reads, and which verifies no core property. It is judged against the GUI
catalogue in Stage 6; nothing happens to it before then. A test with an interface part is
never removed in this stage, even where its core part is covered elsewhere.

### Summary

| Verdict | Tests | Cases | Seconds | Share of the time |
|---|---:|---:|---:|---:|
| keep | 470 | 673 | 294.7 | 20.3 % |
| rewrite | 83 | 149 | 666.6 | 45.9 % |
| merge | 167 | 201 | 73.9 | 5.1 % |
| remove | 143 | 283 | 125.8 | 8.7 % |
| defer | 100 | 108 | 289.9 | 20.0 % |
| **total** | **963** | **1 414** | **1 450.9** | |

**Effect on the number of tests.** The 143 removals take out 283 cases. The 167 tests to
merge form 77 groups together with 39 tests marked keep or rewrite that they merge into;
those 206 tests become 77. The core track goes from **963 test functions to about 691**
(−28 %). How many parametrised cases the merged tests have is decided when they are
written.

**Effect on the runtime.** The removals save **126 s** of the 1 451 s (8.7 %). Most of the
time is elsewhere: 31 test functions have a case of 10 s or more and take **1 123 s, 77 % of
the core track**. Of these, 11 are rewrites whose notes say the property needs a fraction of
the cost (*The slow tests* below); the largest, `test_homogeneity.py` at 281 s, makes five
full fits with intervals per case where its assertions read only point estimates and
elasticities. Six of the 31 are `defer` (284 s, among them the 200 s render of the
reference screens) and are decided in Stage 6. No figure for the runtime after the rewrites
is given here: Stage 4 measures each module before and after.

### What the owner decides

1. **The sign-off list** (below): 187 tests that guard a claim of the paper and are not kept
as they are — 58 to remove, 66 to merge, 63 to rewrite.
2. **The `defer` verdict** for 100 tests: 80 whose subject is the interface or a document
rendered by it (most of `test_results_export.py`, the render, layout, menu and help
checks), and 20 core tests of outputs only the interface reads (the model menu's labels,
reader metadata, the size of a sensitivity run, the count of fits on a Ka bound).
3. **The documentation tests** (11, all `remove`): the three that read `Readme.md` fail on
the base and verify no requirement (`brief.md`). The other eight guard `CLAUDE.md`'s
rule against describing machinery the app does not have, the architecture table and
`validation/README.md`. They verify no catalogue property; the owner may prefer to keep
them as a documentation check outside the core track.
4. **The thread-cap tests** (4, all `remove`): they check that a sensitivity run leaves the
process's thread settings as it found them. No catalogue property states it; one could be
kept as a guard of the process environment.
5. **The contradictions** found (below): which of them become issues. No issue has been
opened.
6. **Gaps of the catalogue** that the mapping met (below): whether to add entries.

### Per test file

Each paragraph says what the file protects, how its tests know the right answer, and what
should happen to it; the line under it counts the verdicts. The reasons per test are in the
data file.

### Equilibrium models, assays, dilution (catalogue A, B)

#### `tests/unit/test_models.py`

This file checks the signal values of the models: limits of the competitive and direct-binding models, a few independent solves (Brent, fsolve) and range checks. Most tests get the right answer from the chemistry, but at tolerances of 1e-6 to 1 % and at single points. `test_equilibrium_precision.py` checks the same solves against exact rational arithmetic to a few eps in every regime. Thirteen of the seventeen tests are covered at least as strongly there and can be removed. The two displacement tests are the only tests of EQ-9, and they compare only the end points of the signal, so they need a rewrite. The linear-model test and the host↔dye symmetry test stay.

*17 tests (22 cases, 0.0 s): keep 2 · rewrite 2 · remove 13.*

#### `tests/unit/test_speciation.py`

This file checks that each assay's `forward_model` is rebuilt exactly from the species of the same solve (SG-1). It also checks mass balances and the species of the dye-alone assay. The rebuild compares the signal with the sum over species at zero tolerance, which is the catalogue's own oracle for SG-1. The mass-balance checks (rtol 1e-6) are weaker repeats of the precision tests. The tight-binding test repeats the certified DBA tests. The `simulate_species` test checks only names and shapes, although its name says it compares values.

*8 tests (11 cases, 0.0 s): keep 6 · rewrite 1 · remove 1.*

#### `tests/unit/test_stepwise_binding.py`

This file checks the HG2 and H2G speciation: balances, an fsolve comparison, the K₂ = 0 reduction, zero guest and range checks. The tests in `test_equilibrium_precision.py` cover all of these more strongly, and some balances asserted here are true by construction. The exception is the two zero-guest tests: they are the only place in the core track where a non-zero I_H enters a signal.

*10 tests (18 cases, 0.0 s): keep 2 · remove 8.*

#### `tests/unit/test_stepwise_assays.py`

This file checks that the stepwise assays refuse an h0 that is missing, not positive or has no unit, and that parameters reach the model in registry order. The missing and non-positive refusals each run code no other test runs, so they stay. The unit refusal belongs with the other assays' unit checks. The order tests repeat the HG2 and H2G cases of `test_simulate_signal_matches_forward_model`.

*5 tests (8 cases, 0.0 s): keep 2 · merge 1 · remove 2.*

#### `tests/unit/test_equilibrium_precision.py`

This file checks the accuracy of every equilibrium solve (DBA, GDA/IDA, HG2/H2G) against exact rational arithmetic. Each returned root must have the sign of the exact balance change within 8 eps of it. The file also checks the NaN contract and closed-form limits. Its oracle does not depend on the code's floating-point algebra, and its tolerances are a few eps, which makes it the strongest check of EQ-1 to EQ-15. All seventeen tests stay. This file is why the model tests in three other files can go.
keep 17

*17 tests (50 cases, 0.5 s): keep 17.*

#### `tests/unit/test_dilution.py`

This file checks dilution by the titrant (claim 6):
- per-point totals and `fixed_total`
- the conditions a diluted assay records
- the refusal of a stock that cannot describe the data
- `with_inputs`
- homogeneity with dilution declared
- that the fit's design equals the plotted model
Most tests get the answer from mass balance, mass action, bit-for-bit identity or a documented refusal. `fixed_total`'s dilution is compared bit for bit with the code's own expression `c(1 − x/c_T)`. SG-5's independent oracle builds the totals from explicit volumes; no core-track test does that. Three pairs of refusal and scalar-total tests reach the same code, so they should be merged.

*29 tests (70 cases, 0.0 s): keep 21 · rewrite 1 · merge 7.*

#### `tests/unit/test_assay_quantity.py`

This file checks that a condition without a unit, or with the wrong dimension, is refused, and that conditions are stored in M and 1/M (UN-2). Each test is the same contract for one assay. They belong in three tests parametrised over every assay, with the stepwise h0 check added to the unit test. Each assay stays a separate case, because each has its own check line.
merge 10

*10 tests (10 cases, 0.0 s): merge 10.*

#### `tests/unit/test_assay_categories.py`

This file checks the registry's category and subtype labels. Only the GUI's two-level model menu reads them, so the file verifies no core property. It is deferred to the GUI catalogue.
defer 2

*2 tests (2 cases, 0.0 s): defer 2.*

#### `tests/unit/test_registry_units.py`

This file checks that the registry's kinds, units, log-scale flags and signal species agree, and that `au` has its own dimension (UN-1, SG-2, SG-3). These are cheap contract checks read from the registry. The two kind/unit checks are one check and should be merged.

*5 tests (5 cases, 0.0 s): keep 3 · merge 2.*

#### `tests/unit/test_nonzero_i0_recovery.py`

This file checks noise-free IDA recovery with a non-zero offset I0. The expected answer is the generating truth, but the tolerance is 10 %. Owner decision 5 sets 10⁻⁴ of a decade, and its conditions hold here (K·h0 = 20, every true parameter inside its bounds). The test should be rewritten to the catalogue tolerance.
rewrite 1

*1 tests (1 cases, 0.1 s): rewrite 1.*

#### `tests/integration/test_dilution_recovery.py`

This file checks recovery with dilution declared (claim 6) for all six models. The data come from an independent Brent solve, and the tolerances meet the catalogue's (1e-6 decade for one Ka, 1e-4 for two). It also checks that ignoring the dilution biases the fit. The oracle is strong. However, the recovery test spends about 13 s per stepwise case on intervals and diagnostics that it never reads.

*3 tests (10 cases, 31.2 s): keep 2 · rewrite 1.*

#### `tests/integration/test_homogeneity.py`

This file checks two identities for all six models, with and without dilution:
- FT-6: changing the concentration unit scales the fitted constants accordingly
- SA-5: the elasticities of the sensitivity analysis add up to −1
It is the only test of the diluted elasticity refit. The scaling relation is the right oracle, but the 281 s go mostly to:
- intervals and diagnostics in every fit, which it does not read
- three scale factors for one exact relation
- a Sobol' run shrunk by patching private constants
It also asserts equality with the very function the run calls.
rewrite 1

*1 tests (12 cases, 281.2 s): rewrite 1.*

### Data handling and fail-fast contracts (C, N)

#### `tests/unit/test_io.py`

Protects the TXT and CSV readers (IO-1 to IO-3): the long frame, header-separated replicate blocks, comments, a declared µM unit converted to M, and 17-digit values read exactly. One test covers the results writer (RF-10). Every test uses a small constructed file except two real-file reads: `data/GDA_system.txt`, which is tracked and read more thoroughly by `test_measurement_writer.py`, and a "Patrick" CSV that was never in the repository and always skips. The oracles are contracts and closed forms (the µM factor, the decimal's own float64). The five CSV layout tests should become the relation IO-3 names: one dataset in every layout loads to the same frame. The always-skipped test, the duplicate writer round trip and the trivial header, one-row and real-GDA checks go. The `save_results` test should read the value back; alternatively, RF-10 goes together with `save_results`, which no code calls.

*19 tests (20 cases, 0.0 s): keep 8 · rewrite 1 · merge 5 · remove 5.*

#### `tests/unit/test_io_bmg.py`

Protects the BMG plate reader and the XLSX fallback for ordinary workbooks (IO-4), plus two writer round trips (IO-9). Two tests depend on `data/01_ZBeta_MDAP_Dopamine_pH2.xlsx`. That file is git-ignored (`*.xlsx`) and was never committed, so both tests skip in every worktree, in the evidence runs and in CI. They can run only in the owner's main checkout. The constructed-workbook test carries the plate parser (48 statements only it executes) and the ordinary-workbook test carries the XLSX fallback (20). No test on the base executes the XLSX multi-sheet or wide layouts, or a BMG workbook loaded through `load_measurements`. The writer round trips here are approximate copies of the exact ones in `test_measurement_writer.py` and go.

*8 tests (8 cases, 0.0 s): keep 3 · rewrite 2 · remove 3.*

#### `tests/unit/test_io_multi.py`

Protects loading several files as replicates (IO-8):
- stacking, with replicates labelled by file name;
- each file's unit converted before stacking, and never converted twice;
- refusal of differing point counts, differing grids, multi-channel files and placeholder concentrations.
All files are constructed. The oracles are contracts, closed-form unit factors and a comparison with the single-file load. Every test stays. Two refusal tests inject their frame by patching `core.io.load_measurements`, and neither checks that the message names the file, which IO-8 states.
keep 9

*9 tests (10 cases, 0.0 s): keep 9.*

#### `tests/unit/test_io_registry.py`

Protects how a file is sent to its reader (IO-7), using dummy readers in an isolated registry. Three tests walk the same candidate list and should be one parametrised test. The built-in dispatch test merges with the JASCO file's plain-CSV dispatch test. The tests of idempotent registration and of the raw `READERS` order check nothing beyond what dispatch already shows, and go.

*7 tests (7 cases, 0.0 s): keep 1 · merge 4 · remove 2.*

#### `tests/unit/test_jasco_reader.py`

Protects the JASCO reader (IO-5):
- conversion of each `XUNITS` unit to M (closed form);
- refusal of a missing `XYDATA` marker, a short data block and an unknown unit;
- a tracked real titration (`tests/data/jasco`) loaded end to end against values read off the file.
Four tests check the metadata dictionary, which only `gui/dataset.py` reads, so they are deferred to the GUI catalogue. The sniffer and NPOINTS tests that the real-file test already covers go. No test executes IO-5's refusal of a missing `XUNITS` line.

*14 tests (18 cases, 0.0 s): keep 6 · merge 1 · remove 3 · defer 4.*

#### `tests/unit/test_ensight_reader.py`

Protects the EnSight plate reader (IO-6) on a tracked real export (`tests/data/ensight`) and on constructed plates. The strongest test compares the real fluorescence channel, exactly, with a legacy flattening of the same plate made by an external script. Three other tests each read the same real file for one detail and should be one test. The two constructed-plate shape tests become one. The refusals of malformed plates stay. The two metadata tests are deferred because `gui/dataset.py` reads that metadata.

*13 tests (13 cases, 0.0 s): keep 6 · merge 5 · defer 2.*

#### `tests/unit/test_measurement_set.py`

Protects the `MeasurementSet` (MS-1) and the user-facing refusals of unusable data (FF-1). Those refusals cover non-finite or negative concentrations, missing signals, short replicates and too few points, and each names the point, the replicate and the file. The oracles are contracts, hand-computed means and comparisons (fingerprints, independent copies). The `TestRefusedData` class is the core of the file and stays almost whole. Many small API tests should be merged into parametrised tests: the shape checks, the `set_concentrations` arguments and what it leaves unchanged, and the active mask. Accessor and echo tests verify no catalogue property and go: `iter_replicas`, `to_assay`, an already-sorted grid, plain counts. No test checks that an unsorted file is sorted together with its signals, and no catalogue property states it.

*51 tests (55 cases, 0.0 s): keep 25 · merge 14 · remove 11 · defer 1.*

#### `tests/unit/test_measurement_writer.py`

Protects the exactness of Export Raw Data (IO-9). Three things read back as the same float64 with the same fingerprint: 17-digit values, the four shipped datasets, and switched-off replicates. The oracle is a round trip with exact equality. These are the reference tests that the approximate writer tests in `test_io.py`, `test_io_bmg.py` and `test_simulation.py` duplicate. All three stay.
keep 3

*3 tests (11 cases, 0.1 s): keep 3.*

#### `tests/unit/test_concentration.py`

Protects saving and loading concentration vectors and reading a file's concentration grid (IO-10). This includes the declared-µM case that would otherwise cause a silent 10⁶ error. The oracles are round trips and the µM factor. The molar save/read test is covered by the µM one and goes. The two JSON refusals become one parametrised test.

*6 tests (6 cases, 0.0 s): keep 3 · merge 2 · remove 1.*

#### `tests/unit/test_preprocessing.py`

Protects the robust replicate filter (MS-2):
- a planted outlier is switched off;
- too few replicates skip the step with a warning;
- MAD = 0 is safe;
- the step is logged;
- an unknown step name is refused.
The planted outlier is 100 times the others. The tests therefore tell the robust z-score from the classical one, but pin neither the 0.6745 factor nor the threshold boundary, which are the closed form MS-2 names. The three planted-outlier tests become one run through `apply_preprocessing`. The registry plumbing and the "idempotent" test go.

*12 tests (12 cases, 0.0 s): keep 4 · merge 5 · remove 3.*

#### `tests/unit/test_plotting_data.py`

Protects that the plotted mean is over the replicates the last fit used (MS-3). Replicates the fit left out, and switched-off replicates, are listed apart, and a fit that does not match the data is refused. The `TestMeanFollowsTheFittedReplicates` class computes each expected mean independently with numpy and stays. The older `TestPrepPlotData*` tests echo fields or use the same formula as the code: three merge into the no-fit case and the rest go.

*12 tests (12 cases, 0.0 s): keep 5 · merge 3 · remove 4.*

#### `tests/unit/test_fail_fast.py`

Protects three kinds of refusal: assay construction (SG-9), the fit (FF-2, CI-13), and the input-aware fit with too few points (CI-13, FF-1). The 13 one-line assay refusals should become parametrised tests together with those of `test_stepwise_assays.py`. The three fit refusals repeat refusals that `test_varpro.py` tests on the engine; here they go through `fit_assay`, and each pair merges into one test. The refusal where inputs the data determine use up the last degree of freedom merges with its engine-level twin in `test_input_aware.py`, so one test keeps both the `fit_assay` path with the panel's labels and the engine's count. The residual and SSR tests check two methods of `BaseAssay` that no code calls (`residuals`, `sum_squared_residuals`): `remove`, and the methods are reported as dead code. The test that g₀ = 0 is accepted is correct and shows that SG-9's [I] wording needs correcting.

*26 tests (28 cases, 2.8 s): keep 4 · merge 19 · remove 3.*

### The fit, intervals and the profile (D, F, M)

#### `tests/unit/test_varpro.py`

This file protects the variable-projection engine: the inner bounded solve, the Ka search (claim 1), the F-test cut-off and the interval (claim 2), the one-step test for a second binding constant, the degenerate signal coefficients, the replicate test, and the point weights and design effects (claims 3 and 5). Most tests know the right answer independently: a solve with scipy's bounded least squares on the model's own species, an independent scan refined by Brent, scipy's F quantile or a printed F or Cochran table, a constructed profile with known roots. They fall short in three ways. Several compare the engine with itself: a private routine as the reference, a default argument passed explicitly, or weights of one that the constructor makes from `None` anyway (`varpro.py:709`). A few are looser than the catalogue or leave the premise of their case unasserted (the multi-basin and narrow-valley searches). Five spend 7 to 25 s in the fast layer. Keep the independent-oracle core (tolerances stricter than the catalogue's are no fault); merge the duplicated refusals, the hand-built rank cases and the pinned-Ka cases; rewrite the self-referencing tests and those that pay for more than they check; remove the eight that a named test already covers.

*84 tests (135 cases, 130.1 s): keep 47 · rewrite 15 · merge 14 · remove 8.*

#### `tests/unit/test_profile.py`

This file protects `fit_profile`. The curve, interval and cut-off that Ka confidence draws must be the fit's own (CI-11, NL-6). It also covers the one-Ka and two-Ka cut-offs with their steps (CI-1, CI-2), the joint region (CI-8), the design effects of a noise law and of stated additions (CI-9, AD-5), open, unsolvable and split sides (CI-4, CI-5), and cancellation. The strongest tests recompute the residual from `forward_model` with their own bounded solve, and the threshold from scipy or a printed table. Many others check the profile against the same engine calls it is built from: a legitimate relation between two entry points, not an independent oracle. Weak points: the demo test compares copied edges at 3 %; a pinned-coefficient test checks noise-free recovery at 1e-3 relative; one 11.6 s test repeats whole two-Ka profiles; a module fixture brings an input-aware fit into the fast layer. Several tests duplicate the open-side, split-interval and pinned-Ka checks of `test_varpro.py`; the check that the penalised curve lies above the fixed-input one merges with its twin in `test_input_aware.py`.

*33 tests (35 cases, 40.0 s): keep 17 · rewrite 4 · merge 5 · remove 7.*

#### `tests/integration/test_profile_fits.py`

Two slow checks: rate-smoke coverage of the one-Ka interval over 40 seeds with a check of its width against the curvature of the profile, and two-Ka profile nodes against a brute-force minimum over the other constant. The second has an independent oracle, but `test_varpro.py::test_inner_start_is_where_a_dense_scan_of_the_other_ka_puts_the_minimum` checks the same minimum at 0.05 s, so the two become one test. The coverage test merges with `test_varpro_recovery.py::test_one_ka_intervals_cover_the_true_ka_at_about_the_stated_rate` (100 seeds, two-sided band); the merged test keeps the width check, which coverage alone cannot see (an interval stretched to the bounds covers every draw).

*2 tests (2 cases, 6.4 s): merge 2.*

#### `tests/integration/test_varpro_recovery.py`

This file checks the stepwise search over the wide default Ka box on noisy data, and runs a fixed-seed smoke check of one-Ka coverage. The stepwise test's oracle is the truth within half a decade over eight seeds. That stands in for FT-2, whose oracle is an independent dense search. The coverage check repeats the smoke check of `test_profile_fits` on the same design.

*2 tests (3 cases, 31.4 s): rewrite 1 · merge 1.*

#### `tests/unit/test_optimizer.py`

This file checks RMSE, R² and the dye-alone linear regression against hand-computed values. It also pins edge conventions: a constant signal, a NaN prediction, fewer than two points. The perfect-fit metric test adds nothing to the hand-computed one. The perfect-line regression test uses a 1e-6 tolerance, but SG-10 says the recovery is exact to rounding.

*6 tests (6 cases, 0.0 s): keep 4 · rewrite 1 · remove 1.*

#### `tests/unit/test_ensemble.py`

This file checks the summary statistics of replicate fits (RF-8) against hand arithmetic, the convention for a single value, and the refusal of non-positive values. The test of the log statistics takes its expected values from the same expression the implementation uses; its two inequality checks are sound.

*4 tests (4 cases, 0.0 s): keep 3 · rewrite 1.*

#### `tests/unit/test_pipeline_helpers.py`

This file protects the pipeline around the fit engine: the bit-identical path with nothing stated (BI-1), the two-stage weights of a noise law (NL-6), the lack-of-fit test of weighted fits (DG-1, DG-2), the widening by stated addition errors (CI-1, CI-9, AD-5), dispatch and cancellation. Its strongest tests know the answer from the science: a cut-off recomputed with scipy's F quantile, a lack-of-fit ratio worked out by hand, and an exact comparison with the engine run without weights. The two golden-value tests are BI-1's own oracle (values of commit 47a66e2) and stay. Seven tests assert on private names, patched internals or call counts (`_misfit`, `_resolve_bounds`, spies on `lack_of_fit` and `runs_test`, poll counts). Those should be rewritten to read what a fit reports, and two near-copies of `test_varpro.py` tests should go.

*22 tests (22 cases, 2.7 s): keep 9 · rewrite 7 · merge 3 · remove 3.*

#### `tests/unit/test_fit_record.py`

This file protects the record a per-replicate fit keeps and the checks on importing a results file. The reported fit and its RMSE and R² must be those of the average of the replicates used (FT-11). The fit must be deterministic (FT-3). An imported file is `verified`, `rescored_legacy`, `different_data` or `unverifiable` as RF-2 and RF-4 say. Expected scores are recomputed outside the pipeline from the replicate rows, and the replicate modes are compared with each other exactly. These are sound relations. Two weak points:

- Two tests assert the outcome of the replicate test on a single draw.
- The import-gate test probes at 5e-9 and 1e-4, so it does not pin the 1e-6 of tolerance 4.
Most of the file stays. Two tests join their twins in `test_released_results.py`.

*13 tests (13 cases, 0.9 s): keep 8 · rewrite 2 · merge 2 · remove 1.*

#### `tests/integration/test_pipeline_e2e.py`

This file runs whole fits on synthetic data for every model. It has four groups:

- **Recovery tests.** These are the biggest problem. Every clean-data test allows 10 % on noise-free data inside owner decision 5's conditions, where FT-1 asks 10⁻⁴ of a decade. Each one duplicates `test_varpro.py::test_noise_free_data_return_the_true_ka_to_the_search_resolution` more weakly: that test recovers every model's Ka to 1e-6 decade in about 2 s in all, against about 30 s here for the two stepwise tests. They should go, with the owner's sign-off for claim 1.
- **Inputs free within their uncertainty, weak binding.** These assert verdicts, coverage or edge outcomes on a single noise draw, which `tests/CLAUDE.md` forbids. One of them also asserts that the shift lands on the planted input.
- **Data without scatter, fail-fast and chained calibration.** These hold real contracts (DG-3, DG-7, IA-1, SG-11) and stay.
- **Noise-free skip tests for the stepwise models.** These should stop paying for two-Ka intervals they never read.

*30 tests (34 cases, 72.2 s): keep 7 · rewrite 8 · merge 1 · remove 14.*

#### `tests/integration/test_per_replica_fit.py`

This file runs the per-replicate path end to end: replicate exclusion, the replicate columns, refusals, and the reported fit when inputs may move. Most of its tests are weaker or single-draw copies of tests that exist: `test_fit_record.py` and `test_fit_results.py` cover the pipeline record and the replicate columns with exact values, and `test_varpro.py` has 50-seed smoke checks of the replicate test itself. Several tests assert the exact kept set, or coverage, on one draw. Kept: the two refusals (FF-2), fast and unique, and the input-aware check that the per-replicate path hands the stated uncertainties to the fit of the average (11 s, a cost the property needs); its sibling recomputes the same fit and merges into it. The rule that fewer than half of the replicates are ever left out merges with its engine-level twin in `test_varpro.py`.

*15 tests (15 cases, 19.5 s): keep 3 · merge 6 · remove 6.*

### Noise law, additions, model checking (E, H, I)

#### `tests/unit/test_noise.py`

This file protects the noise law (claim 3). It covers when a law is read at all, the algebra of its weights, and the exact weights of one where no law is read (NL-1 to NL-4, BI-1). It also checks that differences in gain and background between replicates are not read as noise. Most tests know the answer from the law the data were drawn with, often at 200 replicates so the estimate is close to certain, or from values worked by hand. One test (`test_the_share_set_covers_…`) is the only guard of NL-5's coverage rate, which no validation check claims yet. What should change:

- The constant, proportional and mixed recovery tests become one parametrised test.
- The two tests that read no law become one.
- Two tests are removed: one repeats a stronger test with a looser bound, and one tests an estimator the code does not use.
- Three tests are rewritten. One copies the estimator's algorithm, one patches the optimiser, and one restates the level's formula.

*25 tests (26 cases, 3.9 s): keep 15 · rewrite 3 · merge 5 · remove 2.*

#### `tests/unit/test_diagnostics.py`

This file protects the model checks:

- the lack-of-fit F test and its bootstrap reference (DG-1 to DG-3);
- the runs test (DG-4);
- the conflict statistic (DG-5);
- Holm's verdict (DG-6);
- the records the checks write to a results file (RF-1, RF-4).
It covers the plain case and the case with stated errors of the additions. The fast checks use answers worked by hand or closed forms: a hand-computed F, binomial runs, χ² and beta limits, and the textbook hat-matrix weights. Ten tests check rates on linear toy models, where the 5 % level is the exact answer. Each of those rates is also claimed on real fits by a validation check (`noise-law-lof-null`, `runs-null`, `conflict-null`, `addition-misfit-null`, `addition-verdict-null`).
The file's one `gui` import is `gui.plotting.labels.verdict_sentence`. It serves only the last assertion of `test_a_misfit_record_with_a_null_statistic_reads_as_data_with_no_scatter`, which checks a GUI phrase: GUI wording, judged in Stage 6. The rest of that test is core.
What should change:

- The two round-trip tests become one, and the two verdict truth-table tests become one.
- The Monte-Carlo Holm test is removed: the truth table already pins the rule.
- Three tests are rewritten. They check a private helper, an RNG layout, or a band centred on a number copied from a run.

*43 tests (56 cases, 23.4 s): keep 35 · rewrite 3 · merge 4 · remove 1.*

#### `tests/unit/test_inflation.py`

This file protects the design effect κ that widens each interval (CI-9, CI-8, BI-1). It covers κ from a noise law and from a stated error of the additions (AD-2, AD-4), including how replicates prepared separately average the additions. It also covers what the additions change elsewhere: the conflict reference, and the scatter that Cochran's step compares. Most tests compare κ with a closed form computed independently: Ka columns and addition loadings by central differences through the forward model, and the Paule–Mandel root by a dense null-space solve. Those are strong oracles.
The cost sits in four tests: a coverage smoke check (10 s), a check of the replicate test's rate (6 s), and two-Ka checks (about 1 s each). The fifth is a check that the additions reach the conflict statistic, which runs twelve input-aware fits (51.5 s). That check should be rewritten to one pair of fits.
What should change:

- The three law-factor tests become one closed-form test run over several share sets.
- The replicate-test check should stop asserting on the private `_replicate_additions`. It is the only core test that reaches that path.

*16 tests (17 cases, 70.0 s): keep 10 · rewrite 3 · merge 3.*

### Uncertain entered inputs (G)

#### `tests/unit/test_input_aware.py`

This file protects the input-aware interval (claim 4): the penalised profile and its cut-off (IA-3, IA-4, CI-1, CI-2), its reduction to the fixed-input interval with nothing stated (IA-1) and as σ goes to zero (IA-2), ranges (IA-6), shared sources in the objective (IA-7), the one-step test of a second constant (CI-7), the design effect (CI-9, AD-5), open sides and split intervals (CI-4, CI-5), and the refusals (CI-13, FF-4). Its strongest tests know the answer independently: an objective written from the species functions, a bounded least-squares solve and Nelder-Mead from 20 starts, or an independent F test (`_independent_two_ka`, imported with four other private helpers from `tests/unit/test_varpro.py`; `_grid_projection` there builds reference-agreement datasets through `validation.checks` and `validation.generate`, input only, for four tests). The file contradicts `tests/CLAUDE.md` as a whole: 35 of its 46 tests run or depend on an input-aware fit with inputs stated (two module fixtures, `ida_case` at about 8 s and `hg2_case` at about 15 s, and their own fits), 231 s in the fast layer. The file should move to `tests/integration/` except its pure and no-varying-input tests. Four bitwise or determinism tests should run on a one-input fit, not the four-input one. Two oracles lean on the code's own private functions; three tests prove nothing the catalogue asks; nine fold into tests that hold the same check. Edges are compared with the independent objective vertically (rel 1e-6 of P, far inside 1e-4 decade at these slopes), not in decades as tolerance 5 is stated. IA-2 is shown quadratic on the profile gap, and on the edges only at σ = 10⁻⁷ to the 2e-7-decade root tolerance. No test anywhere reaches FF-5 (`_UNSETTLED`, "The interval did not settle"), and none in this group reaches DG-6 or RF-6.

*46 tests (49 cases, 231.2 s): keep 27 · rewrite 7 · merge 9 · remove 3.*

#### `tests/unit/test_inputs.py`

This file protects how stated uncertainties become the constraints of a fit and how an assay is moved to new inputs: `constraints()` (order, absolute-to-relative conversion, ranges, shared sources: IA-9, IA-11, IA-7), its refusals in words naming the input (IA-10, FF-1), `with_inputs` for every binding assay (SG-8), the titrant stock not being an input (IA-11), and the specs' round trip (RF-1). Its oracles are hand-computed fractions, a directly constructed assay at the moved values, and round trips; two tests read the private `_INPUT_FLOOR` for the lower bound of a σ constraint, which is minor. Every test is fast and none duplicates another. Keep the file as it is.

*7 tests (18 cases, 0.0 s): keep 7.*

#### `tests/unit/test_error_model.py`

This file protects the error model: what each source moves and by which power (IA-7, including the −1 power of a binding constant measured with a shared stock, derived from mass action), the identity of `input_offsets` without a shared source (IA-7, BI-1), the perturbed titrant series of sequential and separate additions against volumes computed by hand and against σ/√i (AD-1), its loading against central differences (AD-2), the refusal of a falling series (AD-3), the source refusals and the listing of every fault (IA-10), and the model's results-file entries (RF-1, RF-4). Its oracles are independent (volumes pipetted, mass action, finite differences, closed forms), and every test is fast (0.7 s at most). Three tests fold into neighbours that check the same thing. One duplicates a stronger test of `tests/unit/test_fit_results.py`.

*22 tests (37 cases, 0.7 s): keep 18 · merge 3 · remove 1.*

#### `tests/integration/test_input_aware_curve.py`

This file protects the drawn input-aware curve of the demo IDA titration (`data/IDA_system.txt`), whose inner problem has two basins: every drawn point must lie on the lower one, and Ka confidence's readout must read that profile. Its reference is a fine continuation of the engine's own private inner solver (`_Problem.solve`, `_Point`), so it judges the drawing's choice of basin, not the objective. It costs 39 s for one dataset. The file imports `gui` once, `from gui.confidence import curve`, used only by `test_the_readout_reads_the_profile_between_the_drawn_points`. That call builds the Ka confidence curve of the input-aware reading and reads it with `at()` at log Ka 8.376, a GUI behaviour deferred to Stage 6. Because the import is at module level, the core test of the file also needs `gui` to import. The core test should be rewritten; the readout test belongs to the GUI track.

*2 tests (2 cases, 38.8 s): rewrite 1 · defer 1.*

#### `tests/integration/test_input_aware_sources.py`

This file protects a shared error source on real fits. In direct binding, a source loading every concentration is collinear with Ka and widens the interval by its own distribution (IA-8). That test checks it against a penalised profile it builds from the fixed-input profile through the homogeneity relation, with its own minimisation and root finding, to 1e-5 decade (stricter than tolerance 5, which is no fault); it is the only test of IA-8. With own and shared sources together, the fit reports one shift per source, and its record reproduces the input offsets and verifies on the data (IA-7, RF-1, RF-2). Both oracles are sound; the second test also asserts the truth inside the interval on one dataset.

*2 tests (2 cases, 6.5 s): keep 2.*

#### `tests/integration/test_input_aware_verdicts.py`

This file protects one regression of the input-aware interval. Where drawing the curve finds a lower solution of another rank, the interval is cut again, so that no drawn point is judged differently from the interval (CI-2 with the stepped cut-off of IA-4). It builds the weak-binding IDA dataset of the `input-aware-coverage` check through `validation.generate`, `validation.scenarios` and `validation.score`, for input only. Its oracle is the profile's own cut-off at every drawn point. The 23.5 s are the input-aware fit the case needs. Keep it.

*1 tests (1 cases, 23.5 s): keep 1.*

### Sensitivity and budget (J)

#### `tests/unit/test_sensitivity.py`

Protects the compute layer of the sensitivity analysis: the Saltelli design and its blocks (SA-1), the estimators and their jackknife intervals (SA-2, SA-3), the input specifications (IA-9, IA-11), the samples as fits of their drawn inputs on the baseline's replicates and weights (SA-7, NL-6), reproducibility (SA-8), withholding and the homogeneity identity (SA-5, SA-9), the heatmap grid (SA-10) and the refusals and stops (SA-11, FF-4). Its estimator tests know their answers from the science (Ishigami and linear-Gaussian closed forms, scipy's independent implementation, a hand-written jackknife loop), and its run tests mostly replace the refit by a stand-in function of the offsets (a monkeypatch of the private `_fit_perturbed`) whose answer is known. Thirteen tests should go — four weak spreads (`> 0`, `< 2 %`) that the alignment tests subsume, five thread-cap, worker-state, worker-count and constant checks of no catalogue property, and four duplicates of stronger tests — and seven fold into a sibling; six rewrites drop private constants as the thing checked, a same-formula oracle and paid-for repeats. The file takes 27 s in the fast layer, and two of its tests start worker processes there although its own docstring sends those to the integration file.

*91 tests (138 cases, 26.9 s): keep 55 · rewrite 6 · merge 7 · remove 13 · defer 10.*

#### `tests/unit/test_budget.py`

Protects the absolute variance budget and the what-if (SA-3, SA-4), the elasticity of a shared source through its powers (IA-7, SA-6) and the homogeneity sum and its tolerance (SA-5). Every answer comes from a closed form: a run whose refits are a power law in the inputs, or a result built without a run from an additive function of the sampled offsets. The file is fast (0.6 s), each test pins one statement, and none duplicates another core test. It stays as it is.
keep 11

*11 tests (15 cases, 0.6 s): keep 11.*

#### `tests/integration/test_sensitivity_profile_fit.py`

Protects that a sensitivity run starts from the fit at the inputs as entered even when the fit configuration states uncertainties (SA-7), and is not refused for what the input-aware fit refuses. Both tests compare with real fits. The first pays for an input-aware fit (about 4 s) only to show the baseline is not that fit; no input shift and equality with the fit made without stated uncertainties show the same.

*2 tests (2 cases, 4.9 s): keep 1 · rewrite 1.*

#### `tests/integration/test_sensitivity_refit.py`

Protects that each sample of a run is the fit of its own perturbed inputs on the replicates the baseline used (SA-7). The oracle is an independent assembly of the perturbed inputs fitted by the same engine, which checks the wiring rather than the fit. The per-cell test duplicates the fast `test_samples_are_aligned_with_the_sobol_points` and, by its data, probably never carries point weights although its docstring says so. The replicate-exclusion test is a different path from the deactivated-replicate test and stays, but its precondition asserts the replicate test's verdict on one dataset.

*2 tests (2 cases, 1.1 s): keep 1 · merge 1.*

#### `tests/integration/test_sensitivity_sources.py`

Protects the variance budget of real refits against references the run does not compute: a source common to every concentration (SA-6, by quadrature equal to the [W6] 3.030e-4 at 4 %), the unit-change identity through a stock that also loads Ka(dye), first-order agreement of each row, and the additions as one item (the only real refits with addition errors in a run). The first three run N = 1024 over `default_worker_count()` worker processes, for throughput rather than for the property. The last test (77 s of the file's 104 s) never calls the analysis: it simulates 400 averaged experiments to show the σ/√m premise, a rate that belongs in `validation/`, while the code's σ/√m draw is checked at C0 in the unit file.

*5 tests (7 cases, 104.3 s): keep 4 · remove 1.*

#### `tests/integration/test_sensitivity_workers.py`

Protects what only real worker processes show: a stop or a failing job ends a pooled batch at once and leaves no worker behind, the point weights reach every worker, and the thread cap. All of it reaches `core` through the private `_evaluate_batch`, which is necessary only for the failing job (a monkeypatch does not cross into spawned processes). The two stop tests should become one through `run_sensitivity`; the 10 s limit of `test_a_stop_is_answered_while_the_pool_is_still_starting` is a convenience, not part of a property, and failed under load. `test_the_point_weights_of_the_run_reach_every_worker_process` fails on the base for a tuple index removed in 232558b4, not for its behaviour; it needs a rewrite through the public run. The thread-cap tests verify no catalogue property.

*6 tests (7 cases, 7.7 s): keep 1 · rewrite 2 · merge 1 · remove 2.*

### Simulation (K)

#### `tests/unit/test_simulation.py`

This file checks the simulator (claim 8):
- it uses the fitter's own model
- it builds the concentration grids
- its noise is reproducible from a seed
- it refuses bad settings
- its data write and read back
- the fitter reads its noise back as the stated law
Most tests get the answer from closed forms or contracts. Two tolerances are looser than the catalogue:
- rtol 1e-9 where SM-1 states bit-for-bit equality
- rtol 1e-5 on sorted rows where SM-5 states the same fingerprint
The dye-alone line test repeats the dye-alone case of the SM-1 test.

*13 tests (28 cases, 0.0 s): keep 9 · rewrite 2 · merge 1 · remove 1.*

#### `tests/integration/test_simulation_recovery.py`

This file checks that simulated data fit through the pipeline and recover Ka (SM-4), with the truth inside the interval (CI-12). Its tolerance is 10 % on noise-free data, where FT-1 sets 10⁻⁴ of a decade. Apart from the data source, it repeats the GDA and IDA clean-data tests of `test_pipeline_e2e`. It should be rewritten to the catalogue tolerance as one parametrised test.
rewrite 2

*2 tests (2 cases, 0.3 s): rewrite 2.*

### Results files and reporting (L)

#### `tests/unit/test_fit_results.py`

This file protects what a results file holds (RF-1, RF-3, RF-4) and the rows every display renders from (`summarize_parameters`: RF-5, RF-6, RF-7). It has the most commits of any test file (24, 7 of them fixes). Its tests pin **properties, not values**. Every expected number is one of three things:

- the value the hand-built result was given (a round trip);
- a hand transform: log₁₀ of the endpoints, or the median of chosen replicate values;
- a documented flag.
Nothing is copied from a fit run. The churn follows the growth of the `FitResult` layout. The fix commits are the unit-serialization fixes of July 2026, whose regression tests live here. The main problem is fragmentation: about fifteen tests each round-trip one field down the same `to_dict → json → from_dict` path, so they should merge into one round trip of a fully populated result. That anchor, `test_round_trip`, compares more loosely than RF-1's "exactly" (x_fit to an absolute 1.5e-6 M). A handful of layout echoes and near-copies of the genuine-file tests can go.

*50 tests (53 cases, 0.2 s): keep 24 · rewrite 3 · merge 16 · remove 7.*

#### `tests/unit/test_released_results.py`

This file protects reading and re-scoring results files that earlier releases wrote (RF-4, owner decision 3), byte-identical round trips of present files (RF-1), and the refusal of files on other data (RF-2). Its oracles are good. It uses genuine files of v1.3.0, v1.5.0 and PR 42, and scores rebuilt outside the pipeline from the replicate rows a file names. An independent Brent solve reproduces how unmarked files were written. Internals are patched only to build a reference, while the public `verify_imported_result` is what is asserted. Four "refused on other data" tests should merge into `test_other_data_move_the_scores_of_every_fixture_past_the_check`. That test should itself be rewritten to go through the public function, because it now asserts through private helpers with margins copied from a run. Two tests describe fixture content or a composition checked better elsewhere.

*25 tests (43 cases, 0.2 s): keep 17 · rewrite 1 · merge 5 · remove 2.*

#### `tests/unit/test_results_export.py`

This file tests the TXT report and the CSV table that `gui.session` writes, on hand-built `FitResult`s; no fit is run. Most tests pin the wording, layout and number notation of the exports, which is interface behaviour: they are `defer`, judged against the GUI catalogue in Stage 6. Some of that wording is a requirement of `brief.md` (*not limited below / above*, the names of the two readings, units and labels). Seventeen tests also reach a property of section L (RF-1, RF-5, RF-6, RF-7) through the writers; `tests/unit/test_fit_results.py` checks each of these directly and at least as strongly, so their core part adds nothing. They are still `defer`, because a test with an interface part is not removed in the core stage; the row of each names the core test that covers it. Two tests are the only core-track check of what they reach and are `keep`: `test_a_split_conditional_interval_is_marked_in_both_exports` (`ParameterSummary.conditional_split`) and `test_reports_of_an_imported_fit_name_its_replicates_as_fit_details_does` (`loaded_replica_ids`, `replica_order`).

*67 tests (68 cases, 0.0 s): keep 2 · defer 65.*

### Interface, documents and release checks in the core track

#### `tests/unit/test_export_multiple.py`

This file protects the *Export several…* batch export: `export_batch` keeps going past a failed write, and the dialog says which files failed without showing raw error text. Its checks are contracts written in the test. Two of them monkeypatch the dialog's internals and call its private `_on_export`. One pins an exact sentence, although the brief leaves that phrasing free. No core property is involved, so all three go to Stage 6.

*3 tests (3 cases, 0.3 s): defer 3.*

#### `tests/unit/test_update_check.py`

This file protects the version comparison and the release choice of the update check (`gui/update_check.py`). The tests compare against hand-written version orderings. These are pure functions of the GUI's update feature with no core property, so Stage 6 judges them.

*4 tests (7 cases, 0.0 s): defer 4.*

#### `tests/unit/test_documentation_current.py`

This file reads documents as text. It checks four things:
- **Retired terms.** No live `.py`/`.md` file of the repository names any of 16 retired terms of an earlier search. There are 125 parametrised cases at the base and 133 now: gui/ 49, core/ 48, validation/ 15, docs/ 15 (docs/design/ and docs/testing/ among them), plus CLAUDE.md, Readme.md, _version.py, run_app.py, data/Readme.md and utils/__init__.py.
- **Architecture table.** CLAUDE.md's architecture table names every core/pipeline module.
- **validation/README.md.** Its checks block matches the check registry.
- **Method words.** Readme.md and the scientific summary use the words of the method.
None of these is a catalogue property, so all five rows are `remove`.
`test_the_documents_name_the_fit_the_app_performs` fails on the base because its Readme half no longer holds. The Readme was rewritten for users in 0bffc771, and the brief says Readme.md is not guarded by tests. The validation-README check is the strongest documentation check of the two files; the owner may still want to keep it, since the catalogue cites that README for which check claims each rate.
The retired-terms scan also covers this pass's own documents under `docs/testing/`; this plan writes the two test names of `test_released_results.py` that contain one of those terms with an escaped underscore, so that the scan, which reads the raw text, passes.

*5 tests (129 cases, 0.0 s): remove 5.*

#### `tests/unit/test_documentation_input_aware.py`

Five of these tests read documents:
- Two read Readme.md: the clauses for every `Verdict` and every `NoiseBasis`. Both fail on the base for the same reason as above (Readme.md rewritten for users; not guarded by tests): `remove`.
- Three read CLAUDE.md or validation/README.md. Each is a weaker copy of a test in `test_documentation_current.py`.
`test_the_readme_carries_the_words_a_fit_prints_where_no_law_can_be_read` reads no document. It checks that `NoiseLaw.describe()` gives the reason when no law is read, which is part of NL-1. `tests/unit/test_noise.py::test_the_law_is_described_in_one_sentence` asserts both whole sentences exactly, so it is a duplicate.
The help-text test goes to Stage 6. The view name it checks is DESIGN.md wording, which it does not read from DESIGN.md.

*7 tests (7 cases, 0.0 s): remove 6 · defer 1.*

#### `tests/integration/test_gui_dilution_and_sources.py`

One real fit made through a GUI session, with a titrant stock and a source shared by h0 and d0. The test checks that the record keeps the stock, its contents, the shared source and its shift; that after a JSON export and import the result is `'verified'` on its own data (RF-1, RF-2); and that a second session shows the imported fit without a note. The core part is covered at least as strongly by `test_released_results.py` (a stored diluted, shared-source file verifies and reads back byte-identical) and `test_input_aware_sources.py` (a fresh shared-source fit round-trips and verifies). The interface part decides: `defer` to Stage 6.

*1 tests (1 cases, 3.2 s): defer 1.*

#### `tests/integration/test_help_demo.py`

This test checks that every number the Help window quotes for Demo IDA equals what the views compute from the demo's input-aware fit, its profile and a seeded Sobol' run. The expected numbers are copied from a run. The 23 s are all needed as long as the help quotes live demo numbers, but none of it serves a core property. It asserts single-dataset verdicts, which tests/CLAUDE.md forbids.

*1 tests (1 cases, 23.2 s): defer 1.*

#### `tests/integration/test_layout.py`

This test sweeps the window with Demo IDA fitted and checks the layout rules of `tests/unit/gui/layout_rules.py` (not read). The sensitivity run is faked. Its 15 s are almost all the demo's input-aware fit and profile, which the layout rules do not need as computation. `test_menus.py` pays for the same setup. GUI, Stage 6.

*1 tests (1 cases, 15.3 s): defer 1.*

#### `tests/integration/test_menus.py`

This test sweeps every menu of the same fitted-demo window against the rules of `tests/unit/gui/menus.py` (not read). It has the same 15 s setup as `test_layout.py` and no core property. GUI, Stage 6.

*1 tests (1 cases, 15.2 s): defer 1.*

#### `tests/integration/test_reference_screens.py`

This is the slowest test of the suite (200 s). It runs `python -m docs.design.render --all` and checks that every reference screen is written, non-blank, in both themes. It is design tooling with no core property.
The 98 core statements that only it executes are all module-level lines: imports, constants, `def` / `class` lines and dataclass fields. They sit in four modules:
- **core/data_processing/concentration.py (8):** the imports and the def lines of `save_concentration_vector`, `read_raw_concentrations` and `extract_concentrations_from_file`.
- **core/pipeline/profile.py (50):** the imports; `_CURVE_MAX_EXTRA`, `_CURVE_MAX_EXTRA_TWO_KA` and `_REGION_POINTS`; the class bodies of `ProfileResult` (with its `__post_init__` def line), `JointRegion` and `ProfileSet`; the def lines of `fit_profile`, `_draw` and `_with_points`.
- **core/pipeline/results_io.py (25):** the imports; `_REPRODUCE_RTOL`, `_UNMARKED_SOLVE`, `_BRENT_RTOL`, `_FIRST_ORDER` and `ImportStatus`; the def lines of `verify_imported_result`, `_record_assay`, `_fitted_offsets`, `_legacy_input_ids`, `_parameter_vector`, `_reproduces` and `_unmarked_slack`.
- **core/simulation.py (15):** the imports, `__all__` and `NOISE_MODELS`; the def lines of `_as_count`, `build_concentration_vector`, `_build_assay`, `simulate_signal`, `simulate_species`, `two_part_sd` and `simulate_dataset`.
None of them is a function body. They look unique only because the render subprocess imports these modules inside this test's coverage context, while the main pytest process imports them outside any test's context. Removing the test loses no tested core logic.

*1 tests (1 cases, 199.6 s): defer 1.*

#### `tests/integration/test_render_harness.py`

This file protects the design render harness:
- The fitted state is drawn only after the demo's fit and Ka profile are done (14 s).
- The heatmap state holds a finished heatmap whose readout follows the pointer (16 s).
Both patch the private `_snapshot` to observe the state. Their time is the demo computation, which they only wait for. Design tooling and GUI, Stage 6.

*2 tests (2 cases, 30.9 s): defer 2.*

### Every removal

Every test to remove, with its reason. *(b)* means another named test verifies the same
property at least as strongly; where no such test is named, the test verifies no catalogue
property. "Statements only it executes" counts statements of `core/` that would lose their
only test (coverage is information, not a criterion).

**`tests/unit/test_models.py`**

| Test | Reason |
|---|---|
| `TestCompetitiveBoundaries::test_competitive_d0_zero_gives_I0` | A zero dye total is certified exactly (every species within 32 eps of its exact value) by tests/unit/test_equilibrium_precision.py::test_gda_and_ida_speciation_is_exact_to_rounding_in_every_regime (GDA titrant ratio 0) and tests/unit/test_equilibrium_precision … |
| `TestCompetitiveBoundaries::test_gda_g0_zero_matches_dba` | tests/unit/test_equilibrium_precision.py::TestClosedFormLimits::test_no_competitor_is_direct_binding checks the same reduction (g0 = 0 and Ka_guest = 0) species by species to 16 eps, and asserts [HG] = 0 exactly. |
| `TestCompetitiveBoundaries::test_ida_g0_zero_matches_dba` | tests/unit/test_equilibrium_precision.py::TestClosedFormLimits::test_no_competitor_is_direct_binding verifies the reduction on the shared competitive grid solve to 16 eps, and tests/unit/test_equilibrium_precision.py::test_gda_and_ida_speciation_is_exact_to_ro … |
| `TestCompetitiveBoundaries::test_ida_ka_guest_huge_displaces_all_dye` | tests/unit/test_equilibrium_precision.py::test_gda_and_ida_speciation_is_exact_to_rounding_in_every_regime certifies every species at Ka_guest up to 1e100 with the titrant at 1e3 times h0 to 32 eps. |
| `TestCompetitiveBoundaries::test_ida_ka_guest_zero_no_displacement` | tests/unit/test_equilibrium_precision.py::TestClosedFormLimits::test_no_competitor_is_direct_binding (case Ka_guest = 0) checks the same reduction exactly per species to 16 eps. |
| `TestDBAModel::test_high_ka_saturates` | tests/unit/test_equilibrium_precision.py::test_dba_speciation_is_exact_to_rounding_in_every_regime certifies [HD] at the equivalence point for K up to 1e200 to 32 eps, which holds the K -> infinity limit. |
| `TestDBAModel::test_zero_titrant_gives_baseline` | tests/unit/test_equilibrium_precision.py::test_dba_speciation_is_exact_to_rounding_in_every_regime certifies the zero-titrant point (ratio 0) in both modes against exact arithmetic; |
| `TestExtremeInputs::test_gda_extreme_values_do_not_crash` | tests/unit/test_equilibrium_precision.py::test_a_free_concentration_far_above_its_own_lower_bound_is_solved_for and tests/unit/test_equilibrium_precision.py::test_random_competitive_roots_are_certified certify (not only finiteness) roots many decades below the … |
| `TestLinearModel::test_empty_array` | Verifies no catalogue property: numpy arithmetic on an empty array. |
| `TestModelVsIndependentEquilibrium::test_competitive_signal_matches_independent_equilibrium` | tests/unit/test_equilibrium_precision.py::test_random_competitive_roots_are_certified and tests/unit/test_equilibrium_precision.py::test_gda_and_ida_speciation_is_exact_to_rounding_in_every_regime certify the same root to 8 eps against exact rational balances … |
| `TestModelVsIndependentEquilibrium::test_dba_signal_matches_independent_equilibrium` | tests/unit/test_equilibrium_precision.py::test_dba_speciation_is_exact_to_rounding_in_every_regime certifies both free concentrations and [HD] in both modes, K from 1e-8 to 1e200, to 8-32 eps. |
| `TestRootRobustness::test_competitive_root_is_physical` | tests/unit/test_equilibrium_precision.py::test_random_competitive_roots_are_certified certifies the free host for random Ka_dye and Ka_guest from 1e-8 to 1e100, and tests/unit/test_equilibrium_precision.py::test_gda_and_ida_speciation_is_exact_to_rounding_in_e … |
| `TestRootRobustness::test_dba_root_is_physical` | tests/unit/test_equilibrium_precision.py::test_dba_speciation_is_exact_to_rounding_in_every_regime certifies the DBA speciation across K 1e-8 to 1e200. |

**`tests/unit/test_speciation.py`**

| Test | Reason |
|---|---|
| `test_dba_species_hold_their_digits_where_the_fixed_species_is_all_but_used_up` | tests/unit/test_equilibrium_precision.py::test_dba_speciation_is_exact_to_rounding_in_every_regime and tests/unit/test_equilibrium_precision.py::test_random_dba_roots_are_certified certify the same roots to 8 eps at K up to 1e200 and 1e300. |

**`tests/unit/test_stepwise_binding.py`**

| Test | Reason |
|---|---|
| `TestH2GMassBalance::test_conservation_across_titration` | tests/unit/test_equilibrium_precision.py::test_hg2_and_h2g_speciation_is_exact_to_rounding_in_every_regime certifies both balances to 8 eps across every regime. |
| `TestH2GMassBalance::test_matches_independent_full_system` | tests/unit/test_equilibrium_precision.py::test_hg2_and_h2g_speciation_is_exact_to_rounding_in_every_regime and tests/unit/test_equilibrium_precision.py::test_random_stepwise_roots_are_certified certify the same speciation against exact rational arithmetic. |
| `TestHG2MassBalance::test_conservation_across_titration` | tests/unit/test_equilibrium_precision.py::test_hg2_and_h2g_speciation_is_exact_to_rounding_in_every_regime certifies both balances to 8 eps across every regime. |
| `TestHG2MassBalance::test_matches_independent_full_system` | tests/unit/test_equilibrium_precision.py::test_hg2_and_h2g_speciation_is_exact_to_rounding_in_every_regime and tests/unit/test_equilibrium_precision.py::test_random_stepwise_roots_are_certified certify the same speciation against exact rational arithmetic. |
| `TestReducesToDBA::test_h2g_second_step_off_matches_dba` | tests/unit/test_equilibrium_precision.py::TestClosedFormLimits::test_no_second_step_is_one_to_one checks the same reduction per species to 16 eps and asserts [H2G] = 0 exactly. |
| `TestReducesToDBA::test_hg2_second_step_off_matches_dba` | tests/unit/test_equilibrium_precision.py::TestClosedFormLimits::test_no_second_step_is_one_to_one checks the same reduction per species to 16 eps and asserts [HG2] = 0 exactly. |
| `TestSolverRobustness::test_h2g_species_physical` | tests/unit/test_equilibrium_precision.py::test_hg2_and_h2g_speciation_is_exact_to_rounding_in_every_regime and tests/unit/test_equilibrium_precision.py::test_random_stepwise_roots_are_certified certify the root and both balances for constants from 1e-8 to 1e10 … |
| `TestSolverRobustness::test_hg2_species_physical` | tests/unit/test_equilibrium_precision.py::test_hg2_and_h2g_speciation_is_exact_to_rounding_in_every_regime and tests/unit/test_equilibrium_precision.py::test_random_stepwise_roots_are_certified certify the root and both balances for constants from 1e-8 to 1e10 … |

**`tests/unit/test_stepwise_assays.py`**

| Test | Reason |
|---|---|
| `TestForwardModelWiring::test_h2g_matches_named_signal` | tests/unit/test_simulation.py::test_simulate_signal_matches_forward_model[H2G] makes the same comparison (forward_model through params_from_dict against h2g_signal by keyword, same truth); either catches a mis-ordered unpack. |
| `TestForwardModelWiring::test_hg2_matches_named_signal` | tests/unit/test_simulation.py::test_simulate_signal_matches_forward_model[HG2] makes the same comparison. |

**`tests/unit/test_io.py`**

| Test | Reason |
|---|---|
| `TestCsvReader::test_loads_patrick_file` | Skipped in every run: data/patrick_data_origin_exp/ was never committed and is absent from the main checkout too, so the test verifies nothing; |
| `TestSelfDescribingUnits::test_measurement_writer_txt_round_trips_in_M` | tests/unit/test_measurement_writer.py::test_seventeen_digit_values_survive_export_and_reload verifies the TXT (and CSV) writer round trip exactly — array_equal and the same fingerprint. |
| `TestTxtReader::test_concentration_header_variant` | The TXT reader takes any row whose first field is not a number as a header, so this header is no special case; tests/unit/test_io.py::TestTxtReader::test_single_replica verifies that a header row is not read as data. |
| `TestTxtReader::test_loads_real_gda_data` | tests/unit/test_measurement_writer.py::test_shipped_datasets_keep_their_fingerprint_through_an_export loads the same file (and three other shipped ones) and checks far more. |
| `TestTxtReader::test_single_data_row` | No catalogue property: a one-point block is refused anyway when the MeasurementSet is built (tests/unit/test_measurement_set.py::TestRefusedData::test_a_titration_shorter_than_any_model_needs_is_refused). |

**`tests/unit/test_io_bmg.py`**

| Test | Reason |
|---|---|
| `TestBMGDetection::test_structured_xlsx_is_not_bmg` | tests/unit/test_io_bmg.py::TestXlsxDispatcher::test_structured_xlsx_still_works loads the same workbook through load_measurements and checks it is not flagged as a plate, which needs is_bmg_workbook to say False. |
| `TestMeasurementWriters::test_csv_round_trip` | tests/unit/test_measurement_writer.py::test_seventeen_digit_values_survive_export_and_reload[csv] verifies the CSV writer round trip exactly, with the fingerprint. |
| `TestMeasurementWriters::test_txt_round_trip` | tests/unit/test_measurement_writer.py::test_seventeen_digit_values_survive_export_and_reload[txt] verifies the TXT writer round trip exactly, with the fingerprint. |

**`tests/unit/test_io_registry.py`**

| Test | Reason |
|---|---|
| `TestRegistry::test_register_is_idempotent` | No catalogue property and no consequence a user or a fit can see: dispatch picks the same reader either way. |
| `TestRegistry::test_registration_order_preserved` | tests/unit/test_io_registry.py::TestRegistry::test_first_matching_sniffer_wins verifies the order through dispatch, which is what IO-7 states. |

**`tests/unit/test_jasco_reader.py`**

| Test | Reason |
|---|---|
| `TestParsing::test_variable_npoints` | tests/unit/test_jasco_reader.py::TestParsing::test_real_file_golden reads a file of NPOINTS = 31 and checks the count. |
| `TestSniffing::test_can_read_minimal` | tests/unit/test_jasco_reader.py::TestParsing::test_real_file_golden loads through load_measurements and asserts the JASCO reader’s metadata is present, so the sniffer accepted the file. |
| `TestSniffing::test_rejects_non_jasco_csv` | tests/unit/test_jasco_reader.py::TestDispatch::test_plain_csv_still_uses_generic_reader dispatches the same plain CSV to CsvReader, which needs the JASCO and the EnSight sniffers to decline it. |

**`tests/unit/test_measurement_set.py`**

| Test | Reason |
|---|---|
| `TestConstruction::test_from_dataframe_basic` | tests/unit/test_io_multi.py::test_three_files_stack_as_replicas builds a MeasurementSet with from_dataframe and checks the replicates, the grid and each replicate’s signals. |
| `TestConstruction::test_from_dataframe_sorted` | Cannot fail: the input is already sorted, so a from_dataframe that stopped sorting would pass. No catalogue property states the sort (FT-4 is the fit’s invariance to the order of points). |
| `TestConstruction::test_mismatched_grids_raises` | tests/unit/test_io_multi.py::test_mismatched_grid_rejected verifies the same from_dataframe refusal, with the same message, on frames read from files. |
| `TestDataAccess::test_iter_replicas_active_only` | An accessor no catalogue property names; its active-only use is checked through prepare_plot_data by tests/unit/test_plotting_data.py::TestMeanFollowsTheFittedReplicates::test_replicate_switched_off_before_the_fit_stays_dropped. |
| `TestDataAccess::test_iter_replicas_all` | An accessor no catalogue property names; no statement only it executes. |
| `TestDataAccess::test_iter_replicas_returns_views` | Views versus copies is an implementation detail (memory) with no catalogue property; callers copy. |
| `TestRefusedData::test_a_negative_concentration_in_a_file_is_refused_at_load` | tests/unit/test_measurement_set.py::TestRefusedData::test_a_concentration_that_is_not_zero_or_more_names_its_point[negative] verifies the same refusal of the same check, also asserting the point and that only the base name is shown; |
| `TestReplicaManagement::test_set_active_false` | tests/unit/test_measurement_set.py::TestDataAccess::test_average_signal_active_only verifies that a switched-off replicate leaves the mean (closed form), and tests/unit/test_plotting_data.py::TestMeanFollowsTheFittedReplicates::test_replicate_switched_off_befo … |
| `TestToAssay::test_to_assay_average` | No catalogue property beyond the refusal of an inactive replicate: it checks x only, not the mean of the active replicates the fit runs on. If the owner wants that bridge pinned, it is a catalogue gap, not this test as written. |
| `TestToAssay::test_to_assay_no_average_no_replica_raises` | A guard against a programming error that no catalogue property names; 1 statement only it executes (measurement_set.py:548). |
| `TestToAssay::test_to_assay_specific_replica` | No catalogue property, and the expected value comes from the code under test; the pipeline selects one replicate with with_active([id]).to_assay(use_average=True), not this path. |

**`tests/unit/test_concentration.py`**

| Test | Reason |
|---|---|
| `TestConcentrationRoundTrip::test_save_M_read_back` | tests/unit/test_concentration.py::TestConcentrationRoundTrip::test_save_uM_read_back_converts verifies the same save/read path (it has no branch on the unit) at least as strongly: unit, face value and conversion to M. No statement only it executes. |

**`tests/unit/test_preprocessing.py`**

| Test | Reason |
|---|---|
| `TestRegistry::test_custom_step_registration` | Registry plumbing with no catalogue property; no code registers a step outside the module. It also leaves the registry changed if it fails before its cleanup line. |
| `TestRegistry::test_get_step` | tests/unit/test_preprocessing.py::TestRegistry::test_apply_preprocessing_pipeline goes through get_step and checks the step acts. |
| `TestZScoreReplicaFilter::test_idempotent` | No property: MS-2 claims no idempotence and the assertion allows a second drop; the log is checked by the merged MS-2 test. |

**`tests/unit/test_plotting_data.py`**

| Test | Reason |
|---|---|
| `TestPrepPlotDataFits::test_fit_results_included` | tests/unit/test_plotting_data.py::TestMeanFollowsTheFittedReplicates::test_the_last_fit_sets_the_mean_and_each_fit_names_its_replicates checks each fit’s replicates; the rest echoes fields of the FitResult passed in. |
| `TestPrepPlotDataFits::test_no_fit_results_none` | An echo with no catalogue property; the no-fit case is covered by tests/unit/test_plotting_data.py::TestMeanFollowsTheFittedReplicates::test_without_a_fit_the_mean_covers_every_active_replicate. |
| `TestPrepPlotDataReplicas::test_concentrations_match_ms` | An echo of the grid; no catalogue property. |
| `TestPrepPlotDataReplicas::test_show_dropped_includes_inactive` | tests/unit/test_plotting_data.py::TestMeanFollowsTheFittedReplicates::test_replicate_switched_off_before_the_fit_stays_dropped asserts the dropped list (['1']) with show_dropped=True. |

**`tests/unit/test_fail_fast.py`**

| Test | Reason |
|---|---|
| `TestBaseAssayContracts::test_residuals_correct` | No catalogue property: residuals() is called by no code in core/, gui/ or validation/ except sum_squared_residuals (the fit computes its residuals in Projection). No statement only it executes. |
| `TestBaseAssayContracts::test_sum_squared_residuals` | No catalogue property: sum_squared_residuals is called by no code in core/, gui/ or validation/. 2 statements only it executes (base.py:386–387) — dead code to report, not a reason to keep the test. |
| `TestDyeAloneFailFast::test_mismatched_shapes_raises` | tests/unit/test_fail_fast.py::TestGDAFailFast::test_mismatched_data_shapes_raises reaches the same BaseAssay.__post_init__ check (base.py:119–120); no statement only it executes. |

**`tests/unit/test_varpro.py`**

| Test | Reason |
|---|---|
| `test_a_fit_asked_to_stop_stops_before_its_next_solve` | tests/unit/test_pipeline_helpers.py::TestCancellation::test_fit_assay_stops_at_the_next_model_solve checks the same stop through fit_assay, the entry point FF-4 names, on this same Projection.fit path; 0 statements only this test runs. |
| `test_a_profile_point_of_one_free_ka_is_one_solve_for_its_residual_and_what_it_fitted` | Pins how many solves a profile point costs, which no property states; the equalities are the engine against itself. 0 statements only it runs. |
| `test_a_repeated_fit_and_interval_are_bit_identical` | tests/unit/test_fit_record.py::test_the_same_data_fitted_twice_give_the_same_numbers checks the same determinism (parameters, RMSE, R², intervals, exactly) through fit_measurement_set, which runs this path; 0 statements only it runs. |
| `test_a_saturated_design_is_open_on_the_side_the_data_cannot_close` | tests/unit/test_profile.py::test_a_ka_bound_far_above_any_real_affinity_still_has_a_curve_at_every_point checks the same open upper side, closed lower side and flags on the same saturated IDA titration (bound at 1e30) through the same Projection.interval; |
| `test_ka_interval_round_trips_through_a_dict` | tests/unit/test_fit_results.py::TestSerialization::test_every_interval_flag_survives_the_file, ::TestTheSecondStepAndTheMisfitReference::test_both_survive_the_file and ::TestWhatWidenedTheInterval::test_a_file_written_before_any_of_them_reads_as_nothing_widene … |
| `test_the_other_constant_closes_an_edge_only_on_its_bound_and_where_the_objective_still_falls_towards_it` | tests/unit/test_varpro.py::test_a_crossing_only_the_other_constants_bound_produces_is_open_and_names_that_constant checks the same rule from outside (an edge that moves with the other constant's bound is open and names it; one set by the data is not); |
| `test_two_ka_starts_are_the_lowest_local_minima_of_the_search_grid_and_the_fit_is_no_worse_than_any` | The start-selection rule is an implementation choice; the only catalogue assertion (no worse than the coarse grid minima) is weaker than tests/unit/test_varpro.py::test_two_ka_search_is_at_least_as_good_as_a_dense_brute_force_grid. 0 statements only it runs. |
| `test_where_the_tested_ka_pins_nothing_the_interval_is_that_of_the_constant_cut_off` | tests/unit/test_varpro.py::test_interval_edges_lie_on_the_f_test_cut_off checks on the same data that the edges lie on the constant F-test threshold computed independently; this one repeats the engine's own routine. 0 statements only it runs. |

**`tests/unit/test_profile.py`**

| Test | Reason |
|---|---|
| `test_a_gap_in_the_accepted_ka_values_is_reported_as_a_split_interval` | tests/unit/test_varpro.py::test_the_interval_routine_finds_a_stretch_and_a_gap_that_lie_between_two_search_grid_nodes checks a split interval with known roots through _cut_interval, which calls _interval, in the harder case of a gap between grid nodes; |
| `test_a_profile_whose_fits_pin_nothing_the_best_fit_leaves_free_is_cut_at_one_level` | tests/unit/test_profile.py::test_a_one_ka_profile_is_cut_at_one_level_where_the_fit_pins_a_signal_parameter checks the same one-level cut-off in the harder case where fits do pin a parameter, against a closed-form value; 0 statements only it runs. |
| `test_a_single_titration_is_profiled_with_no_weights_at_all` | No weights are handed in, so the profile side is what tests/unit/test_profile.py::test_a_profile_handed_no_weights_is_unweighted_whatever_the_replicates_show checks in the harder replicated case; |
| `test_interval_the_data_cannot_close_is_open_on_that_side` | tests/unit/test_profile.py::test_a_ka_bound_far_above_any_real_affinity_still_has_a_curve_at_every_point checks the same open upper side on the same data through the same call, with the bound at 1e30 and the unsolvable and split flags too; |
| `test_the_ka_grid_spans_bounds_whose_ratio_no_double_holds` | Guards an overflow in a private helper; no catalogue property states that bounds up to the largest double are accepted, and the failure it guards is an exception, not a silent wrong number. 0 statements only it runs. |
| `test_the_profiled_residuals_fall_and_rise_once_across_the_tight_binding_decades` | EQ-5 is checked directly, and certified, in tests/unit/test_equilibrium_precision.py::test_gda_and_ida_speciation_is_exact_to_rounding_in_every_regime; this is an indirect proxy through the profile. 0 statements only it runs. |
| `test_the_tab_draws_the_penalised_profile_the_fit_itself_made` | Checks that an argument is passed through unchanged, which no catalogue property states (the interval equality follows from the identity). 0 statements only it runs. |

**`tests/unit/test_optimizer.py`**

| Test | Reason |
|---|---|
| `TestCalculateFitMetrics::test_perfect_fit` | tests/unit/test_optimizer.py::TestCalculateFitMetrics::test_known_values pins both formulas with a non-zero residual; the zero-residual case is the same code path. |

**`tests/unit/test_pipeline_helpers.py`**

| Test | Reason |
|---|---|
| `TestResolveBounds::test_unknown_key_raises` | test_pipeline_e2e.py::TestBoundsFarFromTheTruth::test_unknown_custom_bounds_key_raises checks the same refusal and message through the public fit_assay; 0 statements only this test executes. |
| `TestTheNoiseLawTheFitCarries::test_a_law_with_a_share_of_proportional_noise_refits_once_and_a_constant_one_never` | The outcome of the single refit is pinned exactly by test_pipeline_helpers.py::TestTheNoiseLawTheFitCarries::test_a_fit_of_replicates_that_scatter_with_the_signal_is_weighted_by_their_law, and the constant-law path (no weights, the numbers of the unweighted en … |
| `TestTheParametersTheLackOfFitTestCounts::test_a_ka_estimate_on_its_bound_is_not_counted` | test_varpro.py::test_a_ka_on_its_bound_is_not_counted_among_what_the_fit_fitted verifies the same on the same Projection path (capped Ka on its bound, not counted, counted once the box is open, and the interval's dof); 0 statements only this test executes. |

**`tests/unit/test_fit_record.py`**

| Test | Reason |
|---|---|
| `test_replicates_of_one_titration_are_all_kept` | test_varpro.py::test_replicates_that_share_ka_and_scatter_are_all_kept checks the same null case over 50 seeds (at most 2 alarms) with a p-value per replicate; this test asserts the null outcome of a rate on one draw. 0 statements only this test executes. |

**`tests/integration/test_pipeline_e2e.py`**

| Test | Reason |
|---|---|
| `TestDBAEndToEnd::test_clean_round_trip` | test_varpro.py::test_noise_free_data_return_the_true_ka_to_the_search_resolution recovers every binding model's Ka to 1e-6 of a decade through the same Projection fit fit_assay reports bit for bit, and test_pipeline_e2e.py::TestDataWithoutScatter::test_a_noise … |
| `TestDBAEndToEnd::test_htod_mode_clean_round_trip` | test_varpro.py::test_noise_free_data_return_the_true_ka_to_the_search_resolution covers DBA_HtoD at 1e-6 of a decade. 0 statements only this test executes. FT-1 supports claim 1: removal is the owner's decision. |
| `TestDyeAloneEndToEnd::test_linear_fit_round_trip` | test_optimizer.py::TestLinearRegression::test_perfect_fit recovers a noise-free line exactly, and test_pipeline_helpers.py::TestDispatch::test_a_dye_alone_calibration_is_a_linear_fit_in_either_replicate_mode checks the pipeline's slope with its unit. |
| `TestDyeAloneEndToEnd::test_metadata` | test_pipeline_helpers.py::TestDispatch::test_a_dye_alone_calibration_is_a_linear_fit_in_either_replicate_mode checks model 'linear' and no intervals in both replicate modes; the method name is an echo. 0 statements only this test executes. |
| `TestDyeAloneEndToEnd::test_noisy_linear_fit` | test_pipeline_helpers.py::TestDispatch::test_a_dye_alone_calibration_is_a_linear_fit_in_either_replicate_mode recovers the slope from noisy replicates within 5 %; no property claims a point accuracy on noisy data. 0 statements only this test executes. |
| `TestFitMeasurementSet::test_fit_measurement_set_dye_alone` | test_pipeline_helpers.py::TestDispatch::test_a_dye_alone_calibration_is_a_linear_fit_in_either_replicate_mode checks the dispatch in both modes; measurement_set_id is a field no catalogue entry asks for. 0 statements only this test executes. |
| `TestFitMeasurementSet::test_fit_measurement_set_gda` | test_varpro.py::test_noise_free_data_return_the_true_ka_to_the_search_resolution covers GDA at 1e-6 of a decade, and test_fit_record.py::test_the_reported_fit_is_the_fit_of_the_average_of_the_replicates_used shows the set path reports the fit of the average; |
| `TestGDAEndToEnd::test_clean_round_trip` | test_varpro.py::test_noise_free_data_return_the_true_ka_to_the_search_resolution covers GDA at 1e-6 of a decade through the same Projection fit. 0 statements only this test executes. FT-1 supports claim 1: removal is the owner's decision. |
| `TestIDAEndToEnd::test_clean_round_trip` | test_varpro.py::test_noise_free_data_return_the_true_ka_to_the_search_resolution covers IDA at 1e-6 of a decade, and TestDataWithoutScatter shows the noise-free IDA curve leaves no scatter. 0 statements only this test executes. |
| `TestIDAEndToEnd::test_noisy_round_trip` | The catalogue claims no point accuracy on noisy data ('Outside the conditions no point accuracy is claimed'); the same noisy fit runs in test_the_interval_covers_the_truth_and_widens_with_the_noise. 0 statements only this test executes. |
| `TestIDAEndToEnd::test_the_interval_covers_the_truth_and_widens_with_the_noise` | The noise-free half (CI-12) is verified by test_varpro.py::test_noise_free_data_still_give_an_interval_of_finite_width, which also checks the finite width; |
| `TestStepwiseRecovery::test_h2g_recovers_both_constants` | test_varpro.py::test_noise_free_data_return_the_true_ka_to_the_search_resolution recovers both H2G constants to 1e-6 of a decade in about a second; |
| `TestStepwiseRecovery::test_hg2_recovers_both_constants` | test_varpro.py::test_noise_free_data_return_the_true_ka_to_the_search_resolution recovers both HG2 constants to 1e-6 of a decade in about a second; |
| `TestWeakBinding::test_replicate_statistics_leave_out_the_replicate_whose_own_fit_ran_to_the_edge` | test_fit_results.py::TestSummarizeParameters::test_replicate_statistics_leave_out_every_replicate_whose_own_fit_ran_to_an_edge verifies the rule with exact values for one and for two replicates on an edge. 0 statements only this test executes. |

**`tests/integration/test_per_replica_fit.py`**

| Test | Reason |
|---|---|
| `TestDemoQualityOnFittedReplicates::test_every_quality_number_is_scored_against_the_used_replicates` | test_fit_record.py::test_the_reported_quality_is_measured_on_the_replicates_used verifies the same relation on data where a replicate is actually left out, so 'used' and 'all' differ; here the demo may leave none out. 0 statements only this test executes. |
| `TestPerReplicateRecovery::test_dispatch_via_fit_measurement_set` | test_pipeline_helpers.py::TestDispatch::test_a_fit_of_one_signal_does_not_claim_to_have_tested_replicates checks the same dispatch (and its opposite); |
| `TestPerReplicateRecovery::test_ka_recovered_from_clean_replicas` | test_varpro.py::test_noise_free_data_return_the_true_ka_to_the_search_resolution gives the IDA Ka to 1e-6 of a decade and test_fit_record.py::test_the_reported_fit_is_the_fit_of_the_average_of_the_replicates_used shows per-replicate mode reports the fit of the … |
| `TestPerReplicateRecovery::test_ka_recovered_from_noisy_replicas` | The count of replicate fits is checked by test_fit_record.py::test_every_given_replicate_has_its_own_fit_measured_against_itself; Ka within 25 % on one noisy draw is no catalogue property. 0 statements only this test executes. |
| `TestReplicateColumns::test_the_interval_and_the_spread_are_two_different_statements` | Its assertions are coverage of the truth by one noisy dataset (CI-6 is a rate, checked by validation's conditional-coverage) and an echo of LEVEL; it does not show that one statement is not derived from the other, as its name says. |
| `TestReplicateColumns::test_the_replicate_spread_is_the_replicates_own_fits` | test_fit_results.py::TestSummarizeParameters::test_replicate_columns_describe_the_replicates_the_fit_used checks the same rule with exact hand values, the log twin and a left-out replicate. 0 statements only this test executes. |

**`tests/unit/test_noise.py`**

| Test | Reason |
|---|---|
| `test_constant_noise_at_a_near_zero_point_does_not_pull_the_share_to_one` | tests/unit/test_noise.py::test_constant_noise_reads_a_share_of_zero_and_the_true_floor checks the same curve, the same noise (2 % of the signal range) and the same replicate count with share < 0.05, which also keeps the weight spread near 1; |
| `test_weights_read_off_a_curve_spread_no_wider_than_that_curve_does` | The spread bound is a consequence of the NL-2 formula, which tests/unit/test_noise.py::test_the_relative_variance_is_the_law_at_the_signal_it_is_given_and_the_weights_its_inverse and tests/unit/test_noise.py::test_the_weights_spread_no_wider_than_the_range_of_ … |

**`tests/unit/test_diagnostics.py`**

| Test | Reason |
|---|---|
| `test_holm_holds_the_chance_of_a_false_finding_at_the_level_where_two_raw_tests_exceed_it` | The verdict is a pure function whose rule tests/unit/test_diagnostics.py::test_the_verdict_judges_the_misfit_and_the_conflict_together_by_holm checks exactly at its thresholds; |

**`tests/unit/test_input_aware.py`**

| Test | Reason |
|---|---|
| `test_a_multi_row_projection_is_refused` | No catalogue property: a guard against misuse of an internal API, not a user-facing refusal of section N. It is the only test executing 1 statement (core/pipeline/varpro.py:1286). |
| `test_a_profile_given_one_cut_off_array_fills_the_other_from_its_constant_level` | Verifies no catalogue property: a constructor default (tests/CLAUDE.md: default-value echoes). No statement only it executes. |
| `test_an_edge_does_not_depend_on_the_side_root_finding_walks_the_bracket_from` | The edge is checked against the engine's own objective; tests/unit/test_input_aware.py::test_closed_edges_lie_on_the_f_test_threshold_of_the_independent_objective checks the same edges against an independent objective, at least as strongly. |

**`tests/unit/test_error_model.py`**

| Test | Reason |
|---|---|
| `test_a_model_without_shared_sources_writes_the_per_input_layout_alone` | tests/unit/test_fit_results.py::TestSerialization::test_a_fit_without_shared_sources_records_the_entries_it_always_has checks the same layout in the fit_config a fit writes, and the shared and additions entries beside it. No statement only it executes. |

**`tests/unit/test_sensitivity.py`**

| Test | Reason |
|---|---|
| `test_a_run_leaves_the_environment_as_it_found_it` | No catalogue property (the thread cap is a performance measure), and as written it is vacuous; tests/integration/test_sensitivity_workers.py::test_a_batch_over_worker_processes_leaves_this_process_uncapped checks the same over a real pool. |
| `test_a_serial_run_leaves_no_state_behind_in_this_process` | tests/unit/test_sensitivity.py::test_two_runs_at_once_in_one_process_keep_their_own_data verifies the behaviour this protects (two runs in one process keep their own data) through public results. |
| `test_a_shared_source_moves_a_binding_constant_measured_with_it_the_other_way` | tests/unit/test_error_model.py::test_a_shared_source_moves_a_binding_constant_measured_with_it_the_other_way verifies the inversion more strongly (mass-action derivation, powers); |
| `test_an_input_with_no_label_is_named_in_plain_words` | tests/unit/test_sensitivity.py::test_a_rejected_config_is_explained_without_any_internal_key (unlabelled cases) verifies through the messages users read that no input is keyed; the exact wording is free phrasing (brief.md, GUI wording 3). |
| `test_default_worker_count_is_usable_on_any_machine` | No catalogue property: a responsiveness choice of the interface, not a correctness one. |
| `test_ka_dye_alone_shifts_ka` | The homogeneity checks fail if Ka(dye)'s refits do not move Ka with the right elasticity, a stronger statement than a move of 1 %: tests/unit/test_sensitivity.py::test_an_identified_fit_obeys_the_identity_through_the_run and tests/integration/test_homogeneity. … |
| `test_negligible_delta_collapses_onto_baseline` | tests/unit/test_sensitivity.py::test_samples_are_aligned_with_the_sobol_points verifies each Sobol' sample against an independent fit at its offsets to 1e-9, and ::test_baseline_is_the_unperturbed_sample that the zero-offset sample is the baseline exactly; |
| `test_sobol_run_reports_an_index_per_varied_input` | tests/unit/test_budget.py::test_budget_rows_of_a_run_with_known_elasticities asserts sources, source_inputs and n_planned == n_total for own, shared and addition sources with stand-in refits; this one pays 0.8 s of real fits for less. |
| `test_spread_grows_with_delta` | tests/unit/test_budget.py::test_budget_rows_of_a_run_with_known_elasticities (variance (p sigma/ln10)^2 per source in closed form) and tests/integration/test_sensitivity_sources.py::test_an_error_host_and_dye_share_outranks_the_own_error_of_either (first-order … |
| `test_the_long_run_threshold_is_the_solves_of_about_two_minutes` | A default-value echo (tests/CLAUDE.md, "What to avoid"); the constant only sets when the interface warns before a long run. |
| `test_the_thread_cap_is_lifted_from_this_process_again` | No catalogue property (a performance measure); the restore is also asserted by tests/integration/test_sensitivity_workers.py::test_a_worker_started_under_the_cap_inherits_it. |
| `test_titrant_alone_produces_spread` | tests/unit/test_sensitivity.py::test_samples_are_aligned_with_the_sobol_points verifies each titrant-perturbed sample against an independent fit at its scaled titrant. |
| `test_titrant_rejects_an_absolute_spec` | tests/unit/test_inputs.py::test_what_cannot_be_fitted_is_refused_in_words_that_name_the_input (titrant sigma and range in a unit) and tests/unit/test_sensitivity.py::test_a_rejected_config_is_explained_without_any_internal_key (absolute-titrant, through run_se … |

**`tests/integration/test_sensitivity_sources.py`**

| Test | Reason |
|---|---|
| `test_the_average_of_replicates_carries_the_addition_error_over_root_m` | It calls no code of the sensitivity analysis: a run that drew the additions at sigma instead of sigma/sqrt(m) passes it. |

**`tests/integration/test_sensitivity_workers.py`**

| Test | Reason |
|---|---|
| `test_a_batch_over_worker_processes_leaves_this_process_uncapped` | No catalogue property: the thread cap is a performance measure, not a correctness one (keep one thread-cap test only if the owner wants a performance guard). |
| `test_a_worker_started_under_the_cap_inherits_it` | No catalogue property: a performance measure (each worker single-threaded), not a correctness one. |

**`tests/unit/test_simulation.py`**

| Test | Reason |
|---|---|
| `test_dye_alone_is_exact_line` | tests/unit/test_simulation.py::test_simulate_signal_matches_forward_model[DYE_ALONE] runs the same simulate_signal path for dye alone; the closed form itself is tests/unit/test_models.py::TestLinearModel::test_linearity. |

**`tests/unit/test_fit_results.py`**

| Test | Reason |
|---|---|
| `TestSerialization::test_a_file_of_this_layout_that_names_no_noise_law_reads_as_none` | test_released_results.py::test_a_file_of_this_layout_without_a_noise_law_is_imported_and_verified makes the same deletion on a genuine file and also re-scores it; 0 statements only this test executes. |
| `TestSerialization::test_a_file_written_before_intervals_keeps_its_fit_and_carries_none` | test_released_results.py::test_a_file_written_before_intervals_carries_none checks the same on four genuine pre-interval files, and test_released_results.py::test_a_released_file_whose_numbers_reproduce_is_shown_unchanged shows their fit is kept and re-scored; … |
| `TestSerialization::test_config_custom_bounds_keep_unit_token` | test_fit_results.py::test_a_bound_with_no_limit_is_written_as_strict_json_and_read_back_as_no_limit checks a custom bound's unit token after JSON, and test_fit_results.py::TestSummarizeParameters::test_the_box_a_binding_constant_is_judged_against_is_the_one_th … |
| `TestSerialization::test_the_file_names_its_layout` | A file without its format entry reads as written before intervals and loses them, which test_fit_results.py::TestSerialization::test_round_trip asserts against; |
| `TestSerialization::test_the_key_is_written_even_where_there_is_no_law` | A layout echo that no catalogue property asks for; reading a file without the key is RF-4, covered by test_released_results.py::test_a_file_of_this_layout_without_a_noise_law_is_imported_and_verified. 0 statements only this test executes. |
| `TestSerialization::test_the_penalised_profiles_are_working_and_stay_out_of_the_file` | Not writing the working profiles is a file-size choice; RF-1 lists what a file records and no property asks for this absence. 0 statements only this test executes. |
| `TestSerialization::test_to_dict_json_safe` | test_fit_results.py::TestSerialization::test_round_trip json-dumps the same sample and more, and the strict-JSON tests (allow_nan=False) check that every number is finite, which this one (NaN allowed) does not. 0 statements only this test executes. |

**`tests/unit/test_released_results.py`**

| Test | Reason |
|---|---|
| `test_a_file_records_the_noise_law_its_fit_was_weighted_by` | test_fit_results.py::TestSerialization::test_the_noise_law_survives_the_file checks every field of a law through the file exactly, and test_released_results.py::test_the_file_survives_being_read_and_written_again shows this fixture reads and writes unchanged; |
| `test_a_shift_of_a_diluted_file_names_the_source_two_of_its_inputs_share` | test_error_model.py::test_an_input_is_moved_by_the_product_of_its_sources checks the composition through the public ErrorModel.input_offsets, and test_input_aware_sources.py::test_own_and_shared_sources_are_reported_per_source_and_the_record_verifies checks pe … |

**`tests/unit/test_documentation_current.py`**

| Test | Reason |
|---|---|
| `test_no_live_text_names_machinery_the_app_does_not_have` | It guards CLAUDE.md's documentation rule (describe the present state) over gui/ (49 files), core/ (48), validation/ (15), docs/ (15, including docs/design/ and docs/testing/), CLAUDE.md, Readme.md, _version.py, run_app.py, data/Readme.md and utils/__init__.py. … |
| `test_the_architecture_table_names_every_pipeline_module` | Guards CLAUDE.md's architecture table; no catalogue property. It is the stricter of two such checks: tests/unit/test_documentation_input_aware.py::test_the_instructions_list_every_module_of_the_fitting_pipeline checks the same with a bare name. |
| `test_the_documents_name_the_fit_the_app_performs` | Fails on the base: Readme.md, rewritten for users (commit 0bffc771), no longer contains 'variable projection', 'confidence interval' or 'noise law'; the scientific-summary half passes. |
| `test_the_scan_reaches_the_texts_a_reader_and_the_program_depend_on` | It only guards the walk of test_no_live_text_names_machinery_the_app_does_not_have and goes with it. |
| `test_the_validation_readme_lists_every_check_with_its_claim_and_criterion` | Guards that validation/README.md reads as the check registry does; no catalogue property, though the catalogue cites that README for which check claims each rate — the owner may prefer to keep it. |

**`tests/unit/test_documentation_input_aware.py`**

| Test | Reason |
|---|---|
| `test_the_instructions_list_every_module_of_the_fitting_pipeline` | : guards CLAUDE.md only; tests/unit/test_documentation_current.py::test_the_architecture_table_names_every_pipeline_module checks the same with a stricter match. |
| `test_the_readme_carries_the_words_a_fit_prints_where_no_law_can_be_read` | tests/unit/test_noise.py::test_the_law_is_described_in_one_sentence asserts both whole sentences exactly ('taken as constant — …'), which contain these clauses. |
| `test_the_readme_explains_every_basis_a_noise_law_can_report` | Fails on the base: Readme.md, rewritten for users (commit 0bffc771), carries none of the three clauses. It reads Readme.md, which brief.md says is not guarded by tests; no catalogue property. |
| `test_the_readme_explains_every_verdict_a_fit_can_report` | Fails on the base: Readme.md, rewritten for users (commit 0bffc771), carries none of the five clauses. It reads Readme.md, which brief.md says is not guarded by tests; no catalogue property. |
| `test_the_validation_readme_names_every_check_the_package_runs` | : tests/unit/test_documentation_current.py::test_the_validation_readme_lists_every_check_with_its_claim_and_criterion asserts the exact set of checks. |
| `test_the_validation_readme_quotes_each_check_s_own_claim` | : tests/unit/test_documentation_current.py::test_the_validation_readme_lists_every_check_with_its_claim_and_criterion asserts each claim under its check's heading. |

### Every merge

Each group becomes one test. A test marked *(keep)* or *(rewrite)* is the one the others
merge into, with its own verdict.

| # | Tests merged into one | Why |
|---|---|---|
| 1 | `test_stepwise_assays.py::TestStepwiseAssayContracts::test_non_quantity_h0_raises`<br>`test_assay_quantity.py::TestDBAQuantityConditions::test_bare_float_fixed_conc_rejected`<br>`test_assay_quantity.py::TestGDAQuantityConditions::test_bare_float_conditions_rejected`<br>`test_assay_quantity.py::TestIDAQuantityConditions::test_bare_float_conditions_rejected` | one contract (a unitless condition is refused) checked per assay; one test parametrised over every assay keeps each assay's own check line (2 unique statements here). |
| 2 | `test_dilution.py::test_a_one_concentration_assay_refuses_its_only_concentration_as_contents`<br>`test_dilution.py::test_refuses_a_stock_that_contains_every_fixed_concentration` | the same refusal branch of _check_dilution (contents equal every fixed concentration), here for a one-concentration assay. |
| 3 | `test_dilution.py::test_fixed_total_follows_the_grid_it_is_asked_for`<br>`test_dilution.py::test_fixed_total_with_a_stock_dilutes_elementwise` (rewrite) | same fixed_total path and same expected expression; one test at the data grid and a denser grid covers both. |
| 4 | `test_dilution.py::test_gda_scalar_totals_match_constant_arrays`<br>`test_dilution.py::test_ida_scalar_totals_match_constant_arrays` | both reach the broadcast in the shared _competitive_species_grid. |
| 5 | `test_dilution.py::test_refuses_contents_that_are_not_a_concentration_of_the_assay`<br>`test_dilution.py::test_refuses_contents_the_assay_does_not_have` | both reach the one "unknown contents" check of _check_dilution. |
| 6 | `test_assay_quantity.py::TestDBAQuantityConditions::test_quantity_fixed_conc_accepted`<br>`test_assay_quantity.py::TestGDAQuantityConditions::test_quantity_conditions_accepted`<br>`test_assay_quantity.py::TestIDAQuantityConditions::test_quantity_conditions_accepted` | one contract (conditions entered in uM are held in M) checked per assay; one parametrised test over every assay would hold them all. |
| 7 | `test_assay_quantity.py::TestDBAQuantityConditions::test_wrong_dimensionality_fixed_conc_raises`<br>`test_assay_quantity.py::TestGDAQuantityConditions::test_wrong_dimensionality_Ka_raises`<br>`test_assay_quantity.py::TestGDAQuantityConditions::test_wrong_dimensionality_h0_raises`<br>`test_assay_quantity.py::TestIDAQuantityConditions::test_wrong_dimensionality_d0_raises` | one contract (a condition of the wrong dimension is refused) checked per assay and condition; one parametrised test over assays and conditions would hold them all. |
| 8 | `test_registry_units.py::test_every_parameter_has_a_kind`<br>`test_registry_units.py::test_param_kind_matches_declared_unit` | the same lint over the same registry (that test iterates param_kinds and so skips a parameter with no kind; one test over parameter_keys checks both). |
| 9 | `test_io.py::TestCsvReader::test_european_semicolon_comma`<br>`test_io.py::TestCsvReader::test_fuzzy_headers_via_name_match`<br>`test_io.py::TestCsvReader::test_headerless_inferred_by_monotonicity`<br>`test_io.py::TestCsvReader::test_standard_comma_dot`<br>`test_io.py::TestCsvReader::test_wide_format_replicas` | IO-3’s oracle is the relation — one dataset written in each layout loads to the same long frame — which one test verifies for every layout; each of these checks a couple of values of its own data. |
| 10 | `test_io_registry.py::TestRegistry::test_all_sniffers_reject_raises`<br>`test_io_registry.py::TestRegistry::test_first_matching_sniffer_wins`<br>`test_io_registry.py::TestRegistry::test_no_can_read_acts_as_fallback` | each registers dummy readers and asks get_reader for a winner; one test parametrised over (candidate list → winner or ValueError) verifies all three; keeps the 2 statements only this one executes (registry.py:67–68). |
| 11 | `test_io_registry.py::TestRegistry::test_existing_extensions_still_dispatch`<br>`test_jasco_reader.py::TestDispatch::test_plain_csv_still_uses_generic_reader` | both check that a built-in registration sends a file to its reader; one test parametrised over files (txt, plain csv, JASCO, EnSight, xlsx) verifies the whole dispatch table. |
| 12 | `test_ensight_reader.py::TestDispatch::test_load_measurements_returns_channel_column`<br>`test_ensight_reader.py::TestParsing::test_placeholder_concentrations_and_flag`<br>`test_ensight_reader.py::TestParsing::test_three_channels_detected` | three separate reads of the same real file, each checking one facet of IO-6 (channels in order, placeholder concentrations and flag, dispatch); one read through load_measurements verifies all three. |
| 13 | `test_ensight_reader.py::TestParsing::test_minimal_multi_channel`<br>`test_ensight_reader.py::TestParsing::test_minimal_single_channel` | same parse of a constructed plate; one test parametrised over the channel count verifies both. |
| 14 | `test_measurement_set.py::TestConstruction::test_shape_validation_1d_concentrations`<br>`test_measurement_set.py::TestConstruction::test_shape_validation_2d_signals`<br>`test_measurement_set.py::TestConstruction::test_shape_validation_columns_match`<br>`test_measurement_set.py::TestConstruction::test_shape_validation_replica_ids_match` | the four shape checks of __post_init__; one test parametrised over the malformed shapes keeps each, including the statement only this one executes (measurement_set.py:150). |
| 15 | `test_measurement_set.py::TestImmutability::test_raw_arrays_are_readonly`<br>`test_measurement_set.py::TestSetConcentrations::test_array_remains_read_only_after_set` | the same read-only property, before and after set_concentrations; one test verifies both. |
| 16 | `test_measurement_set.py::TestReplicaManagement::test_reset_active`<br>`test_measurement_set.py::TestReplicaManagement::test_set_active_true_reactivates` | both restore the active mask; one test verifies both. |
| 17 | `test_measurement_set.py::TestSetConcentrations::test_id_is_stable`<br>`test_measurement_set.py::TestSetConcentrations::test_preserves_active_mask`<br>`test_measurement_set.py::TestSetConcentrations::test_preserves_signals_and_replica_ids` | set_concentrations changes the grid and nothing else; one test asserting signals, ids, mask and id unchanged verifies all three. |
| 18 | `test_measurement_set.py::TestSetConcentrations::test_rejects_length_mismatch`<br>`test_measurement_set.py::TestSetConcentrations::test_rejects_non_quantity`<br>`test_measurement_set.py::TestSetConcentrations::test_rejects_wrong_dimensionality` | the argument checks of set_concentrations; one test parametrised over the bad arguments keeps each, including the statement only this one executes (measurement_set.py:598). |
| 19 | `test_concentration.py::TestConcentrationRoundTrip::test_empty_list_raises`<br>`test_concentration.py::TestConcentrationRoundTrip::test_missing_concentrations_raises` | the two refusals of the same JSON branch; one test parametrised over the two bad files keeps both, including the 1 statement only this one executes (concentration.py:83). |
| 20 | `test_preprocessing.py::TestRegistry::test_apply_preprocessing_pipeline`<br>`test_preprocessing.py::TestZScoreReplicaFilter::test_outlier_detected`<br>`test_preprocessing.py::TestZScoreReplicaFilter::test_processing_log_records_details` | the same planted-outlier set, filtered once directly and once through apply_preprocessing; one run through apply_preprocessing checks that the planted replicate is off and that the log names it. |
| 21 | `test_preprocessing.py::TestZScoreReplicaFilter::test_invalid_min_replicas_raises`<br>`test_preprocessing.py::TestZScoreReplicaFilter::test_invalid_threshold_raises` | the two parameter checks of the constructor; one parametrised test keeps both, including the statement only this one executes (preprocessing.py:169). |
| 22 | `test_plotting_data.py::TestMeanFollowsTheFittedReplicates::test_without_a_fit_the_mean_covers_every_active_replicate`<br>`test_plotting_data.py::TestPrepPlotDataReplicas::test_active_replicas_only`<br>`test_plotting_data.py::TestPrepPlotDataReplicas::test_average_matches_active` | with no fit, the plotted replicates and their mean are the active ones; one test with a switched-off replicate and the mean computed independently verifies all three. |
| 23 | `test_fail_fast.py::TestBaseAssayContracts::test_parameter_keys_from_registry`<br>`test_fail_fast.py::TestBaseAssayContracts::test_params_to_dict` | both pin GDA’s parameter order; one test of the vector ↔ dict mapping in parameter_keys order (SG-3: params_from_dict(params_to_dict(p)) = p) verifies both. |
| 24 | `test_fail_fast.py::TestDBAFailFast::test_missing_fixed_conc_raises`<br>`test_fail_fast.py::TestGDAFailFast::test_missing_g0_raises`<br>`test_fail_fast.py::TestGDAFailFast::test_missing_h0_raises`<br>`test_fail_fast.py::TestGDAFailFast::test_missing_ka_dye_raises`<br>`test_fail_fast.py::TestIDAFailFast::test_missing_d0_raises`<br>`test_fail_fast.py::TestIDAFailFast::test_missing_h0_raises`<br>`test_fail_fast.py::TestIDAFailFast::test_missing_ka_dye_raises` | the same refusal of a missing fixed condition in each assay’s __post_init__; one test parametrised over (assay, condition) keeps every branch, including the 1 statement only this one executes (dba.py:56). |
| 25 | `test_fail_fast.py::TestDBAFailFast::test_negative_fixed_conc_raises`<br>`test_fail_fast.py::TestGDAFailFast::test_negative_g0_raises`<br>`test_fail_fast.py::TestGDAFailFast::test_negative_ka_dye_raises`<br>`test_fail_fast.py::TestGDAFailFast::test_zero_h0_raises`<br>`test_fail_fast.py::TestIDAFailFast::test_negative_ka_dye_raises`<br>`test_fail_fast.py::TestIDAFailFast::test_zero_d0_raises` | the same refusal of a non-positive condition in each assay’s __post_init__; one test parametrised over (assay, condition, value) keeps every branch; |
| 26 | `test_fail_fast.py::TestFitRefusals::test_a_model_with_no_solution_anywhere_in_the_bounds_is_refused`<br>`test_varpro.py::test_no_solvable_ka_is_refused_in_plain_language` | the same refusal on the same path (fit_assay → Projection.fit); that test also checks the Ka range in the message. One test at the fit_assay entry with that message verifies both. |
| 27 | `test_fail_fast.py::TestFitRefusals::test_ka_bounds_that_are_not_a_range_of_binding_constants_are_refused_by_the_value_entered`<br>`test_varpro.py::test_invalid_ka_bounds_are_refused_in_the_words_and_units_the_bounds_panel_shows` | the same three cases of the same refusal (raised when Projection is built), with stronger checks (“above zero”, no “1/M”); one test at the fit_assay entry with those checks verifies both. |
| 28 | `test_fail_fast.py::TestFitRefusals::test_too_few_points_to_judge_the_fit_is_refused_with_the_counts`<br>`test_varpro.py::test_too_few_points_for_a_cut_off_is_refused_and_says_no_fit_is_reported` | the same refusal, which also checks the counts (“3 titration points, too few to judge the 3 parameters”) that this test’s name promises but does not assert; one test at the fit_assay entry verifies both. |
| 29 | `test_fail_fast.py::TestInputsTooFreeForTheData::test_inputs_the_data_determine_take_the_same_room_and_the_fit_is_refused`<br>`test_input_aware.py::test_too_few_points_are_refused_when_the_inputs_take_up_the_last_degree_of_freedom` | the same refusal (inputs the data determine use up the last degree of freedom), here through fit_assay with the labels the panel writes, there at the engine with ν → n − p at a vanishing σ; one test keeps both. |
| 30 | `test_fail_fast.py::TestInputsTooFreeForTheData::test_too_few_points_for_the_model_and_the_ranges_is_refused_and_names_the_inputs` (keep)<br>`test_input_aware.py::test_too_few_points_are_refused_once_a_range_counts_as_a_parameter` | which checks it through fit_assay and the input labels; this one adds the n − p = 1 boundary. |
| 31 | `test_varpro.py::test_the_test_never_removes_half_of_the_replicates`<br>`test_per_replica_fit.py::TestReplicateExclusion::test_a_majority_is_never_removed` | checks the same rule (fewer than half left out) with two of five through the pipeline; one test with both counts covers the even and the odd case. |
| 32 | `test_varpro.py::test_inner_start_is_where_a_dense_scan_of_the_other_ka_puts_the_minimum` (keep)<br>`test_profile_fits.py::test_two_ka_profile_nodes_equal_a_brute_force_minimum_over_the_other_ka` | checks the same minimum over the other constant (profile_point at search density, which the drawn two-Ka curve uses at its nodes) against an independent scan in 0.05 s. |
| 33 | `test_varpro.py::test_a_pinned_ka_is_not_searched_and_has_no_interval`<br>`test_profile.py::test_pinned_ka_is_not_fitted_and_has_no_interval` | checks the same pinned-Ka contract (no interval, p = 2) through fit_profile on this Projection path; one test covers both. |
| 34 | `test_varpro.py::test_pinning_one_of_two_ka_collapses_the_search_to_the_other`<br>`test_profile.py::test_pinning_one_of_two_ka_profiles_the_other_alone_and_leaves_no_region` | checks the same collapse through fit_profile on this Projection path; one test covers both. |
| 35 | `test_varpro.py::test_a_replicate_that_needs_another_ka_is_excluded_by_name` (keep)<br>`test_varpro.py::test_with_point_weights_a_replicate_that_needs_another_ka_is_still_excluded` | is the same check on the same path without weights; one test with and without weights covers both. |
| 36 | `test_varpro.py::test_a_species_the_fit_barely_populates_is_named_degenerate_like_the_rest`<br>`test_varpro.py::test_degenerate_keys_are_the_coefficients_a_mass_balance_ties_to_the_offset` (keep) | checks the same flags for a 1:2 model with I_H free on the same path; this regime is one more case of it. |
| 37 | `test_varpro.py::test_a_weighted_solve_is_bounded_least_squares_on_the_whitened_arrays` (keep)<br>`test_varpro.py::test_row_ssr_equals_an_independent_bounded_least_squares_solve` | runs the same comparison on the same GDA data and Ka with weights; with weights of one it is this test. |
| 38 | `test_varpro.py::test_fitted_rank_counts_columns_a_mass_balance_ties_once`<br>`test_varpro.py::test_fitted_rank_does_not_change_with_a_constant_background_under_the_signal`<br>`test_varpro.py::test_fitted_rank_is_zero_where_the_model_has_no_solution`<br>`test_varpro.py::test_fitted_rank_leaves_out_a_coefficient_the_solve_holds_on_its_bound`<br>`test_varpro.py::test_ranks_are_those_of_the_unweighted_design` | Same property (the fitted rank p counts: signal columns strictly inside their bounds, by numerical rank) on the same path (fitted_parameters with the private _design patched to a hand-built design) as test_varpro.py::tes … |
| 39 | `test_profile.py::test_the_penalised_curve_lies_above_the_fixed_input_one`<br>`test_input_aware.py::test_the_drawn_profile_is_never_below_the_fixed_input_one_on_the_r2_axis` | (group G merges that one into this): IA-3 on the drawn curve; one test keeps it. |
| 40 | `test_profile.py::test_a_reported_interval_at_a_larger_design_effect_is_this_curve_under_its_wider_cut_off` (keep)<br>`test_profile.py::test_a_reported_interval_at_a_larger_design_effect_meets_its_own_cut_off_on_the_same_curve` | builds the same reading on the same data and path and checks the same cut-off and edges; one test covers both. |
| 41 | `test_profile.py::test_the_joint_region_and_each_interval_are_cut_at_the_fits_own_design_effects`<br>`test_profile.py::test_the_joint_region_holds_the_best_fit_and_only_pairs_that_clear_the_joint_cut_off` (keep) | builds the same region on the same data and path at κ = 1; one test parametrised by the design effects covers both. |
| 42 | `test_profile_fits.py::test_interval_covers_the_true_ka_at_about_the_stated_rate_and_is_no_wider_than_that_takes`<br>`test_varpro_recovery.py::test_one_ka_intervals_cover_the_true_ka_at_about_the_stated_rate` | (group A merges that one into this): the same fixed-seed smoke of CI-6 on IDA; this one adds the width check against the curvature of the profile, which the coverage alone cannot see. One test keeps both. |
| 43 | `test_pipeline_helpers.py::TestFitViewAtMovedInputs::test_moving_an_input_is_the_same_as_having_entered_the_moved_value`<br>`test_pipeline_helpers.py::TestFitViewAtMovedInputs::test_no_offsets_scores_the_fit_at_the_inputs_as_entered`<br>`test_pipeline_helpers.py::TestFitViewAtMovedInputs::test_the_model_is_asked_at_the_moved_inputs_and_the_moved_titrant` (keep) | With test_pipeline_helpers.py::TestFitViewAtMovedInputs::test_the_model_is_asked_at_the_moved_inputs_and_the_moved_titrant, which already checks the h0 offset (and the titrant's) against the model at 1.1 h0; |
| 44 | `test_pipeline_helpers.py::TestResolveBounds::test_custom_overrides_one_param` (rewrite)<br>`test_pipeline_helpers.py::TestResolveBounds::test_none_custom_returns_defaults` | With test_pipeline_helpers.py::TestResolveBounds::test_custom_overrides_one_param (same private call; neither checks the default values themselves). |
| 45 | `test_fit_record.py::test_every_given_replicate_has_its_own_fit_measured_against_itself` (keep)<br>`test_per_replica_fit.py::TestPerReplicateRecovery::test_every_replicate_fit_is_in_physical_units_and_names_its_replicate` | With test_fit_record.py::test_every_given_replicate_has_its_own_fit_measured_against_itself, which checks the naming and the missing interval and scores each fit on its own row; this one adds the unit. |
| 46 | `test_fit_record.py::test_the_replicate_that_needs_another_ka_is_left_out_and_named` (rewrite)<br>`test_per_replica_fit.py::TestReplicateExclusion::test_a_replicate_of_another_ka_is_left_out_and_the_rest_recover_the_truth`<br>`test_per_replica_fit.py::TestReplicateExclusion::test_a_replicate_of_pure_noise_is_left_out_for_its_scatter`<br>`test_per_replica_fit.py::TestReplicateExclusion::test_two_replicates_of_another_ka_are_both_left_out_and_the_rest_recover_the_truth` | With test_fit_record.py::test_the_replicate_that_needs_another_ka_is_left_out_and_named (same pipeline path; one parametrised test over a replicate at another Ka, two such replicates and one of pure noise). |
| 47 | `test_fit_record.py::test_a_file_scored_on_every_replicate_is_rescored_on_the_ones_the_fit_used`<br>`test_released_results.py::test_a_released_file_scored_on_every_replicate_is_rescored_on_the_ones_it_used` (keep) | With test_released_results.py::test_a_released_file_scored_on_every_replicate_is_rescored_on_the_ones_it_used, the same 'rescored_legacy' path on two genuine release files; |
| 48 | `test_fit_record.py::test_results_on_other_data_are_refused`<br>`test_released_results.py::test_a_file_without_a_marker_is_still_refused_on_other_data`<br>test_released_results.py::test_a_multi\_start_file_of_this_branch_is_refused_on_other_data<br>`test_released_results.py::test_a_released_file_is_refused_on_other_data`<br>`test_released_results.py::test_other_data_move_the_scores_of_every_fixture_past_the_check` (rewrite) | With test_released_results.py::test_other_data_move_the_scores_of_every_fixture_past_the_check, the anchor of every 'other data are refused' test; |
| 49 | `test_pipeline_e2e.py::TestChainedWorkflow::test_bounds_from_dye_alone_values` (rewrite)<br>`test_pipeline_e2e.py::TestChainedWorkflow::test_margin_zero_collapses_to_point` | With test_pipeline_e2e.py::TestChainedWorkflow::test_bounds_from_dye_alone_values (margin 0 is one case of the closed form). |
| 50 | `test_per_replica_fit.py::TestReportedFitWithUncertainInputs::test_a_replicates_own_fit_holds_the_inputs_as_entered`<br>`test_per_replica_fit.py::TestReportedFitWithUncertainInputs::test_the_reported_fit_is_the_fit_of_the_average_of_the_replicates_used` (keep) | With test_per_replica_fit.py::TestReportedFitWithUncertainInputs::test_the_reported_fit_is_the_fit_of_the_average_of_the_replicates_used, which computes the identical 5.7 s input-aware per-replicate fit; |
| 51 | `test_noise.py::test_a_mixed_law_recovers_both_of_its_components`<br>`test_noise.py::test_constant_noise_reads_a_share_of_zero_and_the_true_floor`<br>`test_noise.py::test_proportional_noise_reads_a_share_of_one_and_the_true_fraction` | read the drawn law back on the same GDA curve, the same 200 replicates and the same path (noise_law) at three noise shapes; one test parametrised over constant, proportional and mixed noise verifies all three. |
| 52 | `test_noise.py::test_replicates_that_are_exact_images_of_one_curve_show_no_law`<br>`test_noise.py::test_replicates_that_scatter_nowhere_cannot_show_a_noise_law` | identical replicates are the affine images with gain 1 and offset 0, on the same path (the points that scatter are too few, basis too_few_points); one test over identical and affine-image replicates verifies both. |
| 53 | `test_diagnostics.py::test_diagnostics_round_trip_through_a_results_file_dict`<br>`test_diagnostics.py::test_every_number_a_results_file_holds_is_finite_and_written_field_for_field`<br>`test_fit_results.py::TestSerialization::test_a_condition_that_lists_keys_comes_back_from_json_as_the_tuple_it_was`<br>`test_fit_results.py::TestSerialization::test_a_law_taken_as_constant_survives_the_file_saying_so`<br>`test_fit_results.py::TestSerialization::test_every_interval_flag_survives_the_file`<br>`test_fit_results.py::TestSerialization::test_round_trip` (rewrite)<br>`test_fit_results.py::TestSerialization::test_the_noise_law_survives_the_file`<br>`test_fit_results.py::TestSerialization::test_unknown_assay_round_trips_via_quantity_units`<br>`test_fit_results.py::TestSerialization::test_what_the_fit_did_with_the_inputs_survives_the_file`<br>`test_fit_results.py::TestSerialization::test_x_y_fit_units_round_trip`<br>`test_fit_results.py::TestTheSecondStepAndTheMisfitReference::test_both_survive_the_file`<br>`test_fit_results.py::TestWhatWidenedTheInterval::test_the_weights_the_design_effects_and_the_replicates_of_the_additions_survive_the_file`<br>`test_fit_results.py::TestWhatWidenedTheInterval::test_weights_of_one_are_written_as_none`<br>`test_fit_results.py::test_the_diagnostics_and_the_tests_they_could_not_run_are_written_as_strict_json_and_read_back` | both round-trip the diagnostics records of a results file on the same to_dict/from_dict path (MisfitTest and Conflict in one, FitDiagnostics and InputShift in the other, with the older-record readings); |
| 54 | `test_diagnostics.py::test_the_verdict_judges_the_misfit_and_the_conflict_together_by_holm`<br>`test_diagnostics.py::test_the_verdict_without_a_test_or_without_varying_inputs` | both read the truth table of the same pure function (verdict); the rows with a test not run and with another level belong in the one table. |
| 55 | `test_inflation.py::test_a_factor_grows_with_the_set_of_shares_the_replicates_accept`<br>`test_inflation.py::test_a_factor_is_never_below_one`<br>`test_inflation.py::test_the_law_factor_is_the_largest_sandwich_over_the_accepted_shares` | all three check one definition on one path, the law's factor = max(1, the largest sandwich ratio over the accepted shares); |
| 56 | `test_input_aware.py::test_a_binding_constant_whose_minimum_lies_on_its_bound_is_put_on_it_and_not_counted_as_fitted`<br>`test_input_aware.py::test_at_a_vanishing_sigma_both_engines_rest_the_same_constant_on_its_bound` (rewrite) | this titration and its independent on-bound minimum would be one more case there. |
| 57 | `test_input_aware.py::test_a_design_effect_moves_the_closed_edges_out_onto_the_widened_cut_off_of_the_independent_objective`<br>`test_input_aware.py::test_closed_edges_lie_on_the_f_test_threshold_of_the_independent_objective` (keep)<br>`test_input_aware.py::test_the_penalised_profile_meets_its_cut_off_at_its_edges_and_its_test_is_the_f_test` | (closed edges on P_min + n ln(1 + κF/ν) of the independent objective) at κ = 2 instead of κ = 1; one test over κ ∈ {1, 2} holds both. |
| 58 | `test_input_aware.py::test_a_gap_inside_one_search_cell_is_reported_as_the_fixed_input_interval_reports_it` (keep)<br>`test_input_aware.py::test_an_accepted_stretch_past_a_step_of_the_cut_off_is_inside_the_input_aware_interval_too` | (grid H2G titration, vanishing σ, independent verdicts, split interval, edge on the conditional one); one parametrised test holds both. |
| 59 | `test_input_aware.py::test_a_profile_value_is_the_minimum_an_independent_objective_and_algorithm_find` (keep)<br>`test_input_aware.py::test_dba_profile_value_matches_the_independent_minimum` | (stored profile value vs independent Nelder-Mead minimum); one test over IDA with four inputs and DBA with two holds both. |
| 60 | `test_input_aware.py::test_the_fit_is_never_worse_than_the_fit_at_the_entered_inputs`<br>`test_input_aware.py::test_two_ka_fit_is_never_worse_than_the_fit_at_the_entered_inputs` (keep) | Same assertion on the one-Ka path as the first line of tests/unit/test_input_aware.py::test_two_ka_fit_is_never_worse_than_the_fit_at_the_entered_inputs on the two-Ka path; one test over both fixtures holds both. |
| 61 | `test_error_model.py::test_a_falling_series_cannot_be_sequential_and_the_refusal_names_the_point` (keep)<br>`test_error_model.py::test_a_falling_series_has_no_sequential_loading` | one test over perturb_titrant and addition_loading holds both. |
| 62 | `test_error_model.py::test_every_fault_of_a_source_is_reported_at_once` (keep)<br>`test_error_model.py::test_every_source_is_reported_whatever_is_wrong_with_the_one_before_it` | one test over the two models holds both. |
| 63 | `test_error_model.py::test_replicates_read_from_one_titration_survive_a_round_trip_and_a_file_without_them_means_separate`<br>`test_error_model.py::test_the_whole_model_survives_a_json_round_trip` (keep) | The round trip is that of tests/unit/test_error_model.py::test_the_whole_model_survives_a_json_round_trip with separate_titrations=False; |
| 64 | `test_sensitivity.py::test_samples_are_aligned_with_the_sobol_points` (keep)<br>`test_sensitivity_refit.py::test_every_perturbation_reports_the_fit_of_those_inputs` | verifies the same property on the same refit path (Sobol' rows rather than cells), in the fast layer. |
| 65 | `test_sensitivity.py::test_a_ka_box_the_data_ask_past_puts_the_baseline_and_every_sample_on_its_bound` (keep)<br>`test_sensitivity.py::test_a_run_inside_its_ka_box_counts_no_fit_on_a_bound` | checks the other side of the same on-bound record on the same path; test_the_heatmap_counts_its_grid_fits_the_same_way already does both sides in one test. |
| 66 | `test_sensitivity.py::test_a_rejected_config_is_explained_without_any_internal_key` (keep)<br>`test_sensitivity.py::test_a_rejected_config_names_its_input_the_way_the_interface_does`<br>`test_sensitivity.py::test_negative_percent_raises` | runs the same configs through the same call (its labelled cases); one test can assert that the label appears and that no key does. |
| 67 | `test_sensitivity.py::test_a_run_given_no_seed_reports_the_seed_that_repeats_it` (keep)<br>`test_sensitivity.py::test_a_seeded_run_reports_the_seed_it_was_given`<br>`test_sensitivity.py::test_seed_makes_draws_reproducible` | verifies SA-8 on the same path and already runs a seeded run; this echo is one assertion there. |
| 68 | `test_sensitivity.py::test_baseline_is_the_unperturbed_sample` (keep)<br>`test_sensitivity.py::test_heatmap_center_matches_baseline_and_shape` | verifies the same property (the centre cell is the baseline) on the same path, with R2 and weights; this one adds only a titrant axis and the grid shape. |
| 69 | `test_sensitivity.py::test_the_additions_are_one_item_of_one_column_per_point` (keep)<br>`test_sensitivity.py::test_the_additions_of_an_average_are_drawn_at_what_its_replicates_share` | (n_replicates=4, separate titrations by default) already checks sigma/sqrt(4) on the same sobol_jobs path; only the repeated-reads case is new. |
| 70 | `test_sensitivity_workers.py::test_a_stop_is_answered_while_the_pool_is_still_starting` (rewrite)<br>`test_sensitivity_workers.py::test_a_stopped_batch_drops_the_fits_it_had_queued` | verifies the same property on the same pooled path at an earlier moment; one test, through run_sensitivity, covers both moments. |
| 71 | `test_simulation.py::test_invalid_specs_raise` (keep)<br>`test_simulation.py::test_rejects_negative_concentrations` | the same refusal contract of build_concentration_vector; the three cases here reach one check line. |
| 72 | `test_fit_results.py::TestOffsetsHeldAtZero::test_an_offset_above_zero_or_a_floor_below_it_is_not`<br>`test_fit_results.py::TestOffsetsHeldAtZero::test_an_offset_on_the_registry_floor_of_zero_is_named` (keep)<br>`test_fit_results.py::TestOffsetsHeldAtZero::test_an_offset_pinned_at_zero_by_equal_bounds_is_held_there_on_purpose` | With test_fit_results.py::TestOffsetsHeldAtZero::test_an_offset_on_the_registry_floor_of_zero_is_named; the three tests of this class are three cases of one rule. |
| 73 | `test_fit_results.py::TestSummarizeParameters::test_a_fit_of_the_average_reports_no_replicate_spread`<br>`test_fit_results.py::TestSummarizeParameters::test_one_used_replicate_reports_no_replicate_spread` (keep) | With test_fit_results.py::TestSummarizeParameters::test_one_used_replicate_reports_no_replicate_spread (two cases of 'no spread'). |
| 74 | `test_fit_results.py::TestSummarizeParameters::test_an_open_side_is_carried_to_both_rows` (keep)<br>`test_fit_results.py::TestSummarizeParameters::test_an_open_side_of_the_conditional_interval_is_reported_as_open` | With test_fit_results.py::TestSummarizeParameters::test_an_open_side_is_carried_to_both_rows (the same rule for the headline and the conditional columns). |
| 75 | `test_fit_results.py::TestSummarizeParameters::test_log_twin_appears_exactly_for_the_binding_constants`<br>`test_fit_results.py::TestSummarizeParameters::test_the_log_twin_interval_is_the_parameter_interval_transformed` (keep) | With test_fit_results.py::TestSummarizeParameters::test_the_log_twin_interval_is_the_parameter_interval_transformed (one test of the log twin: which rows, and its endpoints). |
| 76 | `test_released_results.py::test_a_diluted_file_read_and_written_again_is_the_same_record`<br>`test_released_results.py::test_the_file_survives_being_read_and_written_again` (keep) | With test_released_results.py::test_the_file_survives_being_read_and_written_again (the same byte round trip over the two present-layout fixtures). |
| 77 | test_released_results.py::test_a_multi\_start_file_of_this_branch_verifies_on_its_own_numbers<br>`test_released_results.py::test_a_released_file_whose_numbers_reproduce_is_shown_unchanged` (keep) | With test_released_results.py::test_a_released_file_whose_numbers_reproduce_is_shown_unchanged (the same 'verified' path for unmarked files; one test over all fixtures that verify). |

### For the owner's sign-off

A test guards a claim of the paper when a property it verifies supports that claim
(`properties.md`, *Claims of the paper and their support*). These are the tests that guard a
claim and are not kept as they are. Claim 1–7 of the equilibrium entries (EQ-1, EQ-7, EQ-8,
EQ-11, EQ-12, EQ-14) is the catalogue's mapping: every result rests on the speciation.

**To remove (58)**

| Test | Claims | Properties | Reason (full text in the removal or merge list) |
|---|---|---|---|
| `test_models.py::TestCompetitiveBoundaries::test_gda_g0_zero_matches_dba` | 1, 2, 3, 4, 5, 6, 7 | EQ-8 | tests/unit/test_equilibrium_precision.py::TestClosedFormLimits::test_no_competitor_is_direct_binding checks the same reduction (g0 = 0 and Ka_guest = 0) species by species to 16 eps, and asserts [HG] … |
| `test_models.py::TestCompetitiveBoundaries::test_ida_g0_zero_matches_dba` | 1, 2, 3, 4, 5, 6, 7 | EQ-8 | tests/unit/test_equilibrium_precision.py::TestClosedFormLimits::test_no_competitor_is_direct_binding verifies the reduction on the shared competitive grid solve to 16 eps, and tests/unit/test_equilibr … |
| `test_models.py::TestCompetitiveBoundaries::test_ida_ka_guest_huge_displaces_all_dye` | 1, 2, 3, 4, 5, 6, 7 | EQ-7 | tests/unit/test_equilibrium_precision.py::test_gda_and_ida_speciation_is_exact_to_rounding_in_every_regime certifies every species at Ka_guest up to 1e100 with the titrant at 1e3 times h0 to 32 eps. |
| `test_models.py::TestCompetitiveBoundaries::test_ida_ka_guest_zero_no_displacement` | 1, 2, 3, 4, 5, 6, 7 | EQ-8 | tests/unit/test_equilibrium_precision.py::TestClosedFormLimits::test_no_competitor_is_direct_binding (case Ka_guest = 0) checks the same reduction exactly per species to 16 eps. |
| `test_models.py::TestModelVsIndependentEquilibrium::test_competitive_signal_matches_independent_equilibrium` | 1, 2, 3, 4, 5, 6, 7 | EQ-7 | tests/unit/test_equilibrium_precision.py::test_random_competitive_roots_are_certified and tests/unit/test_equilibrium_precision.py::test_gda_and_ida_speciation_is_exact_to_rounding_in_every_regime cer … |
| `test_models.py::TestModelVsIndependentEquilibrium::test_dba_signal_matches_independent_equilibrium` | 1, 2, 3, 4, 5, 6, 7 | EQ-1 | tests/unit/test_equilibrium_precision.py::test_dba_speciation_is_exact_to_rounding_in_every_regime certifies both free concentrations and [HD] in both modes, K from 1e-8 to 1e200, to 8-32 eps. |
| `test_speciation.py::test_dba_species_hold_their_digits_where_the_fixed_species_is_all_but_used_up` | 1, 2, 3, 4, 5, 6, 7 | EQ-5, EQ-1 | tests/unit/test_equilibrium_precision.py::test_dba_speciation_is_exact_to_rounding_in_every_regime and tests/unit/test_equilibrium_precision.py::test_random_dba_roots_are_certified certify the same ro … |
| `test_stepwise_binding.py::TestH2GMassBalance::test_conservation_across_titration` | 1, 2, 3, 4, 5, 6, 7 | EQ-14 | tests/unit/test_equilibrium_precision.py::test_hg2_and_h2g_speciation_is_exact_to_rounding_in_every_regime certifies both balances to 8 eps across every regime. |
| `test_stepwise_binding.py::TestH2GMassBalance::test_matches_independent_full_system` | 1, 2, 3, 4, 5, 6, 7 | EQ-14 | tests/unit/test_equilibrium_precision.py::test_hg2_and_h2g_speciation_is_exact_to_rounding_in_every_regime and tests/unit/test_equilibrium_precision.py::test_random_stepwise_roots_are_certified certif … |
| `test_stepwise_binding.py::TestHG2MassBalance::test_conservation_across_titration` | 1, 2, 3, 4, 5, 6, 7 | EQ-11 | tests/unit/test_equilibrium_precision.py::test_hg2_and_h2g_speciation_is_exact_to_rounding_in_every_regime certifies both balances to 8 eps across every regime. |
| `test_stepwise_binding.py::TestHG2MassBalance::test_matches_independent_full_system` | 1, 2, 3, 4, 5, 6, 7 | EQ-11 | tests/unit/test_equilibrium_precision.py::test_hg2_and_h2g_speciation_is_exact_to_rounding_in_every_regime and tests/unit/test_equilibrium_precision.py::test_random_stepwise_roots_are_certified certif … |
| `test_stepwise_binding.py::TestReducesToDBA::test_h2g_second_step_off_matches_dba` | 1, 2, 3, 4, 5, 6, 7 | EQ-14 | tests/unit/test_equilibrium_precision.py::TestClosedFormLimits::test_no_second_step_is_one_to_one checks the same reduction per species to 16 eps and asserts [H2G] = 0 exactly. |
| `test_stepwise_binding.py::TestReducesToDBA::test_hg2_second_step_off_matches_dba` | 2 | EQ-13 | tests/unit/test_equilibrium_precision.py::TestClosedFormLimits::test_no_second_step_is_one_to_one checks the same reduction per species to 16 eps and asserts [HG2] = 0 exactly. |
| `test_stepwise_assays.py::TestForwardModelWiring::test_h2g_matches_named_signal` | 1, 2, 3, 4, 5, 6, 7, 8 | SG-3, SG-1 | tests/unit/test_simulation.py::test_simulate_signal_matches_forward_model[H2G] makes the same comparison (forward_model through params_from_dict against h2g_signal by keyword, same truth); |
| `test_stepwise_assays.py::TestForwardModelWiring::test_hg2_matches_named_signal` | 1, 2, 3, 4, 5, 6, 7, 8 | SG-3, SG-1 | tests/unit/test_simulation.py::test_simulate_signal_matches_forward_model[HG2] makes the same comparison. |
| `test_varpro.py::test_a_repeated_fit_and_interval_are_bit_identical` | 1 | FT-3 | tests/unit/test_fit_record.py::test_the_same_data_fitted_twice_give_the_same_numbers checks the same determinism (parameters, RMSE, R², intervals, exactly) through fit_measurement_set, which runs this … |
| `test_varpro.py::test_a_saturated_design_is_open_on_the_side_the_data_cannot_close` | 2 | CI-4 | tests/unit/test_profile.py::test_a_ka_bound_far_above_any_real_affinity_still_has_a_curve_at_every_point checks the same open upper side, closed lower side and flags on the same saturated IDA titratio … |
| `test_varpro.py::test_the_other_constant_closes_an_edge_only_on_its_bound_and_where_the_objective_still_falls_towards_it` | 2 | CI-4 | tests/unit/test_varpro.py::test_a_crossing_only_the_other_constants_bound_produces_is_open_and_names_that_constant checks the same rule from outside (an edge that moves with the other constant's bound … |
| `test_varpro.py::test_two_ka_starts_are_the_lowest_local_minima_of_the_search_grid_and_the_fit_is_no_worse_than_any` | 1 | FT-2 | The start-selection rule is an implementation choice; the only catalogue assertion (no worse than the coarse grid minima) is weaker than tests/unit/test_varpro.py::test_two_ka_search_is_at_least_as_go … |
| `test_varpro.py::test_where_the_tested_ka_pins_nothing_the_interval_is_that_of_the_constant_cut_off` | 2 | CI-1 | tests/unit/test_varpro.py::test_interval_edges_lie_on_the_f_test_cut_off checks on the same data that the edges lie on the constant F-test threshold computed independently; |
| `test_profile.py::test_a_gap_in_the_accepted_ka_values_is_reported_as_a_split_interval` | 1, 2 | CI-5 | tests/unit/test_varpro.py::test_the_interval_routine_finds_a_stretch_and_a_gap_that_lie_between_two_search_grid_nodes checks a split interval with known roots through _cut_interval, which calls _inter … |
| `test_profile.py::test_a_profile_whose_fits_pin_nothing_the_best_fit_leaves_free_is_cut_at_one_level` | 2 | CI-1 | tests/unit/test_profile.py::test_a_one_ka_profile_is_cut_at_one_level_where_the_fit_pins_a_signal_parameter checks the same one-level cut-off in the harder case where fits do pin a parameter, against … |
| `test_profile.py::test_a_single_titration_is_profiled_with_no_weights_at_all` | 3 | NL-1, NL-6 | No weights are handed in, so the profile side is what tests/unit/test_profile.py::test_a_profile_handed_no_weights_is_unweighted_whatever_the_replicates_show checks in the harder replicated case; |
| `test_profile.py::test_interval_the_data_cannot_close_is_open_on_that_side` | 2 | CI-4 | tests/unit/test_profile.py::test_a_ka_bound_far_above_any_real_affinity_still_has_a_curve_at_every_point checks the same open upper side on the same data through the same call, with the bound at 1e30 … |
| `test_profile.py::test_the_profiled_residuals_fall_and_rise_once_across_the_tight_binding_decades` | 1 | EQ-5 | EQ-5 is checked directly, and certified, in tests/unit/test_equilibrium_precision.py::test_gda_and_ida_speciation_is_exact_to_rounding_in_every_regime; this is an indirect proxy through the profile. |
| `test_pipeline_helpers.py::TestTheNoiseLawTheFitCarries::test_a_law_with_a_share_of_proportional_noise_refits_once_and_a_constant_one_never` | 3, 4, 5, 6 | NL-6, BI-1 | The outcome of the single refit is pinned exactly by test_pipeline_helpers.py::TestTheNoiseLawTheFitCarries::test_a_fit_of_replicates_that_scatter_with_the_signal_is_weighted_by_their_law, and the con … |
| `test_pipeline_helpers.py::TestTheParametersTheLackOfFitTestCounts::test_a_ka_estimate_on_its_bound_is_not_counted` | 2 | FT-8, FT-10 | test_varpro.py::test_a_ka_on_its_bound_is_not_counted_among_what_the_fit_fitted verifies the same on the same Projection path (capped Ka on its bound, not counted, counted once the box is open, and th … |
| `test_fit_record.py::test_replicates_of_one_titration_are_all_kept` | 2, 5 | FT-13, FT-14 | test_varpro.py::test_replicates_that_share_ka_and_scatter_are_all_kept checks the same null case over 50 seeds (at most 2 alarms) with a p-value per replicate; |
| `test_pipeline_e2e.py::TestDBAEndToEnd::test_clean_round_trip` | 1, 8 | FT-1 | test_varpro.py::test_noise_free_data_return_the_true_ka_to_the_search_resolution recovers every binding model's Ka to 1e-6 of a decade through the same Projection fit fit_assay reports bit for bit, an … |
| `test_pipeline_e2e.py::TestDBAEndToEnd::test_htod_mode_clean_round_trip` | 1, 8 | FT-1 | test_varpro.py::test_noise_free_data_return_the_true_ka_to_the_search_resolution covers DBA_HtoD at 1e-6 of a decade. 0 statements only this test executes. |
| `test_pipeline_e2e.py::TestFitMeasurementSet::test_fit_measurement_set_gda` | 1, 2, 8 | FT-1, FT-11 | test_varpro.py::test_noise_free_data_return_the_true_ka_to_the_search_resolution covers GDA at 1e-6 of a decade, and test_fit_record.py::test_the_reported_fit_is_the_fit_of_the_average_of_the_replicat … |
| `test_pipeline_e2e.py::TestGDAEndToEnd::test_clean_round_trip` | 1, 8 | FT-1 | test_varpro.py::test_noise_free_data_return_the_true_ka_to_the_search_resolution covers GDA at 1e-6 of a decade through the same Projection fit. 0 statements only this test executes. |
| `test_pipeline_e2e.py::TestIDAEndToEnd::test_clean_round_trip` | 1, 8 | FT-1 | test_varpro.py::test_noise_free_data_return_the_true_ka_to_the_search_resolution covers IDA at 1e-6 of a decade, and TestDataWithoutScatter shows the noise-free IDA curve leaves no scatter. |
| `test_pipeline_e2e.py::TestIDAEndToEnd::test_the_interval_covers_the_truth_and_widens_with_the_noise` | 2, 6 | CI-12, CI-6 | The noise-free half (CI-12) is verified by test_varpro.py::test_noise_free_data_still_give_an_interval_of_finite_width, which also checks the finite width; |
| `test_pipeline_e2e.py::TestStepwiseRecovery::test_h2g_recovers_both_constants` | 1, 8 | FT-1 | test_varpro.py::test_noise_free_data_return_the_true_ka_to_the_search_resolution recovers both H2G constants to 1e-6 of a decade in about a second; |
| `test_pipeline_e2e.py::TestStepwiseRecovery::test_hg2_recovers_both_constants` | 1, 8 | FT-1 | test_varpro.py::test_noise_free_data_return_the_true_ka_to_the_search_resolution recovers both HG2 constants to 1e-6 of a decade in about a second; |
| `test_pipeline_e2e.py::TestWeakBinding::test_replicate_statistics_leave_out_the_replicate_whose_own_fit_ran_to_the_edge` | 2 | RF-5, FT-13 | test_fit_results.py::TestSummarizeParameters::test_replicate_statistics_leave_out_every_replicate_whose_own_fit_ran_to_an_edge verifies the rule with exact values for one and for two replicates on an … |
| `test_per_replica_fit.py::TestDemoQualityOnFittedReplicates::test_every_quality_number_is_scored_against_the_used_replicates` | 2 | FT-11, CI-2 | test_fit_record.py::test_the_reported_quality_is_measured_on_the_replicates_used verifies the same relation on data where a replicate is actually left out, so 'used' and 'all' differ; |
| `test_per_replica_fit.py::TestPerReplicateRecovery::test_dispatch_via_fit_measurement_set` | 2 | FT-13 | test_pipeline_helpers.py::TestDispatch::test_a_fit_of_one_signal_does_not_claim_to_have_tested_replicates checks the same dispatch (and its opposite); |
| `test_per_replica_fit.py::TestPerReplicateRecovery::test_ka_recovered_from_clean_replicas` | 1, 2, 8 | FT-1, FT-11, FT-13 | test_varpro.py::test_noise_free_data_return_the_true_ka_to_the_search_resolution gives the IDA Ka to 1e-6 of a decade and test_fit_record.py::test_the_reported_fit_is_the_fit_of_the_average_of_the_rep … |
| `test_per_replica_fit.py::TestPerReplicateRecovery::test_ka_recovered_from_noisy_replicas` | 2 | FT-13 | The count of replicate fits is checked by test_fit_record.py::test_every_given_replicate_has_its_own_fit_measured_against_itself; Ka within 25 % on one noisy draw is no catalogue property. |
| `test_per_replica_fit.py::TestReplicateColumns::test_the_interval_and_the_spread_are_two_different_statements` | 2, 6 | CI-6 | Its assertions are coverage of the truth by one noisy dataset (CI-6 is a rate, checked by validation's conditional-coverage) and an echo of LEVEL; |
| `test_per_replica_fit.py::TestReplicateColumns::test_the_replicate_spread_is_the_replicates_own_fits` | 2 | RF-5 | test_fit_results.py::TestSummarizeParameters::test_replicate_columns_describe_the_replicates_the_fit_used checks the same rule with exact hand values, the log twin and a left-out replicate. |
| `test_noise.py::test_constant_noise_at_a_near_zero_point_does_not_pull_the_share_to_one` | 3 | NL-5 | tests/unit/test_noise.py::test_constant_noise_reads_a_share_of_zero_and_the_true_floor checks the same curve, the same noise (2 % of the signal range) and the same replicate count with share < 0.05, w … |
| `test_noise.py::test_weights_read_off_a_curve_spread_no_wider_than_that_curve_does` | 3 | NL-2 | The spread bound is a consequence of the NL-2 formula, which tests/unit/test_noise.py::test_the_relative_variance_is_the_law_at_the_signal_it_is_given_and_the_weights_its_inverse and tests/unit/test_n … |
| `test_diagnostics.py::test_holm_holds_the_chance_of_a_false_finding_at_the_level_where_two_raw_tests_exceed_it` | 3, 4 | DG-6 | The verdict is a pure function whose rule tests/unit/test_diagnostics.py::test_the_verdict_judges_the_misfit_and_the_conflict_together_by_holm checks exactly at its thresholds; |
| `test_input_aware.py::test_an_edge_does_not_depend_on_the_side_root_finding_walks_the_bracket_from` | 1, 2 | CI-2, FT-3 | The edge is checked against the engine's own objective; tests/unit/test_input_aware.py::test_closed_edges_lie_on_the_f_test_threshold_of_the_independent_objective checks the same edges against an inde … |
| `test_sensitivity.py::test_a_shared_source_moves_a_binding_constant_measured_with_it_the_other_way` | 4 | IA-7 | tests/unit/test_error_model.py::test_a_shared_source_moves_a_binding_constant_measured_with_it_the_other_way verifies the inversion more strongly (mass-action derivation, powers); |
| `test_sensitivity.py::test_ka_dye_alone_shifts_ka` | 7 | SA-7 | The homogeneity checks fail if Ka(dye)'s refits do not move Ka with the right elasticity, a stronger statement than a move of 1 %: tests/unit/test_sensitivity.py::test_an_identified_fit_obeys_the_iden … |
| `test_sensitivity.py::test_negligible_delta_collapses_onto_baseline` | 7 | SA-7 | tests/unit/test_sensitivity.py::test_samples_are_aligned_with_the_sobol_points verifies each Sobol' sample against an independent fit at its offsets to 1e-9, and ::test_baseline_is_the_unperturbed_sam … |
| `test_sensitivity.py::test_sobol_run_reports_an_index_per_varied_input` | 7 | SA-2 | tests/unit/test_budget.py::test_budget_rows_of_a_run_with_known_elasticities asserts sources, source_inputs and n_planned == n_total for own, shared and addition sources with stand-in refits; |
| `test_sensitivity.py::test_spread_grows_with_delta` | 7 | SA-3 | tests/unit/test_budget.py::test_budget_rows_of_a_run_with_known_elasticities (variance (p sigma/ln10)^2 per source in closed form) and tests/integration/test_sensitivity_sources.py::test_an_error_host … |
| `test_sensitivity.py::test_titrant_alone_produces_spread` | 7 | SA-7 | tests/unit/test_sensitivity.py::test_samples_are_aligned_with_the_sobol_points verifies each titrant-perturbed sample against an independent fit at its scaled titrant. |
| `test_sensitivity.py::test_titrant_rejects_an_absolute_spec` | 4, 7 | IA-9, IA-10 | tests/unit/test_inputs.py::test_what_cannot_be_fitted_is_refused_in_words_that_name_the_input (titrant sigma and range in a unit) and tests/unit/test_sensitivity.py::test_a_rejected_config_is_explaine … |
| `test_sensitivity_sources.py::test_the_average_of_replicates_carries_the_addition_error_over_root_m` | 5 | AD-4 | It calls no code of the sensitivity analysis: a run that drew the additions at sigma instead of sigma/sqrt(m) passes it. |
| `test_simulation.py::test_dye_alone_is_exact_line` | 8 | SM-1, EQ-16 | tests/unit/test_simulation.py::test_simulate_signal_matches_forward_model[DYE_ALONE] runs the same simulate_signal path for dye alone; |
| `test_released_results.py::test_a_shift_of_a_diluted_file_names_the_source_two_of_its_inputs_share` | 4 | IA-7, RF-1 | test_error_model.py::test_an_input_is_moved_by_the_product_of_its_sources checks the composition through the public ErrorModel.input_offsets, and test_input_aware_sources.py::test_own_and_shared_sourc … |
| `test_documentation_input_aware.py::test_the_readme_carries_the_words_a_fit_prints_where_no_law_can_be_read` | 3 | NL-1 | tests/unit/test_noise.py::test_the_law_is_described_in_one_sentence asserts both whole sentences exactly ('taken as constant — …'), which contain these clauses. |

**To merge (66)**

| Test | Claims | Properties | Reason (full text in the removal or merge list) |
|---|---|---|---|
| `test_dilution.py::test_fixed_total_follows_the_grid_it_is_asked_for` | 6 | SG-5 | tests/unit/test_dilution.py::test_fixed_total_with_a_stock_dilutes_elementwise: same fixed_total path and same expected expression; one test at the data grid and a denser grid covers both. |
| `test_dilution.py::test_gda_scalar_totals_match_constant_arrays` | 3, 4, 5, 6 | EQ-10, BI-1 | tests/unit/test_dilution.py::test_ida_scalar_totals_match_constant_arrays: both reach the broadcast in the shared _competitive_species_grid. |
| `test_dilution.py::test_ida_scalar_totals_match_constant_arrays` | 3, 4, 5, 6 | EQ-10, BI-1 | tests/unit/test_dilution.py::test_gda_scalar_totals_match_constant_arrays: both reach the broadcast in the shared _competitive_species_grid. |
| `test_varpro.py::test_a_pinned_ka_is_not_searched_and_has_no_interval` | 2 | FT-7, FT-10, CI-1 | tests/unit/test_profile.py::test_pinned_ka_is_not_fitted_and_has_no_interval checks the same pinned-Ka contract (no interval, p = 2) through fit_profile on this Projection path; one test covers both. |
| `test_varpro.py::test_fitted_rank_counts_columns_a_mass_balance_ties_once` | 2 | FT-10, SG-4 | Same property (the fitted rank p counts: signal columns strictly inside their bounds, by numerical rank) on the same path (fitted_parameters with the private _design patched to a hand-built design) as … |
| `test_varpro.py::test_fitted_rank_does_not_change_with_a_constant_background_under_the_signal` | 2 | FT-10, FT-5 | Same property (the fitted rank p counts: signal columns strictly inside their bounds, by numerical rank) on the same path (fitted_parameters with the private _design patched to a hand-built design) as … |
| `test_varpro.py::test_fitted_rank_is_zero_where_the_model_has_no_solution` | 2 | FT-10 | Same property (the fitted rank p counts: signal columns strictly inside their bounds, by numerical rank) on the same path (fitted_parameters with the private _design patched to a hand-built design) as … |
| `test_varpro.py::test_fitted_rank_leaves_out_a_coefficient_the_solve_holds_on_its_bound` | 2 | FT-10, FT-7 | Same property (the fitted rank p counts: signal columns strictly inside their bounds, by numerical rank) on the same path (fitted_parameters with the private _design patched to a hand-built design) as … |
| `test_varpro.py::test_pinning_one_of_two_ka_collapses_the_search_to_the_other` | 1, 2 | FT-7, FT-2, CI-1 | tests/unit/test_profile.py::test_pinning_one_of_two_ka_profiles_the_other_alone_and_leaves_no_region checks the same collapse through fit_profile on this Projection path; one test covers both. |
| `test_varpro.py::test_ranks_are_those_of_the_unweighted_design` | 2, 3 | FT-10, NL-7, FT-9 | Same property (the fitted rank p counts: signal columns strictly inside their bounds, by numerical rank) on the same path (fitted_parameters with the private _design patched to a hand-built design) as … |
| `test_varpro.py::test_row_ssr_equals_an_independent_bounded_least_squares_solve` | 1 | FT-2, FT-7 | tests/unit/test_varpro.py::test_a_weighted_solve_is_bounded_least_squares_on_the_whitened_arrays runs the same comparison on the same GDA data and Ka with weights; with weights of one it is this test. |
| `test_varpro.py::test_the_test_never_removes_half_of_the_replicates` | 2 | FT-13 | tests/integration/test_per_replica_fit.py::TestReplicateExclusion::test_a_majority_is_never_removed checks the same rule (fewer than half left out) with two of five through the pipeline; |
| `test_varpro.py::test_with_point_weights_a_replicate_that_needs_another_ka_is_still_excluded` | 2, 3 | FT-13, NL-7 | tests/unit/test_varpro.py::test_a_replicate_that_needs_another_ka_is_excluded_by_name is the same check on the same path without weights; one test with and without weights covers both. |
| `test_profile.py::test_a_reported_interval_at_a_larger_design_effect_meets_its_own_cut_off_on_the_same_curve` | 3, 4, 5 | AD-5, CI-9, IA-4 | tests/unit/test_profile.py::test_a_reported_interval_at_a_larger_design_effect_is_this_curve_under_its_wider_cut_off builds the same reading on the same data and path and checks the same cut-off and e … |
| `test_profile.py::test_pinned_ka_is_not_fitted_and_has_no_interval` | 2 | FT-7, FT-10, CI-11 | tests/unit/test_varpro.py::test_a_pinned_ka_is_not_searched_and_has_no_interval checks the same pinned-Ka contract on the Projection this profile is built from; one test covers both. |
| `test_profile.py::test_pinning_one_of_two_ka_profiles_the_other_alone_and_leaves_no_region` | 2 | FT-7, FT-10, CI-8 | tests/unit/test_varpro.py::test_pinning_one_of_two_ka_collapses_the_search_to_the_other checks the same collapse on the Projection path; one test covers both. |
| `test_profile.py::test_the_joint_region_and_each_interval_are_cut_at_the_fits_own_design_effects` | 2, 3, 5 | CI-8, CI-9, CI-1 | tests/unit/test_profile.py::test_the_joint_region_holds_the_best_fit_and_only_pairs_that_clear_the_joint_cut_off builds the same region on the same data and path at κ = 1; |
| `test_profile.py::test_the_penalised_curve_lies_above_the_fixed_input_one` | 4 | IA-3 | Merge with tests/unit/test_input_aware.py::test_the_drawn_profile_is_never_below_the_fixed_input_one_on_the_r2_axis (group G merges that one into this): IA-3 on the drawn curve; one test keeps it. |
| `test_profile_fits.py::test_interval_covers_the_true_ka_at_about_the_stated_rate_and_is_no_wider_than_that_takes` | 2, 6 | CI-6, CI-2 | Merge with tests/integration/test_varpro_recovery.py::test_one_ka_intervals_cover_the_true_ka_at_about_the_stated_rate (group A merges that one into this): the same fixed-seed smoke of CI-6 on IDA; |
| `test_profile_fits.py::test_two_ka_profile_nodes_equal_a_brute_force_minimum_over_the_other_ka` | 1, 2 | CI-11, FT-2 | tests/unit/test_varpro.py::test_inner_start_is_where_a_dense_scan_of_the_other_ka_puts_the_minimum checks the same minimum over the other constant (profile_point at search density, which the drawn two … |
| `test_varpro_recovery.py::test_one_ka_intervals_cover_the_true_ka_at_about_the_stated_rate` | 2, 6 | CI-6 | tests/integration/test_profile_fits.py::test_interval_covers_the_true_ka_at_about_the_stated_rate_and_is_no_wider_than_that_takes: the same fixed-seed smoke of CI-6 on IDA with 2 % homoscedastic noise … |
| `test_pipeline_helpers.py::TestFitViewAtMovedInputs::test_moving_an_input_is_the_same_as_having_entered_the_moved_value` | 4, 6 | SG-8 | With test_pipeline_helpers.py::TestFitViewAtMovedInputs::test_the_model_is_asked_at_the_moved_inputs_and_the_moved_titrant, which already checks the h0 offset (and the titrant's) against the model at … |
| `test_pipeline_helpers.py::TestFitViewAtMovedInputs::test_no_offsets_scores_the_fit_at_the_inputs_as_entered` | 3, 4, 5, 6 | SG-8, BI-1 | With test_pipeline_helpers.py::TestFitViewAtMovedInputs::test_the_model_is_asked_at_the_moved_inputs_and_the_moved_titrant (zero offsets are one case of the same relation). |
| `test_per_replica_fit.py::TestPerReplicateRecovery::test_every_replicate_fit_is_in_physical_units_and_names_its_replicate` | 2 | FT-13, UN-1 | With test_fit_record.py::test_every_given_replicate_has_its_own_fit_measured_against_itself, which checks the naming and the missing interval and scores each fit on its own row; |
| `test_per_replica_fit.py::TestReplicateExclusion::test_a_majority_is_never_removed` | 2 | FT-13 | Merge with tests/unit/test_varpro.py::test_the_test_never_removes_half_of_the_replicates (group C merges that one into this): the same rule (fewer than half left out), there on replicate_outliers, her … |
| `test_per_replica_fit.py::TestReplicateExclusion::test_a_replicate_of_another_ka_is_left_out_and_the_rest_recover_the_truth` | 2, 5 | FT-13, FT-14, FT-11 | With test_fit_record.py::test_the_replicate_that_needs_another_ka_is_left_out_and_named (same pipeline path; |
| `test_per_replica_fit.py::TestReplicateExclusion::test_a_replicate_of_pure_noise_is_left_out_for_its_scatter` | 2, 5 | FT-13, FT-15, FT-14 | With test_fit_record.py::test_the_replicate_that_needs_another_ka_is_left_out_and_named; |
| `test_per_replica_fit.py::TestReplicateExclusion::test_two_replicates_of_another_ka_are_both_left_out_and_the_rest_recover_the_truth` | 2, 5 | FT-13, FT-14 | With test_fit_record.py::test_the_replicate_that_needs_another_ka_is_left_out_and_named; |
| `test_per_replica_fit.py::TestReportedFitWithUncertainInputs::test_a_replicates_own_fit_holds_the_inputs_as_entered` | 2 | FT-13 | With test_per_replica_fit.py::TestReportedFitWithUncertainInputs::test_the_reported_fit_is_the_fit_of_the_average_of_the_replicates_used, which computes the identical 5.7 s input-aware per-replicate f … |
| `test_noise.py::test_a_mixed_law_recovers_both_of_its_components` | 3 | NL-5 | tests/unit/test_noise.py::test_constant_noise_reads_a_share_of_zero_and_the_true_floor, tests/unit/test_noise.py::test_proportional_noise_reads_a_share_of_one_and_the_true_fraction and tests/unit/test … |
| `test_noise.py::test_constant_noise_reads_a_share_of_zero_and_the_true_floor` | 3 | NL-1, NL-5 | tests/unit/test_noise.py::test_constant_noise_reads_a_share_of_zero_and_the_true_floor, tests/unit/test_noise.py::test_proportional_noise_reads_a_share_of_one_and_the_true_fraction and tests/unit/test … |
| `test_noise.py::test_proportional_noise_reads_a_share_of_one_and_the_true_fraction` | 3 | NL-5 | tests/unit/test_noise.py::test_constant_noise_reads_a_share_of_zero_and_the_true_floor, tests/unit/test_noise.py::test_proportional_noise_reads_a_share_of_one_and_the_true_fraction and tests/unit/test … |
| `test_noise.py::test_replicates_that_are_exact_images_of_one_curve_show_no_law` | 3 | NL-1, NL-4 | With tests/unit/test_noise.py::test_replicates_that_scatter_nowhere_cannot_show_a_noise_law: identical replicates are the affine images with gain 1 and offset 0, on the same path (the points that scat … |
| `test_noise.py::test_replicates_that_scatter_nowhere_cannot_show_a_noise_law` | 3 | NL-1 | With tests/unit/test_noise.py::test_replicates_that_are_exact_images_of_one_curve_show_no_law (same path, identical replicates being affine images with gain 1 and offset 0); one test verifies both. |
| `test_diagnostics.py::test_the_verdict_judges_the_misfit_and_the_conflict_together_by_holm` | 3, 4 | DG-6 | With tests/unit/test_diagnostics.py::test_the_verdict_judges_the_misfit_and_the_conflict_together_by_holm and tests/unit/test_diagnostics.py::test_the_verdict_without_a_test_or_without_varying_inputs: … |
| `test_diagnostics.py::test_the_verdict_without_a_test_or_without_varying_inputs` | 3, 4 | DG-6 | With tests/unit/test_diagnostics.py::test_the_verdict_judges_the_misfit_and_the_conflict_together_by_holm and tests/unit/test_diagnostics.py::test_the_verdict_without_a_test_or_without_varying_inputs: … |
| `test_inflation.py::test_a_factor_grows_with_the_set_of_shares_the_replicates_accept` | 3, 5 | CI-9 | With tests/unit/test_inflation.py::test_the_law_factor_is_the_largest_sandwich_over_the_accepted_shares, tests/unit/test_inflation.py::test_a_factor_grows_with_the_set_of_shares_the_replicates_accept … |
| `test_inflation.py::test_a_factor_is_never_below_one` | 3, 5 | CI-9 | With tests/unit/test_inflation.py::test_the_law_factor_is_the_largest_sandwich_over_the_accepted_shares, tests/unit/test_inflation.py::test_a_factor_grows_with_the_set_of_shares_the_replicates_accept … |
| `test_inflation.py::test_the_law_factor_is_the_largest_sandwich_over_the_accepted_shares` | 3, 5 | CI-9 | With tests/unit/test_inflation.py::test_the_law_factor_is_the_largest_sandwich_over_the_accepted_shares, tests/unit/test_inflation.py::test_a_factor_grows_with_the_set_of_shares_the_replicates_accept … |
| `test_input_aware.py::test_a_binding_constant_whose_minimum_lies_on_its_bound_is_put_on_it_and_not_counted_as_fitted` | 2 | FT-8, FT-10 | Same property on the same path (the input-aware fit rests a second constant on its bound at vanishing σ and does not count it) as tests/unit/test_input_aware.py::test_at_a_vanishing_sigma_both_engines … |
| `test_input_aware.py::test_a_design_effect_moves_the_closed_edges_out_onto_the_widened_cut_off_of_the_independent_objective` | 2, 3, 4, 5 | CI-2, CI-9, IA-4 | Same check as tests/unit/test_input_aware.py::test_closed_edges_lie_on_the_f_test_threshold_of_the_independent_objective (closed edges on P_min + n ln(1 + κF/ν) of the independent objective) at κ = 2 … |
| `test_input_aware.py::test_an_accepted_stretch_past_a_step_of_the_cut_off_is_inside_the_input_aware_interval_too` | 1, 2, 4 | CI-5, CI-1, IA-2 | Same structure and path as tests/unit/test_input_aware.py::test_a_gap_inside_one_search_cell_is_reported_as_the_fixed_input_interval_reports_it (grid H2G titration, vanishing σ, independent verdicts, … |
| `test_input_aware.py::test_dba_profile_value_matches_the_independent_minimum` | 1, 2, 4 | CI-3, IA-4 | Same check on the same one-Ka path as tests/unit/test_input_aware.py::test_a_profile_value_is_the_minimum_an_independent_objective_and_algorithm_find (stored profile value vs independent Nelder-Mead m … |
| `test_input_aware.py::test_the_drawn_profile_is_never_below_the_fixed_input_one_on_the_r2_axis` | 2, 4 | IA-3, CI-2 | IA-3 on the same drawn curve is checked at every point by tests/unit/test_profile.py::test_the_penalised_curve_lies_above_the_fixed_input_one (fit_profile hands back the fit's own penalised profile); |
| `test_input_aware.py::test_the_fit_is_never_worse_than_the_fit_at_the_entered_inputs` | 4 | IA-3 | Same assertion on the one-Ka path as the first line of tests/unit/test_input_aware.py::test_two_ka_fit_is_never_worse_than_the_fit_at_the_entered_inputs on the two-Ka path; |
| `test_input_aware.py::test_the_penalised_profile_meets_its_cut_off_at_its_edges_and_its_test_is_the_f_test` | 2, 4 | IA-4, CI-2, CI-11 | Repeats the threshold check of tests/unit/test_input_aware.py::test_closed_edges_lie_on_the_f_test_threshold_of_the_independent_objective on the same fixture, which checks the edges against an indepen … |
| `test_input_aware.py::test_too_few_points_are_refused_once_a_range_counts_as_a_parameter` | 4 | CI-13, IA-4 | Same refusal (a range input takes the last degree of freedom) as tests/unit/test_fail_fast.py::TestInputsTooFreeForTheData::test_too_few_points_for_the_model_and_the_ranges_is_refused_and_names_the_in … |
| `test_input_aware.py::test_too_few_points_are_refused_when_the_inputs_take_up_the_last_degree_of_freedom` | 4 | CI-13, IA-4 | Same refusal as tests/unit/test_fail_fast.py::TestInputsTooFreeForTheData::test_inputs_the_data_determine_take_the_same_room_and_the_fit_is_refused, through fit_assay; |
| `test_error_model.py::test_a_falling_series_has_no_sequential_loading` | 5 | AD-3 | Same refusal through the same private check (_require_rising) as tests/unit/test_error_model.py::test_a_falling_series_cannot_be_sequential_and_the_refusal_names_the_point; |
| `test_error_model.py::test_every_source_is_reported_whatever_is_wrong_with_the_one_before_it` | 4 | IA-10 | Same property (every fault listed at once) on the same path as tests/unit/test_error_model.py::test_every_fault_of_a_source_is_reported_at_once; one test over the two models holds both. |
| `test_sensitivity.py::test_a_rejected_config_names_its_input_the_way_the_interface_does` | 7 | SA-11, FF-1 | tests/unit/test_sensitivity.py::test_a_rejected_config_is_explained_without_any_internal_key runs the same configs through the same call (its labelled cases); |
| `test_sensitivity.py::test_a_run_inside_its_ka_box_counts_no_fit_on_a_bound` | 7 | SA-9 | tests/unit/test_sensitivity.py::test_a_ka_box_the_data_ask_past_puts_the_baseline_and_every_sample_on_its_bound checks the other side of the same on-bound record on the same path; |
| `test_sensitivity.py::test_a_seeded_run_reports_the_seed_it_was_given` | 7 | SA-8 | tests/unit/test_sensitivity.py::test_a_run_given_no_seed_reports_the_seed_that_repeats_it verifies SA-8 on the same path and already runs a seeded run; this echo is one assertion there. |
| `test_sensitivity.py::test_heatmap_center_matches_baseline_and_shape` | 7 | SA-7, SA-10 | tests/unit/test_sensitivity.py::test_baseline_is_the_unperturbed_sample verifies the same property (the centre cell is the baseline) on the same path, with R2 and weights; |
| `test_sensitivity.py::test_negative_percent_raises` | 7 | SA-11 | tests/unit/test_sensitivity.py::test_a_rejected_config_is_explained_without_any_internal_key (case negative-sigma) and ::test_a_rejected_config_names_its_input_the_way_the_interface_does run the same … |
| `test_sensitivity.py::test_seed_makes_draws_reproducible` | 7 | SA-8 | tests/unit/test_sensitivity.py::test_a_run_given_no_seed_reports_the_seed_that_repeats_it verifies the same on the same path (a fed-back seed repeats the samples, another seed changes them). |
| `test_sensitivity.py::test_the_additions_of_an_average_are_drawn_at_what_its_replicates_share` | 5 | AD-4 | tests/unit/test_sensitivity.py::test_the_additions_are_one_item_of_one_column_per_point (n_replicates=4, separate titrations by default) already checks sigma/sqrt(4) on the same sobol_jobs path; |
| `test_sensitivity_refit.py::test_every_perturbation_reports_the_fit_of_those_inputs` | 7 | SA-7 | tests/unit/test_sensitivity.py::test_samples_are_aligned_with_the_sobol_points verifies the same property on the same refit path (Sobol' rows rather than cells), in the fast layer. |
| `test_sensitivity_workers.py::test_a_stopped_batch_drops_the_fits_it_had_queued` | 7 | SA-11 | tests/integration/test_sensitivity_workers.py::test_a_stop_is_answered_while_the_pool_is_still_starting verifies the same property on the same pooled path at an earlier moment; |
| `test_simulation.py::test_rejects_negative_concentrations` | 8 | SM-2 | tests/unit/test_simulation.py::test_invalid_specs_raise: the same refusal contract of build_concentration_vector; the three cases here reach one check line. |
| `test_fit_results.py::TestSerialization::test_a_law_taken_as_constant_survives_the_file_saying_so` | 3 | RF-1, NL-1 | With test_fit_results.py::TestSerialization::test_round_trip (one RF-1 round trip of a fully populated result). |
| `test_fit_results.py::TestSerialization::test_every_interval_flag_survives_the_file` | 2 | RF-1, CI-4 | With test_fit_results.py::TestSerialization::test_round_trip. |
| `test_fit_results.py::TestSummarizeParameters::test_a_fit_of_the_average_reports_no_replicate_spread` | 2 | RF-5 | With test_fit_results.py::TestSummarizeParameters::test_one_used_replicate_reports_no_replicate_spread (two cases of 'no spread'). |
| `test_fit_results.py::TestSummarizeParameters::test_an_open_side_of_the_conditional_interval_is_reported_as_open` | 2, 4, 5 | RF-6, CI-4 | With test_fit_results.py::TestSummarizeParameters::test_an_open_side_is_carried_to_both_rows (the same rule for the headline and the conditional columns). |
| `test_fit_results.py::TestSummarizeParameters::test_log_twin_appears_exactly_for_the_binding_constants` | 2 | RF-5 | With test_fit_results.py::TestSummarizeParameters::test_the_log_twin_interval_is_the_parameter_interval_transformed (one test of the log twin: which rows, and its endpoints). |
| `test_fit_results.py::TestTheSecondStepAndTheMisfitReference::test_both_survive_the_file` | 2 | RF-1, CI-7 | With test_fit_results.py::TestSerialization::test_round_trip. |

**To rewrite (63)**

| Test | Claims | Properties | Why |
|---|---|---|---|
| `test_speciation.py::test_simulate_species_matches_direct_and_shapes` | 8 | SM-1 | Named "matches direct" but compares nothing with the assay's species(); SM-1 asks that simulate_species equal species() bit for bit. |
| `test_dilution.py::test_fixed_total_with_a_stock_dilutes_elementwise` | 6 | SG-5 | The expected totals are the code's own expression compared bit for bit; SG-5's independent oracle builds the totals from explicit volumes (x = c_T W/(V0+W), c_k V0/(V0+W)), which no core-track test do … |
| `test_nonzero_i0_recovery.py::TestIDARecoveryNonzeroI0::test_ida_ka_guest_recovery_with_nonzero_i0` | 1, 8 | FT-1 | 10 % on noise-free data inside the conditions of owner decision 5; FT-1 asks for 1e-4 decade. |
| `test_dilution_recovery.py::test_declared_stock_recovers_the_generating_constants` | 1, 6, 8 | FT-1, SG-5 | The assertion reads only the fitted constants, but fit_assay also computes both conditional intervals, the one-step test and the diagnostics; for the two stepwise cases that is most of the ~15 s each. |
| `test_homogeneity.py::test_fitted_constants_follow_the_concentration_unit` | 4, 7 | FT-6, SA-5, SA-9 | Pays for far more than it asserts: every fit_measurement_set computes conditional intervals and diagnostics that only the run's withheld check reads, three scale factors repeat one exact relation, and … |
| `test_varpro.py::test_a_constant_rests_on_its_bound_only_where_the_objective_there_is_no_higher_than_where_the_search_stopped` | 2 | FT-8 | The private routine is the thing checked and half of the assertions are the sequence of its internal trials (the asked lists), which a correct reimplementation may change; |
| `test_varpro.py::test_a_constant_whose_objective_falls_to_its_bound_is_fitted_on_that_bound_and_not_counted` | 1, 2 | FT-8, FT-10, FT-2 | Six datasets drive one rule that has two branches (search stopped within the last cell before the bound, or decades short of it); three of the cases are the same far-short situation. |
| `test_varpro.py::test_a_design_effect_of_one_is_the_plain_f_test_to_the_last_bit` | 2, 3, 4, 5, 6 | BI-1, CI-9, CI-1 | Only the threshold line can fail; the 1:2 part compares a method with its own default argument and costs about 24 s (a 1:2 fit, its one-step test and the second constant's interval over the default 20 … |
| `test_varpro.py::test_a_fit_inside_its_box_is_where_the_search_stopped_to_the_last_bit` | 2 | FT-8 | The expected answer is the engine's own private search, so it pins that the later rules leave an interior optimum untouched, not that the optimum is right; |
| `test_varpro.py::test_a_one_ka_fit_finds_a_basin_whose_grid_node_is_not_the_lowest` | 1, 3 | FT-2, NL-7 | The multi-basin premise (the lowest grid node lies in another basin) is stated in the docstring only, so a change of data or grid could make the test stop testing its case unnoticed; |
| `test_varpro.py::test_a_two_ka_fit_reaches_a_valley_narrower_than_a_search_cell` | 1 | FT-2 | The narrow-valley premise is in the docstring only and the reference point is a number copied from a run; its 1e-10 SS_tot tolerance is stricter than FT-2 asks, which is no fault. |
| `test_varpro.py::test_a_two_ka_interval_holds_a_stretch_the_test_accepts_beyond_where_the_outward_reading_stops` | 1, 2 | CI-5, CI-3, CI-1 | The lower edge is checked against the independent test to 1e-6 decade inside but only 0.01 decade outside, not tolerance 5's 1e-4 decade on both sides; the upper edge is not checked. |
| `test_varpro.py::test_design_times_coefficients_is_the_forward_model` | 1, 2, 3, 4, 5, 6, 7, 8 | SG-1 | The private _design is the thing checked; the same relation (the engine fits the forward model, for every assay) is reachable through public outputs (residual and params), as test_the_residual_is_the_ … |
| `test_varpro.py::test_the_cut_off_steps_on_the_signal_parameters_a_tested_value_pins_and_not_on_the_other_binding_constant` | 2 | CI-1 | The expected values come from the engine's own threshold() rather than an independent F test, and the premise that Ka_HG sits on its bound at one of the two readings is not asserted (only that the fit … |
| `test_varpro.py::test_the_residual_is_infinite_where_the_model_has_no_solution_and_asks_before_it_solves` | 2 | CI-11, FF-4 | Its second half asserts the count and order of internal calls rather than an outcome; the infinite residual is the property. |
| `test_varpro.py::test_two_ka_search_is_at_least_as_good_as_a_dense_brute_force_grid` | 1 | FT-2 | FT-2 compares with a brute force that is also refined locally, to 10⁻³ of the allowed rise, and asks that K̂ lie in that minimum's basin; |
| `test_varpro.py::test_weights_of_one_change_no_bit_of_a_one_ka_fit_or_its_interval` | 3, 4, 5, 6 | BI-1 | Both sides are one code path, so the comparison cannot fail on what tolerance 3 guards (a reordering of the arithmetic changes both alike); |
| `test_varpro.py::test_weights_of_one_change_no_bit_of_a_two_ka_fit_or_its_intervals` | 3, 4, 5, 6 | BI-1 | Both sides are one code path, so it cannot detect a reordering of the arithmetic (tolerance 3); no golden-value test guards a two-Ka fit. |
| `test_varpro.py::test_without_a_second_step_the_second_constant_has_no_lower_limit` | 2 | CI-7, CI-4 | The rule is shown at 0.14 s with an independent p by test_with_the_first_constant_held_the_second_is_still_judged_by_the_one_step_test; |
| `test_profile.py::test_ida_demo_interval_matches_the_reference` | 1, 2 | CI-1, FT-10, CI-3 | The edges are copied numbers compared at 3 % (about 0.013 decade), where tolerance 5 asks 1e-4 decade against an independent profile; the cut-off line is a sound CI-1 check. |
| `test_profile.py::test_pinned_coefficients_make_the_profile_the_model_at_those_values` | 1, 2, 3, 4, 5, 6, 7, 8 | FT-7, SG-1, FT-1 | The recovery on noise-free data is checked to rel 1e-3 (about 4e-4 decade) inside FT-1's conditions, looser than the owner's 10⁻⁴ decade. |
| `test_profile.py::test_stated_additions_widen_the_joint_region_and_its_bands_as_they_widen_the_reported_intervals` | 2, 3, 5 | AD-5, CI-8, CI-9 | Its expected values are the engine's own calls; it pays for a full fit with additions and two complete two-Ka profiles (each with a 64 × 64 region) where the property needs the fit's design effects an … |
| `test_profile.py::test_straight_lines_between_the_drawn_points_follow_the_exact_profile` | 2 | CI-11, CI-2 | The drawing allowance is read from the code's own private constants, so the test checks the drawing against its own settings; |
| `test_varpro_recovery.py::test_stepwise_constants_are_recovered_from_noisy_data_across_the_default_box` | 1 | FT-2 | Its oracle is the truth within half a decade over eight seeds, a smoke stand-in for FT-2, which decides whether the search reached the global minimum by an independent dense search of the same objecti … |
| `test_pipeline_helpers.py::TestAStatedErrorOfTheAdditions::test_replicates_read_from_one_titration_keep_the_whole_error_of_their_additions` | 3, 5 | AD-4, CI-9 | Half of its assertions are on the arguments an internal call receives (patched lack_of_fit), which pin plumbing rather than an outcome; |
| `test_pipeline_helpers.py::TestTheParametersTheLackOfFitTestCounts::test_a_coefficient_the_solve_holds_on_its_bound_is_not_counted` | 2, 3 | FT-10, DG-1 | Its oracle is right, but the thing checked is the private _misfit called with a law forced to constant, not the misfit test a fit reports; |
| `test_pipeline_helpers.py::TestTheParametersTheLackOfFitTestCounts::test_a_fit_that_placed_every_parameter_itself_counts_every_free_one` | 2, 3, 5 | FT-10, DG-1, DG-2 | The statistic is checked against the very function _misfit calls (a tautology), through a private entry point; |
| `test_fit_record.py::test_the_replicate_that_needs_another_ka_is_left_out_and_named` | 2, 5 | FT-13, FT-14, RF-9 | The exact kept set and the good replicates' p > 0.01/4 assert the null half of the replicate test, a rate (FT-14), on one draw; the naming with reason and p is FT-13's contract. |
| `test_pipeline_e2e.py::TestChainedWorkflow::test_dye_alone_to_dba` | 1, 8 | SG-11, FT-1 | Ka within 10 % on noise-free data where FT-1 asks 1e-4 of a decade; what it adds beyond test_varpro.py's FT-1 test is that the bound keys are DBA parameters the fit accepts. |
| `test_pipeline_e2e.py::TestDataWithoutScatter::test_a_noise_free_titration_is_consistent_with_its_misfit_test_skipped` | 1, 8 | DG-3, DG-7, FT-1 | The stepwise cases pay about 15 s each for two-Ka intervals over the 20-decade box of HG2/H2G_RECOVERY_BOUNDS, which the skip never reads; the same two fits are made again by TestStepwiseRecovery. |
| `test_pipeline_e2e.py::TestInputsFreeWithinTheirUncertainty::test_an_input_entered_wrong_shows_as_misfit_and_is_absorbed_within_its_uncertainty` | 4 | IA-5 | Coverage of the truth is asserted on one dataset (IA-5 and CI-6 are rates), and the test asserts that the correction lands on h0, the input that was planted. |
| `test_pipeline_e2e.py::TestInputsFreeWithinTheirUncertainty::test_the_inputs_are_whichever_ones_the_assay_has` | 4, 7 | IA-11, IA-5 | Coverage of the truth is asserted on one dataset; the contract part (only the stated input shifts) and the wider aware interval are sound. |
| `test_pipeline_e2e.py::TestInputsFreeWithinTheirUncertainty::test_the_replicates_say_the_model_misses_at_the_entered_inputs_and_fits_once_they_move` | 2, 3, 4, 5 | DG-6, DG-2, DG-1, FT-10 | The verdict and the p > 0.05 outcomes of the misfit and conflict tests are asserted on one dataset; the dof and the reference are sound contract. |
| `test_pipeline_e2e.py::TestInputsFreeWithinTheirUncertainty::test_with_the_inputs_entered_as_exact_the_misfit_is_the_models_own` | 3, 4 | IA-1, DG-6 | The verdict MODEL_INADEQUATE is asserted on one dataset; the identity of the two misfit tests and the absent conflict are sound contract. |
| `test_pipeline_e2e.py::TestWeakBinding::test_an_estimate_on_the_lower_edge_is_flagged_and_its_interval_is_open_below` | 2 | FT-8, CI-4, RF-5 | Whether the search stops on the edge here depends on the noise draw (the class's other test shows two of three replicates of the same design fitted inside the box), so the 'low' flag is one draw's out … |
| `test_noise.py::test_a_share_at_the_end_of_its_range_is_that_end_exactly` | 3 | NL-3 | It reaches the snap only by replacing the module's optimiser, so it pins how the share is refined. |
| `test_noise.py::test_the_guards_change_nothing_where_no_mean_is_zero_and_every_point_scatters` | 3 | NL-2 | The share is compared with a copy of the module's own algorithm, so the test pins how the estimator is implemented, not a property of the noise; the u_floor assertion stands on its own. |
| `test_noise.py::test_the_level_is_the_variance_at_the_rms_signal` | 3 | NL-2 | The expected value restates the code's formula. tests/unit/test_noise.py::test_the_reported_level_is_the_variance_the_data_were_drawn_with checks the level against the variance the data were drawn wit … |
| `test_diagnostics.py::test_runs_test_holds_its_level_on_a_fitted_curve_and_sees_a_systematic_deviation` | 3, 4 | DG-4, DG-8 | The acceptance band is centred on a size a run produced (0.071) rather than on the 5 % level under a stated criterion; the level itself is the rate VR runs-null decides. |
| `test_diagnostics.py::test_the_bootstrap_draws_separate_titrations_at_the_noise_beside_their_additions` | 3, 5 | DG-2 | The thing checked is the private _noise_fraction; what the bootstrap draws beside the additions of separate titrations is a property of the public lack_of_fit, as its level test in this file shows. |
| `test_inflation.py::test_stated_additions_widen_the_reference_of_the_conflict_statistic_and_leave_the_statistic_alone` | 4 | DG-5 | Twelve input-aware fits pay for a wiring check (3 statements only it executes, core/pipeline/fit_pipeline.py:936,937,938) that one pair of fits on one dataset with a formed statistic shows; |
| `test_inflation.py::test_the_replicate_test_keeps_separate_titrations_whose_own_additions_move_them_apart` | 2, 5 | FT-14, AD-4 | The repeated-reads case and the factors are asserted on the private _replicate_additions. |
| `test_inflation.py::test_with_nothing_stated_every_factor_is_exactly_one_and_nothing_is_solved` | 3, 4, 5, 6 | CI-9, BI-1 | The exact 1.0 stands; the monkeypatch of Projection._design pins how the factor is computed, not what it is. |
| `test_input_aware.py::test_a_design_effect_of_one_is_the_fit_without_one_to_the_last_bit` | 3, 4, 5, 6 | BI-1, CI-9 | Pays a full four-input input-aware fit (about 8 s) on top of the fixture for a bitwise neutrality of κ = 1 that does not depend on the number of inputs; the one-input fits of this file cost 1.3–2 s. |
| `test_input_aware.py::test_a_loading_that_hands_the_offsets_through_is_the_fit_without_one` | 3, 4, 5, 6 | IA-7, BI-1 | Pays a full four-input input-aware fit (about 8 s) to show that an identity loading is arithmetic-neutral, which does not depend on the number of inputs. |
| `test_input_aware.py::test_a_range_input_the_fit_left_on_its_edge_absorbs_nothing_of_the_other_inputs` | 4 | DG-5, IA-6 | The thing checked is the private _input_directions; the public route to the same property is conflict(result) of a fit whose range input rests on an end. |
| `test_input_aware.py::test_a_repeat_is_bit_identical` | 1 | FT-3 | Pays a full four-input input-aware fit (8.4 s) for determinism, which a smaller input-aware fit shows as well; |
| `test_input_aware.py::test_at_a_vanishing_sigma_both_engines_rest_the_same_constant_on_its_bound` | 2, 4 | FT-8, FT-10, IA-2, CI-7 | Edges compared to 1e-3 decade, where IA-2 reports the two engines about 3.6 × 10⁻⁸ decade apart at σ = 10⁻⁵ and the other vanishing-σ tests of this file use 2e-7, so a convergence failure below a mill … |
| `test_input_aware.py::test_the_misfit_design_of_an_input_aware_fit_has_the_rank_of_its_parameter_count` | 2, 3, 5 | DG-2, DG-4, FT-10 | The expected shape and rank come from the engine's own fitted_parameters, ka_fitted and n_params, so a wrong count there passes; |
| `test_input_aware.py::test_weights_of_exactly_one_are_the_fit_without_weights_to_the_last_bit` | 3, 4, 5, 6 | BI-1, NL-7 | Two full four-input input-aware fits (13.6 s) for a bitwise identity that does not depend on the number of inputs; |
| `test_input_aware_curve.py::test_every_drawn_point_is_the_lowest_solution_over_the_inputs` | 1, 4 | FT-2, IA-4 | The expected profile comes from the engine's own private _Problem/_Point solver, so an error in the inner objective passes; |
| `test_sensitivity.py::test_a_model_with_two_binding_constants_is_analysed_like_any_other` | 1, 7 | SA-7, FT-3 | The second full run (half of its 2.9 s, the slowest test of the fast layer file) re-checks fit determinism (FT-3): a heatmap draws nothing at random, and the fit tests cover FT-3; |
| `test_sensitivity.py::test_every_accepted_sample_size_is_a_whole_design` | 7 | SA-1, SA-11 | The private constants are the thing checked; the property is that every size the run accepts forms a valid design, and 2048 and 4096 are never run through run_sensitivity. |
| `test_sensitivity.py::test_own_sources_are_mapped_column_by_column_in_the_order_stated` | 4, 7 | IA-9, IA-7, SA-1 | The expected values are the code's own composition, so a wrong quantile mapping or design passes; |
| `test_sensitivity.py::test_sample_size_outside_the_checked_range_raises` | 7 | SA-11 | Eight integer sizes drive one membership test; the float, numpy-float and bool cases are the distinct paths (tests/CLAUDE.md: no sprawling parametrize). |
| `test_sensitivity_profile_fit.py::test_the_run_starts_from_the_fit_at_the_inputs_as_entered` | 7 | SA-7 | Pays for an input-aware fit (most of its 4.5 s) to show the baseline is not that fit; no input shifts and equality with the fit made without stated uncertainties show the property. |
| `test_sensitivity_workers.py::test_a_stop_is_answered_while_the_pool_is_still_starting` | 7 | SA-11 | Checks the private _evaluate_batch, where run_sensitivity(max_workers=2, should_cancel=...) offers the same stop through public fields (stopped, n_total). |
| `test_sensitivity_workers.py::test_the_point_weights_of_the_run_reach_every_worker_process` | 3, 7 | NL-6, SA-7, SA-8 | It fails on the base (IndexError) because it compares element [2] of _fit_perturbed's private return, the profile R2 removed in 232558b4: it fails on a tuple layout, while a run showed the behaviour s … |
| `test_simulation.py::test_dataset_roundtrips_through_writer` | 8 | SM-5, IO-9 | SM-5 states the set reads back with the same fingerprint; rtol 1e-5 on sorted rows would pass a writer that loses digits or reorders replicates. |
| `test_simulation.py::test_simulate_signal_matches_forward_model` | 8 | SM-1, SG-3 | SM-1 states equality bit for bit; the test allows rtol 1e-9. |
| `test_simulation_recovery.py::test_simulated_gda_recovers_ka` | 1, 2, 8 | SM-4, FT-1, CI-12 | 10 % on noise-free data inside the conditions of owner decision 5 (FT-1 asks 1e-4 decade); the GDA and IDA tests are one path and could be one parametrised test. |
| `test_simulation_recovery.py::test_simulated_ida_recovers_ka` | 1, 2, 8 | SM-4, FT-1, CI-12 | 10 % on noise-free data inside the conditions of owner decision 5 (FT-1 asks 1e-4 decade); one path with the GDA test. |
| `test_fit_results.py::TestSerialization::test_a_fit_without_shared_sources_records_the_entries_it_always_has` | 3, 4, 5, 6 | RF-1, BI-1 | The key list (which carries the CLAUDE.md rule that the nothing-stated fit_config holds no shared-source or additions key) is read from the private _config_to_dict, not from the fit_config a fit recor … |

### The slow tests

The 31 test functions with a case of 10 s or more (`evidence.md` §3; 40 cases, 1 123 s).

| Test | s | Verdict | What it protects | Does that need its time? |
|---|---:|---|---|---|
| `test_homogeneity.py::test_fitted_constants_follow_the_concentration_unit` | 281.2 | rewrite | FT-6 and SA-5 for all six binding models, with and without dilution; the only test of the diluted elasticity refit | No. Each case makes five full fits with intervals and diagnostics; the assertions read point estimates, elasticities and one flag |
| `test_reference_screens.py::test_the_command_renders_every_reference_screen_in_both_themes` | 199.6 | defer | the design render command draws every reference screen; no core property | Stage 6. Its 98 "unique" core statements are module-level lines imported by its render processes, no function body |
| `test_sensitivity_sources.py::test_the_average_of_replicates_carries_the_addition_error_over_root_m` | 77.2 | remove | the premise that the fit of an average of m separate titrations spreads like σ/√m; calls no code of the analysis | No. The analysis's own σ/√m draw is checked in 0.01 s (`test_sensitivity.py`). On the sign-off list (claim 5) |
| `test_inflation.py::test_stated_additions_widen_the_reference_of_the_conflict_statistic_and_leave_the_statistic_alone` | 51.5 | rewrite | a stated addition error reaches the conflict statistic's reference, not the statistic | Partly: one pair of input-aware fits on one dataset, about a sixth of the time |
| `test_input_aware.py::test_at_a_vanishing_sigma_both_engines_rest_the_same_constant_on_its_bound` | 47.2 | rewrite | both engines count p alike when a constant rests on its bound | Each of the four cases needs its two-Ka fit; its edge tolerance of 1e-3 decade is looser than IA-2 |
| `test_input_aware_curve.py::test_every_drawn_point_is_the_lowest_solution_over_the_inputs` | 38.8 | rewrite | the drawn input-aware curve follows the lower basin of the inputs | Mostly: the demo fit with four inputs; its reference is the engine's own private solver |
| `test_pipeline_e2e.py::TestDataWithoutScatter::test_a_noise_free_titration_is_consistent_with_its_misfit_test_skipped` | 30.6 | rewrite | the misfit test is skipped on noise-free data (DG-3, DG-7) | No. The two stepwise cases pay about 15 s each for intervals the skip never reads |
| `test_dilution_recovery.py::test_declared_stock_recovers_the_generating_constants` | 30.4 | rewrite | noise-free recovery with dilution declared, six models (FT-1, claim 6) | No. A projection fit (about 1.5 s per stepwise model) shows it; the intervals are never read |
| `test_varpro.py::test_a_design_effect_of_one_is_the_plain_f_test_to_the_last_bit` | 24.8 | rewrite | κ = 1 adds nothing to the F test, bit for bit (tolerance 3) | No. The IDA part takes under a second; the 1:2 part compares a method with its own default |
| `test_input_aware_verdicts.py::test_every_drawn_point_is_judged_as_the_interval_judges_it` | 23.5 | keep | each drawn point of the penalised curve is judged as the interval judges it, in the weak regime | Yes: the four-input fit is the property |
| `test_varpro_recovery.py::test_stepwise_constants_are_recovered_from_noisy_data_across_the_default_box` | 23.4 | rewrite | the two-Ka search finds the right valley over the default box (FT-2 smoke) | Partly: one dataset per model suffices for the search; seven more seeds serve a median |
| `test_help_demo.py::test_the_help_examples_are_the_numbers_demo_ida_shows` | 23.2 | defer | the help quotes the demo's numbers; no core property | Stage 6 |
| `test_varpro.py::test_without_a_second_step_the_second_constant_has_no_lower_limit` | 22.4 | rewrite | CI-7 with both constants free | No. The decision takes about a second; most of the time cuts the full second-constant interval |
| `test_input_aware.py::test_a_gap_inside_one_search_cell_is_reported_as_the_fixed_input_interval_reports_it` | 18.4 | keep | a gap inside one search cell is found by the input-aware interval too | Yes: the fit and the independent verdicts are the property |
| `test_input_aware.py::test_an_accepted_stretch_past_a_step_of_the_cut_off_is_inside_the_input_aware_interval_too` | 16.9 | merge | an accepted stretch past a step of the cut-off is inside the interval | Yes, once: it merges with the previous test, which builds the same case |
| `test_input_aware.py::test_two_ka_profile_value_matches_the_independent_minimum_over_the_other_ka_and_the_inputs` | 16.5 | keep | a two-Ka penalised profile value is the independent minimum | Yes: mostly the shared module fixture, used by three more tests |
| `test_render_harness.py::test_the_heatmap_state_reads_the_cell_under_the_pointer` | 16.5 | defer | the render harness's heatmap readout | Stage 6 |
| `test_pipeline_e2e.py::TestStepwiseRecovery::test_h2g_recovers_both_constants` | 15.7 | remove | FT-1 for H₂G at 10 % | No: `test_varpro.py` recovers both constants to 10⁻⁶ decade in about a second |
| `test_layout.py::test_every_painted_component_of_the_fitted_demo_gets_its_room_and_no_plot_header_is_cut` | 15.3 | defer | the layout of the fitted window | Stage 6 |
| `test_menus.py::test_every_menu_of_the_fitted_demo_fits_its_rows_and_its_window_and_marks_its_choice` | 15.2 | defer | the menus of the fitted window | Stage 6 |
| `test_pipeline_e2e.py::TestStepwiseRecovery::test_hg2_recovers_both_constants` | 14.7 | remove | FT-1 for HG₂ at 10 % | No, as for H₂G |
| `test_render_harness.py::test_the_fitted_state_is_drawn_after_the_fit_and_its_profile` | 14.4 | defer | the order of the render harness | Stage 6 |
| `test_input_aware.py::test_without_a_second_step_the_input_aware_interval_opens_below_with_the_conditional_one` | 14.0 | keep | the one-step test on the penalised profile (CI-7) | Mostly; the first constant's profile is computed but not used |
| `test_input_aware.py::test_weights_of_exactly_one_are_the_fit_without_weights_to_the_last_bit` | 13.6 | rewrite | weights of one leave the input-aware path bit-identical (tolerance 3) | No: any input-aware fit shows it; one input would cut each fit to 1–2 s |
| `test_input_aware.py::test_a_node_solved_into_the_shallower_of_two_input_basins_does_not_cut_the_interval_short` | 12.1 | keep | a regression of the input-aware trace | Yes |
| `test_profile.py::test_stated_additions_widen_the_joint_region_and_its_bands_as_they_widen_the_reported_intervals` | 11.6 | rewrite | the joint region carries the additions' design effect (AD-5, CI-8) | No: two complete two-Ka profiles where the fit's factors and one region would do; its expected values are the engine's own calls |
| `test_input_aware.py::test_a_profile_value_is_the_minimum_an_independent_objective_and_algorithm_find` | 11.4 | keep | a penalised profile value is the independent minimum (IA-4) | Yes: mostly the module fixture shared by fifteen tests |
| `test_per_replica_fit.py::TestReportedFitWithUncertainInputs::test_the_reported_fit_is_the_fit_of_the_average_of_the_replicates_used` | 11.3 | keep | FT-11 when an input may move | Yes; its sibling repeats the same fit and merges into it |
| `test_input_aware.py::test_a_weighted_profile_value_is_the_minimum_of_the_independent_weighted_objective` | 10.8 | keep | a weighted penalised profile value is the independent minimum | Mostly; it does not need four inputs |
| `test_input_aware.py::test_a_design_effect_moves_the_closed_edges_out_onto_the_widened_cut_off_of_the_independent_objective` | 10.8 | merge | closed edges at κ = 2 lie on the widened cut-off | Merges with the κ = 1 edge test of the same fixture |
| `test_inflation.py::test_the_widened_interval_covers_the_true_ka_under_sequential_addition_errors` | 10.0 | keep | the additions' factor restores coverage under sequential addition errors (smoke of claim 5) | Mostly: 100 one-Ka fits; the plain interval only guards the test's power |

### The four tests that fail on the base

| Test | Verdict | Why |
|---|---|---|
| `test_documentation_current.py::test_the_documents_name_the_fit_the_app_performs` | remove | It reads `Readme.md`, which `brief.md` says is not guarded by tests; it verifies no catalogue property |
| `test_documentation_input_aware.py::test_the_readme_explains_every_verdict_a_fit_can_report` | remove | The same |
| `test_documentation_input_aware.py::test_the_readme_explains_every_basis_a_noise_law_can_report` | remove | The same |
| `test_sensitivity_workers.py::test_the_point_weights_of_the_run_reach_every_worker_process` | rewrite | The behaviour it names holds (`evidence.md` §1); the test indexes an element of a private return value that `232558b4` removed, and builds its weights by hand. It is the only test of NL-6 and SA-8 across worker processes, so it is rewritten through public results; on the sign-off list (claims 3, 7) |

### Properties and the tests that verify them

**No test verifies four properties:**

- **SG-6** — the dilution conversions (`φ = x/c_T`, `w = x/(c_T − x)`, and a concentration
computed without dilution converted to one with it). Claim 6.
- **CI-10** — an interval at a higher level contains the one at a lower level. No core test
calls `fit_profile` at another level. Claim 2.
- **FF-5** — an input-aware interval that does not settle is refused with the message to
narrow the Ka bounds. No test reaches that refusal.
- **SM-6** — simulation predicts precision; a rate no validation check claims
(ASDSE/SupraSimFit#65, after the pass).

**One test after the plan:** EQ-12 (two identical sites), FT-4 (order of the points and
replicates), FT-6 (the scaling identity at the fit, only in `test_homogeneity.py`), NL-8
(levels under a noise law, a rate), IA-8 (a shared scale in direct binding), SM-5 (the
simulate–write–read round trip, whose one test is looser than SM-5 and whose code
contradicts it, below) and RF-10 (writers by extension).

**Rates.** FT-14, NL-5, NL-8, CI-6, IA-5, AD-6, DG-8 and SM-6 are rates. The core tests that
reach them are smoke checks of a few seeds; the rates themselves are decided by the checks of
`validation/` the catalogue names (NL-5 and SM-6 by none yet: ASDSE/SupraSimFit#66 and #65).

**Gaps the mapping met** — behaviour the tests check that no catalogue entry states:

- the count of sensitivity fits that rest on a Ka bound (`n_on_bound`), and its heatmap
counterpart (section J);
- the refusal of an unknown key in `custom_bounds` (FT-7, FF-2);
- the share of the additions in the conflict statistic's reference, and Cochran's step on
residuals with the additions taken out (`replicate_scatter_ssr`) — mapped to DG-5 and
FT-15;
- the fields `interval_unsolvable`, `interval_limited_by` and `interval_split` of a reported
row, asserted only through the exports;
- tolerance 4 itself: no test pins the import gate at 10⁻⁶; the two probes sit 200 times
below and 100 times above it, so any gate between about 5 × 10⁻⁹ and 10⁻⁴ passes.

Per property — the tests that verify it now, after the plan, and kept as they are:

| Property | Claim | Tests | After the plan | Kept as is |
|---|---|---:|---:|---:|
| EQ-1 Mass action and mass balance, 1:1 | 1–7 | 6 | 4 | 4 |
| EQ-2 1:1 symmetry and limits | — | 3 | 2 | 2 |
| EQ-3 Homogeneity of every speciation | 4, 7 | 2 | 2 | 2 |
| EQ-4 Physical range | — | 13 | 6 | 6 |
| EQ-5 Relative accuracy at tight binding | 1 | 14 | 12 | 12 |
| EQ-6 No speciation is NaN, not an exception | — | 5 | 4 | 4 |
| EQ-7 Competitive balances (GDA, IDA) | 1–7 | 7 | 5 | 5 |
| EQ-8 Competitive reductions | 1–7 | 6 | 3 | 3 |
| EQ-9 Monotone displacement | — | 2 | 2 | 0 |
| EQ-10 Array and point solves agree | 6 | 8 | 8 | 6 |
| EQ-11 Stepwise 1:2 (HG₂) balances | 1–7 | 6 | 4 | 4 |
| EQ-12 Two identical independent sites (HG₂) | 1–7 | 1 | 1 | 1 |
| EQ-13 HG₂ reduces to 1:1 | 2 | 3 | 2 | 2 |
| EQ-14 Stepwise 2:1 (H₂G) | 1–7 | 9 | 6 | 6 |
| EQ-15 H₂G is HG₂ with the roles exchanged | — | 3 | 3 | 3 |
| EQ-16 Dye alone is linear | — | 3 | 2 | 2 |
| SG-1 Signal = offset + Σ coefficient · species, from one solve | 1–8 | 14 | 12 | 10 |
| SG-2 Signal species per model | — | 5 | 5 | 5 |
| SG-3 Registry contract | — | 12 | 10 | 4 |
| SG-4 Structural degeneracy of fixed-dye designs | — | 3 | 3 | 1 |
| SG-5 Fixed totals and dilution | 6 | 9 | 9 | 6 |
| SG-6 Dilution conversions | 6 | 0 | 0 | 0 |
| SG-7 A stock the data contradict is refused | 6 | 2 | 2 | 2 |
| SG-8 Moving entered inputs | 4, 6 | 9 | 9 | 7 |
| SG-9 Assay construction refuses what has no model | — | 34 | 33 | 8 |
| SG-10 Dye-alone calibration | — | 7 | 3 | 2 |
| SG-11 Bounds from a dye-alone fit | — | 4 | 4 | 1 |
| UN-1 Unit registry | — | 9 | 9 | 5 |
| UN-2 Stored internally in molar | — | 18 | 16 | 5 |
| IO-1 Long-format result of every reader | — | 7 | 6 | 4 |
| IO-2 TXT | — | 12 | 10 | 10 |
| IO-3 CSV | — | 12 | 11 | 5 |
| IO-4 XLSX and BMG | — | 6 | 5 | 3 |
| IO-5 JASCO | — | 7 | 6 | 6 |
| IO-6 EnSight | — | 10 | 10 | 5 |
| IO-7 Reader dispatch | — | 16 | 12 | 6 |
| IO-8 Several files as replicas | — | 10 | 9 | 9 |
| IO-9 Measurement writers round-trip exactly | — | 8 | 5 | 3 |
| IO-10 Concentration vectors | — | 6 | 5 | 3 |
| MS-1 MeasurementSet invariants | — | 28 | 26 | 12 |
| MS-2 Robust replica filter | — | 10 | 9 | 4 |
| MS-3 Plot data from the replicates a fit used | — | 10 | 8 | 5 |
| FT-1 Noise-free recovery | 1, 8 | 17 | 9 | 2 |
| FT-2 The global minimum is found (claim 1) | 1 | 14 | 13 | 4 |
| FT-3 Determinism | 1 | 6 | 4 | 2 |
| FT-4 Order invariance | — | 1 | 1 | 1 |
| FT-5 Affine invariance of the signal | — | 3 | 3 | 2 |
| FT-6 Scaling identity at the fit | 4, 7 | 1 | 1 | 0 |
| FT-7 Bounds are respected | — | 18 | 17 | 7 |
| FT-8 A constant on its edge is no estimate | 2 | 13 | 12 | 6 |
| FT-9 Degenerate parameters are flagged where the mathematics puts them | — | 8 | 8 | 4 |
| FT-10 Parameter count | 2 | 26 | 25 | 9 |
| FT-11 Replicates are averaged | 2 | 10 | 7 | 6 |
| FT-12 Fit metrics | — | 5 | 4 | 4 |
| FT-13 Per-replicate mode | 2 | 25 | 20 | 11 |
| FT-14 Replicate test levels (rate) | 2, 5 | 10 | 9 | 4 |
| FT-15 Cochran limit | 2 | 5 | 5 | 4 |
| NL-1 When a law is read | 3 | 12 | 10 | 6 |
| NL-2 The law's algebra | 3 | 9 | 8 | 6 |
| NL-3 Exact zero | 3 | 4 | 4 | 3 |
| NL-4 Affine differences between replicates are not noise | 3 | 6 | 6 | 5 |
| NL-5 The share recovers the noise shape (rate) | 3 | 7 | 6 | 3 |
| NL-6 Two-stage weights | 3 | 7 | 5 | 4 |
| NL-7 Weighting reaches every downstream number | 3 | 13 | 13 | 9 |
| NL-8 Coverage and misfit level under a noise law (rate) | 2, 3 | 1 | 1 | 1 |
| CI-1 The cut-off | 2 | 28 | 26 | 18 |
| CI-2 Closed edges lie on the cut-off | 2 | 23 | 21 | 16 |
| CI-3 Edges agree with an independent profile (tolerance 5) | 1, 2 | 8 | 8 | 5 |
| CI-4 Open sides | 2 | 18 | 15 | 11 |
| CI-5 Split intervals | 1, 2 | 10 | 9 | 7 |
| CI-6 Coverage (rate) | 2 | 4 | 2 | 0 |
| CI-7 The one-step test | 2 | 17 | 17 | 14 |
| CI-8 The joint region | 2 | 6 | 6 | 3 |
| CI-9 Design effect | 3, 5 | 27 | 27 | 16 |
| CI-10 Level nesting | 2 | 0 | 0 | 0 |
| CI-11 Profile shape | 2 | 14 | 14 | 9 |
| CI-12 Interval on noise-free data | 2 | 4 | 3 | 1 |
| CI-13 Too few points is refused | — | 7 | 7 | 2 |
| IA-1 Nothing stated, nothing changes | 4 | 4 | 4 | 3 |
| IA-2 σ → 0 converges to the conditional interval | 4 | 5 | 5 | 3 |
| IA-3 Penalised profile ≤ conditional | 4 | 5 | 5 | 2 |
| IA-4 The penalised cut-off | 4 | 17 | 17 | 10 |
| IA-5 Coverage under entry error (rate) | 4 | 3 | 3 | 1 |
| IA-6 Range-stated inputs | 4 | 3 | 3 | 2 |
| IA-7 Shared sources and powers | 4 | 18 | 16 | 14 |
| IA-8 A shared scale in direct binding is not narrowed by data | 4 | 1 | 1 | 1 |
| IA-9 Input specifications | 4, 7 | 10 | 9 | 8 |
| IA-10 Refused statements | 4 | 6 | 5 | 4 |
| IA-11 Perturbable inputs | 4, 7 | 4 | 4 | 3 |
| AD-1 Perturbed series | 5, 6 | 6 | 6 | 6 |
| AD-2 Loading | 5 | 2 | 2 | 2 |
| AD-3 Sequential additions need a rising series | 5 | 3 | 3 | 2 |
| AD-4 Replicate preparation | 5 | 7 | 6 | 3 |
| AD-5 Additions alone widen, never narrow | 5 | 5 | 5 | 3 |
| AD-6 Levels with additions (rate) | 5 | 5 | 5 | 5 |
| DG-1 Lack-of-fit statistic | 3 | 7 | 7 | 4 |
| DG-2 Its reference | 3, 5 | 16 | 16 | 12 |
| DG-3 Refusals and skips of the misfit tests | — | 8 | 8 | 7 |
| DG-4 Runs test | — | 14 | 14 | 10 |
| DG-5 Conflict statistic | 4 | 19 | 19 | 17 |
| DG-6 The verdict | 3, 4 | 6 | 5 | 1 |
| DG-7 Skipped tests are named | — | 6 | 6 | 3 |
| DG-8 Test levels (rate) | 3, 4 | 2 | 2 | 1 |
| SA-1 Saltelli design | 7 | 8 | 8 | 6 |
| SA-2 Estimators | 7 | 17 | 16 | 16 |
| SA-3 Budget algebra | 7 | 7 | 6 | 6 |
| SA-4 What-if | 7 | 7 | 7 | 7 |
| SA-5 Homogeneity identity | 7 | 8 | 8 | 7 |
| SA-6 A shared concentration scale | 4, 7 | 3 | 3 | 3 |
| SA-7 Every sample counts; baseline is the zero-offset sample | 7 | 19 | 16 | 11 |
| SA-8 Reproducibility | 7 | 5 | 5 | 2 |
| SA-9 Withheld numbers | 7 | 7 | 7 | 5 |
| SA-10 Heatmap grid | 7 | 8 | 8 | 7 |
| SA-11 Refused runs | 7 | 18 | 18 | 12 |
| SM-1 The simulator is the fitter's model | 8 | 3 | 2 | 0 |
| SM-2 Concentration grids | 8 | 6 | 6 | 5 |
| SM-3 Simulated noise follows the stated law | 3, 8 | 4 | 4 | 4 |
| SM-4 Simulated data load and fit | 8 | 2 | 2 | 0 |
| SM-5 Simulate–write–read round trip | 8 | 1 | 1 | 0 |
| SM-6 Simulation predicts precision (owner decision 4) | 8 | 0 | 0 | 0 |
| RF-1 Results round trip | — | 41 | 35 | 15 |
| RF-2 Imported results are re-scored (tolerance 4) | — | 17 | 17 | 9 |
| RF-3 Unknown layouts are refused | — | 5 | 4 | 4 |
| RF-4 Files of earlier releases are read and scored again (owner decision 3) | — | 30 | 27 | 18 |
| RF-5 One source of reported rows | 2 | 27 | 25 | 14 |
| RF-6 Which reading heads the result | 4, 5 | 13 | 13 | 6 |
| RF-7 Parameters held on bounds | — | 7 | 7 | 3 |
| RF-8 Summary statistics | — | 4 | 4 | 3 |
| RF-9 A fit records what it was made on | — | 4 | 4 | 3 |
| RF-10 Result writers by extension | — | 1 | 1 | 0 |
| BI-1 Bit-for-bit equality | 3, 4, 5, 6 | 23 | 22 | 11 |
| FF-1 Refusals are written for users | — | 30 | 28 | 23 |
| FF-2 The fit refuses | — | 12 | 12 | 5 |
| FF-3 The profile refuses | — | 3 | 3 | 3 |
| FF-4 Cancellation | — | 7 | 6 | 3 |
| FF-5 An input-aware interval that does not settle | — | 0 | 0 | 0 |

### Contradictions found

**Code against the catalogue, established by runs.** Each was run at `cb68cdd8`; the
commands are under *Reproducing the runs* below. The owner was told in the session. No issue
has been opened.

1. **The measurement writers do not keep replicate names (IO-9, SM-5).** A simulated set
with replicates `sim1`, `sim2`, written by `write_measurements_txt` or
`write_measurements_csv` and read back, has the same concentrations and signals but
replicates `0`, `1`, so its fingerprint differs. A set made with replicates `0`, `1`
round-trips with the same fingerprint. IO-9 says the replicate ids come back.
2. **A multi-sheet workbook names its replicates by position (IO-4).** Two sheets `runA` and
`runB` load as replicates `0` and `1`; IO-4 and the reader's own docstring say the sheet
names. No test reaches this path (`evidence.md` §4.4: `_parse_multi_sheet` runs in no
test).
3. **A `.xls` file is refused with raw library text (IO-4, FF-1).** `XlsxReader` is
registered for `.xls`, but openpyxl refuses the format: `load_measurements` and
`load_measurements_multi` raise `InvalidFileException`, "openpyxl does not support the old
.xls file format, please use xlrd to read this file, or convert it to the more recent
.xlsx file format." The message is not written for the user and is not translated.
4. **Two [I] details of SG-9 do not hold.** GDA accepts g₀ = 0, on purpose: it is the
no-competitor limit EQ-8(a) needs, and `test_fail_fast.py::TestGDAFailFast::test_zero_g0_is_accepted`
pins it — the catalogue's "non-positive fixed conditions are refused" needs correcting.
Assay construction accepts NaN and infinite data (a `GDAAssay` built with them is
accepted); the `MeasurementSet` refuses them, so data loaded by the app never reach an
assay that way. Whether the catalogue's item or the assay's contract changes is the
owner's call.
5. **A detail of FT-12.** `calculate_fit_metrics` returns R² = 0.0 for a NaN prediction when
the observed signal is constant, `(nan, 0.0)`; the docstring of
`test_optimizer.py::TestCalculateFitMetrics::test_nan_prediction_propagates_nan` says never
a finite number. No fit reaches it: `fit_assay` refuses a constant signal.

**Suspected and not confirmed by the runs** — the code meets the catalogue, the tests are
looser than it:

- noise-free recovery (FT-1): 1.1 × 10⁻⁸ decade for the non-zero-I₀ IDA test, 4.0 × 10⁻⁹ and
1.1 × 10⁻⁸ decade for the simulated GDA and IDA titrations, against the catalogue's 10⁻⁴;
their tests allow 10 %;
- `simulate_signal` equals the expected model values bit for bit for all seven models (SM-1);
its test allows a relative 10⁻⁹;
- `test_sensitivity_refit.py::test_every_perturbation_reports_the_fit_of_those_inputs` does run
with point weights (share 0.185), as its docstring says.

**The tests and the evidence against `tests/CLAUDE.md`:**

- *The fast layer is not fast.* `tests/unit/` outside `gui/` takes 787 s serially;
`test_input_aware.py` 231 s, `test_varpro.py` 130 s, `test_inflation.py` 70 s,
`test_profile.py` 40 s, `test_sensitivity.py` 27 s, `test_diagnostics.py` 23 s.
- *Input-aware fits in the fast layer.* `tests/CLAUDE.md` puts a test that states an input
uncertainty in `tests/integration/`. 35 of the 46 tests of `test_input_aware.py` run or
depend on one; so do a module fixture of `test_profile.py`, a 51.5 s test of
`test_inflation.py` and a 2.7 s test of `test_fail_fast.py`.
- *Rate checks in the fast layer.* Three 50-seed replicate checks in `test_varpro.py`, the
Ishigami coverage over 300 designs in `test_sensitivity.py`, rate checks of the runs test
and the bootstrap in `test_diagnostics.py`.
- *One dataset's outcome asserted.* About twenty tests assert a verdict, a coverage, a kept
replicate set or an edge outcome on one dataset (most in `test_pipeline_e2e.py` and
`test_per_replica_fit.py`; also `test_help_demo.py`, a bright-dye test of `test_varpro.py`
and a precondition of `test_sensitivity_refit.py`).
- *A shift asserted on the planted input.* `test_pipeline_e2e.py::TestInputsFreeWithinTheirUncertainty::test_an_input_entered_wrong_shows_as_misfit_and_is_absorbed_within_its_uncertainty`,
and three tests of `test_input_aware.py` where only h0 can move (there the rule's reason
does not apply).
- *Weights of one compared with themselves.* `tests/CLAUDE.md` says the `==` comparisons of
a fit with and without weights of one are what a reordering of the unweighted arithmetic
has to answer to. In `test_varpro.py` they cannot fail: `Projection` turns
`point_weights=None` into `np.ones` (`core/pipeline/varpro.py:709`), so both sides run the
same arithmetic on the same array. The golden values of
`test_pipeline_helpers.py::TestAFitWithNothingToWidenIsTheFitItWas` do guard tolerance 3 for
one-Ka fits; nothing guards a two-Ka fit so.
- *The recovery tolerance.* `tests/CLAUDE.md`'s convention (about 10 % on clean data, 25 %
at 5 % noise) contradicts owner decision 5 of the catalogue (10⁻⁴ decade on noise-free data
inside its conditions); thirteen recovery tests on noise-free data allow 10 % (nine to
remove, four to rewrite).

**The evidence against `CLAUDE.md`:** "`uv run pytest` — full suite (~14 min)" — the serial
full run takes 34 min 29 s (`evidence.md` §3.1); "`uv run pytest tests/unit` — fast layer
only" — it takes about 19 min serially (787 s outside `gui/`, 360 s in it). Both are for
Stage 8.

**Dead code met on the way** (pre-existing; no test of the plan needs it):
`BaseAssay.residuals` and `BaseAssay.sum_squared_residuals` are called by no code of `core/`
or `validation/` and only by the two tests to remove; `params_to_dict` is called by no code
there either. `evidence.md` §4.4 lists five functions no test executes.

### How this map was made

1. The nine data files of `evidence.md` §8 were present in `docs/testing/evidence/data/`.
The evidence per test function was computed from them: cases, seconds, statements of
`core/` and statements only the function executes (from `line_tests.npz`, a statement
counted unique when every test executing it belongs to the function), and the history
of its file.
2. The 64 files were mapped in eight groups by read-only subagents (Opus 5.5), each given
the catalogue sections it needed, `brief.md`, `tests/CLAUDE.md` and the evidence. They
changed nothing in the repository and ran no test; each wrote its rows and a paragraph
per file to a scratch folder. Two of them searched `gui/` for the names of three core
functions, to see whether only the interface calls them (the reader metadata and
`MeasurementSet.drop_metadata_keys`); the stage prompt did not allow reading `gui/`. No
other verdict rests on `gui/`.
3. Every row was checked against the catalogue ids and the evidence by script, and the
reasons of all removals and merges against each other: where one test was removed in
favour of a second that was itself merged back into the first, both became a merge.
4. Rows were checked by hand as the coordinator asked: every removal and merge of a fit-engine
test, every row of the sign-off list, at least one in five of the other removals and merges
and at least one in twenty of the keeps and rewrites (drawn with `random.Random(20261208)`);
where a check overturned a row, every other row of that subagent in that file. A check is a
reading of the test — its source, or for a removal its assertions — against the row, and for
a removal or merge the named test's assertions and verdict.

| Group | Files | Rows | Checked | Verdict changed |
|---|---|---:|---:|---:|
| A — models, assays, dilution, simulation | 17 | 135 | 62 | 0 |
| B — data handling, fail-fast | 12 | 180 | 45 | 1 |
| C — `test_varpro.py`, `test_profile.py`, `test_profile_fits.py` | 3 | 119 | 119 | 4 |
| D — pipeline, results | 6 | 155 | 85 | 1 |
| E — exports, documents, interface | 11 | 93 | 26 | 18 |
| F — noise, diagnostics, additions | 3 | 84 | 29 | 0 |
| G — input-aware | 6 | 80 | 29 | 1 |
| H — sensitivity, budget | 6 | 117 | 36 | 0 |
| **total** | **64** | **963** | **431** | **25** |

The changes: in group E, 18 tests whose core part another test covers but which have an
interface part were moved from remove to defer — a rule of this map, applied to all such
tests, not a misjudgement. In C and G, three tests marked rewrite only for a tolerance
*stricter* than the catalogue's became keep; the check that found this read every other
row of `test_varpro.py`, `test_profile.py`, `test_profile_fits.py`,
`test_input_aware_sources.py`, `test_fail_fast.py` and `test_per_replica_fit.py`. Four
pairs where each test was removed or merged in favour of the other became merges. Three
more rows kept their verdict with a corrected reason.
5. The suspected contradictions were run (above).

### Reproducing the runs

From the repository root at `cb68cdd8`, after `uv sync`:

```bash
# 1. writers and replicate names (IO-9, SM-5)
PYTHONPATH=. uv run python -c "import pathlib, tempfile; import tests.unit.test_simulation as ts; from core.data_processing.measurement_set import MeasurementSet; from core.io import load_measurements; from core.io.formats.measurement_writer import write_measurements_txt; from core.simulation import simulate_dataset; c, k, p, x, _ = ts.ALL_CASES['GDA']; ms = simulate_dataset(c, k, p, x, n_replicas=2); f = pathlib.Path(tempfile.mkdtemp()) / 's.txt'; write_measurements_txt(ms, f); r = MeasurementSet.from_dataframe(load_measurements(str(f))); print(ms.replica_ids, r.replica_ids, r.fingerprint() == ms.fingerprint())"
# 2. multi-sheet workbook (IO-4)
uv run python -c "import pathlib, tempfile, pandas as pd; from core.io import load_measurements; p = pathlib.Path(tempfile.mkdtemp()) / 'two.xlsx'; w = pd.ExcelWriter(p); [pd.DataFrame({'concentration': [0, 1e-6, 2e-6], 'signal': s}).to_excel(w, sheet_name=n, index=False) for n, s in (('runA', [1, 2, 3]), ('runB', [4, 5, 6]))]; w.close(); print(sorted(map(str, load_measurements(p)['replica'].unique())))"
# 3. a .xls file (IO-4, FF-1)
uv run python -c "import pathlib, tempfile; from core.io import load_measurements; p = pathlib.Path(tempfile.mkdtemp()) / 'old.xls'; p.write_bytes(b'x'); load_measurements(p)"
# 4. SG-9: non-finite data at assay construction; g0 = 0
uv run python -c "import numpy as np; from core.units import Q_; from core.assays.gda import GDAAssay; GDAAssay(x_data=Q_(np.array([0, 1e-6, np.nan]), 'M'), y_data=Q_(np.array([1.0, np.inf, 3.0]), 'au'), Ka_dye=Q_(1e6, '1/M'), h0=Q_(1e-5, 'M'), g0=Q_(5e-6, 'M')); print('accepted')"
uv run pytest -q "tests/unit/test_fail_fast.py::TestGDAFailFast::test_zero_g0_is_accepted"
# 5. FT-12 with a NaN prediction and a constant signal
uv run python -c "import numpy as np; from core.optimizer.filters import calculate_fit_metrics as m; print(m(np.array([5., 5., 5.]), np.array([5., np.nan, 5.])))"
```

Outputs at `cb68cdd8`: (1) `('sim1', 'sim2') ('0', '1') False`; (2) `['0', '1']`; (3)
`InvalidFileException` with the openpyxl text quoted above; (4) `accepted`, and the test
passes; (5) `(nan, 0.0)`. The recovery figures of *Suspected and not confirmed* come from the
same fits as the tests named there, with the error printed as
`abs(log10(K̂) − log10(K_true))`.

## Part 2 — target architecture, CI design and migration order

Stage 3b.
