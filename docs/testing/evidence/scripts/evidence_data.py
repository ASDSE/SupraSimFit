"""Where the evidence data of ``docs/testing/evidence.md`` live, and how each file is made.

The data are git-ignored: ``docs/testing/evidence/data/`` is copied from the main checkout
into each new worktree through ``.worktreeinclude``. A script that needs a file that is not
there stops and names the command that regenerates it.
"""

import csv
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'data'

_COVERAGE = (
    'the coverage run of evidence.md §9 ("Coverage", about 48 min serial), then '
    'uv run python docs/testing/evidence/scripts/coverage_tables.py <coverage data file>'
)

#: The command that regenerates each data file.
REGENERATE = {
    'durations.csv': (
        'the serial run of evidence.md §9 ("Durations", about 35 min), then '
        'python docs/testing/evidence/scripts/durations.py run.xml run.log'
    ),
    'coverage_by_file.csv': _COVERAGE,
    'coverage_by_test.csv': _COVERAGE,
    'unique_lines.csv': _COVERAGE,
    'unexecuted_lines.csv': _COVERAGE,
    'line_tests.npz': _COVERAGE,
    'history.csv': 'uv run python docs/testing/evidence/scripts/history.py f4658958 (a few seconds)',
    'history_commits.csv': 'uv run python docs/testing/evidence/scripts/history.py f4658958 (a few seconds)',
    'by_test_file.csv': 'uv run python docs/testing/evidence/scripts/by_file.py (under a second)',
}


def path(name: str) -> Path:
    """The path of data file *name*; the data folder is created if missing."""
    DATA.mkdir(exist_ok=True)
    return DATA / name


def read_csv(name: str) -> list[dict]:
    """The rows of data file *name*, or exit naming the command that regenerates it."""
    file = DATA / name
    if not file.exists():
        sys.exit(f'{file} is missing. Regenerate it with {REGENERATE[name]}.')
    with open(file, encoding='utf-8') as f:
        return list(csv.DictReader(f))
