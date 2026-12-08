"""A pytest plugin that lets coverage attribute to the running test the lines it would
otherwise attribute to no test. Loaded only by the coverage run of ``evidence.md``
(``-p docs.testing.evidence.scripts.attribution``); it changes no test and no source.

Two kinds of execution escape pytest-cov's per-test contexts:

- **Worker processes.** The sensitivity analysis fans out over a spawned process pool.
  Coverage measures those processes through ``patch = subprocess``, which hands each child
  the parent's settings in ``COVERAGE_PROCESS_CONFIG``. Before each test this plugin
  rewrites that variable with the running test's node id as the static context, so a child
  records its lines under the test that started it.
- **QThreads.** Qt starts their threads outside ``threading``, so coverage's tracer is
  never installed in them. Once collection has imported every module, this plugin wraps
  the ``run`` of each ``QThread`` subclass so that it first installs the tracer coverage
  hands to new threads (``threading.gettrace()``), as coverage does for ``threading``.
"""

import copy
import functools
import os
import sys
import threading


def pytest_runtest_protocol(item, nextitem):
    import coverage

    cov = coverage.Coverage.current()
    if cov is not None:
        config = copy.copy(cov.config)
        config.context = item.nodeid
        os.environ['COVERAGE_PROCESS_CONFIG'] = config.serialize()


def _subclasses(cls):
    for sub in cls.__subclasses__():
        yield sub
        yield from _subclasses(sub)


def _traced(run):
    @functools.wraps(run)
    def wrapper(self, *args, **kwargs):
        tracer = threading.gettrace()
        if tracer is not None:
            sys.settrace(tracer)
        return run(self, *args, **kwargs)

    wrapper.__evidence_traced__ = True
    return wrapper


def pytest_collection_finish(session):
    try:
        from PyQt6.QtCore import QThread
    except ImportError:
        return
    for cls in _subclasses(QThread):
        run = cls.__dict__.get('run')
        if run is not None and not getattr(run, '__evidence_traced__', False):
            cls.run = _traced(run)
