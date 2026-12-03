"""Tests for :mod:`gui.preferences`: a boolean stored as a string reads back as a boolean.

These tests isolate themselves by giving each test a unique
``QCoreApplication.applicationName`` so their QSettings stores never
collide with each other or with a real user profile.
"""

from __future__ import annotations

import uuid

import pytest

pytest.importorskip('PyQt6')

from PyQt6.QtCore import QCoreApplication, QSettings

# Generic key the tests can hammer without having to track what
# production-side preferences actually exist.
_TEST_KEY = 'test/demo_flag'


@pytest.fixture(autouse=True)
def _isolated_settings():
    """Point QSettings at a throwaway application name for every test."""
    suffix = uuid.uuid4().hex[:8]
    QCoreApplication.setOrganizationName('SupraSimFit-Test')
    QCoreApplication.setApplicationName(f'fitting_app_test_{suffix}')
    QSettings().clear()
    QSettings().sync()
    yield
    QSettings().clear()
    QSettings().sync()


def test_string_backed_values_are_coerced():
    """Some platforms store booleans as strings; the wrapper must coerce."""
    from gui.preferences import get_bool

    s = QSettings()
    s.setValue(_TEST_KEY, 'true')
    s.sync()
    assert get_bool(_TEST_KEY) is True
