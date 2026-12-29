"""v2.5.4: public profiles as template for the unlock pace (several profiles, quality, kept files, nights, per game)."""
from __future__ import annotations

import json
import os
import re
import tempfile
import unittest
from datetime import datetime, timedelta
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

import test_qt_tools
from steam_idle import account_switch, config as cfg, folder_move, i18n, pace_templates as pt, scheduler, unlock_pacing as up, worker
from steam_idle.config import Settings, load_settings, save_settings
from steam_idle.i18n import LANGUAGE_NAMES, TEXTS

i18n_pace_templates = i18n.area("pace_templates")

ANNA, BEN, CLEO = "76561197960287930", "76561197960287931", "cleo"
START = 1_700_000_000
NAMES = ["A", "B", "C", "D"]
GOOD = {"C": START, "A": START + 600, "B": START + 4200, "D": START + 9000}
RATES = {"A": 90.0, "B": 50.0, "C": 20.0, "D": 5.0}


def options(**values) -> dict:
    base = {"mode": "friend", "friend": ANNA, "jitter": 0, "min_gap_seconds": 1, "max_gap_minutes": 0,
            "first_delay_minutes": 0}
    return up.normalize_options({"ach_pace_" + k: v for k, v in {**base, **values}.items()})


class Steam:
    """Answers like ``fetch_friend_times`` and remembers who was asked."""

    def __init__(self, **people) -> None:
        self.people, self.asked = people, []

    def __call__(self, _key, profile, _appid):
        self.asked.append(profile)
        answer = self.people[{ANNA: "anna", BEN: "ben", CLEO: "cleo"}[profile]]
        if isinstance(answer, str):
            raise up.FriendError(answer)
        return dict(answer)


