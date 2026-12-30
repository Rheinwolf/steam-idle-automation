"""The pictures of the README: the real Qt window in every language, filled with made-up games.

    QT_QPA_PLATFORM=offscreen PYTHONPATH=src python docs/readme_screenshots.py          all languages
    QT_QPA_PLATFORM=offscreen PYTHONPATH=src python docs/readme_screenshots.py de ja    only these

Writes ``docs/screenshots/<language>/<scene>.webp``. No Steam, no internet, no settings of this computer: the data
folder is a temporary one, and games, covers and numbers below are invented. Needs the packages of
``requirements-qt.txt`` and fonts for all languages (Noto Sans, Noto Sans CJK, Noto Sans Arabic / Devanagari / Thai / Bengali).
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "screenshots"
LANGS = [language["code"] for language in json.loads((ROOT / "languages" / "catalog.json").read_text(encoding="utf-8"))["languages"]]
SCENES = ("playtime", "achievements", "free-packages", "statistics", "designs")
SIZE, SCALE = (1360, 860), "1.25"
FIRST = 7_700_001            # no real AppIDs
STEAM_ID = "76561190000000000"

# name, hours, achievements unlocked, of
GAMES = (
    ("Lantern Hollow", 9.4, 21, 34), ("Orbit Bakery", 3.1, 8, 25), ("Paper Fleet", 7.8, 17, 40),
    ("Mossgate Chronicles", 11.2, 44, 52), ("Turbo Snail GP", 5.6, 12, 30), ("Quiet Harbor", 2.4, 5, 18),
    ("Clockwork Meadow", 8.9, 27, 45), ("Neon Courier", 1.7, 3, 28), ("Tiny Volcano", 6.3, 14, 22),
    ("Deep Sea Accountant", 10.5, 31, 36), ("Skyline Gardener", 4.2, 9, 24), ("Goblin Logistics", 0.6, 1, 50),
    ("Frostbite Diner", 12.4, 30, 30), ("Pixel Lighthouse", 14.0, 20, 20), ("Cactus Detective", 12.1, 26, 26),
    ("Moonlit Tram", 0.0, 0, 32), ("Robot Orchard", 0.0, 0, 16), ("Marble Kingdoms", 13.3, 48, 60),
    ("Whale Radio", 0.3, 0, 12), ("Castle of Socks", 15.7, 38, 38), ("Desert Postman", 0.0, 0, 27),
    ("Bamboo Racers", 12.0, 15, 33), ("Haunted Laundry", 2.9, 6, 21), ("Star Ferry Tycoon", 0.0, 0, 44),
)
RUNNING = 10
FREE = (("Cloud Shepherd", 24), ("Rusty Submarine", 0), ("Origami Wars", 41), ("Midnight Bus Stop", 12),
        ("Crystal Plumber", 30), ("Banana Protocol", 8), ("Little Glacier", 0), ("Chess with Ghosts", 64),
        ("Runaway Kettle", 15), ("Sandcastle Siege", 22), ("Tea House Rebellion", 36), ("Parallel Pigeons", 10),
        ("Dusty Arcade", 50), ("Snowglobe Rescue", 18), ("Pirate Librarian", 27), ("Volcano Golf", 33))


def cover(name: str, width: int, height: int):
    """A made-up cover: two colours and the initials."""
    from PySide6.QtCore import QRectF, Qt
    from PySide6.QtGui import QColor, QFont, QLinearGradient, QPainter, QPixmap
    hue = sum(ord(c) * (i + 3) for i, c in enumerate(name)) * 37 % 360
    pix = QPixmap(width, height)
    p = QPainter(pix)
    p.setRenderHint(QPainter.RenderHint.Antialiasing)
    shade = QLinearGradient(0, 0, width, height)
    shade.setColorAt(0, QColor.fromHsv(hue, 170, 210))
    shade.setColorAt(1, QColor.fromHsv((hue + 50) % 360, 200, 90))
    p.fillRect(pix.rect(), shade)
    p.setPen(Qt.PenStyle.NoPen)
    p.setBrush(QColor(255, 255, 255, 45))
    p.drawEllipse(QRectF(width * 0.55, -height * 0.5, height * 1.6, height * 1.6))
    font = QFont("Inter")
    font.setPixelSize(max(8, int(height * 0.52)))
    font.setBold(True)
    p.setFont(font)
    p.setPen(QColor("white"))
    p.drawText(pix.rect(), Qt.AlignmentFlag.AlignCenter, "".join(w[0] for w in name.split()[:3]))
    p.end()
    return pix


def snapshots(settings, t):
    """What the engine would send: (playtime, achievements)."""
    from steam_idle import progress
    from steam_idle.eta_text import format_eta_duration
    from steam_idle.library import Game
    from steam_idle.qt_ui.live import EtaText, RunState, Snapshot
    from steam_idle.scheduler import JobView, Snapshot as Run
    games = [Game(FIRST + i, name, playtime_minutes=round(hours * 60), achievements_unlocked=got,
                  achievements_total=of, recent_minutes=round(min(hours, 9) * 60))
             for i, (name, hours, got, of) in enumerate(GAMES)]
    running, waiting = games[:RUNNING], [g for g in games[RUNNING:] if g.playtime_hours < settings.skip_above_hours]

    def eta(seconds: float) -> EtaText:
        return EtaText(format_eta_duration(t, seconds))

    def snapshot(mode: str) -> Snapshot:
        jobs = [JobView(g.appid, g.name, "running", 2400.0 + 300 * i, 5400.0 + 900 * i, 12000.0, unlocked_now=0,
                        achievements_total=g.achievements_total, start_hours=g.playtime_hours,
                        start_unlocked=g.achievements_unlocked) for i, g in enumerate(running)]
        run = Run(running=jobs, pending=waiting, history=[], finished=5, total=len(games), remaining_seconds=93600)
        if mode == "playtime":
            view = progress.build_view(games, settings, set(), run, active=True)
        else:
            view = progress.build_achievement_view(games, settings, set(), run, active=True)
        state = RunState(on=True, active=len(jobs), queued=len(waiting), slots=settings.max_parallel)
        return Snapshot(mode, view, state if mode == "playtime" else RunState(slots=settings.max_parallel),
                        state if mode != "playtime" else RunState(slots=settings.max_parallel), eta(93600), True, False)
    return games, {m: snapshot(m) for m in ("playtime", "achievements")}


def shoot(lang: str, only: tuple[str, ...]) -> None:
    from unittest import mock
    from PySide6.QtCore import Qt
    from PySide6.QtWidgets import QApplication
    from steam_idle import config as cfg
    from steam_idle.config import Settings
    from steam_idle.i18n import Translator, right_to_left
    folder = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
    cfg.set_data_dir(Path(folder.name) / "data")
    cfg.set_cache_dir(str(Path(folder.name) / "cache"))
    app = QApplication([])
    if right_to_left(lang):
        from steam_idle.qt_ui import rtl
        rtl.mirror(app)
    from steam_idle.freepackages import CLAIM_CLAIMING, CLAIM_OK, FreeItem
    from steam_idle.qt_ui import font_use, list_pictures, rank_view, window as qw
    from qfluentwidgets import setTheme, setThemeColor       # after .window, which keeps its advert quiet
    from PySide6.QtGui import QColor
    names = {FIRST + i: g[0] for i, g in enumerate(GAMES)} | {FIRST + 500 + i: f[0] for i, f in enumerate(FREE)}
    made: dict = {}

    def picture(self, appid: int):
        size = self._size * self._ratio
        key = (appid, size.width(), size.height())
        if appid in names and key not in made:
            made[key] = cover(names[appid], size.width(), size.height())
            made[key].setDevicePixelRatio(self._ratio)
        return made.get(key)

    for patch in (mock.patch.object(qw.MainWindow, "_begin", lambda _s: None),
                  mock.patch.object(qw, "save_settings", lambda _s: None),
                  mock.patch.object(rank_view, "in_background", lambda _o, work, done: done(work())),
                  mock.patch.object(list_pictures.Pictures, "get", picture),
                  mock.patch.object(list_pictures.Pictures, "want", lambda *_a, **_k: None),
                  mock.patch.object(list_pictures.Pictures, "library", lambda *_a, **_k: None)):
        patch.start()
    settings = Settings(language=lang, steam_id=STEAM_ID, qt_theme="dark", qt_design="deepblue", max_parallel=30,
                        hours_per_game=12.0, skip_above_hours=12.0, free_sessionid="demo",
                        free_steam_login_secure=STEAM_ID + "%7C%7Cdemo")
    t = Translator(lang)
    setTheme(qw.THEMES[settings.qt_theme])
    setThemeColor(QColor(settings.qt_accent))
    qw.apply_font_scale(app, settings.qt_font_scale)
    font_use.apply(settings, lang)
    win = qw.MainWindow(settings, t)
    win.live.post = win.live.ask = win.live.load = lambda *_a, **_k: None
    win.resize(*SIZE)
    win.show()

    def wait(seconds: float) -> None:
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            app.processEvents()

    games, views = snapshots(settings, t)
    win.live.engine.games = games

    def playtime() -> None:
        win.switchTo(win.overview)
        win.overview.set_mode("playtime")
        win.overview.on_snapshot(views["playtime"])

    def achievements() -> None:
        win.switchTo(win.overview)
        win.overview.set_mode("achievements")
        win.overview.on_snapshot(views["achievements"])

    def free_packages() -> None:
        win.switchTo(win.free)
        engine = win.free.free
        items = [FreeItem(appid=FIRST + 500 + i, subid=880_001 + i, name=n, achievements=a) for i, (n, a) in enumerate(FREE)]
        engine.items, engine.total = items, len(items)
        engine.states = {i.key: (CLAIM_OK, "") for i in items[:5]} | {items[5].key: (CLAIM_CLAIMING, "…")}
        win.free.on_view(engine._build_view())

    def statistics() -> None:
        win.live.engine.games = [*games, *(type(games[0])(FIRST + 900 + i, f"Demo {i}", playtime_minutes=(i % 97) * 60,
                                                          recent_minutes=(i % 40) * 60) for i in range(320))]
        win.switchTo(win.stats)
        win.stats.rank.refresh()
        win.stats.render_stats()

    def designs() -> None:
        win.open_settings("look")

    steps = dict(zip(SCENES, (playtime, achievements, free_packages, statistics, designs)))
    target = OUT / lang
    target.mkdir(parents=True, exist_ok=True)
    for scene in only:
        steps[scene]()
        wait(1.2)
        image = win.grab().toImage()
        file = target / f"{scene}.webp"
        if not image.save(str(file), "webp", 82):
            raise SystemExit(f"could not write {file}")
        print(f"{lang:6} {scene:14} {image.width()}x{image.height()} {file.stat().st_size // 1024} KB", flush=True)
    os._exit(0)              # nothing of it is worth saving, and no thread may hold the end up


def main() -> int:
    wanted = [name for name in LANGS if name in sys.argv[1:]] or LANGS          # file names come from the lists
    scenes = tuple(name for name in SCENES if name in sys.argv[1:]) or SCENES
    if os.environ.get("SIA_README_SHOT"):
        shoot(wanted[0], scenes)
    env = {**os.environ, "SIA_README_SHOT": "1", "QT_SCALE_FACTOR": SCALE, "STEAM_IDLE_NO_STREAM": "1"}
    jobs: list = []
    rest, bad = list(wanted), []
    while rest or jobs:      # four at a time: one process per language
        while rest and len(jobs) < 4:
            lang = rest.pop(0)
            jobs.append((lang, subprocess.Popen([sys.executable, __file__, lang, *scenes], env=env)))
        for job in list(jobs):
            if job[1].poll() is not None:
                jobs.remove(job)
                bad += [job[0]] if job[1].returncode else []
        time.sleep(0.1)
    if bad:
        print("failed:", " ".join(bad))
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
