"""One number for commit, pull request, release, deployment and package (packaging/count_versions.py)."""
from __future__ import annotations

import sys
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "packaging"))

import count_versions as cv  # noqa: E402

NOW = datetime(2027, 1, 2, 3, 17, tzinfo=timezone.utc)
OLD = (NOW - timedelta(days=2)).strftime("%Y-%m-%dT%H:%M:%SZ")


def release(tag, **more):
    return {"tag_name": tag, "draft": False, "prerelease": False, "created_at": OLD, "published_at": OLD, **more}


class CountVersionsTest(unittest.TestCase):
    def test_the_number_is_the_count(self):
        for count, text in ((1, "0.0.1"), (9, "0.0.9"), (10, "0.1.0"), (306, "3.0.6"), (347, "3.4.7"), (999, "9.9.9"),
                            (1000, "10.0.0"), (1648, "16.4.8")):
            self.assertEqual(cv.version(count), text)
            self.assertEqual(cv.number("v" + text), count)
        self.assertEqual([cv.number(cv.version(n)) for n in range(1, 3000)], list(range(1, 3000)))
        for wrong in ("1.10.0", "1.0.10", "1.0", "x"):
            with self.assertRaises(ValueError):
                cv.number(wrong)
        with self.assertRaises(ValueError):
            cv.version(0)

    def test_version_and_pull_request_have_to_fit(self):
        self.assertEqual(cv.problem("3.0.6\n", 306), "")
        self.assertEqual(cv.problem("3.0.6", 306, 306), "")
        self.assertIn("has to be 3.0.6", cv.problem("5.4.4", 306, 306))
        self.assertIn("needs number 306, not 308", cv.problem("3.0.6", 306, 308))

    def test_a_complete_list_needs_nothing(self):
        got = cv.plan(2, [release("v0.0.1"), release("v0.0.2")], [{"id": 1, "ref": "v0.0.1"}, {"id": 2, "ref": "v0.0.2"}],
                      {"0.0.1", "0.0.2", "latest"}, NOW)
        self.assertEqual(got, {"record": [], "delete": [], "report": []})

    def test_gaps_and_doubles(self):
        got = cv.plan(4, [release("v0.0.1"), release("v0.0.3", prerelease=True), release("last-classic"), release("v0.0.4")],
                      [{"id": 7, "ref": "v0.0.1"}, {"id": 5, "ref": "v0.0.1"}, {"id": 6, "ref": "main"}, {"id": 8, "ref": "v0.0.3"}],
                      {"0.0.1", "0.0.3"}, NOW)
        self.assertEqual(got["record"], ["0.0.4"])
        self.assertEqual(sorted(got["delete"]), [5, 6])     # the newest entry of a version stays
        self.assertEqual(got["report"], ["release last-classic belongs to no commit", "v0.0.2 has no release",
                                         "v0.0.3 was never finished (still a pre-release)", "v0.0.4 has no package"])

    def test_a_release_under_construction_is_left_alone(self):
        fresh = (NOW - timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
        # an old version that is built again: its commit is old, its release is new
        for more in ({"created_at": fresh}, {"published_at": fresh}):
            got = cv.plan(1, [release("v0.0.1", prerelease=True, **more)], [], set(), NOW)
            self.assertEqual(got, {"record": [], "delete": [], "report": []})


if __name__ == "__main__":
    unittest.main()
