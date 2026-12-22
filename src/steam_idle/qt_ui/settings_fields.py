"""What the settings page shows, as plain data (no Qt in here, so it can be tested anywhere).

Every entry names one key of :class:`steam_idle.config.Settings`; the page draws the fitting
control for it. A new option therefore needs one line here, not a new piece of window.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable, Optional

from .. import config as cfg
