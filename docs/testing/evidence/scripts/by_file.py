"""One row per test file, joined from the per-test tables of ``evidence.md``.

Usage: uv run python docs/testing/evidence/scripts/by_file.py

Reads ``durations.csv``, ``coverage_by_test.csv`` and ``history.csv`` from the evidence data folder (``evidence_data.DATA``);
writes ``by_test_file.csv`` there.
"""

import collections
import csv

from evidence_data import path as data_path
from evidence_data import read_csv

AREAS = ('core', 'gui')


durations = read_csv('durations.csv')
coverage = {r['nodeid']: r for r in read_csv('coverage_by_test.csv')}
history = {r['file']: r for r in read_csv('history.csv')}

rows = collections.OrderedDict()
for r in durations:
    f = rows.setdefault(r['file'], collections.Counter())
    c = coverage[r['nodeid']]
    f['tests'] += 1
    f['seconds'] += float(r['total_s'])
    f['failed'] += r['outcome'] in ('failure', 'error')
    f['skipped'] += r['outcome'] == 'skipped'
    f['tests_with_unique_lines'] += sum(int(c[f'{a}_unique']) for a in AREAS) > 0
    for a in AREAS:
        f[f'unique_{a}_lines'] += int(c[f'{a}_unique'])

columns = ['tests', 'seconds', 'failed', 'skipped', 'tests_with_unique_lines', *(f'unique_{a}_lines' for a in AREAS)]
with open(data_path('by_test_file.csv'), 'w', newline='', encoding='utf-8') as out:
    w = csv.writer(out, lineterminator='\n')
    w.writerow(['file', *columns, 'added', 'commits', 'feat', 'fix', 'refactor', 'test', 'other_kinds'])
    for name, f in sorted(rows.items(), key=lambda kv: -kv[1]['seconds']):
        h = history[name]
        rest = sum(int(h[k]) for k in ('docs', 'chore', 'style', 'perf', 'ci', 'build', 'revert', 'other'))
        values = [round(f[k], 2) if k == 'seconds' else f[k] for k in columns]
        w.writerow([name, *values, h['added'], h['commits'], h['feat'], h['fix'], h['refactor'], h['test'], rest])
