# Test-suite pass: brief

What the owner (Ahmad) requires of the test-suite pass. Every stage reads this file. The
stages and their state are in `STATUS.md`.

## Purpose

The tests protect what SupraSimFit must guarantee: correct science, intact data, and
contracts that fail loudly. The pass leaves a leaner suite in which every test names what
it protects. The outcome to avoid is a silent math or unit error, or the loss of a test
that guards against one. Covering every line is no goal: a test earns its place by what it
verifies.

The whole suite is in scope, the GUI tests included. The core track runs first, the GUI
track after it.

## What the paper claims

A paper on SupraSimFit is in preparation. It covers the IDA, GDA and DBA assays; DBA covers
the 1:1 direct-binding assay in both directions and both stepwise models (1:2 and 2:1). All
eight claims are protected; some are still being worked out.

SupraSimFit:

1. finds the best fit where the objective has several or broad minima;
2. reports a 95 % interval that holds the true Ka as often as it says;
3. models the signal noise along the titration;
4. carries the uncertainty of the entered concentrations into the interval;
5. treats the error of the titrant additions correctly for sequential additions and for
   independently prepared samples;
6. corrects for dilution by the titrant;
7. states a total uncertainty budget;
8. supports planning an experiment by forward simulation.

The paper draft is not an input to any stage. The code and the documentation say **what
the software offers** — its models, outputs and options. The **right answer** for each of
them comes from the chemistry and the statistics: mass balance, the equilibrium equations,
limiting cases, the stated level of an interval or a test.

The catalogue stage marks which properties support which claim, and the owner signs that
mapping off.

## Tolerances with scientific meaning

These are scientific decisions. No stage loosens them.

1. The 95 % level of every interval, and the 5 % level of the misfit and conflict tests.
2. The 0.5 % level of the one-step test for a second binding constant.
3. Bit-for-bit equality on the path with no stated uncertainty, no titrant stock and
   constant noise.
4. A results file read back agrees with its own record to 1e-6.
5. Interval edges agree with the independent profile to 1e-4 of a decade of Ka.

Every other tolerance is a convenience: a stage may propose a different value, and its PR
lists each change. The accuracy of a recovered Ka on noise-free data is proposed by the
core catalogue stage and signed off by the owner.

## Runtime

There is no time budget. Runtime is minimised, never capped: a test takes the time that
what it protects justifies, and no more. The mapping stage justifies the runtime of the
slowest tests the evidence stage measures. Which tests run on a pull request and which
run nightly is proposed from those measurements.

## GUI wording

1. **Wording with scientific meaning is a requirement.** Units and parameter labels; *not
   limited below / above* for an estimate on a bound; the names of the two readings
   (*Input-aware*, *Inputs as entered*); no message names a single input as the cause of a
   conflict.
2. **Wording fixed by the approved design is a requirement, checked against the design.**
   Command labels and view names are those of `docs/design/DESIGN.md`; a test reads them
   from that source.
3. **All other phrasing is free.** For a warning or a tooltip the requirement is that a
   message appears, names the inputs involved and shows no raw error text.

## What stays unchanged

For every pull request of the pass:

1. `core/` and `validation/` — no change.
2. What the app does — nothing a user sees and nothing a fit returns. The pass touches
   `tests/`, `docs/testing/`, CI workflows and the test settings in `pyproject.toml`.
3. Runtime dependencies, including the numpy and scipy versions in `uv.lock`. Development
   dependencies may be added.
4. The five tolerances above.
5. `CLAUDE.md`, `gui/CLAUDE.md` and `tests/CLAUDE.md`, until the guidelines stage. The
   core mapping stage adds one note at the top of `tests/CLAUDE.md` pointing to its plan.
6. `build_and_release.yml`, `graph.yml` and `graphify-out/`.

**`gui/` source** may change where logic can only be tested well once it is moved out of a
widget. The stage proposes that specific change, the owner approves it, and the screen
output stays identical.

**A defect found on the way** — in `core/` or in `gui/` — is reported to the owner at
once and gets an issue. No test asserts the faulty behaviour: the migration PR carries a
test of the correct behaviour, marked as a known failure that links the issue. The fix is
a pull request of its own, merged before the next stage starts.

**`Readme.md` is not guarded by tests.** Its wording is not a requirement of the suite.

All other work on the repository is on hold while the pass runs. `main` moves by the
pull requests of the pass and the knowledge-graph commits that follow each merge.

## Decisions the owner keeps

- Approval of each property catalogue and of each plan.
- Any change to a tolerance.
- Removal of a test that guards a claim of the paper.
- Each change to `gui/` source.
- The merge of every pull request.
