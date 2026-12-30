"""v3.5.5: the own notes about the games, the rules and what keeps them. Every game is made up."""
from __future__ import annotations

import dataclasses
import json
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import cache_store, config as cfg, folder_merge, folder_move, jotter as jt, jotter_desk as jd, remote_jotter, shame_pile as sp
from steam_idle.config import Settings
from steam_idle.i18n import LANGUAGE_NAMES, Translator
from steam_idle.i18n import area
from steam_idle.library import Game
from steam_idle.savegames import STEAMID64_BASE

TEXTS = area("jotter").TEXTS

SID, OTHER = str(STEAMID64_BASE + 7), str(STEAMID64_BASE + 8)
NOW = 1_798_000_000


class Rules(unittest.TestCase):
    def test_options(self):
        usual = jt.options_from({})
        self.assertEqual(usual, jt.options_from(Settings()))
        self.assertEqual((usual["jot_tell"], usual["jot_phone"], usual["jot_scale"]), ("none", False, "stars"))
        odd = jt.options_from({"jot_tell": ["x"], "jot_after": "9999", "jot_again": float("nan"), "jot_show": 3, "jot_pinned": 1, "jot_never": [5, 0, True, "x", 5, -1]})
        self.assertEqual((odd["jot_tell"], odd["jot_after"], odd["jot_again"], odd["jot_show"], odd["jot_pinned"], odd["jot_never"]), ("none", 600, 60, 20, False, [5]))

    def test_text_is_kept_as_written(self):
        self.assertEqual(jt.tidy("  a\r\nb\rc\x00\x07\ud800 é 🎮\t.\n\n"), "a\nb\nc é 🎮\t.")
        self.assertEqual(len(jt.tidy("x" * 5000)), jt.TEXT_MAX)
        json.dumps(jt.tidy("\udfff")).encode()

    def test_a_strange_file_does_no_harm(self):
        doc = {"accounts": {SID: {"10": {"at": 5, "text": 7, "rating": 900, "pin": "yes"}, "x": {"at": 1}, "²": {"at": 1}, "20": [], "30": {"at": -4, "text": "a"}}, OTHER: "x"}}
        self.assertEqual(jt.clean(doc)["accounts"], {SID: {"10": {"at": 5, "name": "", "text": "", "rating": 100, "pin": False}, "30": {"at": 0, "name": "", "text": "a", "rating": 0, "pin": False}}, OTHER: {}})
        for junk in (None, [], "x", {"accounts": 3}):
            self.assertEqual(jt.clean(junk), {"accounts": {}})

    def test_the_later_note_counts(self):
        def doc(**notes):
            return {"accounts": {SID: {k[1:]: {"at": at, "name": "", "text": text, "rating": 0, "pin": False} if text else {"at": at} for k, (at, text) in notes.items()}}}
        a, b = doc(g1=(5, "old"), g2=(9, "a"), g3=(4, "gone"), g4=(7, "left")), doc(g1=(6, "new"), g2=(8, "b"), g3=(5, ""), g4=(7, "right"))
        want = {"1": "new", "2": "a", "4": "right"}
        for got, tie in ((jt.combine(a, b), "right"), (jt.combine(b, a), "left"), (jt.combine(a, b, newer=False), "left")):
            self.assertEqual({k: v["text"] for k, v in got["accounts"][SID].items() if "text" in v}, {**want, "4": tie})
        self.assertIs(folder_merge.JSON_RULES["jotter.json"], jt.combine)

    def test_ratings(self):
        self.assertEqual([jt.rating_text(n, jt.STARS) for n in (0, 1, 10, 50, 83, 100)], ["", "½", "½", "★★½", "★★★★", "★★★★★"])
        self.assertEqual([jt.rating_text(n, jt.TEN) for n in (0, 4, 85, 100)], ["", "1/10", "9/10", "10/10"])
        self.assertEqual(jt.rating_text(83, jt.HUNDRED), "83/100")
        for scale in jt.SCALES:
            self.assertEqual([jt.step_of(n * jt.STEPS[scale], scale) for n in jt.steps(scale)], list(jt.steps(scale)))

    def test_order_and_search(self):
        rows = [jt.Row(1, "b", jt.Note(5, "", "x\ny", 40), 9), jt.Row(2, "A", jt.Note(9, "", "", 90), 1), jt.Row(3, "c", jt.Note(1, "", " \n z", 0, True)), jt.Row(4, "d", state="done")]
        self.assertEqual([[r.appid for r in jt.ordered(rows, o)] for o in jt.ORDERS], [[3, 2, 1, 4], [3, 2, 1, 4], [3, 2, 1, 4], [3, 1, 2, 4]])
        self.assertEqual([[r.appid for r in rows if jt.fits(r, s)] for s in jt.SHOWN], [[1, 3], [3], [1, 2], [4], [1, 2, 3, 4]])
        self.assertEqual((rows[2].line, jt.average(rows), jt.average([])), ("z", 65, 0))
        self.assertTrue(jt.found(rows[0], ["b", "y"]) and not jt.found(rows[0], ["b", "q"]))

    def test_shorten(self):
        self.assertEqual(jt.shorten("one two three", 20), "one two three")
        self.assertEqual(jt.shorten("one two three", 11), "one two…")
        self.assertEqual(len(jt.shorten("x" * 50, 20)), 20)


