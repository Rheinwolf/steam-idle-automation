"""v5.2.3: outages stay as a history, their message can be marked as read, and PC and phone show their addresses."""
from __future__ import annotations

import ctypes
import io
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tests")]

from steam_idle import (cache_manager as cm, cache_store, config as cfg, net_desk as nd, net_history as nh, net_watch as nw,  # noqa: E402
                        own_addresses as own, remote_relay, remote_server as rs, safe_store)
from steam_idle.i18n import Translator  # noqa: E402
import test_net_watch as base  # noqa: E402
from test_remote_server import FakeBridge, call, free_port  # noqa: E402

A = own.Address


def book(folder, **more) -> nh.NetHistory:
    more = {"local": lambda: [], "public": lambda: None, **more}
    return nh.NetHistory(more.pop("options", dict), lambda: Path(folder), **more)


class AddressTests(unittest.TestCase):
    def test_kinds(self) -> None:
        for args, kind in {
            ("Ethernet", "Realtek PCIe GbE Family Controller", 6, "192.168.178.20"): own.LAN,
            ("WLAN", "Intel(R) Wi-Fi 6 AX200 160MHz", 71, "192.168.178.21"): own.WIFI,
            ("ProtonVPN", "ProtonVPN Tunnel", 53, "10.2.0.2"): own.VPN,
            ("ProtonVPN TUN", "TAP-Windows Adapter V9", 6, "10.96.0.3"): own.VPN,
            ("Tailscale", "Tailscale Tunnel", 53, "100.101.102.103"): own.TAILSCALE,
            ("vEthernet (WSL)", "Hyper-V Virtual Ethernet Adapter", 6, "172.20.0.1"): own.VIRTUAL,
            ("Mobilfunk", "Quectel LTE", 243, "100.70.1.2"): own.MOBILE,
            ("eth0", "", 0, "10.0.0.2"): own.LAN, ("wlp3s0", "", 0, "10.0.0.2"): own.WIFI, ("tun0", "", 0, "10.8.0.2"): own.VPN,
            ("utun4", "", 0, "10.2.0.2"): own.VPN, ("en0", "", 0, "192.168.1.4"): own.HOME, ("docker0", "", 0, "172.17.0.1"): own.VIRTUAL,
            ("foo", "", 0, "10.0.0.9"): own.OTHER,
        }.items():
            self.assertEqual(own.kind_of(*args), kind, args)

    def test_one_address_for_each_adapter(self) -> None:
        got = own.tidy([A("fe80::1", own.LAN, "e"), A("2003::5", own.LAN, "e"), A("192.168.1.2", own.LAN, "e"), A("169.254.3.4", own.OTHER, "x"),
                        A("192.0.0.4", own.MOBILE, "m"), A("2a01::1", own.MOBILE, "m"), A("2a01::2", own.MOBILE, "m"),
                        A("172.20.0.1", own.VIRTUAL, "v"), A("10.2.0.2", own.VPN, "p"), A("127.0.0.1", own.OTHER, "l"), A("x", own.OTHER, "l")])
        self.assertEqual([a.ip for a in got], ["192.168.1.2", "2a01::1", "10.2.0.2"])
        self.assertEqual([a.ip for a in own.tidy([A("172.20.0.1", own.VIRTUAL, "v")])], ["172.20.0.1"])
        self.assertEqual([a.ip for a in own.tidy([A("192.0.0.4", own.MOBILE, "m")])], ["192.0.0.4"])

    def test_this_computer(self) -> None:
        """The real question to the system, on every system the tests run on."""
        for a in own.addresses():
            self.assertTrue(own.useful(a.ip) and a.kind in own.KINDS and a.net, a)
        reader = own._windows if sys.platform == "win32" else own._unix
        reader()                                            # does not raise
        self.assertEqual(own._ip(None), "")
        if ctypes.sizeof(ctypes.c_void_p) == 8:             # as in iptypes.h
            self.assertEqual((own._Adapter.unicast.offset, own._Adapter.friendly.offset, own._Adapter.if_type.offset), (24, 72, 100))
            self.assertEqual((own._Unicast.next.offset, own._Unicast.address.offset), (8, 16))
        with mock.patch.object(own, "_windows", side_effect=OSError(5)), mock.patch.object(own, "_unix", side_effect=OSError(5)):
            self.assertEqual(own.addresses(), [])

    def test_public(self) -> None:
        text = "fl=1\nh=www.cloudflare.com\nip=185.159.157.4\nts=1\nloc=CH\ntls=TLSv1.3\n"
        asked = []

        def opener(request, timeout):
            asked.append((request.full_url, dict(request.header_items())))
            return io.BytesIO(text.encode())
        self.assertEqual(own.public_address(opener=opener), {"ip": "185.159.157.4", "country": "CH"})
        self.assertEqual((asked[0][0], len(asked[0][1])), (own.TRACE_URL, 2))
        self.assertEqual(own.read_trace("ip=2a01::7\nloc=T1"), {"ip": "2a01::7", "country": ""})
        for bad in ("", "<html>", "ip=\nloc=DE", "ip=127.0.0.1"):
            self.assertIsNone(own.read_trace(bad), bad)
        self.assertIsNone(own.public_address(opener=mock.Mock(side_effect=TimeoutError)))


