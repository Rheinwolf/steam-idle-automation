"""The lighting of the PC shows the same moving colours as the window (v2.0.9).

Off by default. The colours, the style and the lap time come from the running light of the window
(:mod:`qt_ui.designs`), so keyboard and window move together. Two ways lead to the devices:

* OpenRGB, when its SDK server runs on this PC (:mod:`rgb_openrgb`),
* Windows Dynamic Lighting (:mod:`rgb_windows`).

Nothing is installed and no driver is touched. Before the first picture the old lighting is noted
in ``rgb_restore.json``; it comes back when the option is switched off, when the program ends and,
after a crash, at the next start.
"""
from __future__ import annotations

import os
import threading
import time
from dataclasses import dataclass
from itertools import accumulate
from typing import Any, Callable, Optional

from . import config as cfg, safe_store
from .debug_log import dlog_debug, dlog_warn
from .qt_ui import designs
from .rgb_openrgb import PORT, Device, DevicesChanged, OpenRgb, RgbError

STATE_FILE = "rgb_restore.json"
REPORT_URL = "https://github.com/Rheinwolf/steam-idle-automation/blob/main/SUPPORT.md"

SOURCES = ("auto", "openrgb", "windows")
EFFECTS = ("app", *designs.GLOW_STYLES)
COLORS = ("app", *(c for c in designs.GLOW_COLORS if c != "custom"))
SPREADS = ("device", "chain", "same")
WHEN = ("always", "window", "games")

SWITCHES = {"rgb_sync": False, "rgb_reverse": False, "rgb_restore": True}
CHOICES = {"rgb_source": SOURCES, "rgb_effect": EFFECTS, "rgb_colors": COLORS, "rgb_spread": SPREADS, "rgb_when": WHEN}
LIMITS = {"rgb_brightness": (100, 5, 100), "rgb_seconds": (0, 0, 120), "rgb_fps": (30, 5, 60), "rgb_port": (PORT, 1, 65535)}

LOOK_AGAIN = 10.0        # seconds between two searches while nothing answers
KEEP_FRESH = 5.0         # a picture that does not change is sent again after this time
LUT = 720                # colour steps of one lap

OFF, SEARCHING, NOTHING, ON, WAITING = "off", "searching", "nothing", "on", "waiting"


def options_from(source: Any) -> dict[str, Any]:
    """All ``rgb_*`` settings, checked. ``source`` = Settings or a dict."""
    def get(key: str, default: Any) -> Any:
        return source.get(key, default) if isinstance(source, dict) else getattr(source, key, default)

    out: dict[str, Any] = {}
    for key, default in SWITCHES.items():
        value = get(key, default)
        out[key] = value if isinstance(value, bool) else default
    for key, allowed in CHOICES.items():
        value = get(key, allowed[0])
        out[key] = value if value in allowed else allowed[0]
    for key, (default, low, high) in LIMITS.items():
        try:
            value = int(float(get(key, default)))
        except (TypeError, ValueError, OverflowError):
            value = default
        out[key] = max(low, min(high, value))
    out["rgb_host"] = str(get("rgb_host", "") or "").strip() or "127.0.0.1"
    names = get("rgb_skip", None)
    out["rgb_skip"] = sorted({str(n).strip() for n in names if str(n).strip()}) if isinstance(names, (list, tuple)) else []
    return out


