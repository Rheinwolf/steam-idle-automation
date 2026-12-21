"""v3.9.5: idling pauses while the account plays on another device."""

from __future__ import annotations

import base64
import io
import json
import os
import sys
import unittest
import urllib.error
import urllib.parse
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import other_device as od  # noqa: E402
from steam_idle.config import Settings, load_settings, save_settings  # noqa: E402

SID = "76561198000000001"
KEY = "A" * 32


def jwt(exp: float = 4e9) -> str:
    part = base64.urlsafe_b64encode(json.dumps({"exp": exp}).encode()).decode().rstrip("=")
    return f"h.{part}.s"


LOGIN = f"{SID}%7C%7C{jwt()}"


class FakeSteam:
    """Answers the two Steam APIs; ``None`` as an answer means "HTTP 500"."""

    def __init__(self, gameid=None, name="", visible=3, clients=None, good_token=None):
        self.gameid, self.name, self.visible = gameid, name, visible
        self.clients = clients or {}  # name -> list[(appid, name)] | None
        self.good_token = good_token
        self.down: set[str] = set()
        self.urls: list[str] = []

    def __call__(self, req, timeout=0):
        url = req.full_url
        self.urls.append(url)
        query = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(url).query))
        if "GetPlayerSummaries" in url:
            if "profile" in self.down:
                raise urllib.error.URLError("down")
            player = {"steamid": SID, "communityvisibilitystate": self.visible}
            if self.gameid is not None:
                player.update(gameid=str(self.gameid), gameextrainfo=self.name)
            return self._json({"response": {"players": [player]}})
        if "ajaxgetasyncconfig" in url:
            return self._json({"success": 1, "data": {"webapi_token": self.good_token}}) if self.good_token else io.BytesIO(b"<!DOCTYPE html>")
        if "devices" in self.down:
            raise urllib.error.URLError("down")
        if self.good_token and query["access_token"] != self.good_token:
            raise urllib.error.HTTPError(url, 401, "no", {}, io.BytesIO(b""))
        names = list(self.clients)
        if "GetAllClientLogonInfo" in url:
            return self._json({"response": {"sessions": [
                {"client_instanceid": str(i + 1), "machine_name": n, "os_name": "x"} for i, n in enumerate(names)]}})
        games = self.clients[names[int(query["client_instanceid"]) - 1]]
        if games is None:
            return self._json({"response": {}})
        return self._json({"response": {"client_info": {"machine_name": "x", "running_games": [
            {"appid": a, "extra_info": n} for a, n in games]}}})

    @staticmethod
    def _json(data):
        return io.BytesIO(json.dumps(data).encode())


class Case(unittest.TestCase):
    def probe(self, steam, *, ours=(), local=(), opts=None, key=KEY, login=LOGIN, clock=None, ignored=()):
        settings = Settings(**(opts or {}))
        memory = od.OwnMemory(clock) if clock else od.OwnMemory()
        prober = od.Prober(steam, community=lambda *_: steam, local=lambda: set(local), host="TOBI-PC", memory=memory)
        return prober.probe(od.options_from(settings), api_key=key, steam_id=SID, login_secure=login,
                            ours=ours, ignored=ignored)

    def ids(self, res):
        return [(h.appid, h.device) for h in res.hits]


class ProfileTests(Case):
    def test_own_idle_games_never_count(self):
        res = self.probe(FakeSteam(620, "Portal 2"), ours={620, 400}, login="")
        self.assertEqual(res.hits, [])
        self.assertEqual(res.states, {"profile": od.OK, "devices": od.NO_LOGIN})

    def test_game_on_another_device_counts(self):
        res = self.probe(FakeSteam(1145360, "Hades"), ours={620}, login="")
        self.assertEqual(res.hits, [od.Hit(1145360, "Hades")])

    def test_game_played_on_this_pc_is_not_another_device(self):
        self.assertEqual(self.probe(FakeSteam(1145360, "Hades"), local={1145360}, login="").hits, [])

    def test_just_stopped_idle_game_is_remembered(self):
        now = [0.0]
        memory = od.OwnMemory(lambda: now[0])
        prober = od.Prober(FakeSteam(620), local=set, host="x", memory=memory)
        ask = lambda ours: prober.probe(od.options_from(Settings()), api_key=KEY, steam_id=SID, ours=ours).hits  # noqa: E731
        self.assertEqual(ask({620}), [])
        now[0] = od.OWN_GRACE_SECONDS - 1
        self.assertEqual(ask(set()), [])
        now[0] = od.OWN_GRACE_SECONDS + 1
        self.assertEqual([h.appid for h in ask(set())], [620])

    def test_private_profile_is_no_answer(self):
        res = self.probe(FakeSteam(visible=1), login="")
        self.assertEqual(res.states["profile"], od.HIDDEN)
        self.assertEqual(res.answered, set())

    def test_non_steam_game_and_ignored_apps(self):
        shortcut = (3000000000 << 32) | 0x02000000
        self.assertEqual(self.probe(FakeSteam(shortcut, "Emu"), login="", opts={"other_device_nonsteam": True}).hits, [])
        self.assertEqual(self.probe(FakeSteam(431960, "Wallpaper Engine"), login="").hits, [])
        self.assertEqual(self.probe(FakeSteam(777), login="", ignored=[777]).hits, [])

    def test_missing_key_and_network_error(self):
        self.assertEqual(self.probe(FakeSteam(5), key="", login="").states["profile"], od.NO_KEY)
        steam = FakeSteam(5)
        steam.down = {"profile"}
        self.assertEqual(self.probe(steam, login="").states["profile"], od.ERROR)


