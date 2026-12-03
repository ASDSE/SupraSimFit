"""The Help window: one non-modal window per main window, opened at its section by every help control."""

from __future__ import annotations

import pytest

pytest.importorskip('PyQt6')


@pytest.fixture
def help_off_screen(monkeypatch):
    """Help windows created during the test lay out and count as shown, but never appear on screen."""
    from PyQt6.QtCore import Qt

    from gui.dialogs.help_window import HelpWindow

    create = HelpWindow.__init__

    def create_off_screen(self, *args, **kwargs):
        create(self, *args, **kwargs)
        self.setAttribute(Qt.WidgetAttribute.WA_DontShowOnScreen, True)

    monkeypatch.setattr(HelpWindow, '__init__', create_off_screen)
    return HelpWindow


@pytest.fixture
def window(qapp, monkeypatch):
    from PyQt6.QtCore import Qt

    from gui.main_window import FittingMainWindow

    monkeypatch.setattr(FittingMainWindow, '_run_update_check', lambda self, silent: None)
    w = FittingMainWindow()
    w.setAttribute(Qt.WidgetAttribute.WA_DontShowOnScreen, True)
    w.show()
    qapp.processEvents()
    yield w
    w.close()


def test_toolbar_help_opens_one_non_modal_window_at_the_section_of_each_view(qapp, window, help_off_screen):
    """Every view has a section of its own, so Help never shows the one a previous view left open."""
    from PyQt6.QtCore import Qt

    from gui.fitting_session import VIEWS

    for view in VIEWS:
        window.show_view(view)
        window._toolbar.help.click()
        qapp.processEvents()
        (help_window,) = window.findChildren(help_off_screen)
        assert help_window.isVisible() and help_window.windowModality() is Qt.WindowModality.NonModal
        assert help_window.current_section() == view, view
        assert help_window._title.text() == view and help_window._items[view].isChecked()


def test_the_help_menu_raises_the_same_window_at_the_view_on_screen(qapp, window, help_off_screen):
    (help_menu,) = [action.menu() for action in window.menuBar().actions() if action.text() == '&Help']
    (command,) = [action for action in help_menu.actions() if action.text() == 'SupraSimFit help']

    window.show_view('Measurements')
    command.trigger()
    window.show_view('Sensitivity')
    command.trigger()
    qapp.processEvents()

    (help_window,) = window.findChildren(help_off_screen)
    assert help_window.current_section() == 'Sensitivity'


def test_every_link_to_the_help_raises_the_one_window_at_its_section(qapp, window, help_off_screen):
    """*About this model*, *About input uncertainty* and *Reading this plot →*."""
    session = window.active_session()
    window.show_view('Measurements')
    window._toolbar.help.click()
    (first,) = window.findChildren(help_off_screen)

    links = {
        'Binding model': session._binding.help_link,
        'Input uncertainty': session._uncertainty.help_link,
        'Ka confidence': session._confidence.guide_link,
    }
    for section, link in links.items():
        link.click()
        qapp.processEvents()
        assert window.findChildren(help_off_screen) == [first], section
        assert first.current_section() == section


def test_the_binding_model_section_follows_the_model_chosen(qapp, window, help_off_screen):
    """It names the model of the session on screen, and changes when that model or the session does."""
    from core.assays.registry import AssayType
    from gui.assay_descriptions import ASSAY_DESCRIPTIONS

    def heading(assay_type: AssayType) -> str:
        return ASSAY_DESCRIPTIONS[assay_type.name][1].split('</p>')[0]

    model = window.active_session().model
    model.binding.set_assay(AssayType.IDA)
    model.binding_edited()
    window.show_view('Binding model')
    window._toolbar.help.click()
    qapp.processEvents()
    (help_window,) = window.findChildren(help_off_screen)
    assert heading(AssayType.IDA) in help_window._text.text()

    model.binding.set_assay(AssayType.GDA)
    model.binding_edited()
    qapp.processEvents()
    assert heading(AssayType.GDA) in help_window._text.text()
    assert heading(AssayType.IDA) not in help_window._text.text()

    window._act_new.trigger()  # a new session opens on its own model
    qapp.processEvents()
    opened = window.active_session().model.binding.assay_type
    assert heading(opened) in help_window._text.text()
