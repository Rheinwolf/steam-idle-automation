"""Playlists and "paid games only" (v4.5.1): what a Playtime run is made of.

A run normally takes every game the library filters let through. Now something else can be chosen:

* a **playlist**: up to 32 favourites (Steam runs no more at once) that start with one button and by
  default run without any target until somebody stops them,
* **paid games only** (:data:`PAID`): the whole library, but only games that cost money.

It stays one and the same Playtime run, so stopping, pausing, schedules, the phone, the hand-over
during an update and "Stop everything" need to know nothing about it. The run just reads its settings
through :class:`RunView`, which answers with the values of the chosen list and passes everything else on.

``config.json`` (shared with the Flutter app): ``playlists`` (list of dicts, see :data:`DEFAULTS`),
``playlist_active`` ("" = the whole library, :data:`PAID` or the id of a list) and ``playlist_paid``.
Both apps check these rules against ``tests/fixtures/shared/playlists.json``.
"""
from __future__ import annotations

from typing import Any, Iterable, Mapping, Optional

MAX_GAMES = 32        # Steam counts no more games at the same time
MAX_LISTS = 100
MAX_NAME = 60
PAID = "@paid"

GOAL_ENDLESS = "endless"   # until somebody stops it
GOAL_TOTAL = "total"       # until every game has ``hours`` of playtime
GOAL_EACH = "each"         # every game runs ``hours`` in this run
GOAL_APP = "app"           # the target from the settings, as for the whole library
GOALS = (GOAL_ENDLESS, GOAL_TOTAL, GOAL_EACH, GOAL_APP)
ORDER_LIST = "list"        # as arranged in the list
ORDER_APP = "app"          # the order chosen above the library
ORDERS = (ORDER_LIST, ORDER_APP)

# parallel 0: a playlist runs everything at once, the paid games as many as the settings say
DEFAULTS: dict[str, Any] = {"goal": GOAL_ENDLESS, "hours": 100.0, "parallel": 0, "order": ORDER_LIST, "excluded": False}
PAID_DEFAULTS: dict[str, Any] = {"goal": GOAL_APP, "hours": 100.0, "parallel": 0, "unsold": False}
KEYS = ("playlists", "playlist_active", "playlist_paid")


# -- cleaning up what config.json says -----------------------------------------------------------
def _number(value: Any, default: float, low: float, high: float) -> float:
    try:
        number = float(value.replace(",", ".") if isinstance(value, str) else value)
    except (TypeError, ValueError):
        return default
    return default if number != number else max(low, min(high, number))


