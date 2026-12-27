"""The same settings on every device (v2.9.5, v2.9.7): the circle by itself, three languages play by these rules."""
import importlib.util
import itertools
import json
import random
import re
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tests"), str(ROOT / "packaging")]
HAVE = importlib.util.find_spec("cryptography.hazmat.primitives.hpke") is not None
if HAVE:
    from steam_idle import chat_client as cc, chat_letters as cl, chat_sync as cs
    from test_chat import Town

START = {"note": "name", "receipts": "1", "secret": "0", "burn": "0", "keep": "0", "keys": "7"}


@unittest.skipUnless(HAVE, "needs cryptography 47")
class CircleTest(unittest.TestCase):
    def setUp(self) -> None:
        self.t = Town()
        self.set = {who: dict(START) for who in self.t.c}
        self.skip = {who: () for who in self.t.c}
        self.groups = {who: True for who in self.t.c}
        self.rounds(2)

    def one(self, who: str) -> None:
        """What a program does in one round."""
        c = self.t.c[who]
        c.circle.own(self.set[who], self.skip[who], self.groups[who])
        c.sync(self.t.office.of(who))
        for k, value in c.circle.wanted().items():
            self.set[who][k] = value
            c.circle.took(k, value)
        c.state = json.loads(json.dumps(c.state))       # it has to survive being saved

    def rounds(self, n: int = 3) -> None:
        for _ in range(n):
            for who in self.t.c:
                self.one(who)

    def start(self, who: str) -> None:
        self.t.c[who].circle.own(self.set[who], self.skip[who], self.groups[who])
        self.t.c[who].circle.start()

    def all_in(self) -> None:
        self.start("pc")
        self.rounds(1)
        for who in ("anna", "bert", "cara"):
            self.t.c[who].circle.join("pc")
        self.rounds()

    def same(self, **want: str) -> None:
        for who, have in self.set.items():
            self.assertEqual({k: have[k] for k in want}, want, who)

    def quiet(self) -> None:
        """Nobody has anything to say any more."""
        self.rounds(3)
        before = self.t.office.waiting, [len(b) for b in self.t.office.boxes.values()]
        with mock.patch.object(self.t.office, "send", side_effect=AssertionError("still talking")):
            self.rounds(2)
        self.assertEqual(before[1], [len(b) for b in self.t.office.boxes.values()])

    def test_one_yes_per_device_and_then_everything_is_the_same(self) -> None:
        self.set["pc"]["note"], self.set["anna"]["note"] = "off", "full"
        self.start("pc")
        self.rounds()
        for who in ("anna", "bert", "cara"):
            c = self.t.c[who].circle
            self.assertEqual((c.on, c.asking()), (False, ["pc"]))
        self.assertEqual(self.set["anna"]["note"], "full")          # nothing happens before the yes
        self.assertEqual([r[2] for r in self.t.c["pc"].circle.rows()], [cs.WAITS] * 3)
        for who in ("anna", "bert", "cara"):
            self.t.c[who].circle.join("pc")
            self.rounds()
            self.assertEqual(self.t.c[who].circle.asking(), [])
        for c in self.t.c.values():
            self.assertEqual([r[2] for r in c.circle.rows()], [cs.IN] * 3)
        self.same(note="off")
        for who, key, value in (("anna", "burn", "60"), ("cara", "keep", "30"), ("pc", "secret", "1"), ("bert", "note", "some")):
            self.t.time += 5
            self.set[who][key] = value
            self.rounds()
            self.same(**{key: value})
        self.quiet()

    def test_who_has_not_agreed_changes_nothing(self) -> None:
        self.start("pc")
        self.rounds()
        self.t.c["anna"].circle.join("pc")
        self.rounds()
        self.set["bert"]["burn"] = "10"
        self.set["pc"]["burn"] = "60"
        self.rounds()
        self.assertEqual([self.set[w]["burn"] for w in ("pc", "anna", "bert", "cara")], ["60", "60", "10", "0"])
        self.t.c["bert"].circle.refuse("pc")
        self.rounds()
        self.assertEqual(self.t.c["bert"].circle.asking(), [])
        self.assertEqual(dict((r[0], r[2]) for r in self.t.c["pc"].circle.rows())["bert"], cs.LEFT)
        self.set["pc"]["burn"] = "0"
        self.rounds()
        self.assertEqual(self.t.c["bert"].circle.asking(), [])      # asked once, not again and again
        self.t.time += 1
        self.t.c["pc"].circle.invite("bert")
        self.rounds()
        self.assertEqual(self.t.c["bert"].circle.asking(), ["pc"])

    def test_the_question_rings_and_a_change_does_not(self) -> None:
        self.t.rung.clear()
        self.start("pc")
        self.one("pc")
        self.assertEqual(sorted(self.t.rung), ["anna", "bert", "cara"])
        for who in ("anna", "bert", "cara"):
            self.one(who)
            self.t.c[who].circle.join("pc")
        self.rounds()
        self.t.rung.clear()
        self.set["pc"]["note"] = "full"
        self.rounds()
        self.assertNotIn("anna", self.t.rung)

    def test_new_device_is_confirmed_on_one_and_takes_what_the_circle_has(self) -> None:
        self.start("pc")
        self.rounds(1)
        self.t.c["anna"].circle.join("pc")
        self.t.c["bert"].circle.join("pc")
        self.set["bert"]["note"] = "off"
        self.rounds()
        late = self.t.c["cara"].circle
        late.s["asks"].clear()                      # an app that did not know this yet has thrown the question away
        for c in self.t.c.values():
            c.circle.s["pals"].pop("cara", None)
        self.t.time += 60
        self.set["cara"]["burn"] = "86400"
        self.start("cara")
        self.rounds()
        self.assertEqual(self.t.c["anna"].circle.asking(), ["cara"])
        self.assertEqual(self.set["anna"]["burn"], "0")
        self.t.c["anna"].circle.join("cara")
        self.rounds()
        self.assertEqual([c.circle.asking() for c in self.t.c.values()], [[]] * 4)
        self.same(note="off", burn="0")
        self.quiet()

    def test_the_later_change_wins_everywhere(self) -> None:
        self.all_in()
        self.set["anna"]["note"] = "off"
        self.set["bert"]["note"] = "full"           # in the same second
        self.rounds()
        self.assertEqual(len({s["note"] for s in self.set.values()}), 1)
        self.t.time += 5
        self.set["cara"]["note"] = "some"
        self.t.c["cara"].circle.own(self.set["cara"])
        self.t.time += 5
        self.set["pc"]["note"] = "name"
        self.rounds()
        self.same(note="name")
        self.quiet()

    def test_long_away(self) -> None:
        self.all_in()
        gone = self.t.c.pop("cara")
        self.set["pc"]["keep"] = "7"
        self.rounds()
        self.t.time += 20 * cc.DAY                  # its letters have expired
        self.t.office.tidy()
        self.assertEqual(self.t.office.waiting("cara"), 0)
        self.rounds()
        self.t.office.boxes.pop("cara", None)
        self.t.c["cara"] = gone
        self.rounds(4)
        self.same(keep="7")
        self.quiet()

    def test_phones_that_only_see_the_pc(self) -> None:
        self.t.rules["between"] = False
        self.t.c = {who: cc.Client(clock=lambda: self.t.time) for who in self.t.c}
        self.t.office.cards.clear()
        self.rounds(2)
        self.all_in()
        self.set["anna"]["burn"] = "3600"
        self.rounds()
        self.same(burn="3600")
        self.quiet()

    def test_stop_and_come_back(self) -> None:
        self.all_in()
        self.t.time += 5
        self.t.c["anna"].circle.stop()
        self.rounds()
        self.set["anna"]["note"] = "full"
        self.set["pc"]["note"] = "off"
        self.rounds()
        self.assertEqual((self.set["anna"]["note"], self.set["cara"]["note"]), ("full", "off"))
        self.t.time += 5
        self.start("anna")
        self.rounds()
        self.same(note="off")                       # the circle was there first
        self.quiet()

    def test_own_settings_stay_own_and_unknown_ones_travel_on(self) -> None:
        self.skip["bert"] = ("note",)
        self.all_in()
        self.set["pc"]["note"] = "off"
        self.set["bert"]["burn"] = "60"
        self.rounds()
        self.assertEqual([self.set[w]["note"] for w in ("anna", "bert")], ["off", "name"])
        self.same(burn="60")
        self.set["bert"]["note"] = "full"
        self.rounds()
        self.assertEqual(self.set["pc"]["note"], "off")
        self.skip["bert"] = ()
        self.rounds()
        self.same(note="off")
        self.set["anna"]["shots"] = "0"             # only two phones know this one
        self.set["cara"]["shots"] = "0"
        self.rounds()
        self.t.time += 1
        self.set["anna"]["shots"] = "1"
        self.rounds()
        self.assertEqual(self.set["cara"]["shots"], "1")
        self.assertNotIn("shots", self.set["pc"])
        self.quiet()

    def _with_more(self) -> None:
        for who, lines in (("pc", ""), ("anna", "100"), ("bert", "500"), ("cara", "0")):
            self.set[who].update({"news_tests": "0"} | ({"log_lines": lines} if lines else {}))

    def test_everything_else_is_shared_too(self) -> None:
        self._with_more()
        self.all_in()
        self.assertEqual({self.set[w]["log_lines"] for w in ("anna", "bert", "cara")}, {"500"})     # all three in the same second
        self.assertNotIn("log_lines", self.set["pc"])
        self.t.time += 5
        self.set["cara"]["log_lines"], self.set["pc"]["news_tests"] = "0", "1"
        self.rounds()
        self.assertEqual({self.set[w]["log_lines"] for w in ("anna", "bert", "cara")}, {"0"})
        self.same(news_tests="1")
        self.quiet()

    def test_who_agreed_to_the_messenger_only_is_asked_once_more(self) -> None:
        self.all_in()
        for c in self.t.c.values():
            del c.state["sync"]["wide"]             # as v2.9.5 has kept it
        self._with_more()
        self.rounds()
        self.assertEqual([c.circle.offers_more for c in self.t.c.values()], [False] * 4)
        self.assertEqual(self.set["bert"]["log_lines"], "500")
        self.set["pc"]["note"] = "off"              # the messenger goes on as before
        self.rounds()
        self.same(note="off")
        self.t.c["bert"].circle.widen(True)
        self.rounds()
        self.assertEqual([self.t.c[w].circle.offers_more for w in ("pc", "anna", "bert", "cara")], [True, True, False, True])
        self.assertEqual(self.set["anna"]["log_lines"], "100")          # nothing before the yes
        self.t.time += 5
        self.t.c["anna"].circle.widen(True)
        self.t.c["cara"].circle.widen(False)
        self.rounds()
        self.assertEqual([self.set[w]["log_lines"] for w in ("anna", "bert", "cara")], ["500", "500", "0"])
        self.assertFalse(self.t.c["cara"].circle.offers_more)
        self.set["cara"]["log_lines"], self.set["cara"]["note"] = "100", "full"
        self.rounds()
        self.assertEqual(self.set["anna"]["log_lines"], "500")
        self.same(note="full")
        self.quiet()

    def test_a_device_of_v533_between_them_does_no_harm(self) -> None:
        self._with_more()
        old = re.compile(r"[a-z]{1,16}")
        real = cs.read

        def read(c):                                # bert drops the names it does not know the form of
            return real(c) if self.at != "bert" else real({**c, "v": {k: v for k, v in c["v"].items() if old.fullmatch(k)}})
        one, self.at = self.one, ""

        def step(who: str) -> None:
            self.at = who
            one(who)
        self.one = step
        for k in ("log_lines", "news_tests"):
            del self.set["bert"][k]
        with mock.patch.object(cs, "read", read):
            self.start("pc")
            self.rounds(1)
            for self.at in ("anna", "bert", "cara"):
                self.t.c[self.at].circle.join("pc")
            self.rounds()
            self.t.time += 5
            self.set["cara"]["log_lines"], self.set["bert"]["note"] = "0", "off"
            self.rounds()
            self.assertEqual(self.set["anna"]["log_lines"], "0")
            self.same(note="off")
            self.assertNotIn("log_lines", self.t.c["bert"].circle.s["v"])
            self.quiet()
            s = self.t.c["bert"].circle.s               # it went back from v2.9.7 and still has an old value
            s["v"]["log_lines"], s["w"]["log_lines"] = "500", 5
            self.t.time += 5
            self.set["anna"]["log_lines"], self.set["bert"]["note"] = "100", "some"
            self.rounds()
            self.assertEqual(self.set["cara"]["log_lines"], "100")
            self.same(note="some")
            self.quiet()

    def test_a_full_letter_fits(self) -> None:
        """All values the phone apps have, and more devices than anybody owns."""
        me = cl.b64(b"1" * 32)
        names = {f"{'update' if i % 2 else 'island'}_{'abcdefgh'[i % 8]}{'xyz'[i % 3]}{'klmnopqrs'[i % 9]}hargi": 1_800_000_000 for i in range(cs.MAX_VALUES)}
        letter = {"k": "sync", "on": True, "since": 1_800_000_000, "v": dict.fromkeys(names, "always"), "w": names, "g": True,
                  "m": {f"{i:016x}": me for i in range(10)}, "to": [f"{i:016x}" for i in range(10)], "t": 1_800_000_000}
        self.assertEqual(len(names), cs.MAX_VALUES)
        self.assertLess(len(json.dumps(letter, separators=(",", ":"))), cl.MAX_LETTER - 400)

    def test_another_key_has_to_ask_again(self) -> None:
        self.all_in()
        self.t.c["bert"] = cc.Client(clock=lambda: self.t.time)
        self.set["bert"] = dict(START)
        self.t.time += 5
        self.rounds()
        self.t.c["pc"].accept("bert")
        self.start("bert")
        self.set["bert"]["note"] = "full"
        self.rounds()
        self.assertEqual(self.set["pc"]["note"], "name")
        self.assertIn("bert", self.t.c["pc"].circle.asking())

    def test_the_play_for_the_phones_is_up_to_date(self) -> None:
        import gen_chat_sync_play
        self.assertEqual(gen_chat_sync_play.PATH.read_text(encoding="utf-8"), gen_chat_sync_play.text(), "run packaging/gen_chat_sync_play.py")

    def test_rubbish(self) -> None:
        self.all_in()
        anna = self.t.c["anna"]
        for bad in ({"v": 1}, {"v": {"note": 5}, "w": {"note": 5}}, {"v": {"note": "x"}, "w": {}}, {"m": [], "to": 3, "since": "a"},
                    {"v": {"NOTE": "x"}, "w": {"NOTE": 1 << 39}}, {"v": {"note": "a b"}, "w": {"note": 1 << 39}}, {"since": True}):
            anna._post(["pc", "bert"], {"k": "sync", "on": True, **bad}, True)
        self.rounds()
        self.same(**START)
        self.quiet()

    def test_groups(self) -> None:
        self.all_in()
        t = self.t
        cid = t.c["anna"].make_group("Bunker", ["bert", "pc"])
        self.rounds()
        self.assertTrue(t.c["bert"].can_change(cid))
        self.assertTrue(t.c["bert"].change_group(cid, "Bunker 2", ["anna", "cara"]))
        self.rounds()
        self.assertEqual({w: t.c[w].title(cid) for w in ("anna", "bert", "cara")}, dict.fromkeys(("anna", "bert", "cara"), "Bunker 2"))
        self.assertTrue(t.c["pc"].chats[cid]["out"])
        self.assertEqual(t.c["cara"].chats[cid]["owner"], "anna")
        self.groups["anna"] = False
        self.rounds()
        self.assertFalse(t.c["bert"].can_change(cid))
        t.c["bert"]._post(["anna"], {"k": "gset", "c": cid, "name": "Meins", "ids": []}, True)
        self.rounds()
        self.assertEqual(t.c["anna"].title(cid), "Bunker 2")

    def test_any_order_ends_the_same(self) -> None:
        for seed in range(25):
            with self.subTest(seed):
                self.setUp()
                dice, names = random.Random(seed), list(self.t.c)
                for step in itertools.count():
                    who = dice.choice(names)
                    c = self.t.c[who].circle
                    self.t.time += dice.choice((0, 0, 1, 40))
                    if step < 60:
                        c.own(self.set[who])
                        what = dice.random()
                        if what < 0.2:
                            c.start()
                        elif what < 0.25:
                            c.stop()
                        elif what < 0.6:
                            self.set[who][dice.choice(["note", "burn"])] = dice.choice(["off", "some", "full"])
                        elif c.asking():
                            c.join(c.asking()[0])
                        self.one(who)
                    else:
                        break
                for _ in range(4):
                    self.t.time += 5
                    for who in names:
                        self.start(who)
                        self.rounds(2)
                        while self.t.c[who].circle.asking():
                            self.t.c[who].circle.join(self.t.c[who].circle.asking()[0])
                self.rounds(4)
                self.assertEqual([r[2] for c in self.t.c.values() for r in c.circle.rows()], [cs.IN] * 12)
                self.assertEqual(len({json.dumps(s, sort_keys=True) for s in self.set.values()}), 1)
                self.quiet()


if __name__ == "__main__":
    unittest.main()
