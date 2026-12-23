"""Auto rules of the collections in plain words. No window needed; both interfaces use it."""
from __future__ import annotations

from typing import Any, Callable

from . import collection_rules as cr
from .protondb import TIERS

# condition field -> text; the rest is "cr_f_<field>"
FIELD_TEXT = {"kind": "ss_col_kind", "tag": "ss_col_tags", "platform": "ss_col_platforms", "deck": "ss_sort_deck",
              "reviews": "ss_sort_reviews", "votes": "ss_sort_votes", "price": "ss_sort_price", "f2p": "ss_f2p_short",
              "cards": "ss_col_cards", "name": "ss_sort_name", "dev": "ss_sort_dev", "pub": "ss_sort_pub",
              "installed": "coll_installed", "free_license": "coll_kind_free", "proton": "ss_sort_proton"}
SPLIT_TEXT = {"": "cr_split_none", "genre": "cr_f_genre", "reviews": "cr_tpl_levels", "kind": "ss_col_kind",
              "year": "cr_f_year", "dev": "ss_sort_dev", "deck": "ss_sort_deck", "beat": "cr_f_beat", "proton": "ss_sort_proton"}
OP_TEXT = {"<|": "cr_op_less_none", "is": "cr_op_is", "not": "cr_op_not", "has": "cr_op_has", "hasnot": "cr_op_hasnot",
           "yes": "cr_op_yes", "no": "cr_op_no"}
OP_SIGN = {">=": "≥", "<=": "≤", "=": "="}
CHOICES: dict[str, tuple] = {"kind": cr.KIND_VALUES, "platform": cr.PLATFORM_VALUES, "deck": cr.DECK_VALUES,
                             "proton": TIERS, "genre": tuple(cr.GENRES)}      # values picked from a list instead of typed


class RuleText:
    """``t``: translator, ``tags``: gives the current :class:`store_search.TagNames`."""

    def __init__(self, t: Callable[..., str], tags: Callable[[], Any]) -> None:
        self.t, self.tags = t, tags

    def field(self, name: str) -> str:
        return "VR" if name == "vr" else self.t(FIELD_TEXT.get(name, f"cr_f_{name}"))

    def split(self, split: str) -> str:
        return self.t(SPLIT_TEXT.get(split, f"cr_split_{split}"))

    def op(self, op: str) -> str:
        return OP_SIGN[op] if op in OP_SIGN else self.t(OP_TEXT[op])

    def tag(self, tagid: int) -> str:
        return self.tags().tags.get(tagid) or cr.GENRES.get(tagid) or f"#{tagid}"

    def value(self, name: str, value: Any) -> str:
        if name == "kind":
            return self.t(f"ss_row_kind_{value}")
        if name == "platform":
            return self.t(f"ss_plat_{value}")
        if name == "deck":
            return self.t(f"cr_deck_{value}")
        if name == "proton":
            return self.t(f"proton_{value}")
        return self.tags().cat_name(value) if name == "cat" else self.tag(value)

    def label(self, key: str) -> str:
        """Names of the part collections (see ``cr.split_keys``)."""
        if key.startswith("pt_"):
            return self.t(f"coll_{key}")
        if key.startswith("proton_"):
            return self.t(key)
        if key == "kind_no_store":
            return self.t("ss_row_kind_no_store")
        if key.startswith("kind_") and key != "kind_other":
            return self.t(f"ss_{key}")
        return self.t(f"cr_{key}")

    def cond(self, cond: dict) -> str:
        name, op, value = cond["f"], cond["op"], cond["v"]
        field, typ = self.field(name), cr.FIELDS[name]
        if typ == cr.NUMBER:
            return f"{field} {self.op(op)} " + (f"{value:g}" if isinstance(value, float) else str(value))
        if typ == cr.FLAG:
            return f"{field}: {self.op(op)}"
        if typ == cr.CHOICE:
            value = ", ".join(self.value(name, v) for v in value)
        return f"{field} {self.op(op)} {value or '…'}"

    def rule(self, rule: dict) -> str:
        joint = "  +  " if rule["match"] == "all" else "  /  "
        parts = [joint.join(self.cond(c) for c in rule["conds"]) or self.t("cr_no_conds")]
        if rule["split"]:
            parts.append(f"{self.t('cr_split')} {self.split(rule['split'])}")
        if rule["limit"]:
            parts.append(f"{self.t('cr_limit')} {rule['limit']}")
        return " · ".join(parts)

    # -- typed values ----------------------------------------------------------------------------
    def typed(self, name: str, value: Any) -> str:
        """A value the way it stands in a text box."""
        if name in cr.ID_FIELDS:
            names = [(v, self.value(name, v)) for v in value or ()]
            return ", ".join(f"#{v}" if "," in text else text for v, text in names)
        return "" if value is None else f"{value:g}" if isinstance(value, float) else str(value)

    def read_ids(self, name: str, text: str) -> list[int] | None:
        """Typed tag or feature names -> their numbers; ``None`` if one word is unknown."""
        find = self.tags().find_cats if name == "cat" else self.tags().find_tags
        found = [find(word) for word in text.split(",") if word.strip()]
        return sorted(set().union(*found)) if all(found) else None
