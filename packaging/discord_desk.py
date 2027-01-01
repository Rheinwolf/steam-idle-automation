"""Looks after the project's Discord server: furnishes it once, then posts every change log.

One shared area on top that is also the English one, below it one group for each other language, each with its own change log, of the app (packaging/discord_texts.py). Who joins picks a
language and sees the shared area and that group.

    python3 packaging/discord_desk.py invite               links: bot as administrator for setup, then as a postman
    python3 packaging/discord_desk.py setup                channels, roles, rules, spam protection (repeatable)
    python3 packaging/discord_desk.py check                shows what is there, changes nothing
    python3 packaging/discord_desk.py changelog [--last N] post finished versions that are not there yet
    python3 packaging/discord_desk.py changelog --redo     delete the bot's change logs and post all of them again

Needs DISCORD_BOT_TOKEN (a repository secret, never in a log); without the token it does
nothing. ``setup`` needs an administrator (Discord asks for that to switch on a community); after it the second link
takes everything away except reading and posting, which is all the change logs need. The bot is on exactly one server.
``setup`` only adds what is missing and never deletes a channel, only empty categories, so it may run again.

A version counts as posted if one of the bot's messages in the channel carries its link. Whatever is missing is
posted in ascending order, so a failed run is made up for by the next one.
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import posixpath
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from discord_texts import BIG, ENGLISH, LANGUAGES, MAIN, MORE, Language  # noqa: E402
from release_notes import section  # noqa: E402

REPO = "Rheinwolf/steam-idle-automation"     # fixed: nothing from outside ends up in an address
API = "https://discord.com/api/v10"
ADMINISTRATOR = 1 << 3
VIEW, SEND, HISTORY = 1 << 10, 1 << 11, 1 << 16
PUBLIC_THREADS, PRIVATE_THREADS, SEND_IN_THREADS = 1 << 35, 1 << 36, 1 << 38
EMBED = 1 << 14
POSTMAN = VIEW | SEND | EMBED | HISTORY
WRITING = SEND | PUBLIC_THREADS | PRIVATE_THREADS | SEND_IN_THREADS
TEXT, VOICE, CATEGORY, NEWS, FORUM = 0, 2, 4, 5, 15
SILENT = 1 << 12            # no sound and no push for a message
NO_PREVIEW = 1 << 2
LOGS = (("CHANGELOG.md", ""), ("CHANGELOG-Python.md", "🖥️ Desktop"), ("CHANGELOG-Flutter.md", "🪟 Desktop (Flutter)"),
        ("CHANGELOG-Mobile.md", "📱 Android + iPhone"))
SENDER = "Steam Idle Automation"
BLUE = 0x3B82F6
KIND = re.compile(r"(added|new|fixed|changed|improved|security|docs)(?: & \w+)?(?= – |$)", re.I)
ICONS = {"added": "✨", "new": "✨", "fixed": "🔧", "changed": "🔄", "improved": "⚡", "security": "🔒", "docs": "📖"}
COLORS = {"✨": 0x22C55E, "🔒": 0xEF4444, "🔧": 0xF59E0B}    # the first of these that a version has; else blue
ROOM = 3700                 # an embed takes 4096 characters

# name, colour, shown separately
ROLES = (("Tester", 0x22C55E, True), ("Desktop", 0x3B82F6, False), ("Android", 0x84CC16, False), ("iPhone", 0x94A3B8, False))
TEAM = "🔒 Team"
SYSTEMS = ("Desktop", "Android", "iPhone")


def group(language: Language) -> tuple:
    """The rooms of a language. English is the shared area on top, so it has a few more."""
    english = language is ENGLISH
    done = ("Solved", "Fixed", "Done") if english else (language.done,) * 3
    return ((language.rules, TEXT, "bot", language.rules_topic, ()),
            (language.news, NEWS, "bot", language.news_topic, ()),
            (language.announcements, NEWS, "bot", language.announcements_topic, ()),
            # picked by hand in Discord's settings under Community, so an ordinary text channel
            *((("community-updates", TEXT, "bot", "Notices from Discord for community servers.", ()),) if english else ()),
            (language.chat, TEXT, "all", language.chat_topic, ()),
            (language.help, FORUM, "all", language.help_topic, (*SYSTEMS, done[0])),
            (language.bugs, FORUM, "all", language.bugs_topic, (*SYSTEMS, done[1])),
            (language.ideas, FORUM, "all", language.ideas_topic, (*SYSTEMS, done[2])),
            *((("screenshots", TEXT, "all", "Show your hours, ranks and designs, in any language.", ()),
               ("testers", TEXT, "all", "Test versions of the phone app.", ())) if english else ()))


# category, [(name, kind, who writes, topic, tags)]; who: "all", "bot" or "team" (hidden)
ROOMS = (
    *((language.category, group(language)) for language in LANGUAGES),
    (TEAM, (("team", TEXT, "team", "Notices from Discord and the spam protection.", ()),)),
)
GERMAN = next(language for language in LANGUAGES if language.name == "Deutsch")
# how the server looked before: categories that are gone, and channels that were elsewhere or had another name
OLD_CATEGORIES = {"💬 Talk", "🛠️ Help", "🧪 Testing", "🇬🇧 English"}
OLD_NAMES = {(GERMAN.category, GERMAN.chat): "chat-deutsch", (GERMAN.category, GERMAN.news): "changelog-deutsch"}
# what a fresh server comes with, in English and German
STOCK_TEXT = {"general", "allgemein"}
STOCK_CATEGORIES = {"text channels", "voice channels", "textkanäle", "sprachkanäle"}


class DiscordError(Exception):
    def __init__(self, status: int, text: str):
        super().__init__(f"Discord answered {status}: {text}")
        self.status = status


def http(method: str, url: str, headers: dict, body=None):
    data = None if body is None else json.dumps(body).encode("utf-8")
    request = urllib.request.Request(url, data=data, method=method, headers=headers)
    if data is not None:
        request.add_header("Content-Type", "application/json")
    with urllib.request.urlopen(request, timeout=30) as answer:
        text = answer.read()
    return json.loads(text) if text else None


class Discord:
    """The few calls needed here; waits when Discord asks for it."""

    def __init__(self, token: str, repo: str, send=http, sleep=time.sleep):
        self.repo, self.send, self.sleep = repo, send, sleep
        self.headers = {"Authorization": f"Bot {token}", "User-Agent": f"DiscordBot (https://github.com/{repo}, 1)"}

    def __call__(self, method: str, path: str, body=None):
        for attempt in range(8):
            try:
                return self.send(method, API + path, self.headers, body)
            except urllib.error.HTTPError as error:
                text = error.read().decode("utf-8", "replace")
                if error.code != 429 and error.code < 500:
                    raise DiscordError(error.code, text[:600]) from None
                try:
                    wait = float(json.loads(text)["retry_after"])
                except (ValueError, KeyError, TypeError):
                    wait = 2.0 ** attempt
                self.sleep(min(wait, 60) + 0.3)
            except (urllib.error.URLError, TimeoutError):
                if method == "POST":    # it may have arrived: posting again would show it twice
                    raise
                self.sleep(2.0 ** attempt)
        raise DiscordError(429, f"no answer to {method} {path.split('/webhooks/')[0]} after 8 attempts")

    def guild(self, wait: int = 0) -> dict:
        """``wait``: how many minutes somebody has to let the bot in."""
        guilds = self("GET", "/users/@me/guilds")
        for _ in range(wait * 6):
            if guilds:
                break
            self.sleep(10)
            guilds = self("GET", "/users/@me/guilds")
        if len(guilds) != 1:
            raise SystemExit(f"The bot must be on exactly one server, it is on {len(guilds)}. "
                             f"This link brings it there: {self.invite()}")
        return self("GET", f"/guilds/{guilds[0]['id']}")

    def invite(self, permissions: int = ADMINISTRATOR) -> str:
        app = self("GET", "/applications/@me")
        return f"https://discord.com/oauth2/authorize?client_id={app['id']}&scope=bot&permissions={permissions}"

    def messages(self, channel: str) -> list[dict]:
        found, before = [], ""
        while True:
            page = self("GET", f"/channels/{channel}/messages?limit=100{before}")
            found += page
            if len(page) < 100:
                return found
            before = f"&before={page[-1]['id']}"


# ---------------------------------------------------------------- setup

def rights(who: str, guild: str, me: str) -> list[dict]:
    """The bot keeps its place in the read-only channels, also when it is no administrator any more."""
    if who == "all":
        return []
    allow, deny = (0, VIEW) if who == "team" else (VIEW | HISTORY, WRITING)
    return [{"id": guild, "type": 0, "allow": str(allow), "deny": str(deny)},
            {"id": me, "type": 1, "allow": str(POSTMAN), "deny": "0"}]


def optional(what: str, step) -> None:
    """Nice to have: a refusal is reported, and the rest goes on."""
    try:
        step()
        print(f"done: {what}")
    except DiscordError as error:
        print(f"::warning::{what}: {error}")


def same(name: str) -> str:
    """Discord may write a name a little differently."""
    return unicodedata.normalize("NFKC", name).casefold().replace(" ", "-")


def furnish(discord: Discord, wait: int = 0) -> None:
    guild = discord.guild(wait)
    gid = guild["id"]
    me = discord("GET", "/users/@me")["id"]
    there = {role["name"] for role in discord("GET", f"/guilds/{gid}/roles")}
    for name, color, apart in (*ROLES, *((language.name, 0, False) for language in LANGUAGES)):
        if name not in there:
            discord("POST", f"/guilds/{gid}/roles", {"name": name, "color": color, "hoist": apart, "permissions": "0"})

    channels = discord("GET", f"/guilds/{gid}/channels")
    if not any(c["name"] == ENGLISH.chat for c in channels):    # the channel every new server comes with
        for channel in channels:
            if channel["type"] == TEXT and channel["name"].lower() in STOCK_TEXT:
                channel.update(discord("PATCH", f"/channels/{channel['id']}", {"name": ENGLISH.chat}))
                break
    categories = {c["name"]: c["id"] for c in channels if c["type"] == CATEGORY}
    places = {}     # (category, name) -> id

    def find(category: str, name: str) -> dict | None:
        """In its category, or where it was before the groups (or on a fresh server)."""
        rooms = [c for c in channels if c["type"] not in (CATEGORY, VOICE)]
        for channel in rooms:
            if channel.get("parent_id") == categories[category] and same(channel["name"]) == same(name):
                return channel
        settled = {categories[c] for c, _ in ROOMS if c in categories}
        old = OLD_NAMES.get((category, name), name)
        return next((c for c in rooms if c["name"] == old and c.get("parent_id") not in settled), None) or next(
            (c for c in rooms if c["name"] == old and old != name), None)

    def place(category: str, name: str, kind: int, who: str, topic: str, tags: tuple) -> None:
        channel = find(category, name)
        if channel is None:
            body = {"name": name, "type": kind, "topic": topic, "parent_id": categories[category],
                    "permission_overwrites": rights(who, gid, me)}
            if tags:
                body["available_tags"] = [{"name": tag} for tag in tags]
                body["default_reaction_emoji"] = {"emoji_name": "👍"}
            channel = discord("POST", f"/guilds/{gid}/channels", body)
            channels.append(channel)
            if channel["name"] != name:
                print(f"::notice::Discord calls {name} {channel['name']}")
        elif channel.get("parent_id") != categories[category] or same(channel["name"]) != same(name):
            channel.update(discord("PATCH", f"/channels/{channel['id']}",
                                   {"name": name, "topic": topic, "parent_id": categories[category]}))
        places[category, name] = channel["id"]

    for category, rooms in ROOMS:
        if category not in categories:
            made = discord("POST", f"/guilds/{gid}/channels", {
                "name": category, "type": CATEGORY,
                "permission_overwrites": rights("team", gid, me) if category == TEAM else []})
            categories[category] = made["id"]
            channels.append(made)
        for room in rooms:
            if room[1] == TEXT:
                place(category, *room)
    rules, team = places[MAIN, ENGLISH.rules], places[TEAM, "team"]

    # forums and announcement channels only exist on community servers
    if "COMMUNITY" not in guild["features"]:
        discord("PATCH", f"/guilds/{gid}", {
            "features": [*guild["features"], "COMMUNITY"], "verification_level": max(1, guild["verification_level"]),
            "explicit_content_filter": 2, "default_message_notifications": 1,
            "rules_channel_id": rules, "public_updates_channel_id": team})
    for category, rooms in ROOMS:
        for room in rooms:
            if room[1] != TEXT:
                place(category, *room)

    ours = {categories[c] for c, _ in ROOMS}
    for channel in channels:
        if channel["type"] == VOICE and channel.get("parent_id") not in ours:
            discord("PATCH", f"/channels/{channel['id']}", {"parent_id": categories[MAIN]})
            channel["parent_id"] = categories[MAIN]
    channels = discord("GET", f"/guilds/{gid}/channels")
    for channel in list(channels):
        if (channel["type"] == CATEGORY and (channel["name"] in OLD_CATEGORIES or channel["name"].lower() in STOCK_CATEGORIES)
                and not any(c.get("parent_id") == channel["id"] for c in channels)):
            discord("DELETE", f"/channels/{channel['id']}")
            channels.remove(channel)
    now = {c["id"]: c.get("position") for c in channels}
    order = [{"id": room, "position": i} for rooms in (
        [categories[c] for c, _ in ROOMS], [places[c, room[0]] for c, rooms in ROOMS for room in rooms])
        for i, room in enumerate(rooms)]
    if any(now[o["id"]] != o["position"] for o in order):
        discord("PATCH", f"/guilds/{gid}/channels", order)

    for language in LANGUAGES:
        channel = places[language.category, language.rules]
        post_rules(discord, channel, me, language, {name: f"<#{places[language.category, getattr(language, name)]}>"
                                                    for name in ("help", "bugs", "ideas")})
    optional("spam protection", lambda: protect(discord, gid, team))
    optional("welcome screen", lambda: discord("PATCH", f"/guilds/{gid}/welcome-screen", {
        "enabled": True, "description": f"Steam Idle Automation: help, ideas and every new version, in {len(LANGUAGES)} languages.",
        "welcome_channels": [{"channel_id": places[MAIN, name], "description": text, "emoji_name": emoji}
                             for name, text, emoji in ((ENGLISH.rules, "Rules", "📜"), (ENGLISH.news, "What is new", "🚀"),
                                                       ("screenshots", "Show your hours", "📸"))]}))
    optional("choice of the language", lambda: welcome(discord, gid, places))
    if not guild.get("icon"):
        icon = base64.b64encode((ROOT / "assets" / "icon.png").read_bytes()).decode("ascii")
        optional("server icon", lambda: discord("PATCH", f"/guilds/{gid}", {"icon": f"data:image/png;base64,{icon}"}))
    invites = [i for i in discord("GET", f"/channels/{rules}/invites") if i.get("max_age") == 0]
    code = (invites or [discord("POST", f"/channels/{rules}/invites", {"max_age": 0, "max_uses": 0})])[0]
    print(f"Now make the bot a postman: {discord.invite(POSTMAN)}")
    print(f"Server ready: https://discord.gg/{code['code']}")


def welcome(discord: Discord, gid: str, places: dict) -> None:
    """Who joins picks languages and devices; channels of other languages stay out of the way."""
    roles = {role["name"]: role["id"] for role in discord("GET", f"/guilds/{gid}/roles")}
    there = {prompt["title"]: prompt for prompt in discord("GET", f"/guilds/{gid}/onboarding")["prompts"]}
    # Discord refuses the whole list for one channel that @everyone (the role with the number of the server) must not see
    hidden = {channel["id"] for channel in discord("GET", f"/guilds/{gid}/channels")
              for rule in channel.get("permission_overwrites") or () if rule["id"] == gid and int(rule["deny"]) & VIEW}

    def prompt(number: int, title: str, kind: int, required: bool, options: list[dict]) -> dict:
        old = there.get(title, {"id": str(number), "options": []})
        ids = {option["title"]: option["id"] for option in old["options"]}
        return {"id": old["id"], "title": title, "type": kind, "single_select": False, "required": required,
                "in_onboarding": True, "options": [{**({"id": ids[o["title"]]} if o["title"] in ids else {}), **o}
                                                   for o in options]}

    languages = [{"title": language.name, "description": None, "emoji_name": language.flag,
                  "role_ids": [roles[language.name]],
                  # everybody sees the English ones anyway
                  "channel_ids": [] if language is ENGLISH else [places[language.category, room[0]] for room in group(language)]}
                 for language in LANGUAGES]
    devices = [{"title": title, "description": text, "emoji_name": emoji, "role_ids": [roles[role]], "channel_ids": []}
               for role, title, text, emoji in (
                   ("Desktop", "Desktop", "Windows, macOS, Linux", "🖥️"), ("Android", "Android", None, "🤖"),
                   ("iPhone", "iPhone", None, "🍏"), ("Tester", "Tester", "I want to try new versions first", "🧪"))]
    discord("PUT", f"/guilds/{gid}/onboarding", {
        "enabled": True, "mode": 1,     # the channels behind the questions count towards what Discord demands
        "default_channel_ids": [channel for (category, _), channel in places.items()
                                if category == MAIN and channel not in hidden],
        "prompts": [prompt(1, "🌍 Your language?", 1, True, languages),     # a list, more than 12 do not fit as buttons
                    prompt(2, "What do you use?", 0, False, devices)]})


def check(discord: Discord) -> None:
    """Changes nothing: what the server looks like, and whether the bot still has all rights."""
    gid = discord.guild()["id"]
    channels = sorted(discord("GET", f"/guilds/{gid}/channels"), key=lambda c: c.get("position", 0))
    kinds = {TEXT: "#", NEWS: "📢", FORUM: "🗂", VOICE: "🔊"}
    for category in [c for c in channels if c["type"] == CATEGORY]:
        rooms = [kinds.get(c["type"], "?") + c["name"] for c in channels if c.get("parent_id") == category["id"]]
        print(f"{category['name']}: {' '.join(rooms)}")
    names = {c["id"]: c["name"] for c in channels}
    there = {(names.get(c.get("parent_id")), same(c["name"])) for c in channels}
    missing = [f"{category}/{room[0]}" for category, rooms in ROOMS for room in rooms if (category, same(room[0])) not in there]
    print(f"missing: {', '.join(missing) or 'nothing'}; channels: {len(channels)}")
    onboarding = discord("GET", f"/guilds/{gid}/onboarding")
    print(f"questions on joining: {'on' if onboarding['enabled'] else 'off'}, "
          + ", ".join(f"{p['title']} ({len(p['options'])})" for p in onboarding["prompts"])
          + f"; for everybody: {' '.join(names.get(i, i) for i in onboarding['default_channel_ids'])}")
    mine = int(discord("GET", "/users/@me/guilds")[0]["permissions"])
    print(f"administrator: {'yes' if mine & ADMINISTRATOR else 'no'} ({mine})")


def post_rules(discord: Discord, channel: str, me: str, language: Language, links: dict[str, str]) -> None:
    text = "\n".join(language.law).format(**links) + f"\nhttps://github.com/{discord.repo}/releases"
    title = f"📜 {language.rules.capitalize()}"
    body = {"embeds": [{"title": title, "description": text, "color": BLUE}], "allowed_mentions": {"parse": []}}
    mine = [m for m in discord.messages(channel) if m["author"]["id"] == me and m["embeds"]]
    if not mine:
        discord("POST", f"/channels/{channel}/messages", body)
    elif [(e.get("title"), e.get("description")) for e in mine[-1]["embeds"]] != [(title, text)]:
        discord("PATCH", f"/channels/{channel}/messages/{mine[-1]['id']}", body)


def protect(discord: Discord, gid: str, team: str) -> None:
    """AutoMod: Discord itself blocks these, day and night."""
    alert = [{"type": 1, "metadata": {}}, {"type": 2, "metadata": {"channel_id": team}}]
    rules = (
        {"name": "Spam", "trigger_type": 3},
        {"name": "Mention spam", "trigger_type": 5, "trigger_metadata": {"mention_total_limit": 5}},
        {"name": "Slurs and sexual content", "trigger_type": 4, "trigger_metadata": {"presets": [2, 3]}})
    there = {rule["trigger_type"] for rule in discord("GET", f"/guilds/{gid}/auto-moderation/rules")}
    for rule in rules:
        if rule["trigger_type"] not in there:
            discord("POST", f"/guilds/{gid}/auto-moderation/rules",
                    {**rule, "event_type": 1, "enabled": True, "actions": alert})


# ---------------------------------------------------------------- change logs

def number(version: str) -> tuple[int, ...]:
    return tuple(int(part) for part in version.split("."))


def finished_versions(repo: str, token: str = "", send=http) -> list[str]:
    """Versions whose release is finished, ascending. A pre-release is still being built, unless a newer one is
    finished: then it stays one because some file could not be built for it."""
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "discord-desk"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    found, page = [], 1
    while True:
        releases = send("GET", f"https://api.github.com/repos/{repo}/releases?per_page=100&page={page}", headers)
        found += [(number(r["tag_name"][1:]), r["prerelease"]) for r in releases
                  if not r["draft"] and re.fullmatch(r"v\d+\.\d+\.\d+", r["tag_name"])]
        if len(releases) < 100:
            newest = max((version for version, building in found if not building), default=())
            return [".".join(map(str, version)) for version, _ in sorted(found) if version <= newest]
        page += 1


@lru_cache(maxsize=100)
def read(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def place(folder: str, name: str) -> str:
    """Where a change log lies: the English ones of the single programs are in docs/."""
    return folder + name if folder or name == LOGS[0][0] else "docs/" + name


@lru_cache(maxsize=None)
def told(path: Path, version: str) -> list[str]:
    return [line for line in section(read(path), version).splitlines() if line.startswith(("### ", "- ", "  "))]


def unwanted(line: str) -> bool:
    """Tests, and everything about cheats (Discord's rule 24)."""
    return line.startswith("- **Tests:**") or "cheat" in line.lower()


def heading(line: str, original: str) -> tuple[str, str, str]:
    """"### Neu – Messenger" -> icon, "Neu", "Messenger"."""
    kind, dash, rest = line[4:].partition(" – ")
    if not dash and not KIND.match(original[4:]) or len(kind) > 25:
        return "🔹", "", line[4:]
    found = KIND.match(original[4:])
    return ICONS[found.group(1).lower()] if found else "🔹", kind.strip(), rest.strip()


def news(version: str, folder: str, repo: str, root: Path = ROOT) -> tuple[str, str]:
    """(headline, text) of a version. A translation leaves out the lines that the English one leaves out."""
    headline, parts, before = "", [], []
    for name, label in LOGS:
        lines, english = told(root / place(folder, name), version), told(root / place("", name), version)
        if [line[:2] for line in lines] != [line[:2] for line in english]:   # a shorter translation (up to v0.3.9)
            heads = [line for line in english if line.startswith("### ")]
            mine = sum(line.startswith("### ") for line in lines)
            heads = iter(heads if len(heads) == mine else [""] * mine)
            english = [next(heads) if line.startswith("### ") else line for line in lines]
        pairs = [(line, original) for line, original in zip(lines, english) if not unwanted(original) and not unwanted(line)]
        if not any(not line.startswith("### ") for line, _ in pairs):
            continue
        if pairs == before:    # both desktop programs got the same: once is enough
            parts[-1] = parts[-1].replace("__\n", f" + {label}__\n", 1)
            continue
        before = pairs
        found = [f"__{label}__"] if label else []
        for line, original in pairs:
            if line.startswith("### "):
                icon, kind, rest = heading(line, original)
                if not parts and not headline and rest and line == pairs[0][0]:
                    headline, rest = rest, ""
                line = f"{icon} " + " – ".join(f"**{word}**" for word in (kind, rest) if word) if kind or rest else ""
            if line:
                found.append(line)
        # links inside the repository
        base = f"https://github.com/{repo}/blob/main/"
        here = posixpath.dirname(place(folder, name))
        parts.append(re.sub(r"\]\((?!https?://)([^)]+)\)", lambda m: f"]({base}{posixpath.normpath(posixpath.join(here, m.group(1)))})",
                            "\n".join(found)))
    return headline, "\n".join(parts)


def short(text: str, room: int = 600) -> str:
    """The first sentence word for word, without the names of files. Only something endless is cut."""
    text = re.sub(r"\s*[(（][^()（）]*`[^()（）]*[)）]", "", text).strip()
    for end in re.finditer(r"(?<=[^\s.]{3})[.!?](?=\s)|[。！？।]", text):
        if end.end() >= 60 and whole(text[:end.end()]):
            text = text[:end.end()]
            break
    if len(text) <= room:
        return text
    cut = text[:room]
    cut = cut[:cut.rfind(" ")] if " " in cut[room // 2:] else cut
    while cut and not whole(cut):    # not in the middle of bold text, code or a link
        cut = cut[:max(cut.rfind(mark) for mark in "*`[")].rstrip("*`[ ")
    return cut.rstrip(" ,;:–-(") + " …"


def whole(text: str) -> bool:
    return not (text.count("**") % 2 or text.replace("**", "").count("*") % 2 or text.count("`") % 2
                or text.count("[") != text.count("]") or text.count("(") != text.count(")"))


def airy(text: str, most: int = 0) -> str:
    """Short points with room between them. After the first six only what they are about; ``most`` leaves out the rest."""
    found, points = [], 0
    for line in text.split("\n"):
        if line.startswith("- "):
            points += 1
            if most and points > most:
                break
            lead = re.match(r"- \*\*(.+?)\*\*[:：]?\s*(.*)", line)
            if not lead:
                found.append(("\n" if points <= 6 else "") + "• " + short(line[2:]))
                continue
            name = re.sub(r"\s*[(（][^()（）]*`[^()（）]*[)）]", "", lead.group(1)).rstrip(":： ")
            rest = short(lead.group(2).lstrip(":： "))
            found.append(f"\n**{name}**\n{rest}" if points <= 6 and rest else ("\n" if points == 7 else "") + f"• {name}")
        elif not line.startswith("  "):    # the details of a point are in the whole text
            if not most:
                found.append("\n" + line)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(found)).strip("\n")


def pieces(text: str, room: int = ROOM) -> list[str]:
    """Cut between lines so that every piece fits; a single line that is too long is cut hard."""
    found = [""]
    for line in text.split("\n"):
        while len(line) > room:
            found.append(line[:room])
            line = line[room:]
        if len(found[-1]) + len(line) + 1 > room:
            found.append("")
        found[-1] += ("\n" if found[-1] else "") + line
    return [piece.strip("\n") for piece in found if piece.strip()]


def embeds(version: str, folder: str, repo: str, root: Path = ROOT, big: bool = False) -> list[dict]:
    """A card: headline, day, short points, and a link to the whole text in the same language."""
    headline, text = news(version, folder, repo, root)
    language = next(language for language in LANGUAGES if language.folder == folder)
    url = f"https://github.com/{repo}/releases/tag/v{version}"
    title = f"{BIG[version]} {headline or 'v' + version}" if big else f"v{version}" + (f" – {headline}" if headline else "")
    if len(title) > 256:
        title = title[:255] + "…"
    body = airy(text, 3 if big else 0) or language.small
    top = bottom = ""
    for name, _ in LOGS:
        found = re.search(rf"^## \[{re.escape(version)}\] – ((\d{{4}})-(\d\d)-(\d\d))", read(root / place(folder, name)), re.M)
        if found:    # Discord writes the day in the reader's own language
            top = f"<t:{int(datetime(*map(int, found.groups()[1:]), 12, tzinfo=timezone.utc).timestamp())}:D>"
        if found and told(root / place(folder, name), version):
            anchor = f"{version.replace('.', '')}--{found.group(1)}"
            bottom = f"[{MORE[folder[10:-1]]}](https://github.com/{repo}/blob/main/{place(folder, name)}#{anchor})"
            break
    parts = pieces(body)
    color = next((color for icon, color in COLORS.items() if icon in text), BLUE)
    cards = [{"title": title if i == 0 else f"v{version} ({i + 1}/{len(parts)})", "url": url, "description": part,
              "color": color} for i, part in enumerate(parts)]
    if top:
        cards[0]["description"] = f"{top}\n\n{cards[0]['description']}"
    if bottom:
        cards[-1]["description"] += f"\n\n{bottom}"
    if big:
        cards = cards[:1]
        cards[0]["footer"] = {"text": f"v{version}"}
    return cards


def announcement(version: str, folder: str, repo: str, root: Path = ROOT) -> list[dict]:
    """The headline and the first three points of a big version."""
    return embeds(version, folder, repo, root, True)


def sample(discord: Discord, versions: list[str], root: Path = ROOT) -> None:
    """Shows in the hidden team channel what versions look like, in German."""
    channels = discord("GET", f"/guilds/{discord.guild()['id']}/channels")
    hidden = {c["id"] for c in channels if c["type"] == CATEGORY and c["name"] == TEAM}
    room = next(c["id"] for c in channels if c["name"] == "team" and c.get("parent_id") in hidden)
    hook = mailbox(discord, room, discord("GET", "/users/@me")["id"])
    for version in versions:
        deliver(discord, hook, version, embeds(version, GERMAN.folder, discord.repo, root))


def post_logs(discord: Discord, versions: list[str], last: int = 0, redo: bool = False, root: Path = ROOT,
              only: str = "") -> int:
    """The change logs, and announcements for the big versions. Returns how many change logs were posted, in all languages. An empty channel gets the newest ``last`` (0 = all); after
    that whatever is newer than the oldest one there. Discord limits every channel by itself, so they run side by side."""
    gid, me = discord.guild()["id"], discord("GET", "/users/@me")["id"]
    channels = discord("GET", f"/guilds/{gid}/channels")
    categories = {c["id"]: c["name"] for c in channels if c["type"] == CATEGORY}
    news_rooms = {(categories.get(c.get("parent_id")), same(c["name"])): c["id"] for c in channels if c["type"] == NEWS}

    def run(language: Language) -> int:
        channel = news_rooms.get((language.category, same(language.news)))
        if channel is None:
            print(f"::notice::no channel {language.news} for {language.name}, run setup first")
            return 0
        count = 0
        if only != "announcements":
            count = post_log(discord, language, channel, me, versions, last, redo, root)
        channel = news_rooms.get((language.category, same(language.announcements)))
        if channel and only != "changelog":
            post_log(discord, language, channel, me, [v for v in versions if v in BIG], 0, redo, root, announcement)
        return count

    with ThreadPoolExecutor(len(LANGUAGES)) as pool:
        return sum(pool.map(run, LANGUAGES))


def version_of(message: dict) -> str:
    """Which version a message is about. Discord hides the cards of webhook messages from the bot (it may not read what others
    write), but not the name of the sender."""
    match = message.get("webhook_id") and re.fullmatch(rf"{SENDER} v(\d+\.\d+\.\d+)", message["author"].get("username") or "")
    match = match or message["embeds"] and re.search(
        r"/releases/tag/v(\d+\.\d+\.\d+)$", message["embeds"][0].get("url") or "")
    return match.group(1) if match else ""


def count(discord: Discord, versions: list[str]) -> bool:
    """Changes nothing: is every version there once, from old to new, in every language?"""
    gid = discord.guild()["id"]
    channels = discord("GET", f"/guilds/{gid}/channels")
    categories = {c["id"]: c["name"] for c in channels if c["type"] == CATEGORY}
    rooms = {(categories.get(c.get("parent_id")), same(c["name"])): c["id"] for c in channels if c["type"] == NEWS}
    fine = True
    for language in LANGUAGES:
        for name, wanted in ((language.news, versions), (language.announcements, [v for v in versions if v in BIG])):
            found = [version_of(m) for m in reversed(discord.messages(rooms[language.category, same(name)])) if version_of(m)]
            right = found == wanted
            fine = fine and right
            missing = [v for v in wanted if v not in found]
            print(f"{language.name}, {name}: {len(found)} of {len(wanted)}, " + (
                "complete and in order" if right else f"NOT RIGHT, missing: {' '.join(missing) or 'nothing'}"))
    return fine


def mailbox(discord: Discord, channel: str, me: str) -> dict:
    """The bot's webhook in a channel. Through it every version has its own sender name, and Discord shows it as a message of its
    own instead of putting everything under one name."""
    for hook in discord("GET", f"/channels/{channel}/webhooks"):
        if hook.get("token") and (hook.get("user") or {}).get("id") == me:
            return hook
    icon = base64.b64encode((ROOT / "assets/icon.png").read_bytes()).decode("ascii")
    return discord("POST", f"/channels/{channel}/webhooks", {"name": SENDER, "avatar": f"data:image/png;base64,{icon}"})


def deliver(discord: Discord, hook: dict, version: str, cards: list[dict]) -> None:
    """One message per version."""
    if sum(len(card["title"]) + len(card["description"]) for card in cards) > 6000:    # Discord's limit for a message
        cards = cards[:1]
    discord("POST", f"/webhooks/{hook['id']}/{hook['token']}?wait=true",
            {"username": f"{SENDER} v{version}", "embeds": cards, "flags": SILENT, "allowed_mentions": {"parse": []}})


def clear(discord: Discord, channel: str, me: tuple[str, ...]) -> None:
    """Takes away the bot's versions, a hundred at once if Discord allows it (nothing older than two weeks, and only for an
    administrator)."""
    mine = [m["id"] for m in discord.messages(channel) if m["author"]["id"] in me and version_of(m)]
    for i in range(0, len(mine), 100):
        some = mine[i:i + 100]
        try:
            if len(some) < 2:
                raise DiscordError(400, "at least two")
            discord("POST", f"/channels/{channel}/messages/bulk-delete", {"messages": some})
        except DiscordError:
            for message in some:
                discord("DELETE", f"/channels/{channel}/messages/{message}")


def post_log(discord: Discord, language: Language, channel: str, me: str, versions: list[str], last: int, redo: bool,
             root: Path, make=embeds) -> int:
    there, total, folder = {}, 0, language.folder
    hook = mailbox(discord, channel, me)
    mine = (me, hook["id"])
    if redo:
        clear(discord, channel, mine)
    # Discord may still name what was deleted a moment ago, so nothing is asked then
    for message in [] if redo else discord.messages(channel):
        version = message["author"]["id"] in mine and version_of(message)
        if version:
            if version in there:    # two releases finished in the same moment and both posted it: the later one goes
                twice = there[version]
                optional(f"took away a second v{version}", lambda: discord("DELETE", f"/channels/{channel}/messages/{twice}"))
            there[version] = message["id"]
    if there:
        oldest = min(map(number, there))
        missing = [v for v in versions if v not in there and number(v) > oldest]
    else:
        missing = versions[-last:]
    # the log of a version that is not in this checkout yet waits for the next run
    known = "".join(read(root / place(folder, name)) for name, _ in LOGS)
    for version in sorted(missing, key=number):
        if f"## [{version}]" not in known:
            print(f"::notice::{language.name}: no change log for v{version}")
            continue
        deliver(discord, hook, version, make(version, folder, discord.repo, root))
        total += 1
        print(f"{language.name}: v{version}")
    return total


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Looks after the project's Discord server.")
    parser.add_argument("job", choices=("invite", "setup", "check", "changelog", "sample"))
    parser.add_argument("versions", nargs="*", help="sample: which versions")
    parser.add_argument("--last", type=int, default=0, help="only the newest N versions if the channel is empty")
    parser.add_argument("--wait", type=int, default=0, help="setup: minutes to wait until the bot is on the server")
    parser.add_argument("--redo", action="store_true", help="delete the bot's change logs and post them again")
    parser.add_argument("--only", choices=("changelog", "announcements"), default="", help="changelog: only one of the two")
    args = parser.parse_args(argv)
    token = os.environ.get("DISCORD_BOT_TOKEN", "").strip()
    if not token:
        print("::notice::no secret DISCORD_BOT_TOKEN, nothing to do")
        return 0
    discord = Discord(token, REPO)
    if args.job == "invite":
        print(f"Bring the bot onto the server, for setup: {discord.invite()}")
        print(f"After setup, make it a postman: {discord.invite(POSTMAN)}")
    elif args.job == "check":
        check(discord)
        count(discord, finished_versions(REPO, os.environ.get("GH_TOKEN", "")))
    elif args.job == "sample":
        sample(discord, args.versions)
    elif args.job == "setup":
        furnish(discord, max(0, args.wait))
    else:
        post_logs(discord, finished_versions(REPO, os.environ.get("GH_TOKEN", "")), max(0, args.last), args.redo,
                  only=args.only)
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
