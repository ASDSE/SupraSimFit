"""No user-facing text names a single input as the cause of a conflict."""

from __future__ import annotations

import html
import re
from pathlib import Path

import pytest

from core.assays.registry import AssayType
from gui import binding, uncertainty
from gui import help as gui_help

ROOT = Path(__file__).resolve().parents[2]

#: Phrases that blame one input. ``something is wrong`` and its kin name no input, so they pass.
FORBIDDEN = re.compile(
    r'culprit|\bthe cause\b|\bcaused by the\b|\bwas entered wrong'
    r'|\b(?!(?:some|any|no)thing\b)\w+ is (?:probably )?wrong\b',
    re.IGNORECASE,
)
#: The sentence that states the rule itself.
ALLOWED = 'not which input is wrong'

SOURCES = {
    'help sections': lambda: [gui_help.section_html(s, a) for s in gui_help.SECTIONS for a in AssayType],
    'input uncertainty help': lambda: [uncertainty.HELP_HTML],
    'binding model help': lambda: [binding.help_html(a) for a in AssayType],
    'Readme.md': lambda: [(ROOT / 'Readme.md').read_text(encoding='utf-8')],
    'docs/scientific-summary.md': lambda: [(ROOT / 'docs' / 'scientific-summary.md').read_text(encoding='utf-8')],
}


def _sentences(text: str) -> list[str]:
    plain = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', text)))
    return re.split(r'(?<=[.!?])\s+', plain)


@pytest.mark.parametrize('source', SOURCES)
def test_no_text_names_one_input_as_the_cause_of_a_conflict(source):
    """A conflict is a statement about the inputs together, so no text may blame one of them."""
    offending = {
        sentence
        for text in SOURCES[source]()
        for sentence in _sentences(text)
        if FORBIDDEN.search(sentence) and ALLOWED not in sentence.lower()
    }
    assert not offending, offending
