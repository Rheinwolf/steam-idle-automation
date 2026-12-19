"""v3.0.6: protected achievements (#8) and refund protection (#9)."""
import struct
import tempfile
import unittest
from pathlib import Path

from steam_idle import refund_guard
from steam_idle.library import Game, parse_protected_achievements
from steam_idle.config import Settings
from steam_idle.scheduler import (ACHIEVEMENT_LINE, SKIP_REFUND, select_achievement_games, select_games,
                                  worker_command)
from steam_idle.progress import ROW_CHECKED, build_achievement_view

DAY = 86400.0


def _kv(pairs):
    """Tiny binary-VDF writer for test schemas."""
    out = b""
    for key, value in pairs:
        k = key.encode() + b"\0"
        if isinstance(value, list):
            out += b"\x00" + k + _kv(value) + b"\x08"
        elif isinstance(value, int):
            out += b"\x02" + k + struct.pack("<i", value)
        else:
            out += b"\x01" + k + str(value).encode() + b"\0"
    return out


def _schema(appid, bits, stat_perm=None):
    stat = [("type", 4)]
    if stat_perm is not None:
        stat.append(("permission", stat_perm))
    stat.append(("bits", [(str(i), b) for i, b in enumerate(bits)]))
    return _kv([(str(appid), [("gamename", "x"), ("stats", [("1", stat)])])]) + b"\x08"


class RefundProtectedTests(unittest.TestCase):
    def test_protected_bits_found(self):
        buf = _schema(440, [
            [("name", "ACH_OPEN"), ("display", [("name", [("english", "Open")])])],
            [("name", "ACH_SERVER"), ("permission", 2)],
            [("name", "ACH_BOTH"), ("permission", 3)],
            [("name", "ACH_HIGHBIT"), ("permission", 4)],
        ])
        names, total = parse_protected_achievements(buf, 440)
        assert total == 4
        assert names == {"ACH_SERVER", "ACH_BOTH"}


    def test_stat_level_permission_protects_all_bits(self):
        buf = _schema(10, [[("name", "A")], [("name", "B")]], stat_perm=1)
        names, total = parse_protected_achievements(buf, 10)
        assert names == {"A", "B"} and total == 2


    def test_achievement_line_with_protected(self):
        m = ACHIEVEMENT_LINE.search("Achievements: 3 newly unlocked, 10 in total, 0 remaining, 2 protected")
        assert m and m.group(4) == "2"
        old = ACHIEVEMENT_LINE.search("Achievements: 3 newly unlocked, 10 in total, 0 remaining")
        assert old and old.group(4) is None


    def test_reachable_done_skips_game(self):
        g = Game(1, "Partly protected", achievements_unlocked=8, achievements_total=10, achievements_protected=2)
        sel = select_achievement_games([g], set(), Settings())
        assert not sel.todo
        view = build_achievement_view([g], Settings(), set())
        assert view.rows[0].state == ROW_CHECKED and view.rows[0].protected == 2


    def test_worker_command_passes_steam_path_only_for_achievements(self):
        cmd = worker_command(1, 60, False, None, None, achievements_only=True, frozen=False, steam_path="D:/Steam")
        assert "--steam-path" in cmd and "D:/Steam" in cmd
        cmd2 = worker_command(1, 60, False, None, None, frozen=False, steam_path="D:/Steam")
        assert "--steam-path" not in cmd2


    def test_first_scan_marks_everything_old(self):
        tmp_path = Path(tempfile.mkdtemp())
        fs, changed = refund_guard.update_first_seen(None, [1, 2], now=1000.0)
        assert changed and fs == {1: 0.0, 2: 0.0}
        fs2, changed2 = refund_guard.update_first_seen(fs, [1, 2, 3], now=5000.0)
        assert changed2 and fs2[3] == 5000.0
        path = tmp_path / "first_seen.json"
        refund_guard.save_first_seen(path, fs2)
        assert refund_guard.load_first_seen(path) == fs2
        assert refund_guard.load_first_seen(tmp_path / "missing.json") is None


    def test_held_until_rules(self):
        now = 100 * DAY
        assert refund_guard.held_until(now - 3 * DAY, 30, now=now) == now - 3 * DAY + 14 * DAY
        assert refund_guard.held_until(now - 15 * DAY, 30, now=now) is None      # window over
        assert refund_guard.held_until(now - 3 * DAY, 121, now=now) is None      # already > 2 h
        assert refund_guard.held_until(0.0, 0, now=now) is None                  # seen on the first scan


    def test_selection_skips_held_bought_games_only(self):
        import time
        now = time.time()
        bought = Game(1, "New buy", playtime_minutes=10)
        free = Game(2, "Free one", playtime_minutes=0, kind="free")
        old = Game(3, "Old", playtime_minutes=10)
        first_seen = {1: now - DAY, 2: now - DAY, 3: 0.0}
        held = refund_guard.compute_held([bought, free, old], first_seen, now=now)
        assert set(held) == {1}
        refund_guard.set_held(held)
        try:
            s = Settings()
            s.skip_above_hours = 5
            sel = select_games([bought, free, old], set(), s)
            assert [g.appid for g in sel.skipped[SKIP_REFUND]] == [1]
            assert {g.appid for g in sel.todo} == {2, 3}
            ach = select_achievement_games([Game(1, "New buy", achievements_total=5)], set(), s)
            assert not ach.todo and ach.skipped[SKIP_REFUND]
        finally:
            refund_guard.set_held({})


if __name__ == "__main__":
    unittest.main()
