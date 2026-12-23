"""A pretend PC for developing and testing the phone app without Steam.

Runs the REAL remote server of the Python program (src/steam_idle/remote_server.py) with
made-up games, so the phone app talks to exactly the same code as on a real PC.

    python mobile/tool/fake_pc.py [--port 8765] [--token TESTTEST]

Then pair the app with http://<this computer's IP>:8765/?t=TESTTEST
"""
from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from steam_idle.remote_server import RemoteServer  # noqa: E402

GAMES = [
    (440, "Team Fortress 2"), (620, "Portal 2"), (570, "Dota 2"), (730, "Counter-Strike 2"),
    (292030, "The Witcher 3: Wild Hunt"), (1245620, "ELDEN RING"), (105600, "Terraria"),
    (413150, "Stardew Valley"), (367520, "Hollow Knight"), (1145360, "Hades"), (250900, "The Binding of Isaac: Rebirth"),
    (4000, "Garry's Mod"), (218620, "PAYDAY 2"), (252490, "Rust"), (271590, "Grand Theft Auto V"),
]


class FakeBridge:
    def __init__(self) -> None:
        self.playtime = True
        self.ach = False
        self.free = False
        self.slots = 4
        self.start = time.time()
        self.push = False
        self.login = "idle"
        self.log = ["[12:00:01] INFO Library loaded: 15 titles (Steam Web API)",
                    "[12:00:02] INFO Playtime started with 4 games",
                    "[12:05:10] WARN Steam answered slowly, retrying"]

    def _row(self, i: int, appid: int, name: str) -> dict:
        target = 26.0
        hours = round(min(target, 3.0 + i * 1.9 + (time.time() - self.start) / 60), 1)
        state = "done" if hours >= target else ("running" if i < self.slots and self.playtime else "queued")
        return {"appid": appid, "name": name, "mode": "playtime", "state": state, "hours": hours,
                "target_hours": target, "progress": hours / target, "ach_unlocked": i * 3, "ach_total": 40 if i % 3 else -1,
                "ach_tab": "open"}

    def rows(self) -> list[dict]:
        return [self._row(i, a, n) for i, (a, n) in enumerate(GAMES)]

    def remote_status(self) -> dict:
        rows = self.rows()
        done = sum(r["state"] == "done" for r in rows)
        active = [r for r in rows if r["state"] == "running"]
        return {
            "api": 1, "app": "python", "version": "3.2.1", "host": "FAKE-PC", "time": int(time.time()),
            "library": {"total": len(rows), "loading": False, "source": "Steam Web API"},
            "playtime": {"running": self.playtime, "standby": False, "slots": self.slots, "active": len(active),
                         "open": len(rows) - done, "done": done, "total": len(rows), "progress": done / len(rows),
                         "eta": "2 d 3 h", "eta_sub": "Remaining"},
            "achievements": {"running": self.ach, "standby": False, "slots": 4, "active": 0, "open_games": 5,
                             "unlocked": 340, "total": 510, "eta": "–", "eta_sub": ""},
            "free": {"running": self.free, "available": True, "waiting": 12, "claimed": 120, "skipped": 3,
                     "total": 135, "claimed_session": 4 if self.free else 0, "pause_reason": "", "pause_until": None,
                     "login": "running" if self.login == "code" else "needed"},
            "active": active,
        }

    def remote_list(self, list_name: str, flt: str, query: str, offset: int, limit: int) -> dict:
        rows = self.rows()
        if list_name == "free":
            rows = [{"appid": a, "subid": a + 1, "name": n, "state": "claimed" if i % 2 else "waiting", "detail": "", "achievements": 0}
                    for i, (a, n) in enumerate(GAMES)]
        if flt not in ("", "all"):
            want = {"open": {"running", "queued"}, "waiting": {"waiting", "claiming"}}.get(flt, {flt})
            rows = [r for r in rows if r["state"] in want]
        if query:
            rows = [r for r in rows if query.lower() in r["name"].lower() or query == str(r["appid"])]
        return {"total": len(rows), "offset": offset, "items": rows[offset:offset + limit]}

    def remote_log(self, n: int) -> list[str]:
        return list(reversed(self.log))[:n]

    def remote_push(self, encrypted: bool) -> dict:
        return {"enabled": self.push, "server": "https://ntfy.sh", "topic": "sia-fake-pc" if encrypted else "",
                "subscribe": "ntfy://ntfy.sh/sia-fake-pc" if encrypted else "", "encrypted": encrypted,
                "state": "ready" if self.push else "off", "error": ""}

    def remote_steam_login(self, encrypted: bool) -> dict:
        busy = self.login == "code"
        return {"enabled": True, "encrypted": encrypted, "login": "running" if busy else "needed", "state": self.login,
                "url": "https://s.team/q/1/1234567890" if busy and encrypted else "",  # leads nowhere
                "device": "Steam Idle Automation (FAKE-PC)", "seconds_left": 300 if busy else 0, "text": ""}

    def remote_action(self, action: str, body: dict) -> dict:
        self.log.append(f"[{time.strftime('%H:%M:%S')}] INFO remote: {action}")
        if action == "achievements_start" and body.get("confirm") is not True:
            return {"ok": False, "error": "confirm required"}
        if action in ("playtime_start", "playtime_stop"):
            self.playtime = action.endswith("start")
        elif action in ("achievements_start", "achievements_stop"):
            self.ach = action.endswith("start")
        elif action in ("free_start", "free_stop"):
            self.free = action.endswith("start")
        elif action in ("push_on", "push_off"):
            self.push = action.endswith("on")
        elif action in ("steam_login_start", "steam_login_cancel"):
            if not body.get("encrypted"):
                return {"ok": False, "error": "not encrypted"}
            self.login = "code" if action.endswith("start") else "idle"
        elif action == "set_playtime_slots":
            self.slots = max(1, min(32, int(body.get("value", 4))))
        elif action not in ("library_reload", "game_toggle", "push_test"):
            return {"ok": False, "error": f"unknown action: {action}"}
        return {"ok": True, "message": f"OK: {action}"}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--token", default="TESTTEST")
    ap.add_argument("--tls", action="store_true", help="HTTPS with a fresh self-made certificate")
    ap.add_argument("--secret", default="test-pair-secret", help="pairing secret for certificate renewals")
    a = ap.parse_args()
    srv = RemoteServer(FakeBridge(), version="3.2.1")
    cert = None
    if a.tls:
        import tempfile
        from steam_idle.remote_tls import CertStore
        cert = CertStore(Path(tempfile.mkdtemp(prefix="sia_fake_pc_"))).create()
    srv.start(a.port, a.token, tls=cert, pair_secret=a.secret)
    print(f"fake PC on port {srv.port}, code {a.token}" + (f", fingerprint {cert.fingerprint}" if cert else ""),
          flush=True)
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        srv.stop()


if __name__ == "__main__":
    main()
