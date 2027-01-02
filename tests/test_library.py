"""Tests for the library sources (installed apps, merging) and the overview rows."""

import struct
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle.config import (ACH_ORDER_LEAST, ACH_ORDER_MOST, ACH_ORDER_NAME_ASC,  # noqa: E402
                               ACH_ORDER_NAME_DESC, ACH_ORDER_RANDOM, Settings)
from steam_idle.library import (KIND_APP, KIND_EXTRA, KIND_FREE, KIND_GAME, KIND_TOOL, STEAMID64_BASE, Game,  # noqa: E402
                                apply_achievement_progress, detect_local_steam_id, fetch_library,
                                find_steam_folder, installed_apps, library_folders,
                                local_steam_library, merge_library, parse_achievement_progress,
                                read_appinfo, read_local_achievement_progress, read_local_playtimes,
                                read_packageinfo)
from steam_idle.progress import (ROW_CHECKED, ROW_DONE, ROW_EXCLUDED, ROW_FILTERED, ROW_NO_ACHIEVEMENTS,  # noqa: E402
                                 ROW_OPEN, ROW_RUNNING, ROW_WAITING, build_achievement_view,
                                 build_view)
from steam_idle.scheduler import (JobView, SKIP_FILTERED, Snapshot, passes_filter,  # noqa: E402
                                  select_achievement_games, select_games)


def _bvdf(data: dict, strtab: list[str] | None = None) -> bytes:
    """Serialize a small nested dict as Steam binary VDF for tests."""
    out = bytearray()
    for key, val in data.items():
        if isinstance(val, dict):
            kind = 0
        elif isinstance(val, str):
            kind = 1
        elif isinstance(val, int):
            kind = 2
        else:
            raise TypeError(type(val))
        out.append(kind)
        if strtab is not None:
            if key not in strtab:
                strtab.append(key)
            out += struct.pack("<I", strtab.index(key))
        else:
            out += key.encode("utf-8") + b"\x00"
        if kind == 0:
            out += _bvdf(val, strtab)
        elif kind == 1:
            out += val.encode("utf-8") + b"\x00"
        elif kind == 2:
            out += struct.pack("<i", val)
    out.append(8)
    return bytes(out)


def _write_appinfo_v29(steam: Path, entries: dict[int, dict]) -> None:
    appcache = steam / "appcache"
    appcache.mkdir(parents=True, exist_ok=True)
    strtab: list[str] = []
    body = bytearray()
    for appid, common in entries.items():
        payload = b"\x00" * 60 + _bvdf({"appinfo": {"common": common}}, strtab)
        body += struct.pack("<II", appid, len(payload)) + payload
    body += struct.pack("<I", 0)
    strtab_off = 16 + len(body)
    table = bytearray(struct.pack("<I", len(strtab)))
    for s in strtab:
        table += s.encode("utf-8") + b"\x00"
    header = struct.pack("<IIQ", 0x07564429, 1, strtab_off)
    (appcache / "appinfo.vdf").write_bytes(header + body + table)


def _write_appinfo_shards(steam: Path, shards: list[dict[int, dict]]) -> None:
    """Write Steam's newer sharded appcache/appinfo/appinfo_XX.vdf files (format 0x0756442A)."""
    folder = steam / "appcache" / "appinfo"
    folder.mkdir(parents=True, exist_ok=True)
    for shard_no, entries in enumerate(shards):
        strtab: list[str] = []
        index = bytearray()
        data = bytearray()
        for appid, common in entries.items():
            blob = b"\x11" * 20 + _bvdf({"appinfo": {"common": common}}, strtab)
            entry = struct.pack("<4I", appid, len(data), len(blob), 64) + b"\x00" * 64
            index += entry
            data += blob
        table = b"".join(s.encode("utf-8") + b"\x00" for s in strtab)
        header = struct.pack("<9I", 0x0756442A, 1, shard_no, 256, len(entries), len(index),
                             len(strtab), len(table), len(data)) + b"\x00" * 8
        (folder / f"appinfo_{shard_no:02x}.vdf").write_bytes(header + bytes(index) + table + bytes(data))


