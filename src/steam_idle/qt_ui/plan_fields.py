"""The blocks of the Playtime plan (v3.1.7) as plain data, for the Playtime page of the window and for the phones.

:mod:`steam_idle.plans` says what a block means. Here every block becomes a few :class:`settings_fields.Field` with keys like
``plan.plan1.b2.goal``. Nothing but what the chosen goal needs is in the list, so the page stays short: another goal gives other
fields. Changes are drafts (:func:`plans.drafted`), also the ones of :class:`Step`: "one place up" is only another order of ids.
"""
from __future__ import annotations

from dataclasses import dataclass, field as made
from typing import Any, Mapping, Optional

from .. import beat_times as bt, plans, playlists as pl, price_target
from ..config import Settings
from . import settings_fields as sf
from .settings_fields import Field, Group, Note, Section, Tr

ACTIVE = "plan_active"
PAGES = ("run", "boom")                 # groups of settings_fields that the window shows on the Playtime page
GAMES = ((plans.ALL, "plan_games_all"), (plans.PAID, "plan_games_paid"), (plans.FREE, "plan_games_free"))
WAITS = ((True, "plan_then_wait"), (False, "plan_then_fill"))
NEW = tuple((plans.NEW + word, "plan_new_" + word) for word in plans.WORDS)
UP, DOWN, DROP, ADD, GONE = "up", "down", "drop", "add", "gone"


@dataclass(frozen=True)
class PlanField(Field):
    start: Any = None               # what a new block begins with, "back to the recommendation"

    @property
    def default(self) -> Any:
        return self.start


@dataclass(frozen=True)
class Step:
    """A button that puts a value into the drafts."""
    word: str                       # UP, DOWN …
    key: str
    value: Any
    text: str                       # text key

    when = None


@dataclass(frozen=True)
class Block:
    ident: str
    title: str
    basic: tuple = ()
    more: tuple = ()
    steps: tuple = made(default_factory=tuple)

    def shape(self) -> tuple:
        """Two blocks with the same shape need the same controls; only their values may differ."""
        return (self.ident, tuple(_shape(i) for i in self.basic), tuple(_shape(i) for i in self.more), self.steps)


def _shape(item: Any) -> tuple:
    return (item.key, item.kind, item.text, item.choices) if isinstance(item, Field) else (type(item).__name__,)


def _list_choices(t: Tr, s: Settings) -> tuple:
    return tuple((plans.LIST + ident, "=" + text) for ident, text in pl.choices(t, s) if ident and ident not in pl.MODES)


def _number(key: str, name: str, low: float, high: float, step: float = 1, text: str = "", hint: str = "", digits: int = 0) -> PlanField:
    return PlanField(key + name, sf.NUMBER, text or name, hint, low, high, step, digits, start=plans.BLOCK[name])


def _own(key: str, name: str, step: float = 1, text: str = "", hint: str = "", digits: int = 0) -> PlanField:
    _start, low, high = plans.NUMBERS[name]
    return _number(key, name, round(low, 2) if digits else low, high, step, text, hint, digits)


def _choice(key: str, name: str, choices: tuple, text: str = "", hint: str = "", start: Any = None) -> PlanField:
    return PlanField(key + name, sf.CHOICE, text or name, hint, choices=choices, start=plans.BLOCK[name] if start is None else start)


def _switch(key: str, name: str, text: str = "", hint: str = "") -> PlanField:
    return PlanField(key + name, sf.SWITCH, text or name, hint, start=plans.BLOCK[name])


def _beat(key: str) -> tuple:
    limits = {k: bt.LIMITS[k] for k in ("beat_factor", "beat_extra_hours", "beat_min_hours", "beat_max_hours", "beat_min_reports")}
    return (_switch(key, "beat_next_best"),
            _choice(key, "beat_missing", tuple((m, "beat_missing_" + m) for m in bt.MISSING)),
            _number(key, "beat_factor", *limits["beat_factor"], 5),
            _number(key, "beat_extra_hours", *limits["beat_extra_hours"], digits=1),
            _number(key, "beat_min_hours", *limits["beat_min_hours"], digits=1),
            _number(key, "beat_max_hours", *limits["beat_max_hours"], 5, digits=1),
            _number(key, "beat_min_reports", *limits["beat_min_reports"]))


