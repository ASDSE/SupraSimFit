# Test-suite pass: status

The state of the staged test-suite pass. `brief.md` holds what the owner requires; this
file holds how the pass runs and what each stage produced. A coordinator session takes the
pass over from these two files.

## How the pass runs

- **Roles.** The owner (Ahmad) approves every stage prompt and merges every pull request.
  The coordinator drafts each stage prompt, starts one fresh session per stage, checks its
  pull request and keeps this file. It writes only under `docs/testing/`.
- **One stage at a time.** A stage session fetches, branches from the current
  `origin/main`, opens its pull request against `main` and adds its entry to the log below
  in that pull request. `graphify-out/` is never committed. Each pull request is complete
  in itself.
- **Stage prompts.** A prompt names the task, the files to read, the files not to read,
  the output file and the stop condition. It points to files and summarises none. The
  coordinator drafts it from the owner's planning report, which stays outside the
  repository and is not handed to a stage.
- **The coordinator reads neither `tests/` nor the engine source** before the evidence
  stage is merged, and holds no view on which tests are good until then.
- **Verdicts.** The coordinator re-runs the commands a pull request records — a sample
  where a full run is long — and commits its verdict to that pull request's branch, in
  this file only: what it verified, what it could not, what the owner decides.
- **No force.** No session uses a force option (`git add -f`, `--force`, `--no-verify`) or
  commits a git-ignored file. Where a step seems to need one, it stops and asks the owner.
- **Heavy runs** start on mains power only (`pmset -g batt`), use at most 8 workers and run
  under `nice -n 15`. Before a single run of more than one hour the owner gets the estimate
  and gives the go-ahead.
- **Evidence data** live in `docs/testing/evidence/data/`, git-ignored, and reach each new
  worktree from the main checkout through `.worktreeinclude`.

## Checks on a pull request

Every pull request of the pass:

- changes nothing under `core/` or `validation/`, and no runtime dependency;
- keeps to *What stays unchanged* in `brief.md`.

A pull request that changes tests, code or dependencies also shows:

- the suite gives no failure that its base does not give;
- each new or replacement test fails when the property it checks is deliberately broken in
  the code; the pull request records the break and the failing output;
- a test is removed only where it checks no property of a catalogue, or where another test,
  named in the pull request, checks the same property; in the fit engine (`core/models/`,
  `core/assays/`, `core/optimizer/`, `core/pipeline/`) that other test is first shown to fail
  under such a break;
- the removal of a test that guards a claim of the paper carries the owner's sign-off;
- the lines left with no test, listed as information — coverage is no criterion;
- the number of tests and the runtime before and after.

A pull request that changes documents only runs no suite. Every measurement records the
commit it was taken at and the command that produced it.

## Stages

| Stage | Track | Output | Go when |
|---|---|---|---|
| 0 | — | `brief.md`, `STATUS.md` | merged |
| 1 | Core | `properties.md`: what must be true of the science, the data handling and the fail-fast contracts | the owner signs the catalogue off |
| 2 | Both | `evidence.md`: measurements of the whole suite, GUI tests included | the recorded commands reproduce the numbers |
| 3a | Core | `plan.md` part 1: each core test mapped to the catalogue, with what should happen to it; a note at the top of `tests/CLAUDE.md` pointing to it | the owner approves the map |
| 3b | Core | `plan.md` part 2: the target architecture, the CI design for both tracks and the order of migration | the owner approves the plan |
| 4 | Core | one pull request per module; the first adds the markers and the CI workflow | the checks above hold on each |
| 5 | GUI | `gui-properties.md`: what must be true of the interface, from `docs/design/DESIGN.md`, `gui/CLAUDE.md` and the GUI conventions of `CLAUDE.md` | the owner signs the catalogue off |
| 6 | GUI | `gui-plan.md`: each GUI test mapped to that catalogue | the owner approves the plan |
| 7 | GUI | one pull request per view | the checks above hold on each |
| 8 | Both | `tests/CLAUDE.md` rewritten, `CLAUDE.md` trimmed | the owner approves |

Stage 2 measures and reads no catalogue, so it does not wait for the sign-off of Stage 1.
Stages 4 and 7 measure before and after on their own base, and check their module's test
files against the plan as they stand on that base.