def _write_appinfo_v28(steam: Path, entries: dict[int, dict]) -> None:
    appcache = steam / "appcache"
    appcache.mkdir(parents=True, exist_ok=True)
    body = bytearray()
    for appid, common in entries.items():
        payload = b"\x00" * 60 + _bvdf({"appinfo": {"common": common}}, None)
        body += struct.pack("<II", appid, len(payload)) + payload
    body += struct.pack("<I", 0)
    header = struct.pack("<II", 0x07564428, 1)
    (appcache / "appinfo.vdf").write_bytes(header + body)


def _write_packageinfo_v28(steam: Path, packages: list[tuple[int, int, list[int]]]) -> None:
    appcache = steam / "appcache"
    appcache.mkdir(parents=True, exist_ok=True)
    buf = bytearray(struct.pack("<II", 0x06565528, 1))
    for pkgid, billing, appids in packages:
        buf += struct.pack("<I", pkgid) + b"\x00" * 32
        buf += _bvdf({str(pkgid): {"billingtype": billing, "appids": {str(i): a for i, a in enumerate(appids)}}}, None)
    buf += struct.pack("<I", 0xFFFFFFFF)
    (appcache / "packageinfo.vdf").write_bytes(bytes(buf))


def manifest(folder: Path, appid: int, name: str) -> None:
    (folder / "steamapps").mkdir(parents=True, exist_ok=True)
    (folder / "steamapps" / f"appmanifest_{appid}.acf").write_text(
        f'"AppState"\n{{\n\t"appid"\t\t"{appid}"\n\t"name"\t\t"{name}"\n\t"StateFlags"\t\t"4"\n}}\n')


class InstalledAppsTests(unittest.TestCase):
    def test_scan_all_library_folders(self):
        with tempfile.TemporaryDirectory() as tmp:
            steam, second = Path(tmp) / "Steam", Path(tmp) / "Games Lib"
            manifest(steam, 431960, "Wallpaper Engine")
            manifest(steam, 228980, "Steamworks Common Redistributables")
            manifest(second, 1840, "Source Filmmaker")
            manifest(second, 1493710, "Proton Experimental")
            escaped = str(second).replace("\\", "\\\\")
            (steam / "steamapps" / "libraryfolders.vdf").write_text(
                f'"libraryfolders"\n{{\n\t"0"\n\t{{\n\t\t"path"\t\t"{steam}"\n\t}}\n'
                f'\t"1"\n\t{{\n\t\t"path"\t\t"{escaped}"\n\t}}\n}}\n')
            self.assertEqual(library_folders(steam), [steam, second])
            apps = sorted(installed_apps(steam), key=lambda g: g.appid)
            self.assertEqual([(g.appid, g.name, g.kind) for g in apps],
                             [(1840, "Source Filmmaker", KIND_APP), (431960, "Wallpaper Engine", KIND_APP)])
            self.assertEqual(find_steam_folder(str(steam)), steam)

    def test_no_steam(self):
        self.assertEqual(installed_apps(None), [])


