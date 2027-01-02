"""Playlists and "paid games only" (v2.0.8): what a Playtime run is made of.

A run normally takes every game the library filters let through. Now something else can be chosen:

* a **playlist**: up to 32 favourites (Steam runs no more at once) that start with one button and by
  default run without any target until somebody stops them,
* **paid games only** (:data:`PAID`): the whole library, but only games that cost money,
* **free games only** (:data:`FREE`), and both kinds one after the other (v3.0.3): free games first
  (:data:`FREE_FIRST`) or paid games first (:data:`PAID_FIRST`). The two kinds are never mixed: each has its
  own table, the second one begins when the first is through, and inside each the chosen order counts.
* **every game for a few minutes** (:data:`TOUCH`, v3.0.3): no game of the library stays "never played". Games
  that have the minutes already are left out; ``touch_games`` says which games and in which order.

It stays one and the same Playtime run, so stopping, pausing, schedules, the phone, the hand-over
during an update and "Stop everything" need to know nothing about it. The run just reads its settings
through :class:`RunView`, which answers with the values of the chosen list and passes everything else on.

``config.json``: ``playlists`` (list of dicts, see :data:`DEFAULTS`), ``playlist_active`` ("" = the
whole library, one of :data:`MODES` or the id of a list), ``playlist_paid`` (options of :data:`PAID`) and
``playlist_split`` (options of the other three, see :data:`SPLIT_DEFAULTS`); the ``touch_*`` keys belong to
:data:`TOUCH` and stand on the settings page. The rules are checked against ``tests/fixtures/shared/playlists.json``.
"""
from __future__ import annotations

from typing import Any, Callable, Container, Iterable, Mapping, Optional

MAX_GAMES = 32        # Steam counts no more games at the same time
MAX_LISTS = 100
MAX_NAME = 60
PAID = "@paid"
FREE = "@free"
FREE_FIRST = "@free_first"
PAID_FIRST = "@paid_first"
TOUCH = "@touch"
MODES = (FREE_FIRST, PAID_FIRST, FREE, PAID, TOUCH)        # as the boxes show them
WORDS = {FREE_FIRST: "free-first", PAID_FIRST: "paid-first", FREE: "free", PAID: "paid", TOUCH: "touch"}    # on the command line

GROUP_FREE, GROUP_PAID, GROUP_SKIP = "free", "paid", "skip"
GROUPS = (GROUP_FREE, GROUP_PAID, GROUP_SKIP)
SPLITS = {FREE_FIRST: (GROUP_FREE, GROUP_PAID), PAID_FIRST: (GROUP_PAID, GROUP_FREE)}   # top table, bottom table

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
# fill: the second table may use places the first one leaves empty · unknown: games without any price (sold no
# more, or Steam did not answer) · family: borrowed games. Both of them belong to one of GROUPS.
SPLIT_DEFAULTS: dict[str, Any] = {"goal": GOAL_APP, "hours": 100.0, "parallel": 0, "fill": False,
                                  "unknown": GROUP_PAID, "family": GROUP_FREE}
# touch_games: "" = every game together, else one of the words below · touch_extra_minutes: Steam counts whole
# minutes and a little late, so a game runs this much longer · touch_parallel 0 = as many as the settings say
TOUCH_GAMES = {"all": "", "free_first": FREE_FIRST, "paid_first": PAID_FIRST, "free": FREE, "paid": PAID}
TOUCH_DEFAULTS: dict[str, Any] = {"touch_minutes": 5, "touch_games": "all", "touch_extra_minutes": 1, "touch_parallel": 0}
TOUCH_LIMITS = {"touch_minutes": (1, 600), "touch_extra_minutes": (0, 30), "touch_parallel": (0, MAX_GAMES)}
KEYS = ("playlists", "playlist_active", "playlist_paid", "playlist_split", *TOUCH_DEFAULTS)


