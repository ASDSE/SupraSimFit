"""The Demo IDA fit and Ka profile, worked out once for every slow test that reads them."""

import sys
from dataclasses import dataclass, replace
from typing import Any

import pytest


@dataclass(frozen=True)
class DemoFit:
    """Demo IDA as :meth:`gui.session_model.SessionModel.set_up_demo` states it, and what the session works out.

    ``model`` holds the demo's settings and data; ``used`` is the measurement set of the
    replicates Outlier removal leaves on, ``config`` the fit configuration with the demo's
    stated uncertainties, ``fit`` its input-aware fit and ``profile`` the Ka profile of it.
    """

    model: Any
    used: Any
    assay_cls: type
    conditions: dict
    config: Any
    fit: Any
    profile: Any


@pytest.fixture(scope='session')
def session_qapp():
    """The one QApplication of the process, kept alive for the session."""
    pytest.importorskip('PyQt6')
    from PyQt6.QtWidgets import QApplication

    return QApplication.instance() or QApplication(sys.argv)


@pytest.fixture(scope='session')
def demo_fit(session_qapp) -> DemoFit:
    """The fit and Ka profile the session runs on Demo IDA: seconds of input-aware solves, made once."""
    from core.pipeline.fit_pipeline import fit_measurement_set
    from core.pipeline.profile import fit_profile
    from core.pipeline.reporting import fit_replica_ids
    from gui.session_model import SessionModel
    from gui.widgets.assay_conditions import assay_class

    model = SessionModel()
    assert model.set_up_demo() is None
    settings, ms = model.settings, model.measurement_set
    used = ms.with_active(ms.active_replica_ids)
    cls, conditions = assay_class(settings.assay_type), dict(settings.conditions)
    config = replace(settings.fit_config(), errors=settings.errors, input_labels=dict(settings.input_labels))
    fit = fit_measurement_set(used, cls, conditions, config)
    profile = fit_profile(ms.with_active(fit_replica_ids(fit)), cls, conditions, config, **fit.profile_arguments())
    return DemoFit(model, used, cls, conditions, config, fit, profile)
