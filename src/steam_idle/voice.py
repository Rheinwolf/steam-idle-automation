"""Understands what somebody said to the phone (v3.1.1): "start Buckshot Roulette", "stop everything".

The phone only listens, shows and asks; the sentence is understood here, where the whole library is. Nothing is carried
out: the answer says what was meant, how sure that is and which games come into question. Then the phone uses the actions
it already knows. Words: :mod:`steam_idle.voice_words`. Contract: ``docs/REMOTE_API.md``.
"""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass
from difflib import SequenceMatcher
from functools import lru_cache
from typing import Any, Iterable, Optional

from . import hidden_games
from .voice_words import WORDS, language

MAX_TEXT = 200
MAX_GAMES = 5
MAX_HINTS = 100             # Apple's speech recognition takes no more names than that
FOUND, SURE, LEAD = 0.62, 0.85, 0.05        # a game counts · is certain · is that far ahead of the next one
SLOTS = 32
PARTS = ("playtime", "achievements", "free")
_VERBS = ("start", "stop", "open")
_ARTICLES = {"the", "a", "an", "der", "die", "das", "le", "la", "les", "el", "los", "las", "il", "lo", "gli", "o", "os", "as", "de", "het"}
_ROMAN = {"ii": "2", "iii": "3", "iv": "4", "v": "5", "vi": "6", "vii": "7", "viii": "8", "ix": "9", "x": "10", "xi": "11",
          "xii": "12", "xiii": "13", "xiv": "14", "xv": "15", "xvi": "16"}
_LETTERS = str.maketrans({"ı": "i", "ł": "l", "ø": "o", "đ": "d", "æ": "ae", "œ": "oe", "ى": "ي", "ة": "ه", "™": " ", "®": " ", "©": " "})
_MARKS = re.compile("[\u0300-\u036f\u0610-\u061a\u064b-\u065f\u0670\u0640]")
_NO_SPACES = re.compile("[\u0e00-\u0eff\u1100-\u11ff\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]")       # scripts whose words touch each other


def plain(text: str) -> str:
    """Lower case, no accents, no punctuation, single spaces."""
    text = unicodedata.normalize("NFKD", text.translate(_LETTERS)).casefold().translate(_LETTERS)
    text = unicodedata.normalize("NFC", _MARKS.sub("", text))
    text = re.sub("['’‘`´]", "", text)
    return " ".join("".join(c if c.isalnum() or unicodedata.category(c) in ("Mn", "Mc") else " " for c in text).split())


# -- words --------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class _Table:
    words: dict[str, tuple[str, ...]]               # meaning -> phrases, the longest first
    around: tuple[tuple[str, str, str], ...]        # verb, what stands before, what stands after
    numbers: dict[str, int]


@lru_cache(maxsize=None)
def _table(lang: str) -> _Table:
    tables = [WORDS[lang]] + ([WORDS["en"]] if lang != "en" else [])

    def phrases(name: str) -> tuple[str, ...]:
        return tuple(sorted({plain(p) for t in tables for p in t.get(name, ())} - {""}, key=lambda p: (-len(p), p)))

    names = {n for t in tables for n in t} - {"on", "off", "numbers"}
    around = [(verb, *(plain(x) for x in pair.split("|"))) for t in tables for key, verb in (("on", "start"), ("off", "stop"))
              for pair in t.get(key, ())]
    numbers = {plain(w): i for t in reversed(tables) for i, same in enumerate(t["numbers"], 1) for w in same.split("|")}
    return _Table({n: phrases(n) for n in names}, tuple(sorted(around, key=lambda a: -len(a[1] + a[2]))), numbers)


def _starts(text: str, phrase: str) -> bool:
    return text.startswith(phrase) and (len(text) == len(phrase) or text[len(phrase)] == " " or bool(_NO_SPACES.search(phrase)))


def _ends(text: str, phrase: str) -> bool:
    return text.endswith(phrase) and (len(text) == len(phrase) or text[-len(phrase) - 1] == " " or bool(_NO_SPACES.search(phrase)))


def _trim(text: str, fill: Iterable[str]) -> str:
    """Without the polite words at both ends."""
    fill, before = tuple(fill), None
    while before != text:
        before = text
        for p in fill:
            if _starts(text, p):
                text = text[len(p):].strip()
            if _ends(text, p):
                text = text[:len(text) - len(p)].strip()
    return text


def _without(text: str, phrases: Iterable[str]) -> tuple[str, bool]:
    """The text without these phrases, wherever they stand; was there one?"""
    found = False
    for p in phrases:
        new = text.replace(p, " ") if _NO_SPACES.search(p) else re.sub(rf"(?<!\S){re.escape(p)}(?!\S)", " ", text)
        if new != text:
            text, found = " ".join(new.split()), True
    return text, found


