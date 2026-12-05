"""Protocol definition for I/O readers.

This module defines the interface that format-specific implementations
must follow. Using Protocol (structural subtyping) allows duck-typing
without requiring explicit inheritance.
"""

from pathlib import Path
from typing import Protocol, runtime_checkable

import pandas as pd


class InvalidData(ValueError):
    """Data no fit can use, refused where they enter, with a message written for the user.

    The message names the file, the replicate and the titration point that
    stand in the way and what to do about them, so the interface shows it as
    it is.
    """


@runtime_checkable
class MeasurementReader(Protocol):
    """Protocol for reading measurement data files.

    Implementations must define:
    - extensions: tuple of supported file extensions (e.g., ('.txt',))
    - read(path) -> pd.DataFrame

    Implementations may optionally define ``can_read(path) -> bool`` as a
    classmethod for content-based dispatch when several readers share an
    extension (e.g., generic CSV vs. JASCO CSV vs. EnSight CSV). Readers
    that don't implement it are treated as always-accepting fallbacks.
    """

    extensions: tuple[str, ...]

    def read(self, path: Path) -> pd.DataFrame:
        """Read measurement data from file.

        Parameters
        ----------
        path : Path
            Path to input file.

        Returns
        -------
        pd.DataFrame
            Long-format DataFrame with columns:
            - concentration: titrant concentration (M)
            - signal: measured signal value
            - replica: replica index (0, 1, 2, ...)
        """
        ...


__all__ = ['MeasurementReader']