class LocalSteamCacheTests(unittest.TestCase):
    def test_package_file_is_read_again_only_when_steam_changed_it(self):
        from unittest import mock

        from steam_idle import library
        with tempfile.TemporaryDirectory() as tmp:
            steam = Path(tmp)
            self.assertEqual(library.owned_packages(steam), (frozenset(), frozenset()))
            _write_packageinfo_v28(steam, [(0, 0, [999]), (42, 10, [100, 101])])
            with mock.patch.object(library, "read_packageinfo", wraps=read_packageinfo) as read:
                for _ in range(3):
                    self.assertEqual(library.owned_packages(steam), ({100, 101}, {42}))
                self.assertEqual(read.call_count, 1)
                _write_packageinfo_v28(steam, [(42, 10, [100, 101]), (43, 10, [102])])
                self.assertEqual(library.owned_packages(steam), ({100, 101, 102}, {42, 43}))

    def test_long_package_file_lets_the_window_go_first(self):
        from unittest import mock

        from steam_idle import library
        with tempfile.TemporaryDirectory() as tmp:
            steam = Path(tmp)
            _write_packageinfo_v28(steam, [(n, 10, [n]) for n in range(1, 51)])
            with mock.patch.object(library, "breathe") as breathe:
                library.read_packageinfo(steam)
                library.read_owned_package_ids(steam)
            self.assertGreaterEqual(breathe.call_count, 100)

    def test_appinfo_packageinfo_and_localconfig_v29(self):
        with tempfile.TemporaryDirectory() as tmp:
            steam = Path(tmp) / "Steam"
            account_id = 123456
            steam_id = str(STEAMID64_BASE + account_id)
            _write_appinfo_v29(steam, {
                100: {"name": "Paid Indie", "type": "Game", "community_visible_stats": 1},
                200: {"name": "Free Quest", "type": "Game", "community_visible_stats": 1},
                300: {"name": "Blender", "type": "Application"},
                400: {"name": "Some DLC", "type": "DLC"},
                440: {"name": "Team Fortress 2", "type": "Game"},
                480: {"name": "Spacewar", "type": "Game"},
                999: {"name": "Unplayed Pkg0 Server", "type": "Tool"},
                228980: {"name": "Steamworks Common Redistributables", "type": "Tool"},
            })
            _write_packageinfo_v28(steam, [
                (0, 0, [440, 480, 999]),
                (5001, 1, [100, 400]),        # paid game + DLC
                (5002, 12, [200]),            # FreeOnDemand game
                (5003, 12, [300, 228980]),    # app + system redist
            ])
            cfg_dir = steam / "userdata" / str(account_id) / "config"
            cfg_dir.mkdir(parents=True, exist_ok=True)
            (cfg_dir / "localconfig.vdf").write_text(
                '"UserLocalConfigStore"\n{\n\t"Software"\n\t{\n\t\t"Valve"\n\t\t{\n\t\t\t"Steam"\n\t\t\t{\n'
                '\t\t\t\t"apps"\n\t\t\t\t{\n'
                '\t\t\t\t\t"200"\n\t\t\t\t\t{\n\t\t\t\t\t\t"Playtime"\t\t"12"\n\t\t\t\t\t}\n'
                '\t\t\t\t\t"440"\n\t\t\t\t\t{\n\t\t\t\t\t\t"Playtime"\t\t"5"\n\t\t\t\t\t}\n'
                '\t\t\t\t\t"480"\n\t\t\t\t\t{\n\t\t\t\t\t\t"Playtime"\t\t"2"\n\t\t\t\t\t}\n'
                '\t\t\t\t}\n\t\t\t}\n\t\t}\n\t}\n}\n',
                encoding="utf-8",
            )
            self.assertEqual(read_local_playtimes(steam, steam_id), {200: 12, 440: 5, 480: 2})
            self.assertIn(100, read_packageinfo(steam))
            self.assertNotIn(999, read_packageinfo(steam))  # Package 0 excluded

            games, playtimes, names = local_steam_library(steam, steam_id)
            by_id = {g.appid: g for g in games}
            # 100 (paid game), 200 (free game, 12m), 300 (app), 440 (played pkg0 game, 5m)
            # Excluded: 400 (DLC), 480 (Spacewar), 999 (unplayed pkg0), 228980 (system)
            self.assertEqual(set(by_id), {100, 200, 300, 440})
            self.assertEqual((by_id[100].kind, by_id[100].has_stats), (KIND_GAME, True))
            self.assertEqual((by_id[200].kind, by_id[200].playtime_minutes, by_id[200].has_stats), (KIND_FREE, 12, True))
            self.assertEqual(by_id[300].kind, KIND_APP)
            self.assertEqual((by_id[440].kind, by_id[440].playtime_minutes), (KIND_FREE, 5))
            self.assertEqual(names[100], "Paid Indie")

            # Merging enriches owned game with higher local playtime and names extra AppIDs
            merged = {g.appid: g for g in merge_library(
                [Game(100, "Paid Indie", 10)], [], [], [480],
                local=games, local_playtimes={100: 45, **playtimes}, extra_names=names,
            )}
            self.assertEqual(merged[100].playtime_minutes, 45)
            self.assertEqual((merged[480].kind, merged[480].name, merged[480].playtime_minutes), (KIND_EXTRA, "Spacewar", 2))

    def test_sharded_appinfo_of_newer_steam_clients(self):
        with tempfile.TemporaryDirectory() as tmp:
            steam = Path(tmp) / "Steam"
            _write_appinfo_shards(steam, [
                {100: {"name": "Shard Game", "type": "Game", "community_visible_stats": 1},
                 101: {"name": "Shard DLC", "type": "DLC"}},
                {200: {"name": "Free Shard Game", "type": "game", "isfreeapp": 1},
                 300: {"name": "Shard Tool", "type": "Tool"}},
            ])
            # an old single appinfo.vdf may still lie around: the shards win, extra titles are kept
            _write_appinfo_v28(steam, {100: {"name": "Stale Name", "type": "Game"},
                                       77: {"name": "Legacy Only", "type": "Game"}})
            _write_packageinfo_v28(steam, [(5, 1, [100, 101, 300]), (6, 12, [200])])
            info = read_appinfo(steam)
            self.assertEqual(info[100], {"name": "Shard Game", "type": "game", "free": False, "has_stats": True})
            self.assertEqual(info[200]["free"], True)
            self.assertEqual(info[77]["name"], "Legacy Only")
            self.assertEqual(set(info), {77, 100, 101, 200, 300})
            games, _playtimes, _names = local_steam_library(steam)
            kinds = {g.appid: g.kind for g in games}
            self.assertEqual(kinds, {100: KIND_GAME, 200: KIND_FREE, 300: KIND_TOOL})

    def test_broken_appinfo_shard_is_skipped(self):
        with tempfile.TemporaryDirectory() as tmp:
            steam = Path(tmp) / "Steam"
            _write_appinfo_shards(steam, [{100: {"name": "Fine", "type": "Game"}}])
            (steam / "appcache" / "appinfo" / "appinfo_01.vdf").write_bytes(b"*DV\x07garbage")
            self.assertEqual(set(read_appinfo(steam)), {100})

    def test_appinfo_v28_without_string_table(self):
        with tempfile.TemporaryDirectory() as tmp:
            steam = Path(tmp) / "Steam"
            _write_appinfo_v28(steam, {77: {"name": "Legacy Title", "type": "Game", "isfreeapp": 1}})
            info = read_appinfo(steam)
            self.assertEqual(info[77], {"name": "Legacy Title", "type": "game", "free": True, "has_stats": False})

    def test_detect_local_steam_id_and_local_achievements_without_api_key(self):
        with tempfile.TemporaryDirectory() as tmp:
            steam = Path(tmp) / "Steam"
            (steam / "steamapps").mkdir(parents=True)
            (steam / "config").mkdir(parents=True)
            acc_id = 555123
            sid = str(STEAMID64_BASE + acc_id)
            other_sid = str(STEAMID64_BASE + 111)
            (steam / "config" / "loginusers.vdf").write_text(
                f'"users"\n{{\n\t"{other_sid}"\n\t{{\n\t\t"Timestamp"\t\t"100"\n\t}}\n'
                f'\t"{sid}"\n\t{{\n\t\t"MostRecent"\t\t"1"\n\t\t"Timestamp"\t\t"200"\n\t}}\n}}\n',
                encoding="utf-8",
            )
            self.assertEqual(detect_local_steam_id(steam), sid)

            # Build fake local schema with heavy display block + user bitmask (bits 0 and 2 unlocked = 0b101 = 5)
            stats_dir = steam / "appcache" / "stats"
            stats_dir.mkdir(parents=True)
            schema = _bvdf({"480": {"stats": {"0": {
                "type": "ACHIEVEMENTS",
                "bits": {
                    "0": {"name": "A0", "display": {"name": {"english": "Zero", "german": "Null"}}},
                    "1": {"name": "A1", "display": {"name": {"english": "One"}}},
                    "2": {"name": "A2", "display": {"name": {"english": "Two"}}},
                },
            }}}})
            (stats_dir / "UserGameStatsSchema_480.bin").write_bytes(schema)
            user_stats = _bvdf({"cache": {"0": {"data": 5}}})
            (stats_dir / f"UserGameStats_{acc_id}_480.bin").write_bytes(user_stats)
            self.assertEqual(read_local_achievement_progress(steam, sid), {480: (2, 3)})

            # Full keyless fetch_library works offline with empty api_key and steam_id
            _write_appinfo_v29(steam, {100: {"name": "Offline Game", "type": "Game", "community_visible_stats": 1}})
            _write_packageinfo_v28(steam, [(5001, 1, [100])])
            games = fetch_library("", "", steam_path=str(steam))
            self.assertEqual([(g.appid, g.name, g.kind) for g in games], [(100, "Offline Game", KIND_GAME)])