def _about(rest: str, table: _Table) -> str:
    """``all``, a part of the program or "" – only if nothing else is left over, else it is the name of a game."""
    words = table.words
    for name in (*PARTS, "all"):
        left, found = _without(rest, words[name])
        if found:
            left, _ = _without(left, words["all"])
            if not _without(left, words["fill"])[0]:
                return name
    return ""


def _number(text: str, table: _Table) -> tuple[Optional[int], str]:
    """The only number in the text and the text without it."""
    found = [int(x) for x in re.findall(r"\d+", text)]
    rest = " ".join(re.sub(r"\d+", " ", text).split())
    if not found:
        rest = re.sub(r"(?<=\S)(টি|টা)(?!\S)", r" \1", rest)             # Bengali writes the counting word on to the number
        for word, n in sorted(table.numbers.items(), key=lambda x: -len(x[0])):
            left, hit = _without(rest, (word,))
            if hit:
                return n, left
    return (found[0], rest) if len(found) == 1 else (None, text)


# -- games --------------------------------------------------------------------------------------------------

@lru_cache(maxsize=40000)
def _key(name: str) -> str:
    """The name the way it is compared: Roman numbers are numbers."""
    first, *more = plain(name).split() or [""]
    return " ".join([first, *(_ROMAN.get(w, w) for w in more)])


@lru_cache(maxsize=40000)
def _forms(name: str) -> tuple[tuple[str, float], ...]:
    """The name without spaces, whole and shortened: "The Witcher 3: Wild Hunt" is also "Witcher 3"."""
    out: dict[str, float] = {}
    for text, worth in ((name, 1.0), (re.split(r"\s*:\s*|\s+[-–—]\s+", name)[0], 0.97)):
        words = _key(text).split()
        for part, less in ((words, 0.0), (words[1:] if words and words[0] in _ARTICLES else [], 0.01)):
            if part:
                out.setdefault("".join(part), worth - less)
    return tuple(out.items())


@lru_cache(maxsize=40000)
def _initials(name: str) -> str:
    """ "Grand Theft Auto V" -> "gta5"."""
    words = _key(name).split()
    return "".join(w if w.isdigit() else w[0] for w in words) if len(words) > 1 else ""


def _spoken(text: str, table: _Table) -> str:
    return " ".join(str(table.numbers.get(w, w)) if i else w for i, w in enumerate(_key(text).split()))


def _match(asked: str, name: str, same: SequenceMatcher) -> float:
    """0 to 1: how well the words fit the name. ``same`` already holds the words without spaces."""
    tight = asked.replace(" ", "")
    best = 0.0
    for form, worth in _forms(name):
        if form == tight:
            return worth
        same.set_seq1(form)
        need = max(best, FOUND) / worth
        if same.real_quick_ratio() >= need and same.quick_ratio() >= need:
            best = max(best, same.ratio() * worth)
    if len(tight) > 1 and tight == _initials(name):
        best = max(best, 0.92)
    words, own = asked.split(), _key(name).split()
    if len(tight) > 2 and all(w in own for w in words):         # part of the name: "Isaac", "Hollow"
        best = max(best, (0.8 if own[:len(words)] == words else 0.72) + 0.15 * len(tight) / max(1, sum(map(len, own))))
    more = set(re.findall(r"\d+", asked)) - set(re.findall(r"\d+", _key(name)))
    return best - 0.12 if more else best        # Portal 3 is neither Portal nor Portal 2


def _state(snap: Any, appid: int) -> str:
    if appid in snap.playing or appid in snap.busy:
        return "running"
    return "excluded" if appid in hidden_games.left_alone(snap.settings) else "done" if appid in snap.done else ""


def find(asked: Iterable[str], snap: Any, table: _Table, running_first: bool = False) -> list[tuple[float, Any]]:
    """The best games for these ways to put it, the best one first."""
    scores: dict[int, float] = {}
    games = {g.appid: g for g in snap.games}
    active = snap.playing | snap.busy
    for text in {f(a) for a in asked for f in (_key, lambda x: _spoken(x, table))} - {""}:
        same = SequenceMatcher(autojunk=False)
        same.set_seq2(text.replace(" ", ""))
        for g in snap.games:
            score = _match(text, g.name, same)
            if score >= FOUND:
                scores[g.appid] = max(score, scores.get(g.appid, 0.0))
    return sorted(((s, games[a]) for a, s in scores.items()), key=lambda x: (
        -x[0] - (0.06 if running_first and x[1].appid in active else 0.0), -x[1].playtime_minutes, x[1].name))[:MAX_GAMES]


# -- the sentence --------------------------------------------------------------------------------------------