class Painter:
    """Turns a moment of the running light into colours for every LED."""

    def __init__(self, settings: Any, opts: dict[str, Any]) -> None:
        style = opts["rgb_effect"] if opts["rgb_effect"] != "app" else settings.qt_glow_style
        self.style = style if style in designs.GLOW_STYLES else "loop"
        colors = designs.glow_palette(settings, None if opts["rgb_colors"] == "app" else opts["rgb_colors"])
        try:
            tail = max(5, min(100, int(settings.qt_glow_tail))) / 100.0
        except (TypeError, ValueError):
            tail = 0.35
        light = opts["rgb_brightness"] / 100.0
        steps = []
        for i in range(LUT):
            r, g, b, alpha = designs.glow_color(self.style, colors, 0.0, i / LUT, tail)
            steps.append((r * alpha * light, g * alpha * light, b * alpha * light))
        # running sums over two laps: the average of any piece of a lap is one subtraction
        self.steps = steps
        self.sums = [[0.0, *accumulate(s[c] for s in steps + steps)] for c in range(3)]
        self.spread, self.mirror = opts["rgb_spread"], opts["rgb_reverse"]

    def _mean(self, start: float, width: float) -> tuple[int, int, int]:
        """Average colour from ``start`` over ``width`` laps. An LED is not a point: a comet that only
        jumped from lamp to lamp would stutter, this way every lamp fades in and out."""
        begin, length = (start % 1.0) * LUT, max(1.0, min(float(LUT), width * LUT))
        out = []
        for total in self.sums:
            def upto(x: float, total=total) -> float:
                i = min(int(x), 2 * LUT - 1)
                return total[i] + (total[i + 1] - total[i]) * (x - i)
            out.append(max(0, min(255, round((upto(begin + length) - upto(begin)) / length))))
        return out[0], out[1], out[2]

    def frame(self, leds: list[int], phase: float) -> list[bytes]:
        """R G B 0 for every LED of every device."""
        if self.style == "static":
            phase = 0.0
        if self.style == "pulse" or self.spread == "same":
            one = bytes((*self._mean(phase, 0.0), 0))
            return [one * n for n in leds]
        out, before, total = [], 0, sum(leds)
        for n in leds:
            count, offset = (total, before) if self.spread == "chain" else (n, 0)
            part = bytearray()
            for i in range(n):
                pos = (offset + i) / count
                if self.mirror:
                    pos = 1.0 - pos - 1.0 / count
                part += bytes((*self._mean(phase - pos - 1.0 / count, 1.0 / count), 0))
            out.append(bytes(part))
            before += n
        return out


@dataclass(frozen=True)
class Status:
    state: str = OFF
    source: str = ""                          # who drives the devices
    devices: tuple[tuple[str, str, int, bool], ...] = ()      # name, kind, LEDs, in use
    refused: tuple[str, ...] = ()             # found, but without a mode that spares the device
    error: str = ""


