"""The three lamps of the "Connect Claude" window: program answers, extension handed over, Claude was here."""
from __future__ import annotations

from typing import Any, Callable, Optional

from . import mcp_setup

GREEN, YELLOW, RED, GREY = "#57d38c", "#f2c14e", "#ff6b6b", "#7c8aa0"  # Tk on Windows has no coloured emoji


def steps(t: Callable[..., str], test: Optional[tuple[bool, str]], server: Any, opened: bool,
          clock: Callable[[float], str]) -> list[tuple[str, str]]:
    """(lamp colour, text) of the three steps. ``test``: result of ``ai_server.self_test``, None while it runs."""
    if test is None:
        first = (GREY, "…")
    elif test[0]:
        first = (GREEN, t("ai_wiz_answers", n=test[1]))
    else:
        first = (RED, t("ai_wiz_no_answer", error=test[1]))
    here = server is not None and server.bridge_seen > 0
    if here:
        second = (GREEN, f"✔ {mcp_setup.EXTENSION_NAME} {server.last_bridge.partition('/')[2]}".rstrip())
    elif opened:
        second = (YELLOW, t("ai_wiz_opened"))
    else:
        second = (GREY, t("ai_wiz_open_hint"))
    if here:
        third = (GREEN, t("ai_wiz_connected", client=server.last_client or "Claude", time=clock(server.bridge_seen)))
    elif server is not None and server.last_seen > 0:
        third = (YELLOW, t("ai_wiz_direct", client=server.last_client or "?", time=clock(server.last_seen)))
    else:
        third = (GREY, t("ai_wiz_waiting"))
    return [first, second, third]
