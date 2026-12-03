"""Rows survive a restart, belong to the code that produced them, and are computed once.

The store is what makes a long run resumable and a quoted rate traceable. A row
that outlived a change of the fit engine, or a key computed twice, would put
numbers from two different programs in one table — and a half-written line
that made the whole file unreadable would cost a run that was killed everything
it had already finished.
"""

from __future__ import annotations

import ast
import json
import shutil
from pathlib import Path

import pytest

from validation import store
from validation.__main__ import _compare
from validation.checks import CHECKS
from validation.run import pending_jobs

ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture
def results(tmp_path, monkeypatch):
    """A results directory of this test's own."""
    monkeypatch.setattr(store, 'RESULTS_DIR', tmp_path)
    return tmp_path


def test_rows_come_back_as_they_went_in(results):
    """A run that is killed keeps what it finished, so reading has to give it back unchanged."""
    rows = [{'case': 'A', 'seed': seed, 'code': 'abc', 'cov': {'Ka': seed % 2 == 0}} for seed in range(3)]
    store.append('demo', rows)
    store.append('demo', [{'case': 'B', 'seed': 0, 'code': 'abc', 'cov': {'Ka': True}}])
    loaded = store.load('demo', 'abc')
    assert set(loaded) == {('A', 0), ('A', 1), ('A', 2), ('B', 0)}
    assert loaded[('A', 1)]['cov'] == {'Ka': False}


def test_a_row_of_another_code_is_not_read_but_is_not_lost(results):
    """A row from an earlier engine would silently mix two programs' numbers in one rate."""
    store.append('demo', [{'case': 'A', 'seed': 0, 'code': 'old', 'cov': {'Ka': False}}])
    store.append('demo', [{'case': 'A', 'seed': 1, 'code': 'new', 'cov': {'Ka': True}}])
    assert set(store.load('demo', 'new')) == {('A', 1)}
    assert set(store.load('demo', 'old')) == {('A', 0)}
    assert len(store.path('demo').read_text().splitlines()) == 2


def test_pruning_drops_only_the_rows_of_another_code(results):
    """Pruning is how the file stops growing, and it must not take the live rows with it."""
    store.append('demo', [{'case': 'A', 'seed': s, 'code': 'old'} for s in range(3)])
    store.append('demo', [{'case': 'A', 'seed': 3, 'code': 'new'}])
    assert store.prune('demo', 'new') == 3
    assert [json.loads(line)['seed'] for line in store.path('demo').read_text().splitlines()] == [3]


def test_a_resumed_run_computes_only_the_missing_rows(results):
    """Seeds run in order so an extension re-uses everything; recomputing would waste a run and the rows."""
    check = CHECKS['conditional-coverage']
    cases = [case.id for case in check.cases[:2]]
    store.append('demo', [{'case': cases[0], 'seed': seed, 'code': 'abc'} for seed in range(4)])
    done = set(store.load('demo', 'abc'))
    jobs = pending_jobs(check, cases, 4, done, 'abc')
    assert [(job[1], job[2]) for job in jobs] == [(cases[1], seed) for seed in range(4)]
    assert pending_jobs(check, cases, 6, done, 'abc')[:2] == [
        (check.name, cases[0], 4, 'abc'),
        (check.name, cases[0], 5, 'abc'),
    ]


def test_a_half_written_line_costs_its_own_row_and_no_other(results):
    """A kill between two rows is how a long run ends; every row it finished has to survive it."""
    store.append('demo', [{'case': 'A', 'seed': seed, 'code': 'abc'} for seed in range(3)])
    file = store.path('demo')
    lines = file.read_text().splitlines()
    file.write_text('\n'.join(lines[:-1] + [lines[-1][:20]]) + '\n')
    assert set(store.load('demo', 'abc')) == {('A', 0), ('A', 1)}


def test_pruning_repairs_a_damaged_file(results):
    """Pruning is the only repair there is, so it cannot be the thing that trips over the damage."""
    store.append('demo', [{'case': 'A', 'seed': seed, 'code': 'abc'} for seed in range(3)])
    file = store.path('demo')
    lines = file.read_text().splitlines()
    file.write_text('\n'.join(lines[:-1] + [lines[-1][:20]]) + '\n')
    assert store.prune('demo', 'abc') == 1
    assert [json.loads(line)['seed'] for line in file.read_text().splitlines()] == [0, 1]
    assert set(store.load('demo', 'abc')) == {('A', 0), ('A', 1)}


@pytest.fixture
def code_copy(tmp_path):
    """A copy of the modules the hash covers, to edit without touching the repository."""
    for root in store.CODE_ROOTS:
        if (ROOT / root).is_dir():
            shutil.copytree(ROOT / root, tmp_path / root)
        else:
            (tmp_path / root).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / root, tmp_path / root)
    return tmp_path


