"""Messenger (v4.9.6): letters, the client of a device, the post office."""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from steam_idle import chat_client as cc, chat_letters as cl, chat_post as cp  # noqa: E402

VECTORS = ROOT / "tests" / "fixtures" / "shared" / "chat_vectors.json"


class Town:
    """A PC and three phones, with a clock that can be moved."""

    def __init__(self) -> None:
        self.time = 1_800_000_000
        self.phones = [{"id": i, "name": n, "role": "control"} for i, n in (("anna", "Pixel"), ("bert", "iPhone"), ("cara", "Tablet"))]
        self.rules = {"on": True, "between": True, "read_only": True, "days": 14}
        self.rung: list[str] = []
        self.office = cp.Office(lambda: self.phones, lambda: self.rules, name=lambda: "GAMING-PC", ring=self.rung.append, clock=lambda: self.time)
        self.c = {i: cc.Client(clock=lambda: self.time) for i in ("pc", "anna", "bert", "cara")}
        self.round(), self.round()

    def round(self) -> dict[str, list[dict]]:
        return {i: c.sync(self.office.of(i)) for i, c in self.c.items() if i == "pc" or any(p["id"] == i for p in self.phones)}

    def texts(self, who: str, cid: str) -> list[str]:
        return [m["x"] for m in self.c[who].chats.get(cid, {"msgs": []})["msgs"]]


class Letters(unittest.TestCase):
    def setUp(self) -> None:
        self.a, self.b, self.k = cl.new_seed(), cl.new_seed(), cl.new_seed()
        self.card = cl.make_card(self.b, self.k, 5)
        self.letter = cl.seal(self.a, self.card, {"x": "☢"})

    def test_round_trip_and_who_cannot_open(self) -> None:
        self.assertEqual(cl.unseal(self.b, [cl.new_seed(), self.k], cl.sign_public(self.a), self.letter), {"x": "☢"})
        for signer, keys, sender in ((self.b, [cl.new_seed()], self.a), (self.b, [self.k], self.b), (self.a, [self.k], self.a)):
            with self.assertRaises(cl.LetterError):
                cl.unseal(signer, keys, cl.sign_public(sender), self.letter)

    def test_every_changed_byte_is_noticed(self) -> None:
        raw = cl.unb64(self.letter)
        for at in (0, 1, 9, 40, 41, 100, len(raw) - 1):
            bad = bytearray(raw)
            bad[at] ^= 1
            with self.assertRaises(cl.LetterError):
                cl.unseal(self.b, [self.k], cl.sign_public(self.a), cl.b64(bytes(bad)))

    def test_length_hides_the_text(self) -> None:
        self.assertEqual(len(self.letter), len(cl.seal(self.a, self.card, {"x": "a" * 100})))

    def test_card_needs_its_signature(self) -> None:
        self.assertEqual(cl.read_card(self.card.json()), self.card)
        for change in ({"t": 6}, {"k": cl.letter_public(self.a)}, {"s": cl.sign_public(self.a)}, {"t": True}, {"g": "x"}):
            with self.assertRaises(cl.LetterError):
                cl.read_card({**self.card.json(), **change})

    def test_number_is_the_same_on_both_sides(self) -> None:
        a, b = cl.sign_public(self.a), cl.sign_public(self.b)
        self.assertEqual(cl.number(a, b), cl.number(b, a))
        self.assertRegex(cl.number(a, b), r"^(\d{5} ){11}\d{5}$")

    def test_longest_text_fits_even_with_quotes(self) -> None:
        self.assertLessEqual(len(cl.seal(self.a, self.card, {"k": "text", "i": "0" * 16, "c": "g:" + "0" * 16, "x": '"' * cc.MAX_TEXT, "t": 1})), 12000)

    def test_shared_vectors(self) -> None:
        v = json.loads(VECTORS.read_text(encoding="utf-8"))
        self.assertEqual(cl.sign_public(v["reader"]["s"]), v["reader"]["card"]["s"])
        self.assertEqual(cl.make_card(v["reader"]["s"], v["reader"]["k"], v["reader"]["card"]["t"]).json(), v["reader"]["card"])
        self.assertEqual(cl.number(v["sender"]["public"], v["reader"]["card"]["s"]), v["number"])
        for case in v["letters"]:
            self.assertEqual(cl.unseal(v["reader"]["s"], [v["reader"]["k"]], v["sender"]["public"], case["letter"]), case["content"])
        for bad in v["bad"]:
            with self.assertRaises(cl.LetterError, msg=bad["why"]):
                cl.unseal(v["reader"]["s"], [v["reader"]["k"]], v["sender"]["public"], bad["letter"])


