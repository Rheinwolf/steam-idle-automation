"""A pretend PC for developing and testing the phone app without Steam.

Runs the REAL remote server of the Python program (src/steam_idle/remote_server.py) with
made-up games, so the phone app talks to exactly the same code as on a real PC.

    python mobile/tool/fake_pc.py [--port 8765] [--token TESTTEST]

Then pair the app with http://<this computer's IP>:8765/?t=TESTTEST
"""
from __future__ import annotations

import argparse
import base64
import datetime
import io
import json
import socket
import sys
import threading
import tempfile
import time
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from steam_idle import addon_desk, addons, beat_times, card_buy, card_farming, cloud_desk, companion_desk, companion_run, companions, diary_desk, downloads, downloads_desk, friend_achievements, friend_hours, game_news, game_night, gone_desk, gone_games, idle_review, jotter, jotter_desk, kept, ladder_list, launch_desk, launch_options, market, mod_desk, note_bundle, other_shops, paid_desk, paid_prices, pile_desk, plans, play_diary, play_history, players_desk, players_now, rank_hunter, remote_addons, remote_cloud, remote_companions, remote_details, remote_diary, remote_downloads, remote_friend_ach, remote_friends, remote_gone, remote_jotter, remote_launch, remote_level, remote_mods, remote_night, remote_paid, remote_pile, remote_players, remote_review, remote_room, remote_saves, remote_shops, remote_shots, remote_steam_check, remote_trophies, remote_wishes, room_desk, room_guard, save_guard_desk, savegames, shame_pile, shops_desk, shot_guard_desk, steam_check, steam_check_desk, steam_level, steam_level_desk, steam_replay, trophies, trophies_desk, voice, wish_desk, wishlist  # noqa: E402
from steam_idle.catalog import CatalogApp  # noqa: E402
from steam_idle.config import Settings, set_data_dir  # noqa: E402
from steam_idle.library import Game  # noqa: E402
from steam_idle.game_news_desk import NewsDesk  # noqa: E402
from steam_idle.i18n import Translator  # noqa: E402
from steam_idle.log_feed import LogFeed  # noqa: E402
from steam_idle.net_history import NetHistory  # noqa: E402
from steam_idle.own_addresses import Address  # noqa: E402
from steam_idle.ping_history import PingHistory  # noqa: E402
from steam_idle.remote_server import RemoteServer  # noqa: E402
from steam_idle.remote_settings import Desk  # noqa: E402
from steam_idle.self_destruct import Gate  # noqa: E402
from steam_idle.wishlist import WishItem  # noqa: E402

VERSION = (Path(__file__).resolve().parents[2] / "VERSION").read_text(encoding="utf-8").strip()
GAMES = [
    (440, "Team Fortress 2"), (620, "Portal 2"), (570, "Dota 2"), (730, "Counter-Strike 2"),
    (292030, "The Witcher 3: Wild Hunt"), (1245620, "ELDEN RING"), (105600, "Terraria"),
    (413150, "Stardew Valley"), (367520, "Hollow Knight"), (1145360, "Hades"), (250900, "The Binding of Isaac: Rebirth"),
    (4000, "Garry's Mod"), (218620, "PAYDAY 2"), (252490, "Rust"), (271590, "Grand Theft Auto V"),
]


ME = "76561190000000000"        # no real account has such a number


# v3.3.8: a small drawn landscape, the same as in the demo of the apps
PICTURE = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAMgAAABwAgMAAAAmr9cVAAAADFBMVEX/7Kr6xHh4SGBKLE7TmhcGAAACMklEQVR42u2XQW7cMAxFPwlprwL2fXgEFXBOmS56hLlPN7NOA7iLsTUS9e2xgQbIwgbiQcZ6FPk/TSXyhrOX4kIu5EL+KzK//z6L/MLf2zlkBnA/h3wuPyeQ+7LTCeRWbkeRuWx1GPms7t/K/XtV0fW+fBGSAADypbvYaUQSAgAs9yNIiEsV6TCSYI/c7CgihoTUCPYKCUBAaEppkEA9EZOmlAb5wSVOmBCNRhb7c/OlPJbI24YvAQMpBRDbtDLVsjyu7CzxiHXdIVSWJxL7eKGYw5HUx0vu0yPWelw3SeCIVPW2pfhIBRn6eINTziPWxzPeSur2NpKXi6QuicS7tMosqosee4kdntTvbHRQSNW86qMkrqw9ZVSfa+glrn8TWxAmjrEORVgVI+IIH4F5RXIvjh8EQxFUu4jCurfuQe0jGp/FpdO1j5icpVVmw4q4ty6wvABZF2pfqRg9I2CLBEoipl7idaKviLFB3F8xluaPJOvEZnouSP/YxPbPSutMGcL+8drkFYflgNxF6seSJfNjuEGsdTi+PvdrB6IBmF4ig1dxVy0A0GrB2Hwc+YOkhM+HkakpiR7o5Eiiw2VN4qf5wyLX9hBkWotUGpmYM5YileffmROtLFKukjcn5mcquuFF+8VanJShxBzPNM8y+lhfRaNbTgtCu3eg9DL5qQ3Pb9vHI3TL7OfeLuusmy21rvViRt1pXDEAo/WdvPN6jDyF93nn+mBPZb7+sbqQCzl6/QOAiWgUxBijywAAAABJRU5ErkJggg==")


class FakeSteam:
    """v3.2.1: invented friends for the real comparison; their hours are thrown once and stay the same."""
    PEOPLE = {"Captain Toast": 9, "Aunt Gertrude": 4, "Night Owl": 2, "Bob from Accounting": 0, "Sir Hides-a-Lot": None}
    IDS = {ME: 5, **{f"7656119{i:010d}": factor for i, factor in enumerate(PEOPLE.values(), 1)}}

    def everyone(self, steam_id: str) -> list:
        return [friend_hours.Friend(i, name) for i, name in zip(list(self.IDS)[1:], self.PEOPLE)]

    def games(self, steam_id: str, free: bool, names: bool):
        factor = self.IDS[steam_id]
        if factor is None:
            return None
        lot = int(steam_id[-3:])
        return ({appid: friend_hours.Played(minutes := factor * ((i * 37 + lot * 53) % 90) * 60, min(minutes, 45 * factor))
                 for i, (appid, _) in enumerate(GAMES) if (i + lot) % 5 or steam_id == ME}, dict(GAMES) if names else {})

    # v3.2.6: made-up achievements for the same people; who has played longer has more of them
    def achievements(self, appid: int, language: str) -> list:
        return [friend_achievements.Achievement(f"A{n}", f"Made-up feat {n + 1}", "Do it without looking.", n % 9 == 8, max(0.4, 92 - n * 7.3))
                for n in range(10 + appid % 31)]

    def unlocked(self, steam_id: str, appid: int) -> dict[str, int]:
        lot = int(steam_id[-3:])
        chance = min(97, 12 + 11 * (self.IDS[steam_id] or 0))
        return {a.name: 0 if n % 7 == 6 else 1_760_000_000 + (n * 5 + lot * 3) * 86_400
                for n, a in enumerate(self.achievements(appid, "en")) if (n * 37 + lot * 29 + appid) % 100 < chance}

    def counts(self, steam_id: str, appids) -> dict[int, tuple[int, int]]:
        return {a: (len(self.unlocked(steam_id, a)), len(self.achievements(a, "en"))) for a in appids}


class FakeMarket:
    """v3.2.7: made-up sets of trading cards and their prices for the real desk; nobody asks Steam, and nothing can be bought."""
    steamid = ME

    def badges(self, pause=None) -> list:
        return [market.Badge(appid, name, i == 6, 0 if i == 6 else i % 4, 1 + i % 5, 6 + i % 5) for i, (appid, name) in enumerate(GAMES[:9])]

    def set_page(self, badge) -> tuple:
        cards = [card_farming.SetCard(f"Made-up card {n + 1}", int(n < badge.have)) for n in range(badge.total)]
        return cards, tuple(f"{badge.appid}-Made-up card {n + 1}" for n in range(badge.have, badge.total)), badge.level

    def offers(self, name: str) -> card_buy.Offers:
        cents = 3 + sum(map(ord, name)) % 9
        return card_buy.Offers(() if name.endswith("d 7") else ((cents, 3), (cents + 1, 400)), 3, time.time())