class Desk(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name) / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.s = Settings(language="en", steam_id=SID, hidden_games=[])
        self.pile = SimpleNamespace(view=SimpleNamespace(loaded=True), rows=lambda _p: [SimpleNamespace(appid=10, state="going", by_hand=False)], wake=mock.Mock(), mark=mock.Mock())
        self.engine = SimpleNamespace(settings=self.s, t=Translator("en"), pile=self.pile, games=[Game(10, "Alpha", 600), Game(20, "Beta"), Game(228980, "Steamworks Common Redistributables")])
        self.playing, self.logged, self.seen, self.phoned, self.now, self.busy = set(), [], [], [], float(NOW), False
        self.path = cfg.DATA_DIR / jt.FILE_NAME
        self.desk = self.make()
        self.tick = 0.0

    def make(self):
        self.changed = mock.Mock()
        return jd.JotterDesk(self.engine, lambda: self.playing, log=self.logged.append, post=lambda fn: fn(), changed=self.changed, desktop=lambda *a: self.seen.append(a),
                             phone=lambda *a: self.phoned.append(a), blocked=lambda: self.busy, clock=lambda: self.now)

    def play(self, *games, seconds=30):
        self.playing = set(games)
        with mock.patch.object(jd, "can_watch", lambda: True):
            for _ in range(max(1, seconds // 30)):
                self.now += 30
                self.tick += 30
                self.desk.tick(self.tick)

    def test_write_read_and_clear(self):
        self.desk.write(10, {"text": " Cave\r\nleft ", "rating": 85})
        self.assertEqual(self.desk.view[10], jt.Note(NOW, "Alpha", "Cave\nleft", 85))
        self.desk.write(10, {"pin": True})                      # the rest stays, and the time goes on although the clock stands still
        self.assertEqual(self.desk.view[10], jt.Note(NOW + 1, "Alpha", "Cave\nleft", 85, True))
        again = self.make()
        again.wake()
        self.assertEqual(again.view, self.desk.view)
        self.desk.write(10, {"text": "", "rating": 0, "pin": False})
        self.assertEqual(json.loads(self.path.read_text())["accounts"][SID], {"10": {"at": NOW + 2}})
        self.assertEqual(self.desk.rows("tools")[0].note.empty, True)

    def test_nothing_new_is_not_written(self):
        self.desk.write(10, {"text": "  "})
        self.assertFalse(self.path.exists())
        self.desk.write(10, {"text": "a"})
        self.desk.write(10, {"text": "a "})
        self.assertEqual(self.desk.view[10].at, NOW)

    def test_two_pcs_with_one_folder(self):
        two = self.make()
        self.desk.wake(), two.wake()
        self.desk.write(10, {"text": "one"})
        self.now += 20
        two.write(20, {"text": "two"})
        self.desk.wake()
        self.assertEqual({a: n.text for a, n in self.desk.view.items()}, {10: "one", 20: "two"})

    def test_a_full_disk_loses_nothing(self):
        with mock.patch.object(jt.safe_store, "atomic_write_json", side_effect=OSError):
            self.desk.write(10, {"text": "a"})
        self.assertEqual(self.desk.view[10].text, "a")
        self.play()
        self.assertEqual(jt.load(self.path)["accounts"][SID]["10"]["text"], "a")

    def test_the_folder_is_moving(self):
        folder_move.MOVING.set()
        self.addCleanup(folder_move.MOVING.clear)
        self.desk.write(10, {"text": "a"})
        self.assertFalse(self.path.exists())
        folder_move.MOVING.clear()
        self.play()
        self.assertTrue(self.path.exists())

    def test_each_account_has_its_own(self):
        self.s.steam_id = ""
        self.desk.write(10, {"text": "before"})
        self.s.steam_id = SID
        self.desk.options_changed()
        self.desk.wake()
        self.assertEqual(self.desk.view[10].text, "before")
        self.s.steam_id = OTHER
        self.desk.options_changed()
        self.assertEqual(self.desk.view, {})
        self.desk.wake()
        self.assertEqual(self.desk.view, {})
        self.desk.write(10, {"text": "mine"})
        self.assertEqual({k: v["10"]["text"] for k, v in jt.load(self.path)["accounts"].items()}, {SID: "before", OTHER: "mine"})

    def test_a_note_outlives_its_game(self):
        self.desk.write(20, {"text": "refunded"})
        self.engine.games = [Game(10, "Alpha")]
        row = self.desk.row(20, "tools")
        self.assertEqual((row.name, row.here, row.state), ("Beta", False, ""))
        self.assertEqual([r.appid for r in self.desk.rows("tools")], [20, 10])       # and no redistributables
        self.engine.games = None
        self.assertEqual([r.appid for r in self.desk.rows("tools")], [20])

    def test_off_says_nothing(self):
        self.desk.write(10, {"text": "a"})
        self.play()
        self.play(10, seconds=3600)
        self.play()
        self.assertEqual((self.seen, self.phoned), ([], []))

    def test_start_shows_the_note(self):
        self.s.jot_tell, self.s.jot_phone = "start", True
        self.desk.write(10, {"text": "secret cave"})
        self.play()
        self.play(10, 20)
        self.assertEqual(self.seen, [(self.engine.t("jot_title"), "Alpha: secret cave")])
        self.assertNotIn("secret", str(self.phoned) + str(self.logged))
        self.assertEqual((len(self.phoned), len(self.logged)), (1, 1))
        self.play()
        self.play(10)
        self.assertEqual(len(self.seen), 1)                     # not again within the hour
        self.play(seconds=3600)
        self.play(10)
        self.assertEqual(len(self.seen), 2)

    def test_stop_asks(self):
        self.s.jot_tell = "stop"
        self.play()
        self.play(10, seconds=300)
        self.play()
        self.assertEqual(self.seen, [])                         # five minutes are not worth a note
        self.play(10, seconds=1200)
        self.play()
        self.assertIn("Alpha", self.seen[0][1])
        self.s.jot_known = True
        self.play(10, seconds=1200)
        self.play()
        self.assertEqual(len(self.seen), 1)

    def test_limits_of_the_reminder(self):
        self.s.jot_tell, self.s.jot_pinned = "both", True
        self.desk.write(10, {"text": "a"})
        self.play()
        self.play(10, seconds=1200)
        self.play()
        self.assertEqual(self.seen, [])
        self.s.jot_pinned, self.s.jot_never = False, [10]
        self.play(10, seconds=1200)
        self.play()
        self.assertEqual(self.seen, [])

    def test_what_ran_before_is_no_news(self):
        self.s.jot_tell = "both"
        self.desk.write(10, {"text": "a"})
        self.play(10)
        self.assertEqual(self.seen, [])
        self.now += 9 * 3600                                    # asleep
        self.play()
        self.assertEqual(self.seen, [])

    def test_a_hidden_game_is_not_named(self):
        self.s.jot_tell, self.s.jot_phone, self.s.hidden_games = "start", True, [10]
        self.desk.write(10, {"text": "a"})
        self.play()
        self.play(10)
        self.assertEqual((self.seen, self.phoned, self.logged), ([], [], []))
        self.assertIsNone(self.desk.row(10, "tools"))
        self.assertFalse(self.desk.action("jot_set", {"appid": 10, "text": "b"})["ok"])

    def test_the_phone_writes(self):
        do = lambda **b: self.desk.action("jot_set", b)  # noqa: E731
        self.assertTrue(do(appid=10, text="a", seen=0)["ok"])
        self.assertEqual(do(appid=10, text="b", seen=0), {"ok": False, "error": self.engine.t("jot_changed")})
        self.assertTrue(do(appid=10, rating=70, pin=True, seen=NOW, state="dropped")["ok"])
        self.pile.mark.assert_called_once_with([10], "dropped")
        self.assertEqual(self.desk.view[10], jt.Note(NOW + 1, "Alpha", "a", 70, True))
        self.assertTrue(do(appid=10, state="")["ok"])
        for bad in ({"appid": True}, {"appid": 99}, {}, {"appid": 10, "text": 5}, {"appid": 10, "rating": 101}, {"appid": 10, "rating": True}, {"appid": 10, "rating": -1}, {"appid": 10, "pin": 1},
                    {"appid": 10, "state": "going"}, {"appid": 10, "state": []}, {"appid": 20, "state": "done"}):
            self.assertFalse(do(**bad)["ok"], bad)
        self.assertFalse(self.desk.action("jot_x", {"appid": 10})["ok"])
        self.busy = True
        self.assertFalse(do(appid=10, text="c", seen=NOW + 1)["ok"])
        self.assertEqual(self.desk.view[10].text, "a")

    # -- v3.5.7 ----------------------------------------------------------------------------------
    def test_the_other_pc_is_not_overwritten_unseen(self):
        """Only the rating is changed here, but the text is newer on the disk."""
        two = self.make()
        self.desk.write(10, {"text": "old"})
        two.wake()
        self.now += 1
        self.desk.write(10, {"text": "new"})
        self.now += 1
        self.assertFalse(two.write(10, {"text": "mine"}, seen=NOW))
        self.assertTrue(two.write(10, {"rating": 80}))
        self.assertEqual((two.view[10].text, two.view[10].rating), ("new", 80))
        self.now += 1
        self.assertFalse(self.desk.action("jot_set", {"appid": 10, "text": "phone", "seen": NOW + 1})["ok"])
        self.assertEqual(jt.load(self.path)["accounts"][SID]["10"]["text"], "new")

    def test_clearing_spares_what_is_new(self):
        self.desk.write(10, {"text": "a"})
        self.desk.write(20, {"text": "b"})
        seen = {a: n.at for a, n in self.desk.view.items()}
        self.make().write(20, {"text": "b2"})
        with mock.patch.object(jt, "save", side_effect=jt.save) as save:
            self.assertFalse(self.desk.clear(seen))
        self.assertEqual(({a: n.text for a, n in self.desk.view.items()}, save.call_count), ({10: "", 20: "b2"}, 1))
        self.assertFalse(self.desk.clear({20: self.desk.view[20].at}, account=OTHER))
        self.assertTrue(self.desk.clear({20: self.desk.view[20].at}, account=SID))

    def test_a_page_of_another_account(self):
        self.s.steam_id = OTHER
        self.assertFalse(self.desk.write(10, {"text": "a"}, account=SID))
        self.assertEqual(self.desk.view, {})
        self.assertTrue(self.desk.write(10, {"text": "a"}, account=jd.play_history.UNKNOWN))

    def test_a_switch_loses_nothing_unsaved(self):
        self.desk.wake()
        with mock.patch.object(jt.safe_store, "atomic_write_json", side_effect=OSError):
            self.desk.write(10, {"text": "a"})
            self.s.steam_id = OTHER
            self.desk.other_account()
        self.assertEqual(self.desk.view, {})
        self.desk.wake()
        self.assertEqual(self.desk.view, {})                    # not shown to the other person
        self.play()
        self.assertEqual({k: v for k, v in jt.load(self.path)["accounts"].items() if v}, {SID: {"10": mock.ANY}})

    def test_a_locked_file_is_left_alone(self):
        """Another program holds the file: what can be read is the old backup, and that must not replace it."""
        self.desk.write(10, {"text": "a"})
        def locked(path, **_k):
            jt.safe_store._last_status[jt.safe_store._key(path)] = jt.safe_store.STATUS_LOCKED
            return {}
        before = self.path.read_text()
        with mock.patch.object(jt.safe_store, "read_json", locked):
            self.desk.write(20, {"text": "b"})
        self.assertEqual((self.path.read_text(), self.desk.view[20].text), (before, "b"))
        self.play()
        self.assertEqual(set(jt.load(self.path)["accounts"][SID]), {"10", "20"})

    def test_the_file_is_read_without_a_window(self):
        self.desk.write(10, {"text": "a"})
        again = self.make()
        again.tick(1.0)
        self.assertEqual((again.loaded, len(again.view)), (True, 1))
        self.changed.assert_called_once()

    def test_a_sleep_is_not_played(self):
        self.s.jot_tell = "stop"
        self.play()
        self.play(10, seconds=3600)
        self.now += 9 * 3600
        self.play(10, seconds=300)
        self.play()
        self.assertEqual(len(self.seen), 1)
        self.assertIn(jd.format_eta_duration(self.engine.t, 3600 + 270), self.seen[0][1])
        self.play(10, seconds=1200)
        self.now -= 7200                                        # the clock is put back
        self.play(10, seconds=300)
        self.play()
        self.assertIn(jd.format_eta_duration(self.engine.t, 1470), self.seen[1][1])

    def test_a_game_is_left_out_while_it_runs(self):
        self.s.jot_tell = "both"
        self.desk.write(10, {"text": "a"})
        self.play()
        self.play(10, seconds=1200)
        self.seen.clear()
        self.s.jot_never = [10]
        self.play(10)
        self.assertEqual(self.seen, [])                         # it did not end
        self.s.jot_never = []
        self.play(10)
        self.assertEqual(self.seen, [])                         # and does not start

    def test_new_words_are_shown_at_once(self):
        self.s.jot_tell = "start"
        self.desk.write(10, {"text": "a"})
        self.play()
        self.play(10)
        self.play()
        self.desk.write(10, {"text": "b"})
        self.play(10)
        self.assertEqual([x[1] for x in self.seen], ["Alpha: a", "Alpha: b"])

    def test_the_first_change_of_the_scale_is_told(self):
        self.s.jot_scale = "ten"
        self.desk.options_changed()
        self.changed.assert_called_once()
        self.desk.options_changed()
        self.changed.assert_called_once()

    def test_the_page_of_any_game(self):
        self.s.hidden_games = [10]
        self.assertEqual((self.desk.page(10).name, self.desk.page(10).here), ("Alpha", True))
        self.engine.games = None
        self.assertEqual((self.desk.page(77, "Other").name, self.desk.page(78).name), ("Other", "App 78"))
        self.desk.write(77, {"text": "x"}, name="Other")
        self.assertEqual(self.desk.view[77].name, "Other")

    def test_long_notes_fit_through_the_relay(self):
        from steam_idle.remote_relay import MAX_ANSWER
        for letter in ("Ж", "🎮"):
            for i in range(200):
                self.desk._mine()[str(1000 + i)] = jt._raw(jt.Note(NOW, "Ж" * 200, letter * 2000, 50))
            self.desk._publish()
            page = remote_jotter.answer(self.desk, {"show": "noted", "limit": "500"})
            self.assertLess(len(json.dumps(page)), MAX_ANSWER // 2)
            self.assertTrue(page["items"])

    def test_the_page_of_the_phone(self):
        self.engine.games = [Game(i, f"G{i}") for i in range(1000, 1200)]
        for i in range(1000, 1200):
            self.desk._mine()[str(i)] = jt._raw(jt.Note(NOW, "", "x" * 2000, 50))
        self.desk._publish()
        got, offset = [], 0
        while True:
            page = remote_jotter.answer(self.desk, {"show": "noted", "offset": str(offset), "limit": "500"})
            self.assertLess(len(json.dumps(page)), 400_000)
            if not page["items"]:
                break
            got += [i["appid"] for i in page["items"]]
            offset += len(page["items"])
        self.assertEqual(got, list(range(1000, 1200)))
        self.assertEqual((page["total"], page["average"], page["counts"]["rated"], page["max"]), (200, 50, 200, jt.TEXT_MAX))
        page = remote_jotter.answer(self.desk, {"show": "nonsense", "q": "G1005"})
        self.assertEqual((page["show"], [i["name"] for i in page["items"]]), ("noted", ["G1005"]))


class Texts(unittest.TestCase):
    def test_every_language(self):
        self.assertEqual(set(TEXTS), set(LANGUAGE_NAMES))
        for lang, texts in TEXTS.items():
            self.assertEqual(set(texts), set(TEXTS["en"]), lang)
            self.assertEqual([k for k, v in texts.items() if not v.strip() or "—" in v], [], lang)


class TheServer(unittest.TestCase):
    def test_the_server_without_a_window(self):
        """The real engine: a phone writes, the list has it, the game starts, the note is shown."""
        from steam_idle.headless import Engine, Options
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name) / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)
        e = Engine(Options(modes=(), wait_minutes=0, status_minutes=0), echo=lambda _l: None, probe=lambda *_a: "ready")
        e.settings, e.games = Settings(language="en", steam_id=SID, hidden_games=[], jot_tell="start"), None

        def finish():
            end = time.monotonic() + 10
            while (e.pile._thread is not None or not e.events.empty()) and time.monotonic() < end:
                time.sleep(0.002) if e.events.empty() else e.events.get()()
        self.assertEqual(e.remote_jotter({})["items"], [])
        finish()
        e.games = [Game(10, "Alpha", 600), Game(20, "Beta")]
        e.jotter.wake()
        self.assertTrue(e.remote_action("jot_set", {"appid": 10, "text": "Cave", "rating": 80, "seen": 0})["ok"])
        finish()
        page = e.remote_jotter({"show": "noted"})
        self.assertEqual([(i["name"], i["text"], i["rating"], i["here"]) for i in page["items"]], [("Alpha", "Cave", 80, True)])
        self.assertTrue(e.remote_action("jot_set", {"appid": 10, "state": sp.DONE})["ok"] or not page["items"][0]["state"])
        finish()
        notes = []
        e._emit = lambda kind, value: notes.append((kind, value))
        with mock.patch.object(jd, "can_watch", lambda: True), mock.patch.object(e._jotter_games, "foreign", side_effect=[set(), {10}]):
            e.jotter.tick(100.0)
            e.jotter.tick(200.0)
        self.assertIn(("event_note", (e.t("jot_title"), "Alpha: Cave")), notes)
        e.jotter.options_changed()
        e.jotter.other_account()
        self.assertEqual(e.remote_jotter({"show": "noted"})["items"], [])


if __name__ == "__main__":
    unittest.main()