class MergeTests(unittest.TestCase):
    def test_first_source_wins_and_extra_ids(self):
        owned = [Game(10, "Portal", 60)]
        free = [Game(10, "Portal", 60), Game(20, "Free Game")]
        installed = [Game(10, "Portal"), Game(30, "Some Tool"), Game(40, "Named by manifest")]
        merged = {g.appid: g for g in merge_library(owned, free, installed, [40, 50])}
        self.assertEqual(merged[10].kind, KIND_GAME)
        self.assertEqual(merged[10].playtime_minutes, 60)
        self.assertEqual(merged[20].kind, KIND_FREE)
        self.assertEqual(merged[30].kind, KIND_APP)
        self.assertEqual(merged[40].kind, KIND_APP)
        self.assertEqual((merged[50].kind, merged[50].name), (KIND_EXTRA, "App 50"))


class FilterTests(unittest.TestCase):
    def test_type_and_name(self):
        s = Settings(include_apps=False, name_filter="port", excluded=[])
        self.assertTrue(passes_filter(Game(1, "Portal 2"), s))
        self.assertFalse(passes_filter(Game(2, "Hades"), s))
        self.assertFalse(passes_filter(Game(3, "Portal Tool", kind=KIND_APP), s))
        sel = select_games([Game(1, "Portal 2"), Game(2, "Hades")], set(), s)
        self.assertEqual([g.appid for g in sel.todo], [1])
        self.assertEqual([g.appid for g in sel.skipped[SKIP_FILTERED]], [2])