def _goal(key: str, block: Mapping[str, Any]) -> tuple[list, list]:
    """The values of this goal: (always visible, under "Advanced")."""
    goal = block["goal"]
    if goal == plans.GOAL_RANDOM:
        return [_own(key, "low", text="plan_low", digits=2), _own(key, "high", 10, text="plan_high", digits=2),
                Note(lambda t, _s, b=block: plans.random_note(t, b))], []
    if goal == plans.GOAL_TOUCH:
        return [_own(key, "minutes", text="touch_minutes")], [_own(key, "extra_minutes", text="touch_extra_minutes", hint="touch_extra_hint")]
    if goal == plans.GOAL_HOURS:
        return [_own(key, "hours", text="plan_hours", digits=1)], [_own(key, "cap", text="hours_per_game", hint="hint_hours_per_game", digits=1)]
    if goal == plans.GOAL_EACH:
        return [_own(key, "hours", text="plan_hours_each", digits=1)], [_switch(key, "remember", "plan_remember")]
    if goal in plans.PRICED:
        basic: list = [_own(key, "price_goal", 0.01, hint="hint_price_goal", digits=2)]
        if goal == plans.GOAL_COMBO:
            basic.append(_own(key, "hours", text="plan_hours_rest", digits=1))
        return basic, [_choice(key, "price_source", tuple((p, "price_source_" + p) for p in price_target.SOURCES), hint="hint_price_source"),
                       _own(key, "price_max_hours", 10, hint="hint_price_max_hours", digits=1),
                       _own(key, "cap", text="hours_per_game", hint="hint_hours_per_game", digits=1)]
    if goal == plans.GOAL_BEAT:
        more = list(_beat(key))
        if block["beat_missing"] == bt.MISSING_FIXED:
            more.insert(2, _own(key, "hours", text="plan_hours_rest", digits=1))
        return [_choice(key, "beat_kind", tuple((k, "beat_kind_" + k) for k in bt.KINDS))], \
            [*more, _own(key, "cap", text="hours_per_game", hint="hint_hours_per_game", digits=1)]
    return [], []


def blocks(t: Tr, s: Settings) -> list[Block]:
    plan = plans.active(s)
    if plan is None:
        return []
    home, idents, notes = f"plan.{plan['id']}.", [b["id"] for b in plan["blocks"]], plans.warnings(t, plan, s)
    lists, out = _list_choices(t, s), []
    for i, block in enumerate(plan["blocks"]):
        ident = block["id"]
        key, is_list = f"{home}{ident}.", block["games"].startswith(plans.LIST)
        kinds = (*GAMES, *lists)
        if is_list and block["games"] not in [v for v, _k in kinds]:
            kinds += ((block["games"], "plan_list_gone"),)
        goals = [g for g in plans.GOALS if (g != plans.GOAL_LIST or is_list) and (g not in plans.PRICED or block["games"] != plans.FREE)]
        orders = [o for o in plans.ORDERS if o != plans.ORDER_LIST or is_list]
        basic, more = _goal(key, block)
        basic = [_choice(key, "games", kinds, "plan_q_games"), _choice(key, "goal", tuple((g, "plan_goal_" + g) for g in goals), "plan_q_goal",
                         hint="hint_target_mode" if block["goal"] in plans.PRICED else ""), *basic,
                 _choice(key, "order", tuple((o, "pl_order_list" if o == plans.ORDER_LIST else "pt_order_" + o) for o in orders), "plan_q_order")]
        if i + 1 < len(idents):         # stands here, where one thinks of it; it belongs to the block that waits
            basic.append(_choice(f"{home}{idents[i + 1]}.", "wait", WAITS, "plan_q_then"))
        if ident in notes:
            basic.append(Note(lambda _t, _s, text=notes[ident]: text, lambda _s: True))
        more = [_own(key, "share", 5, text="plan_share", hint="plan_share_hint"), *more, _own(key, "parallel", text="pl_parallel")]
        steps = []
        for word, at in ((UP, i - 1), (DOWN, i + 1)):
            if 0 <= at < len(idents):
                order = list(idents)
                order[i], order[at] = order[at], order[i]
                steps.append(Step(word, home + "blocks", ",".join(order), "plan_" + word))
        if len(idents) > 1:
            steps.append(Step(DROP, home + "blocks", ",".join(x for x in idents if x != ident), "plan_drop"))
        out.append(Block(ident, f"{i + 1} · {plans.games_text(t, block, s)}", tuple(basic), tuple(more), tuple(steps)))
    return out


