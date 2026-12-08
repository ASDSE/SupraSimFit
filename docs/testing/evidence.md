# Test-suite evidence

Measurements of the test suite at the base commit of Stage 2, GUI tests included. For each
test they answer: what does it cost, and what does it protect that no other test protects.
This file states facts only; it judges no test and proposes no change. The stages and the
log are in `STATUS.md`.

The scripts are under `evidence/scripts/`; the data files they write are not in the
repository (§8). Every number below names the run it comes from (§2) and the command that
reproduces it (§9).

## 1. Base

- **Commit:** `f4658958` (`origin/main`, "chore: refresh knowledge graph").
- **Suite:** 2 569 collected tests in 115 test files: 1 516 under `tests/unit/` (outside
  `gui/`), 945 under `tests/unit/gui/`, 108 under `tests/integration/`.
- **Result:** 2 561 passed, 4 failed, 4 skipped, in every full run of the base.
- **On this branch:** the same 4 failed and no other. The full run (`-n 8`, 2026-12-08
  12:53–13:03) collected 2 576: 2 568 passed, 4 failed, 4 skipped. The tests beyond the
  base's are the cases of
  `test_documentation_current.py::test_no_live_text_names_machinery_the_app_does_not_have`
  over this stage's files, one per file. After the data moved out of the repository and
  `evidence/scripts/evidence_data.py` was added, the two documentation test files were run
  again: 8 such cases (`evidence.md` and the seven scripts), all passing, and the base's
  3 documentation failures; no test file names `docs/testing/`.

### The four tests that fail on the base

| Test | Assertion message |
|---|---|
| `tests/unit/test_documentation_current.py::test_the_documents_name_the_fit_the_app_performs` | `Readme.md does not say how a fit is made: ['variable projection', 'confidence interval', 'noise law']` |
| `tests/unit/test_documentation_input_aware.py::test_the_readme_explains_every_verdict_a_fit_can_report` | `Readme.md no longer explains these verdicts: ['CONSISTENT', 'INPUTS_EXPLAIN', 'INPUTS_CONFLICT', 'MODEL_INADEQUATE', 'MODEL_AND_INPUTS']` |
| `tests/unit/test_documentation_input_aware.py::test_the_readme_explains_every_basis_a_noise_law_can_report` | `Readme.md no longer explains these bases: ['REPLICATES', 'SINGLE_TITRATION', 'TOO_FEW_POINTS']` |
| `tests/integration/test_sensitivity_workers.py::test_the_point_weights_of_the_run_reach_every_worker_process` | `IndexError: tuple index out of range` at `assert in_pool[2] == here[2]` |

The first three read `Readme.md`, which was rewritten in `0bffc771` and `a9712235`
(2026-11-25). The owner decided: no issue and no fix for them in this pass.

**The fourth, examined at the owner's request.** The test compares the third element of
the result of `core.pipeline.sensitivity._fit_perturbed`. That function returns
`({parameter: value}, R²)`; its third element, the profile R², was removed in `232558b4`
(2026-11-14, "feat: rebuild Ka confidence on the scaled-drop axis"). The behaviour the test
names was checked by a run, `evidence/scripts/point_weights.py`, which takes the test's own
batch and weights:

```
worker processes alive at each result: min 2, max 2
jobs 32; length of a result 2
pooled weighted == in-process weighted: parameters 32/32, R2 32/32
pooled weighted Ka_guest != pooled unweighted Ka_guest: 32/32
```

In the present code the point weights of a run reach every worker process: each of the 32
fits made over two worker processes equals, parameter for parameter and in R², the same
fit made in the calling process with the weights, and differs from the fit made without
them. The test is out of date; no issue was opened.

## 2. Machine, tools and runs

- **Machine:** Apple M3 Max, 16 cores (12 performance, 4 efficiency), 128 GB, macOS 26.3.1.
- **Software:** Python 3.13.5, uv 0.11.24, pytest 9.0.2, pytest-cov 7.1.0, coverage
  7.18.0, pytest-xdist 3.8.0, PyQt6 6.10.2 (Qt 6.10.0), numpy 2.4.2, scipy 1.17.0. Every
  test run sets `QT_QPA_PLATFORM=offscreen`. No random seed is set by any run; the suite
  sets its own.
