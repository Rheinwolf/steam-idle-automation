"""The Discord server is furnished once and gets every change log exactly once (packaging/discord_desk.py)."""
import io
import re
import sys
import tempfile
import threading
import unittest
import urllib.error
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "packaging"))
import discord_desk as desk  # noqa: E402
from discord_texts import BIG, ENGLISH, LANGUAGES  # noqa: E402


class FakeServer:
    """A fresh server in memory; refuses what the real one refuses."""

    def __init__(self):
        self.count = 100
        self.guild = {"id": "1", "features": [], "verification_level": 0, "icon": None}
        self.roles = [{"id": "1", "name": "@everyone"}]
        self.channels = [{"id": "10", "name": "Textkanäle", "type": 4}, {"id": "11", "name": "Sprachkanäle", "type": 4},
                         {"id": "12", "name": "allgemein", "type": 0, "parent_id": "10"},
                         {"id": "13", "name": "Allgemein", "type": 2, "parent_id": "11"}]
        self.posts, self.automod, self.invites, self.calls, self.hooks = {}, [], [], [], []
        self.onboarding = {"enabled": False, "prompts": [], "default_channel_ids": []}
        self.lock = threading.Lock()

    def new(self, body):
        self.count += 1
        return {"id": str(self.count), **body}

    def __call__(self, *args):
        with self.lock:
            return self.answer(*args)

    def answer(self, method, url, headers, body=None):
        path = url.removeprefix(desk.API)
        self.calls.append((method, path))
        plain = path.split("?")[0]
        if plain == "/users/@me/guilds":
            return [{"id": "1", "permissions": "8"}]
        if plain == "/users/@me":
            return {"id": "99"}
        if plain == "/applications/@me":
            return {"id": "77"}
        if plain == "/guilds/1":
            if method == "PATCH":
                if "features" in body:
                    ids = {c["id"] for c in self.channels}
                    assert body["rules_channel_id"] in ids and body["public_updates_channel_id"] in ids
                    assert body["verification_level"] >= 1 and body["explicit_content_filter"] == 2
                self.guild.update(body)
            return dict(self.guild)
        if plain == "/guilds/1/welcome-screen":
            assert len(body["welcome_channels"]) <= 5
            return body
        if plain == "/guilds/1/onboarding":
            if method == "PUT":
                self.check_onboarding(body)
                for thing in [*body["prompts"], *(o for p in body["prompts"] for o in p["options"])]:
                    if int(thing.get("id", 0)) < 100:
                        thing["id"] = self.new({})["id"]
                self.onboarding = body
            return self.onboarding
        for part, store in (("roles", self.roles), ("auto-moderation/rules", self.automod), ("channels", self.channels)):
            if plain == f"/guilds/1/{part}":
                if method == "GET":
                    return [dict(x) for x in store]
                if method == "PATCH":
                    for change in body:
                        next(c for c in store if c["id"] == change["id"]).update(change)
                    return None
                if part == "channels":
                    if body["type"] in (desk.NEWS, desk.FORUM):
                        assert "COMMUNITY" in self.guild["features"], "only on community servers"
                    assert not any(c["name"] == body["name"] and c["type"] != 2 and body.get("parent_id") == c.get("parent_id")
                                   for c in store)
                    assert all(len(tag["name"]) <= 20 for tag in body.get("available_tags", ()))
                    assert len(body.get("topic", "")) <= 1024 and len(store) < 500
                store.append(self.new(body))
                return dict(store[-1])
        if plain.startswith("/webhooks/"):
            hook = next(h for h in self.hooks if plain == f"/webhooks/{h['id']}/{h['token']}")
            assert path.endswith("?wait=true") and len(body["username"]) <= 80
            return self.post(hook["channel"], body, hook["id"])
        channel, rest = re.fullmatch(r"/channels/(\d+)(.*)", plain).groups()
        if rest == "":
            item = next(c for c in self.channels if c["id"] == channel)
            if method == "DELETE":
                self.channels.remove(item)
                return None
            item.update(body)
            return dict(item)
        if rest == "/invites":
            if method == "GET":
                return self.invites
            self.invites.append({"code": "abc", **body})
            return self.invites[-1]
        if rest == "/webhooks":
            if method == "POST":
                assert body["avatar"].startswith("data:image/png;base64,")
                self.hooks.append(self.new({"name": body["name"], "token": "secret", "user": {"id": "99"}, "channel": channel}))
                return self.hooks[-1]
            return [h for h in self.hooks if h["channel"] == channel]
        posts = self.posts.setdefault(channel, [])
        if rest == "/messages/bulk-delete":
            assert 2 <= len(body["messages"]) <= 100
            posts[:] = [p for p in posts if p["id"] not in body["messages"]]
            return None
        if rest == "/messages" and method == "GET":
            before = re.search(r"before=(\d+)", path)
            older = [p for p in posts if not before or int(p["id"]) < int(before.group(1))]
            return [{**p, "embeds": []} if p["webhook_id"] else p for p in older[::-1][:100]]    # cards of others are hidden
        if rest == "/messages":
            return self.post(channel, body, "99")
        post = next(p for p in posts if p["id"] == rest.rsplit("/", 1)[1])
        if method == "DELETE":
            posts.remove(post)
        else:
            post.update(body)
        return None

    def post(self, channel, body, who):
        for embed in body["embeds"]:
            assert len(embed["title"]) <= 256 and 0 < len(embed["description"]) <= 4096
        assert sum(len(e["title"]) + len(e["description"]) for e in body["embeds"]) <= 6000
        assert body["allowed_mentions"] == {"parse": []}
        posts = self.posts.setdefault(channel, [])
        posts.append(self.new({**body, "author": {"id": who, "username": body.get("username", "SIA")},
                               "webhook_id": who if who != "99" else None}))
        return posts[-1]

    def check_onboarding(self, body):
        assert "COMMUNITY" in self.guild["features"]
        channels, roles = {c["id"]: c for c in self.channels}, {r["id"] for r in self.roles}
        shown = set(body["default_channel_ids"])
        for prompt in body["prompts"]:
            assert prompt["id"] and len(prompt["title"]) <= 100 and (prompt["type"] == 1 or len(prompt["options"]) <= 12)
            for option in prompt["options"]:
                assert len(option["title"]) <= 50 and len(option["description"] or "") <= 100
                assert option["role_ids"] or option["channel_ids"]
                assert set(option["role_ids"]) <= roles
                shown |= set(option["channel_ids"])
        assert len(shown) >= 7 and shown <= set(channels)
        denied = [int(o["deny"]) for i in shown for o in channels[i].get("permission_overwrites", ()) if o["id"] == "1"]
        assert not any(d & desk.VIEW for d in denied)
        assert len(shown) - sum(bool(d & desk.SEND) for d in denied) >= 5

    def room(self, category, name):
        parent = next(c["id"] for c in self.channels if c["name"] == category and c["type"] == 4)
        return next(c for c in self.channels if c["name"] == name and c.get("parent_id") == parent)

    def titles(self, name, category=desk.MAIN):
        channel = self.room(category, name)["id"]
        return [p["embeds"][0]["title"] for p in self.posts.get(channel, [])]