class HistoryTests(base.Folder):
    def setUp(self) -> None:
        super().setUp()
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)
        self.folder, self.now, self.options = tmp.name, 1_800_000_000.0, {}
        self.book = book(self.folder, options=lambda: self.options, clock=lambda: self.now)

    def test_options(self) -> None:
        self.assertEqual(nh.options_from({}), {"net_keep": True, "net_keep_short": True, "net_keep_days": 365, "net_public_ip": True})
        self.assertEqual(nh.options_from({}), nh.options_from(cfg.Settings()))
        self.assertEqual(nh.options_from({"net_keep_days": "x", "net_keep": 0})["net_keep_days"], 365)
        self.assertEqual(nh.options_from({"net_keep_days": -4})["net_keep_days"], 0)
        self.assertIn(nh.DOC, cm.CACHES)
        self.assertEqual(cm.ACTION[nh.DOC], cm.ACTION_NONE)

    def test_written_judged_and_cleared(self) -> None:
        self.assertEqual(self.book.history(), {"keep": True, "total": 0, "seconds": 0, "longest": 0, "outages": []})
        self.book.add(self.now - 900, self.now - 600, seconds=300, games=4)
        self.book.add(self.now - 90, self.now - 60, seconds=30, short=True)
        self.book.judged([int(self.now - 900)], "partly", 12)
        self.book.judged([5], "good")
        got = book(self.folder).history(limit=1)
        self.assertEqual((got["total"], got["seconds"], got["longest"], len(got["outages"])), (2, 330, 300, 1))
        got = self.book.history(since=0)["outages"]
        self.assertEqual(got[1], {"start": int(self.now - 900), "end": int(self.now - 600), "seconds": 300, "games": 4, "verdict": "partly", "missing": 12})
        self.options = {"net_keep_short": False}
        self.assertFalse(self.book.add(1, 2, seconds=1, short=True))
        self.options = {"net_keep": False}
        self.assertFalse(self.book.add(1, 2, seconds=1))
        self.assertFalse(self.book.history()["keep"])
        self.options = {"net_keep_days": 1}
        self.now += 2 * 86400
        self.book.add(self.now - 5, self.now, seconds=5)
        self.assertEqual(self.book.history()["total"], 1)       # the old ones went
        self.book.clear()
        self.assertEqual(self.book.history()["total"], 0)

    def test_rubbish_in_the_document(self) -> None:
        cache_store.save(Path(self.folder) / "net_history.json", {"version": 1, "outages": {"x": {"end": 3}, "5": 7, "9": {"end": 12, "seconds": "y", "verdict": "z"}},
                                                                  "phones": {"a": 3, "b": {"addresses": [{"ip": "x"}], "public": 4}}})
        self.assertEqual(self.book.history()["outages"], [{"start": 9, "end": 12, "seconds": 0, "games": 0, "verdict": "", "missing": 0}])
        self.assertEqual(self.book.phones([{"id": "a", "name": "A"}, {"id": "b", "name": "B"}])[0]["addresses"], [])

    def test_the_public_address_is_asked_for_only_when_needed(self) -> None:
        asked, net, answer = [], [A("192.168.1.2", own.LAN, "e")], [{"ip": "84.1.2.3", "country": "DE"}]
        b = book(self.folder, options=lambda: self.options, clock=lambda: self.now, local=lambda: list(net),
                 public=lambda: asked.append(1) or answer[0])
        self.assertEqual(asked, [])
        pc = b.pc()
        self.assertEqual((pc["public"]["ip"], pc["addresses"], pc["public_on"]), ("84.1.2.3", [{"ip": "192.168.1.2", "kind": "lan", "net": "e"}], True))
        b.pc()
        self.assertEqual(len(asked), 1)
        self.now += nh.PUBLIC_SECONDS + 1
        b.pc()
        self.assertEqual(len(asked), 2)
        net.append(A("10.2.0.2", own.VPN, "ProtonVPN"))         # the VPN is on: the old answer is wrong
        answer[0] = None
        self.assertIsNone(b.pc()["public"])
        answer[0] = {"ip": "185.1.2.3", "country": "CH"}
        self.assertEqual(b.pc()["public"]["country"], "CH")
        self.options = {"net_public_ip": False}
        count = len(asked)
        self.assertEqual((b.pc(fresh=True)["public"], len(asked)), (None, count))

    def test_phones(self) -> None:
        rows = [{"id": "p1", "name": "iPhone", "way": "cloudflare"}, {"id": "p2", "name": "Pixel", "way": "home"}]
        said = {"do": "addresses", "public": "185.1.2.3", "country": "ch",
                "addresses": [{"ip": "10.2.0.2", "kind": "vpn"}, {"ip": "2a01::4", "kind": "?"}, {"ip": "nope"}, 5, {"ip": "127.0.0.1", "kind": "wifi"}]}
        self.assertTrue(self.book.post("p1", said)["ok"])
        self.assertTrue(self.book.post("", said)["ok"])         # a browser: nobody knows whose address that is
        got = self.book.phones(rows)
        self.assertEqual(got, [{"id": "p1", "name": "iPhone", "way": "cloudflare", "public": "185.1.2.3", "country": "CH", "at": int(self.now),
                                "addresses": [{"ip": "10.2.0.2", "kind": "vpn"}, {"ip": "2a01::4", "kind": "other"}]}])
        self.book.add(5, self.now, seconds=5)
        self.book.clear()
        self.assertEqual(len(self.book.phones(rows)), 1)
        self.book.post("p1", {"do": "addresses", "addresses": []})
        self.assertEqual(self.book.phones(rows), [])
        self.book.post("p2", said)
        self.book.forget_phones(["p2"])
        self.assertEqual(self.book.phones(rows), [])
        self.assertFalse(self.book.post("p1", {"do": "x"})["ok"])