- **Development dependencies added by this stage:** pytest-cov (per-test coverage) and
  pytest-xdist (the cross-check of §4.3). No runtime dependency changed.

| Run | When (CET) | Where | Conditions | Used for |
|---|---|---|---|---|
| R1 serial timing | 12-07 21:56–22:31 | working tree | idle machine; on battery from 22:18 | run-to-run variation only (§3.3) |
| R2 per-test coverage | 12-07 22:43–23:31 | working tree | on battery; serial | §4 |
| R3 sysmon cross-check | 12-07 23:31–23:40 | working tree | on battery; `-n 16` | §4.3 |
| R4 serial timing | 12-08 10:17–10:51 | working tree | on AC; polluted (below) | nothing |
| R5 serial timing | 12-08 10:52–11:26 | clean checkout of `f4658958` | on AC; idle machine | §3 (the per-test durations) |
| R6 mutmut stats | 12-08 11:55–12:23 | working tree | on AC; 8 workers, `nice -n 15` | §6 |
| R7 mutmut sample | 12-08 12:24–12:36 | working tree | on AC; 8 workers, `nice -n 15` | §6 |

- **Working tree** is `f4658958` plus this stage's untracked files under
  `docs/testing/evidence/`; `core/`, `gui/`, `validation/` and `tests/` are those of the
  base. `test_documentation_current.py::test_no_live_text_names_machinery_the_app_does_not_have`
  is parametrized over the repository's live texts, so each new Python file of
  `evidence/scripts/` and `evidence.md` add one case: R2 and R3 collected 2 574 tests, the
  2 569 of the base and 5 such cases, which passed and executed no line of `core/` or
  `gui/`.
- **R4** is not a measurement: a `mutants/` copy of the repository left by mutmut was in
  the tree, and the same parametrized test collected it (2 834 tests, 3 extra failures).
  R5 replaces it.
- **Power.** The Mac ran on battery from 22:18 on 12-07 and hibernated from 00:40 to 10:08
  on 12-08. No number in this file comes from a run that spanned the hibernation; a mutmut
  stats pass that did was stopped and discarded. R5, the source of the durations, ran on
  AC on an idle machine.
- **Load.** From 11:35 on 12-08 runs used at most 8 workers under `nice -n 15`, so the
  owner could use the machine; R6 and R7 ran so. Their times are noisier than R5's and
  are used only for the cost figures of §6.

## 3. Count and duration of every test

Source: R5. Data: `durations.csv` (§8) — per test the outcome, the JUnit time
(setup + call + teardown) and the three phases as pytest's `--durations=0` prints them
(to 0.01 s).

### 3.1 Totals

- Wall time of the full serial run: **2 068.6 s** (34 min 29 s); sum of the per-test
  times: 2 063.7 s.

| Directory | Tests | Seconds | Share |
|---|---:|---:|---:|
| `tests/integration/` | 108 | 916.2 | 44.4 % |
| `tests/unit/` (outside `gui/`) | 1 516 | 787.4 | 38.2 % |
| `tests/unit/gui/` | 945 | 360.1 | 17.4 % |

### 3.2 Distribution

- Per test: median 0.027 s, 90th percentile 0.54 s, 99th percentile 15.7 s, maximum
  199.6 s.
- 168 tests take 1 s or more and account for 1 834.5 s (88.9 % of the total); 57 take
  10 s or more (1 431.2 s, 69.3 %); 5 take 60 s or more (480.2 s, 23.3 %). The 20 slowest
  account for 45.0 %.
- In 7 tests the setup phase (fixtures) takes 1 s or more and longer than the call.

The ten slowest:

| Seconds | Test |
|---:|---|
| 199.6 | `tests/integration/test_reference_screens.py::test_the_command_renders_every_reference_screen_in_both_themes` |
| 77.1 | `tests/integration/test_homogeneity.py::test_fitted_constants_follow_the_concentration_unit[H2G-constant-totals]` |
| 72.8 | `tests/integration/test_homogeneity.py::test_fitted_constants_follow_the_concentration_unit[H2G-diluted]` |
| 66.3 | `tests/integration/test_homogeneity.py::test_fitted_constants_follow_the_concentration_unit[HG2-constant-totals]` |
| 64.4 | `tests/unit/test_validation_reference.py::test_the_reference_edge_is_where_an_exhaustive_computation_puts_it[inner-minimum-off-the-node-axis]` |
| 59.6 | `tests/integration/test_homogeneity.py::test_fitted_constants_follow_the_concentration_unit[HG2-diluted]` |
| 51.5 | `tests/unit/test_inflation.py::test_stated_additions_widen_the_reference_of_the_conflict_statistic_and_leave_the_statistic_alone` |
| 38.8 | `tests/integration/test_input_aware_curve.py::test_every_drawn_point_is_the_lowest_solution_over_the_inputs` (setup) |
| 38.7 | `tests/integration/test_sensitivity_sources.py::test_the_average_of_replicates_carries_the_addition_error_over_root_m[4]` |
| 38.5 | `tests/integration/test_sensitivity_sources.py::test_the_average_of_replicates_carries_the_addition_error_over_root_m[1]` |

Per test file: `by_test_file.csv` (§8, sorted by seconds).

### 3.3 Run-to-run variation

For the 173 tests of 1 s or more in R1, the ratio of the R5 time to the R1 time has median
1.011, 5th percentile 0.685 and 95th percentile 1.089; the sums are 2 077.9 s (R1) and
2 063.7 s (R5). A single test's time can differ by about 30 % between two serial runs.

### 3.4 Skipped tests

`tests/unit/gui/test_appearance.py::test_the_mode_chosen_is_the_scheme_qt_draws_in_against_the_operating_system`,
`tests/unit/test_io.py::TestCsvReader::test_loads_patrick_file`,
`tests/unit/test_io_bmg.py::TestBMGParse::test_shape_and_placeholders`,
`tests/unit/test_io_bmg.py::TestBMGRoundTripAfterConcentrationFix::test_full_round_trip`.

### 3.5 Tests with a time limit

Some tests assert a wall-clock limit. Under the load and instrumentation of the mutmut
stats pass (§6) three of them failed while passing in every serial run:
`test_sensitivity_workers.py::test_a_stop_is_answered_while_the_pool_is_still_starting`
(limit 10 s, measured 12.5 s) and, in
`tests/unit/gui/test_session_lifecycle.py`, `test_a_second_fit_does_not_leave_the_first_fits_profile_running`
and `test_loading_other_data_discards_the_ka_profile_still_computed_for_the_old_fit`
(a 60 s wait for a background worker). The 60 s wait is the default of `_wait_until`,
which that file calls 33 times.

## 4. Per-test coverage of `core/` and `gui/`

Source: R2. Data (§8):

- `coverage_by_file.csv` — per source file: statements, statements executed by
  at least one test, only at import (during collection, outside any test), by no one, and
  by exactly one test.
- `coverage_by_test.csv` — per test: statements of `core/` and of `gui/` it
  executes, and those only it executes.
- `unique_lines.csv` — every statement exactly one test executes, with that test.
- `unexecuted_lines.csv` — every statement no test executes, and whether it ran
  at import.
- `line_tests.npz` — the whole matrix: which tests execute each statement.

A test executes a statement when the statement runs during its setup, call or teardown,
in the test process, in a thread it starts, or in a worker process it starts (§4.3).
Lines, not branches, are measured.

### 4.1 Totals

| | Statements | Executed by a test | Only at import | By no one | By exactly one test |
|---|---:|---:|---:|---:|---:|
| `core/` (48 files) | 5 261 | 5 072 | 8 | 181 | 387 |
| `gui/` (48 files) | 13 820 | 12 807 | 96 | 917 | 3 153 |
| Total | 19 081 | 17 879 | 104 | 1 098 | 3 540 |

