"""What the pack list and the cart say (v4.5.4), the same in the classic and in the Qt window."""

from __future__ import annotations

import time
from typing import Any, Callable, Iterable, Optional

from . import bundles, cart, store_search as ss

ON, OFF = "☑", "☐"
POINT_LANGUAGES = frozenset({"en", "ja", "zh-CN", "zh-TW", "ko", "hi"})     # 0.99 €, everywhere else 0,99 €
WIDTHS = {"name": 306, "kind": 80, "games": 76, "new": 96, "price": 86, "per_game": 86, "per_new": 124, "discount": 72,
          "reviews": 92, "votes": 84, "ends": 104}
HEADS = {"name": "ss_col_name", "kind": "ss_col_kind", "games": "ss_kind_game", "price": "ss_col_price",
         "discount": "ss_col_discount", "reviews": "ss_col_reviews", "votes": "ss_col_votes",
         **{c: f"bd_col_{c}" for c in ("new", "per_game", "per_new", "ends")}}
MAX_NAMES = 12


def comma(t: Any) -> bool:
    return t.language not in POINT_LANGUAGES


def money(t: Any, cents: Optional[float]) -> str:
    return "" if cents is None else ss.fmt_price(round(cents), comma(t))


def day(stamp: float, clock: bool = False) -> str:
    return time.strftime("%Y-%m-%d %H:%M" if clock else "%Y-%m-%d", time.localtime(stamp)) if stamp > 0 else ""


def cell(t: Any, hit: bundles.Hit, column: str, number: Callable[[int], str]) -> str:
    p = hit.pack
    if column == "name":
        return p.name
    if column == "kind":
        return t(f"bd_kind_{p.kind}")
    if column in ("games", "new"):
        return number(p.games if column == "games" else hit.new)
    if column in ("price", "per_game", "per_new"):
        return money(t, {"price": p.price, "per_game": p.per_game, "per_new": hit.per_new}[column])
    if column == "discount":
        return f"-{p.discount} %" if p.discount else ""
    if column == "reviews":
        return f"{p.rv_pct} %" if p.rv_pct >= 0 else ""
    if column == "votes":
        return number(p.rv_count) if p.rv_count else ""
    return day(p.ends)


def content_text(t: Any, rows: Iterable[tuple[int, str, bool]], owned: Iterable[int]) -> str:
    """What is inside a pack; a check mark in front of what the person has."""
    mine = frozenset(owned)
    return "\n".join(f"{'✔' if appid in mine else '  '}  {name}" + ("" if game else f"  ({t('ss_row_kind_dlc')})")
                     for appid, name, game in rows)


def mark_all_text(t: Any, settings: Any) -> str:
    return f"{t('cart_mark_all')} (≤ {settings.cart_max_items})"


def error_text(t: Any, exc: BaseException) -> str:
    """A :class:`cart.CartError` in the person's words."""
    kind = exc.kind if isinstance(exc, cart.CartError) else cart.CHANGED
    detail = exc.detail if isinstance(exc, cart.CartError) else exc.__class__.__name__
    return t(f"cart_err_{kind}", error=detail)


def left_out_lines(t: Any, plan: cart.Plan, limit: int) -> list[str]:
    return [f"{mark.name} – {t('cart_why_' + why, n=limit)}" for mark, why in plan.left_out]


def plan_text(t: Any, plan: cart.Plan, limit: int) -> str:
    """The list to look at before anything goes into the cart."""
    dearer = {x.key for x in plan.dearer}
    out = [f"{money(t, x.price):>10}   {x.mark.name}" + (f"  ({t('cart_dearer')})" if x.key in dearer else "")
           for x in plan.lines]
    if plan.left_out:
        out += ["", t("cart_left_out"), *("   " + line for line in left_out_lines(t, plan, limit))]
    return "\n".join(out)


def result_text(t: Any, added: cart.Added) -> str:
    parts = []
    if added.done:
        parts.append(t("cart_done", n=len(added.done), sum=money(t, sum(x.price for x in added.done))))
    if added.missing:
        names = [x.mark.name for x in added.missing]
        parts.append(t("cart_missing", names=", ".join(names[:MAX_NAMES]) + (" …" if len(names) > MAX_NAMES else "")))
    return "\n".join(parts)


def cart_address(where: str) -> str:
    return {"browser": cart.CART_URL, "steam": cart.CART_IN_STEAM}.get(where, "")