class ReadTests(base.DeskTests):
    """The outages of DeskTests again, now with a history behind them."""

    def desk(self, **settings) -> nd.NetDesk:
        desk = super().desk(**settings)
        self.book = book(cfg.DATA_DIR / "cache", clock=lambda: self.wall, options=lambda: self.s, open_ones=desk.open_parts)
        self.addCleanup(cache_store.close_all)
        desk.history = self.book
        return desk

    def test_marked_as_read(self) -> None:
        desk = self.desk()
        self.minutes(desk, 100)
        self.outage(desk, 12)
        self.assertEqual(desk.status()["state"], "checking")
        self.assertFalse(desk.mark_read())                      # not finished: nothing to read
        self.assertEqual(self.book.history()["outages"][0]["verdict"], "checking")
        self.minutes(desk, 118)
        report = desk.status()["report"]
        self.assertTrue(desk.unread)
        self.assertFalse(desk.mark_read(report["id"] + 1))      # that was another one
        self.assertTrue(desk.mark_read(report["id"]))
        self.assertEqual((desk.status()["report"], desk.unread, len(desk.lines())), (None, False, 1))
        self.assertEqual(self.book.history()["outages"][0]["verdict"], "good")
        again = self.desk(api_key="")
        self.minutes(again, 1)
        self.assertIsNone(again.status()["report"])             # still read after a restart
        self.outage(again, 12)
        self.minutes(again, 5)
        self.assertEqual(self.book.history()["outages"][0]["verdict"], "unsure")
        self.assertIsNotNone(again.status()["report"])          # the next one is new
        self.assertEqual(self.book.history()["total"], 2)

    def test_every_outage_has_its_own_line(self) -> None:
        self.pending = {10: 20, 20: 20}
        desk = self.desk(net_min_minutes=5)
        self.minutes(desk, 100)
        self.outage(desk, 10)
        self.outage(desk, 3)
        self.minutes(desk, 118)
        rows = self.book.history()["outages"]
        self.assertEqual([r["verdict"] for r in rows], ["good", "good"])
        self.assertAlmostEqual(rows[0]["seconds"], 180, delta=75)
        self.assertAlmostEqual(rows[1]["seconds"], 600, delta=75)
        self.outage(desk, 2)                                    # too short for a message, but written down
        self.assertEqual((desk.report, self.book.history()["total"], self.book.history()["outages"][0]["verdict"]), (None, 3, ""))

    def test_the_last_one_from_before_the_update(self) -> None:
        report = nw.Report(id=500, start=500, end=1400, seconds=900, state=nw.DONE, verdict="good")
        old = {k: v for k, v in report.data().items() if k not in ("seen", "parts")}
        safe_store.atomic_write_json(cfg.DATA_DIR / nd.STATE_FILE, {"report": old})
        self.wall = 100_000.0
        for _start in range(2):
            desk = self.desk()
            self.minutes(desk, 1)
            self.assertEqual([(r["start"], r["seconds"], r["verdict"]) for r in self.book.history()["outages"]], [(500, 900, "good")])
        self.assertTrue(desk.unread)


