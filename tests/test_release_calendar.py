"""The release calendar of the wishlist (v2.8.1), without asking Steam."""
from __future__ import annotations

import datetime as dt
import io
import json
import tempfile
import unittest
import urllib.error
import urllib.parse
from pathlib import Path
from unittest import mock

from steam_idle import config as cfg, folder_merge, folder_move, i18n, outlets, release_calendar as rc
from steam_idle.i18n import Translator
from steam_idle.release_desk import ReleaseDesk, line, message

texts = i18n.area("release_calendar")


def here(text: str) -> float:
    """A moment on the clock of this PC."""
    return dt.datetime.fromisoformat(text).timestamp()


def utc(text: str) -> float:
    return dt.datetime.fromisoformat(text).replace(tzinfo=dt.timezone.utc).timestamp()


NOW = here("2026-12-26 12:00")
OPTIONS = rc.options_from({})
ME = "76561197960287930"


def item(appid: int, name: str, stamp: float = 0, shown: str = "date_full", **more) -> dict:
    """A row as Steam sends it (looked up on 26 December 2026)."""
    release = {"is_coming_soon": True, "coming_soon_display": shown}
    if stamp:
        release["steam_release_date"] = int(stamp)
    if more.pop("early", False):
        release["is_early_access"] = True
    return {"appid": appid, "name": name, "type": 0, "is_coming_soon": True, "release": release, **more}


def out(appid: int, name: str, stamp: float) -> dict:
    return {"appid": appid, "name": name, "type": 0, "release": {"steam_release_date": int(stamp)}}


ROWS = [item(1, "Tomorrow", here("2026-12-27 18:00")), item(2, "In a month", utc("2027-01-31 08:00"), "date_month"),
        item(3, "In a quarter", utc("2027-03-31 07:00"), "date_quarter"), item(4, "In a year", utc("2028-12-31 08:00"), "date_year"),
        item(5, "The Witcher 4", shown="text_tba"), item(6, "Early bird", here("2027-01-05 10:00"), early=True),
        item(7, "A soundtrack", here("2027-01-05 10:00"), type=11), out(8, "Just out", here("2026-12-20 10:00")),
        out(9, "Long out", here("2013-07-09 10:00"))]


def answer(rows=ROWS, steam_id: str = ME, missing=()) -> rc.Answer:
    entries = tuple(e for e in map(rc.parse_entry, rows) if e)
    return rc.Answer(steam_id, frozenset(e.appid for e in entries) | frozenset(missing), entries, frozenset(missing))


