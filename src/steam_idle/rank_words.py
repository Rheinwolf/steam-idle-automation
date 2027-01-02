"""The sentences and rows of the rank hunter (no window code in here)."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Optional

from . import rank_digits, rank_hunter as rh, rank_list, stats_dashboard
from .ach_reach import Table
from .eta import format_eta_duration
from .i18n import decimal_comma, right_to_left
from .rank_engine import View, Views
from .rank_places import Gain, Places

REFRESH_SECONDS = 60.0      # read again this often, count every second in between
CLOCK_PARTS = {"seconds": 4, "minutes": 3, "days": 1}
FAR_DAYS = 365 * 500        # no calendar date beyond this, it would only be a joke


TABLE_HEAD = ("hours", "games", "running", "pace", "goal", "time")


def live_total(report: rh.Report, running: int, seconds: float) -> float:
    return report.total + running * max(0.0, seconds) / 3600


@dataclass(frozen=True)
class Board:
    """The list of places and goals as text."""

    head: tuple[str, ...] = ()
    lines: tuple[tuple[str, ...], ...] = ()
    goals: frozenset[int] = frozenset()     # lines that are a goal in hours
    beyond: frozenset[int] = frozenset()    # lines the games are not enough for
    hours: int = 0                          # the column with the hours


class Words:
    def __init__(self, t: Callable[..., str]) -> None:
        self.t, self.german = t, decimal_comma(t.language)
        self.decimals, self.split = 3, True     # of the total that counts live (settings rank_decimals, rank_split)

    def hours(self, value: float, digits: Optional[int] = None) -> str:
        return stats_dashboard.hours_text(value, self.german, digits)

    def total(self, report: rh.Report, running: int, seconds: float) -> tuple[str, str]:
        """The big number and the line below it for everything finer than a second."""
        if self.decimals <= rank_digits.PLAIN:
            return self.hours(live_total(report, running, seconds), self.decimals), ""
        ns = rank_digits.nanoseconds(report.total, running, seconds)
        if not self.split:
            whole, digits = self.number(ns // rank_digits.HOUR), rank_digits.fraction(ns, self.decimals)
            return f"{whole}{',' if self.german else '.'}{digits} h", ""
        hours, clock, small = rank_digits.split(ns, self.decimals, rank_digits.made_up(running))
        return f"{self.number(hours)} h · {clock}", small

    def clock(self, seconds: float, shown: int = 4) -> str:
        """"3 days · 21 h · 47 min · 49 s", written like the total. ``shown``: how many of the four."""
        days, *rest = rh.clock_parts(seconds)
        parts = [self.t("rk_day") if days == 1 else self.t("rk_days", n=self.number(days))] if days or shown == 1 else []
        if right_to_left(self.t.language) and parts:
            parts = [f"\u2067{parts[0]}\u2069"]        # keeps the Arabic word from turning the rest around
        return " · ".join([*parts, *(f"{n:02d} {unit}" for n, unit in zip(rest[:shown - 1], ("h", "min", "s")))])

    def days(self, report: rh.Report, running: int, seconds: float, how: str) -> str:
        """The same total once more in days, with "=" and "in total" so that nobody adds it to the hours."""
        if how == "off":
            return ""
        whole = rank_digits.nanoseconds(report.total, running, seconds) // 1_000_000_000
        if how == "split":
            return self.t("rk_total_days", time=self.clock(whole))
        tenths = whole // 8640          # never rounded up
        number = f"{self.number(tenths // 10)}{',' if self.german else '.'}{tenths % 10}"
        return self.t("rk_total_days", time=self.t("rk_days", n=number))

    def goal(self, goal: rh.Goal) -> str:
        name = f"#{goal.place} {goal.name}" if goal.place else goal.name
        return f"{name} ({self.hours(goal.hours)})" if name else self.hours(goal.hours)

    def until(self, r: rh.Report) -> str:
        return self.t("rk_until", goal=self.goal(r.next.goal)) if r.next else self.t("rk_all_reached")

    def far(self, r: rh.Report, total: float, hours: int) -> Optional[tuple[str, rh.Goal]]:
        """Heading and goal of the second countdown; None when it is off, reached or the next goal anyway."""
        if hours <= total or r.next and r.next.goal.hours == hours:
            return None
        goal = rh.Goal(float(hours))
        beyond = r.limit is not None and hours > r.limit
        return ("⚠ " if beyond else "") + self.t("rk_until", goal=self.goal(goal)), goal

    def way(self, r: rh.Report, total: float) -> tuple[float, str, str, str]:
        """(share of the way to the next goal, the last goal, percent, the next goal)."""
        goal = r.next.goal
        span = goal.hours - r.reached
        share = max(0.0, min(1.0, (total - r.reached) / span)) if span > 0 else 1.0
        percent = f"{int(share * 1000) / 10:.1f} %"
        return (share, self.hours(r.reached), percent.replace(".", ",") if self.german else percent,
                self.hours(goal.hours))

    def pace(self, r: rh.Report, running: int) -> str:
        t = self.t
        source = t("rk_src_" + r.pace.source, span=format_eta_duration(t, r.pace.span_hours * 3600),
                   n=round(r.pace.per_day / 24))
        return " ".join((t("rk_now", n=running) if running else t("rk_still"),
                         t("rk_pace", hours=self.hours(r.pace.per_day), source=source)))

    def limit(self, r: rh.Report) -> str:
        first = next((x for x in r.steps if x.beyond), None)
        if first is None or r.limit is None:
            return ""
        text = self.t("rk_limit", hours=self.hours(r.limit))
        if r.target > 0:
            text += " " + self.t("rk_limit_target", goal=self.goal(first.goal), target=self.hours(r.target))
        return text

    def place(self, number: int) -> str:
        return "#" + (f"{number:,}".replace(",", ".") if self.german else f"{number:,}")

    def ladder(self, s, error: str, ladder: Optional[rh.Ladder], when: Callable[[float], str]) -> str:
        """The line about Steam Ladder. ``when``: a time stamp as text."""
        if not s.rank_ladder:
            return ""
        if not s.ladder_key.strip():
            return self.t("rk_ladder_no_key")
        if error:
            return self.t("rk_err_" + error)
        return self.t("rk_ladder_state", when=when(ladder.at), hours=self.hours(ladder.hours)) if ladder else ""

    def gap(self, hours: float) -> str:
        """"+1,234.0 h" = so much more than the own hours."""
        return ("+" if hours > 0 else "\u2212" if hours < 0 else "") + self.hours(abs(hours))

    def ladder_limit(self, requests: int) -> str:
        return self.t("rk_ladder_limit", n=self.number(requests), most=self.number(rh.MOST_REQUESTS))

    def ladder_again(self, wait: float, fresh_at: float, now: float, clock: Callable[[float], str]) -> str:
        """The line next to the button: when it works again, else when new hours are possible. ``clock``: a time stamp as a time."""
        if wait > rh.PAUSE_SECONDS:
            return self.t("rk_ladder_wait", when=clock(now + wait))
        return self.t("rk_ladder_fresh", when=clock(fresh_at)) if fresh_at > now else ""

    def gain(self, g: Optional[Gain], day: Callable[[float], str]) -> str:
        """"▲ 132 since yesterday's date". ``day``: a time stamp as a date."""
        if g is None:
            return ""
        key = "rk_place_up" if g.places > 0 else "rk_place_down" if g.places < 0 else "rk_place_same"
        return self.t(key, n=self.number(abs(g.places)), when=day(g.since))

    def places_note(self, p: Optional[Places], ladder: Optional[rh.Ladder], day: Callable[[float], str]) -> str:
        """Where the numbers of the table come from, and why nobody has a name there."""
        if p is None or not p.spots:
            return ""
        note = self.t("rk_place_measured", when=day(p.measured)) if p.measured else self.t("rk_place_estimated")
        named = len(ladder.of(p.area).players) if ladder else 0
        return note + " " + self.t("rk_place_names", n=self.number(named)) if 0 < named < p.place else note

    def rank(self, total: float) -> tuple[str, str]:
        """The own title and where the next one starts."""
        n = rh.title_of(total)
        return self.t(f"rk_title_{n}"), (self.t("rk_next_rank", hours=self.hours(rh.TITLES[n + 1]))
                                         if n + 1 < len(rh.TITLES) else self.t("rk_top_rank"))

    def number(self, n: int) -> str:
        return f"{n:,}".replace(",", ".") if self.german else f"{n:,}"

    def _view(self, name: str, v: View, seconds: float) -> tuple[str, ...]:
        r, total = v.report, live_total(v.report, v.running, seconds)
        left = r.seconds_to(r.next.goal, total) if r.next else None
        return (self.t("rank_view_" + name), self.hours(total, min(self.decimals, rank_digits.PLAIN)), self.number(v.games),
                self.number(v.running), self.hours(r.pace.per_day), self.hours(r.next.goal.hours) if r.next else "–",
                format_eta_duration(self.t, left) if left is not None else "–")

    def table(self, views: Views, seconds: float) -> Table:
        """The whole library, the paid games and those that count for Steam below each other, with the total of this very second."""
        t, prices = self.t, views.prices
        rows, notes = [self._view("all", views.all, seconds)], []
        if views.paid is None:
            rows.append((t("rank_view_paid"), t("rk_no_prices"), *[""] * (len(TABLE_HEAD) - 1)))
        else:
            rows.append(self._view("paid", views.paid, seconds))
            if prices.unasked:
                notes.append(t("rk_note_unasked", n=self.number(prices.unasked)))
            if prices.unsold:
                notes.append(t("rk_note_unsold", n=self.number(prices.unsold), hours=self.hours(prices.unsold_hours)))
        if views.known is None:
            rows.append((t("rank_view_known"), *["–"] * len(TABLE_HEAD)))
            notes.append(t("rk_not_checked"))
        else:
            rows.append(self._view("known", views.known, seconds))
            if views.steam.learning:
                notes.append(t("rk_note_learning", n=self.number(views.steam.learning), hours=self.hours(views.steam.learning_hours)))
            if views.steam.unchecked:
                notes.append(t("rk_note_unchecked", n=self.number(views.steam.unchecked)))
        return Table(("", *(t("rk_col_" + key) for key in TABLE_HEAD)), tuple(rows), tuple(notes))

    def list(self, r: rh.Report, date: Callable[[int], str]) -> Board:
        """Places and goals in one list. ``date``: the day in so many days as text."""
        rows, t = rank_list.rows(r), self.t
        if not rows:
            return Board()
        ranked = any(x.place for x in rows)
        head = [t("rk_col_" + key) for key in (("rank", "hours", "ahead") if ranked else ("hours",))]
        head += [t("rk_col_" + key) for key in ("missing", "time", "date")]
        lines = []
        for x in rows:
            about = "" if x.known else "≈ "
            hours = "–" if x.hours is None else about + self.hours(x.hours)
            line = [f"{x.name} ({hours})" if x.name else hours]
            if ranked:
                place = (("≈ " if x.goal else "") + self.place(x.place) + (f"  {x.player}" if x.player else "")) if x.place else "–"
                line = [place, *line, self.number(x.ahead) if x.place and x.ahead else "–"]
            line += ["–" if x.missing is None else about + self.hours(x.missing),
                     "–" if x.missing is None else t("rk_never") if x.days is None else about + format_eta_duration(t, x.days * 86400),
                     "–" if x.days is None or x.days > FAR_DAYS else date(round(x.days))]
            lines.append(tuple(line))
        return Board(tuple(head), tuple(lines), frozenset(i for i, x in enumerate(rows) if x.goal),
                     frozenset(i for i, x in enumerate(rows) if x.beyond), 1 if ranked else 0)