class ViewTests(unittest.TestCase):
    def test_rows_and_overall(self):
        s = Settings(skip_above_hours=10, excluded=[5], include_apps=False)
        games = [Game(1, "running", 4 * 60), Game(2, "waiting"), Game(3, "done", 12 * 60), Game(4, "open", 6 * 60),
                 Game(5, "excluded"), Game(6, "tool", kind=KIND_APP)]
        snap = Snapshot([JobView(1, "running", "running", 3600, 3600, 7200)], [Game(2, "waiting")], [], 0, 2, 0,
                        completed={4: 7.0})
        view = build_view(games, s, set(), snap, {4: 6.5}, active=True)
        states = {r.appid: r.state for r in view.rows}
        self.assertEqual(states, {1: ROW_RUNNING, 2: ROW_WAITING, 3: ROW_DONE, 4: ROW_OPEN,
                                  5: ROW_EXCLUDED, 6: ROW_FILTERED})
        played = {r.appid: round(r.played_hours, 2) for r in view.rows}
        self.assertEqual(played[1], 5.0)  # 4 h from Steam + 1 h idled now
        self.assertEqual(played[4], 7.0)  # the highest number an earlier run reached, not the sum
        # one list by hours (least time left first): open 7 h, running 5 h, waiting 0 h
        self.assertEqual([r.appid for r in view.rows][:3], [4, 1, 2])
        # counted: 1 (0.5), 2 (0), 3 (1), 4 (0.7) -> 2.2 / 4
        self.assertEqual(view.counted, 4)
        self.assertEqual(view.done, 1)
        self.assertAlmostEqual(view.fraction, 2.2 / 4)

    def test_without_target_uses_done_list(self):
        view = build_view([Game(1, "a"), Game(2, "b")], Settings(skip_above_hours=0, excluded=[]), {1}, None)
        self.assertEqual({r.appid: r.state for r in view.rows}, {1: ROW_DONE, 2: ROW_OPEN})
        self.assertAlmostEqual(view.fraction, 0.5)

    def test_achievement_progress_parse_and_view(self):
        payload = {"response": {"games": [
            {"appid": 1, "total_achievements": 10, "achievements": [{"bit": 0}] * 4},
            {"appid": 2, "total_achievements": 20, "achievements": [{"bit": 0}] * 15},
            {"appid": 3, "total_achievements": 5, "achievements": [{"bit": 0}] * 5},
            {"appid": 4, "total_achievements": 10, "achievements": []},
            {"appid": 5, "total_achievements": 0},
        ]}}
        parsed = parse_achievement_progress(payload)
        self.assertEqual(parsed, {1: (4, 10), 2: (15, 20), 3: (5, 5), 4: (0, 10), 5: (0, 0)})

        games = apply_achievement_progress([
            Game(1, "running"), Game(2, "open_high"), Game(3, "done"),
            Game(4, "open_low"), Game(5, "zero_ach"), Game(6, "no_stats", has_stats=False),
            Game(7, "excluded"), Game(8, "filtered_tool", kind=KIND_APP),
        ], parsed)
        self.assertFalse(next(g for g in games if g.appid == 5).has_achievements)

        s = Settings(excluded=[7], include_apps=False)
        snap = Snapshot([JobView(1, "running", "achievements", 5, 10, 15, unlocked_now=2, achievements_total=10)],
                        [], [], 0, 1, 10, completed_unlocked={4: 3})
        view = build_achievement_view(games, s, set(), snap, session_unlocked={4: 2}, active=True)
        states = {r.appid: r.state for r in view.rows}
        self.assertEqual(states, {
            1: ROW_RUNNING, 2: ROW_OPEN, 3: ROW_DONE, 4: ROW_OPEN,
            5: ROW_NO_ACHIEVEMENTS, 6: ROW_NO_ACHIEVEMENTS,
            7: ROW_EXCLUDED, 8: ROW_FILTERED,
        })
        # Order: running (1), open closest-to-100% first (2: 75%, then 4: 30%), done (3), no_ach (5,6), excluded (7), filtered (8)
        self.assertEqual([r.appid for r in view.rows][:4], [1, 2, 4, 3])
        by_id = {r.appid: r for r in view.rows}
        self.assertEqual((by_id[1].unlocked, by_id[1].total_achievements), (6, 10))  # 4 + 2 live
        self.assertEqual((by_id[4].unlocked, by_id[4].total_achievements), (3, 10))  # the highest of 0, 2 and 3, never their sum
        # Counted: 1 (6/10=0.6), 2 (15/20=0.75), 3 (5/5=1.0), 4 (3/10=0.3) -> 4 counted, 1 done
        self.assertEqual((view.counted, view.done), (4, 1))
        self.assertEqual((view.unlocked_total, view.achievements_total), (29, 45))
        self.assertAlmostEqual(view.fraction, (0.6 + 0.75 + 1.0 + 0.3) / 4)

    def test_achievement_view_respects_order_and_live_pending_queue(self):
        games = [
            Game(1, "Charlie", achievements_unlocked=0, achievements_total=50),
            Game(2, "Alpha", achievements_unlocked=0, achievements_total=10),
            Game(3, "Bravo", achievements_unlocked=0, achievements_total=500),
            Game(4, "Done Game", achievements_unlocked=5, achievements_total=5),
        ]
        # Idle view sorted by most_achievements -> Bravo (500), Charlie (50), Alpha (10), then Done Game
        s_most = Settings(excluded=[], achievements_order=ACH_ORDER_MOST)
        v_most = build_achievement_view(games, s_most, set())
        self.assertEqual([r.appid for r in v_most.rows], [3, 1, 2, 4])

        # Idle view sorted by least_achievements -> Alpha (10), Charlie (50), Bravo (500), then Done Game
        s_least = Settings(excluded=[], achievements_order=ACH_ORDER_LEAST)
        v_least = build_achievement_view(games, s_least, set())
        self.assertEqual([r.appid for r in v_least.rows], [2, 1, 3, 4])

        # Idle view sorted by name_asc / name_desc
        v_az = build_achievement_view(games, Settings(excluded=[], achievements_order=ACH_ORDER_NAME_ASC), set())
        self.assertEqual([r.appid for r in v_az.rows[:3]], [2, 3, 1])
        v_za = build_achievement_view(games, Settings(excluded=[], achievements_order=ACH_ORDER_NAME_DESC), set())
        self.assertEqual([r.appid for r in v_za.rows[:3]], [1, 3, 2])

        # Random with same seed matches select_achievement_games 1:1
        s_rand = Settings(excluded=[], achievements_order=ACH_ORDER_RANDOM)
        sel_rand = select_achievement_games(games, set(), s_rand, random_seed=777)
        v_rand = build_achievement_view(games, s_rand, set(), random_seed=777)
        self.assertEqual([r.appid for r in v_rand.rows[:3]], [g.appid for g in sel_rand.todo])

        # Active view: ROW_WAITING preserves exact snapshot.pending order (e.g. [1, 3, 2])
        snap = Snapshot(
            running=[],
            pending=[games[0], games[2], games[1]],  # 1, 3, 2
            history=[],
            finished=0,
            total=3,
            remaining_seconds=45.0,
        )
        v_active = build_achievement_view(games, s_most, set(), snapshot=snap, active=True)
        self.assertEqual([(r.appid, r.state) for r in v_active.rows], [
            (1, ROW_WAITING), (3, ROW_WAITING), (2, ROW_WAITING), (4, ROW_DONE),
        ])

    def test_checked_protected_games_never_jump_ahead_of_real_open_queue(self):
        """Games already in ach_done with partial protected achievements must be ROW_CHECKED below ROW_OPEN,
        so idle overview order matches select_achievement_games() 1:1 and never jumps when Start is clicked."""
        games = [
            Game(100, "Protected Giant", achievements_unlocked=244, achievements_total=1001),
            Game(200, "Protected MMO", achievements_unlocked=0, achievements_total=867),
            Game(300, "Bounty Below", achievements_unlocked=4, achievements_total=297),
            Game(400, "BrainBread 2", achievements_unlocked=0, achievements_total=101),
            Game(500, "Fully Complete", achievements_unlocked=50, achievements_total=50),
        ]
        ach_done = {100, 200}
        s = Settings(excluded=[], achievements_order=ACH_ORDER_MOST)

        idle_view = build_achievement_view(games, s, ach_done)
        sel = select_achievement_games(games, ach_done, s)

        # Idle ROW_OPEN list matches start queue 1:1!
        idle_open_ids = [r.appid for r in idle_view.rows if r.state == ROW_OPEN]
        self.assertEqual(idle_open_ids, [g.appid for g in sel.todo])
        self.assertEqual(idle_open_ids, [300, 400])

        # Protected already-checked games appear as ROW_CHECKED below ROW_OPEN and above ROW_DONE
        self.assertEqual([(r.appid, r.state) for r in idle_view.rows], [
            (300, ROW_OPEN),
            (400, ROW_OPEN),
            (100, ROW_CHECKED),
            (200, ROW_CHECKED),
            (500, ROW_DONE),
        ])
        self.assertEqual((idle_view.counted, idle_view.done), (5, 3))

        # When Start is clicked, top order stays identical (no jumping!)
        snap = Snapshot(
            running=[JobView(300, "Bounty Below", "achievements", 1, 14, 15, achievements_total=297)],
            pending=[games[3]],  # BrainBread 2
            history=[],
            finished=0,
            total=2,
            remaining_seconds=30.0,
        )
        active_view = build_achievement_view(games, s, ach_done, snapshot=snap, active=True)
        self.assertEqual([r.appid for r in active_view.rows], [r.appid for r in idle_view.rows])
        self.assertEqual([r.state for r in active_view.rows], [
            ROW_RUNNING, ROW_WAITING, ROW_CHECKED, ROW_CHECKED, ROW_DONE,
        ])

    def test_find_steam_folder_macos_and_linux_flatpak(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            mac_steam = home / "Library" / "Application Support" / "Steam"
            (mac_steam / "steamapps").mkdir(parents=True)
            self.assertEqual(find_steam_folder(platform="darwin", home=home), mac_steam)

            flatpak_steam = home / ".var" / "app" / "com.valvesoftware.Steam" / ".local" / "share" / "Steam"
            (flatpak_steam / "steamapps").mkdir(parents=True)
            self.assertEqual(find_steam_folder(platform="linux", home=home), flatpak_steam)

            native_steam = home / ".steam" / "steam"
            (native_steam / "steamapps").mkdir(parents=True)
            self.assertEqual(find_steam_folder(platform="linux", home=home), native_steam)


if __name__ == "__main__":
    unittest.main()
