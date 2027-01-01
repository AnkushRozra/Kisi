"""Kept so that old imports work. Use "from kisi import Connect"."""
import warnings

from .kisi import (  # noqa: F401
    CalendarAction,
    CameraAction,
    CardAction,
    Connect,
    GroupAction,
    LockAction,
    UserAction,
)

warnings.warn("kisi.kisi_old will be removed. Import from kisi instead.", DeprecationWarning, stacklevel=2)