class RgbSync:
    """Runs on a thread of its own, which only exists while it is needed."""

    def __init__(self, settings: Callable[[], Any], tr: Callable[[], Callable[..., str]], *,
                 log: Callable[[str], None] = lambda _line: None, changed: Callable[[], None] = lambda: None,
                 games: Callable[[], bool] = lambda: True, phase: Callable[[], Optional[float]] = lambda: None,
                 blocked: Callable[[], bool] = lambda: False,
                 make: Optional[Callable[[str, dict], Any]] = None) -> None:
        self.settings, self.t, self.log, self.changed = settings, tr, log, changed
        self.games, self.phase, self.blocked = games, phase, blocked
        self.make = make or self._make
        self.front = True                     # the window is the active one; set by the window
        self.status = Status()
        self._wake, self._stop = threading.Event(), threading.Event()
        self._lock = threading.Lock()
        self._thread: Optional[threading.Thread] = None
        self._backend: Any = None
        self._taken: dict[str, Device] = {}
        self._own, self._last_phase, self._phase_at = 0.0, None, 0.0
        self._search_at = self._better_at = 0.0
        self._sent: dict[str, tuple[bytes, float]] = {}
        self._look: Any = None

    @staticmethod
    def _make(source: str, opts: dict) -> Any:
        if source == "openrgb":
            return OpenRgb(opts["rgb_host"], opts["rgb_port"])
        from .rgb_windows import WindowsLights
        return WindowsLights()

    # -- called by the window ----------------------------------------------------------------
    def options_changed(self) -> None:
        """Also the start: does nothing while the option is off and nothing has to be put back."""
        with self._lock:
            if self._stop.is_set():
                return
            self._search_at = 0.0
            self._wake.set()
            if self._thread is None and (options_from(self.settings())["rgb_sync"] or self._saved()):
                self._thread = threading.Thread(target=self._run, name="rgb-sync", daemon=True)
                self._thread.start()

    def close(self, wait: float = 3.0) -> None:
        """Puts the old lighting back and ends."""
        self._stop.set()
        self._wake.set()
        thread = self._thread
        if thread is not None:
            thread.join(wait)

    def lines(self) -> list[str]:
        t, st = self.t(), self.status
        if st.state == ON or st.state == WAITING:
            used = [d for d in st.devices if d[3]]
            out = [t("rgb_state_" + st.state, source=st.source, devices=len(used), leds=sum(d[2] for d in used))]
        else:
            out = [t("rgb_state_" + st.state)]
        if st.refused:
            out.append(t("rgb_refused", names=", ".join(st.refused)))
        return out

    # -- rgb_restore.json --------------------------------------------------------------------
    @staticmethod
    def _saved() -> dict[str, dict]:
        data = safe_store.read_json(cfg.DATA_DIR / STATE_FILE, {}, expect=dict)
        return {k: v for k, v in (data or {}).items() if isinstance(v, dict)}

    @staticmethod
    def _keep(saved: dict[str, dict]) -> None:
        try:
            if saved:
                safe_store.atomic_write_json(cfg.DATA_DIR / STATE_FILE, saved, keep_backup=False)
            else:
                os.unlink(safe_store.inside(cfg.DATA_DIR, STATE_FILE))
        except FileNotFoundError:
            pass
        except OSError as exc:
            dlog_warn("rgb", f"old lighting not noted: {exc.__class__.__name__}")

    # -- the thread --------------------------------------------------------------------------
    def _run(self) -> None:
        idle = False
        try:
            while not self._stop.is_set():
                self._wake.clear()
                opts = options_from(self.settings())
                try:
                    pause = self._step(opts)
                except DevicesChanged:
                    self._reread()
                    pause = 0.5
                except RgbError as exc:
                    dlog_debug("rgb", f"connection lost: {exc}")
                    self._drop()
                    pause = 0.5
                if pause is None:             # switched off and everything put back
                    with self._lock:
                        if not options_from(self.settings())["rgb_sync"]:
                            self._thread, idle = None, True
                            return
                    pause = 0.0
                self._wake.wait(pause)
        except Exception as exc:  # noqa: BLE001 - light is a bonus, it must never take anything down
            dlog_warn("rgb", f"{exc.__class__.__name__}: {exc}")
            with self._lock:
                self._thread = None
        finally:
            if not idle:
                try:
                    self._give_back(options_from(self.settings()))
                except (RgbError, ValueError) as exc:
                    dlog_debug("rgb", f"old lighting not put back: {exc}")
                self._drop()
                self._tell(Status(OFF))

    def _step(self, opts: dict[str, Any]) -> Optional[float]:
        now = time.monotonic()
        if not opts["rgb_sync"]:
            if not self._saved():
                return None
            if self._backend is None and not self._connect(opts, now, only_old=True):
                self._tell(Status(OFF))
                return LOOK_AGAIN
            self._give_back(opts)
            self._drop()
            self._tell(Status(OFF))
            return None
        if self._backend is None and not self._connect(opts, now):
            return max(0.1, self._search_at - time.monotonic())
        if self._backend_is_wrong(opts, now):
            self._give_back(opts)
            self._drop()
            return 0.0
        wanted = [d for d in self._backend.usable() if d.name not in opts["rgb_skip"]]
        if (self.blocked() or (opts["rgb_when"] == "window" and not self.front)
                or (opts["rgb_when"] == "games" and not self.games())):
            if self._taken:
                self._give_back(opts)
            self._tell(self._status(WAITING, wanted))
            return 0.3
        self._take(wanted, opts)
        self._show(wanted, opts, now)
        self._tell(self._status(ON if wanted else NOTHING, wanted))
        return max(0.0, 1.0 / opts["rgb_fps"] - (time.monotonic() - now)) if wanted else 1.0

    def _connect(self, opts: dict[str, Any], now: float, only_old: bool = False) -> bool:
        if now < self._search_at:
            return False
        self._search_at = now + LOOK_AGAIN
        if self.status.state == OFF and not only_old:
            self._tell(Status(SEARCHING))
        error, refused = "", ()
        order = ("openrgb",) if only_old else SOURCES[1:] if opts["rgb_source"] == "auto" else (opts["rgb_source"],)
        for source in order:
            backend = self.make(source, opts)
            try:
                backend.open()
            except RgbError as exc:
                error = str(exc)
                continue
            usable = backend.usable()
            if usable or only_old:
                self._backend, self._source = backend, source
                self._address = (opts["rgb_host"], opts["rgb_port"])
                self._better_at = now + LOOK_AGAIN
                return True
            refused = refused or tuple(d.name for d in backend.devices)
            backend.close()
        if not only_old:
            self._tell(Status(NOTHING, refused=refused, error=error))
        self._search_at = time.monotonic() + LOOK_AGAIN
        return False

    def _backend_is_wrong(self, opts: dict[str, Any], now: float) -> bool:
        """Another source or address was chosen, or OpenRGB was started after us."""
        if self._source == "openrgb":
            return opts["rgb_source"] == "windows" or self._address != (opts["rgb_host"], opts["rgb_port"])
        if opts["rgb_source"] == "openrgb":
            return True
        if opts["rgb_source"] == "auto" and now >= self._better_at:
            self._better_at = now + LOOK_AGAIN * 3
            probe = self.make("openrgb", opts)
            probe.timeout = 0.1               # on this PC the answer takes less than a millisecond
            try:
                probe.open()
                return bool(probe.usable())
            except RgbError:
                return False
            finally:
                probe.close()
        return False

    def _reread(self) -> None:
        self._taken.clear()
        try:
            self._backend.read_devices()
        except RgbError:
            self._drop()

    def _drop(self) -> None:
        backend, self._backend = self._backend, None
        self._taken.clear()
        if backend is not None:
            backend.close()

    # -- take over and give back ----------------------------------------------------------------
    def _take(self, wanted: list[Device], opts: dict[str, Any]) -> None:
        keys = {d.key for d in wanted}
        gone = [d for k, d in self._taken.items() if k not in keys]
        if gone:                              # its tick was removed in the settings
            self._give_back(opts, gone)
        fresh = [d for d in wanted if d.key not in self._taken]
        if not fresh:
            return
        if self._backend.remembers:
            saved = self._saved()             # after a crash the note is right, not what is lit now
            new = {d.key: self._backend.snapshot(d) for d in fresh if d.key not in saved}
            if new:
                self._keep({**saved, **new})
        for d in fresh:
            self._backend.take(d)
            self._taken[d.key] = d
        self._sent.clear()

    def _give_back(self, opts: dict[str, Any], only: Optional[list[Device]] = None) -> None:
        if self._backend is None or not self._backend.remembers:
            self._taken.clear()
            return
        if self._backend.settle():            # the numbers of the devices have changed: find them again by key
            here = {d.key: d for d in self._backend.devices}
            only = None if only is None else [here[d.key] for d in only if d.key in here]
        saved = self._saved()
        for d in list(self._backend.devices if only is None else only):
            old = saved.get(d.key)
            if old is None:
                self._taken.pop(d.key, None)
                continue
            if opts["rgb_restore"]:
                self._backend.restore(d, old)
            saved.pop(d.key)
            self._taken.pop(d.key, None)
        self._backend.flush()                 # only what has arrived may be crossed off the note
        self._keep(saved)

    # -- pictures ----------------------------------------------------------------------------------
    def _show(self, wanted: list[Device], opts: dict[str, Any], now: float) -> None:
        if not wanted:
            return
        s = self.settings()
        look = (tuple(sorted((k, str(v)) for k, v in opts.items())), s.qt_glow_style, s.qt_glow_tail,
                tuple(designs.glow_palette(s)), s.qt_design, s.qt_accent)
        if self._look != look:
            self._look, self._painter = look, Painter(s, opts)
        frames = self._painter.frame([d.leds for d in wanted], self._moment(s, opts, now))
        for device, colors in zip(wanted, frames):
            before, at = self._sent.get(device.key, (b"", 0.0))
            if colors != before or now - at >= KEEP_FRESH:
                self._backend.paint(device, colors)
                self._sent[device.key] = (colors, now)

    def _moment(self, s: Any, opts: dict[str, Any], now: float) -> float:
        """Where the light is now, 0..1 of a lap. Goes on by itself while the one in the window rests."""
        try:
            lap = float(opts["rgb_seconds"] or max(1, min(60, int(s.qt_glow_seconds))))
        except (TypeError, ValueError):
            lap = 6.0
        step = min(0.5, now - self._phase_at) / lap if self._phase_at else 0.0
        self._phase_at = now
        self._own = (self._own + (-step if s.qt_glow_reverse else step)) % 1.0
        shown = self.phase() if not opts["rgb_seconds"] else None
        if shown is not None and shown != self._last_phase:       # it moves: come closer without a jump
            away = (shown - self._own + 0.5) % 1.0 - 0.5
            self._own = (self._own + away * 0.15) % 1.0
        self._last_phase = shown
        return self._own

    # -- state ---------------------------------------------------------------------------------------
    def _status(self, state: str, wanted: list[Device]) -> Status:
        used = {d.key for d in wanted}
        usable = self._backend.usable()
        ok = {d.key for d in usable}
        return Status(state, self._backend.name, tuple((d.name, d.kind, d.leds, d.key in used) for d in usable),
                      tuple(d.name for d in self._backend.devices if d.key not in ok and d.leds))

    def _tell(self, status: Status) -> None:
        if status == self.status:
            return
        old, self.status = self.status, status
        if status.state != old.state and status.state in (ON, NOTHING):
            self.log(self.lines()[0])
        self.changed()