class FakeBridge:
    def __init__(self) -> None:
        self.playtime = True
        self.signed_in = False
        self.ach = False
        self.free = False
        self.slots = 4
        self.picked: dict[int, bool] = {}       # games started or stopped one by one
        self.start = time.time()
        self.push = False
        self.nb: dict = {}
        self.when = note_bundle.Bundle(lambda: self.nb, lambda: Path(tempfile.gettempdir()) / "sia-fake-pc-nowhere")
        self.login = "idle"
        self.road = None
        self.gate, self.boom, self.crashed = Gate(), 0.0, True    # v2.6.6: the real timer in front of a pretend bang
        self.sale = {"held": False, "pause": 10.0}                 # v3.2.5: a pretend sale that never gets further
        self.boom_phone = "yes"                                   # v3.0.2: yes, no, or once = no more after it was cancelled
        self.outage, self.asked = "none", 0.0
        self.freed, self.hushed = set(), set()          # v3.2.0
        self.shown = False                              # v3.2.9
        self.silent, self.mended, self.repairs = set(), set(), True     # tripwire
        self.replay_asked = False
        self.folder = tempfile.TemporaryDirectory()
        self.history = PingHistory(dict, lambda: Path(self.folder.name))
        self.net_history = self._net_history()
        self.feed = LogFeed()
        self.settings = Settings(language="en")
        account = Settings(steam_id=ME, api_key="made-up", fc_pause=0, fa_pause=0)
        self.friends = friend_hours.Desk(Path(self.folder.name) / friend_hours.DOC_FILE, ME, lambda: account, client=lambda key: FakeSteam())
        self.friend_ach = friend_achievements.Desk(Path(self.folder.name) / friend_achievements.DOC_FILE, self.friends, lambda: account, client=lambda key: FakeSteam())
        self.night = self._night()
        self.buy = card_buy.Desk(Path(self.folder.name) / card_buy.DOC_FILE, FakeMarket(), lambda: account,
                                 lambda: [SimpleNamespace(appid=a, playtime_minutes=90 * i) for i, (a, _) in enumerate(GAMES)])
        self.buy._pause = lambda seconds: None
        self.buy.round._say("run")  # v3.9.8: nobody ticks it here, so it stays like this
        self.paid = paid_desk.PaidDesk(lambda: account, lambda: lambda key, **_: key, games=self._owned, live=self._owned, log=self.feed.append,  # v3.3.0
                                       post=lambda fn: fn(), changed=lambda: None, history=lambda _s, _known, _stop: (self._bought(), True), prices=lambda _s, _a: {},
                                       login=lambda _s: ME, owner=lambda _s: ME)
        self.wishlist = Settings(language="en", steam_id=ME, wishlist_check_hours=6, wishlist_country="DE")
        self.wishes = wish_desk.WishDesk(lambda: self.wishlist, lambda: Translator("en"), log=self.feed.append, post=lambda fn: fn(), changed=lambda: None, found=lambda _r: None,  # v3.3.3
                                         desktop=lambda *_: None, phone=lambda *_: None, out=lambda *_: None)
        self.save_guard = self._guard()
        self.shots = self._shots()
        self.room = self._room()
        self.diary = self._diary()
        self.trophies = self._trophies()
        self.pile = self._pile()
        self.downloads = self._downloads()
        self.gone = self._gone()
        self.addons = self._addons()
        self.launch = self._launch()
        self.players = self._players()
        self.cloud = self._cloud()
        self.jotter = self._jotter()
        self.shops = self._shops()
        self.companions = self._companions()
        self.mods = self._mods()
        level = steam_level.Standing(58, 20_100, 91, 9200, 700, 620, 412)                          # v3.3.5: an invented level over the same made-up sets of cards
        self.level = steam_level_desk.LevelDesk(lambda: account, lambda: Translator("en"), SimpleNamespace(get=lambda: self.buy, stop=self.buy.stop), log=self.feed.append, post=lambda fn: fn(),
                                                changed=lambda: None, name=lambda appid: dict(GAMES).get(appid, ""), owner=lambda _s: ME, fetch=lambda *_: level)
        answers = {p.id: steam_check.Found(steam_check.OK, 3, 200, "json", 14_000, 120 + 30 * i) for i, p in enumerate(steam_check.PROBES)}          # v3.3.7: an invented Steam that has rebuilt one page
        answers |= {"market": steam_check.Found(steam_check.CHANGED, 0, 200, "page", 51_000, 400), "tags": steam_check.Found(steam_check.DOWN, 0, 503, "", 0, 60), "family": steam_check.Found(steam_check.EMPTY, 0, 200, "json", 60, 90)}
        self.asked_steam = Settings(steam_id=ME)
        self.steam_check = steam_check_desk.CheckDesk(lambda: self.asked_steam, lambda: Translator("en"), log=self.feed.append, post=lambda fn: fn(), changed=lambda: None, owner=lambda _s: ME,
                                                      look=lambda _access, wanted, **_: {i: f for i, f in answers.items() if i in wanted})
        plans.adopt(self.settings)                                # v3.1.7: what is played, as blocks
        self.news = None                                          # main() makes it, in a folder of its own
        for i in range(236):
            stamp = time.strftime("%H:%M:%S", time.localtime(self.start - (240 - i) * 45))
            name = GAMES[i % len(GAMES)][1]
            self.feed.append(f"{stamp}  " + ("WARN Steam answered slowly, retrying" if i % 53 == 40 else
                             "ERROR The store did not answer (HTTP 503)" if i % 97 == 80 else
                             f"{name}: Running for {i // 60}:{i % 60:02d}:04, {12 - i // 60}:{59 - i % 60:02d}:56 left"))

    def _news_desk(self) -> NewsDesk:
        """The real desk (v3.2.4) with an invented Steam: two posts for each game but the last one."""
        now = int(time.time())

        def steam(url: str) -> bytes:
            if "GetNewsForApp" not in url:
                return b""
            appid = int(url.partition("appid=")[2].partition("&")[0])
            n = next((i for i, (a, _name) in enumerate(GAMES) if a == appid), len(GAMES) - 1)
            text = "[h2]Changes[/h2][p]The team has been busy.[/p][list][*]Doors open now[*]Doors close now[/list]"
            posts = [] if n == len(GAMES) - 1 else [
                {"gid": f"{appid}{i}", "title": title, "date": now - (n * 7 + i * 30 + 2) * 3600, "contents": text, "url": f"https://store.steampowered.com/news/app/{appid}",
                 "feedname": "steam_community_announcements", "feedlabel": "Community Announcements", "feed_type": 1, "tags": ["patchnotes"] if i else []}
                for i, title in enumerate(("Community weekend", f"Update 1.{n}"))]
            return json.dumps({"appnews": {"appid": appid, "newsitems": posts}}).encode()

        games = [SimpleNamespace(appid=a, name=n, playtime_minutes=600, recent_minutes=30) for a, n in GAMES]
        desk = NewsDesk(lambda: self.settings, lambda: Translator("en"), games=lambda: games, log=lambda *_: None, post=lambda work: work(), changed=lambda: None,
                        desktop=lambda *_: None, phone=lambda *_: None, out=lambda *_: None, get=steam)
        desk._rules = lambda s: {**game_news.options_from(s), "gn_pause": 0}
        desk.start()
        return desk

    def remote_news(self) -> NewsDesk:
        return self.news

    def _row(self, i: int, appid: int, name: str) -> dict:
        target = 26.0
        hours = round(min(target, 3.0 + i * 1.9 + (time.time() - self.start) / 60), 1)
        runs = self.picked.get(appid, i < self.slots and self.playtime)
        state = "running" if runs else "done" if hours >= target else "queued"
        return {"appid": appid, "name": name, "mode": "playtime", "state": state, "hours": hours,
                "target_hours": target, "progress": hours / target, "ach_unlocked": i * 3, "ach_total": 40 if i % 3 else -1,
                "ach_tab": "open"}

    def rows(self) -> list[dict]:
        return [self._row(i, a, n) for i, (a, n) in enumerate(GAMES)]

    def remote_voice(self, heard: str, lang: str) -> dict:
        """v3.1.1: the real understanding, with the made-up library."""
        rows = self.rows()
        games = [Game(r["appid"], r["name"], playtime_minutes=int(r["hours"] * 60)) for r in rows]
        return voice.answer(remote_details.snapshot(self.settings, "en", games, {r["appid"] for r in rows if r["state"] == "done"},
                                                    playing=frozenset(r["appid"] for r in rows if r["state"] == "running")), heard, lang)

    def remote_pings(self) -> PingHistory:
        return self.history

    def _net_history(self) -> NetHistory:
        """v2.8.5: some outages of the last weeks, and made-up addresses; a report that is marked as read goes."""
        book = NetHistory(dict, lambda: Path(self.folder.name), read=lambda _id: setattr(self, "outage", "none"),
                          local=lambda: [Address("192.168.178.20", "lan", "Ethernet"), Address("10.2.0.2", "vpn", "ProtonVPN")],
                          public=lambda: {"ip": "203.0.113.20", "country": "DE"})
        for days, minutes, verdict, missing in ((23, 41, "good", 0), (15, 3, "", 0), (11, 126, "partly", 412), (6, 17, "good", 0),
                                                (5, 2, "", 0), (2, 74, "unsure", 0), (0.01, 13.7, "good", 0)):
            start = int(self.start - days * 86400 - minutes * 60)
            book.add(start, start + minutes * 60, seconds=minutes * 60, games=32)
            book.judged([start], verdict, missing)
        return book

    def remote_net(self) -> NetHistory:
        return self.net_history

    def remote_status(self) -> dict:
        rows = self.rows()
        done = sum(r["state"] == "done" for r in rows)
        active = [r for r in rows if r["state"] == "running"]
        return {
            "api": 1, "app": "Desktop app (Windows 11)", "os": "Windows 11", "version": VERSION, "host": "FAKE-PC", "time": int(time.time()),
            "library": {"total": len(rows), "loading": False, "source": "Steam Web API"},
            "playtime": {"running": self.playtime, "standby": False, "slots": self.slots, "active": len(active),
                         "open": len(rows) - done, "done": done, "total": len(rows), "progress": done / len(rows),
                         "eta": "2 d 3 h", "eta_sub": ""},
            "achievements": {"running": self.ach, "standby": False, "slots": 4, "active": 0, "open_games": 5,
                             "unlocked": 340, "total": 510, "eta": "–", "eta_sub": ""},
            "free": {"running": self.free, "available": True, "waiting": 12, "claimed": 120, "skipped": 3,
                     "total": 135, "claimed_session": 4 if self.free else 0, "pause_reason": "", "pause_until": None,
                     "login": "running" if self.login == "code" else ("ok" if self.signed_in else "needed"), "login_ends": 0},
            "active": active, "tripwire": self._tripwire(), "steam_events": self._events(), "net": self._net(), "boom": self._boom(),
            "sale": self._sale(),
        }

    def _sale(self) -> dict:
        held, pause = self.sale["held"], self.sale["pause"]
        next_in = 0 if held else int(pause)
        return {"kind": "sell", "done": 41, "total": 340, "held": held, "why": "held" if held else "pause", "next": next_in,
                "left": int(298 * pause) + next_in, "sent": 41, "open": None, "limit": 0, "pause": pause}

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

    # -- what the detail pages show (v2.0.5) ------------------------------------------------------
    def remote_details(self) -> dict:
        now = int(time.time())
        top = sorted(self.rows(), key=lambda r: -r["hours"])
        worth = [{"appid": r["appid"], "name": r["name"], "hours": r["hours"], "price": 29.99,
                  "per_hour": round(29.99 / max(1.0, r["hours"]), 4)} for r in top]
        steps = [(20000, 1580.0, 2.1), (50000, 31580.0, 41.1), (100000, 81580.0, 106.2), (250000, 231580.0, 301.5)]
        return {
            "stats": {"games": 1284, "by_kind": {"paid": 1131, "free": 118, "family": 35}, "played": 902, "unplayed": 382,
                      "hours": 18420.4, "avg_hours": 14.35, "median_hours": 3.1, "recent_hours": 5210.5,
                      "buckets": [{"key": k, "from": a, "to": b, "count": n} for k, a, b, n in (
                          ("never", 0, 0, 382), ("lt1", 0, 1, 148), ("h1_5", 1, 5, 263), ("h5_20", 5, 20, 197),
                          ("h20_100", 20, 100, 241), ("h100", 100, None, 53))],
                      "top": [{"appid": r["appid"], "name": r["name"], "hours": round(r["hours"] * 41, 1)} for r in top[:10]],
                      "achievements": {"games": 811, "unlocked": 21340, "total": 48912, "perfect": 146, "started": 498,
                                       "percent": 47.6},
                      "value": {"currency": "EUR", "source": "current", "priced": 1066, "regular": 18211.4, "current": 11384.2,
                                "lowest": 4102.9, "chosen": 11384.2, "unplayed": 3920.8, "per_hour": 0.618, "at_goal": 377},
                      "closest": worth[:5], "worst": worth[-5:]},
            "invisible": {"on": True, "phase": "idle" if self.shown else "hidden", "status": "" if self.shown else "invisible", "before": "" if self.shown else "online",
                          "sure": not self.shown, "why": "", "skip": self.shown, "since": 0 if self.shown else now - 5400, "left": 0},
            "cost": {"currency": "EUR", "main": "month", "typical": False, "since": now - 40 * 86400, "watts": 85.0, "price": 0.373, "extra_watts": 5.0,
                     "around": 15.42, "per_thousand": 0.9127,
                     "periods": {key: {"cost": kwh * 0.373, "kwh": kwh, "seconds": kwh * 42353, "game_seconds": kwh * 1_300_000}
                                 for key, kwh in (("today", 0.71), ("week", 9.83), ("month", 38.4), ("year", 52.6), ("all", 52.6))}},
            "rank": {**self._rank(18420.37, steps), "paid": self._rank(16903.82, [(h, h - 16903.82, d + 2) for h, _m, d in steps]),
                     "ladder": {"at": now - 86400, "hours": 18301.5, "area": "country", "measured": now - 4 * 86400,
                                "ranks": [{"area": "country", "place": 8685, "gain": 132, "since": now - 2 * 86400},
                                          {"area": "region", "place": 72765, "gain": 940, "since": now - 2 * 86400},
                                          {"area": "world", "place": 202410, "gain": None, "since": 0}],
                                "next": [{"place": p, "ahead": 8685 - p, "hours": (8685 - p) * 1.8, "days": (8685 - p) / 420}
                                         for p in (8650, 8600, 8550, 8500, 8450)],
                                "areas": {area: {"measured": now - 4 * 86400, "next": [
                                    {"place": p, "ahead": own - p, "hours": (own - p) * per, "days": (own - p) * per / 756} for p in goals]}
                                    for area, own, per, goals in (("country", 8685, 1.8, (8650, 8600, 8550, 8500, 8450)),
                                                                  ("region", 72765, 0.2, (72500, 72000, 71500, 71000, 70500)),
                                                                  ("world", 202410, 0.07, (202000, 201000, 200000, 199000, 198000)))}},
                     "ladder_ask": self._ladder_ask()},
            "party": {"reached": [{"hours": h, "name": n, "at": now - d * 86400, "total": h + 0.2, "games": g, "view": "all"}
                                  for h, n, d, g in ((18000, "", 0.1, 902), (15000, "", 9, 871), (10000, "", 40, 640))],
                      "animate": True, "humor": True,
                      "picture": {"form": "square", "look": "auto", "name": "", "date": True, "days": True, "games": True}},
            "schedule": {"enabled": True, "rules": 2, "modes": {"playtime": {"allowed": True, "next": now + 5 * 3600}}},
            "tripwire": self._tripwire(), "steam_events": self._events(), "perfect": self._perfect(), "review": time.localtime().tm_year,
        }

    def _perfect(self) -> dict:
        """v3.2.0: games that lost their 100 %."""
        now = int(self.start)
        rows = ((1245620, "ELDEN RING", "new", 42, 45, 42, 1), (620, "Portal 2", "gone", 51, 51, 37, 6), (413150, "Stardew Valley", "old", 40, 49, 40, 0),
                (367520, "Hollow Knight", "new", 57, 63, 63, 30))
        return {"on": True, "perfect": 146, "open": 3, "good": now - 3600, "busy": False, "error": "", "again": "wait", "wait_days": 14, "games": [
            {"appid": appid, "name": name, "kind": kind, "before": before, "total": total, "unlocked": got, "at": now - days * 86400,
             "back": now - 20 * 86400 if got == total else 0, "free": now if appid in self.freed else 0, "muted": appid in self.hushed}
            for appid, name, kind, before, total, got, days in rows]}

    def remote_ladder(self, ask: dict) -> dict:
        """v4.0.7: a made-up ranking, a thousand names worldwide and a hundred at home."""
        names, now = ("Nordlicht", "Kaffeekanne", "zzz", "Idle Hans", "Pixelpanda", "Frau Holle", "404 Schlaf"), self.start - 86400

        def people(n: int, top: float, step: float) -> tuple:
            return tuple(rank_hunter.Player(str(76561190000000000 + i), f"{names[i % 7]} {i + 1}", top - i * step) for i in range(n))
        world, home = people(1000, 180_000, 120.5), people(100, 96_000, 640)
        both = [{p.steam_id: p.hours - 24 - i % 300 for i, p in enumerate(x) if i % 5} for x in (world, home)]
        ladder = rank_hunter.Ladder(now, 18301.5, 202410, 72765, 8685, "DE", "world", world, now - 86400, both[0],
                                    others={"country": rank_hunter.Ladder(now, area="country", players=home, before_at=now - 86400, before=both[1])})
        keeper = type("Keeper", (), {"ladder": lambda _self, _own: ladder})()
        return ladder_list.answer(remote_details.Snapshot(Settings(steam_id=ME, rank_ladder=True, rank_ladder_area="country"), keeper=keeper), ask)

    def _ladder_ask(self) -> dict:
        """v3.0.0: a look takes three seconds here, and new hours are possible in two."""
        left = self.asked + 15 - time.time()
        return {"busy": left > 12, "error": "", "wait": max(0, round(left)), "fresh_at": int(self.start) + 7200, "requests": 14 + 2 * (self.asked > 0), "most": 1000, "rereads": True}

    def remote_review(self, year: int) -> dict:
        """v2.7.7: 32 games since the summer, with a break; the real program turns them into the numbers."""
        now, this = time.time(), time.localtime().tm_year
        full = idle_review.season(datetime.date.today()) or this      # as in the real program: until 15 January the year before
        years = sorted({this, full, full - 1}, reverse=True)
        year = year if year in years else full
        past, opts = play_history.History(names=dict(GAMES)), dict(idle_review.DEFAULTS)
        times: dict = {}
        if year == full:
            for day in range(1, 160):
                if day % 17 in (3, 4) or 60 < day < 75:
                    continue
                for i, (appid, _name) in enumerate(GAMES):
                    if day % 7 < i % 8 - 1:
                        continue
                    start = now - day * 86400 - (i * 7 + day * 5) % 11 * 3600
                    past.runs[play_history.IDLE].setdefault(appid, []).append((start, start + (3 + (i * 5 + day) % 11) * 3600))
                times.setdefault(GAMES[day % 9][0], {})[f"A{day}"] = int(now - day * 86400)
            past.runs[play_history.IDLE] = {a: play_history.merge_spans(x) for a, x in past.runs[play_history.IDLE].items()}
            past.since, past.free = now - 159 * 86400, [now - d * 43200 for d in range(1, 48)]
        review = idle_review.build(past, times, year, now, opts, dict(GAMES), 9)
        if self.replay_asked:
            top = [(appid, 7_400_000 - i * 610_000) for i, (appid, _name) in enumerate(GAMES[:10])]
            review.replay = steam_replay.Replay(year, steam_replay.READY, 61_200_000, 9120, 912, 143, 2210, 214,
                                                [0, 120_000, 480_000, 0, 960_000, 2_100_000, 5_400_000, 8_200_000, 9_100_000,
                                                 11_300_000, 13_900_000, 9_640_000], top)
        else:
            review.replay = steam_replay.Replay(year)       # the first answer: Steam is being asked
        self.replay_asked = True
        return remote_review.document(review, years, opts)

    def _rank(self, total: float, steps) -> dict:
        return {"total_hours": total, "running": self.slots, "games": 1284, "title": 3, "per_day": 768.0, "source": "measured",
                "reached": 10000, "limit": None,
                "steps": [{"hours": h, "name": "", "place": 0, "missing": m, "days": d, "beyond": False} for h, m, d in steps]}

    def _tripwire(self) -> dict:
        """v2.8.6: with ``--tripwire bad`` Steam lost one game in an outage and is silent about a second one."""
        now, start = int(time.time()), int(self.start)
        moon = {"appid": 1492610, "name": "Moonshot - The Great Espionage", "kind": "diff", "running": False, "app": 1566, "steam": 1355, "missing": 211,
                "stopped": start - 13500, "why": "outage", "outage": [start - 13560, start - 13409], "tries": 0, "can_fix": True, "next": "you"}
        village = {"appid": 1455840, "name": "Dorfromantik", "kind": "stall", "running": True, "app": 640, "steam": 498, "missing": 142,
                   "stopped": start - 142 * 60, "why": "one", "outage": None, "tries": 0, "can_fix": True, "next": "auto" if self.repairs else "you"}
        cases = [c for c in (moon, village) if c["appid"] in self.silent]
        fixed = [{"appid": c["appid"], "name": c["name"], "minutes": c["missing"], "at": now - 60, "restart": c["running"], "ok": False}
                 for c in (moon, village) if c["appid"] in self.mended]
        fixed.append({"appid": 413150, "name": "Stardew Valley", "minutes": 138, "at": start - 7200, "restart": True, "ok": True})
        return {"state": "bad" if cases else "ok", "checked": now - 540, "games": self.slots, "problems": [c["appid"] for c in cases], "learned_minutes": 4,
                "wait_minutes": 120, "missing": sum(c["missing"] for c in cases), "cases": cases, "unknown": ["American Truck Simulator Dedicated Server"],
                "fixed": fixed, "auto": {"restart": self.repairs, "catch_up": self.repairs}, "tries": 2,
                "actions": ["tripwire_fix", "tripwire_check", "tripwire_auto", "tripwire_ignore"]}

    def _boom(self) -> dict:
        """v2.6.6: a library of 1284 games that starts on paper, and the note of a PC that did not survive."""
        out = {"phase": "running" if self.boom else "", "count": 1284, "ready": True, "timer": 120, "need_mb": 1284 * 45,
               "ram_free_mb": 9216, "ram_total_mb": 16384, "cpu": 12, "what": "idle", "real": 0, "phone": self.boom_phone != "no"}
        if self.boom:
            on = min(1284, int((time.time() - self.boom) * 4))
            out.update(running=on, starting=0, failed=0, waiting=1284 - on, ram_free_mb=max(120, 9216 - on * 45))
        if self.crashed:
            out["before"] = {"crashed": True, "rebooted": True, "noted": "", "began": "2026-12-25 11:46:36", "seconds": 312, "peak": 417,
                             "launched": 420, "total": 1284, "last": "Hades", "ram_free_mb": 96, "end": "", "log": "boom.log"}
        return out

    def _net(self) -> dict:
        """v2.5.1: the PC was offline for a while, and Steam has nearly everything."""
        if self.outage == "none":
            return {"state": "online", "seconds": 0, "checked": int(time.time()) - 20, "check_minutes": 1, "board": True, "report": None}
        end = int(self.start) - 900
        if self.outage == "now":
            return {"state": "offline", "seconds": 821, "checked": int(time.time()) - 20, "check_minutes": 1, "board": True, "report": None}
        good = self.outage == "good"
        return {"state": "online", "seconds": 0, "checked": int(time.time()) - 20, "check_minutes": 1, "board": True, "report": {
            "id": end - 821, "start": end - 821, "end": end, "seconds": 821, "state": "done", "verdict": "good" if good else "partly",
            "title": "net_good" if good else "net_partly", "sub": "net_good_sub" if good else "net_partly_sub",
            "lines": [["ok", "net_li_games", 32], ["ok", "net_li_time_ok", 0], ["ok", "net_li_ach_ok", 3], ["ok", "net_li_free", 0]] if good else
                     [["ok", "net_li_games", 32], ["missing", "net_li_time_missing", 412], ["ok", "net_li_ach_ok", 3],
                      ["info", "net_li_catch_up", 0], ["ok", "net_li_free", 0]]}}

    def _events(self) -> dict:
        now = int(time.time())
        return {"mode": "sale", "running": True, "items_total": 14, "items_earned": 6, "ends": now + 9 * 86400,
                "checked": now - 3600, "error": "", "events": [
                    {"kind": "sale", "name": "Winter Sale", "start": now - 5 * 86400, "end": now + 9 * 86400, "now": True},
                    {"kind": "fest", "name": "Next Fest", "start": now + 60 * 86400, "end": now + 67 * 86400, "now": False}]}

    def remote_game(self, appid: int) -> dict | None:
        row = next((r for r in self.rows() if r["appid"] == appid), None)
        if row is None:
            return None
        run = ({"elapsed": 5400, "remaining": round((row["target_hours"] - row["hours"]) * 3600), "unlocked_now": 0}
               if row["state"] == "running" else None)
        return {"appid": appid, "name": row["name"], "kind": "paid", "hours": row["hours"], "recent_hours": 11.4,
                "playtime": {**row, "protected": 0, "detail": "", "counts": True, "run": run},
                "achievements": {**row, "mode": "achievements", "state": "queued", "ach_unlocked": 7, "ach_total": 12,
                                 "protected": 1, "detail": "", "counts": True, "run": None},
                "price": {"currency": "EUR", "free": False, "regular": 29.99, "current": 8.99, "lowest": 5.99, "own": None,
                          "chosen": 8.99, "per_hour": round(8.99 / max(1.0, row["hours"]), 4), "target_hours": 18.0},
                "beat": {"main": 24.5, "extra": 51.0, "full": 103.0, "own": None, "chosen": 24.5},
                "proton": {"tier": "platinum", "reports": 1893},
                "chase": {"pace": 24.0, "players": [
                    {"name": "Place 1", "hours": 17268.0, "gap": 16068.0, "pace": 6.0, "cases": [
                        {"case": "still", "kind": "reached", "days": 669.5}, {"case": "same", "kind": "reached", "days": 892.7},
                        {"case": "nonstop", "kind": "keeps", "days": None}]},
                    {"name": "", "hours": 1100.0, "gap": -100.0, "pace": None, "cases": [
                        {"case": "still", "kind": "passed", "days": None}, {"case": "same", "kind": "unknown", "days": None},
                        {"case": "nonstop", "kind": "passed", "days": None}]}]}}

    def remote_achievements(self, appid: int) -> dict | None:
        if all(a != appid for a, _ in GAMES):
            return None
        now = int(time.time())
        rows = [("First steps", "Finish the first chapter.", 0, 81.3), ("Night shift", "Play for ten hours.", 1, 54.0),
                ("Collector", "Find 50 items.", 3, 33.8), ("Against all odds", "Win with one health point left.", 9, 6.2),
                ("Well read", "Open every book.", 14, 18.9), ("Good neighbour", "Help 20 villagers.", 22, 27.5),
                ("Early bird", "Get up before six.", 31, 45.1), ("Marathon", "Walk 42 kilometres.", None, 12.4),
                ("Untouched", "Beat a boss without being hit.", None, 3.1), ("The end?", "", None, 9.8),
                ("Rich", "Own a million coins.", None, 7.7), ("Completionist", "Unlock everything else.", None, 1.4)]
        return {"appid": appid, "error": "", "items": [
            {"name": f"ACH_{i}", "display": n, "desc": d, "hidden": not d, "icon": "", "icon_locked": "",
             "unlocked": days is not None, "time": now - days * 86400 if days is not None else 0, "percent": p}
            for i, (n, d, days, p) in enumerate(rows)]}

    def remote_settings(self, language: str) -> Desk:
        """v2.9.8: the real list of settings with values of its own; while the pretend run is on, a new target asks first."""
        return Desk(self.settings, language, store=lambda key, value: setattr(self.settings, key, value), playing=lambda: self.playtime,
                    presses={"net:net_check": lambda: self.feed.append("net_check"), "plan_dice:plan_roll": lambda: self.feed.append("plan_roll")},
                    log=lambda line: self.feed.append(f"{time.strftime('%H:%M:%S')}  {line}"))

    def remote_log(self, n: int) -> list[str]:
        return self.feed.newest(n)

    def remote_log_page(self, n: int, after: int | None = None, src: str = "") -> dict:
        return {**self.feed.page(n, after), "src": "app"}

    def remote_log_wait(self, after: int, src: str, seconds: float, alive) -> None:
        self.feed.wait(after, seconds, alive)

    def remote_push(self, encrypted: bool) -> dict:
        return {"when": self.when.answer(), "enabled": self.push, "server": "https://ntfy.sh", "topic": "sia-fake-pc" if encrypted else "",
                "subscribe": "ntfy://ntfy.sh/sia-fake-pc" if encrypted else "", "encrypted": encrypted,
                "state": "ready" if self.push else "off", "error": ""}

    def remote_relay(self, encrypted: bool, phone: str = "") -> dict:
        return self.road.answer(encrypted, phone) if self.road else {"enabled": False, "encrypted": encrypted,
                                                              "url": "", "access": "", "key": ""}

    def remote_invitation(self) -> dict:
        return self.road.invitation() if self.road else {"why": "The mailbox is not set up yet.", "link": "", "role": "control", "minutes": 10, "count": 1}

    def remote_invite(self, phone: str, body: dict) -> tuple[int, dict]:
        return self.road.invite_for(phone, body) if self.road else (409, {"ok": False, "error": "no mailbox", "code": "road"})

    def remote_road(self, phone: str = "") -> str:
        return self.road.road(phone) if self.road else ""

    def remote_steam_login(self, encrypted: bool) -> dict:
        busy = self.login == "code"
        return {"enabled": True, "encrypted": encrypted, "login": "running" if busy else "needed", "state": self.login,
                "url": "https://s.team/q/1/1234567890" if busy and encrypted else "",  # leads nowhere
                "device": "Steam Idle Automation (FAKE-PC)", "seconds_left": 300 if busy else 0, "screen": True, "text": ""}

    def remote_friends(self, ask: dict) -> dict:
        return remote_friends.answer(self.friends, ask)

    def remote_friend_ach(self, ask: dict) -> dict:
        return remote_friend_ach.answer(self.friend_ach, ask)

    def _night(self) -> game_night.Desk:
        """v3.6.7: the same friends, and a made-up shop that knows how the games are played together and what they cost."""
        game_night.valid_id = FakeSteam.IDS.__contains__       # no real account has these numbers, and the real check knows it
        self.night_opts = Settings(language="en", steam_id=ME, api_key="made-up", ng_people=list(FakeSteam.IDS)[1:3],
                                   ng_groups=[{"name": "Sofa", "ids": list(FakeSteam.IDS)[1:4]}])
        kinds = ((1, 38), (1, 36), (1, 38, 44), (1, 24, 39), (2,))
        shop = {a: CatalogApp(name=n, kind=0, cats=kinds[i % 5], free=i % 5 == 1, rv_pct=60 + i * 2, rv_count=900) for i, (a, n) in enumerate(GAMES)}

        def load(ids, *_a, **_k):
            time.sleep(0.4)
            return {i: shop[i] for i in ids if i in shop}

        def ask(ids, *_a, **_k):
            time.sleep(0.4)
            return {i: addons.Offer(addons.PAID, 0, "", 999 + i % 7 * 500, 1999 + i % 7 * 500, 25, currency="EUR") for i in ids}
        return game_night.Desk(self.friends, lambda: self.night_opts, load=load, ask=ask)

    def remote_night(self, ask: dict) -> dict:
        return remote_night.answer(self.night, ask, Translator("en"))

    def _night_action(self, action: str, body: dict) -> dict:
        return remote_night.action(self.night, action, body, True, Translator("en"), lambda groups: setattr(self.night_opts, "ng_groups", groups))

    def _owned(self) -> list:
        return [SimpleNamespace(appid=a, name=name, playtime_minutes=90 * i) for i, (a, name) in enumerate(GAMES)]

    def _bought(self) -> list:
        """v3.3.0: made-up purchases; nobody has paid for them."""
        buys = [(3, "Hades", 1999), (120, "Portal 2", 249), (400, "Terraria|Hollow Knight", 1800), (700, "Goat Bundle", 899)]
        return [paid_prices.Buy(str(i), time.time() - days * 86_400, paid_prices.BUY, cents, "EUR", [paid_prices.Item(n) for n in names.split("|")]) for i, (days, names, cents) in enumerate(buys)]

    def remote_paid(self, ask: dict) -> dict:
        return remote_paid.answer(self.paid, ask)

    @staticmethod
    def wished(*_a, **_k) -> list:
        """v3.3.3: a made-up wishlist with made-up prices."""
        end = int(time.time()) + 3 * 86_400
        return [wishlist.WishItem(504230, "Celeste", 1999, 1999, 0, "19,99€", "19,99€"), wishlist.WishItem(646570, "Slay the Spire", 837, 2499, 66, "8,37€", "24,99€", discount_end=end),
                wishlist.WishItem(413150, "Stardew Valley", 1119, 1399, 20, "11,19€", "13,99€", discount_end=end), wishlist.WishItem(1030300, "Hollow Knight: Silksong", 1950, 1950, 0, "19,50€", "19,50€")]

    def _guard(self) -> save_guard_desk.GuardDesk:
        """v3.3.4: a made-up Steam folder with two savegames; the backups are real files in the folder of this fake PC."""
        steam = Path(self.folder.name) / "steam"
        (steam / "steamapps").mkdir(parents=True)
        for appid, text in ((1245620, "Maidenless"), (413150, "Year 3, parsnips")):
            save = steam / "userdata/7" / str(appid) / "remote/save.dat"
            save.parent.mkdir(parents=True)
            save.write_text(text, encoding="utf-8")
        s = Settings(language="en", steam_path=str(steam), steam_id=str(savegames.STEAMID64_BASE + 7), savegame_dir=str(Path(self.folder.name) / "backups"), savegame_ludusavi=False, asv_on=True)
        engine = SimpleNamespace(settings=s, t=Translator("en"), log=self.feed.append, catalog=None, games=[SimpleNamespace(appid=a, name=n) for a, n in GAMES], ludusavi_manifest=lambda: None)
        return save_guard_desk.GuardDesk(engine, lambda: (), log=self.feed.append, post=lambda fn: fn(), changed=lambda: None)

    def _shots(self) -> shot_guard_desk.ShotDesk:
        """v3.3.8: screenshots in the same made-up Steam folder, fourteen of one game and one of another; the copies are real files too."""
        steam = Path(self.folder.name) / "steam"
        for appid, count in ((1245620, 14), (413150, 1)):
            folder = steam / "userdata/7/760/remote" / str(appid) / "screenshots"
            (folder / "thumbnails").mkdir(parents=True)
            for i in range(count):
                name = f"202601{i + 1:02}120000_1.jpg"
                (folder / name).write_bytes(b"large" * 200)
                (folder / "thumbnails" / name).write_bytes(PICTURE)
        s = Settings(language="en", steam_path=str(steam), steam_id=str(savegames.STEAMID64_BASE + 7), ssg_on=False, ssg_free_mb=0, ssg_dir=str(Path(self.folder.name) / "pictures"))
        engine = SimpleNamespace(settings=s, t=Translator("en"), log=self.feed.append, catalog=None, games=[SimpleNamespace(appid=a, name=n) for a, n in GAMES])
        return shot_guard_desk.ShotDesk(engine, lambda: (), log=self.feed.append, post=lambda fn: fn(), changed=lambda: None)

    def _room(self) -> room_desk.RoomDesk:
        """v3.4.0: the same Steam folder on a drive that is nearly full; the games are empty, Steam only says how big they are."""
        steam = Path(self.folder.name) / "steam"
        for (appid, name), (gigas, days) in zip(GAMES, ((62, 900), (48, 1400), (91, 3), (35, 0), (70, 400))):
            (steam / "steamapps/common" / str(appid)).mkdir(parents=True)
            played = int(time.time()) - days * 86400 if days else 0
            (steam / "steamapps" / f"appmanifest_{appid}.acf").write_text(
                f'"AppState"\n{{\n\t"appid"\t"{appid}"\n\t"name"\t"{name}"\n\t"StateFlags"\t"4"\n\t"installdir"\t"{appid}"\n\t"SizeOnDisk"\t"{gigas * room_guard.GIGA}"\n\t"LastPlayed"\t"{played}"\n}}\n', encoding="utf-8")
        s = Settings(language="en", steam_path=str(steam), steam_id=str(savegames.STEAMID64_BASE + 7), room_on=True, room_goal=150, room_real=False)
        engine = SimpleNamespace(settings=s, t=Translator("en"), log=self.feed.append, catalog=None, games=[SimpleNamespace(appid=a, name=n, playtime_minutes=90, recent_minutes=0) for a, n in GAMES], save_guard=self.save_guard)

        class Desk(room_desk.RoomDesk):
            def _work(self, *a):  # noqa: ANN002, ANN202
                real = room_guard.places
                room_guard.places = lambda libraries, *_: real(libraries, lambda _p: (1000 * room_guard.GIGA, 969 * room_guard.GIGA, 31 * room_guard.GIGA), lambda _p: Path("/games"))
                try:
                    return super()._work(*a)
                finally:
                    room_guard.places = real
        return Desk(engine, log=self.feed.append, post=lambda fn: fn(), changed=lambda: None, store=lambda games: setattr(s, "room_never", games))

    def remote_room(self, ask: dict) -> dict:
        return remote_room.answer(self.room, ask)

    def _diary(self) -> diary_desk.DiaryDesk:
        """v3.4.1: a hundred invented evenings; the first game runs right now, and the second was mostly idled."""
        now, sid = int(time.time()), str(savegames.STEAMID64_BASE + 7)
        s = Settings(language="en", steam_id=sid)
        runs = {f"{now - 7200 - n * 80_000}-{GAMES[n * 3 % len(GAMES)][0]}": now - 7200 - n * 80_000 + 1500 + n * 137 % 97 * 90 for n in range(100)}
        play_diary.save(Path(self.folder.name) / play_diary.FILE_NAME, {"accounts": {sid: {"since": now - 101 * 86_400, "runs": runs, "told": {}}}, "names": {str(a): n for a, n in GAMES}}, 0, now)
        engine = SimpleNamespace(settings=s, t=Translator("en"), log=self.feed.append, catalog=None, games=[SimpleNamespace(appid=a, name=n, playtime_minutes=900 + 700 * i) for i, (a, n) in enumerate(GAMES)])
        desk = diary_desk.DiaryDesk(engine, lambda: {GAMES[0][0]}, log=self.feed.append, post=lambda fn: fn(), changed=lambda: None)
        desk._path = lambda: Path(self.folder.name) / play_diary.FILE_NAME      # type: ignore[method-assign]
        desk.tick(time.monotonic())
        return desk

    def remote_diary(self, ask: dict) -> dict:
        return remote_diary.answer(self.diary, ask)

    def _trophies(self) -> trophies_desk.TrophyDesk:
        """v3.4.3: an invented Steam that knows how rare the achievements of these games are."""
        def sheet(i: int, appid: int) -> trophies.Sheet:
            found = tuple(trophies.Trophy(appid, 1, n, f"Achievement {n + 1}", f"Task number {n + 1}", n % 7 == 6, max(0.0, 88.0 - n * (4.1 + i % 5))) for n in range(3 + i * 5 % 17))
            return trophies.Sheet(appid, len(found), len(found) + i % 4 * 3, found)

        sheets = {appid: sheet(i, appid) for i, (appid, _name) in enumerate(GAMES)}
        s = Settings(language="en", steam_id=ME, api_key="A" * 32, trophy_pause=0.5)
        return trophies_desk.TrophyDesk(lambda: s, lambda: Translator("en"), games=lambda: [Game(a, n, 600, achievements_unlocked=sheets[a].unlocked) for a, n in GAMES], ticked=lambda: [GAMES[1][0]], log=self.feed.append, post=lambda fn: fn(),
                                        changed=lambda: None, owner=lambda _s: ME, unlocks=lambda _a: [GAMES[4][0]], fetch=lambda _key, _id, appids, *_a, **_k: {a: sheets[a] for a in appids})

    def remote_trophies(self, ask: dict) -> dict:
        return remote_trophies.answer(self.trophies, ask)

    def _pile(self) -> pile_desk.PileDesk:
        """v3.4.4: the made-up library with made-up playthrough times; the rules are those of the program."""
        now, sid = int(time.time()), str(savegames.STEAMID64_BASE + 7)
        there = Path(self.folder.name)
        days = {shame_pile.today(now - n * 86_400).isoformat(): [6 + n // 9, 3, 4, 2, 0, 9000 + n * 60] for n in range(1, 40)}
        shame_pile.save(there / shame_pile.FILE_NAME, {"accounts": {sid: {**shame_pile.empty(), "days": days}}}, sid)
        games = [Game(a, n, playtime_minutes=0 if i % 4 == 0 else 200 * i, recent_minutes=300 if i in (1, 2) else 0) for i, (a, n) in enumerate(GAMES)]
        engine = SimpleNamespace(settings=Settings(language="en", steam_id=sid), t=Translator("en"), log=self.feed.append, catalog=None, games=games, diary=self.diary)
        desk = pile_desk.PileDesk(engine, log=self.feed.append, post=lambda fn: fn(), changed=lambda: None)
        times = {a: beat_times.BeatTime(main=12.0 if i == 5 else 8.0 + 7 * i, reports=9) for i, (a, _n) in enumerate(GAMES) if i % 5 != 4}
        desk._path = lambda: there / shame_pile.FILE_NAME       # type: ignore[method-assign]
        desk._work = lambda _o, _s, _a, games, seen: {"facts": shame_pile.facts(games, {}, seen, play_history.History({"idle": {}, "ach": {}}), now),   # type: ignore[method-assign]
                                                      "times": times, "own": {}, "beat_error": "", "loaded": True, "failed": False}
        return desk

    def _gone(self) -> gone_desk.GoneDesk:
        """v3.4.7: an invented shop that has lost a few of these games; the rules are those of the program."""
        now, s = time.time(), Settings(language="en", steam_id=ME, wishlist_country="DE", gone_pause=0.5, gone_sure=0)
        lost = {GAMES[4][0]: gone_games.UNSOLD, GAMES[9][0]: gone_games.PAGE, GAMES[12][0]: gone_games.REGION}
        shop = {appid: gone_games.Offer(lost.get(appid, gone_games.SOLD), 0) for appid, _name in GAMES}
        book = gone_games.Book(now - 30 * 86_400, "DE")
        book.learn({**shop, GAMES[4][0]: gone_games.Offer(gone_games.SOLD, 0)}, now - 30 * 86_400, 0)
        book.learn(shop, now - 5 * 86_400, 0)
        gone_games.save(Path(self.folder.name) / gone_games.FILE, {ME: book})
        return gone_desk.GoneDesk(lambda: s, lambda: Translator("en"), games=lambda: [Game(a, n, 45 * i) for i, (a, n) in enumerate(GAMES)], log=self.feed.append, post=lambda fn: fn(), changed=lambda: None,
                                  owner=lambda _s: ME, fetch=lambda appids, country: {a: shop[a] for a in appids if country == "DE"})

    def remote_gone(self, ask: dict) -> dict:
        return remote_gone.answer(self.gone, ask)

    def _addons(self) -> addon_desk.AddonDesk:
        """v3.4.9: an invented shop with a few DLCs of these games; the rules are those of the program."""
        now, s = time.time(), Settings(language="en", steam_id=ME, wishlist_country="DE", addon_pause=0.5, addon_soon=True)
        paid = lambda name, price, full=0, cut=0: addons.Offer(addons.PAID, 4, name, price, full or price, cut, now + 5 * 86_400 if cut else 0.0, now - 90 * 86_400, "EUR")  # noqa: E731
        lists = {GAMES[0][0]: [9001, 9002, 9003], GAMES[1][0]: [9011, 9012], GAMES[4][0]: [9041, 9042]}
        shop = {9001: paid("Shadow of the Sun", 1999, 3999, 50), 9002: paid("Night Shift", 499), 9003: addons.Offer(addons.FREE, 4, "Welcome Gift"), 9011: paid("Extra Levels", 249, 999, 75), 9012: paid("Hats", 99),
                9041: paid("More Rain", 799), 9042: addons.Offer(addons.SOON, 4, "Even More Rain")}
        book = addons.Book(now - 3 * 86_400, "DE")
        book.learn_lists(lists, {**lists, GAMES[0][0]: [9001, 9002]}, now - 3 * 86_400)
        book.learn_lists([GAMES[0][0]], lists, now - 2 * 86_400)            # the third one is new
        book.learn(shop, now - 2 * 86_400)
        book.know({9002, 9012})
        addons.save(Path(self.folder.name) / addons.FILE, {ME: book})
        return addon_desk.AddonDesk(lambda: s, lambda: Translator("en"), games=lambda: [Game(a, n, 45 * i) for i, (a, n) in enumerate(GAMES)], owned=lambda: {9002, 9012}, log=self.feed.append, post=lambda fn: fn(),
                                    changed=lambda: None, owner=lambda _s: ME, lists=lambda appids, _c: {a: lists[a] for a in appids if a in lists}, offers=lambda appids, _c, _l: {a: shop[a] for a in appids})

    def remote_addons(self, ask: dict) -> dict:
        return remote_addons.answer(self.addons, ask)

    def _players(self) -> players_desk.PlayersDesk:
        """v3.5.2: invented player numbers for these games, with five quiet days before; the rules are those of the program."""
        now, s = time.time(), Settings(language="en", steam_id=ME, players_pause=0.5, players_sure=0)
        numbers: dict = {appid: 40 * 3 ** (i % 7) for i, (appid, _name) in enumerate(GAMES)}
        numbers.update({GAMES[1][0]: 48_211, GAMES[2][0]: 60, GAMES[3][0]: 0, GAMES[4][0]: None, GAMES[5][0]: 1, GAMES[6][0]: 7})
        book, before = players_now.Book(), {GAMES[1][0]: 12_900, GAMES[2][0]: 640}
        for back in range(5, 0, -1):
            for appid, n in numbers.items():
                book.learn(appid, before.get(appid, n), now - back * 86_400, players_now.options_from(s))
        players_now.save(Path(self.folder.name) / players_now.FILE, book)
        return players_desk.PlayersDesk(lambda: s, lambda: Translator("en"), games=lambda: [Game(a, n, 45 * i) for i, (a, n) in enumerate(GAMES)], log=self.feed.append, post=lambda fn: fn(), changed=lambda: None,
                                        ours=lambda: {GAMES[5][0]}, fetch=numbers.get)

    def _jotter(self) -> jotter_desk.JotterDesk:
        """v3.5.5: a few invented notes about these games; the states are those of the pile of shame."""
        now, sid = int(time.time()), str(savegames.STEAMID64_BASE + 7)
        there = Path(self.folder.name) / jotter.FILE_NAME
        notes = {GAMES[1][0]: jotter.Note(now - 7200, GAMES[1][1], "Stopped at the bridge with the two guards.\nNext: find the key in the cellar.", 80, True), GAMES[2][0]: jotter.Note(now - 90_000, GAMES[2][1], "Save before the boss. I mean it."),
                 GAMES[5][0]: jotter.Note(now - 700_000, GAMES[5][1], "Finished. The ending makes no sense, the goats were great.", 95), GAMES[8][0]: jotter.Note(now - 900_000, GAMES[8][1], "", 30)}
        jotter.save(there, {"accounts": {sid: {str(a): jotter._raw(n) for a, n in notes.items()}}}, sid)
        engine = SimpleNamespace(settings=Settings(language="en", steam_id=sid), t=Translator("en"), games=self.pile.engine.games, pile=self.pile)
        desk = jotter_desk.JotterDesk(engine, lambda: (), log=self.feed.append, post=lambda fn: fn(), changed=lambda: None)
        desk._path = lambda: there       # type: ignore[method-assign]
        return desk

    def _shops(self) -> shops_desk.ShopsDesk:
        """v3.5.6: invented launchers with a few of these games; the rules are those of the program."""
        s, found = Settings(language="en", steam_id=ME), other_shops.Found
        looks = {"epic": ("ok", [found("epic", GAMES[1][1], True, 45), found("epic", GAMES[4][1]), found("epic", "Free Every Thursday")]), "heroic": ("missing", []),
                 "galaxy": ("ok", [found("gog", GAMES[2][1] + " Ultimate Edition"), found("gog", "Good Old Goat", True, 1260), found("gog", "Free Every Thursday"), found("gog", "Wishful Thinking")]), "amazon": ("broken", [])}
        return shops_desk.ShopsDesk(lambda: s, lambda: Translator("en"), games=lambda: [Game(a, n, 45 * i) for i, (a, n) in enumerate(GAMES)], log=self.feed.append, post=lambda fn: fn(), changed=lambda: None,
                                    owner=lambda _s: ME, places=other_shops.Places, look=lambda *_a: looks, wishes=lambda _a: kept.Wishes([WishItem(999001, "Wishful Thinking")], time.time()))

    def _companions(self) -> companion_desk.CompanionDesk:
        """v3.5.8: invented programs over these games; nothing is really started or closed."""
        companion_run.launch, companion_run.called, companion_run.born = (lambda _p: 4711), (lambda _n: set()), (lambda pid: (pid, "now"))     # type: ignore[assignment]
        companion_run.there = lambda p: companions.MISSING if p.name == "Chat" else ""       # type: ignore[assignment]
        companion_run.FIND_SECONDS = 0.0
        companion_desk.can_watch = remote_companions.can_watch = lambda: True
        engine = SimpleNamespace(settings=Settings(language="en", steam_id=ME, hidden_games=[]), t=Translator("en"), games=[Game(a, n, 45 * i) for i, (a, n) in enumerate(GAMES)])
        desk = companion_desk.CompanionDesk(engine, lambda: [], log=self.feed.append, post=lambda fn: fn(), changed=lambda: None, thread=lambda work: work())
        there = Path(tempfile.mkdtemp()) / "companions.json"
        desk._path = lambda: there       # type: ignore[method-assign]
        desk.put("", companions.Program(name="Chat", file="discord://", never=(GAMES[1][0],)))
        desk.start_now(desk.put("", companions.Program(name="OBS", file="C:\\Program Files\\obs\\obs64.exe", args="--startreplaybuffer")))
        desk.put("", companions.Program(name="Saves", file="D:\\tools\\backup.bat", games=(GAMES[0][0], GAMES[2][0]), when=companions.STOP, wait=20))
        return desk

    def remote_companions(self) -> dict:
        return remote_companions.answer(self.companions)

    def _mods(self) -> mod_desk.ModDesk:
        """v3.5.9: a made-up Steam folder with a few mods, and what Steam's server says about them; rules and copies are those of the program."""
        steam, day = Path(self.folder.name) / "steam-mods", int(time.time()) - 86_400
        apps = steam / "steamapps"
        rows = ((0, "9100001", "Realistic Paperwork", 200, True), (0, "9100002", "Even Slower Horses", 3, False), (1, "9100003", "HD Loading Bar", 90, False), (1, "9100004", "Goats, but Louder", 400, False), (2, "9100005", "Undo Button (Cursed)", 30, False))
        for game in {r[0] for r in rows}:
            appid, listed = GAMES[game][0], ""
            for _g, item, _title, days, _gone in (r for r in rows if r[0] == game):
                place = apps / "workshop/content" / str(appid) / item
                place.mkdir(parents=True, exist_ok=True)
                (place / "mod.pak").write_bytes(b"m" * (40_000 + 9000 * days))
                listed += f'"{item}" {{ "size" "{40_000 + 9000 * days}" "timeupdated" "{day - days * 86_400}" }}\n'
            (apps / "workshop" / f"appworkshop_{appid}.acf").write_text(f'"AppWorkshop" {{ "appid" "{appid}" "WorkshopItemsInstalled" {{ {listed} }} }}', encoding="utf-8")
            (apps / f"appmanifest_{appid}.acf").write_text(f'"AppState" {{ "appid" "{appid}" "name" "{GAMES[game][1]}" "installdir" "g{appid}" "StateFlags" "4" "LastPlayed" "{day - 50 * 86_400}" }}', encoding="utf-8")
        (steam / "config").mkdir(exist_ok=True)

        def web(_url: str, form: dict) -> dict:
            asked = {v for k, v in form.items() if k.startswith("publishedfileids")}
            return {"response": {"publishedfiledetails": [{"publishedfileid": i, "result": 9} if gone else {"publishedfileid": i, "result": 1, "title": title, "time_updated": day - days * 86_400 + (40 * 86_400 if i == "9100003" else 0), "subscriptions": 100 * days}
                                                          for _g, i, title, days, gone in rows if i in asked]}}

        s = Settings(language="en", steam_id=ME, steam_path=str(steam), mods_dir=str(Path(self.folder.name) / "mod-copies"), mods_free_mb=0)
        return mod_desk.ModDesk(lambda: s, lambda: Translator("en"), lambda: [Game(a, n) for a, n in GAMES], log=self.feed.append, post=lambda fn: fn(), changed=lambda: None, web=web, host="practice")

    def remote_mods(self, ask: dict) -> dict:
        return remote_mods.answer(self.mods, ask)

    def remote_shops(self, ask: dict) -> dict:
        return remote_shops.answer(self.shops, ask)

    def remote_jotter(self, ask: dict) -> dict:
        return remote_jotter.answer(self.jotter, ask)

    def remote_players(self, ask: dict) -> dict:
        return remote_players.answer(self.players, ask)

    def _launch(self) -> launch_desk.LaunchDesk:
        """v3.5.0: a made-up file of Steam with a few launch options; it is read by the program itself, and one change waits because Steam "is running"."""
        text = {GAMES[0][0]: "-novid +fps_max 144", GAMES[2][0]: "-windowed -windowed", GAMES[5][0]: "+connect 192.0.2.7 +password hunter2", GAMES[7][0]: "PROTON_LOG=1 %command%"}
        steam = Path(self.folder.name) / "steam-launch"      # not "Steam": a Mac takes that for the "steam" of the installed games
        (steam / "steamapps").mkdir(parents=True)            # without it the program does not take this for a folder of Steam
        path = launch_options.config_path(steam, 7)
        path.parent.mkdir(parents=True)
        path.write_text(launch_options.edit('"UserLocalConfigStore"\n{\n\t"Software"\n\t{\n\t\t"Valve"\n\t\t{\n\t\t\t"Steam"\n\t\t\t{\n\t\t\t\t"apps"\n\t\t\t\t{\n\t\t\t\t}\n\t\t\t}\n\t\t}\n\t}\n}\n', text), encoding="utf-8")
        engine = SimpleNamespace(settings=Settings(language="en", steam_id=str(savegames.STEAMID64_BASE + 7), steam_path=str(steam)), t=Translator("en"), games=[Game(a, n, 45 * i) for i, (a, n) in enumerate(GAMES)], loading=False)
        desk = launch_desk.LaunchDesk(engine, log=self.feed.append, post=lambda fn: fn(), changed=lambda: None, closed=lambda: False)
        desk.plan({GAMES[3][0]: "-nosplash"})
        return desk

    def remote_launch(self, ask: dict) -> dict:
        return remote_launch.answer(self.launch, ask)

    def _cloud(self) -> cloud_desk.CloudDesk:
        """v3.5.3: two made-up pages of Steam; the program reads them itself and puts the copies into a folder of its own."""
        files = {GAMES[0][0]: [("save01.dat", 900_000), ("save02.dat", 1_400_000), ("options.ini", 700)], GAMES[1][0]: [("slot.sav", 48_000)], GAMES[4][0]: [(f"world/{i}.bin", 60_000) for i in range(12)], GAMES[6][0]: [("profile.json", 2_300)]}
        names = dict(GAMES)

        def size(n: int) -> str:
            return f"{n / 1024 / 1024:.2f} MB" if n >= 1 << 20 else f"{n / 1024:.2f} KB"

        def opened(request, timeout: float = 0.0):
            appid = next((a for a in files if f"appid={a}&" in request.full_url), 0)
            rows = "".join(f'<tr><td></td><td>{n}</td><td>{size(b)}</td><td>12 Jul, 2026 @ 3:45pm</td><td><a href="https://cloud.invalid/{b}">x</a></td></tr>' for n, b in files[appid]) if appid else "".join(
                f'<tr><td>{names[a]}</td><td>{len(f)}</td><td>{size(sum(b for _n, b in f))}</td><td><a href="https://store.steampowered.com/account/remotestorageapp/?appid={a}">x</a></td></tr>' for a, f in files.items())
            return io.BytesIO(f'<div id="main_content"><table>{rows}</table></div>'.encode())

        s = Settings(language="en", steam_id=ME, steam_path=str(Path(self.folder.name) / "no-steam"), cl_dir=str(Path(self.folder.name) / "cloud-copies"), cl_pause=0.5, cl_free_mb=0)
        return cloud_desk.CloudDesk(lambda: s, lambda: Translator("en"), log=self.feed.append, post=lambda fn: fn(), changed=lambda: None, session=lambda _s: SimpleNamespace(open=opened), login=lambda _s: ME, owner=lambda _s: ME,
                                    there=lambda _s: {GAMES[0][0]}, opener=lambda url: io.BytesIO(b"s" * int(url.rpartition("/")[2])))

    def remote_cloud(self, ask: dict) -> dict:
        return remote_cloud.answer(self.cloud, ask)

    def remote_pile(self, ask: dict) -> dict:
        return remote_pile.answer(self.pile, ask)

    def _downloads(self) -> downloads_desk.DownloadsDesk:
        """v3.4.6: made-up files of Steam. Something is idled here, so its downloads wait until the phone lets it make way."""
        now, there = int(time.time()), Path(self.folder.name)
        steam = there / "steam-downloads"                    # not "Steam": a Mac takes that for the "steam" of the installed games
        (steam / "steamapps").mkdir(parents=True)
        (steam / "config").mkdir()
        (steam / "config" / "config.vdf").write_text('"DownloadThrottleKbps" "400000"', encoding="utf-8")
        for (appid, name), flags, need, have in zip(GAMES, (4 | 2 | 8, 2 | 8, 4 | 2 | 512), (6_000_000_000, 31_000_000_000, 900_000_000), (2_400_000_000, 0, 500_000_000)):
            (steam / "steamapps" / f"appmanifest_{appid}.acf").write_text(f'"appid" "{appid}" "name" "{name}" "StateFlags" "{flags}" "BytesToDownload" "{need}" "BytesDownloaded" "{have}"', encoding="utf-8")
        done = [downloads.Done(a, n, now - 3600 - i * 150_000, (i * 37 % 11 + 1) * 4_000_000_000, i % 3 == 0, 200 + i * 60, (i * 37 % 11 + 1) * 4_000_000_000) for i, (a, n) in enumerate(GAMES[3:])]
        downloads.save(there / downloads.FILE_NAME, {}, done, downloads.options_from({}), now)
        engine = SimpleNamespace(settings=Settings(language="en"), t=Translator("en"), log=self.feed.append)
        desk = downloads_desk.DownloadsDesk(engine, log=self.feed.append, post=lambda fn: fn(), changed=lambda: None, ours=lambda: () if desk.way.on else (GAMES[4][0],))
        desk._path = lambda: there / downloads.FILE_NAME        # type: ignore[method-assign]
        desk.tools = SimpleNamespace(steam=lambda: steam)       # type: ignore[assignment]
        return desk

    def remote_downloads(self, ask: dict) -> dict:
        return remote_downloads.answer(self.downloads, ask)

    def remote_shots(self, ask: dict, pictures: bool) -> dict:
        return remote_shots.answer(self.shots, ask, pictures)

    def remote_saves(self, ask: dict) -> dict:
        return remote_saves.answer(self.save_guard, ask)

    def remote_steam_check(self, ask: dict) -> dict:
        return remote_steam_check.answer(self.steam_check, ask, "en")

    def remote_level(self, ask: dict) -> dict:
        return remote_level.answer(self.level, ask)

    def remote_wishes(self, ask: dict) -> dict:
        return remote_wishes.answer(self.wishes, ask)

    def remote_buy(self) -> card_buy.Desk:
        return self.buy

    def remote_action(self, action: str, body: dict) -> dict:
        self.feed.append(f"{time.strftime('%H:%M:%S')}  remote: {action}")
        if action.startswith("friends_"):
            return remote_friends.action(self.friends, action, body, True, lambda key, /, **_: key)
        if action == "paid_look":
            return {"ok": self.paid.start()}
        if action.startswith("wish_"):
            return self.wishes.action(action, body)
        if action.startswith("check_"):
            return self.steam_check.action(action, body)
        if action.startswith("level_"):
            return self.level.action(action, body)
        if action.startswith("room_"):
            return self.room.action(action, body)
        if action.startswith("trophy_"):
            return self.trophies.action(action)
        if action.startswith("diary_"):
            return self.diary.action(action)
        if action.startswith("gone_"):
            return self.gone.action(action)
        if action.startswith("addon_"):
            return self.addons.action(action)
        if action.startswith("comp_"):
            return self.companions.action(action, body)
        if action.startswith("mods_"):
            return self.mods.action(action, body)
        if action.startswith("shops_"):
            return self.shops.action(action)
        if action.startswith("jot_"):
            return self.jotter.action(action, body)
        if action.startswith("players_"):
            return self.players.action(action)
        if action.startswith("launch_"):
            return self.launch.action(action)
        if action.startswith("cloud_"):
            return self.cloud.action(action, body)
        if action.startswith("pile_"):
            return self.pile.action(action, body)
        if action.startswith("down_"):
            return self.downloads.action(action, body)
        if action.startswith("shots_"):
            return self.shots.action(action)
        if action.startswith("saves_"):
            return self.save_guard.action(action, body)
        if action.startswith("night_"):
            return self._night_action(action, body)
        if action.startswith("friend_ach_"):
            return remote_friends.action(self.friend_ach, action, body, True, lambda key, /, **_: key, "friend_ach_")
        if action == "achievements_start" and body.get("confirm") is not True:
            return {"ok": False, "error": "confirm required"}
        if action in ("boom_arm", "boom_start") and self.boom_phone == "no":
            return {"ok": False, "error": "Phew, lucky you!", "denied": "boom_phone"}
        if action == "boom_arm":
            return {"ok": True, "token": self.gate.arm(), "seconds": 120, "open": 600, **{
                k: v for k, v in self._boom().items() if k in ("count", "need_mb", "ram_free_mb", "ram_total_mb", "what", "real")}}
        if action == "boom_start":
            no = self.gate.use(body.get("token"))
            if no:
                return {"ok": False, "error": f"boom: {no}"}
            self.boom = time.time()
        elif action == "boom_cancel":
            self.gate.cancel(body.get("token") or "")
            self.boom_phone = "no" if self.boom_phone == "once" else self.boom_phone
        elif action == "boom_stop":
            self.boom = 0.0
        elif action in ("sale_hold", "sale_go_on"):
            self.sale["held"] = action == "sale_hold"
        elif action == "sale_pace":
            if not 2 <= float(body.get("seconds") or 0) <= 3600:
                return {"ok": False, "error": "seconds: 2 to 3600"}
            self.sale["pause"] = float(body["seconds"])
        elif action == "sale_stop":
            pass                                                  # the tests beside this one still need it
        elif action in ("ladder_ask", "ladder_load"):
            self.asked = time.time()
        elif action in ("inv_show", "inv_hide"):
            self.shown = action == "inv_show"
        elif action == "perfect_look":
            pass
        elif action == "perfect_again":
            if not body.get("confirm"):
                return {"ok": False, "error": "confirm required"}
            self.freed |= {body["appid"]} if body.get("appid") else {g["appid"] for g in self._perfect()["games"] if not g["back"]}
        elif action == "perfect_mute":
            (self.hushed.add if body.get("value", True) else self.hushed.discard)(body.get("appid"))
        elif action == "boom_seen":
            self.crashed = False
        elif action in ("playtime_start", "playtime_stop"):
            self.playtime, self.picked = action.endswith("start"), {}
        elif action == "stop_all":
            self.playtime = self.ach = self.free = False
            self.boom, self.picked = 0.0, {}
        elif action == "game_toggle":
            row = next((r for r in self.rows() if r["appid"] == body.get("appid")), None)
            if row is None:
                return {"ok": False, "error": "unknown game"}
            runs = row["state"] == "running"
            if body.get("want") == ("start" if runs else "stop"):
                return {"ok": True, "message": "", "already": True}
            self.picked[row["appid"]] = not runs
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
        elif action == "tripwire_auto":
            self.repairs = body.get("value") is True
        elif action in ("tripwire_fix", "tripwire_ignore"):
            these = {body["appid"]} if body.get("appid") else set(self.silent)
            self.mended |= these if action == "tripwire_fix" else set()
            self.silent -= these
        elif action == "set_playtime_slots":
            self.slots = max(1, min(32, int(body.get("value", 4))))
        elif action == "notify_when":
            self.nb.update(self.when.wish(body))
        elif action == "notify_test":
            srv = self.server
            if body.get("value"):  # tests: the news comes a little later, while the phone is waiting
                threading.Timer(float(body["value"]), lambda: srv.feed.emit("notice", text="Test", test=True)).start()
            else:
                srv.feed.emit("notice", text="Test", test=True)
        elif action == "test_admin":  # tests: this phone becomes an admin
            self.server.phones.set_role(body.get("value"), "admin")
        elif action == "test_invite":  # tests: the link that the QR code for pairing on the road would show
            return {"ok": True, "message": self.road.invite()}
        elif action not in ("library_reload", "push_test", "tripwire_check"):
            return {"ok": False, "error": f"unknown action: {action}"}
        return {"ok": True, "message": f"OK: {action}"}


class FakeChat:
    """v2.5.8: the REAL messenger of the PC, with somebody at the keyboard who repeats everything. Made-up phones say hello."""

    def __init__(self, bridge: FakeBridge, options, phones, made_up: list[str]) -> None:
        import os
        import queue
        from steam_idle.chat_client import Client
        from steam_idle.chat_desk import ChatDesk
        folder, key = Path(tempfile.mkdtemp(prefix="sia_fake_chat_")), os.urandom(32)
        self.jobs: queue.Queue = queue.Queue()
        self.friends, self.greeted = {ident: Client() for ident in made_up}, set()
        self.desk = ChatDesk(lambda: options, lambda: lambda key, /, **_: key, rows=phones.rows, feed=lambda: bridge.server.feed,
                             folder=lambda: folder, post=self.jobs.put, key=lambda: key)
        bridge.remote_chat, bridge.remote_chat_on = self.desk.answer, self.desk.on
        phones.on_out.append(self.desk.signed_out)
        threading.Thread(target=self.run, daemon=True).start()

    def run(self) -> None:
        import queue
        while True:
            try:
                self.jobs.get(timeout=1)()
                self.repeat()
                self.greet()
            except queue.Empty:
                self.desk.tick()
            except Exception as exc:  # noqa: BLE001 - a pretend PC talks on
                print("chat:", type(exc).__name__, exc, flush=True)

    def repeat(self) -> None:
        with self.desk.lock:
            new = [(chat, m) for chat, c in self.desk.client.chats.items() for m in c["msgs"] if not m["open"] and m["f"] != "pc"]
            for chat, m in new:
                self.desk.client.uncover(chat, m["i"]) if m["sec"] else self.desk.client.read(chat)
                self.desk.client.write(chat, m["x"], secret=m["sec"], burn=m["burn"])
        if new:
            self.desk.wake()

    def greet(self) -> None:
        """Only with made-up phones: something to look at."""
        office = self.desk.office
        for who, friend in self.friends.items():
            friend.sync(office.of(who))
        for who in [w for w in self.desk.client.people if w not in self.friends and w not in self.greeted] if self.friends else []:
            if any(who not in f.people for f in self.friends.values()):
                continue
            self.greeted.add(who)
            tablet, sofa = self.friends.values()
            room = tablet.make_group("War Room", [who, "pc", *list(self.friends)[1:]])
            tablet.sync(office.of(list(self.friends)[0]))
            tablet.write(room, "Gentlemen, you can't fight in here! This is the War Room!")
            tablet.sync(office.of(list(self.friends)[0]))
            sofa.write(who, "I am still between the cushions. Send snacks.")
            sofa.sync(office.of(list(self.friends)[1]))
            for text, secret, burn in (("32 games are running. The electricity meter says hello.", False, 0), ("00000000", True, 60)):
                self.desk.client.write(who, text, secret=secret, burn=burn)
            self.desk.wake()


def main() -> None:
    socket.gethostname = lambda: "GAMING-PC"  # pictures should not show the name of the build machine
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--token", default="TESTTEST")
    ap.add_argument("--tls", action="store_true", help="HTTPS with a fresh self-made certificate")
    ap.add_argument("--secret", default="test-pair-secret", help="pairing secret for certificate renewals")
    ap.add_argument("--signed-in", action="store_true", help="the PC is signed in to Steam")
    ap.add_argument("--tripwire", choices=("ok", "bad"), default="ok", help="does Steam count the games?")
    ap.add_argument("--outage", choices=("none", "now", "good", "partly"), default="none", help="the PC was offline, and how that ended")
    ap.add_argument("--boom", choices=("yes", "no", "once"), default="yes", help="may a phone start the self-destruct mode? once = no after the first cancel")
    ap.add_argument("--admin", action="store_true", help="every new phone is an admin, and there are made-up phones to manage")
    ap.add_argument("--relay", default="", help="address of a letter box (tests/fake_relay.py) for the way on the road")
    ap.add_argument("--relay-access", default="", help="the PC's key to that letter box")
    a = ap.parse_args()
    bridge = FakeBridge()
    bridge.signed_in, bridge.outage, bridge.boom_phone = a.signed_in, a.outage, a.boom
    if a.tripwire == "bad":
        bridge.silent, bridge.repairs = {1492610, 1455840}, False
    set_data_dir(Path(bridge.folder.name))                         # the news are kept there, never in a real folder
    bridge.news = bridge._news_desk()
    wishlist.fetch_wishlist, wishlist.fetch_prices = bridge.wished, lambda *_a, **_k: {i.appid: i for i in bridge.wished()}
    from steam_idle import chat_options
    from steam_idle import phones as phones_module
    from steam_idle.phones import Phones
    phones_module.JOIN_PER_MINUTE = phones_module.MAX_PHONES = 1000    # tests and pictures pair side by side, and more often than a home does
    options = SimpleNamespace(remote_phones="", remote_relay=True, remote_relay_url=a.relay, remote_relay_access=a.relay_access,
                              remote_relay_key="E" * 43, remote_relay_actions=True, remote_relay_login=True, remote_relay_log=False,
                              remote_control_settings=True, remote_shot_pics="admin",
                              **chat_options.options_from({}))
    made_up = []
    # a new shared code stays the old one here, so that one test cannot lock the others out
    phones = Phones(lambda: options, lambda **values: vars(options).update(values))
    if a.admin:
        for n, (name, model, system, role) in enumerate((("Kitchen tablet", "Pixel Tablet", "Android 16", "read"),
                                                         ("Phone in the sofa", "Pixel 7 Pro", "Android 13", "control"))):
            row = phones.join({"secret": "ab"[n] * 42 + "A", "name": name, "model": model, "os": system, "app": VERSION}, phones.shared())
            phones.set_role(row["id"], role)
            phones.touch(row["id"], ("home", "cloudflare")[n])
            made_up.append(row["id"])
        phones.on_new.append(lambda row: phones.set_role(row["id"], "admin"))
    srv = bridge.server = RemoteServer(bridge, version=VERSION, phones=phones)
    cert = None
    if a.tls:
        FakeChat(bridge, options, phones, made_up)
        import tempfile
        from steam_idle.remote_tls import CertStore
        cert = CertStore(Path(tempfile.mkdtemp(prefix="sia_fake_pc_"))).create()
    srv.start(a.port, a.token, tls=cert, pair_secret=a.secret)
    print(f"fake PC on port {srv.port}, code {a.token}" + (f", fingerprint {cert.fingerprint}" if cert else ""),
          flush=True)
    if a.relay:
        from steam_idle.remote_relay import Relay
        bridge.road = Relay(lambda: options, lambda: lambda key, **_: key, lambda: srv, print)
        bridge.road.tick()
    try:
        while True:
            time.sleep(1)
            phones.tick()
            if bridge.road:
                bridge.road.tick()
    except KeyboardInterrupt:
        srv.stop()


if __name__ == "__main__":
    main()