### 4.2 Per test

- 302 tests execute at least one statement no other test executes (139 in `core/`, 166 in
  `gui/`); 2 267 execute none.
- 507 tests execute no statement of `core/`, 1 587 none of `gui/`, 333 neither. A test of
  `validation/` or of the documents executes code outside the measured directories, which
  this measurement does not see (§7).
- The tests with the most statements only they execute:

| `core/` | `gui/` | Test |
|---:|---:|---|
| 98 | 2 641 | `tests/integration/test_reference_screens.py::test_the_command_renders_every_reference_screen_in_both_themes` |
| 48 | 0 | `tests/unit/test_io_bmg.py::TestBMGParseSynthetic::test_detects_and_parses_a_plate_grid` |
| 0 | 35 | `tests/unit/gui/test_simulation.py::test_settings_survive_a_save_and_load` |
| 20 | 0 | `tests/unit/test_io_bmg.py::TestXlsxDispatcher::test_structured_xlsx_still_works` |
| 8 | 9 | `tests/unit/gui/test_hidden_fits.py::test_switching_to_another_channel_and_back_restores_the_fit` |
| 14 | 0 | `tests/unit/test_io.py::TestTxtWriter::test_write_results_via_public_api` |

The statements of a module that a test's worker processes import count as executed by
that test; the reference-screens test renders each screen in a process of its own.

Statements of `core/` executed by no one, by file (files with any):

| File | Statements | By no one | By one test |
|---|---:|---:|---:|
| `core/io/formats/xlsx_reader.py` | 63 | 27 | 20 |
| `core/io/formats/ensight_reader.py` | 197 | 20 | 11 |
| `core/io/formats/bmg_reader.py` | 100 | 18 | 50 |
| `core/assays/base.py` | 121 | 12 | 7 |
| `core/io/formats/jasco_reader.py` | 127 | 11 | 5 |
| `core/pipeline/inflation.py` | 154 | 11 | 0 |
| `core/pipeline/input_aware.py` | 553 | 9 | 12 |
| `core/pipeline/varpro.py` | 738 | 9 | 10 |
| `core/pipeline/sensitivity.py` | 444 | 8 | 10 |
| `core/io/formats/txt.py` | 79 | 6 | 10 |
| `core/models/equilibrium.py` | 165 | 6 | 4 |
| `core/pipeline/budget.py` | 104 | 4 | 4 |
| `core/pipeline/noise.py` | 167 | 4 | 3 |
| `core/pipeline/reporting.py` | 146 | 4 | 4 |
| `core/assays/ida.py` | 48 | 3 | 6 |
| `core/data_processing/measurement_set.py` | 214 | 3 | 25 |
| `core/pipeline/diagnostics.py` | 284 | 3 | 12 |
| `core/pipeline/fit_pipeline.py` | 346 | 3 | 23 |
| `core/pipeline/inputs.py` | 258 | 3 | 5 |
| `core/simulation.py` | 75 | 3 | 25 |
| `core/assays/dba.py` | 42 | 2 | 3 |
| `core/assays/gda.py` | 48 | 2 | 7 |
| `core/io/formats/csv_reader.py` | 95 | 2 | 9 |
| `core/pipeline/profile.py` | 143 | 2 | 50 |
| `core/pipeline/results_io.py` | 90 | 2 | 29 |
| `core/assays/registry.py` | 39 | 1 | 0 |
| `core/data_processing/concentration.py` | 27 | 1 | 10 |
| `core/io/__init__.py` | 59 | 1 | 9 |
| `core/io/registry.py` | 32 | 1 | 6 |

The `gui/` files with the most statements executed by no one are
`gui/design/components.py` (287 of 2 512), `gui/update_dialog.py` (86 of 105),
`gui/session_model.py` (70 of 1 219), `gui/main_window.py` (65 of 553) and
`gui/views/simulation.py` (59 of 635); all files are in `coverage_by_file.csv`.

### 4.3 Threads and worker processes

pytest-cov records each test as a context of coverage's C tracer. Two kinds of execution
escape those contexts, and `evidence/scripts/attribution.py`, a pytest plugin loaded only by
R2, attributes them to the running test:

- **Worker processes.** The sensitivity analysis fans out over spawned processes. Coverage
  measures them through `patch = subprocess`; the plugin gives each the running test's node
  id as its context. On a sample (`test_sensitivity_workers.py`, `gui/test_errors.py`,
  `gui/test_sensitivity.py`), 178 lines of `core/pipeline/sensitivity.py`
  were attributed to a test with the plugin and only to import without it.
- **QThreads.** Qt starts them outside `threading`, so the tracer is not installed in
  them. The plugin installs it at the start of each `QThread.run`. On a minimal QThread
  program, coverage of the function the thread calls was 25 % without and 100 % with it.

**Cross-check (R3).** Coverage's `sysmon` core sees every thread natively but records no
per-test context. Over the whole suite, the set of lines of `core/` and `gui/` it records
equals R2's: 22 152 lines each, none in one set and not the other.

**No blind spot for worker processes.** The two functions that run only in the
sensitivity analysis's worker processes, `_init_worker` and `_worker_fit` in
`core/pipeline/sensitivity.py`, are executed by 14 tests in R2.

### 4.4 Functions no test calls

The mutmut stats pass (R6, §6) records, per function of `core/`, the tests during which
the function is called in the test process. It found no test for eight functions.
Checked against R2:

| Function | Statements in body | Tests executing it (R2) |
|---|---:|---:|
| `core/assays/dba.py::create_dba_host_to_dye` | 1 | 0 |
| `core/assays/dba.py::create_dba_dye_to_host` | 1 | 0 |
| `core/assays/registry.py::list_assay_types` | 1 | 0 |
| `core/io/formats/xlsx_reader.py::XlsxReader._parse_multi_sheet` | 13 | 0 |
| `core/io/formats/xlsx_reader.py::XlsxReader._parse_wide` | 7 | 0 |
| `core/io/registry.py::register_writer` | 3 | 15 |
| `core/pipeline/sensitivity.py::_init_worker` | 1 | 14 |
| `core/pipeline/sensitivity.py::_worker_fit` | 1 | 14 |

Five functions are executed by no test. The other three are blind spots of the mutmut
stats pass, not gaps: `register_writer` runs when a module is imported, and mutmut drops
calls made during collection; `_init_worker` and `_worker_fit` run only in spawned worker
processes, which mutmut does not trace.

## 5. History of every test file

Data (§8): `history.csv` (one row per Python file under `tests/` at `f4658958`: date
and commit that added it, date of the last change, number of commits, and the number of
each kind) and `history_commits.csv` (one row per file and commit, with the
subject). The kind is the Conventional Commits type of the subject line; history follows
renames (`git log --follow`) and leaves out merge commits. Dates are author dates.

- 125 Python files: the 115 test files and 10 others (`__init__.py`, two `conftest.py`,
  and the helpers `layout_rules.py`, `menus.py`, `sensitivity_results.py`,
  `session_setup.py` under `tests/unit/gui/`).
- 645 file changes in 179 distinct commits: feat 323, fix 177, test 70, refactor 42,
  style 17, docs 13, chore 2, other 1.
- The 115 test files were added between 2026-02-09 and 2026-11-16: 38 in September 2026
  and 40 in November 2026. The commit that added a test file was a feat in 81 cases, fix
  25, test 13, docs 3, refactor 2, other 1 (counted over all 125 files).
- Commits per test file: median 3, maximum 24
  (`tests/unit/test_fit_results.py`); 11 test files have one commit only. The history of 74
  test files contains at least one fix commit.

## 6. Mutation testing — dropped

On 2026-12-08 the owner took mutation testing out of this pass: "I decided it is not worth
its cost here (long runs on the fit engine, heavy triage of survivors, and it does not show
which tests are redundant)." Its configuration and dependency were removed; nothing of it
remains in the pull request. What was measured before the decision:

- **Tool:** mutmut 3.10.0 on `core/`: 16 324 mutants in 48 files.
- **Stats pass (R6):** mutant generation, the full suite under mutmut's instrumentation
  and the two mutants of `core/models/linear.py` (both killed) took 1 696 s at 8 workers.
  Summing the instrumented duration of every test that calls a mutant's function over all
  mutants gives 5 039 CPU-hours, about 26 days at 8 workers — the cost of running
  every covering test against every mutant, which recording all killing tests needs. The
  tests that call a mutant's function number 93 per mutant at the median (90th percentile
  397, maximum 1 095). 149 mutants in eight functions have no test (§4.4).
- **Timing sample (R7):** 40 mutants drawn at random (`random.Random(20261208)`) from the
  16 322 outside `core/models/linear.py`, run with `process_isolation = "fork"`: 720 s
  wall at 8 workers. 24 killed, 1 survived, 15 ended in a segmentation fault. One of the
  15 was run again in a fresh, unforked process and was killed there by
  `tests/unit/test_measurement_set.py::TestRefusedData::test_data_with_no_measurement_are_refused`;
  the faults come from forking on macOS, not from the mutants. A run with
  `process_isolation = "spawn"` was stopped unfinished when the owner decided.
- **Isolation on macOS:** with `forkserver` the stats pass crashed importing
  `setproctitle` in a forked child; with `fork` a share of mutant workers crashed.

A time-boxed pilot on `core/models/` stays possible later, only if the owner asks for it.

## 7. What was not measured

- **Mutation testing** — dropped (§6).
- **Coverage of `validation/`.** 210 tests (`tests/unit/test_validation_*.py`) exercise
  `validation/`; coverage was measured for `core/` and `gui/` only, so what those tests
  alone execute in `validation/` is not shown. The owner decided against the extra run;
  those tests are reviewed after Stage 4.
- **Branch coverage.** Lines only; two tests that execute the same lines through different
  branches look alike here.
- **What a test asserts.** Coverage records what a test executes, not what it checks.
- **Timing under parallel execution.** All durations are serial (R5).

## 8. Data files

The data files are not in the repository. They live in `docs/testing/evidence/data/`,
which is git-ignored and copied from the main checkout into each new worktree through
`.worktreeinclude`. Every number this file needs is written out above; the data hold the
same measurements per test, per statement and per commit. A script that needs a file that
is missing stops and names the command that regenerates it.

| File | Rows | Columns | Regenerated by (§9) | Time |
|---|---|---|---|---|
| `durations.csv` | one per test (2 569) | `nodeid`, `file`, `outcome` (`passed`, `failure`, `skipped`), `total_s`, `setup_s`, `call_s`, `teardown_s` | Durations | about 35 min |
| `coverage_by_file.csv` | one per source file of `core/`, `gui/` (96) | `file`, `statements`, `executed_by_tests`, `executed_only_at_import`, `executed_by_no_one`, `executed_by_one_test` | Coverage | about 48 min |
| `coverage_by_test.csv` | one per test | `nodeid`, `core_lines`, `gui_lines`, `core_unique`, `gui_unique` | Coverage | about 48 min |
| `unique_lines.csv` | one per statement exactly one test executes (3 540) | `file`, `line`, `nodeid` | Coverage | about 48 min |
| `unexecuted_lines.csv` | one per statement no test executes (1 202) | `file`, `line`, `executed_at_import` (1: ran at import only) | Coverage | about 48 min |
| `line_tests.npz` | the tests × statements matrix | `tests` (node ids), `lines` (`file:line`), `bits` (`numpy.packbits` of the boolean matrix along axis 1), `n_lines` | Coverage | about 48 min |
| `history.csv`, `history_commits.csv` | §5 | §5 | History | a few seconds |
| `by_test_file.csv` | one per test file (115) | tests, seconds, failed, skipped, tests with a unique line, unique lines in `core/` and `gui/`, date added, commits and their kinds | Per test file (needs the durations, coverage and history files) | under a second |

The coverage files all come from one run; its time is that of R2, the coverage tables
taking about 2 s after it. To read the matrix:

```python
import numpy as np
z = np.load('docs/testing/evidence/data/line_tests.npz')
matrix = np.unpackbits(z['bits'], axis=1)[:, : int(z['n_lines'])].astype(bool)  # tests × statements
```

## 9. Reproduction

Every command runs from the repository root of this branch after `uv sync`, unless it says
otherwise. Each script writes into `docs/testing/evidence/data/`. Heavy runs go on AC
power, with at most 8 workers, under `nice -n 15`.

**Durations (R5)** — in a clean checkout of the base, with this branch's environment
(about 35 min):

```bash
git worktree add --detach ../evidence-base f4658958
cd ../evidence-base
QT_QPA_PLATFORM=offscreen nice -n 15 <this branch>/.venv/bin/python -m pytest -p no:cacheprovider --junitxml=run.xml -o junit_duration_report=total --durations=0 --durations-min=0 > run.log 2>&1
<this branch>/.venv/bin/python <this branch>/docs/testing/evidence/scripts/durations.py run.xml run.log
```

`durations.py` rebuilds each node id from the test files in the directory it runs in, so it
runs in the checkout the tests ran in.

**Coverage (R2)** — `EVIDENCE_COVERAGE_DIR` is an absolute path of an empty directory
(about 48 min, then about 2 s; needs `durations.csv`):

```bash
EVIDENCE_COVERAGE_DIR=/abs/cov QT_QPA_PLATFORM=offscreen nice -n 15 uv run python -m pytest -p no:cacheprovider -p docs.testing.evidence.scripts.attribution --cov --cov-config=docs/testing/evidence/coveragerc --cov-context=test --cov-report=
uv run python docs/testing/evidence/scripts/coverage_tables.py /abs/cov/.coverage
```

**Cross-check (R3)** (about 10 min at 8 workers):

```bash
EVIDENCE_COVERAGE_DIR=/abs/covsys QT_QPA_PLATFORM=offscreen nice -n 15 uv run python -m pytest -p no:cacheprovider -o addopts="" -q -n 8 --cov --cov-config=docs/testing/evidence/coveragerc-sysmon --cov-report=
```

R3 ran with `-n 16`; the owner's limit is now 8 workers. Compare the line sets with
`coverage.CoverageData(basename=...).lines(file)` for every file of `core/` and `gui/`.

**History** (a few seconds):

```bash
uv run python docs/testing/evidence/scripts/history.py f4658958
```

**Per test file** (under a second):

```bash
uv run python docs/testing/evidence/scripts/by_file.py
```

**The fourth failing test (§1):**

```bash
QT_QPA_PLATFORM=offscreen uv run python -m docs.testing.evidence.scripts.point_weights
```

## 10. Tools and the alternatives weighed

- **Durations — pytest's JUnit XML and `--durations=0`**, both built in. Alternatives:
  pytest-reportlog (a dependency for the same numbers); times from a parallel run (each
  test then shares the machine with others; R1 and R5 show serial runs already vary by
  about 30 % per test).
- **Per-test coverage — coverage.py through pytest-cov's `--cov-context=test`**, which
  records each test by node id, phase by phase. Alternatives: coverage's own
  `dynamic_context = test_function`, which starts a context per test function, so the
  parametrized cases of a function share one and fixture setup is outside it; coverage's
  `sysmon` core, which coverage documents as not supporting dynamic contexts (used only for
  the cross-check); running each test alone under coverage (2 569 processes, each paying
  the import of numpy, scipy and Qt). Serial rather than under xdist: on a sample of four
  test files, xdist
  attributed 2 309 more line–test pairs, statements run when a module is first imported in
  a worker, which depend on how tests are distributed.
- **History — `git log --follow`**, which follows renames. Alternative: the pull requests
  on GitHub (labels, titles); the commit subjects already carry the Conventional Commits
  type, and the pull requests cover only part of the history.
- **Mutation testing — mutmut 3.10.0**, before it was dropped. Alternative: cosmic-ray,
  which runs one configured test command per mutant and reads only its exit status; with
  no selection of the tests that call the mutated function, each of the 16 324 mutants
  would run the whole 34-minute suite.
