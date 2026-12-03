"""GUI integration for the stepwise HG2 / H2G assays.

Confirms every stepwise parameter carries a display label and a description. That the
conditions the binding model states build a valid assay is tested in ``test_binding.py``.
"""

from gui.parameter_descriptions import PARAMETER_DESCRIPTIONS
from gui.plotting.labels import fmt_param


class TestLabelsAndHelp:
    def test_every_stepwise_param_has_label_and_description(self):
        """Each stepwise parameter renders a real HTML label, not the raw-key fallback."""
        for key in ('Ka_HG', 'Ka_HG2', 'Ka_H2G', 'I_G', 'I_H', 'I_HG', 'I_HG2', 'I_H2G'):
            assert fmt_param(key) != key, key
            assert key in PARAMETER_DESCRIPTIONS, key