class DiscordDeskTest(unittest.TestCase):
    def setUp(self):
        self.server = FakeServer()
        self.discord = desk.Discord("secret", "o/r", send=self.server, sleep=lambda s: None)

    def quiet(self, job, *args, **more):
        out = io.StringIO()
        with redirect_stdout(out):
            result = job(self.discord, *args, **more)
        self.assertNotIn("::warning::", out.getvalue())
        self.assertNotIn("secret", out.getvalue())
        return result

    def test_furnishing_a_fresh_server(self):
        self.quiet(desk.furnish)
        self.assertEqual(len(desk.ROOMS), 29)
        news = [language.news for language in LANGUAGES]
        self.assertEqual((news[0], len(set(news))), ("changelog", len(news)))
        for category, rooms in desk.ROOMS:
            for name, *_ in rooms:
                self.server.room(category, name)
        names = [c["name"] for c in self.server.channels]
        self.assertEqual(sum(c["type"] == desk.NEWS for c in self.server.channels), 56)    # 28 change logs, 28 announcements
        for gone in ("allgemein", "Textkanäle", "Sprachkanäle"):
            self.assertNotIn(gone, names)
        self.assertIn("Allgemein", names)    # the voice channel stays
        self.assertIn("🇩🇪 Deutsch", [c["name"] for c in self.server.channels if c["type"] == 4])
        self.assertIn(f"<#{self.server.room('🇮🇹 Italiano', 'errori')['id']}>",
                      self.server.posts[self.server.room("🇮🇹 Italiano", "regole")["id"]][0]["embeds"][0]["description"])
        rooms = {c["name"]: c for c in self.server.channels}
        rooms["changelog"] = self.server.room("🇮🇹 Italiano", "changelog-it")
        self.assertTrue(int(rooms["changelog"]["permission_overwrites"][0]["deny"]) & desk.SEND)
        mine = rooms["changelog"]["permission_overwrites"][1]
        self.assertEqual((mine["id"], mine["type"], int(mine["allow"])), ("99", 1, desk.POSTMAN))
        self.assertTrue(int(rooms["team"]["permission_overwrites"][0]["deny"]) & desk.VIEW)
        self.assertEqual({r["trigger_type"] for r in self.server.automod}, {3, 4, 5})

    def test_languages_stand_in_alphabetical_order(self):
        names = [language.name for language in LANGUAGES]
        self.assertEqual(names[0], "English")
        want = ["Bahasa Indonesia", "Deutsch", "Español", "Tiếng Việt", "Türkçe",       # Latin letters by their own names,
                "العربية", "বাংলা", "简体中文", "繁體中文"]                                    # the others by their English names
        self.assertEqual([name for name in names if name in want], want)
        self.quiet(desk.furnish)
        groups = sorted((c for c in self.server.channels if c["type"] == desk.CATEGORY), key=lambda c: c["position"])
        self.assertEqual([c["name"] for c in groups], [category for category, _ in desk.ROOMS])

    def test_waits_until_the_bot_is_let_in(self):
        answers, waits = [[], [], [{"id": "1"}], {"id": "1"}], []
        discord = desk.Discord("t", "o/r", send=lambda *a: answers.pop(0), sleep=waits.append)
        self.assertEqual(discord.guild(wait=1), {"id": "1"})
        self.assertEqual(waits, [10, 10])

    def test_after_setup_only_reading_and_posting(self):
        self.assertTrue(self.discord.invite().endswith("client_id=77&scope=bot&permissions=8"))
        self.assertTrue(self.discord.invite(desk.POSTMAN).endswith("&permissions=84992"))

    def test_who_joins_picks_a_language(self):
        self.quiet(desk.furnish)
        languages, devices = self.server.onboarding["prompts"]
        self.assertEqual([o["title"] for o in languages["options"]], [language.name for language in LANGUAGES])
        german = next(o for o in languages["options"] if o["title"] == "Deutsch")
        names = {c["id"]: c["name"] for c in self.server.channels}
        self.assertEqual([names[i] for i in german["channel_ids"]], ["regeln", "changelog-de", "ankündigungen", "plaudern", "hilfe", "fehler", "ideen"])
        self.assertEqual([names[i] for i in self.server.onboarding["default_channel_ids"]],
                         ["rules", "community-updates", "chat", "screenshots", "testers", "changelog", "announcements",
                          "help", "bugs", "ideas"])
        self.assertEqual(len(devices["options"]), 4)

    def test_a_room_that_was_hidden_by_hand_stays_out_of_the_choice(self):
        self.quiet(desk.furnish)
        room = self.server.room(desk.MAIN, "community-updates")
        room["permission_overwrites"] = [{"id": "1", "type": 0, "allow": "0", "deny": str(desk.VIEW)}]
        self.quiet(desk.furnish)        # the server in the test refuses it as the real one does
        self.assertNotIn(room["id"], self.server.onboarding["default_channel_ids"])
        self.assertEqual(len(self.server.onboarding["default_channel_ids"]), 9)

    def test_the_english_group_moves_into_the_shared_area(self):
        """27 December 2026: English was a group of its own."""
        self.quiet(desk.furnish)
        english = self.server.new({"name": "🇬🇧 English", "type": 4})
        self.server.channels.append(english)
        before = {}
        for name in ("changelog", "chat", "help", "bugs", "ideas"):
            channel = self.server.room(desk.MAIN, name)
            channel["parent_id"], before[name] = english["id"], channel["id"]
        count = len(self.server.channels)
        self.quiet(desk.furnish)
        self.assertEqual({name: self.server.room(desk.MAIN, name)["id"] for name in before}, before)
        self.assertNotIn(english, self.server.channels)
        self.assertEqual(len(self.server.channels), count - 1)
        rooms = sorted((c for c in self.server.channels if c["type"] in (desk.NEWS, desk.TEXT)), key=lambda c: c["position"])
        self.assertEqual([c["name"] for c in rooms][:4], ["rules", "changelog", "announcements", "community-updates"])

    def test_check_shows_what_is_there(self):
        self.quiet(desk.furnish)
        out = io.StringIO()
        with redirect_stdout(out):
            desk.check(self.discord)
        self.assertIn("🇩🇪 Deutsch: #regeln 📢changelog-de 📢ankündigungen #plaudern 🗂hilfe 🗂fehler 🗂ideen", out.getvalue())
        self.assertIn("administrator: yes", out.getvalue())
        self.assertIn("missing: nothing", out.getvalue())

    def test_from_the_first_layout_to_groups(self):
        """27 December 2026: two languages in shared categories. Channels move along with everything written in them."""
        self.server.guild["features"] = ["COMMUNITY"]
        self.server.channels, old = [], {}
        for category, names in (("📌 Start", "rules announcements changelog changelog-deutsch"),
                                ("💬 Talk", "chat chat-deutsch screenshots"), ("🛠️ Help", "help bugs ideas"),
                                ("🧪 Testing", "testers"), ("🔒 Team", "team")):
            parent = self.server.new({"name": category, "type": 4})
            self.server.channels.append(parent)
            for name in names.split():
                kind = 15 if name in "help bugs ideas" else 5 if name[:3] in ("ann", "cha") and name[:4] != "chat" else 0
                self.server.channels.append(self.server.new({"name": name, "type": kind, "parent_id": parent["id"]}))
                old[name] = self.server.channels[-1]["id"]
        talk = next(c["id"] for c in self.server.channels if c["name"] == "💬 Talk")
        self.server.channels.append(self.server.new({"name": "Allgemein", "type": 2, "parent_id": talk}))
        self.quiet(desk.furnish)
        for name, category, now in (
                ("rules", desk.MAIN, "rules"), ("changelog", desk.MAIN, "changelog"), ("testers", desk.MAIN, "testers"),
                ("chat", desk.MAIN, "chat"), ("help", desk.MAIN, "help"), ("ideas", desk.MAIN, "ideas"),
                ("chat-deutsch", "🇩🇪 Deutsch", "plaudern"), ("changelog-deutsch", "🇩🇪 Deutsch", "changelog-de"),
                ("team", desk.TEAM, "team")):
            self.assertEqual(self.server.room(category, now)["id"], old[name], name)
        self.assertEqual([c["name"] for c in self.server.channels if c["type"] == 4 and c["name"] in desk.OLD_CATEGORIES], [])
        self.assertFalse([c for c in self.server.calls if c[0] == "DELETE" and c[1].rsplit("/", 1)[1] in old.values()])

    def test_furnishing_twice_changes_nothing(self):
        self.quiet(desk.furnish)
        names = sorted(c["name"] for c in self.server.channels)
        self.server.calls.clear()
        self.quiet(desk.furnish)
        self.assertEqual(sorted(c["name"] for c in self.server.channels), names)
        self.assertFalse([c for c in self.server.calls if c[0] in ("POST", "DELETE", "PATCH") and "welcome-screen" not in c[1]])
        self.assertEqual(len(self.server.titles("rules")), 1)

    def test_every_version_once_and_in_order(self):
        self.quiet(desk.furnish)
        versions = ["3.0.0", "3.0.1", "3.0.2", "3.0.3", "3.0.4"]
        self.quiet(desk.post_logs, versions[:3], last=2)
        self.assertEqual([t.split(" – ")[0] for t in self.server.titles("changelog", desk.MAIN)], ["v3.0.1", "v3.0.2"])
        self.server.calls.clear()
        self.assertEqual(self.quiet(desk.post_logs, versions[:3], last=2), 0)
        self.assertEqual({c[0] for c in self.server.calls}, {"GET"})
        self.quiet(desk.post_logs, versions, last=2)
        for language in LANGUAGES:
            titles = self.server.titles(language.news, language.category)
            self.assertEqual([t.split(" – ")[0] for t in titles], ["v3.0.1", "v3.0.2", "v3.0.3", "v3.0.4"])
        self.assertIn("Sammelkarten", self.server.titles("changelog-de", "🇩🇪 Deutsch")[-1])
        self.quiet(desk.post_logs, versions, redo=True)
        self.assertEqual(len(self.server.titles("changelog", desk.MAIN)), 5)
        self.assertTrue([c for c in self.server.calls if c[1].endswith("bulk-delete")])
        self.assertFalse([c for c in self.server.calls if c[0] == "DELETE" and "/messages/" in c[1]])

    def test_big_versions_are_announced_in_every_language(self):
        self.quiet(desk.furnish)
        versions = ["3.0.2", "3.0.3", "3.0.4"]
        with mock.patch.dict(BIG, dict(zip(versions[::2], "🎉🏆"))):
            for _ in range(2):
                self.quiet(desk.post_logs, versions, last=1)
        for language in LANGUAGES:
            titles = self.server.titles(language.announcements, language.category)
            self.assertEqual([title[0] for title in titles], ["🎉", "🏆"])
        self.assertIn("Sammelkarten", self.server.titles("ankündigungen", "🇩🇪 Deutsch")[-1])

    def test_counting_finds_gaps_and_a_wrong_order(self):
        self.quiet(desk.furnish)
        versions = ["0.0.1", "3.0.2", "3.0.3", "3.0.4"]
        self.quiet(desk.post_logs, versions)
        self.assertTrue(self.quiet(desk.count, versions))
        self.assertIn("v0.0.1", self.server.titles("changelog-de", "🇩🇪 Deutsch")[0])
        self.assertFalse(self.quiet(desk.count, [*versions, "3.0.5"]))
        posts = self.server.posts[self.server.room("🇩🇪 Deutsch", "changelog-de")["id"]]
        posts[1]["author"], posts[-1]["author"] = posts[-1]["author"], posts[1]["author"]
        self.assertFalse(self.quiet(desk.count, versions))

    def test_every_version_has_its_own_sender(self):
        self.quiet(desk.furnish)
        self.quiet(desk.post_logs, ["3.0.0", "3.0.1", "3.0.2"])
        posts = self.server.posts[self.server.room("🇩🇪 Deutsch", "changelog-de")["id"]]
        self.assertEqual([p["username"][-6:] for p in posts], ["v3.0.0", "v3.0.1", "v3.0.2"])
        hooks = len(self.server.hooks)
        self.quiet(desk.post_logs, ["3.0.0", "3.0.1", "3.0.2"], redo=True)
        self.assertEqual((len(posts), len(self.server.hooks)), (3, hooks))

    def test_redo_does_not_trust_what_was_just_deleted(self):
        self.quiet(desk.furnish)
        self.quiet(desk.post_logs, ["3.0.1"])
        with mock.patch.object(desk, "clear"):     # Discord still shows the old ones for a moment
            self.quiet(desk.post_logs, ["3.0.0", "3.0.1", "3.0.2"], redo=True)
        self.assertEqual([t[:6] for t in self.server.titles("changelog-de", "🇩🇪 Deutsch")], ["v3.0.1", "v3.0.0", "v3.0.1", "v3.0.2"])

    def test_posted_twice_by_two_runs(self):
        self.quiet(desk.furnish)
        self.quiet(desk.post_logs, ["3.0.2", "3.0.3"])
        channel = self.server.room(desk.MAIN, "changelog")["id"]
        first = [p["id"] for p in self.server.posts[channel]]
        self.server.posts[channel].append(self.server.new(
            {k: v for k, v in self.server.posts[channel][-1].items() if k != "id"}))
        self.assertEqual(self.quiet(desk.post_logs, ["3.0.2", "3.0.3"]), 0)
        self.assertEqual([p["id"] for p in self.server.posts[channel]], first)

    def test_every_change_log_of_the_project_fits(self):
        text = "".join((ROOT / desk.place("", n)).read_text(encoding="utf-8") for n, _ in desk.LOGS)
        versions = set(re.findall(r"^## \[(\d+\.\d+\.\d+)\]", text, re.M))
        self.assertGreater(len(versions), 200)
        for version in versions:
            for language in LANGUAGES:
                for embed in desk.embeds(version, language.folder, "o/r"):
                    text = embed["title"] + embed["description"]
                    self.assertLessEqual(len(embed["title"]), 256)
                    self.assertTrue(0 < len(embed["description"]) <= 4096, version)
                    self.assertIsNone(re.search(r"cheat|\btriche|チート|치트|\bчит(?:ы|ов|а|и|ів)?\b|作弊|- \*\*Tests? ?:|"
                                                r"- \*\*(Тесты|Тести|テスト|테스트|测试|測試|Testy|Testler)[:：]", text, re.I),
                                      f"{language.name} {version}: {text}")

    def test_all_languages_are_complete(self):
        self.assertEqual({language.folder for language in LANGUAGES[1:]},
                         {f"docs/i18n/{p.name}/" for p in (ROOT / "docs" / "i18n").iterdir() if (p / "CHANGELOG.md").is_file()})
        for language in LANGUAGES:
            rooms = [language.rules, language.news, language.announcements, language.chat, language.help, language.bugs, language.ideas]
            self.assertEqual(len(set(rooms)), 7)
            self.assertTrue(all(name == name.lower() and " " not in name for name in rooms), rooms)
            self.assertEqual(len(language.law), len(ENGLISH.law))
            for link in ("{help}", "{bugs}", "{ideas}"):
                self.assertIn(link, language.law[4])

    def test_long_texts_are_cut_between_lines(self):
        parts = desk.pieces("\n".join(["a" * 60] * 10 + ["b" * 250]), 200)
        self.assertTrue(all(len(p) <= 200 for p in parts))
        self.assertEqual("".join(parts).replace("\n", ""), "a" * 600 + "b" * 250)

    def test_links_inside_the_repository(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "CHANGELOG.md").write_text("## [1.2.3] – x\n\n### Added – Thing\n- **A:** [b](docs/b.md)\n", "utf-8")
            self.assertEqual(desk.news("1.2.3", "", "o/r", Path(tmp)),
                             ("Thing", "✨ **Added**\n- **A:** [b](https://github.com/o/r/blob/main/docs/b.md)"))

    def test_points_are_short_and_whole(self):
        self.assertEqual(desk.short("One sentence that is long enough to stand here alone, really. Another one."),
                         "One sentence that is long enough to stand here alone, really.")
        self.assertEqual(desk.short("Die Taste ... und viele andere Tasten auch, z. B. hier, dort ist Schluss. Mehr."),
                         "Die Taste ... und viele andere Tasten auch, z. B. hier, dort ist Schluss.")
        self.assertEqual(desk.short("Dark title bar (`src/app.py`)"), "Dark title bar")
        self.assertTrue(desk.whole(desk.short("word **bold " + "b " * 400 + "**")))
        text = desk.airy("\n".join(["✨ **New**"] + [f"- **P{i}:** Text {i}" for i in range(8)]))
        self.assertIn("**P0**\nText 0\n\n**P1**", text)
        self.assertTrue(text.endswith("Text 5\n\n• P6\n• P7"))    # nothing is missing

    def test_every_word_is_from_the_change_log(self):
        def bare(text):
            return re.sub(r"\]\([^)]*\)", "]", re.sub(r"\s*[(（][^()（）]*`[^()（）]*[)）]", "", text))

        for language in LANGUAGES:
            source = {}
            for name, _ in desk.LOGS:
                for part in (ROOT / desk.place(language.folder, name)).read_text(encoding="utf-8").split("\n## [")[1:]:
                    source[part.split("]")[0]] = source.get(part.split("]")[0], "") + bare(part)
            for version, original in source.items():
                text = re.sub(r"\]\([^)]*\)", "]", desk.airy(desk.news(version, language.folder, "o/r")[1]))
                for line in text.split("\n"):
                    for words in re.sub(r"^\W* (?=\*\*)|^• |\*\* – \*\*", "\n", line).split("\n"):
                        if not line.startswith("__"):
                            self.assertIn(words.strip("*"), original, f"{language.name} {version}")

    def test_waits_when_discord_says_so(self):
        waits, answers = [], [urllib.error.HTTPError("u", 429, "", {}, io.BytesIO(b'{"retry_after": 3}')), {"ok": 1}]

        def send(*_):
            answer = answers.pop(0)
            if isinstance(answer, Exception):
                raise answer
            return answer

        self.assertEqual(desk.Discord("t", "o/r", send=send, sleep=waits.append)("GET", "/x"), {"ok": 1})
        self.assertEqual(waits, [3.3])

    def test_pre_releases_wait(self):
        releases = [{"tag_name": t, "draft": False, "prerelease": p} for t, p in
                    (("v10.0.0", False), ("v9.9.9", False), ("v10.0.1", True), ("v9.9.8", True), ("last-flutter-pc-app", False))]
        self.assertEqual(desk.finished_versions("o/r", send=lambda *a: releases), ["9.9.8", "9.9.9", "10.0.0"])

    def test_without_the_secret_nothing_happens(self):
        with mock.patch.dict("os.environ", {"GITHUB_REPOSITORY": "o/r", "DISCORD_BOT_TOKEN": ""}), \
                mock.patch.object(desk, "http", side_effect=AssertionError), redirect_stdout(io.StringIO()):
            self.assertEqual(desk.main(["changelog"]), 0)

    def test_release_posts_after_publishing(self):
        text = (ROOT / ".github" / "workflows" / "release.yml").read_text(encoding="utf-8")
        job = text.split("\n  discord:\n")[1].split("\n  build-linux:\n")[0]
        self.assertIn("needs: [release, publish]", job)
        self.assertIn("continue-on-error: true", job)
        self.assertIn("discord_desk.py changelog", job)
        self.assertNotIn("discord", re.search(r"\n  deploy:\n    needs: (.*)", text).group(1))


if __name__ == "__main__":
    unittest.main()
