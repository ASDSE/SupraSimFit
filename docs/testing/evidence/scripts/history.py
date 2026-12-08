"""Git history of every test file: when it was added, how often it changed, and the kind
of commit each change came with.

Usage: uv run python docs/testing/evidence/scripts/history.py [REVISION]

REVISION (default ``HEAD``) is the commit whose test files are listed and whose history is read.
Writes ``history.csv`` (one row per file) and ``history_commits.csv`` (one row per file and
commit) into the evidence data folder (``evidence_data.DATA``).

The kind is the Conventional Commits type of the subject line (``feat``, ``fix``, ...;
``type(scope)!:`` counts as ``type``); a subject with no such prefix counts as ``other``.
History follows renames (``git log --follow``) and leaves merge commits out (git's default
for a path-limited log).
"""

import collections
import csv
import re
import subprocess
import sys

from evidence_data import path as data_path

KINDS = ['feat', 'fix', 'refactor', 'test', 'docs', 'chore', 'style', 'perf', 'ci', 'build', 'revert', 'other']
TYPE = re.compile(r'^([a-z]+)(\([^)]*\))?!?:')


def git(*args):
    return subprocess.run(['git', *args], check=True, capture_output=True, text=True).stdout


head = git('rev-parse', sys.argv[1] if len(sys.argv) > 1 else 'HEAD').strip()
files = sorted(f for f in git('ls-tree', '-r', '--name-only', head, 'tests').split() if f.endswith('.py'))
out = csv.writer(open(data_path('history.csv'), 'w', newline='', encoding='utf-8'), lineterminator='\n')
out.writerow(['file', 'added', 'added_commit', 'added_kind', 'last_changed', 'commits', *KINDS])
per_commit = csv.writer(open(data_path('history_commits.csv'), 'w', newline='', encoding='utf-8'), lineterminator='\n')
per_commit.writerow(['file', 'commit', 'date', 'kind', 'subject'])
for f in files:
    log = git('log', '--follow', '--format=%H%x09%as%x09%s', head, '--', f).splitlines()
    rows = [line.split('\t', 2) for line in log]
    kinds = collections.Counter()
    for sha, date, subject in rows:
        m = TYPE.match(subject)
        kind = m.group(1) if m and m.group(1) in KINDS else 'other'
        kinds[kind] += 1
        per_commit.writerow([f, sha[:8], date, kind, subject])
    first, last = rows[-1], rows[0]
    m = TYPE.match(first[2])
    added_kind = m.group(1) if m and m.group(1) in KINDS else 'other'
    out.writerow([f, first[1], first[0][:8], added_kind, last[1], len(rows), *(kinds[k] for k in KINDS)])
