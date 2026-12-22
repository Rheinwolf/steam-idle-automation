"""Switching between own Steam accounts (v4.0.2): files, order, rollback, crash recovery, window."""

import json
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import account_switch as acc
from steam_idle import config as cfg
from steam_idle import safe_store
from steam_idle.config import Settings

A, B, C = "76561198000000001", "76561198000000002", "76561198000000003"
USERS = (
    '"users"\r\n{\r\n'
    f'\t"{A}"\r\n\t{{\r\n\t\t"AccountName"\t\t"login_a"\r\n\t\t"PersonaName"\t\t"Tom }} \\"T\\" {{"\r\n'
    '\t\t"RememberPassword"\t\t"1"\r\n\t\t"WantsOfflineMode"\t\t"0"\r\n\t\t"AllowAutoLogin"\t\t"1"\r\n'
    '\t\t"MostRecent"\t\t"1"\r\n\t\t"Timestamp"\t\t"1700000300"\r\n\t}\r\n'
    f'\t"{B}"\r\n\t{{\r\n\t\t"AccountName"\t\t"login_b"\r\n\t\t"PersonaName"\t\t"Zweitkonto ü"\r\n'
    '\t\t"RememberPassword"\t\t"1"\r\n\t\t"WantsOfflineMode"\t\t"1"\r\n'
    '\t\t"MostRecent"\t\t"0"\r\n\t\t"Timestamp"\t\t"1700000100"\r\n\t}\r\n'
    f'\t"{C}"\r\n\t{{\r\n\t\t"AccountName"\t\t"login_c"\r\n\t\t"PersonaName"\t\t"Forgotten"\r\n'
    '\t\t"RememberPassword"\t\t"0"\r\n\t\t"mostrecent"\t\t"0"\r\n\t\t"Timestamp"\t\t"1700000200"\r\n\t}\r\n}\r\n'
)
REGISTRY = ('"Registry"\n{\n\t"HKCU"\n\t{\n\t\t"Software"\n\t\t{\n\t\t\t"Valve"\n\t\t\t{\n\t\t\t\t"Steam"\n'
            '\t\t\t\t{\n\t\t\t\t\t"language"\t\t"german"\n\t\t\t\t\t"AutoLoginUser"\t\t"login_a"\n'
            '\t\t\t\t}\n\t\t\t}\n\t\t}\n\t}\n}\n')


class FakeLogin:
    def __init__(self):
        self.values = {"AutoLoginUser": "login_a", "RememberPassword": 1}
        self.user, self.fail, self.ignore = acc.Account(A).account_id, 0, False

    def read(self):
        return dict(self.values)

    def write(self, values):
        if self.fail:
            self.fail -= 1
            raise OSError("no access")
        if not self.ignore:
            self.values = dict(values)

    def signed_in(self):
        return self.user


class FakeClient:
    """A Steam that rewrites its list on exit, like the real one."""

    def __init__(self, steam, running=True):
        self.auto_login, self.is_running, self.calls = FakeLogin(), running, []
        self.users, self.stubborn, self.found = acc.loginusers_file(steam), False, True
        self.next_user = "same"

    def running(self):
        return self.is_running

    def available(self):
        return self.found

    def close(self):
        self.calls.append("close")
        if not self.stubborn:
            self.is_running = False
            self.users.write_bytes(self.users.read_bytes().replace(b"1700000300", b"1700000999"))
            self.auto_login.user = 0

    def kill(self):
        self.calls.append("kill")
        self.is_running = False

    def start(self, silent=True):
        self.calls.append("start silent" if silent else "start")
        self.is_running = True
        if self.next_user == "same":
            login = self.auto_login.values["AutoLoginUser"]
            self.auto_login.user = next(a.account_id for a in acc.parse_accounts(self.users.read_bytes().decode())
                                        if a.login == login)
        else:
            self.auto_login.user = self.next_user