def _options(raw: Mapping[str, Any], defaults: Mapping[str, Any]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for key, default in defaults.items():
        value = raw.get(key, default)
        if key == "goal":
            out[key] = value if value in GOALS else default
        elif key == "order":
            out[key] = value if value in ORDERS else default
        elif key == "hours":
            out[key] = _number(value, default, 0.1, 100000.0)
        elif key == "parallel":
            out[key] = int(_number(value, default, 0, MAX_GAMES))
        else:
            out[key] = value if isinstance(value, bool) else default
    return out


def clean_games(value: Any) -> list[int]:
    """The first 32 different AppIDs, in their order."""
    out: list[int] = []
    for item in value if isinstance(value, (list, tuple)) else ():
        if isinstance(item, bool):
            continue
        try:
            appid = int(item)
        except (TypeError, ValueError, OverflowError):
            continue
        if appid > 0 and appid not in out:
            out.append(appid)
    return out[:MAX_GAMES]


def clean_name(value: Any) -> str:
    return " ".join(str(value if value is not None else "").split())[:MAX_NAME].strip()


def normalize_playlists(value: Any) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    used: set[str] = set()
    for raw in value if isinstance(value, list) else ():
        if not isinstance(raw, dict) or len(out) >= MAX_LISTS:
            continue
        ident = str(raw.get("id") or "").strip()
        if not ident or ident.startswith("@") or ident in used:
            ident = new_id(used)
        used.add(ident)
        out.append({"id": ident, "name": clean_name(raw.get("name")) or f"Playlist {len(out) + 1}",
                    "games": clean_games(raw.get("games")), **_options(raw, DEFAULTS)})
    return out


def normalize_paid(value: Any) -> dict[str, Any]:
    return _options(value if isinstance(value, dict) else {}, PAID_DEFAULTS)


def normalize_active(value: Any, playlists: Iterable[Mapping[str, Any]]) -> str:
    """A list that no longer exists means the whole library again."""
    ident = value if isinstance(value, str) else ""
    return ident if ident == PAID or any(p["id"] == ident for p in playlists) else ""


def options_from(settings: Any) -> dict[str, Any]:
    """Valid values for every key; ``settings`` is a Settings object or a mapping."""
    get = settings.get if isinstance(settings, Mapping) else lambda k, d=None: getattr(settings, k, d)
    lists = normalize_playlists(get("playlists", []))
    return {"playlists": lists, "playlist_active": normalize_active(get("playlist_active", ""), lists),
            "playlist_paid": normalize_paid(get("playlist_paid", {}))}


# -- changing the lists (every function returns new lists, the caller saves them) -----------------
def new_id(used: Iterable[str]) -> str:
    taken, n = set(used), 1
    while f"pl{n}" in taken:
        n += 1
    return f"pl{n}"


def create(playlists: list[dict[str, Any]], name: str, games: Iterable[int] = ()) -> dict[str, Any]:
    return {"id": new_id(p["id"] for p in playlists), "name": clean_name(name) or f"Playlist {len(playlists) + 1}",
            "games": clean_games(list(games)), **DEFAULTS}


def find(playlists: Iterable[Mapping[str, Any]], ident: str) -> Optional[Mapping[str, Any]]:
    return next((p for p in playlists if p.get("id") == ident), None)


def add_games(playlist: Mapping[str, Any], appids: Iterable[int]) -> tuple[list[int], int]:
    """The games of the list with ``appids`` behind them, and how many found no place."""
    games = clean_games(playlist["games"])
    fresh = [a for a in dict.fromkeys(appids) if a not in games]
    room = MAX_GAMES - len(games)
    return games + fresh[:room], max(0, len(fresh) - room)


def move(games: list[int], appids: Iterable[int], step: int) -> list[int]:
    """The marked games one place up (-1) or down (1); a block at the edge stays where it is."""
    out, marked = list(games), set(appids)
    order = range(len(out)) if step < 0 else range(len(out) - 1, -1, -1)
    for i in order:
        j = i + step
        if out[i] in marked and 0 <= j < len(out) and out[j] not in marked:
            out[i], out[j] = out[j], out[i]
    return out


# -- which games cost money ------------------------------------------------------------------------
_paid: Optional[frozenset[int]] = None      # None = the prices have not been looked at yet


def is_paid(appid: int, kind: str, store: Any, own: Mapping[int, float], unsold: bool) -> bool:
    """``store`` is the :class:`price_target.StorePrice` of the game, None = Steam was not asked.

    A free licence and borrowed games cost nothing, whatever the store says today. A price entered by
    hand always counts. ``unsold`` also takes games Steam sells no more: they have no price today."""
    if own.get(appid, 0) > 0:
        return True
    if kind in ("free", "family") or store is None or store.free:
        return False
    if (store.regular or store.final or 0) > 0:
        return True
    return bool(unsold) and kind == "game"


def paid_ids(games: Iterable[Any], store: Mapping[int, Any], own: Mapping[int, float], unsold: bool) -> frozenset[int]:
    return frozenset(g.appid for g in games if is_paid(g.appid, g.kind, store.get(g.appid), own, unsold))


def set_paid(ids: Optional[Iterable[int]]) -> None:
    global _paid
    _paid = None if ids is None else frozenset(ids)


def paid() -> Optional[frozenset[int]]:
    return _paid


def needs_prices(settings: Any) -> bool:
    return getattr(settings, "playlist_active", "") == PAID


def waits_for_prices(settings: Any) -> bool:
    """Nobody knows yet which games cost money: nothing may be thrown out of a run now."""
    return needs_prices(settings) and _paid is None


# -- the settings as a run sees them -----------------------------------------------------------------
def active(settings: Any) -> Optional[Mapping[str, Any]]:
    """The chosen playlist (or the options of "paid games only"), None = the whole library."""
    ident = getattr(settings, "playlist_active", "")
    if not ident:
        return None
    if ident == PAID:
        return {**PAID_DEFAULTS, **(getattr(settings, "playlist_paid", None) or {}), "id": PAID}
    return find(getattr(settings, "playlists", ()) or (), ident)


class RunView:
    """The live settings, with the chosen playlist laid over them.

    Reads always look at the settings of this moment, so choosing another list or changing one counts
    at once; writes go to the real settings."""
    __slots__ = ("_base",)
    _ALL_KINDS = frozenset(("include_games", "include_free", "include_apps", "include_extra", "include_family"))

    def __init__(self, base: Any) -> None:
        object.__setattr__(self, "_base", base._base if isinstance(base, RunView) else base)

    def __setattr__(self, name: str, value: Any) -> None:
        setattr(self._base, name, value)

    def __getattr__(self, name: str) -> Any:      # only for names the class itself does not have
        base = object.__getattribute__(self, "_base")
        chosen = active(base)
        if chosen is None:
            return getattr(base, name)
        goal = chosen["goal"]
        if goal != GOAL_APP:
            if name == "target_mode":
                return "hours"
            if name == "skip_above_hours":
                return float(chosen["hours"]) if goal == GOAL_TOTAL else 0.0
            if name == "hours_per_game":
                return float(chosen["hours"]) if goal == GOAL_EACH else 0.0
        if name in ("max_parallel", "slot_share_total") and chosen["parallel"] > 0:
            own = getattr(base, name)
            return chosen["parallel"] if name == "max_parallel" else min(own, chosen["parallel"])
        if chosen["id"] != PAID:
            if name in self._ALL_KINDS:
                return True
            if name == "name_filter":
                return ""
            if name == "max_parallel":
                return MAX_GAMES
            if name == "excluded" and chosen["excluded"]:
                return []
        return getattr(base, name)


def view(settings: Any) -> RunView:
    return RunView(settings)


def pool(settings: Any) -> Optional[frozenset[int]]:
    """The only games this run may take, None = every game. The plain settings know no such limit."""
    chosen = active(settings._base) if isinstance(settings, RunView) else None
    if chosen is None:
        return None
    return (_paid or frozenset()) if chosen["id"] == PAID else frozenset(chosen["games"])


def ignores_done(settings: Any) -> bool:
    """A list with its own goal neither asks nor writes the list of finished games."""
    chosen = active(settings._base) if isinstance(settings, RunView) else None
    return chosen is not None and chosen["goal"] != GOAL_APP


def ranks(settings: Any) -> Optional[dict[int, int]]:
    """AppID -> place, when the run follows the order of the playlist."""
    chosen = active(settings._base) if isinstance(settings, RunView) else None
    if chosen is None or chosen.get("order") != ORDER_LIST:
        return None
    return {appid: i for i, appid in enumerate(chosen["games"])}


# -- words for the windows ---------------------------------------------------------------------------
def label(t, settings: Any, ident: Optional[str] = None) -> str:
    """The name of what is chosen, as the boxes and the log show it."""
    ident = getattr(settings, "playlist_active", "") if ident is None else ident
    if ident == PAID:
        return t("pl_paid")
    chosen = find(getattr(settings, "playlists", ()) or (), ident) if ident else None
    return str(chosen["name"]) if chosen else t("pl_library")


def choices(t, settings: Any) -> list[tuple[str, str]]:
    """(id, text) for the box beside the start button; two lists with one name stay apart."""
    out, seen = [("", t("pl_library")), (PAID, t("pl_paid"))], {t("pl_library"), t("pl_paid")}
    for p in getattr(settings, "playlists", ()) or ():
        text = f"{p['name']} ({len(p['games'])})"
        n = 2
        while text in seen:
            text, n = f"{p['name']} ({len(p['games'])}) #{n}", n + 1
        seen.add(text)
        out.append((p["id"], text))
    return out


def goal_text(t, chosen: Mapping[str, Any]) -> str:
    return t("pl_goal_" + chosen["goal"], hours=f"{float(chosen['hours']):g}")


def start_text(t, settings: Any, count: int, slots: int) -> str:
    """The line in the log when a run with a playlist begins (or changes to one)."""
    chosen = active(settings._base if isinstance(settings, RunView) else settings)
    if chosen is None:
        return ""
    return t("pl_started", name=label(t, settings), count=count, slots=min(slots, max(1, count)), goal=goal_text(t, chosen))


STATE_OK, STATE_MISSING, STATE_EXCLUDED, STATE_HELD, STATE_DONE = "ok", "missing", "excluded", "held", "done"


def game_states(playlist: Mapping[str, Any], selection: Any, known: Iterable[int]) -> dict[int, str]:
    """Why a game of the list would (not) run. ``selection`` comes from ``select_games`` with that list chosen."""
    out: dict[int, str] = {}
    have = set(known)
    reasons = {g.appid: key for key, games in selection.skipped.items() for g in games}
    for appid in playlist["games"]:
        reason = reasons.get(appid)
        out[appid] = (STATE_MISSING if appid not in have else STATE_OK if reason is None
                      else STATE_EXCLUDED if reason == "excluded"
                      else STATE_DONE if reason in ("done", "playtime") else STATE_HELD)
    return out


class Preview:
    """The settings as if ``ident`` were chosen, for looking at a list that is not running."""

    def __init__(self, base: Any, ident: str) -> None:
        self.__dict__.update(_base=base, playlist_active=ident)

    def __getattr__(self, name: str) -> Any:
        return getattr(self.__dict__["_base"], name)