class Talk(unittest.TestCase):
    def setUp(self) -> None:
        self.t = Town()

    def test_pc_to_phone_and_back_with_receipt(self) -> None:
        t = self.t
        msg = t.c["pc"].write("anna", "Kaffee?")
        self.assertTrue(t.c["pc"].waiting(msg["i"]))
        t.rung.clear()
        news = t.round()
        self.assertEqual([m["x"] for m in news["anna"]], ["Kaffee?"])
        self.assertEqual(t.rung, ["anna"])
        self.assertFalse(t.c["pc"].waiting(msg["i"]))
        self.assertEqual(t.c["anna"].chats["pc"]["unread"], 1)
        t.c["anna"].read("pc")
        t.c["anna"].write("pc", "Immer.")
        t.round(), t.round()
        self.assertEqual(t.texts("pc", "anna"), ["Kaffee?", "Immer."])
        self.assertEqual(t.c["pc"].chats["anna"]["msgs"][0]["read"], ["anna"])
        self.assertEqual(t.office.waiting("anna"), 0)

    def test_the_pc_cannot_read_what_phones_write_to_each_other(self) -> None:
        t = self.t
        t.c["anna"].write("bert", "geheim")
        t.c["anna"].sync(t.office.of("anna"))
        letter = t.office.boxes["bert"][0]["l"]
        pc = t.c["pc"].state
        with self.assertRaises(cl.LetterError):
            cl.unseal(pc["s"], [k["p"] for k in pc["keys"]], t.c["anna"].public, letter)
        self.assertNotIn("geheim", json.dumps(t.office.boxes))
        t.round()
        self.assertEqual(t.texts("bert", "anna"), ["geheim"])

    def test_group_without_the_pc_stays_hidden_from_it(self) -> None:
        t = self.t
        cid = t.c["anna"].make_group("Bunker", ["bert", "cara"])
        t.c["anna"].write(cid, "Codes bitte")
        t.round(), t.round()
        t.c["cara"].write(cid, "0000")
        t.round(), t.round()
        self.assertEqual(t.texts("bert", cid), ["Codes bitte", "0000"])
        self.assertEqual(t.c["bert"].title(cid), "Bunker")
        self.assertNotIn(cid, t.c["pc"].chats)
        # only its owner changes it
        self.assertFalse(t.c["bert"].change_group(cid, "Mein", ["cara"]))
        self.assertTrue(t.c["anna"].change_group(cid, "Bunker 2", ["bert"]))
        t.c["anna"].write(cid, "ohne Cara")
        t.round(), t.round()
        self.assertTrue(t.c["cara"].chats[cid]["out"])
        self.assertEqual(t.texts("cara", cid), ["Codes bitte", "0000"])
        self.assertIsNone(t.c["cara"].write(cid, "hallo?"))
        self.assertEqual(t.texts("bert", cid)[-1], "ohne Cara")

    def test_text_before_its_group_waits(self) -> None:
        t = self.t
        cid = t.c["anna"].make_group("G", ["bert", "cara"])
        t.c["anna"].sync(t.office.of("anna"))
        late = t.office.boxes.pop("cara")
        t.c["bert"].sync(t.office.of("bert"))
        t.c["bert"].write(cid, "zuerst da")
        t.c["bert"].sync(t.office.of("bert"))
        self.assertEqual(t.c["cara"].sync(t.office.of("cara")), [])
        t.office.boxes["cara"] = late
        self.assertEqual([m["x"] for m in t.c["cara"].sync(t.office.of("cara"))], ["zuerst da"])

    def test_signed_out_phone_gets_nothing_more(self) -> None:
        t = self.t
        cid = t.c["pc"].make_group("Alle", ["anna", "bert", "cara"])
        t.round(), t.round()
        t.c["pc"].write(cid, "noch im Kasten")
        t.c["pc"].sync(t.office.of("pc"))
        self.assertEqual(t.office.waiting("cara"), 1)
        t.phones = [p for p in t.phones if p["id"] != "cara"]
        t.office.sign_out(["cara"])
        self.assertNotIn("cara", t.office.boxes)
        self.assertEqual(t.office.send("cara", "pc", "0" * 16, "x"), "rights")
        t.c["pc"].write(cid, "ohne Cara")
        t.c["bert"].sync(t.office.of("bert"))
        t.c["bert"].write(cid, "auch ohne")
        t.round(), t.round()
        self.assertEqual(t.office.waiting("cara"), 0)
        self.assertEqual(t.texts("anna", cid), ["noch im Kasten", "ohne Cara", "auch ohne"])
        self.assertEqual(t.office.send("pc", "cara", "1" * 16, "x"), "unknown")

    def test_changed_key_stops_everything_until_the_user_agrees(self) -> None:
        t = self.t
        t.c["anna"].write("bert", "hi")
        t.round(), t.round()
        t.c["anna"].check("bert")
        t.c["bert"] = cc.Client(clock=lambda: t.time)      # a stranger in the middle, or the app lost its keys
        t.round(), t.round()
        self.assertIsNone(t.c["anna"].write("bert", "nichts für Fremde"))
        t.c["bert"].write("anna", "ich bin's")
        t.round()
        self.assertEqual(t.texts("anna", "bert"), ["hi"])
        self.assertEqual(t.c["anna"].number("bert"), t.c["bert"].number("anna"))
        t.c["anna"].accept("bert")
        self.assertFalse(t.c["anna"].people["bert"]["checked"])
        t.round()
        self.assertEqual(t.texts("anna", "bert"), ["hi", "ich bin's"])

    def test_old_keys_are_thrown_away(self) -> None:
        t = self.t
        first = t.c["bert"].state["keys"][0]["p"]
        t.c["anna"].write("bert", "alt")
        t.c["anna"].sync(t.office.of("anna"))
        t.time += 8 * cc.DAY
        t.round()
        self.assertEqual(t.texts("bert", "anna"), ["alt"])
        self.assertNotEqual(t.c["bert"].state["keys"][0]["p"], first)
        self.assertIn(first, [k["p"] for k in t.c["bert"].state["keys"]])
        t.time += 16 * cc.DAY
        t.round(), t.round()
        self.assertNotIn(first, [k["p"] for k in t.c["bert"].state["keys"]])
        t.c["anna"].write("bert", "neu")
        t.round(), t.round()
        self.assertEqual(t.texts("bert", "anna"), ["alt", "neu"])

    def test_secret_and_burning(self) -> None:
        t = self.t
        t.c["pc"].write("anna", "00000000", secret=True, burn=10)
        t.round()
        got = t.c["anna"].chats["pc"]["msgs"][0]
        t.c["anna"].read("pc")
        self.assertFalse(got["open"])           # looking at the chat is not enough
        t.time += 60
        t.c["anna"].tidy()
        self.assertEqual(t.texts("anna", "pc"), ["00000000"])
        t.c["anna"].uncover("pc", got["i"])
        self.assertEqual(t.c["anna"].next_burn(), t.time + 10)
        t.time += 10
        self.assertTrue(t.c["anna"].tidy())
        self.assertEqual(t.texts("anna", "pc"), [])
        t.c["pc"].tidy()
        self.assertEqual(t.texts("pc", "anna"), [])

    def test_take_back_only_my_own(self) -> None:
        t = self.t
        m = t.c["pc"].write("anna", "ups")
        t.round()
        t.c["anna"]._post(["pc"], {"k": "del", "c": "", "ids": [m["i"]]}, True)
        t.round(), t.round()
        self.assertEqual(t.texts("pc", "anna"), ["ups"])
        t.c["pc"].take_back("anna", m["i"])
        t.round()
        self.assertEqual(t.texts("anna", "pc"), [])
        self.assertEqual(t.c["anna"].unread(), 0)

    def test_the_same_letter_twice_is_shown_once(self) -> None:
        t = self.t
        t.c["pc"].write("anna", "einmal")
        t.c["pc"].sync(t.office.of("pc"))
        copy = dict(t.office.boxes["anna"][0])
        t.round()
        t.office.boxes["anna"] = [copy]
        t.round()
        self.assertEqual(t.texts("anna", "pc"), ["einmal"])

    def test_offline_keeps_the_message(self) -> None:
        t = self.t
        m = t.c["anna"].write("pc", "später")

        class Down(cp.Counter):
            def send(self, *a):                             # type: ignore[override]
                raise OSError("no line")
        with self.assertRaises(OSError):
            t.c["anna"].sync(Down(t.office, "anna"))
        self.assertTrue(t.c["anna"].waiting(m["i"]))
        t.c["anna"].state = json.loads(json.dumps(t.c["anna"].state))      # the app was closed meanwhile
        t.round(), t.round()
        self.assertEqual(t.texts("pc", "anna"), ["später"])

    def test_a_refused_message_has_no_reader(self) -> None:
        t = self.t
        m = t.c["anna"].write("pc", "darf ich?")
        t.phones[0]["role"], t.rules["read_only"] = "read", False
        t.round()
        self.assertEqual((m["to"], t.c["anna"].waiting(m["i"])), ([], False))

    def test_letters_are_only_dropped_after_saving(self) -> None:
        t, order = self.t, []
        t.c["pc"].write("anna", "x")
        t.c["pc"].sync(t.office.of("pc"))

        class Watched(cp.Counter):
            def got(self, numbers):                         # type: ignore[override]
                order.append("got")
                super().got(numbers)
        t.c["anna"].sync(Watched(t.office, "anna"), lambda: order.append("save"))
        self.assertLess(order.index("save"), order.index("got"))