class VdfTests(unittest.TestCase):
    def test_reads_names_with_braces_and_quotes(self):
        first, second, third = acc.parse_accounts(USERS)
        self.assertEqual((first.steam_id, first.persona, first.most_recent), (A, 'Tom } "T" {', True))
        self.assertEqual((second.steam_id, second.saved), (C, False))     # newer sign-in first
        self.assertEqual((third.persona, third.saved, third.account_id), ("Zweitkonto ü", True, 39734274))

    def test_selecting_changes_only_the_switches(self):
        text = acc.select_account(USERS, B)
        by_id = {a.steam_id: a for a in acc.parse_accounts(text)}
        self.assertEqual([k for k, a in by_id.items() if a.most_recent], [B])
        self.assertNotIn("\n", text.replace("\r\n", ""))
        before, after = USERS.split("\r\n"), text.split("\r\n")
        self.assertEqual([x for x in after if x not in before], ['\t\t"AllowAutoLogin"\t\t"1"'] if
                         '\t\t"AllowAutoLogin"\t\t"1"' not in before else [])
        self.assertEqual(len(after), len(before) + 1)                    # AllowAutoLogin added to B
        self.assertIn('"WantsOfflineMode"\t\t"1"', acc.select_account(USERS, B, go_online=False))
        self.assertNotIn('"WantsOfflineMode"\t\t"1"', text)
        self.assertEqual(acc.select_account(text, B), text)               # nothing left to change
        self.assertEqual(acc.parse_accounts(acc.select_account(text, A))[0].steam_id, A)

    def test_broken_files_raise_and_read_as_empty(self):
        for bad in ("", '"users"', '"users" {', '"users" { } }', '{ }', '"other" { }', '"users" { } "', '"users" { } "a\\'):
            with self.subTest(bad), self.assertRaises(ValueError):
                acc.parse_accounts(bad)
        with self.assertRaises(ValueError):
            acc.select_account(USERS, "76561198000000009")
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(acc.read_accounts(Path(tmp)), [])
            acc.loginusers_file(Path(tmp)).parent.mkdir()
            acc.loginusers_file(Path(tmp)).write_text('"users" {')
            self.assertEqual(acc.read_accounts(Path(tmp)), [])
        self.assertEqual(acc.read_accounts(None), [])

    def test_unknown_bytes_survive(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "x.vdf"
            path.write_bytes(b'"users"\r\n{ "a" "\xff\xfe" }\r\n')
            acc._write_text(path, acc._read_text(path))
            self.assertEqual(path.read_bytes(), b'"users"\r\n{ "a" "\xff\xfe" }\r\n')
            self.assertEqual(os.listdir(tmp), ["x.vdf"])

    def test_registry_vdf(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            path = home / ".steam" / "registry.vdf"
            path.parent.mkdir()
            path.write_text(REGISTRY)
            self.assertEqual(acc.registry_vdf(home / ".steam" / "steam", home, "linux"), path)
            self.assertIsNone(acc.registry_vdf(home / "snap" / "x", home, "darwin"))
            login = acc.VdfAutoLogin(path)
            self.assertEqual(login.read(), {"AutoLoginUser": "login_a", "RememberPassword": None})
            login.write({"AutoLoginUser": "login_b", "RememberPassword": 1})
            self.assertEqual(login.read(), {"AutoLoginUser": "login_b", "RememberPassword": "1"})
            self.assertIn('"language"\t\t"german"', path.read_text())
        with self.assertRaises(OSError):
            acc.VdfAutoLogin(None).read()


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.steam, self.data = Path(tmp.name) / "Steam", Path(tmp.name) / "data"
        self.data.mkdir()
        self.users = acc.loginusers_file(self.steam)
        self.users.parent.mkdir(parents=True)
        self.users.write_bytes(USERS.encode())
        self.put("config.json", {"steam_id": A, "api_key": "KEY-A", "free_sessionid": "sid-a", "language": "de",
                                 "hours_per_game": 5, "excluded": [10]})
        self.put("done.json", [1, 2])
        self.put("claimed_free.json", {"7": {"name": "x"}})
        self.store = acc.ProfileStore(self.data)
        self.client = FakeClient(self.steam)
        self.now = 0.0

    def put(self, name, value):
        safe_store.atomic_write_json(self.data / name, value)

    def get(self, name):
        return json.loads((self.data / name).read_text(encoding="utf-8"))

    def switch(self, target=B, old=A, modes=(), **options):
        def sleep(seconds):
            self.now += seconds
        opts = {**acc.options_from(Settings()), **options}
        self.steps = []
        return acc.Switcher(self.steam, self.data, opts, self.client, lambda: self.now, sleep
                            ).switch(target, old, modes, self.steps.append)

    def assert_untouched(self):
        self.assertEqual(self.users.read_bytes().replace(b"1700000999", b"1700000300"), USERS.encode())
        self.assertEqual(self.client.auto_login.values["AutoLoginUser"], "login_a")
        self.assertEqual((self.get("done.json"), self.get("config.json")["steam_id"]), ([1, 2], A))
        self.assertFalse((self.store.root / acc.JOURNAL_FILE).exists())


class ProfileTests(Base):
    def test_round_trip(self):
        self.store.swap(A, B, modes=["playtime"])
        config = self.get("config.json")
        self.assertEqual((self.get("done.json"), self.get("claimed_free.json")), ([], {}))
        self.assertEqual((config["steam_id"], config["api_key"], config["free_sessionid"]), (B, "", ""))
        self.assertEqual((config["hours_per_game"], config["language"]), (5, "de"))   # start values are kept
        self.assertEqual((self.store.active(), self.store.last_modes(A)), (B, ["playtime"]))
        self.put("done.json", [9])
        self.put("config.json", {**config, "api_key": "KEY-B", "hours_per_game": 1, "language": "fr"})
        self.store.swap(B, A)
        config = self.get("config.json")
        self.assertEqual((self.get("done.json"), config["api_key"], config["hours_per_game"]), ([1, 2], "KEY-A", 5))
        self.assertEqual(config["language"], "fr")                                    # not per account
        self.store.swap(A, B)
        self.assertEqual((self.get("done.json"), self.get("config.json")["api_key"]), ([9], "KEY-B"))

    def test_rolling_backup_of_the_other_account_is_not_restored(self):
        self.put("done.json", [1, 2, 3])
        self.store.swap(A, B)
        (self.data / "done.json").write_text("broken")
        self.assertEqual(safe_store.read_json(self.data / "done.json", default=[], expect=list), [])

    def test_shared_parts_stay(self):
        self.store.swap(A, B, parts=[])
        self.assertEqual((self.get("done.json"), self.get("claimed_free.json")), ([1, 2], {"7": {"name": "x"}}))
        self.assertEqual(self.get("config.json")["api_key"], "")          # the login is never shared

    def test_first_use_adopts_the_lists(self):
        self.store.swap("", B)
        self.assertEqual((self.get("done.json"), self.get("config.json")["steam_id"], self.store.active()),
                         ([1, 2], B, B))
        self.assertEqual(self.get("config.json")["api_key"], "KEY-A")

    def test_bad_ids_never_become_a_path(self):
        for bad in ("..", "../x", "123", "", None, A + "/x"):
            with self.subTest(bad), self.assertRaises(ValueError):
                self.store.swap(A, bad)
        self.assertFalse((self.store.root / acc.JOURNAL_FILE).exists())

    def test_crash_after_storing_is_finished(self):
        real = acc.ProfileStore._finish
        with mock.patch.object(acc.ProfileStore, "_finish", side_effect=KeyboardInterrupt):
            with self.assertRaises(KeyboardInterrupt):
                self.store.swap(A, B)
        self.assertEqual(self.get("done.json"), [1, 2])
        self.assertIs(acc.ProfileStore._finish, real)
        self.assertTrue(self.store.recover())
        self.assertEqual((self.get("done.json"), self.store.active()), ([], B))
        self.assertFalse(self.store.recover())
        self.store.swap(B, A)
        self.assertEqual(self.get("done.json"), [1, 2])

    def test_crash_while_storing_changes_nothing(self):
        with mock.patch.object(acc.ProfileStore, "_store", side_effect=KeyboardInterrupt):
            with self.assertRaises(KeyboardInterrupt):
                self.store.swap(A, B)
        self.assertFalse(self.store.recover())
        self.assertEqual((self.get("done.json"), self.get("config.json")["steam_id"]), ([1, 2], A))

    def test_failure_lays_the_old_account_out_again(self):
        profile = self.data / acc.LOGIN_PROFILE
        profile.mkdir()
        (profile / "cookie").write_text("a")
        real, calls = acc.ProfileStore.set_active, []

        def flaky(store, steam_id):
            calls.append(steam_id)
            if len(calls) == 1:
                raise OSError("disk full")
            real(store, steam_id)

        with mock.patch.object(acc.ProfileStore, "set_active", flaky), self.assertRaises(OSError):
            self.store.swap(A, B)
        self.assertEqual((calls, self.get("done.json"), self.get("config.json")["api_key"]), ([B, A], [1, 2], "KEY-A"))
        self.assertEqual((profile / "cookie").read_text(), "a")

    def test_mini_browser_login_follows_the_account(self):
        profile = self.data / acc.LOGIN_PROFILE
        profile.mkdir()
        (profile / "cookie").write_text("a")
        self.store.swap(A, B)
        self.assertFalse(profile.exists())
        profile.mkdir()
        (profile / "cookie").write_text("b")
        self.store.swap(B, A)
        self.assertEqual((profile / "cookie").read_text(), "a")
        self.store.swap(A, B)
        self.assertEqual((profile / "cookie").read_text(), "b")

    def test_other_accounts_move_with_the_data_folder(self):
        self.store.swap(A, B)
        (self.store.folder(A) / acc.LOGIN_PROFILE).mkdir()
        target = self.data.parent / "new"
        cfg.migrate_data_files(target, [self.data])
        moved = acc.ProfileStore(target)
        self.assertEqual((moved.active(), moved.known(A)), (B, True))
        moved.swap(B, A)
        self.assertEqual(safe_store.read_json(target / "done.json", default=None), [1, 2])

    def test_every_part_key_is_a_setting(self):
        names = set(Settings.__dataclass_fields__)
        for keys in (acc.LOGIN_KEYS, *acc.PART_KEYS.values()):
            self.assertEqual(set(keys) - names, set())
        self.assertEqual({"account_" + k[8:] for k in acc.options_from(Settings())} - names, set())


class SwitchTests(Base):
    def test_everything_in_order(self):
        out = self.switch(modes=["cards"])
        self.assertEqual((out.code, tuple(self.steps)), (acc.OK, acc.STEPS))
        self.assertEqual(self.client.calls, ["close", "start silent"])
        self.assertEqual(self.client.auto_login.values, {"AutoLoginUser": "login_b", "RememberPassword": 1})
        self.assertEqual(acc.read_accounts(self.steam)[0].steam_id, B)
        self.assertEqual((self.get("done.json"), self.store.active(), self.store.last_modes(A)), ([], B, ["cards"]))
        # the backup was taken after Steam wrote its list for the last time
        self.assertIn(b"1700000999", (out.backup / "loginusers.vdf").read_bytes())
        self.assertEqual(self.switch(A, B).code, acc.OK)
        self.assertEqual(self.get("done.json"), [1, 2])

    def test_no_login_data_in_the_backup(self):
        out = self.switch()
        self.assertEqual(sorted(os.listdir(out.backup)), ["auto_login.json", "loginusers.vdf"])

    def test_refused_before_steam_closes(self):
        self.assertEqual(self.switch(C).code, acc.NO_SAVED_LOGIN)
        self.assertEqual(self.switch("76561198000000009").code, acc.UNKNOWN_ACCOUNT)
        self.client.found = False
        self.assertEqual(self.switch().code, acc.STEAM_NOT_FOUND)
        self.assertEqual(self.client.calls, [])
        self.assert_untouched()

    def test_unsaved_account_only_when_wanted(self):
        self.client.next_user = 0       # Steam shows its sign-in window
        self.assertEqual(self.switch(C, account_allow_unsaved=True).code, acc.UNCONFIRMED)

    def test_steam_that_stays_open(self):
        self.client.stubborn = True
        self.assertEqual(self.switch().code, acc.STILL_RUNNING)
        self.assertNotIn("kill", self.client.calls)
        self.assert_untouched()
        self.assertEqual(self.switch(account_force_close=True).code, acc.OK)
        self.assertIn("kill", self.client.calls)

    def test_write_errors_restore_the_backup_and_steam(self):
        self.client.auto_login.fail = 1
        out = self.switch()
        self.assertEqual((out.code, out.detail), (acc.WRITE_FAILED, "no access"))
        self.assert_untouched()
        self.assertEqual(self.client.calls, ["close", "start silent"])
        self.client.auto_login.ignore = True        # the write is swallowed silently
        self.assertEqual(self.switch().code, acc.WRITE_FAILED)
        self.assert_untouched()
        self.client.auto_login.fail = 2             # not even the way back works
        out = self.switch()
        self.assertEqual(out.code, acc.RESTORE_FAILED)
        self.assertIn(str(out.backup), out.detail)

    def test_backup_error_changes_nothing(self):
        with mock.patch.object(acc, "save_backup", side_effect=OSError("full")):
            self.assertEqual(self.switch().code, acc.BACKUP_FAILED)
        self.assert_untouched()
        self.assertEqual(self.client.calls, ["close", "start silent"])

    def test_profile_error_undoes_the_switch(self):
        with mock.patch.object(acc.ProfileStore, "swap", side_effect=OSError("full")):
            self.assertEqual(self.switch().code, acc.PROFILE_FAILED)
        self.assert_untouched()

    def test_who_signed_in(self):
        self.client.next_user = acc.Account(C).account_id
        out = self.switch()
        self.assertEqual((out.code, out.signed_in), (acc.OTHER_SIGNED_IN, self.client.next_user))
        self.client.next_user = 0
        before = self.now
        self.assertEqual(self.switch(account_login_seconds=30).code, acc.UNCONFIRMED)
        self.assertGreaterEqual(self.now - before, 30)

    def test_without_starting_steam(self):
        self.client.is_running = False
        out = self.switch(account_start_steam=False)
        self.assertEqual((out.code, out.switched, self.client.calls), (acc.NOT_STARTED, True, []))
        self.assertEqual(self.steps, ["backup", "writing", "profile"])

    def test_old_backups_are_pruned_but_foreign_files_stay(self):
        folder, login = self.store.root / acc.BACKUP_DIR, FakeLogin()
        (folder / "my notes").mkdir(parents=True)
        for n in range(5):
            last = acc.save_backup(folder, self.users, login, keep=2, now=1700000000 + n * 86400)
        kept = sorted(p.name for p in folder.iterdir())
        self.assertEqual((len(kept), last.name in kept, "my notes" in kept), (3, True, True))
        acc.save_backup(folder, self.users, login, keep=0, now=1800000000)
        self.assertEqual(len(list(folder.iterdir())), 4)


class SharedTests(unittest.TestCase):
    """tests/fixtures/shared/account_switch.json: both apps change the same bytes and share the same keys."""

    def test_same_rules_in_both_apps(self):
        data = json.loads((Path(__file__).parent / "fixtures" / "shared" / "account_switch.json").read_text("utf-8"))
        for case in data["select"]:
            with self.subTest(case["name"]):
                self.assertEqual(acc.select_account(case["text"], case["steam_id"], case["go_online"]), case["result"])
        self.assertEqual([[a.steam_id, a.login, a.persona, a.saved, a.most_recent, a.timestamp]
                          for a in acc.parse_accounts(data["select"][0]["text"])], data["accounts"])
        self.assertEqual({p: list(k) for p, k in acc.PART_KEYS.items()}, data["part_keys"])
        self.assertEqual({p: list(k) for p, k in acc.PART_FILES.items()}, data["part_files"])
        self.assertEqual(list(acc.LOGIN_KEYS), data["login_keys"])
        self.assertEqual({k: list(v) for k, v in acc.LIMITS.items()}, data["limits"])
        self.assertEqual(acc.options_from(Settings()), data["defaults"])
        for case in data["options"]:
            self.assertEqual(acc.options_from(SimpleNamespace(**case["raw"])), case["clean"])


class ServerTests(Base):
    def test_a_running_server_stops_and_loads_the_other_lists(self):
        from steam_idle.headless import Engine
        orig = cfg.DATA_DIR
        self.addCleanup(cfg.set_data_dir, orig)
        cfg.set_data_dir(self.data)
        self.store.set_active(A)
        engine = Engine(echo=lambda *_a: None, probe=lambda *_a: "ready")
        runner = mock.Mock()
        engine.runners["playtime"] = runner
        with mock.patch.object(Engine, "_load_library") as load, mock.patch.object(Engine, "_sync_servers"):
            engine._check_account(100.0)
            self.assertFalse(runner.stop.called)            # nothing changed
            self.store.swap(A, B)
            engine._check_account(105.0)                    # looks every ten seconds only
            self.assertFalse(runner.stop.called)
            engine._check_account(111.0)
            self.assertEqual((load.called, engine.done), (False, {1, 2}))
            engine.runners.clear()
            engine._check_account(122.0)
        self.assertEqual((load.called, engine.done, engine.settings.steam_id, engine._want), (True, set(), B, []))
        self.assertTrue(runner.stop.called)


class OptionTests(unittest.TestCase):
    def test_nonsense_becomes_defaults(self):
        s = Settings(account_after="x", account_parts=["free", "nope"], account_shutdown_seconds="abc",
                     account_login_seconds=99999, account_backup_keep=-1, account_force_close="yes")
        o = acc.options_from(s)
        self.assertEqual((o["account_after"], o["account_parts"], o["account_force_close"]), ("none", ["free"], False))
        self.assertEqual((o["account_shutdown_seconds"], o["account_login_seconds"], o["account_backup_keep"]),
                         (60, 900, 0))
        self.assertEqual(acc.options_from(Settings()), acc.options_from(object()))


class WindowTests(unittest.TestCase):
    def test_switch_in_the_window(self):
        if sys.platform != "win32" and not os.environ.get("DISPLAY"):
            self.skipTest("No display available for Tk smoke test")
        import tkinter as tk
        from steam_idle import accounts_ui
        from steam_idle.app import App, apply_theme
        from steam_idle.config import save_settings
        from steam_idle.debug_log import get_logger

        orig, dlog = cfg.DATA_DIR, get_logger()
        level, path = dlog.level, dlog.path
        try:
            with tempfile.TemporaryDirectory() as tmp:
                steam = Path(tmp) / "Steam"
                acc.loginusers_file(steam).parent.mkdir(parents=True)
                acc.loginusers_file(steam).write_bytes(USERS.encode())
                cfg.set_data_dir(Path(tmp) / "data")
                save_settings(Settings(debug_log_level="off", steam_path="__nonexistent__", steam_id=A,
                                       api_key="A" * 32, max_parallel=7), cfg.CONFIG_FILE)
                cfg.save_done({440}, cfg.DONE_FILE)
                client = FakeClient(steam)
                root = tk.Tk()
                root.withdraw()
                apply_theme(root)
                with mock.patch.object(accounts_ui, "find_steam_folder", lambda *_a: steam), \
                        mock.patch.object(acc, "SteamClient", lambda *_a: client), \
                        mock.patch.object(accounts_ui.messagebox, "askyesno", return_value=True) as ask, \
                        mock.patch.object(accounts_ui.messagebox, "showwarning",
                                          lambda _t, text: self.fail(text)), \
                        mock.patch.object(App, "_load_library") as load, \
                        mock.patch.object(App, "_restore_login_from_profile"):
                    app = App(root)
                    try:
                        tree = app._acc_tree
                        self.assertEqual(tree.get_children(), (A, C, B))
                        self.assertNotIn("login", tree.cget("displaycolumns"))
                        tree.selection_set(C)
                        root.update()
                        self.assertTrue(app._acc_btn_switch.instate(["disabled"]))

                        def run(target, lists_only=False):
                            tree.selection_set(target)
                            root.update()
                            app._account_switch_selected(lists_only)
                            self.assertTrue(app._account_blocked())
                            end = time.monotonic() + 15
                            while app._account_busy and time.monotonic() < end:
                                root.update()
                                time.sleep(0.02)
                            self.assertFalse(app._account_busy)

                        run(B)
                        self.assertEqual(ask.call_count, 1)
                        self.assertEqual((app.settings.steam_id, app.settings.api_key, app.done), (B, "", set()))
                        self.assertEqual((app.vars["steam_id"].get(), app.vars["api_key"].get()), (B, ""))
                        self.assertEqual(client.calls, ["close", "start silent"])
                        self.assertTrue(load.called)
                        app.done.add(730)
                        app.settings.max_parallel = 3
                        app.vars["ach_pace_hours"].set("77")
                        run(A, lists_only=True)
                        self.assertEqual(client.calls, ["close", "start silent"])      # Steam left alone
                        self.assertEqual((app.done, app.settings.api_key, app.settings.max_parallel),
                                         ({440}, "A" * 32, 7))
                        self.assertEqual(app.vars["ach_pace_hours"].get(), "10")
                        # the other app switches back: this window follows
                        acc.ProfileStore(cfg.DATA_DIR).swap(A, B)
                        app._check_accounts(time.monotonic() + 1000)
                        self.assertEqual((app.done, app.settings.steam_id, app.settings.max_parallel), ({730}, B, 3))
                        self.assertEqual(app.settings.ach_pace_hours, 77)
                        app._accounts_save()
                        self.assertEqual(cfg.load_done(), {730})
                    finally:
                        app._dlog.remove_listener(app._on_dlog_entry)
                        root.destroy()
        finally:
            cfg.set_data_dir(orig)
            dlog.configure(path=path, level=level)


if __name__ == "__main__":
    unittest.main()
