"""Settings of the messenger (v4.9.6), checked. Without the cryptography package, so that ``config`` may ask."""
from __future__ import annotations

from typing import Any

SWITCHES = {
    "chat_on": True,            # the messenger as a whole
    "chat_between": True,       # phones may write to each other, not only to this PC
    "chat_read_only": True,     # phones that may only look may write all the same
    "chat_road": True,          # also over the own Cloudflare mailbox
    "chat_receipts": True,      # tell the others what was read here
    "chat_sound": True,
    "chat_secret": False,       # new messages are covered until somebody taps them
    "chat_enter": True,         # Enter sends, Shift + Enter makes a new line
}
NOTES = ("off", "some", "name", "full")     # what the notification on this PC shows
CHOICES: dict[str, tuple[Any, tuple]] = {   # recommended, allowed
    "chat_note": ("name", NOTES),
    "chat_burn": (0, (0, 10, 60, 3600, 86400)),     # seconds until a read message destroys itself
    "chat_keep_days": (0, (0, 1, 7, 30, 90, 365)),  # older messages are deleted here, 0 = never
    "chat_days": (14, (1, 7, 14, 30)),              # so long a letter waits for its reader
    "chat_key_days": (7, (1, 7, 30)),               # so often this PC gets a new letter key
}


def options_from(source: Any) -> dict[str, Any]:
    """All ``chat_*`` settings, checked. ``source`` = Settings or a dict."""
    def get(key: str, default: Any) -> Any:
        return source.get(key, default) if isinstance(source, dict) else getattr(source, key, default)

    out: dict[str, Any] = {}
    for key, default in SWITCHES.items():
        value = get(key, default)
        out[key] = value if isinstance(value, bool) else default
    for key, (best, allowed) in CHOICES.items():
        value = get(key, best)
        out[key] = value if type(value) is type(best) and value in allowed else best
    return out


def rules(options: dict[str, Any]) -> dict[str, Any]:
    """What the post office has to know."""
    return {"on": options["chat_on"], "between": options["chat_between"], "read_only": options["chat_read_only"],
            "days": options["chat_days"]}
