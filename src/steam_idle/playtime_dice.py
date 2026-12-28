"""Playtimes that look as if somebody had really played (v3.1.7): "every game gets x to y hours".

Real playtimes are not spread evenly: most games stay near the lower end and only a few get hundreds of hours. A small
neural network has learned that from about three million played games of a public research data set, together with a table
of the usual playtime of 4,623 games. Both lie in ``playtime_net.json`` beside this file, so nothing is asked on the
internet and nothing is learned here; :func:`hours` only works the network out (two layers of 16, plain Python).

The network answers: "a player who is further than ``place`` (0..1) of all players of a game with this usual playtime has
how many hours?" Every game gets its place **once**, from the random numbers of the operating system, and keeps it in
``playtime_dice.json``. The place is remembered, not the hours. So another x or y only moves the targets, and the game that
was meant to be the favourite stays the favourite. ``pick`` is a second number for "only … % of the games".
"""
from __future__ import annotations

import hashlib
import json
import math
import secrets
import statistics
import threading
from pathlib import Path
from typing import Any, Iterable, Mapping, Optional

from . import config as cfg, safe_store

NET_FILE = Path(__file__).with_name("playtime_net.json")
FILE_NAME = "playtime_dice.json"
SIZE = 16                       # neurons of each layer
LOW, HIGH = 1 / 60, 1_000_000.0       # hours; Steam counts whole minutes
FAR = 60.0                      # as far out as a place can be, in logits
STEPS = 44                      # halvings when hours are turned back into a place
FEW = 8                         # so many games with both numbers are needed to translate playthrough times
_BITS = 2 ** 53


class Net:
    """The trained network and the table of usual playtimes."""

    def __init__(self, raw: Mapping[str, Any]) -> None:
        net = raw["net"]
        self.a, self.b, self.c, self.d, self.e = net["a"], net["b"], net["c"], net["d"], net["e"]
        self.f, self.g, self.m, self.s, self.y = net["f"], net["g"], net["m"], net["s"], net["y"]
        self.low, self.high = net["typical"]
        self.usual: list[float] = raw["usual"]
        self.typical: dict[int, float] = {}
        appid = 0
        for step, minutes in zip(raw["ids"], raw["minutes"]):
            appid += step
            self.typical[appid] = minutes / 60
        self._edges: dict[tuple[float, float], float] = {}

    def log_hours(self, z: float, t: float) -> float:
        """ln(hours) for the place ``z`` (as logit) in a game whose usual playtime is exp(``t``) hours."""
        x0, x1 = (z - self.m[0]) / self.s[0], (t - self.m[1]) / self.s[1]
        a, c, tanh = self.a, self.c, math.tanh
        one = [tanh(x0 * a[j] + x1 * a[SIZE + j] + self.b[j]) for j in range(SIZE)]
        two = [tanh(sum(one[i] * c[i * SIZE + j] for i in range(SIZE)) + self.d[j]) for j in range(SIZE)]
        return (sum(v * w for v, w in zip(two, self.e)) + self.f + x0 * self.g[0] + x1 * self.g[1]) * self.y[1] + self.y[0]

    def beyond(self, hours: float, t: float) -> float:
        """The share of players with more than ``hours``: the network turned round. More hours are never less rare."""
        key = (hours, t)
        found = self._edges.get(key)
        if found is None:
            want, low, high = math.log(hours), -FAR, FAR
            for _ in range(STEPS):
                mid = (low + high) / 2
                if self.log_hours(mid, t) < want:
                    low = mid
                else:
                    high = mid
            if len(self._edges) > 4096:
                self._edges.clear()
            found = self._edges[key] = 1 / (1 + math.exp((low + high) / 2))
        return found

    def draw(self, place: float, low: float, high: float, usual: float) -> float:
        """Hours between ``low`` and ``high`` for this place, as players of such a game have them."""
        t = round(min(self.high, max(self.low, math.log(max(usual, LOW)))) * 20) / 20       # few steps: the edges are kept
        top, end = self.beyond(low, t), self.beyond(high, t)
        rest = end + (1 - min(max(place, 0.0), 1 - 1e-12)) * (top - end)
        if not 0 < rest < 1:
            return low
        return min(high, max(low, math.exp(self.log_hours(math.log1p(-rest) - math.log(rest), t))))


_net: Optional[Net] = None
_lock = threading.Lock()