class DeviceTests(Case):
    def test_same_game_as_idled_here_counts_on_the_deck(self):
        steam = FakeSteam(620, "Portal 2", clients={"TOBI-PC": [(620, ""), (400, "")], "steamdeck": [(620, "Portal 2")]})
        res = self.probe(steam, ours={620, 400})
        self.assertEqual(self.ids(res), [(620, "steamdeck")])
        self.assertTrue(res.devices[0].here)

    def test_only_this_pc_idles(self):
        res = self.probe(FakeSteam(620, clients={"tobi-pc": [(620, ""), (400, "")], "steamdeck": []}), ours={620, 400})
        self.assertEqual(res.hits, [])
        self.assertEqual(res.answered, {"profile", "devices"})

    def test_same_game_from_both_sources_is_named_once(self):
        res = self.probe(FakeSteam(1145360, "Hades", clients={"TOBI-PC": [], "steamdeck": [(1145360, "Hades")]}))
        self.assertEqual(self.ids(res), [(1145360, "steamdeck")])

    def test_device_that_does_not_count_is_skipped_in_both_sources(self):
        steam = FakeSteam(10, "CS", clients={"TOBI-PC": [], "IdlePC2": [(10, "CS")]})
        res = self.probe(steam, opts={"other_device_skip_devices": ["idlepc2"]})
        self.assertEqual(res.hits, [])

    def test_non_steam_game_is_an_option(self):
        steam = FakeSteam(clients={"TOBI-PC": [], "steamdeck": [(3000000000, "Emu")]})
        self.assertEqual(self.probe(steam).hits, [])
        self.assertEqual(self.ids(self.probe(steam, opts={"other_device_nonsteam": True})), [(0, "steamdeck")])

    def test_renamed_pc_is_found_by_its_idle_games(self):
        steam = FakeSteam(clients={"old-name": [(1, ""), (2, "")], "steamdeck": []})
        res = self.probe(steam, ours={1, 2})
        self.assertEqual(res.hits, [])
        self.assertTrue(res.devices[0].here)

    def test_silent_device_makes_the_list_incomplete(self):
        res = self.probe(FakeSteam(clients={"TOBI-PC": [], "steamdeck": None}))
        self.assertEqual(res.states["devices"], od.OK)
        self.assertNotIn("devices", res.answered)

    def test_expired_login_uses_a_fresh_token_or_says_so(self):
        clients = {"TOBI-PC": [], "steamdeck": [(5, "Five")]}
        old = f"{SID}||{jwt(1.0)}"
        self.assertEqual(self.ids(self.probe(FakeSteam(clients=clients, good_token="fresh"), login=old)), [(5, "steamdeck")])
        self.assertEqual(self.ids(self.probe(FakeSteam(clients=clients, good_token="fresh"))), [(5, "steamdeck")])
        self.assertEqual(self.probe(FakeSteam(clients=clients), login=old).states["devices"], od.DENIED)

    def test_switched_off_sources_ask_nothing(self):
        steam = FakeSteam(5)
        res = self.probe(steam, opts={"other_device_profile": False, "other_device_devices": False})
        self.assertEqual((steam.urls, res.states), ([], {"profile": od.OFF, "devices": od.OFF}))

    def test_this_pc_names(self):
        self.assertTrue(od.is_this_pc("DESKTOP-ABCDEFG", "desktop-abcdefg"))
        self.assertTrue(od.is_this_pc("VERYLONGCOMPUTE", "VeryLongComputerName"))
        self.assertTrue(od.is_this_pc("mac", "mac.local"))
        self.assertFalse(od.is_this_pc("steamdeck", "TOBI-PC"))
        self.assertFalse(od.is_this_pc("", ""))

    def test_errors_never_reach_the_log_with_key_or_token(self):
        steam = FakeSteam()
        steam.down = {"profile", "devices"}
        with mock.patch.object(od, "dlog_debug") as log:
            self.probe(steam)
        text = " ".join(str(c) for c in log.call_args_list)
        self.assertNotIn(KEY, text)
        self.assertNotIn(jwt(), text)


