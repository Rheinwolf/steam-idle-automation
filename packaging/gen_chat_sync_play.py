"""Writes tests/fixtures/shared/chat_sync_play.json: devices that share their settings, recorded step by step.

The phone apps play the same steps and have to end up with the same letters and the same values after every one
(``steam_idle.chat_sync``). Same result with every run:  python packaging/gen_chat_sync_play.py
"""
from __future__ import annotations

import json
import random
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from steam_idle import chat_client, chat_letters as cl, chat_sync  # noqa: E402

PATH = ROOT / "tests" / "fixtures" / "shared" / "chat_sync_play.json"
NAMES = ("a", "b", "c")
CHOICES = {"note": ("off", "some", "full"), "burn": ("0", "10", "60"), "shots": ("0", "1"),
           "log_lines": ("0", "100", "500"), "news_tests": ("0", "1")}


def view(client: chat_client.Client) -> dict[str, Any]:
    """What a step has to lead to."""
    s = client.circle.s
    return {"on": s["on"], "since": s["since"], "v": dict(s["v"]), "w": dict(s["w"]), "asks": client.circle.asking(), "wanted": client.circle.wanted(),
            "wide": client.circle.wide, "more": client.circle.offers_more, "was": s.get("was"),
            "pals": {who: [p["in"], p["due"], p["told"], p["g"], p["lag"]] for who, p in s["pals"].items()}}


def play(seed: int, steps: int) -> list[dict[str, Any]]:
    dice, time, out = random.Random(seed), 1_800_000_000, []
    seeds = {n: cl.b64(bytes([i + 1]) * 32) for i, n in enumerate(NAMES)}
    clients = {n: chat_client.Client(clock=lambda: time) for n in NAMES}
    for n, c in clients.items():
        c.state.update(s=seeds[n], me=n, people={
            m: {"name": m, "kind": "phone", "card": {"s": cl.sign_public(seeds[m]), "k": "", "t": 1, "g": ""}, "checked": False, "new": None, "gone": False}
            for m in NAMES if m != n})
    have = {n: {k: dice.choice(x) for k, x in CHOICES.items() if n != "a" or k not in ("shots", "log_lines")} for n in NAMES}
    boxes: dict[str, list] = {n: [] for n in NAMES}
    for _ in range(steps):
        who = dice.choice(NAMES)
        c, box, x = clients[who], boxes[who], dice.random()
        x += 0.5 if x < 0.5 and not box else 0
        time += dice.choice((0, 0, 1, 30, 4000, 20 * 86400) if x > 0.97 else (0, 0, 1, 30))
        do: dict[str, Any]
        if box and x < 0.5:
            sender, letter = box.pop(0)
            do = {"do": "hear", "from": sender, "c": letter}
            c.circle.hear(sender, letter)
        elif x < 0.68 or x > 0.87 and not c.circle.asking():
            do = {"do": "send"}
            c.circle.spread()
            sent, c.state["out"] = c.state["out"], []
            for o in sent:
                boxes[o["to"]].append((who, json.loads(json.dumps(o["c"]))))
            do["sent"] = [{"to": o["to"], "quiet": o["q"], "c": o["c"]} for o in sent]
        elif x < 0.8:
            for k, value in c.circle.wanted().items():
                have[who][k] = value
            key = dice.choice(list(have[who]))
            have[who][key] = dice.choice(CHOICES[key])
            skip = dice.choice((["note"], ["log_lines"])) if dice.random() < 0.15 else []
            do = {"do": "own", "set": dict(have[who]), "skip": skip, "groups": dice.random() < 0.9}
            c.circle.own(do["set"], skip, do["groups"])
        elif x > 0.87:
            whom = c.circle.asking()[0]
            yes = dice.random() < 0.85
            do = {"do": "join" if yes else "refuse", "who": whom}
            if yes and dice.random() < 0.6:                 # nobody has to say it
                do["do"] = "trust"
                c.circle.trust(whom)
            else:
                (c.circle.join if yes else c.circle.refuse)(whom)
        elif x < 0.82:
            asks = c.circle.asking()
            if asks and dice.random() < 0.8:
                do = {"do": "trust", "who": asks[0]}
                c.circle.trust(asks[0])
            else:
                do = {"do": "start"}
                c.circle.start()
        elif x < 0.83:
            whom = dice.choice([n for n in NAMES if n != who])
            do = {"do": "invite", "who": whom}
            c.circle.invite(whom)
        elif x < 0.855 and c.circle.on:
            yes = dice.random() < 0.8
            do = {"do": "widen", "yes": yes}
            c.circle.widen(yes)
        elif c.circle.s.get("was") and x < 0.86:
            do = {"do": "seen"}
            c.circle.seen()
        elif x < 0.863 and c.circle.on:                 # it agreed with v2.9.5
            do = {"do": "old"}
            c.circle.s["wide"] = chat_sync.OPEN
        else:
            do = {"do": "stop"}
            c.circle.stop()
        out.append(json.loads(json.dumps({"at": who, "t": time, **do, "then": view(c)})))
    return out


def text() -> str:
    seeds = {n: cl.b64(bytes([i + 1]) * 32) for i, n in enumerate(NAMES)}
    plays = [play(seed, 160) for seed in range(8)]
    return json.dumps({"seeds": seeds, "plays": plays}, separators=(",", ":"), sort_keys=True).replace('{"at"', '\n{"at"') + "\n"


if __name__ == "__main__":
    PATH.write_text(text(), encoding="utf-8")