def net() -> Net:
    global _net
    with _lock:
        if _net is None:
            _net = Net(json.loads(NET_FILE.read_text(encoding="utf-8")))
        return _net


# -- the usual playtime of a game ---------------------------------------------------------------------
_beat: dict[int, float] = {}        # AppID -> usual playtime guessed from how long people need to finish it


def learn_beat(times: Mapping[int, float]) -> None:
    """Playthrough times the program knows (``beat_times``). How they translate into usual playtimes is read off the
    games that have both numbers, and only used when there are enough of them."""
    global _beat
    table = net().typical
    both = [table[a] / h for a, h in times.items() if h > 0 and a in table]
    share = statistics.median(both) if len(both) >= FEW else 0.0
    _beat = {a: h * share for a, h in times.items() if h > 0 and a not in table} if share > 0 else {}


def usual_hours(appid: int) -> float:
    """What players of this game usually have. For a game nobody knows it is the number of some other game, always the same."""
    known = net()
    if appid in known.typical:
        return known.typical[appid]
    if appid in _beat:
        return _beat[appid]
    digest = hashlib.blake2b(f"usual:{appid}".encode("ascii"), digest_size=4).digest()
    return known.usual[int.from_bytes(digest, "big") % len(known.usual)]


# -- the dice ------------------------------------------------------------------------------------------
def _throw() -> float:
    return secrets.randbits(53) / _BITS


class Dice:
    """The places of all games, kept in a file. Every game is rolled when somebody asks for it the first time."""

    def __init__(self, path: Path) -> None:
        self.path = path
        self._lock = threading.Lock()
        self._places: dict[int, tuple[float, float]] = {}
        self._new = False
        for key, value in _read(path).items():
            try:
                place, pick = float(value[0]), float(value[1])
                if 0 <= place <= 1 and 0 <= pick <= 1:
                    self._places[int(key)] = (place, pick)
            except (TypeError, ValueError, IndexError, KeyError):
                continue

    def of(self, appid: int) -> tuple[float, float]:
        found = self._places.get(appid)
        if found is None:
            with self._lock:
                found = self._places.setdefault(appid, (_throw(), _throw()))
                self._new = True
        return found

    def again(self, appids: Optional[Iterable[int]] = None) -> None:
        """Roll again, for these games or for all."""
        with self._lock:
            for appid in list(self._places) if appids is None else appids:
                self._places.pop(appid, None)
            self._new = True
        self.save()

    def save(self) -> None:
        """Only when something was rolled; a file that cannot be written costs nothing but the memory of it."""
        with self._lock:
            if not self._new:
                return
            self._new = False
            text = json.dumps({"games": {str(a): [round(p, 9), round(q, 9)] for a, (p, q) in sorted(self._places.items())}},
                              separators=(",", ":"))
        try:
            safe_store.atomic_write_text(self.path, text, keep_backup=False)
        except OSError:
            self._new = True


def _read(path: Path) -> Mapping[str, Any]:
    raw = safe_store.read_json(path, {}, expect=dict)      # not there yet: {}
    games = raw.get("games")
    return games if isinstance(games, dict) else {}


_dice: Optional[Dice] = None


def forget() -> None:
    """The file is another one now (another account): read it again."""
    global _dice
    _dice = None


def dice() -> Dice:
    """The dice of this program folder."""
    global _dice
    path = cfg.DATA_DIR / FILE_NAME
    if _dice is None or _dice.path != path:
        _dice = Dice(path)
    return _dice


_drawn: dict[tuple, float] = {}     # a library asks for the same numbers every second


def hours(appid: int, low: float, high: float) -> float:
    """The target of this game between ``low`` and ``high`` hours, in whole minutes."""
    low, high = max(LOW, min(low, high)), min(HIGH, max(low, high, LOW))
    if high - low < 1 / 60:
        return round(low * 60) / 60
    place, usual = dice().of(appid)[0], usual_hours(appid)
    key = (place, low, high, usual)
    found = _drawn.get(key)
    if found is None:
        if len(_drawn) > 100_000:
            _drawn.clear()
        found = _drawn[key] = min(high, max(low, round(net().draw(place, low, high, usual) * 60) / 60))
    return found


def picked(appid: int, percent: float) -> bool:
    """Does this game belong to the ``percent`` of the games that take part?"""
    return percent >= 100 or dice().of(appid)[1] * 100 < percent