class Finding(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name) / "pace_templates"

    def find(self, steam, now=START, **values) -> pt.Answer:
        return pt.find(options(**values), "key", 480, NAMES, self.folder, now, steam)

    def test_the_first_profile_that_fits(self) -> None:
        steam = Steam(anna="private", ben=GOOD, cleo=GOOD)
        got = self.find(steam, more=f"{BEN}, {CLEO}")
        self.assertEqual((got.number, got.cover, got.reasons, got.kept), (2, 100, ((1, "private"),), False))
        self.assertEqual(steam.asked, [ANNA, BEN])
        self.assertEqual(got.times, {"C": 1, "A": 601, "B": 4201, "D": 9001})

    def test_the_one_with_the_most(self) -> None:
        steam = Steam(anna={"A": START, "B": START + 9}, ben=GOOD)
        self.assertEqual(self.find(steam, more=BEN, pick="most").number, 2)
        self.assertEqual(self.find(steam, more=BEN).number, 1)

    def test_profiles_that_do_not_help(self) -> None:
        few = {"A": START, "B": 0, "C": 0, "D": 0}
        self.assertEqual(self.find(Steam(anna=few), min_cover=30).reasons, ((1, "few"),))
        self.assertEqual(self.find(Steam(anna=few), min_cover=20).number, 1)
        self.assertEqual(self.find(Steam(anna={"A": 0}), min_cover=0, keep_days=0).reasons, ((1, "few"),))
        self.assertEqual(self.find(Steam(anna=GOOD), friend="").reasons, ((1, "invalid"),))
        names = [f"N{i}" for i in range(10)]
        unlocker = {n: START + i // 4 for i, n in enumerate(names)}
        self.assertEqual(pt.judge(names, unlocker, options()), "bulk")
        self.assertEqual(pt.judge(names, unlocker, options(max_bulk=100)), "")
        self.assertEqual(pt.judge(names, {n: START + i * 60 for i, n in enumerate(names)}, options()), "")

    def test_kept_without_anything_personal(self) -> None:
        self.find(Steam(cleo=GOOD), friend=CLEO)
        text = (self.folder / "480.json").read_text("utf-8")
        for secret in (CLEO, str(START + 600), str(START + 9000), "key"):
            self.assertNotIn(secret, text.replace(f'"read": {START}', ""))
        self.assertEqual(json.loads(text)["version"], pt.VERSION)

    def test_kept_templates_also_work_offline(self) -> None:
        day, steam, offline = 86_400, Steam(anna=GOOD), Steam(anna="network")
        self.find(steam)
        again = self.find(steam, now=START + 29 * day)
        self.assertEqual((again.kept, steam.asked), (True, [ANNA]))
        self.assertFalse(self.find(steam, now=START + 31 * day).kept)
        late = self.find(offline, now=START + 90 * day)
        self.assertEqual((late.kept, late.number, late.reasons), (True, 1, ()))
        self.assertIsNone(self.find(Steam(anna="private"), now=START + 90 * day).times)
        self.assertIsNone(self.find(offline, keep_days=0).times)

    def test_nothing_is_kept_when_switched_off(self) -> None:
        self.find(Steam(anna=GOOD), keep_days=0)
        self.assertEqual(pt.kept(self.folder), [])

    def test_a_broken_file_is_just_read_again(self) -> None:
        self.folder.mkdir()
        for text in ("{", "[]", '{"profiles": 3}', '{"profiles": {"%s": {"read": "x", "times": 1}}}' % pt._mark(ANNA)):
            (self.folder / "480.json").write_text(text, "utf-8")
            self.assertFalse(self.find(Steam(anna=GOOD)).kept, text)

    def test_forget(self) -> None:
        self.find(Steam(anna=GOOD))
        (self.folder / "note.txt").write_text("mine", "utf-8")
        self.assertEqual(pt.forget(self.folder), 1)
        self.assertEqual([p.name for p in self.folder.iterdir()], ["note.txt"])


class Plans(unittest.TestCase):
    def plan(self, times=GOOD, locked=NAMES, **values):
        return up.build_plan(locked, NAMES, RATES, options(**values), times, lambda: 0.5)

    def test_order_and_pauses(self) -> None:
        self.assertEqual(self.plan(), [("C", 0.0), ("A", 600.0), ("B", 3600.0), ("D", 4800.0)])

    def test_only_the_order(self) -> None:
        self.assertEqual(self.plan(take="order", hours=4), [("C", 0.0), ("A", 3600.0), ("B", 3600.0), ("D", 3600.0)])

    def test_stretched_to_the_wanted_time(self) -> None:
        got = self.plan(stretch="total", hours=5)
        self.assertEqual([n for n, _ in got], ["C", "A", "B", "D"])
        self.assertAlmostEqual(sum(w for _, w in got), 5 * 3600)
        self.assertAlmostEqual(got[2][1] / got[1][1], 6)

    def test_a_holiday_in_the_profile_does_not_eat_the_time(self) -> None:
        holiday = {**GOOD, "D": START + 90 * 86_400}
        got = dict(self.plan(holiday, stretch="total", hours=5, max_gap_minutes=60))
        self.assertAlmostEqual(got["B"], got["D"])

    def test_missing_ones_in_between(self) -> None:
        times = {"A": START, "C": START + 1000, "D": START + 3000}      # B (50 %) is missing
        self.assertEqual(self.plan(times, missing="blend"), [("A", 0.0), ("B", 500.0), ("C", 500.0), ("D", 2000.0)])
        self.assertEqual([n for n, _ in self.plan(times)], ["A", "C", "D", "B"])
        self.assertEqual([n for n, _ in self.plan(times, missing="skip")], ["A", "C", "D"])

    def test_unknown_time_counts_as_missing(self) -> None:
        self.assertEqual([n for n, _ in self.plan({**GOOD, "C": 0}, missing="skip")], ["A", "B", "D"])


class Nights(unittest.TestCase):
    OPTS = options(night=True, night_from=23, night_to=7, night_spread=60)

    def test_waits_until_the_morning(self) -> None:
        evening = datetime(2026, 12, 25, 22, 30)
        self.assertEqual(up.night_wait(evening, 600, self.OPTS, lambda: 0.5), 600)
        wait = up.night_wait(evening, 3600, self.OPTS, lambda: 0.5)
        self.assertEqual(evening + timedelta(seconds=wait), datetime(2026, 12, 26, 7, 30))
        early = datetime(2026, 12, 26, 3, 0)
        self.assertEqual(early + timedelta(seconds=up.night_wait(early, 1, self.OPTS, lambda: 0)),
                         datetime(2026, 12, 26, 7, 0))

    def test_night_within_one_day_and_off(self) -> None:
        noon = datetime(2026, 12, 25, 12, 0)
        self.assertEqual(up.night_wait(noon, 60, options(night=True, night_from=9, night_to=17, night_spread=0)), 5 * 3600)
        self.assertEqual(up.night_wait(noon, 60, options(night_from=9, night_to=17)), 60)
        self.assertEqual(up.night_wait(noon, 60, options(night=True, night_from=9, night_to=9)), 60)

    def test_a_whole_plan_and_the_estimate(self) -> None:
        plan = up.clock_plan([(str(i), 7200.0) for i in range(30)], datetime(2026, 12, 25, 12, 0), self.OPTS, lambda: 0.5)
        self.assertFalse([due for _n, _w, due in plan if due.hour >= 23 or due.hour < 7])
        self.assertEqual(up.night_factor(self.OPTS), 1.5)
        self.assertEqual(up.night_factor(options()), 1.0)


class PerGame(unittest.TestCase):
    def test_own_profile_comes_first(self) -> None:
        games = {"480": f"https://steamcommunity.com/profiles/{BEN}/", "x": ANNA, "12": 5, "13": "a b"}
        self.assertEqual(up.clean_games(games), {"480": BEN})
        self.assertEqual(up.clean_games(None), {})
        base = options(more=CLEO, pick="most")
        self.assertEqual(up.profiles(up.for_game(base, games, 480)), [BEN, ANNA, CLEO])
        self.assertIs(up.for_game(base, games, 481), base)

    def test_lists_of_profiles(self) -> None:
        self.assertEqual(up.profiles(options(more=f"{ANNA}; {BEN} ?? , cleo cleo")), [ANNA, BEN, CLEO])
        self.assertEqual(up.bad_profiles(f"{BEN}, ??"), ["??"])
        self.assertEqual(len(up.profiles(options(more=",".join(f"pal{i}" for i in range(20))))), up.MAX_PROFILES)

    def test_options_travel_to_the_worker(self) -> None:
        opts = options(more=f"{BEN}, {CLEO}", night=True, night_to=8, stretch="total", pick="most")
        text = up.encode_options(opts)
        self.assertNotIn(" ", text)
        self.assertEqual(up.decode_options(text), {**opts, "ach_pace_more": f"{BEN},{CLEO}"})

    def test_saved_and_loaded(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            save_settings(Settings(ach_pace_games={"480": BEN}, ach_pace_night=True, ach_pace_more=CLEO), path)
            loaded = load_settings(path)
            self.assertEqual((loaded.ach_pace_games, loaded.ach_pace_night, loaded.ach_pace_more), ({"480": BEN}, True, CLEO))
            path.write_text(json.dumps({"ach_pace_games": ["x"]}), "utf-8")
            self.assertEqual(load_settings(path).ach_pace_games, {})

    def test_worker_uses_the_second_profile_and_names_nobody(self) -> None:
        text, said = up.encode_options(options(more=CLEO)), []
        args = worker.parse_args(["--appid", "480", "--achievements-only", "--achievements-pacing", text])
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(worker, "_global_rates", return_value=RATES), \
                mock.patch.dict(os.environ, {up.KEY_ENV: "abc", pt.DIR_ENV: tmp}), \
                mock.patch.object(worker, "say", lambda _a, line: said.append(line)), \
                mock.patch.object(up, "fetch_friend_times", Steam(anna="private", cleo=GOOD)):
            planner = worker._pacing_planner(args)
            self.assertEqual([n for n, _ in planner(NAMES, NAMES)], ["C", "A", "B", "D"])
            self.assertEqual(len(pt.kept(Path(tmp))), 1)
        self.assertEqual(planner.settle(5.0), 5.0)
        self.assertIn("profile 1 not usable for this game (private)", said[0])
        self.assertFalse([line for line in said if ANNA in line or CLEO in line or "abc" in line])

    def test_the_folder_can_be_moved(self) -> None:
        self.assertEqual(pt.folder().parent, cfg.CACHE_DIR)
        self.assertTrue(hasattr(scheduler, "pace_templates") and hasattr(folder_move, "_TEMPLATE"))
        self.assertIn("ach_pace_games", str(vars(account_switch)["PART_KEYS"]))


class Texts(unittest.TestCase):
    def test_every_language_has_every_text_with_its_places(self) -> None:
        self.assertEqual(set(i18n_pace_templates.TEXTS), set(LANGUAGE_NAMES))
        for lang, texts in i18n_pace_templates.TEXTS.items():
            for key, text in texts.items():
                want = sorted(re.findall(r"\{\w+\}", i18n_pace_templates.TEXTS["en"][key]))
                self.assertEqual(sorted(re.findall(r"\{\w+\}", text)), want, (lang, key))
                self.assertEqual(TEXTS[lang][key], text)


@unittest.skipUnless(test_qt_tools.HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class Window(test_qt_tools.QtToolsTest):
    def setUp(self) -> None:
        super().setUp()
        from steam_idle.qt_ui import pace_dialog
        self.pd = pace_dialog

        def at_once(_owner, work, done):
            done(work())

        for name, new in (("in_background", at_once), ("tell", lambda _w, text, **_k: self.said.append(text))):
            p = mock.patch.object(pace_dialog, name, new)
            p.start()
            self.addCleanup(p.stop)

    def dialog(self, steam):
        rows = [test_qt_tools.av.AchievementRow(n, f"Name {n}", percent=RATES[n], achieved=n == "A") for n in NAMES]
        rows.append(test_qt_tools.av.AchievementRow("S", "Server", protected=True))
        p = mock.patch.object(up, "fetch_friend_times", steam)
        p.start()
        self.addCleanup(p.stop)
        return self.open(self.pd.PaceDialog(self.win, 480, "Alpha", rows))

    def test_preview_and_own_profile(self) -> None:
        self.s.ach_pace_friend = ANNA
        self.s.ach_pace_mode = "friend"
        d = self.dialog(Steam(anna="private", ben=GOOD))
        self.assertEqual([r.name for r in d.table.model.rows()], ["B", "C", "D"])
        self.assertFalse(any(r.copied for r in d.table.model.rows()))
        self.assertIn(self.t("pace_err_private"), d.status.text())
        self.assertIn(self.t("pace_view_none"), d.status.text())
        self.assertFalse(d.drop_btn.isEnabled())
        d.box.setText("??")
        d.use()
        self.assertEqual((d.status.text(), self.s.ach_pace_games), (self.t("pace_err_invalid"), {}))
        d.box.setText(f"steamcommunity.com/profiles/{BEN}")
        d.use()
        self.assertEqual(self.s.ach_pace_games, {"480": BEN})
        self.assertEqual([r.name for r in d.table.model.rows()], ["C", "B", "D"])
        self.assertTrue(all(r.copied for r in d.table.model.rows()))
        self.assertNotIn(self.t("pace_view_off"), d.status.text())
        d.drop()
        self.assertEqual((self.s.ach_pace_games, d.box.text()), ({}, ""))
        self.assertEqual(self.said, [self.t("pace_view_saved", name="Alpha"), self.t("pace_view_dropped", name="Alpha")])

    def test_opened_from_the_achievements(self) -> None:
        page = self.achievements().achievements
        with mock.patch.object(self.ad, "show") as shown, mock.patch.object(up, "fetch_friend_times", Steam()):
            page.pace()
        d = shown.call_args[0][0]
        self.addCleanup(d.done, 0)
        self.assertIn(self.t("pace_view_off"), d.status.text())         # the setting itself stays as it was
        self.assertEqual(self.s.ach_pace_mode, "manual")

    def test_count_and_delete_on_the_cache_page(self) -> None:
        from steam_idle.qt_ui import settings_parts
        pt.save(pt.folder(), 480, ANNA, GOOD, START)
        part = settings_parts.PARTS["pace_templates"](SimpleNamespace(win=self.win, t=self.t), self.win)
        self.assertEqual(part.state.text(), self.t("pace_kept", n=1))
        part._forget()
        self.assertEqual(part.state.text(), self.t("pace_kept", n=0))
        self.assertEqual(pt.kept(pt.folder()), [])


# only the tests above, not once more those of the class it is built on
for _name in [n for n in dir(test_qt_tools.QtToolsTest) if n.startswith("test_") and n not in vars(Window)]:
    setattr(Window, _name, None)


if __name__ == "__main__":
    unittest.main()
