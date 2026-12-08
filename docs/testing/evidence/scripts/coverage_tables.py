"""Per-test line coverage of core/ and gui/ from the combined coverage data of the
evidence run.

Usage: uv run python docs/testing/evidence/scripts/coverage_tables.py DATAFILE

DATAFILE is the combined coverage data of the run; the tests are those of ``durations.csv``.

A context of the main process is ``<node id>|setup``, ``|run`` or ``|teardown``
(pytest-cov's ``--cov-context=test``); one of a worker process is the bare node id
(``attribution.py``). All phases of a test count as that test executing the line. The empty
context is execution outside any test: import of a module during collection.

Writes into the evidence data folder (``evidence_data.DATA``):

- ``coverage_by_file.csv`` — per source file: statements, statements executed by at least
  one test, executed only outside tests, executed by no one, executed by exactly one test;
- ``coverage_by_test.csv`` — per test: statements of core/ and gui/ it executes,
  and those only it executes;
- ``unique_lines.csv`` — every statement exactly one test executes, with that test;
- ``unexecuted_lines.csv`` — every statement no test executes, and whether it ran at import;
- ``line_tests.npz`` (git-ignored, not committed) — the whole matrix: ``tests`` (node ids),
  ``lines`` (``file:line``) and ``bits``, a ``numpy.packbits`` of the boolean tests × lines
  matrix (axis 1).
"""

import collections
import csv
import os
import sys

import coverage
import numpy as np
from evidence_data import path as data_path
from evidence_data import read_csv

PHASES = ('|setup', '|run', '|teardown')
AREAS = ('core/', 'gui/')


def node_of(context):
    for phase in PHASES:
        if context.endswith(phase):
            return context[: -len(phase)]
    return context


data_file = sys.argv[1]
root = os.getcwd() + os.sep
tests = [r['nodeid'] for r in read_csv('durations.csv')]
index = {t: i for i, t in enumerate(tests)}

cov = coverage.Coverage(data_file=data_file, config_file=False)
cov.load()
data = cov.get_data()

lines, rows = [], []  # rows[k] = set of test indexes executing lines[k]
by_file = []
unknown = collections.Counter()
import_only, never = [], []
for path in sorted(data.measured_files()):
    rel = path[len(root) :] if path.startswith(root) else path
    if not rel.startswith(AREAS):
        continue
    statements = sorted(cov.analysis2(path)[1])
    contexts = data.contexts_by_lineno(path)
    counts = collections.Counter()
    for ln in statements:
        ctx = contexts.get(ln, [])
        who = set()
        at_import = False
        for c in ctx:
            if c == '':
                at_import = True
                continue
            node = node_of(c)
            if node in index:
                who.add(index[node])
            else:
                unknown[node] += 1
        lines.append(f'{rel}:{ln}')
        rows.append(who)
        if who:
            counts['by_tests'] += 1
            if len(who) == 1:
                counts['by_one_test'] += 1
        elif at_import:
            counts['import_only'] += 1
            import_only.append((rel, ln))
        else:
            counts['never'] += 1
            never.append((rel, ln))
    by_file.append(
        [rel, len(statements), counts['by_tests'], counts['import_only'], counts['never'], counts['by_one_test']]
    )

if unknown:
    print(f'{len(unknown)} contexts name no test of the run, e.g. {list(unknown)[:3]}', file=sys.stderr)

with open(data_path('coverage_by_file.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\n')
    w.writerow(
        [
            'file',
            'statements',
            'executed_by_tests',
            'executed_only_at_import',
            'executed_by_no_one',
            'executed_by_one_test',
        ]
    )
    w.writerows(by_file)

per_test = collections.Counter()
per_test_unique = collections.Counter()
area = [ln.split('/', 1)[0] for ln in lines]
for k, who in enumerate(rows):
    for i in who:
        per_test[(i, area[k])] += 1
        if len(who) == 1:
            per_test_unique[(i, area[k])] += 1
with open(data_path('coverage_by_test.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\n')
    w.writerow(['nodeid', 'core_lines', 'gui_lines', 'core_unique', 'gui_unique'])
    for i, t in enumerate(tests):
        w.writerow(
            [t, per_test[(i, 'core')], per_test[(i, 'gui')], per_test_unique[(i, 'core')], per_test_unique[(i, 'gui')]]
        )

with open(data_path('unique_lines.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\n')
    w.writerow(['file', 'line', 'nodeid'])
    for k, who in enumerate(rows):
        if len(who) == 1:
            rel, ln = lines[k].rsplit(':', 1)
            w.writerow([rel, ln, tests[next(iter(who))]])

with open(data_path('unexecuted_lines.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\n')
    w.writerow(['file', 'line', 'executed_at_import'])
    w.writerows([(r, ln, 0) for r, ln in never] + [(r, ln, 1) for r, ln in import_only])

matrix = np.zeros((len(tests), len(lines)), dtype=bool)
for k, who in enumerate(rows):
    matrix[list(who), k] = True
np.savez_compressed(
    data_path('line_tests.npz'),
    tests=np.array(tests),
    lines=np.array(lines),
    bits=np.packbits(matrix, axis=1),
    n_lines=len(lines),
)
print(f'{len(tests)} tests, {len(lines)} statements, {sum(1 for r in rows if r)} executed by a test')
