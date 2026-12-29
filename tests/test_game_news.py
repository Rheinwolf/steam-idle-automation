"""News of the own games (v3.2.4): rules, texts, marks and storage, without asking Steam."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

from steam_idle import game_news as gn
from steam_idle.config import Settings
from steam_idle.folder_merge import JSON_RULES

NOW = 1_800_000_000.0
DAY = 86400


def raw(gid: str, title: str, date: float = NOW, official: bool = True, tags=(), text: str = "Text", **more) -> dict:
    return {"gid": gid, "title": title, "date": int(date), "contents": text, "url": f"https://steamstore-a.akamaihd.net/news/externalpost/x/{gid}",
            "feedname": "steam_community_announcements" if official else "PCGamesN", "feedlabel": "Community Announcements" if official else "PCGamesN",
            "feed_type": 1 if official else 0, "tags": list(tags), **more}


def answer(*posts: dict) -> bytes:
    return json.dumps({"appnews": {"appid": 1, "newsitems": list(posts)}}).encode()


def posts(*items: dict, appid: int = 1, guess: bool = True) -> list[gn.Post]:
    return [p for p in (gn.post_of(r, appid, guess) for r in items) if p is not None]


class RuleTests(unittest.TestCase):
    def setUp(self) -> None:
        self.opts = gn.options_from(Settings())

    def test_settings_have_the_same_defaults_and_are_cleaned(self):
        self.assertEqual(self.opts, {**gn.DEFAULTS, "gn_tell": self.opts["gn_tell"]})
        self.assertEqual(sorted(self.opts["gn_tell"]), ["news", "patch"])
        odd = gn.options_from({"gn_each": 9999, "gn_pause": "x", "gn_view": "all of it", "gn_tell": ["patch", "nonsense"], "gn_on": 0})
        self.assertEqual((odd["gn_each"], odd["gn_pause"], odd["gn_view"], list(odd["gn_tell"])), (20, 2, "all", ["patch"]))

    def test_kinds(self):
        for title, patch in (("Update 1.2 is out", True), ("Patch Notes - 12/03", True), ("Hotfix #4", True), ("v2.0.1", True),
                             ("Community Update #7", False), ("Our plans for 2027", False)):
            self.assertEqual(gn.looks_like_patch(title), patch, title)
        kinds = [p.kind for p in posts(raw("1", "Hello", tags=["patchnotes"]), raw("2", "Update 1.2"), raw("3", "Update 1.2", official=False))]
        self.assertEqual(kinds, [gn.PATCH, gn.PATCH, gn.PRESS])
        self.assertEqual(posts(raw("2", "Update 1.2"), guess=False)[0].kind, gn.NEWS)

    def test_only_real_addresses_are_opened(self):
        self.assertTrue(gn.safe_url("https://store.steampowered.com/news/1"))
        for bad in ("javascript:alert(1)", "file:///etc/passwd", "ftp://x", None, 5, ""):
            self.assertEqual(gn.safe_url(bad), "", bad)
        p = posts(raw("9", "x", url="file:///c:/windows/x.exe"))[0]
        self.assertTrue(gn.post_url(p).startswith("https://"))

    def test_reads_the_text_of_steam(self):
        blocks = gn.to_blocks("[h1]Maps[/h1][p]First\\[ x ] <script>alert(1)</script>[/p][list][*]one[*]two[/list][url=https://x.y]link[/url]")
        self.assertEqual(blocks[0], gn.Block("h", "Maps"))
        self.assertEqual([b.text for b in blocks if b.kind == "li"], ["one", "two"])
        whole = " ".join(b.text for b in blocks)
        self.assertIn("<script>", whole, "in Steam's own marks these are letters; whoever draws them escapes them")
        self.assertEqual(gn.to_blocks("<p>a</p><script>alert(1)</script><p>b</p>"), (gn.Block("p", "a"), gn.Block("p", "b")))
        self.assertIn("link", whole)
        self.assertNotIn("\\", whole)
        self.assertEqual(gn.to_blocks("<h2>A</h2><ul><li>b</li></ul>"), (gn.Block("h", "A"), gn.Block("li", "b")))

    def test_whose_turn_it_is(self):
        games = [gn.Owned(1, "Star"), gn.Owned(2, "Now", 100, 50), gn.Owned(3, "Old", 100), gn.Owned(4, "Never")]
        with tempfile.TemporaryDirectory() as tmp:
            marks = gn.Marks(Path(tmp) / "m.json")
            marks.stars = {1}
            self.assertEqual([gn.rank_of(g, marks.stars) for g in games], [0, 0, 1, 2])
            line = gn.due(games, {}, self.opts, marks, NOW, 10)
            self.assertEqual({g.appid for g in line[:2]}, {1, 2})
            self.assertEqual([g.appid for g in line[2:]], [3, 4])
            shelves = {a: gn.Shelf(NOW - hours * 3600, "", ()) for a, hours in ((1, 5), (2, 7), (3, 7), (4, 100))}
            self.assertEqual([g.appid for g in gn.due(games, shelves, self.opts, marks, NOW, 10)], [2])
            marks.hidden = {4}
            self.assertEqual({g.appid for g in gn.wanted(games, self.opts, marks)}, {1, 2, 3})
            self.assertEqual({g.appid for g in gn.wanted(games, {**self.opts, "gn_games": "recent"}, marks)}, {1, 2})

    def test_who_is_told(self):
        games = [gn.Owned(1, "Star"), gn.Owned(2, "Now", 100, 50), gn.Owned(3, "Old", 100), gn.Owned(4, "Never")]
        found = [posts(raw(str(a), "Update 1"), appid=a)[0] for a in (1, 2, 3, 4)] + posts(raw("9", "x", official=False))
        with tempfile.TemporaryDirectory() as tmp:
            marks = gn.Marks(Path(tmp) / "m.json")
            marks.stars = {1}
            for who, told in (("off", []), ("star", [1]), ("recent", [1, 2]), ("played", [1, 2, 3]), ("all", [1, 2, 3, 4])):
                got = gn.worth_telling(found, games, {**self.opts, "gn_notify": who}, marks)
                self.assertEqual([p.appid for p in got], told, who)
            marks.read["1"] = int(NOW)
            self.assertEqual(gn.worth_telling(found, games, self.opts, marks), [])


class BookTests(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.opts = gn.options_from(Settings())

    def test_first_reading_and_what_is_new_later(self):
        book = gn.Book(self.dir)
        first = book.take(1, "Game", posts(raw("1", "Old", NOW - 3 * DAY)), NOW, self.opts)
        self.assertEqual(first, [], "the first reading of a game is no news")
        fresh = book.take(1, "Game", posts(raw("2", "Update 2"), raw("1", "Old", NOW - 3 * DAY)), NOW + 5, self.opts)
        self.assertEqual([p.gid for p in fresh], ["2"])
        book.save([1])
        again = gn.Book(self.dir)
        self.assertEqual([p.gid for p in again.shelves[1].posts], ["2", "1"])
        self.assertEqual(again.shelves[1].posts[0].kind, gn.PATCH)

    def test_list_marks_and_search(self):
        book, marks = gn.Book(self.dir), gn.Marks(self.dir / gn.STATE_FILE)
        self.assertTrue(marks.new)
        games = [gn.Owned(1, "Alpha"), gn.Owned(2, "Beta")]
        book.take(1, "Alpha", posts(raw("1", "Update 1", NOW - 10), raw("2", "Hello", NOW - 20), raw("3", "Long ago", NOW - 100 * DAY)), NOW, self.opts)
        book.take(2, "Beta", posts(raw("4", "Article", NOW - 5, official=False), appid=2), NOW, self.opts)

        def ids(**what):
            return [r.post.gid for r in gn.rows(games, book.shelves, marks, {**self.opts, **what.pop("opts", {})}, NOW, **what)]
        self.assertEqual(ids(), ["1", "2"])
        self.assertEqual(ids(opts={"gn_press": True}), ["4", "1", "2"])
        self.assertEqual(ids(view=gn.PATCH), ["1"])
        self.assertEqual(ids(words="HELL"), ["2"])
        marks.read["1"], marks.stars = int(NOW), {2}
        self.assertEqual(ids(unread=True), ["2"])
        self.assertEqual(ids(stars=True, opts={"gn_press": True}), ["4"])
        marks.hidden = {1}
        self.assertEqual(ids(), [])
        self.assertIn("1", ids(appid=1))
        marks.save()
        again = gn.Marks(self.dir / gn.STATE_FILE)
        self.assertFalse(again.new)
        self.assertEqual((again.stars, again.hidden, again.read), ({2}, {1}, {"1": int(NOW)}))

    def test_two_folders_become_one(self):
        merge = JSON_RULES[gn.STATE_FILE]
        both = merge({"stars": [1], "read": {"a": 5}, "hidden": [], "all_until": 10}, {"stars": [2], "read": {"b": 6}, "hidden": [3], "all_until": 4}, True)
        self.assertEqual((sorted(both["stars"]), both["hidden"], sorted(both["read"])), ([1, 2], [3], ["a", "b"]))

    def test_reads_a_game_and_an_article(self):
        asked = []

        def get(url: str) -> bytes:
            asked.append(url)
            if "/feeds/" in url:
                return ("<?xml version='1.0'?><rss><channel><item><title>Neues Update</title><description>&lt;p&gt;Hallo Welt&lt;/p&gt;</description>"
                        "<pubDate>Fri, 15 Jan 2027 08:00:00 +0000</pubDate></item></channel></rss>").encode()
            return answer(raw("1", "New update", NOW, text="[p]Hello world[/p]"))
        found = gn.read_game(1, self.opts, get=get)
        self.assertEqual([p.gid for p in found], ["1"])
        self.assertIn("steam_community_announcements", asked[0], "the press is off")
        article, titles = gn.read_article(found[0], self.opts, "german", get)
        self.assertEqual(([b.text for b in article.blocks], article.translated), (["Hallo Welt"], True))
        self.assertEqual(titles, {int(NOW): "Neues Update"})
        plain, _ = gn.read_article(found[0], {**self.opts, "gn_translate": False}, "german", get)
        self.assertEqual(([b.text for b in plain.blocks], plain.translated), (["Hello world"], False))

    def test_an_odd_answer_is_an_error_not_a_crash(self):
        for bad in (b"<html>", b"[]", b'{"appnews": 5}'):
            with self.assertRaises(gn.SourceError) as caught:
                gn.read_game(1, self.opts, get=lambda _u, b=bad: b)
            self.assertEqual(caught.exception.code, gn.CHANGED)
        self.assertEqual(gn.read_game(1, self.opts, get=lambda _u: b""), [])


class PhoneTextsTest(unittest.TestCase):
    def test_the_phones_have_the_same_words(self):
        folder = str(Path(__file__).resolve().parent.parent / "packaging")
        sys.path.insert(0, folder)
        self.addCleanup(sys.path.remove, folder)
        import news_l10n
        for path in news_l10n.PHONE.glob("*.tsv"):
            have = path.read_text(encoding="utf-8").splitlines()
            self.assertEqual([row for row in news_l10n.rows(path.stem) if row not in have], [], path.name)


if __name__ == "__main__":
    unittest.main()
