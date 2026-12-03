"""The window with Demo IDA fitted keeps the layout rules (DESIGN.md §6, §7) and the rules of every menu (§6).

Demo IDA states input uncertainties, so its fit is the input-aware one, which costs
seconds: this sweep lives here, the slow layer, and checks both sets of rules on one
fitted window. Its fit is drawn at the fitted input shifts, so the titration headers of
Fit results and Plot appearance carry their description beside the legend of eight
replicates, and the fit shows the replicate-display menu; a sensitivity run, stood in for
by a finished one, shows the index chart, the sample histogram, the budget and the
what-if menus.
"""

from __future__ import annotations

import os
import sys

import pytest

pytest.importorskip('PyQt6')


@pytest.fixture(scope='module')
def qapp():
    """The one QApplication of the process, with a preferences store of this test process's own."""
    from PyQt6.QtCore import QCoreApplication, QSettings
    from PyQt6.QtWidgets import QApplication

    app = QApplication.instance() or QApplication(sys.argv)
    QCoreApplication.setOrganizationName('SupraSimFit-Test')
    QCoreApplication.setApplicationName(f'integration-tests-{os.getpid()}')
    QSettings().clear()
    yield app
    QSettings().clear()


def _wait(app, model) -> None:
    import time

    deadline = time.monotonic() + 600
    while model.running():
        assert time.monotonic() < deadline, 'the demo fit did not finish'
        app.processEvents()
        time.sleep(0.01)


def test_the_fitted_demo_gives_every_component_its_room_and_every_menu_fits_its_rows_and_marks_its_choice(
    qapp, monkeypatch
):
    from PyQt6.QtCore import Qt
    from PyQt6.QtWidgets import QMessageBox

    from gui import workers
    from gui.main_window import FittingMainWindow
    from tests.unit.gui import conftest as gui_fixtures
    from tests.unit.gui import layout_rules
    from tests.unit.gui import sensitivity_results as F
    from tests.unit.gui.menus import check_window, settle, sweep

    monkeypatch.setattr(FittingMainWindow, '_run_update_check', lambda self, silent: None)
    monkeypatch.setattr('gui.fitting_session.QMessageBox.question', lambda *a: QMessageBox.StandardButton.Yes)
    monkeypatch.setattr(workers, 'run_sensitivity', F.fake_run(1))
    window = FittingMainWindow()
    window.setAttribute(Qt.WidgetAttribute.WA_DontShowOnScreen)
    window.resize(1440, 900)
    window.show()
    session = window.active_session()
    try:
        session.load_demo_ida()
        _wait(qapp, session.model)
        session.run_sensitivity()
        _wait(qapp, session.model)
        settle(qapp)
        assert session.model.fit_results[-1].input_shifts and session.model.sensitivity_result is not None

        def check(app, shown, where, seen):
            layout_rules.check(app, shown, where, seen)
            check_window(app, shown, where, seen)

        seen = sweep(qapp, window, check=check)

        assert 'Fit results: Replicate display of the titration plot' in seen, sorted(seen)
        assert any(name.startswith('Sensitivity: Source to reduce') for name in seen), sorted(seen)
        assert any(name.startswith('Sensitivity: Uncertainty to reduce it to') for name in seen), sorted(seen)
        assert {where: found for where, found in seen.items() if found} == {}
    finally:
        window.close()
        window.deleteLater()
        gui_fixtures.settle(qapp)
