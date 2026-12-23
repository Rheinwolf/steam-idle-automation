"""Plays one scenario of ``fixtures/shared/tripwire.json``. The Flutter test does exactly the same.

Steps: ``run`` = games + minutes (ticks of 60 s, one answer every ``every`` minutes, default 10),
``answer`` = one answer now, ``lost`` = Steam did not answer, ``sleep`` = one tick of that many seconds.
"""
from __future__ import annotations

from steam_idle import tripwire as tw


def play(case: dict) -> tuple[list, tw.Watch]:
    opts = tw.options_from(case.get("options", {}))
    watch, now, minute = tw.Watch(), 1_000_000.0, 0
    watch.load(case.get("state"), now)
    steam = {int(k): v for k, v in case["steam"].items()}
    shown = {int(k): v for k, v in case.get("shown", {}).items()}
    out: list = []

    def ask(games: list) -> None:
        for f in watch.answer(games, steam, shown, opts, now, too_low=case.get("too_low", True)):
            out.append([minute, f.kind, list(f.appids), f.minutes, [list(h) for h in f.hours]])

    for step in case["steps"]:
        games = step.get("games", [])
        steam.update({int(k): v for k, v in step.get("steam", {}).items()})
        shown.update({int(k): v for k, v in step.get("shown", {}).items()})
        if step["do"] == "run":
            for i in range(1, step["minutes"] + 1):
                minute, now = minute + 1, now + 60
                watch.tick(games, 60)
                if i % step.get("every", 10) == 0:
                    ask(games)
        elif step["do"] == "answer":
            ask(games)
        elif step["do"] == "lost":
            watch.no_answer()
        else:
            minute, now = minute + step["seconds"] // 60, now + step["seconds"]
            watch.tick(games, step["seconds"])
    return out, watch
