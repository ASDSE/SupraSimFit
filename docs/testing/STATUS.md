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

## Checks on a pull request

Every pull request of the pass:

- changes nothing under `core/` or `validation/`, and no runtime dependency;
- keeps to *What stays unchanged* in `brief.md`.

A pull request that changes tests, code or dependencies also shows:

- the full suite passes;
- for the module it touches, measured on its own base and on its head: every mutant killed
  before is still killed, and every line covered before is still covered;
- each new test fails when its property is deliberately broken.

A pull request that changes documents only runs no suite. Every measurement records the
commit it was taken at and the command that produced it.

## Stages

| Stage | Track | Output | Go when |
|---|---|---|---|
| 0 | — | `brief.md`, `STATUS.md` | merged |
| 1 | Core | `properties.md`: what must be true of the science, the data handling and the fail-fast contracts | the owner signs the catalogue off |
| 2 | Both | `evidence.md`: measurements of the whole suite, GUI tests included | the recorded commands reproduce the numbers |
| 3 | Core | `plan.md`: each core test mapped to the catalogue, the target architecture and the CI design for both tracks; a note at the top of `tests/CLAUDE.md` pointing to it | the owner approves the plan |
| 4 | Core | one pull request per module; the first adds the markers and the CI workflow | the checks above hold on each |
| 5 | GUI | `gui-properties.md`: what must be true of the interface, from `docs/design/DESIGN.md`, `gui/CLAUDE.md` and the GUI conventions of `CLAUDE.md` | the owner signs the catalogue off |
| 6 | GUI | `gui-plan.md`: each GUI test mapped to that catalogue | the owner approves the plan |
| 7 | GUI | one pull request per view | the checks above hold on each |
| 8 | Both | `tests/CLAUDE.md` rewritten, `CLAUDE.md` trimmed | the owner approves |

Stage 2 measures and reads no catalogue, so it does not wait for the sign-off of Stage 1.
Stages 4 and 7 measure before and after on their own base, and check their module's test
files against the plan as they stand on that base.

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