class EndpointTests(base.Folder):
    def test_over_http(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)
        read, bridge = [], FakeBridge()
        log = book(tmp.name, read=read.append, local=lambda: [A("192.168.1.2", own.LAN, "e")], public=lambda: {"ip": "84.1.2.3", "country": "DE"})
        log.add(100, time.time(), seconds=60, games=2)
        server, port = rs.RemoteServer(bridge, version="5.2.3"), free_port()
        server.start(port, "ABCD2345", host="127.0.0.1")
        self.addCleanup(server.stop)

        def ask(method, query="", body=None, token="ABCD2345"):
            return call(port, method, "/api/v1/net" + query, token=token, body=body)
        self.assertIn("net", call(port, "GET", "/api/v1/ping")[1]["capabilities"])
        self.assertEqual(ask("GET")[0], 404)                    # a program without all this
        bridge.remote_net = lambda: log
        self.assertEqual(ask("GET", token=None)[0], 401)
        status, got = ask("GET", "?limit=5")
        self.assertEqual((status, got["pc"]["public"]["ip"], got["pc"]["addresses"][0]["kind"]), (200, "84.1.2.3", "lan"))
        self.assertEqual((got["history"]["total"], got["history"]["outages"][0]["seconds"]), (1, 60))
        self.assertEqual((ask("POST", body={"do": "read", "id": 100})[0], read), (200, [100]))
        self.assertEqual(ask("POST", body={"do": "addresses", "addresses": []})[0], 200)
        self.assertEqual(ask("POST", body={})[0], 400)
        self.assertEqual(ask("POST", body={"x": "y" * 5000})[0], 413)

    def test_rights(self) -> None:
        o = {"remote_relay_actions": False, "remote_relay_login": True, "remote_relay_log": True}
        self.assertEqual(remote_relay.refused(o, "POST", remote_relay.API + "net", {"do": "read"}), "")
        self.assertIn("net", rs.READ_POSTS)
        log = object()
        bridge = rs.UiThreadBridge(SimpleNamespace(remote_net=lambda: log), lambda fn: self.fail("not the window's thread"))
        self.assertIs(bridge.remote_net(), log)


@unittest.skipUnless(base.HAVE_QT and base.HAVE_SCREEN, "needs PySide6 and a screen")
class WindowTests(base.Folder):
    def test_history_and_addresses_in_the_settings(self) -> None:
        from PySide6.QtCore import QObject, Signal
        from PySide6.QtWidgets import QApplication, QWidget
        from qfluentwidgets import TransparentPushButton
        from steam_idle.qt_ui import part_net
        app = QApplication.instance() or QApplication([])
        self.addCleanup(cache_store.close_all)
        log = book(cfg.DATA_DIR / "cache")

        class Live(QObject):
            net = Signal(object)
        win, live, page = QWidget(), Live(), mock.Mock()
        self.addCleanup(app.processEvents)
        rows = [{"id": "p1", "name": "<b>iPhone</b>", "way": "cloudflare"}]
        live.engine = SimpleNamespace(net_history=log, phones=SimpleNamespace(rows=lambda: rows))
        win.live, win.settings, win.t = live, cfg.Settings(), Translator("de")
        page.win, page.t = win, win.t
        part = part_net.NetHistoryPart(page)
        part.sync()
        self.assertIn("Noch kein Ausfall", part.sums.text())
        for day in range(12):
            log.add(1_800_000_000 + day * 86400, 1_800_000_600 + day * 86400, seconds=600)
        log.judged([1_800_000_000 + 11 * 86400], "good")
        live.net.emit(False)
        lines = part.list.text().splitlines()
        self.assertEqual(len(lines), part_net.FEW)
        self.assertRegex(lines[0], r"10 .*alles angekommen$")
        part._more()
        self.assertEqual(len(part.list.text().splitlines()), 12)
        with mock.patch.object(part_net, "ask", lambda *_a: True):
            part._clear()
        self.assertEqual(log.history()["total"], 0)

        log.post("p1", {"do": "addresses", "addresses": [{"ip": "10.2.0.2", "kind": "vpn"}], "public": "185.1.2.3", "country": "CH"})
        part = part_net.NetAddresses(page)
        pc = {"name": "PC", "addresses": [{"ip": "192.168.1.2", "kind": "lan", "net": "Ethernet"}], "public_on": True, "public": None}
        part._got((pc, log.phones(rows)))
        self.assertEqual([b.text() for b in part.place.findChildren(TransparentPushButton)], ["192.168.1.2", "10.2.0.2", "185.1.2.3"])
        with mock.patch.object(part_net, "tell") as tell:
            part._copy("10.2.0.2")
        self.assertEqual((app.clipboard().text(), tell.call_args.args[1]), ("10.2.0.2", "Adresse kopiert"))
        self.assertEqual(part_net.country_name(win.t, "DE"), "Deutschland")
        self.assertEqual(part_net.country_name(win.t, ""), "")


if __name__ == "__main__":
    unittest.main()