# -- cleaning up what config.json says -----------------------------------------------------------
def _number(value: Any, default: float, low: float, high: float) -> float:
    try:
        number = float(value.replace(",", ".") if isinstance(value, str) else value)
    except (TypeError, ValueError, OverflowError):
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
        elif key in ("unknown", "family"):
            out[key] = value if value in GROUPS else default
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


def normalize_split(value: Any) -> dict[str, Any]:
    return _options(value if isinstance(value, dict) else {}, SPLIT_DEFAULTS)


def touch_options(settings: Any) -> dict[str, Any]:
    """Valid values of the ``touch_*`` keys; ``settings`` is a Settings object or a mapping."""
    get = settings.get if isinstance(settings, Mapping) else lambda k, d=None: getattr(settings, k, d)
    out: dict[str, Any] = {key: int(round(_number(get(key, TOUCH_DEFAULTS[key]), TOUCH_DEFAULTS[key], *limits)))
                           for key, limits in TOUCH_LIMITS.items()}
    chosen = get("touch_games", "all")
    return {**out, "touch_games": chosen if isinstance(chosen, str) and chosen in TOUCH_GAMES else "all"}


def normalize_active(value: Any, playlists: Iterable[Mapping[str, Any]]) -> str:
    """A list that no longer exists means the whole library again."""
    ident = value if isinstance(value, str) else ""
    return ident if ident in MODES or any(p["id"] == ident for p in playlists) else ""


def options_from(settings: Any) -> dict[str, Any]:
    """Valid values for every key; ``settings`` is a Settings object or a mapping."""
    get = settings.get if isinstance(settings, Mapping) else lambda k, d=None: getattr(settings, k, d)
    lists = normalize_playlists(get("playlists", []))
    return {"playlists": lists, "playlist_active": normalize_active(get("playlist_active", ""), lists),
            "playlist_paid": normalize_paid(get("playlist_paid", {})),
            "playlist_split": normalize_split(get("playlist_split", {})), **touch_options(settings)}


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
    return bool(unsold) and kind in ("game", "app")


def paid_ids(games: Iterable[Any], store: Mapping[int, Any], own: Mapping[int, float], unsold: bool) -> frozenset[int]:
    return frozenset(g.appid for g in games if is_paid(g.appid, g.kind, store.get(g.appid), own, unsold))


def set_paid(ids: Optional[Iterable[int]]) -> None:
    global _paid
    _paid = None if ids is None else frozenset(ids)


def paid() -> Optional[frozenset[int]]:
    return _paid


# -- free or paid: every game belongs to one side (v3.0.3) ------------------------------------------
_groups: Optional[dict[int, str]] = None    # AppID -> one of GROUPS, None = the prices have not been looked at yet


def group(appid: int, kind: str, store: Any, own: Mapping[int, float], options: Mapping[str, Any]) -> str:
    """Which table a game belongs to; ``store`` as for :func:`is_paid`, ``options`` see :data:`SPLIT_DEFAULTS`."""
    if own.get(appid, 0) > 0:
        return GROUP_PAID
    if kind == "family":
        return options["family"]
    if kind == "free" or (store is not None and store.free):
        return GROUP_FREE
    if store is not None and (store.regular or store.final or 0) > 0:
        return GROUP_PAID
    return options["unknown"]


def group_all(games: Iterable[Any], store: Mapping[int, Any], own: Mapping[int, float],
              options: Mapping[str, Any]) -> dict[int, str]:
    return {g.appid: group(g.appid, g.kind, store.get(g.appid), own, options) for g in games}


def set_groups(found: Optional[Mapping[int, str]]) -> None:
    global _groups
    _groups = None if found is None else dict(found)


def groups() -> Optional[dict[int, str]]:
    return _groups


def games_of(settings: Any) -> str:
    """Which of :data:`MODES` says what games run and in which tables, "" = all of them, together."""
    ident = "" if has_plan(settings) else getattr(settings, "playlist_active", "")
    return TOUCH_GAMES[touch_options(settings)["touch_games"]] if ident == TOUCH else ident if ident in MODES else ""


