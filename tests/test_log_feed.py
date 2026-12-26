"""v4.8.6: the log in numbered pieces for the phone, and the end of the run before."""
import json
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import remote_server as rs  # noqa: E402
from steam_idle.debug_log import LOG_OFF, DebugLogger  # noqa: E402
from steam_idle.log_feed import LogFeed, LogFile, PhoneLog, old_lines, short_line  # noqa: E402

sys.path.insert(0, str(ROOT / "tests"))
from test_remote_server import FakeBridge, call, free_port  # noqa: E402


class LogFeedTests(unittest.TestCase):
    def test_pieces_fit_together_and_only_news_follow(self):
        feed = LogFeed(keep=100)
        for i in range(250):
            feed.append(f"l{i}")
        head = feed.page(1)
        self.assertEqual((head["start"], head["end"], head["lines"]), (150, 250, ["l249"]))
        got, at = [], 190
        while at < head["end"]:
            piece = feed.page(25, at)
            got += piece["lines"][::-1]
            at = piece["to"]
        self.assertEqual(got, [f"l{i}" for i in range(190, 250)])
        self.assertEqual(feed.page(50, 250)["lines"], [])
        feed.append("new")
        self.assertEqual(feed.page(50, 250)["lines"], ["new"])
        self.assertEqual(feed.page(3, 0)["from"], 151)          # older lines are gone
        self.assertEqual(feed.page(3, 9999)["from"], 251)       # a phone that knows the run before
        self.assertEqual(feed.newest(2), ["new", "l249"])
        self.assertNotEqual(feed.run, LogFeed().run)

    def test_the_end_of_the_run_before(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "steam_idle.log"
            self.assertEqual(old_lines(path), [])
            path.write_text("2026-12-23 23:59:58.100 [INFO ] [server] Half-Life: started\n"
                            "2026-12-24 00:00:01.000 [DEBUG] [server] noise\n"
                            "2026-12-24 00:00:02.000 [WARN ] [server] Steam is gone\n"
                            "2026-12-24 00:00:03.000 [INFO ] [pictures] other part\n", encoding="utf-8")
            self.assertEqual(old_lines(path), ["──── 2026-12-23 ────", "23:59:58  Half-Life: started",
                                               "──── 2026-12-24 ────", "00:00:02  Steam is gone"])
            self.assertEqual(old_lines(path, 1), ["──── 2026-12-24 ────", "00:00:02  Steam is gone"])

    def test_the_server_sends_pages_and_the_old_answer(self):
        bridge = FakeBridge()
        feed = LogFeed()
        for i in range(30):
            feed.append(f"l{i}")
        bridge.remote_log_page = feed.page
        server = rs.RemoteServer(bridge, version="1")
        port = free_port()
        server.start(port, "ABCD2345", host="127.0.0.1")
        self.addCleanup(server.stop)
        status, page = call(port, "GET", "/api/v1/log?page=1&n=10&after=25", token="ABCD2345")
        self.assertEqual((status, page["lines"], page["to"]), (200, ["l29", "l28", "l27", "l26", "l25"], 30))
        self.assertEqual(call(port, "GET", "/api/v1/log?page=1&n=1", token="ABCD2345")[1]["from"], 29)
        self.assertEqual(set(call(port, "GET", "/api/v1/log?n=5", token="ABCD2345")[1]), {"lines"})

    def test_the_answer_comes_with_the_next_line(self):
        bridge, feed = FakeBridge(), LogFeed()
        phone = PhoneLog(feed, DebugLogger())
        bridge.remote_log_page, bridge.remote_log_wait = phone.page, phone.wait
        feed.append("a")
        server = rs.RemoteServer(bridge, version="1")
        port = free_port()
        server.start(port, "ABCD2345", host="127.0.0.1")
        self.addCleanup(server.stop)
        begin = time.monotonic()
        timer = threading.Timer(0.3, feed.append, ["b"])
        timer.start()
        got = call(port, "GET", "/api/v1/log?page=1&n=5&after=1&wait=4&src=file", token="ABCD2345")[1]
        self.assertEqual((got["lines"], got["src"]), (["b"], "app"))        # nothing is written into a file
        self.assertTrue(0.2 < time.monotonic() - begin < 3)
        begin = time.monotonic()
        self.assertEqual(call(port, "GET", "/api/v1/log?page=1&n=5&after=2&wait=1", token="ABCD2345")[1]["lines"], [])
        self.assertGreater(time.monotonic() - begin, 0.8)
        self.assertEqual(call(port, "GET", "/api/v1/log?page=1&n=5&after=1&wait=4", token="ABCD2345")[1]["lines"], ["b"])


class LogFileTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "steam_idle.log"
        self.log = DebugLogger(self.path, "all")
        self.file = LogFile(self.log)

    def read(self, after, step=700):
        got = []
        while True:
            page = self.file.page(step, after)
            got += page["lines"][::-1]
            after = page["to"]
            if after >= page["end"]:
                return got, after

    def test_the_whole_file_in_pieces(self):
        for i in range(3000):
            self.log.info("server", f"line {i} ä")
        got, end = self.read(0)
        self.assertEqual(end, len(self.path.read_text(encoding="utf-8").splitlines()))
        self.assertEqual([x[10:] for x in got[-3000:]], [f"line {i} ä" for i in range(3000)])
        self.assertIn("Session start", got[1])
        self.assertEqual(self.file.page(2)["lines"], got[-1:-3:-1])
        for low in (255, 256, 257, 511, 2999):
            self.assertEqual(self.file.page(3, low)["lines"][::-1], got[low:low + 3])
        self.log.warn("market", "slow")
        self.assertEqual([x[10:] for x in self.file.page(9, end)["lines"]], ["WARN [market] slow"])

    def test_nothing_is_missed_when_the_log_is_split_or_emptied(self):
        self.log.info("server", "first")
        _, at = self.read(0)
        self.log.info("server", "end of the old part")
        self.log._rotate_now()
        self.log.info("server", "new part")
        got, at = self.read(at)
        self.assertEqual([x[10:] for x in got], ["end of the old part", "new part"])
        self.assertEqual(self.file.page(1)["start"], at - 1)
        self.log.clear_file()
        self.log.info("server", "after")
        got, _ = self.read(at)
        self.assertTrue(got[-1].endswith("  after"))
        self.assertNotIn("new part", " ".join(got))

    def test_it_waits_for_a_line(self):
        self.log.info("server", "a")
        _, at = self.read(0)
        timer = threading.Timer(0.2, self.log.info, ["server", "b"])
        timer.start()
        begin = time.monotonic()
        self.file.wait(at, 5)
        self.assertLess(time.monotonic() - begin, 3)
        self.assertTrue(self.file.page(5, at)["lines"][0].endswith("  b"))
        begin = time.monotonic()
        self.file.wait(at + 1, 0.3)
        self.assertGreater(time.monotonic() - begin, 0.25)

    def test_a_piece_stays_small_enough_for_a_letter(self):
        for i in range(900):
            self.log.info("server", "ä" * 1500)
        page = self.file.page(5000, 0)
        self.assertLess(len(json.dumps(page)), 700_000)
        self.assertLess(page["to"], page["end"])
        self.assertEqual(len(self.read(0)[0]), page["end"])

    def test_without_a_file_the_lines_of_the_window(self):
        feed = LogFeed()
        feed.append("x")
        phone = PhoneLog(feed, self.log)
        self.log.info("server", "y")
        self.assertEqual((phone.page(1, src="file")["src"], phone.page(1)["src"]), ("file", "app"))
        self.log.set_level(LOG_OFF)
        self.assertEqual((phone.page(1, src="file")["src"], phone.page(1, src="file")["run"]), ("app", feed.run))

    def test_a_line_for_the_phone(self):
        self.assertEqual(short_line("2026-12-24 00:00:03.000 [DEBUG] [http] GET x"), "00:00:03  [http] GET x")
        self.assertEqual(short_line("2026-12-24 00:00:03.000 [ERROR] [server] x"), "00:00:03  ERROR x")
        self.assertEqual(short_line("===="), "====")


if __name__ == "__main__":
    unittest.main()