The tests of `validation/` stay as they are during Stages 3 and 4. A short step after Stage 4
reviews them by the same standard: what checks the arithmetic of scoring and judging a rate
stays. Mutation testing is no part of the pass (Stage 2 in the log).

## Log

One entry per stage: pull request, decisions, artefacts, measurements, open questions for
the owner.

### Stage 0 — setup

- **Pull request:** [ASDSE/SupraSimFit#63](https://github.com/ASDSE/SupraSimFit/pull/63).
- **Decisions:** the staging above; the requirements in `brief.md`.
- **Artefacts:** `docs/testing/brief.md`, `docs/testing/STATUS.md`.
- **Measurements:** none. The base is `main` at `2ce379a9`.
- **Open questions for the owner:** whether *DBA* in the paper includes the two stepwise
  models (see `brief.md`).

### Stage 1 — core property catalogue

- **Pull request:** [ASDSE/SupraSimFit#64](https://github.com/ASDSE/SupraSimFit/pull/64).
- **Decisions** (the owner, in the Stage 1 session and on review of the pull request;
  recorded in `properties.md`): *DBA* in the paper covers both 1:1 directions and both
  stepwise models, and claim 7 reads "states a total uncertainty budget" — both now in
  `brief.md`, whose open question is closed; results files of earlier releases keep their
  present contract (read and scored again); claim 8 includes predicted precision; a Ka
  recovered from noise-free data is within 10⁻⁴ decade of the truth for K·c from 0.01 to 10⁴
  with no true parameter on a bound; FT-2's tolerance accepted, CI-12 reduced to its first
  statement; the two rates no validation check claims are ASDSE/SupraSimFit#65 (SM-6) and
  ASDSE/SupraSimFit#66 (NL-5), after the pass.
- **Artefacts:** `docs/testing/properties.md` — 136 properties in 14 sections (equilibrium
  models, assays and dilution, units and data handling, the fit, noise law, intervals,
  uncertain inputs, additions, model checking, sensitivity and budget, simulation, results
  files, the bit-identical path, fail-fast contracts), each with its conditions, the claim
  mapping, the noise-free accuracy of Ka, and the Wolfram inputs W1–W6 that derive the closed
  forms; `docs/testing/brief.md` updated as above.
- **Measurements:** none; no suite run. The base is `main` at `368a108c`.
- **Open questions for the owner:** sign-off of the catalogue and the claim mapping.
- **Coordinator's verdict** (at `5b4760b5`): ready for the owner's sign-off.
  - *Verified.* The pull request changes three files under `docs/testing/` and nothing
    else. The session's log shows no file opened under `tests/`, `gui/` or `docs/design/`;
    it read `core/` as public signatures and docstrings, the registry, and a few lines of
    `validation/scenarios.py` and `validation/generate.py` for the definition of K·c. All
    six Wolfram derivations of the appendix were run again and give the recorded results.
    All 136 entries carry conditions, source, oracle, kind, cost, claim and basis. Three
    statements cited from `docs/scientific-summary.md` were looked up and are there. The
    seven decisions of the owner are applied as given.
  - *Not verified.* Whether each statement is scientifically right: 16 entries rest on a
    Wolfram derivation, 20 carry an inference of the stage marked **[I]**. Whether the
    catalogue is complete against the software: the coordinator does not read `core/`; a
    comparison with the layer table of `CLAUDE.md` shows no missing layer. About 47 entries
    cite only the docstrings of `core/` — the readers, results files, fail-fast contracts
    and simulation — and state what the code says of itself.
  - *Basis of the 10⁻⁴ decade.* The first version of the catalogue (`9bc38b61`) derived a
    design-strength measure in its appendix; by that table the engine resolves a noise-free
    Ka at least twenty times finer than 10⁻⁴ decade across K·c from 0.01 to 10⁴. The
    coordinator computed that margin from the table; no fit was run.
  - *For the owner.* Sign-off of the catalogue and the claim mapping. Sections C (data
    handling), K (simulation), L (results files) and N (fail-fast) rest on docstrings alone
    and are the ones to read first.

### Stage 2 — evidence run

- **Pull request:** [ASDSE/SupraSimFit#67](https://github.com/ASDSE/SupraSimFit/pull/67).
- **Decisions** (the owner, through the coordinator, 2026-12-07/08):
  - The four tests that fail on the base (`f4658958`) are recorded as failing, not fixed;
    no issue for the three that read `Readme.md`. The fourth,
    `test_the_point_weights_of_the_run_reach_every_worker_process`, was examined: the
    behaviour it names holds in the present code (a run shows it), and the test indexes a
    result element that `232558b4` removed. No issue opened. The check on this pull
    request is that the suite's result equals the base's: the same four failures and no
    other. It holds: the branch fails the same 4 tests and no other; its extra cases are
    the documentation scan over this stage's files, one per file, all passing
    (`evidence.md` §1).
  - Heavy runs only on AC power, at most 8 workers, under `nice -n 15`.
  - **Mutation testing dropped on 2026-12-08.** The owner's words: "I decided it is not
    worth its cost here (long runs on the fit engine, heavy triage of survivors, and it
    does not show which tests are redundant)." Its dependency (mutmut) and configuration
    were removed. Numbers taken before the decision: 16 324 mutants of `core/` in 48 files;
    every covering test against every mutant would take 5 039 CPU-hours (about 26 days at
    8 workers); a timing sample of 40 random mutants (seed 20261208) ran in 720 s at 8
    workers — 24 killed, 1 survived, 15 segmentation faults caused by fork isolation on
    macOS. A time-boxed pilot on `core/models/` stays possible later, and only if the owner
    asks for it.
- **Artefacts:** `docs/testing/evidence.md`; scripts under `docs/testing/evidence/scripts/`;
  coverage settings `docs/testing/evidence/coveragerc` and `coveragerc-sysmon`;
  development dependencies pytest-cov and pytest-xdist. The data files (durations,
  per-test coverage, the tests × statements matrix, unique and unexecuted statements,
  per-file join, git history) are not committed: they live in the git-ignored
  `docs/testing/evidence/data/`, which `.worktreeinclude` copies from the main checkout
  into each new worktree (owner's decision, 2026-12-08). The coordinator copies them into
  the main checkout after the merge.
- **Measurements** (details and commands in `evidence.md`): 2 569 tests; serial run
  2 068.6 s at `f4658958` on an idle machine on AC; 168 tests of 1 s or more take 88.9 %
  of the time. Coverage of `core/` and `gui/`: 19 081 statements, 17 879 executed by a
  test, 1 098 by no one, 3 540 by exactly one test; 302 tests execute a statement no other
  test executes. Five functions of `core/` are executed by no test. History of 125 files
  under `tests/`: 645 changes in 179 commits (feat 323, fix 177, test 70, refactor 42).
- **Open questions for the owner:** none. Coverage of `validation/` was not measured (210
  tests exercise it); the owner decided against the extra run, and those tests are reviewed
  after Stage 4.
- **For Stage 3:** three tests with a wall-clock limit failed under the load of the
  mutation work and pass in every serial run (`evidence.md` §3.5).
- **Coordinator's verdict** (at `c9811944`): ready for the owner's merge.
  - *Verified.* The pull request changes 16 files: documents and scripts under
    `docs/testing/`, one line each in `.gitignore` and `.worktreeinclude`, and the two
    development dependencies; nothing under `core/`, `validation/`, `gui/` or `tests/`, no
    git-ignored file, no trace of mutation testing; numpy and scipy are at the versions of
    `main`. Run again by the coordinator: the four failing tests fail on `main` with the
    recorded messages; the history script reproduces both history files byte for byte; the
    per-file join reproduces `by_test_file.csv` byte for byte; every total of §1, §3 and §4
    of `evidence.md` recomputed from the data files equals the printed one; the worker
    check of §1 prints the recorded four lines; `tests/unit/test_diagnostics.py` run alone
    takes 23.9 s against the recorded 23.4 s, and its per-test statement counts equal the
    recorded ones for 55 of its 56 tests.
  - *Not verified.* The full timing run and the full coverage run were not repeated (35
    and 48 minutes); the comparison of the two coverage tracers (§4.3) and the numbers of
    the dropped mutation work (§6) are the stage's own.
  - *A property of the data to keep in mind.* The 56th test of the sample differs by 103
    statements of `gui/`: a statement that runs when a module is first imported is counted
    for whichever test imports it first, so that share of a test's statements, and of the
    statements "only it executes", depends on the order the tests run in.
  - *For the owner.* The merge. After it, the main checkout has to be at `origin/main`
    before the coordinator copies the data files into its `docs/testing/evidence/data/`.

### Stage 3a — core test map

- **Pull request:** [ASDSE/SupraSimFit#68](https://github.com/ASDSE/SupraSimFit/pull/68).
- **Decisions:** the coordinator, during the stage, set the depth of the check of the
  subagents' rows: every removal and merge of a fit-engine test and every row of the sign-off
  list checked by hand, at least one in five of the other removals and merges and one in
  twenty of the keeps and rewrites, and every other row of a file where a check overturns
  one. The map adds a fifth verdict, `defer`, for tests whose subject is interface
  behaviour; a test with an interface part is not removed in the core stage. A tolerance
  stricter than the catalogue's is no reason to rewrite a test.
- **Artefacts:** `docs/testing/plan.md`, part 1. Two data files, git-ignored like the other
  evidence data: `docs/testing/evidence/data/core_test_map.csv` (one row per test function:
  evidence, properties, oracle, verdict and reasons) and `core_property_map.csv` (per
  property, the tests that verify it). The coordinator copies them into the main checkout
  after the merge. A note at the top of `tests/CLAUDE.md` points to the plan.
- **Measurements:** no suite run (documents only). The base is `main` at `cb68cdd8`, whose
  `tests/` and `core/` equal those of the evidence base `f4658958`. 64 files, 963 test
  functions, 1 414 cases, 1 451 s. Verdicts: keep 470, rewrite 83, merge 167, remove 143,
  defer 100; after the plan about 691 test functions, and the removals save 126 s. 431 rows
  were checked by hand, 25 verdicts changed. The contradictions were established by runs at
  `cb68cdd8`, with the commands in `plan.md`. The documentation tests were run on the branch:
  the same three failures as the base, and `plan.md` passes the scan of retired terms.
- **Open questions for the owner** (`plan.md`, *What the owner decides*): the sign-off list
  (187 tests that guard a claim and are not kept as they are); the `defer` verdict; the
  documentation and thread-cap tests; which contradictions become issues (the writers lose
  replicate names, a multi-sheet workbook names replicates by position, a `.xls` file is
  refused with raw library text, two [I] details of SG-9); the catalogue gaps.
- **Coordinator's verdict** (at `4c1d636d`): the map is ready to merge as a plan; its removals
  are proposals that Stage 4 has to prove one by one.
  - *Verified.* The pull request changes `plan.md`, this file and the four-line note in
    `tests/CLAUDE.md`, and nothing else; no git-ignored file. The map is complete: the 64
    core-track files hold 963 test functions and the per-test table has exactly those 963
    rows; its counts by verdict, its 1 414 cases and its 1 450.9 s equal the summary of
    `plan.md`. The five contradictions between code and catalogue were run again and give
    the recorded outputs.
  - *Sampled by the coordinator.* Nine verdicts drawn at random (seven removals, two merges)
    were read against the tests. Seven hold as written. Two need care in Stage 4:
    `test_pipeline_e2e.py::TestDBAEndToEnd::test_clean_round_trip` goes through `fit_assay`
    and is removed in favour of a test of `Projection` alone, so the break that proves the
    removal has to sit in the pipeline layer; and
    `test_sensitivity.py::test_ka_dye_alone_shifts_ka` is the only test found that states an
    uncertainty on a binding-constant input and reads the spread of the samples, while the
    test named in its place states one on the titrant only.
  - *Not verified.* The other 954 verdicts. The stage checked 431 rows by hand; the
    coordinator's sample is nine.
  - *What follows for Stage 4.* A removal whose named test does not fail under a break
    placed where the removed test exercised the code is not made: the test stays, or is
    merged or rewritten.
  - *For the owner.* The six decisions listed in `plan.md` under *What the owner decides*.