def plan(settings: Any) -> Any:
    """v3.1.7: the plan (``plans.Compiled``) this run follows. None = none; the plain settings know no such thing."""
    return settings.plan() if isinstance(settings, RunView) else None


def has_plan(settings: Any) -> bool:
    from . import plans
    return plans.active(settings) is not None


def chosen(settings: Any) -> bool:
    """Does a plan, a playlist or a mode say what runs?"""
    return has_plan(settings) or active(settings) is not None


def needs_prices(settings: Any) -> bool:
    from . import plans
    return plans.needs_prices(settings) or bool(games_of(settings))


def waits_for_prices(settings: Any) -> bool:
    """Nobody knows yet which games cost money: nothing may be thrown out of a run now."""
    from . import plans
    if plans.waits(settings):
        return True
    ident = games_of(settings)
    return bool(ident) and (_paid if ident == PAID else _groups) is None


# -- the settings as a run sees them -----------------------------------------------------------------
def active(settings: Any) -> Optional[Mapping[str, Any]]:
    """The chosen playlist (or the options of "paid games only"), None = the whole library, or a plan says what runs."""
    ident = getattr(settings, "playlist_active", "")
    if not ident or has_plan(settings):
        return None
    if ident == PAID:
        return {**PAID_DEFAULTS, **(getattr(settings, "playlist_paid", None) or {}), "id": PAID}
    if ident == TOUCH:
        own = touch_options(settings)
        return {"id": TOUCH, "goal": GOAL_TOTAL, "hours": own["touch_minutes"] / 60, "parallel": own["touch_parallel"],
                "games_of": games_of(settings)}
    if ident in MODES:
        return {**SPLIT_DEFAULTS, **(getattr(settings, "playlist_split", None) or {}), "id": ident}
    return find(getattr(settings, "playlists", ()) or (), ident)


class RunView:
    """The live settings, with the chosen playlist laid over them.

    Reads always look at the settings of this moment, so choosing another list or changing one counts
    at once; writes go to the real settings."""
    __slots__ = ("_base",)
    _ALL_KINDS = frozenset(("include_games", "include_free", "include_apps", "include_tools", "include_extra", "include_family"))

    def __init__(self, base: Any) -> None:
        object.__setattr__(self, "_base", base._base if isinstance(base, RunView) else base)

    def __setattr__(self, name: str, value: Any) -> None:
        setattr(self._base, name, value)

    def chosen(self) -> Optional[Mapping[str, Any]]:
        return active(self._base)

    def plan(self) -> Any:
        from . import plans
        return plans.compiled(self._base)

    def __getattr__(self, name: str) -> Any:      # only for names the class itself does not have
        base = object.__getattribute__(self, "_base")
        plan = self.plan()
        if plan is not None:                      # who runs, and how long, is asked from the plan itself
            if name == "max_parallel":
                return plan.max_parallel
            if name == "slot_share_total" and plan.most:
                return min(getattr(base, name), plan.most)
            if name in self._ALL_KINDS:
                return True
            return "" if name == "name_filter" else getattr(base, name)
        chosen = self.chosen()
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
        if chosen["id"] not in MODES:
            if name in self._ALL_KINDS:
                return True
            if name == "name_filter":
                return ""
            if name == "max_parallel":
                return MAX_GAMES
            if name in ("excluded", "hide_alone") and chosen["excluded"]:
                return [] if name == "excluded" else False
        return getattr(base, name)


def view(settings: Any) -> RunView:
    return RunView(settings)


