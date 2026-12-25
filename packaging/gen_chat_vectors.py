"""Writes tests/fixtures/shared/chat_vectors.json: letters the desktop app sealed, which every app has to open.

The seeds are made up for the tests. Sealing uses a new random key each time, so the file changes with every run;
run it only when the format changes:  python packaging/gen_chat_vectors.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from steam_idle import chat_letters as cl  # noqa: E402


def main() -> None:
    sender, reader, key, other = (cl.b64(bytes([n]) * 32) for n in (1, 2, 3, 4))
    card = cl.make_card(reader, key, 1_800_000_000)
    me = cl.sign_public(sender)
    contents = [{"t": 1_800_000_001, "k": "text", "i": "0123456789abcdef", "c": "", "x": "Hello", "sec": False, "burn": 0},
                {"t": 1_800_000_002, "k": "text", "i": "fedcba9876543210", "c": "g:0011223344556677",
                 "x": "Grüße ☢ 原子弹\n\"zweite\" Zeile \\ / 🐺", "sec": True, "burn": 10},
                {"t": 1_800_000_003, "k": "read", "c": "", "ids": ["0123456789abcdef"]}]
    letters = [{"content": c, "letter": cl.seal(sender, card, c)} for c in contents]
    raw = bytearray(cl.unb64(letters[0]["letter"]))
    raw[-1] ^= 1
    bad = [{"why": "one bit is different", "letter": cl.b64(bytes(raw))},
           {"why": "written by somebody else", "letter": cl.seal(other, card, contents[0])},
           {"why": "for another key", "letter": cl.seal(sender, cl.make_card(reader, other, 1), contents[0])},
           {"why": "for another reader with the same letter key", "letter": cl.seal(sender, cl.make_card(other, key, 1), contents[0])},
           {"why": "cut off", "letter": letters[0]["letter"][:80]}]
    out = {"sender": {"s": sender, "public": me}, "reader": {"s": reader, "k": key, "card": card.json()},
           "number": cl.number(me, card.s), "letters": letters, "bad": bad}
    path = ROOT / "tests" / "fixtures" / "shared" / "chat_vectors.json"
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