class Folder(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(self.dir)

    def memory(self, rows=ROWS) -> rc.Memory:
        m = rc.Memory(self.dir / rc.STATE_FILE)
        m.answer(answer(rows), NOW)
        return m


class ReadingTests(unittest.TestCase):
    def test_dates_are_never_made_up(self):
        found = {e.appid: e for e in answer().entries}
        self.assertEqual({a: rc.date_text(e) for a, e in found.items()}, {
            1: "2026-12-27", 2: "2027-01", 3: "2027 Q1", 4: "2028", 5: "", 6: "2027-01-05", 7: "2027-01-05",
            8: "2026-12-20", 9: "2013-07-09"})
        self.assertEqual((found[3].first, found[3].day), (dt.date(2027, 1, 1), dt.date(2027, 3, 31)))
        self.assertEqual(found[4].first, dt.date(2028, 1, 1))
        self.assertTrue(found[6].early and found[7].extra)
        self.assertFalse(found[8].coming)

    def test_an_unknown_way_of_showing_is_no_day(self):
        self.assertEqual(rc.parse_entry(item(1, "X", NOW, "date_decade")).precision, rc.OPEN)
        self.assertEqual(rc.parse_entry(item(1, "X", 0, "date_full")).precision, rc.OPEN)

    def test_broken_rows(self):
        for row in (None, 5, {}, {"appid": 5}, {"appid": "x", "name": "X"}, {"name": "X"}):
            self.assertIsNone(rc.parse_entry(row), row)
        self.assertEqual(rc.parse_entry({"appid": 5, "name": "X", "release": "?"}).precision, rc.OPEN)
        self.assertIsNone(rc.Entry(1, "X", rc.DAY, 1e30).day)

    def look(self, wished: int, fail=()):
        asked = []

        def opener(request, timeout=0):
            url = urllib.parse.urlsplit(request.full_url)
            query = urllib.parse.parse_qs(url.query)
            if "GetWishlist" in url.path:
                return io.BytesIO(json.dumps({"response": {"items": [{"appid": i + 1} for i in range(wished)]}}).encode())
            data = json.loads(query["input_json"][0])
            asked.append(data)
            if len(asked) in fail:
                raise urllib.error.URLError("gone")
            return io.BytesIO(json.dumps({"response": {"store_items": [
                item(x["appid"], f"Game {x['appid']}", NOW) for x in data["ids"]]}}).encode())

        return rc.look(ME, "", "DE", "german", opener=opener), asked

    def test_asks_fifty_at_a_time(self):
        found, asked = self.look(120)
        self.assertEqual([len(a["ids"]) for a in asked], [50, 50, 20])
        self.assertEqual(asked[0]["context"], {"language": "german", "country_code": "DE"})
        self.assertTrue(asked[0]["data_request"]["include_release"])
        self.assertEqual((len(found.entries), len(found.wished), found.missing), (120, 120, frozenset()))

    def test_errors(self):
        found, _asked = self.look(120, fail=(2,))
        self.assertEqual((len(found.entries), len(found.missing)), (70, 50))
        for wished, fail, code in ((0, (), rc.EMPTY), (10, (1,), rc.NET)):
            with self.assertRaises(rc.SourceError) as caught:
                self.look(wished, fail)
            self.assertEqual(caught.exception.code, code)
        with self.assertRaises(rc.SourceError) as caught:
            rc.look("", "", "DE", "german")
        self.assertEqual(caught.exception.code, rc.NO_ID)
        with mock.patch.object(rc.wishlist, "fetch_wishlist", return_value=None), self.assertRaises(rc.SourceError) as caught:
            rc.look(ME, "", "DE", "german")
        self.assertEqual(caught.exception.code, rc.NET)


class RuleTests(Folder):
    def test_order_and_switches(self):
        m = self.memory()
        names = lambda **o: [r.entry.appid for r in rc.rows(m, rc.options_from(o), NOW)]      # noqa: E731
        self.assertEqual(names(), [1, 7, 6, 2, 3, 4, 5, 8])
        self.assertEqual(names(cal_extras=False, cal_early=False), [1, 2, 3, 4, 5, 8])
        self.assertEqual(names(cal_rough=False), [1, 7, 6, 5, 8])
        self.assertEqual(names(cal_undated=False), [1, 7, 6, 2, 3, 4, 8])
        self.assertEqual(names(cal_past_days=3), [1, 7, 6, 2, 3, 4, 5])
        self.assertNotIn(9, m.entries)              # out for years: not even remembered
        first = rc.rows(m, OPTIONS, NOW)[0]
        self.assertEqual((first.days, first.out), (1, False))

    def test_what_has_changed(self):
        m = self.memory()
        rows = [item(1, "Tomorrow", here("2027-02-01 10:00")), item(2, "In a month", here("2027-01-20 10:00")),
                item(3, "In a quarter", utc("2027-12-31 08:00"), "date_year"), item(4, "In a year", utc("2028-12-31 08:00"), "date_year"),
                item(5, "The Witcher 4", utc("2027-12-31 08:00"), "date_year"), out(6, "Early bird", NOW),
                item(7, "A soundtrack", here("2027-01-05 23:00")), item(10, "New wish", here("2027-05-05 10:00"))]
        news = {n.entry.appid: (n.kind, n.before) for n in m.answer(answer(rows), NOW)}
        self.assertEqual(news, {1: (rc.MOVED, "2026-12-27"), 2: (rc.DATED, "2027-01"), 3: (rc.MOVED, "2027 Q1"),
                                5: (rc.DATED, ""), 6: (rc.OUT, "2027-01-05")})
        self.assertNotIn(8, m.entries)              # no longer on the wishlist
        self.assertEqual(m.answer(answer(rows), NOW), [])

    def test_first_look_and_other_account_are_no_news(self):
        m = rc.Memory(self.dir / "x.json")
        self.assertEqual(m.answer(answer(), NOW), [])
        self.assertEqual(m.answer(answer([out(1, "Tomorrow", NOW)], "76561197960287931"), NOW), [])
        self.assertFalse(m.fits(ME))
        self.assertTrue(m.fits(""))

    def test_a_missing_answer_keeps_the_old_date(self):
        m = self.memory()
        self.assertEqual(m.answer(answer(ROWS[1:], missing=(1,)), NOW + 60), [])
        self.assertEqual((rc.date_text(m.entries[1]), m.error), ("2026-12-27", rc.NET))
        m.answer(rc.NET, NOW + 120)
        self.assertEqual((len(m.entries), m.good, m.checked), (8, NOW + 60, NOW + 120))

    def test_reminders_ring_once_per_date(self):
        m = self.memory()
        o = rc.options_from({"cal_days_before": 2, "cal_days_first": 14})
        self.assertEqual({(n.entry.appid, n.days) for n in rc.reminders(m, o, NOW)}, {(1, 1), (6, 10), (7, 10)})
        self.assertEqual(rc.reminders(m, o, NOW), [])
        later = here("2027-01-03 12:00")
        self.assertEqual({n.entry.appid for n in rc.reminders(m, o, later)}, {6, 7})      # the second step
        self.assertEqual(rc.reminders(m, o, later + 86400), [])
        m.answer(answer([item(6, "Early bird", here("2027-01-06 10:00"))]), later)
        self.assertEqual([n.entry.appid for n in rc.reminders(m, o, later + 86400)], [6])      # a new date rings again

    def test_no_reminder_at_night_or_for_muted_games(self):
        m = self.memory()
        self.assertEqual(rc.reminders(m, OPTIONS, here("2026-12-26 08:59")), [])
        self.assertEqual(rc.reminders(m, rc.options_from({"cal_tell": ["out"]}), NOW), [])
        m.muted[1] = NOW
        self.assertEqual(rc.reminders(m, OPTIONS, NOW), [])
        self.assertTrue(rc.rows(m, OPTIONS, NOW)[0].muted)
        moved = rc.News(rc.MOVED, m.entries[1], "2027")
        self.assertEqual(rc.worth_telling(m, OPTIONS, [moved]), [])
        m.muted.clear()
        self.assertEqual(rc.worth_telling(m, OPTIONS, [moved]), [moved])
        self.assertEqual(rc.worth_telling(m, rc.options_from({"cal_tell": []}), [moved]), [])

    def test_when_to_look(self):
        m = self.memory()
        hour = 3600
        self.assertFalse(rc.due(m, OPTIONS, NOW + 11 * hour))
        self.assertTrue(rc.due(m, OPTIONS, NOW + 12 * hour))
        self.assertTrue(rc.due(m, OPTIONS, NOW - 10))               # the clock was wrong
        self.assertFalse(rc.due(m, rc.options_from({"cal_on": False}), NOW + 99 * hour))
        m.error = rc.NET
        self.assertTrue(rc.due(m, OPTIONS, NOW + hour))
        m.error = rc.EMPTY                                          # private: nothing to hurry for
        self.assertFalse(rc.due(m, OPTIONS, NOW + hour))
        m.error, struck = "", here("2026-12-27 18:00")
        slow = rc.options_from({"cal_hours": 168})
        self.assertFalse(rc.due(m, slow, struck + 60))
        self.assertTrue(rc.due(m, slow, struck + 200))
        self.assertFalse(rc.due(m, rc.options_from({"cal_hours": 168, "cal_on_time": False}), struck + 200))
        m.checked = struck + 200                                    # late: every hour, but not for ever
        self.assertFalse(rc.due(m, slow, struck + 300))
        self.assertTrue(rc.due(m, slow, struck + 200 + hour))
        self.assertFalse(rc.due(m, slow, struck + rc.LATE + hour))

    def test_options_are_checked(self):
        o = rc.options_from({"cal_on": "yes", "cal_hours": 9999, "cal_days_before": 0, "cal_from_hour": "x", "cal_view": "year",
                             "cal_week": ["monday"], "cal_tell": ["moved", "nonsense"]})
        self.assertEqual((o["cal_on"], o["cal_hours"], o["cal_days_before"], o["cal_from_hour"], o["cal_view"], o["cal_week"], o["cal_tell"]),
                         (True, 168, 1, 9, "month", "auto", ["moved"]))
        s = cfg.Settings()
        self.assertEqual({k: getattr(s, k) for k in OPTIONS}, OPTIONS)       # one default, not two


class FileTests(Folder):
    def test_saved_and_read_again(self):
        m = self.memory()
        m.muted[2] = NOW
        rc.reminders(m, OPTIONS, NOW)
        m.save()
        again = rc.Memory(m.path)
        for part in ("entries", "told", "muted", "steam_id", "checked", "good", "error", "wished"):
            self.assertEqual(getattr(again, part), getattr(m, part), part)

    def test_broken_file(self):
        path = self.dir / rc.STATE_FILE
        for text in ("", "[]", '{"games": {"x": 1, "5": {"name": 7, "precision": "eon"}, "6": {}}, "told": 5, "muted": {"a": 1}}'):
            path.write_text(text, encoding="utf-8")
            m = rc.Memory(path)
            self.assertEqual((m.entries, m.told, m.muted), ({}, {}, {}))

    def test_moves_and_merges_with_the_data_folder(self):
        self.assertTrue(folder_move._DATA_FILE.fullmatch(rc.STATE_FILE))
        a = {"games": {"1": {"name": "Old"}}, "told": {"x": 1}, "muted": {"5": 1}}
        b = {"games": {"2": {"name": "New"}}, "told": {"x": 2, "y": 1}, "muted": {}}
        got = folder_merge.merge_json(rc.STATE_FILE, a, b, True)
        self.assertEqual((got["games"], got["told"], got["muted"]), (b["games"], {"x": 2, "y": 1}, {"5": 1}))

    def test_calendar_file(self):
        rows = rc.rows(self.memory([item(1, "Fun, games; and \\ more " + "ü" * 60, here("2026-12-31 10:00")), *ROWS[1:5]]), OPTIONS, NOW)
        text = rc.to_ics(rows, "Release calendar", NOW)
        self.assertEqual(text.count("BEGIN:VEVENT"), 1)             # a quarter is not a day
        self.assertIn("DTSTART;VALUE=DATE:20261231\r\nDTEND;VALUE=DATE:20270101\r\n", text)
        self.assertIn("SUMMARY:Fun\\, games\\; and \\\\ more ", text)
        self.assertIn("UID:steam-app-1@", text)
        self.assertTrue(all(len(x.encode()) <= 75 for x in text.split("\r\n")))
        self.assertIn("ü" * 60, text.replace("\r\n ", ""))
        self.assertTrue(text.endswith("END:VCALENDAR\r\n"))


class DeskTests(Folder):
    def setUp(self) -> None:
        super().setUp()
        self.now, self.rows, self.said, self.jobs, self.asked = NOW, ROWS, [], [], 0
        self.settings = cfg.Settings(steam_id=ME)
        say = lambda way: lambda *note: self.said.append((way, *note))      # noqa: E731
        self.desk = ReleaseDesk(lambda: self.settings, lambda: Translator("en"), log=say("log"), post=self.jobs.append,
                                changed=lambda: None, desktop=say("pc"), phone=say("phone"), out=say("out"),
                                look=self.look, owner=lambda s: s.steam_id, clock=lambda: self.now)

    def look(self, steam_id, _key, _country, _language, **_more):
        self.asked += 1
        if isinstance(self.rows, str):
            raise rc.SourceError(self.rows)
        return answer(self.rows, steam_id)

    def finish(self) -> None:
        self.desk._thread.join(10)
        self.jobs.pop()()

    def test_a_whole_life(self):
        self.desk.tick(0.0)
        self.desk.tick(10.0)
        self.assertEqual(self.asked, 0)             # the start of the program is left alone
        self.desk.tick(100.0)
        self.assertTrue(self.desk.view.running)
        self.finish()
        self.assertEqual((self.desk.view.coming, self.desk.view.dated, self.desk.view.wished), (7, 3, 9))
        self.assertEqual([s[0] for s in self.said], ["log", "pc", "phone", "out"])
        self.assertEqual(self.said[1][2], "Tomorrow comes out tomorrow")
        self.assertIn("https://store.steampowered.com/app/1/", self.said[2][2])
        self.assertNotIn("Tomorrow", self.said[2][3])               # the version without names
        self.said.clear()
        self.desk.tick(200.0)
        self.assertEqual((self.said, self.asked), ([], 1))
        self.now, self.rows = here("2026-12-27 18:05"), [out(1, "Tomorrow", here("2026-12-27 18:00")), *ROWS[1:]]
        self.desk.tick(300.0)
        self.finish()
        self.assertEqual([s[2] for s in self.said if s[0] == "pc"], ["Tomorrow is out!"])

    def test_switches_for_the_ways(self):
        self.settings.cal_desktop = self.settings.cal_phone = False
        self.desk.start()
        self.finish()
        self.assertEqual([s[0] for s in self.said], ["log", "out", "log"])

    def test_error_is_named_once(self):
        self.rows = rc.EMPTY
        self.assertTrue(self.desk.start())
        self.assertFalse(self.desk.start())
        self.finish()
        self.assertEqual(len(self.said), 1)
        self.assertIn("private", self.said[0][1])
        self.now += 13 * 3600
        self.desk.tick(0.0)
        self.desk.tick(100.0)
        self.finish()
        self.assertEqual(len(self.said), 1)

    def test_other_account_is_asked_at_once_but_not_all_the_time(self):
        self.desk.start()
        self.finish()
        self.settings.steam_id, self.rows = "76561197960287931", rc.EMPTY
        self.desk.options_changed()
        self.assertEqual(self.desk.view.rows, ())                   # the wishes of somebody else
        self.desk.tick(1.0)
        self.finish()
        for i in range(5):
            self.desk.tick(100.0 * (i + 1))
        self.assertEqual(self.asked, 2)
        self.assertEqual(self.desk.view.rows, ())

    def test_stopped_answer_is_dropped(self):
        self.desk.start()
        self.desk.stop()
        self.finish()
        self.assertEqual((self.desk.view.good, self.desk.running, self.said), (0.0, False, []))

    def test_an_odd_error_does_not_end_the_calendar(self):
        self.desk._look = mock.Mock(side_effect=KeyError("x"))
        self.desk.start()
        self.finish()
        self.assertEqual(self.desk.view.error, rc.NET)

    def test_mute(self):
        self.desk.start()
        self.finish()
        self.desk.mute([1], True)
        self.assertTrue(self.desk.view.rows[0].muted)
        self.assertIn(1, rc.Memory(self.dir / rc.STATE_FILE).muted)
        self.desk.mute([1], False)
        self.assertFalse(self.desk.view.rows[0].muted)


class TextTests(unittest.TestCase):
    def test_all_languages(self):
        for lang, table in texts.TEXTS.items():
            self.assertTrue(all(table.values()), lang)
            self.assertEqual(i18n.TEXTS[lang]["cal_title"], table["cal_title"])
            t = Translator(lang)
            e = rc.Entry(1, "Some Game", rc.DAY, here("2027-01-05 10:00"))
            news = [rc.News(k, e, "2027", d) for k, d in ((rc.SOON, 0), (rc.SOON, 1), (rc.SOON, 9), (rc.OUT, 0), (rc.MOVED, 0), (rc.DATED, 0))]
            for n in news:
                self.assertIn("Some Game", line(t, n), lang)
            self.assertIn("2027-01-05", line(t, news[4]))
            self.assertNotIn("{", message(t, news, True))
        self.assertIn("no date yet", line(Translator("en"), rc.News(rc.MOVED, rc.Entry(1, "X"), "2027")))

    def test_long_lists_are_cut_and_what_is_out_comes_first(self):
        t = Translator("en")
        news = [rc.News(rc.SOON, rc.Entry(i, f"G{i}"), days=1) for i in range(1, 11)] + [rc.News(rc.OUT, rc.Entry(99, "Out"))]
        lines = message(t, news, False, 4).splitlines()
        self.assertEqual((len(lines), lines[0], lines[-1]), (5, "• Out is out!", "• and 7 more"))

    def test_outlets_know_the_kind(self):
        self.assertIn("release", outlets.DEFAULT_KINDS)
        self.assertIn("release", outlets.ICONS)
        for target in outlets.TARGETS:
            self.assertIn("release", getattr(cfg.Settings(), f"out_{target}_tell"))


if __name__ == "__main__":
    unittest.main()
