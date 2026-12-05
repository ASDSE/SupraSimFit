"""Tests for the content-sniffing reader registry.

Covers the dispatch contract introduced when multiple readers share an
extension (the JASCO/EnSight readers both target ``.csv`` alongside the
generic ``CsvReader``):

* registration preserves order
* ``get_reader`` walks candidates and honours each reader's ``can_read``
* readers without ``can_read`` are always-accepting (fallback)
* an empty candidate list (or all sniffers rejecting) raises ``ValueError``
"""

from pathlib import Path

import pandas as pd
import pytest

# Importing the package (not just registry) registers the built-in readers
# (TxtReader, CsvReader, XlsxReader) via core.io.__init__, so this module sees
# the registry the app dispatches through whatever ran before it.
import core.io  # noqa: F401
from core.io.registry import READERS, get_reader, register_reader


@pytest.fixture
def isolated_registry(monkeypatch):
    """Snapshot READERS and restore after the test."""
    snapshot = {ext: list(candidates) for ext, candidates in READERS.items()}
    yield
    READERS.clear()
    READERS.update(snapshot)


class _Accepter:
    extensions = ('.dummy',)

    @classmethod
    def can_read(cls, path: Path) -> bool:
        return True

    def read(self, path: Path) -> pd.DataFrame:
        return pd.DataFrame({'concentration': [0.0], 'signal': [1.0], 'replica': [0]})


class _Rejecter:
    extensions = ('.dummy',)

    @classmethod
    def can_read(cls, path: Path) -> bool:
        return False

    def read(self, path: Path) -> pd.DataFrame:
        raise AssertionError('Rejecter.read should never be called')


class _Fallback:
    """No can_read → always-accepting fallback."""

    extensions = ('.dummy',)

    def read(self, path: Path) -> pd.DataFrame:
        return pd.DataFrame({'concentration': [0.0], 'signal': [2.0], 'replica': [0]})


class TestRegistry:
    def test_unknown_extension_raises(self, tmp_path):
        with pytest.raises(ValueError, match='No reader for'):
            get_reader(tmp_path / 'nope.unknownext')

    def test_first_matching_sniffer_wins(self, tmp_path, isolated_registry):
        register_reader(_Rejecter)
        register_reader(_Accepter)
        register_reader(_Fallback)
        p = tmp_path / 'x.dummy'
        p.touch()
        reader = get_reader(p)
        assert isinstance(reader, _Accepter)

    def test_no_can_read_acts_as_fallback(self, tmp_path, isolated_registry):
        register_reader(_Rejecter)
        register_reader(_Fallback)
        p = tmp_path / 'x.dummy'
        p.touch()
        reader = get_reader(p)
        assert isinstance(reader, _Fallback)

    def test_all_sniffers_reject_raises(self, tmp_path, isolated_registry):
        register_reader(_Rejecter)
        p = tmp_path / 'x.dummy'
        p.touch()
        with pytest.raises(ValueError, match='No registered reader accepted'):
            get_reader(p)

    def test_register_is_idempotent(self, isolated_registry):
        before = len(READERS.get('.dummy', []))
        register_reader(_Accepter)
        register_reader(_Accepter)
        after = len(READERS.get('.dummy', []))
        assert after == before + 1