def _verbs(text: str, table: _Table) -> list[tuple[str, str]]:
    """Every verb at the start or the end, with what is left. A name may hold such a word too, so all of them count."""
    out: list[tuple[str, str]] = []
    for verb, before, after in table.around:
        if len(text) >= len(before) + len(after) and _starts(text, before) and _ends(text, after):
            out.append((verb, text[len(before):len(text) - len(after)].strip()))
    for p, verb in sorted(((p, v) for v in _VERBS for p in table.words[v]), key=lambda x: -len(x[0])):
        if _starts(text, p):
            out.append((verb, text[len(p):].strip()))
        if _ends(text, p):
            out.append((verb, text[:len(text) - len(p)].strip()))
    return list(dict.fromkeys(out))


def understand(heard: str, lang: str, snap: Any) -> dict:
    """Answer of ``GET /api/v1/voice?q=…``."""
    heard = " ".join(heard.split())[:MAX_TEXT]
    table = _table(language(lang))
    words = table.words
    whole = plain(heard)
    text = _trim(whole, words["fill"])
    doubt = _without(_without(whole, words["all"])[0], words["not"])[1]     # in Thai "everything" holds the letters of "do not"

    def answer(kind: str, sure: bool = True, games: Iterable[tuple[float, Any]] = (), **more: Any) -> dict:
        return {"ok": True, "heard": heard, "kind": kind, "sure": sure and not doubt, **more,
                "games": [{"appid": g.appid, "name": g.name, "state": _state(snap, g.appid)} for _s, g in games]}

    if not whole:
        return answer("unknown", False)
    for kind in ("status", "reload"):
        for p in words[kind]:
            if p in (whole, text) or (kind == "reload" and set(_without(text, words["fill"])[0].split()) == set(_without(p, words["fill"])[0].split())):
                return answer(kind)

    number, left = _number(text, table)
    if number is not None and not re.search(r"\d", text):          # "ایک ساتھ دس": the "one" in "at once" is no number
        bare_text, found = _without(text, words["slots"])
        number, left = _number(bare_text, table) if found else (number, left)
        left = f"{left} {words['slots'][0]}" if found else left
    if number is not None:
        left, found = _without(left, words["slots"])
        if found and not _without(_without(left, words["around"])[0], words["fill"])[0]:
            return answer("slots", 1 <= number <= SLOTS, value=max(1, min(SLOTS, number)))

    for phrase in words["unlock"]:              # a verb that only fits one part: "Erfolge freischalten"
        left, hits = text, []
        for piece in phrase.split():
            left, hit = _without(left, (piece,))
            hits.append(hit)
        if all(hits) and _about(left, table) == "achievements":
            exact = [x for x in find((text,), snap, table) if x[0] >= 1.0]
            return answer("start", not exact, exact, part="achievements")

    verbs = list(dict.fromkeys(_verbs(whole, table) + _verbs(text, table)))
    for verb, rest in verbs:                # first what the program itself can do: it leaves no word over
        about = _about(rest, table)
        rest = _trim(rest, words["fill"]) or about
        if verb == "open" or (rest and not about):
            continue
        exact = [x for x in find((rest,), snap, table) if x[0] >= 1.0] if rest else []       # there are games called "Everything"
        if about in PARTS:
            return answer(verb, not exact, exact, part=about)
        return answer("stop_all" if verb == "stop" else "start", bool(rest) and not exact, exact, **({} if verb == "stop" else {"part": "playtime"}))

    best: tuple[float, str, list] = (0.0, "", [])
    for verb, rest in verbs:
        games = find((rest, _trim(rest, words["fill"])), snap, table, verb == "stop")
        if games and games[0][0] > best[0] + 0.001:
            best = (games[0][0], verb, games)
    bare = find((whole, text), snap, table)
    if bare and bare[0][0] > best[0] + 0.03:         # the verb belongs to the name: "Don't Stop"
        best = (bare[0][0], "", bare)
    score, verb, games = best
    if not games:
        return answer("unknown", False)
    clear = score >= SURE and (len(games) == 1 or score - games[1][0] >= LEAD or (score >= 1.0 > games[1][0]))
    if verb == "open":
        return answer("open", clear, games)
    state = _state(snap, games[0][1].appid)
    note = "already" if verb and (state == "running") == (verb == "start") else "excluded" if state == "excluded" and verb != "stop" else ""
    return answer("game_stop" if verb == "stop" else "game_start", clear and bool(verb) and note != "excluded", games, note=note)


def hints(snap: Any) -> dict:
    """Answer without a sentence: names the speech recognition should expect, the running ones first."""
    active = snap.playing | snap.busy
    games = sorted(snap.games, key=lambda g: (g.appid not in active, -g.playtime_minutes, g.name))
    return {"ok": True, "hints": list(dict.fromkeys(g.name for g in games))[:MAX_HINTS]}


def answer(snap: Any, heard: str, lang: str) -> dict:
    snap.games = hidden_games.shown(snap.games, snap.settings, hidden_games.PHONE, snap.playing | snap.busy)      # v3.2.2
    return understand(heard, lang or snap.language, snap) if heard.strip() else hints(snap)
