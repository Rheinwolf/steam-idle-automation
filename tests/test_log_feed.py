"""v4.8.6: the log in numbered pieces for the phone, and the end of the run before."""
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import remote_server as rs  # noqa: E402
from steam_idle.log_feed import LogFeed, old_lines  # noqa: E402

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


if __name__ == "__main__":
    unittest.main()