def test_rewording_a_docstring_keeps_the_rows(code_copy):
    """Rows cost hours; a documentation pass must not throw them away."""
    before = store.code_hash(code_copy)
    target = code_copy / 'core' / 'pipeline' / 'varpro.py'
    text = target.read_text(encoding='utf-8')
    head, _, rest = text.partition('"""')
    body, _, tail = rest.partition('"""')
    target.write_text(f'{head}"""{body} One more sentence about what this does."""{tail}', encoding='utf-8')
    assert store.code_hash(code_copy) == before


def test_changing_what_the_code_does_retires_the_rows(code_copy):
    """A row describes the program that produced it; a changed engine makes it a different claim."""
    before = store.code_hash(code_copy)
    target = code_copy / 'core' / 'pipeline' / 'varpro.py'
    text = target.read_text(encoding='utf-8')
    assert 'LEVEL = ' in text
    target.write_text(text.replace('LEVEL = ', 'LEVEL = 0.5 * ', 1), encoding='utf-8')
    assert store.code_hash(code_copy) != before


def test_the_hash_covers_every_package_a_fit_goes_through(code_copy):
    """A root left out would let a change there pass unnoticed and keep rows it invalidates."""
    before = store.code_hash(code_copy)  # each edit below is undone before the next
    for package in store.CODE_ROOTS:
        root = code_copy / package
        files = sorted(root.rglob('*.py')) if root.is_dir() else [root]
        assert files, f'{package} holds no modules'
        text = files[0].read_text(encoding='utf-8')
        files[0].write_text(text + '\nUNREACHED = 1\n', encoding='utf-8')
        assert store.code_hash(code_copy) != before, f'a change in {package} does not reach the hash'
        files[0].write_text(text, encoding='utf-8')


def test_a_change_in_how_a_row_is_generated_or_scored_retires_the_rows(code_copy):
    """The generator and the scoring decide what a row holds as much as the engine does.

    A dataset drawn differently, or an interval scored against another
    acceptance rule, is a row of another question under the same key.
    """
    before = store.code_hash(code_copy)  # each edit below is undone before the next
    for module in ('generate.py', 'score.py', 'reference.py', 'scenarios.py'):
        target = code_copy / 'validation' / module
        text = target.read_text(encoding='utf-8')
        target.write_text(text + '\nUNREACHED = 1\n', encoding='utf-8')
        assert store.code_hash(code_copy) != before, f'a change in validation/{module} does not reach the hash'
        target.write_text(text, encoding='utf-8')


def test_the_whole_engine_package_is_hashed_and_not_only_the_fit_path():
    """A unit table or a helper outside the fit packages still decides the numbers a fit gives."""
    assert 'core' in store.CODE_ROOTS


@pytest.mark.parametrize('library', ['numpy', 'scipy'])
def test_another_numpy_or_scipy_retires_the_rows(library, monkeypatch):
    """A library release may change a random stream or a solver, and so every dataset and fit under one key."""
    module = __import__(library)
    before = store.code_hash()
    monkeypatch.setattr(module, '__version__', module.__version__ + '.other')
    assert store.code_hash() != before


def _validation_imports(file: Path) -> set[str]:
    """The ``validation`` modules *file* imports, by file name."""
    tree = ast.parse(file.read_text(encoding='utf-8'))
    found = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module == 'validation':
            found |= {f'{alias.name}.py' for alias in node.names}
        elif isinstance(node, ast.ImportFrom) and (node.module or '').startswith('validation.'):
            found.add(node.module.split('.')[1] + '.py')
    return found


def test_every_module_a_row_is_computed_in_is_hashed_with_everything_it_imports():
    """A row function outside the hash could change what a row holds and keep the rows it invalidates.

    The modules that only read rows — the registry of metrics, the criteria,
    the tables, the runner and the command line — stay outside, so that
    rewording a claim or re-rendering a table costs no stored row.
    """
    hashed = {Path(root).name for root in store.CODE_ROOTS if root.startswith('validation/')}
    for name, check in CHECKS.items():
        if check.row is None:
            continue
        module = check.row.__module__
        assert module.startswith('validation.'), f'{name} computes its rows outside the package'
        assert module.split('.')[1] + '.py' in hashed, f'{name} computes its rows in {module}, outside the hash'
    for module in hashed:
        missing = _validation_imports(ROOT / 'validation' / module) - hashed
        assert not missing, f'validation/{module} imports {sorted(missing)}, which the hash does not cover'
    assert not hashed & {'checks.py', 'criteria.py', 'tables.py', 'run.py', '__main__.py', 'store.py'}