class WatcherTests(unittest.TestCase):
    def setUp(self):
        self.now = 0.0
        self.watch = od.Watcher(lambda: self.now)

    def step(self, minutes, hits=(), resume=2, error=15, **states):
        self.now = minutes * 60
        res = od.Result(hits=[od.Hit(1, source=s) for s in hits], states={"profile": od.OK, **states})
        return self.watch.update(res, resume, error)

    def test_pause_once_and_resume_after_the_wait(self):
        self.assertEqual(self.step(0, ["profile"]), "pause")
        self.assertEqual(self.step(1, ["profile"]), "")
        self.assertEqual(self.step(2), "")
        self.assertEqual(self.step(3), "")
        self.assertEqual(self.step(4), "resume")
        self.assertFalse(self.watch.active)

    def test_restart_of_the_game_begins_the_wait_again(self):
        self.step(0, ["profile"])
        self.step(1)
        self.step(2, ["profile"])
        self.assertEqual(self.step(3), "")
        self.assertEqual(self.step(4.5), "")
        self.assertEqual(self.step(5), "resume")

    def test_error_is_not_the_end_of_the_game(self):
        self.step(0, ["profile"])
        for minute in range(1, 15):
            self.assertEqual(self.step(minute, profile=od.ERROR), "")
        self.assertEqual(self.step(16, profile=od.ERROR), "give_up")

    def test_zero_means_wait_forever(self):
        self.step(0, ["profile"])
        self.step(1, error=0, profile=od.ERROR)
        self.assertEqual(self.step(9999, error=0, profile=od.ERROR), "")

    def test_the_source_that_saw_the_game_must_answer(self):
        self.step(0, ["devices"], devices=od.OK)
        self.assertEqual(self.step(1, resume=0, devices=od.ERROR), "")
        self.assertEqual(self.step(2, resume=0, devices=od.OK), "resume")


class ConfigTests(unittest.TestCase):
    def test_bad_values_become_usable(self):
        got = od.options_from(SimpleNamespace(
            other_device_check_seconds="5", other_device_resume_minutes="x", other_device_error_minutes=99999,
            other_device_action="explode", other_device_modes=["cards", "nonsense"],
            other_device_skip_devices="PC2, pc2; Deck"))
        self.assertEqual(got["other_device_check_seconds"], od.CHECK_MIN)
        self.assertEqual(got["other_device_resume_minutes"], 2)
        self.assertEqual(got["other_device_error_minutes"], 1440)
        self.assertEqual(got["other_device_action"], "pause")
        self.assertEqual(got["other_device_modes"], ["cards"])
        self.assertEqual(got["other_device_skip_devices"], ["PC2", "Deck"])

    def test_config_round_trip(self):
        import tempfile
        path = Path(tempfile.mkdtemp()) / "config.json"
        save_settings(Settings(other_device_enabled=False, other_device_modes=[], other_device_check_seconds=90), path)
        got = load_settings(path)
        self.assertFalse(got.other_device_enabled)
        self.assertEqual(got.other_device_modes, [])
        self.assertEqual(got.other_device_check_seconds, 90)


@unittest.skipIf(sys.platform != "win32" and not os.environ.get("DISPLAY"), "No display available")
class AppTests(unittest.TestCase):
    class Runner:
        def __init__(self):
            self.is_paused = False

        def pause(self):
            self.is_paused = True

        def resume(self):
            self.is_paused = False

    def setUp(self):
        import tempfile
        import tkinter as tk
        from steam_idle import config as cfg
        from steam_idle.app import App, apply_theme
        patcher = mock.patch.object(cfg, "CONFIG_FILE", Path(tempfile.mkdtemp()) / "config.json")
        patcher.start()
        self.addCleanup(patcher.stop)
        self.root = tk.Tk()
        self.addCleanup(self.root.destroy)
        apply_theme(self.root)
        self.app = App(self.root)
        self.app._append = mock.Mock()

    def test_pause_only_the_chosen_functions_and_go_on(self):
        app = self.app
        app.playtime_scheduler, app.ach_scheduler = self.Runner(), self.Runner()
        app.settings.other_device_modes = ["playtime"]
        app.settings.other_device_resume_minutes = 0
        ok = {"profile": od.OK}
        app._other_device_result(od.Result([od.Hit(1145360, "Hades", "steamdeck", "profile")], ok))
        self.assertTrue(app.playtime_scheduler.is_paused)
        self.assertFalse(app.ach_scheduler.is_paused)
        self.assertIn("steamdeck", app._append.call_args[0][0])
        app._other_device_result(od.Result([], ok))
        self.assertFalse(app.playtime_scheduler.is_paused)
        app.playtime_scheduler = app.ach_scheduler = None

    def test_log_only_never_pauses(self):
        app = self.app
        app.playtime_scheduler = self.Runner()
        app.settings.other_device_action = "notify"
        app._other_device_result(od.Result([od.Hit(5, "Five")], {"profile": od.OK}))
        self.assertFalse(app.playtime_scheduler.is_paused)
        app._append.assert_called_once()
        app.playtime_scheduler = None

    def test_form_values_are_saved_and_clamped(self):
        app = self.app
        app.vars["other_device_check_seconds"].set("7")
        app.vars["other_device_mode_cards"].set(False)
        app.vars["other_device_skip_devices"].set("PC2")
        app._other_device_save()
        self.assertEqual(app.vars["other_device_check_seconds"].get(), "30")
        self.assertEqual(app.settings.other_device_modes, ["playtime", "achievements"])
        self.assertEqual(app.settings.other_device_skip_devices, ["PC2"])


if __name__ == "__main__":
    unittest.main()