def _new_choices(s: Settings) -> tuple:
    used = {b["games"] for p in s.plans for b in p["blocks"]}
    lists = tuple((plans.NEW + plans.LIST + p["id"], "=+ 🎵 " + str(p["name"])) for p in s.playlists if plans.LIST + p["id"] not in used)
    return (*lists, *NEW)


def add_step(s: Settings) -> Optional[Step]:
    plan = plans.active(s)
    if plan is None or len(plan["blocks"]) >= plans.MAX_BLOCKS:
        return None
    return Step(ADD, f"plan.{plan['id']}.blocks", ",".join([*(b["id"] for b in plan["blocks"]), plans.new_id(plan)]), "plan_add")


def gone_step(s: Settings) -> Optional[Step]:
    plan = plans.active(s)
    return Step(GONE, f"plan.{plan['id']}.gone", True, "plan_gone") if plan is not None and len(s.plans) > 1 else None


def plan_choices(t: Tr, s: Settings) -> tuple:
    """The saved plans, then what a new one can start from."""
    seen: dict[str, int] = {}
    out = []
    for plan in s.plans:
        text = plans.name(t, plan, s)
        seen[text] = seen.get(text, 0) + 1
        out.append((plan["id"], "=" + (text if seen[text] == 1 else f"{text} #{seen[text]}")))
    return (*out, *_new_choices(s)) if len(s.plans) < plans.MAX_PLANS else tuple(out)


def head(t: Tr, s: Settings) -> tuple:
    """Which plan this is."""
    plan = plans.active(s)
    if plan is None:
        return ()
    return (PlanField(ACTIVE, sf.CHOICE, "plan_which", "plan_which_hint", choices=plan_choices(t, s), start=plan["id"]),
            PlanField(f"plan.{plan['id']}.name", sf.TEXT, "plan_name", clean=pl.clean_name, start=""))


def sorting(s: Settings) -> tuple:
    """What counts as paid, once a block asks for it."""
    plan = plans.active(s)
    if plan is None or not any(b["games"] in (plans.PAID, plans.FREE) for b in plan["blocks"]):
        return ()
    sides = tuple((g, "pl_group_" + g) for g in pl.GROUPS)
    return tuple(PlanField(f"plan.{plan['id']}.{name}", sf.CHOICE, "pl_" + name, "pl_unknown_hint" if name == "unknown" else "",
                           choices=sides, start=plans.PLAN[name]) for name in ("unknown", "family"))


def run_group(t: Tr, s: Settings) -> Group:
    """The whole Playtime page as one page of settings, as the phones show it."""
    usual = sf.group("run")
    if plans.active(s) is None:
        return usual
    sections = [Section("plan_title", (*head(t, s), *filter(None, (gone_step(s),))), "plan_hint")]
    for block in blocks(t, s):
        sections.append(Section("=" + block.title, (*block.basic, *block.steps)))
        sections.append(Section("=" + block.title, block.more, advanced=True))
    step = add_step(s)
    if step is not None:
        sections.append(Section(items=(step, *((sf.Part("plan_dice", ("plan_roll",)),) if plans.uses_dice(s) else ()))))
    if (sides := sorting(s)):
        sections.append(Section("plan_sides", sides, advanced=True))
    return Group(usual.key, usual.title, usual.icon, (*sections, *usual.sections), usual.hint)