class _StillView(RunView):
    """:class:`RunView` for one walk over the library (v3.1.6): every value is worked out once.

    With a playlist or a mode chosen, a single value costs a look at all of its options. Asked a dozen times for each of
    5,000 games, that kept the window from answering for up to a minute. Never keep one: it does not see later changes."""
    __slots__ = ("__dict__",)

    def __getattr__(self, name: str) -> Any:
        value = self.__dict__[name] = super().__getattr__(name)
        return value

    def chosen(self) -> Optional[Mapping[str, Any]]:
        found = self.__dict__.get(" chosen", self)
        if found is self:
            found = self.__dict__[" chosen"] = active(self._base)
        return found

    def plan(self) -> Any:
        found = self.__dict__.get(" plan", self)
        if found is self:
            found = self.__dict__[" plan"] = super().plan()
        return found


def still(settings: Any) -> Any:
    """The settings for one pass over many games; the plain settings are quick as they are."""
    return _StillView(settings) if type(settings) is RunView else settings


class _AllBut:
    """Every game except these. A game that is new to the library belongs to the run at once."""
    __slots__ = ("out",)

    def __init__(self, out: frozenset[int]) -> None:
        self.out = out

    def __contains__(self, appid: object) -> bool:
        return appid not in self.out


class _Planned:
    """The games some block of the plan takes."""
    __slots__ = ("plan",)

    def __init__(self, found: Any) -> None:
        self.plan = found

    def __contains__(self, appid: object) -> bool:
        return self.plan.contains(appid)


def _allowed(chosen: Optional[Mapping[str, Any]]) -> Optional[Container[int]]:
    if chosen is None:
        return None
    ident = chosen.get("games_of", chosen["id"])
    if not ident:
        return None
    if ident == PAID:
        return _paid or frozenset()
    if ident == FREE:
        return frozenset(a for a, g in (_groups or {}).items() if g == GROUP_FREE)
    if ident in SPLITS:
        out = frozenset(a for a, g in (_groups or {}).items() if g == GROUP_SKIP)
        return _AllBut(out) if out else None
    return frozenset(chosen["games"])


def pool(settings: Any) -> Optional[Container[int]]:
    """The only games this run may take, None = every game. The plain settings know no such limit."""
    found = plan(settings)
    if found is not None:
        return _Planned(found)
    return _allowed(settings.chosen() if isinstance(settings, RunView) else None)


def shown_pool(settings: Any) -> Optional[Container[int]]:
    """The games the overview counts as part of the run (v3.0.3), None = every game.

    Only for :data:`MODES`: with a playlist the table keeps the whole library, it is where games are picked."""
    if has_plan(settings):
        found = plan(settings if isinstance(settings, RunView) else RunView(settings))
        return None if waits_for_prices(settings) or all(s.games is not None for s in found.stages) else _Planned(found)
    return _allowed(active(settings)) if needs_prices(settings) and not waits_for_prices(settings) else None


# -- one table after the other (v3.0.3) ----------------------------------------------------------------
def split(settings: Any) -> tuple[str, ...]:
    """The groups in the order they run, () = one table. Takes the plain settings or a :class:`RunView`."""
    if _groups is None:
        return ()
    return SPLITS.get(games_of(settings), ())


def group_of(settings: Any, appid: int) -> str:
    """The table of this game, "" when there is only one."""
    order = split(settings)
    if not order:
        return ""
    found = (_groups or {}).get(appid)
    if found is None:       # came after the last look at the prices
        found = normalize_split(getattr(settings, "playlist_split", None))["unknown"]
    return found if found in order else order[-1]


def phase(settings: Any) -> Optional[Callable[[int], int]]:
    """AppID -> 0 (runs first) or 1 (runs afterwards), None = everything together."""
    order = split(settings)
    if not order:
        return None
    first, known = order[0], _groups or {}
    unknown = normalize_split(getattr(settings, "playlist_split", None))["unknown"]
    return lambda appid: 0 if known.get(appid, unknown) == first else 1


def phases(settings: Any) -> Optional[Callable[[int, float], int]]:
    """(AppID, hours) -> the number of the block or table the game belongs to now, None = everything together (v3.1.7)."""
    found = plan(settings)
    if found is not None:
        return found.place if len(found.stages) > 1 else None
    old = phase(settings)
    return None if old is None else lambda appid, _hours: old(appid)