class PostOffice(unittest.TestCase):
    def setUp(self) -> None:
        self.t = Town()

    def test_rules(self) -> None:
        t = self.t
        t.phones[0]["role"] = "read"
        self.assertEqual(t.office.send("anna", "pc", "0" * 16, "x"), "")
        t.rules["read_only"] = False
        self.assertEqual(t.office.send("anna", "pc", "1" * 16, "x"), "rights")
        t.rules["between"] = False
        self.assertEqual(t.office.send("bert", "cara", "2" * 16, "x"), "unknown")
        self.assertEqual([p["id"] for p in t.office.people("bert")["people"]], ["pc"])
        self.assertEqual(cp.answer(t.office, "", "GET", "people", {})[0], 403)
        t.rules["on"] = False
        self.assertEqual(cp.answer(t.office, "bert", "GET", "box", {})[0], 403)

    def test_a_repeated_send_counts_once_and_a_phone_cannot_flood(self) -> None:
        t = self.t
        for _ in range(3):
            self.assertEqual(t.office.send("anna", "pc", "0" * 16, "x"), "")
        self.assertEqual(t.office.waiting("pc"), 1)
        results = {t.office.send("anna", "bert", f"{i:016x}", "x") for i in range(1, 600)}
        self.assertEqual(results, {"", "full"})
        self.assertLessEqual(t.office.waiting("bert"), cp.PER_MINUTE)

    def test_uncollected_letters_expire_and_state_survives(self) -> None:
        t = self.t
        t.office.send("anna", "pc", "0" * 16, "x")
        kept: list[dict] = []
        t.office._save = kept.append
        t.office.send("anna", "pc", "1" * 16, "y")
        again = cp.Office(lambda: t.phones, lambda: t.rules, name=lambda: "PC", state=json.loads(json.dumps(kept[-1])), clock=lambda: t.time)
        self.assertEqual(again.waiting("pc"), 2)
        self.assertEqual(again.send("anna", "pc", "1" * 16, "y"), "")
        self.assertEqual(again.waiting("pc"), 2)
        t.time += 15 * cp.DAY
        again.tidy()
        self.assertEqual(again.waiting("pc"), 0)

    def test_a_forged_card_is_refused(self) -> None:
        card = {**self.t.c["anna"].card(), "t": 1}
        self.assertEqual(cp.answer(self.t.office, "anna", "POST", "hello", {"card": card})[0], 400)


if __name__ == "__main__":
    unittest.main()