def test_two_runs_of_the_same_code_differ_in_nothing(results):
    """The guard's pass is zero differing rows; a comparison that flagged equal rows would never show one."""
    for code in ('old', 'new'):
        store.append(
            'demo',
            [{'case': 'A', 'seed': seed, 'code': code, 'cov': {'Ka': True}, 'width': 0.1 + seed} for seed in range(3)],
        )
    compared, found = store.differences('demo', 'old', 'new')
    assert compared == 3
    assert found == []


def test_a_field_that_moved_is_named_with_its_case_and_seed(results):
    """The guard has to say which fit moved; a bare count leaves nothing to look at."""
    store.append('demo', [{'case': 'A', 'seed': 0, 'code': 'old', 'cov': {'Ka': True}, 'width': 0.25}])
    store.append('demo', [{'case': 'A', 'seed': 0, 'code': 'new', 'cov': {'Ka': True}, 'width': 0.25000000000001}])
    compared, found = store.differences('demo', 'old', 'new')
    assert compared == 1
    assert found == [('A', 0, 'width')]
    store.append('demo', [{'case': 'B', 'seed': 0, 'code': 'old', 'cov': {'Ka': True}, 'width': 0.25}])
    store.append('demo', [{'case': 'B', 'seed': 0, 'code': 'new', 'cov': {'Ka': False}, 'width': 0.25}])
    assert store.differences('demo', 'old', 'new')[1] == [('A', 0, 'width'), ('B', 0, 'cov')]


def test_a_field_one_run_writes_and_the_other_does_not_is_a_difference(results):
    """A row that started carrying another number is a row the two runs do not agree on."""
    store.append('demo', [{'case': 'A', 'seed': 0, 'code': 'old', 'cov': {'Ka': True}}])
    store.append('demo', [{'case': 'A', 'seed': 0, 'code': 'new', 'cov': {'Ka': True}, 'err': {'Ka': 0.0}}])
    assert store.differences('demo', 'old', 'new')[1] == [('A', 0, 'err')]


def test_the_code_and_the_wall_times_are_not_compared(results):
    """Two runs of one program take different times and carry different hashes by construction."""
    store.append('demo', [{'case': 'A', 'seed': 0, 'code': 'old', 't_fit': 0.4, 't_total': 0.5, 'cov': {'Ka': True}}])
    store.append('demo', [{'case': 'A', 'seed': 0, 'code': 'new', 't_fit': 2.9, 't_total': 3.1, 'cov': {'Ka': True}}])
    assert store.differences('demo', 'old', 'new')[1] == []
    assert store.differences('demo', 'old', 'new', ignore=('code',))[1] == [('A', 0, 't_fit'), ('A', 0, 't_total')]


def test_a_quantity_neither_run_could_produce_is_not_a_difference(results):
    """A fit that gives no width writes NaN in both runs, and two NaN are the same answer."""
    for code in ('old', 'new'):
        store.append('demo', [{'case': 'A', 'seed': 0, 'code': code, 'width': float('nan')}])
    assert store.differences('demo', 'old', 'new')[1] == []


def test_a_key_only_one_run_holds_is_not_compared(results):
    """A seed the second run never reached says nothing about whether the numbers moved."""
    store.append('demo', [{'case': 'A', 'seed': seed, 'code': 'old', 'cov': {'Ka': True}} for seed in range(3)])
    store.append('demo', [{'case': 'A', 'seed': 0, 'code': 'new', 'cov': {'Ka': True}}])
    compared, found = store.differences('demo', 'old', 'new')
    assert (compared, found) == (1, [])
    assert store.differences('demo', 'old', 'missing') == (0, [])


def test_a_field_named_as_ignored_does_not_decide_the_exit_status(results, capsys):
    """A field only the newer code writes differs on every key; the gate has to be readable past it."""
    store.append('demo', [{'case': 'A', 'seed': 0, 'code': 'old', 'width': 0.25}])
    store.append('demo', [{'case': 'A', 'seed': 0, 'code': 'new', 'width': 0.25, 'noise_basis': 'single_titration'}])
    assert _compare('old', 'new', ['demo'], []) == 1
    assert _compare('old', 'new', ['demo'], ['noise_basis']) == 0
    store.append('demo', [{'case': 'B', 'seed': 0, 'code': 'old', 'width': 0.25}])
    store.append('demo', [{'case': 'B', 'seed': 0, 'code': 'new', 'width': 0.26, 'noise_basis': 'single_titration'}])
    capsys.readouterr()
    assert _compare('old', 'new', ['demo'], ['noise_basis']) == 1
    assert 'first difference: B seed 0 field width' in capsys.readouterr().out