def barrier(settings: Any, index: int) -> int:
    """Block ``index`` waits until every block before this number is through."""
    found = plan(settings)
    if found is not None:
        return found.barriers[min(index, len(found.barriers) - 1)]
    return index if strict(settings) else 0


def strict(settings: Any) -> bool:
    """The second table waits until the first is through, even while places are empty."""
    return bool(split(settings)) and not normalize_split(getattr(settings, "playlist_split", None))["fill"]


def extra_hours(settings: Any, usual: float) -> float:
    """How much longer than its target a game runs, so that Steam really shows it as reached."""
    if isinstance(settings, RunView) and getattr(settings, "playlist_active", "") == TOUCH:
        return touch_options(settings)["touch_extra_minutes"] / 60
    return usual


def table_view(settings: Any) -> Any:
    """The settings the table is drawn with: a mode with a target of its own shows that one (v3.0.3)."""
    if has_plan(settings):
        return still(settings if isinstance(settings, RunView) else RunView(settings))
    chosen = active(settings) if getattr(settings, "playlist_active", "") in MODES else None
    return still(RunView(settings)) if chosen is not None and chosen["goal"] == GOAL_TOTAL else settings


def ignores_done(settings: Any) -> bool:
    """A list with its own goal neither asks nor writes the list of finished games."""
    chosen = settings.chosen() if isinstance(settings, RunView) else None
    return chosen is not None and chosen["goal"] != GOAL_APP


def ranks(settings: Any) -> Optional[dict[int, int]]:
    """AppID -> place, when the run follows the order of the playlist."""
    chosen = settings.chosen() if isinstance(settings, RunView) else None
    if chosen is None or chosen.get("order") != ORDER_LIST:
        return None
    return {appid: i for i, appid in enumerate(chosen["games"])}


# -- words for the windows ---------------------------------------------------------------------------
def label(t, settings: Any, ident: Optional[str] = None) -> str:
    """The name of what is chosen, as the boxes and the log show it."""
    if ident is None and has_plan(settings):
        from . import plans
        return plans.name(t, plans.active(settings), settings)
    ident = getattr(settings, "playlist_active", "") if ident is None else ident
    if ident in MODES:
        return t("pl_" + ident[1:])
    chosen = find(getattr(settings, "playlists", ()) or (), ident) if ident else None
    return str(chosen["name"]) if chosen else t("pl_library")


def choices(t, settings: Any) -> list[tuple[str, str]]:
    """(id, text) for the box beside the start button; two lists with one name stay apart."""
    out = [("", t("pl_library")), *((ident, t("pl_" + ident[1:])) for ident in MODES)]
    seen = {text for _ident, text in out}
    for p in getattr(settings, "playlists", ()) or ():
        text = f"{p['name']} ({len(p['games'])})"
        n = 2
        while text in seen:
            text, n = f"{p['name']} ({len(p['games'])}) #{n}", n + 1
        seen.add(text)
        out.append((p["id"], text))
    return out


def goal_text(t, chosen: Mapping[str, Any]) -> str:
    if chosen.get("id") == TOUCH:
        return t("pl_goal_touch", minutes=round(chosen["hours"] * 60))
    return t("pl_goal_" + chosen["goal"], hours=f"{float(chosen['hours']):g}")


def start_text(t, settings: Any, count: int, slots: int) -> str:
    """The line in the log when a run with a playlist begins (or changes to one)."""
    if has_plan(settings):
        from . import plans
        now = plans.active(settings)
        return t("plan_started", name=label(t, settings), count=count, slots=min(slots, max(1, count)),
                 blocks=" · ".join(plans.block_text(t, b, settings) for b in now["blocks"]))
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
        self.__dict__.update(_base=base, playlist_active=ident, plan_active="")

    def __getattr__(self, name: str) -> Any:
        return getattr(self.__dict__["_base"], name)
