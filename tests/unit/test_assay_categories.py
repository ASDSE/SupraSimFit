"""Category / subtype metadata that drives the two-level assay menu.

Guards the GUI contract: a subtype label is unambiguous within its category,
so the subtype menu never shows two entries that read alike.
"""

from collections import Counter

from core.assays.registry import ASSAY_REGISTRY


def test_subtype_labels_unique_within_category():
    # Two assays in one category must not share a subtype label, or the sub
    # dropdown would show indistinguishable entries.
    by_category: dict[str, list[str]] = {}
    for meta in ASSAY_REGISTRY.values():
        by_category.setdefault(meta.category, []).append(meta.subtype_label)
    for category, labels in by_category.items():
        dupes = [lbl for lbl, n in Counter(labels).items() if n > 1]
        assert not dupes, f'duplicate subtype labels in {category!r}: {dupes}'
