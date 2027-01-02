"""AI assistants: the Model Context Protocol (MCP) part of the program.

MCP is the open standard that Claude, ChatGPT, Gemini, Cursor, LM Studio and
many other AI apps use to talk to tools. This module speaks it (JSON-RPC 2.0)
and answers with what the phone remote already knows: status, lists, log,
events and the same commands.

* ``ai_server`` serves it over HTTP on ``127.0.0.1`` (Streamable HTTP, ``POST /mcp``).
* ``mcp_stdio`` is the small bridge an AI app starts itself (``--mcp``).

Safety rules, also stated in the answers so the AI can explain them:

* Read-only by default. Commands work only when *Settings → AI assistants →
  Allow control* is on (``control_allowed()`` is asked at every call).
* Unlocking achievements needs ``confirm: true`` – the AI must ask the user first.
* No keys, cookies, pairing codes or other secrets ever leave the program;
  log lines are filtered (``redact``) before they are sent.
"""
from __future__ import annotations

import base64
import copy
import json
import re
import sys
from pathlib import Path
from typing import Any, Callable, Iterable, Optional, Protocol

SERVER_NAME = "steam-idle-automation"
# Newest first. The answer to ``initialize`` repeats the client's version when we know it.
PROTOCOL_VERSIONS = ("2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05")
# v1.5.6: since 2026-07-28 there is no ``initialize`` any more; every request names its version in ``_meta``.
MODERN_VERSIONS = ("2026-07-28",)
META_VERSION = "io.modelcontextprotocol/protocolVersion"
META_CLIENT = "io.modelcontextprotocol/clientInfo"
META_SERVER = "io.modelcontextprotocol/serverInfo"
HEADER_MISMATCH = -32020
UNSUPPORTED_VERSION = -32022
# Results a client may keep for a while (only for this one key holder, never shared).
CACHE_MS = {"server/discover": 60_000, "tools/list": 0, "prompts/list": 3_600_000, "resources/list": 60_000,
            "resources/templates/list": 3_600_000, "resources/read": 0}
LISTS = ("playtime", "achievements", "free")
MAX_ROWS = 50_000         # rows read from one list for searching/statistics
MAX_PAGE = 200            # rows returned by one search call (default of ``ai_max_page``)
MAX_PAGE_LIMIT = 1000     # highest value the user may set
MAX_DOC_CHARS = 40_000    # a help page longer than this is cut
# Languages the help pages are translated into. A language that only has its texts in languages/ gets them in English.
WIKI_LANGS = ("de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi", "id",
             "vi", "th", "bn", "ur", "es-419", "pt-PT", "ms", "cs", "hu", "ro", "sv", "el", "bg", "da", "fi", "nb", "hr", "sk", "lt", "sl", "lv", "et", "ga")

# For a Claude (or any other AI) that has never heard of the program: what it is, can do and must not do.
ABOUT = """# Steam Idle Automation

Steam Idle Automation (short: SIA, as in the commands /sia-reload and /sia-bar) is a free, open-source desktop program (Windows, macOS, Linux) for the user's OWN Steam account. It runs on the user's PC next to the Steam client. "Idling" means: Steam counts a game as running, so its playtime grows, without the game being installed or opened.

## The three modes
- Playtime: idles several games at the same time until each one reaches its goal (for example a number of hours), then takes the next one from the list.
- Achievements: unlocks achievements one after another with pauses in between. Off by default; an unlocked achievement cannot be undone easily.
- Free Packages: finds free Steam packages by filters and adds them to the account slowly, because Steam limits how many are allowed per hour.

## What else it has
Time-left estimates, schedules, filters and rules for large libraries, savegame backups, a remote for the phone, an optional start with the PC, an interface in 41 languages.

## What an AI can do here
- Always, read-only: see the status with time left, search the lists (thousands of games), statistics, find a game, read the log, read the manual (get_help).
- Only if the user allowed control in the program: start and stop modes, start or stop one game, reload the library, change how many games run at once. Starting achievements also needs a clear yes from the user in the conversation.
- Never: Steam password, cookies or keys (the program does not hand them out), buying, trading, playing, other people's accounts.

## How the connection works
The program must be running on the same PC with Settings -> AI assistants -> "Allow AI assistants" on; "Connect Claude" there does the rest. Closing or updating the program only interrupts the connection: it comes back by itself, without restarting Claude.
"""

INSTRUCTIONS = (
    "You are connected to Steam Idle Automation, a desktop program on the user's PC that idles the user's own Steam "
    "games (Steam counts playtime without the game being opened), can unlock achievements and claims free Steam "
    "packages. SIA is its short name; use the full name when you talk about it. Use get_status first. "
    "search_games and library_stats read the big lists (thousands of games) with filters, so you never "
    "need to page through everything yourself. get_help explains how the program works (wiki pages, "
    "41 languages). Commands (start_mode, stop_mode, reload_library, set_playtime_slots, toggle_game) only "
    "work when the user allowed control in the program (Settings -> AI assistants). Never start "
    "achievements without asking the user in this conversation first: unlocked achievements cannot be "
    "undone easily. Answer in the user's language."
)


class McpBridge(Protocol):
    """What the program offers (the phone remote's bridge, see ``remote_server.RemoteBridge``)."""

    def remote_status(self) -> dict: ...
    def remote_list(self, list_name: str, flt: str, query: str, offset: int, limit: int) -> dict: ...
    def remote_log(self, n: int) -> list[str]: ...
    def remote_action(self, action: str, body: dict) -> dict: ...


class ToolError(Exception):
    """A friendly error that goes back to the AI as the tool's answer (``isError``)."""


# -- secrets never leave the program ---------------------------------------------
_REDACTIONS = (
    (re.compile(r"(?i)\b[0-9a-f]{32}\b"), "[hidden-key]"),
    (re.compile(r"(?i)\b(bearer)\s+([^\s,;&\"']{6,})"), r"\1 [hidden]"),                       # Steam Web API key
    (re.compile(r"(?i)(steamLoginSecure|sessionid|access_token|refresh_token|token|password|passwort|secret|cookie|"
                r"authorization|api[_ ]?key)(\s*[=:]\s*)([^\s,;&\"']{6,})"), r"\1\2[hidden]"),
    (re.compile(r"\beyJ[A-Za-z0-9_\-]{5,}\.[A-Za-z0-9_\-]{5,}\.[A-Za-z0-9_\-]{5,}"), "[hidden-token]"),  # JWT
    (re.compile(r"\b[A-Za-z0-9+/_\-]{48,}={0,2}\b"), "[hidden]"),                  # long base64 blobs
)


def redact(text: str) -> str:
    out = str(text)
    for rx, repl in _REDACTIONS:
        out = rx.sub(repl, out)
    return out


# -- help pages (the wiki, bundled with the program) --------------------------------
def docs_dir() -> Optional[Path]:
    here = Path(__file__).resolve().parent
    candidates = [here.parent.parent / "docs" / "wiki"]
    base = getattr(sys, "_MEIPASS", None)
    if base:
        candidates.insert(0, Path(base) / "docs" / "wiki")
    for c in candidates:
        if (c / "Home.md").is_file():
            return c
    return None


def _wiki_pages(folder: Optional[Path]) -> list[str]:
    if folder is None:
        return []
    names = []
    for f in sorted(folder.glob("*.md"), key=lambda p: p.name):  # same order on every system (Windows paths ignore case)
        stem = f.stem
        if stem.startswith("_") or any(stem.startswith(lang + "-") for lang in WIKI_LANGS):
            continue
        names.append(stem)
    return names


def _title_of(path: Path) -> str:
    try:
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("# "):
                return line[2:].strip()
    except OSError:
        pass
    return path.stem.replace("-", " ")


# -- tools -------------------------------------------------------------------------
_LIST_PROP = {"type": "string", "enum": list(LISTS),
              "description": "playtime = games idled for playtime (the whole library), achievements = games with "
                             "achievements, free = free Steam packages the program can claim."}

TOOLS: list[dict] = [
    {
        "name": "get_status",
        "title": "Status overview",
        "description": "Everything the program's overview shows: library size, the three modes (Playtime, "
                       "Achievements, Free Packages) with running/standby, progress, done/open counts and time left, "
                       "plus the games running right now and, as steam_events, the current Steam sale: free items "
                       "earned / in total, end, coming events. Also says whether you may control the program.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
        "annotations": {"readOnlyHint": True, "openWorldHint": False},
    },
    {
        "name": "search_games",
        "title": "Search the big lists",
        "description": "Searches one list (thousands of entries) by name or app ID, state, progress, hours or open "
                       "achievements, sorts, and returns one page. Use total/next_offset to read more pages.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "list": _LIST_PROP,
                "query": {"type": "string", "description": "Part of the name or an app ID. Empty = everything."},
                "state": {"type": "string", "description": "playtime/achievements: running, queued, done, excluded. "
                          "achievements also: open, checked, skipped (tabs). free: waiting, claiming, cooldown, "
                          "claimed, skipped. Empty = all."},
                "min_progress": {"type": "number", "minimum": 0, "maximum": 1, "description": "0.0–1.0"},
                "max_progress": {"type": "number", "minimum": 0, "maximum": 1},
                "min_hours": {"type": "number", "minimum": 0},
                "max_hours": {"type": "number", "minimum": 0},
                "min_open_achievements": {"type": "integer", "minimum": 0},
                "sort_by": {"type": "string", "enum": ["list", "name", "progress", "progress_desc", "hours",
                                                       "hours_desc", "open_achievements", "achievements"],
                            "description": "list = the program's own order (default)."},
                "offset": {"type": "integer", "minimum": 0, "default": 0},
                "limit": {"type": "integer", "minimum": 1, "maximum": MAX_PAGE, "default": 50},
            },
            "required": ["list"],
            "additionalProperties": False,
        },
        "annotations": {"readOnlyHint": True, "openWorldHint": False},
    },
    {
        "name": "find_game",
        "title": "Find one game everywhere",
        "description": "Looks a game up by name or app ID in all three lists at once and returns every hit "
                       "(playtime, achievements and free-package state).",
        "inputSchema": {"type": "object",
                        "properties": {"query": {"type": "string", "minLength": 1},
                                       "limit": {"type": "integer", "minimum": 1, "maximum": 50, "default": 10}},
                        "required": ["query"], "additionalProperties": False},
        "annotations": {"readOnlyHint": True, "openWorldHint": False},
    },
    {
        "name": "library_stats",
        "title": "Statistics of a list",
        "description": "Counts and sums over a whole list without reading it page by page: entries per state, "
                       "total and average hours, achievements unlocked/total, games closest to done.",
        "inputSchema": {"type": "object", "properties": {"list": _LIST_PROP,
                                                         "top": {"type": "integer", "minimum": 0, "maximum": 50,
                                                                 "default": 10}},
                        "required": ["list"], "additionalProperties": False},
        "annotations": {"readOnlyHint": True, "openWorldHint": False},
    },
    {
        "name": "get_log",
        "title": "Read the log",
        "description": "The newest lines of the program's log, newest first. Secrets are filtered out.",
        "inputSchema": {"type": "object", "properties": {"lines": {"type": "integer", "minimum": 1, "maximum": 1000,
                                                                   "default": 100},
                                                         "contains": {"type": "string",
                                                                      "description": "Only lines containing this text."}},
                        "additionalProperties": False},
        "annotations": {"readOnlyHint": True, "openWorldHint": False},
    },
    {
        "name": "get_events",
        "title": "What happened",
        "description": "Events since a sequence number: runs started/finished/stopped, standby, a game reached its "
                       "target, free packages added. Start with since=0 and pass the highest seq next time.",
        "inputSchema": {"type": "object", "properties": {"since": {"type": "integer", "minimum": 0, "default": 0}},
                        "additionalProperties": False},
        "annotations": {"readOnlyHint": True, "openWorldHint": False},
    },
    {
        "name": "get_help",
        "title": "How the program works",
        "description": "The program's manual (wiki). Without a topic: the list of pages. With a topic (e.g. "
                       "Playtime, Achievements, Free-Packages, Phone-Remote, AI-Assistants, Settings-Reference, FAQ): "
                       "that page. Use it to answer questions about how something works or what a setting does.",
        "inputSchema": {"type": "object",
                        "properties": {"topic": {"type": "string"},
                                       "language": {"type": "string", "description": "en (default), de, fr, es, it, "
                                                    "pt-BR, nl, pl, ru, uk, tr, ja, zh-CN, zh-TW, ko, ar, hi, id, vi, th, bn, ur, es-419, pt-PT, ms, cs, hu, ro, sv, el, bg, da, fi, nb, hr, sk, lt, sl, lv, et, ga"}},
                        "additionalProperties": False},
        "annotations": {"readOnlyHint": True, "openWorldHint": False},
    },
    {
        "name": "start_mode",
        "title": "Start a mode",
        "description": "Starts Playtime, Achievements or Free Packages. Needs 'Allow control' in the program. "
                       "Achievements unlock real achievements on the user's Steam account: ask the user first and "
                       "only then send confirm=true.",
        "inputSchema": {"type": "object",
                        "properties": {"mode": {"type": "string", "enum": list(LISTS),
                                                "description": "free = Free Packages"},
                                       "confirm": {"type": "boolean",
                                                   "description": "Required true for achievements, after the user said yes."}},
                        "required": ["mode"], "additionalProperties": False},
        "annotations": {"readOnlyHint": False, "destructiveHint": True, "idempotentHint": True, "openWorldHint": True},
    },
    {
        "name": "stop_mode",
        "title": "Stop a mode",
        "description": "Stops Playtime, Achievements or Free Packages (progress is kept). Needs 'Allow control'.",
        "inputSchema": {"type": "object", "properties": {"mode": {"type": "string", "enum": list(LISTS)}},
                        "required": ["mode"], "additionalProperties": False},
        "annotations": {"readOnlyHint": False, "destructiveHint": False, "idempotentHint": True, "openWorldHint": False},
    },
    {
        "name": "reload_library",
        "title": "Reload the library",
        "description": "Loads the Steam library again (new games, new playtime). Needs 'Allow control'.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
        "annotations": {"readOnlyHint": False, "destructiveHint": False, "idempotentHint": True, "openWorldHint": True},
    },
    {
        "name": "set_playtime_slots",
        "title": "Games at once",
        "description": "How many games Playtime idles at the same time (1–32). Needs 'Allow control'.",
        "inputSchema": {"type": "object", "properties": {"value": {"type": "integer", "minimum": 1, "maximum": 32}},
                        "required": ["value"], "additionalProperties": False},
        "annotations": {"readOnlyHint": False, "destructiveHint": False, "idempotentHint": True, "openWorldHint": False},
    },
    {
        "name": "toggle_game",
        "title": "Start or stop one game",
        "description": "Starts one game for playtime, or stops it when it is running. Needs 'Allow control'.",
        "inputSchema": {"type": "object", "properties": {"appid": {"type": "integer", "minimum": 1}},
                        "required": ["appid"], "additionalProperties": False},
        "annotations": {"readOnlyHint": False, "destructiveHint": False, "idempotentHint": False, "openWorldHint": True},
    },
]
CONTROL_TOOLS = {"start_mode", "stop_mode", "reload_library", "set_playtime_slots", "toggle_game"}

CONTROL_OFF = ("Control is turned off. The user can allow it in Steam Idle Automation: Settings -> "
               "AI assistants -> 'Allow control (start and stop)'. Reading works without it.")
APP_OFFLINE = ("Steam Idle Automation is not reachable. Start the program and turn on Settings -> "
               "AI assistants -> 'Allow AI assistants'.")


TOOL_BLOCKED = ("The user has turned off the tool '{name}'. It can be allowed again in Steam Idle Automation: "
                "Settings -> AI assistants -> Advanced.")


def modern_version(msg: Any) -> Optional[str]:
    """The protocol version a request names in ``_meta`` (2026-07-28 and later), None for older clients."""
    params = msg.get("params") if isinstance(msg, dict) else None
    meta = params.get("_meta") if isinstance(params, dict) else None
    if isinstance(meta, dict) and META_VERSION in meta:
        return str(meta[META_VERSION])
    return None


def _num(value: Any, default: float = 0.0) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def _open_ach(row: dict) -> int:
    total = int(_num(row.get("ach_total"), -1))
    return max(0, total - int(_num(row.get("ach_unlocked")))) if total > 0 else 0


def _state_of(list_name: str, row: dict) -> str:
    return str(row.get("state") or "")


class McpCore:
    """Answers MCP JSON-RPC messages. Thread-safe as long as the bridge is."""

    def __init__(self, bridge: Optional[McpBridge], *, version: str,
                 control_allowed: Callable[[], bool] = lambda: False,
                 events: Optional[Callable[[int], dict]] = None,
                 docs: Optional[Path] = None, offline_message: str = APP_OFFLINE,
                 blocked: Callable[[], Iterable[str]] = lambda: (),
                 max_page: Callable[[], int] = lambda: MAX_PAGE,
                 language: Callable[[], str] = lambda: "en") -> None:
        self.bridge = bridge
        self.version = version
        self.control_allowed = control_allowed
        self.events = events
        self.docs = docs if docs is not None else docs_dir()
        self.offline_message = offline_message
        self.blocked = blocked
        self.max_page = max_page
        self.language = language

    def _page_limit(self) -> int:
        return max(10, min(int(self.max_page()), MAX_PAGE_LIMIT))

    def _tools(self) -> list[dict]:
        """The tools the user has not turned off, with the user's page size."""
        off = set(self.blocked())
        out = [copy.deepcopy(t) for t in TOOLS if t["name"] not in off]
        for t in out:
            if t["name"] == "search_games":
                limit = t["inputSchema"]["properties"]["limit"]
                limit["maximum"] = self._page_limit()
                limit["default"] = min(limit["default"], self._page_limit())
        return out

    # -- JSON-RPC --------------------------------------------------------------------
    def handle(self, msg: Any) -> Optional[dict]:
        """One message in, one answer out (``None`` for notifications and answers)."""
        if not isinstance(msg, dict) or msg.get("jsonrpc") != "2.0":
            return _error(None, -32600, "invalid request")
        if "method" not in msg:
            return None  # an answer from the client (we never ask): nothing to do
        mid = msg.get("id")
        is_note = "id" not in msg
        method = str(msg.get("method") or "")
        params = msg.get("params") if isinstance(msg.get("params"), dict) else {}
        modern = modern_version(msg)
        if modern is not None and modern not in MODERN_VERSIONS:
            return None if is_note else _error(mid, UNSUPPORTED_VERSION, "Unsupported protocol version", {
                "supported": [*MODERN_VERSIONS, *PROTOCOL_VERSIONS], "requested": modern})
        try:
            if modern is not None and method in ("initialize", "ping", "logging/setLevel"):
                raise _RpcError(-32601, f"method not found: {method}")
            result = self._dispatch(method, params)
        except _RpcError as exc:
            code = -32602 if modern is not None and exc.code == -32002 else exc.code
            return None if is_note else _error(mid, code, exc.message)
        except Exception:  # noqa: BLE001 - never leak details (paths) to the client
            return None if is_note else _error(mid, -32603, "internal error")
        if is_note:
            return None
        if modern is not None or method == "server/discover":
            result = {**result, "resultType": "complete", "_meta": {META_SERVER: self._server_info()}}
            if method in CACHE_MS:
                result["ttlMs"] = CACHE_MS[method]
                result["cacheScope"] = "private"
        return {"jsonrpc": "2.0", "id": mid, "result": result}

    def handle_payload(self, payload: Any) -> Any:
        """A single message or a batch (list) – answers in the same shape, ``None`` if nothing to send."""
        if isinstance(payload, list):
            out = [r for r in (self.handle(m) for m in payload) if r is not None]
            return out or None
        return self.handle(payload)

    def _server_info(self) -> dict:
        return {"name": SERVER_NAME, "title": "Steam Idle Automation", "version": self.version}

    def _dispatch(self, method: str, params: dict) -> Any:
        if method == "server/discover":
            return {"supportedVersions": list(MODERN_VERSIONS),
                    "capabilities": {"tools": {}, "resources": {}, "prompts": {}}, "instructions": INSTRUCTIONS}
        if method == "initialize":
            asked = str(params.get("protocolVersion") or "")
            return {
                "protocolVersion": asked if asked in PROTOCOL_VERSIONS else PROTOCOL_VERSIONS[0],
                "capabilities": {"tools": {"listChanged": False}, "resources": {"listChanged": False},
                                 "prompts": {"listChanged": False}},
                "serverInfo": self._server_info(),
                "instructions": INSTRUCTIONS,
            }
        if method in ("notifications/initialized", "notifications/cancelled", "ping"):
            return {}
        if method == "tools/list":
            return {"tools": self._tools()}
        if method == "tools/call":
            name = str(params.get("name") or "")
            args = params.get("arguments") if isinstance(params.get("arguments"), dict) else {}
            if name not in {t["name"] for t in TOOLS}:
                raise _RpcError(-32602, f"unknown tool: {name}")
            try:
                data = self.call_tool(name, args)
            except ToolError as exc:
                return {"content": [{"type": "text", "text": str(exc)}], "isError": True}
            except (ConnectionError, TimeoutError, OSError):
                return {"content": [{"type": "text", "text": self.offline_message}], "isError": True}
            text = data if isinstance(data, str) else json.dumps(data, ensure_ascii=False, indent=1)
            return {"content": [{"type": "text", "text": text}], "isError": False}
        if method == "resources/list":
            return {"resources": self._resources()}
        if method == "resources/templates/list":
            return {"resourceTemplates": [{"uriTemplate": "sia://help/{language}/{page}", "name": "help page",
                                           "description": "A manual page in a language (en, de, fr, …).",
                                           "mimeType": "text/markdown"}]}
        if method == "resources/read":
            return self._read_resource(str(params.get("uri") or ""))
        if method == "prompts/list":
            return {"prompts": PROMPTS}
        if method == "prompts/get":
            return self._prompt(str(params.get("name") or ""))
        if method == "logging/setLevel":
            return {}
        raise _RpcError(-32601, f"method not found: {method}")

    # -- tools -----------------------------------------------------------------------
    def _need_bridge(self) -> McpBridge:
        if self.bridge is None:
            raise ToolError(self.offline_message)
        return self.bridge

    def _rows(self, list_name: str, query: str = "", flt: str = "all") -> list[dict]:
        if list_name not in LISTS:
            raise ToolError(f"unknown list '{list_name}', use one of: {', '.join(LISTS)}")
        res = self._need_bridge().remote_list(list_name, flt or "all", query or "", 0, MAX_ROWS)
        return list(res.get("items") or [])

    def call_tool(self, name: str, args: dict) -> Any:
        if name in set(self.blocked()):
            raise ToolError(TOOL_BLOCKED.format(name=name))
        if name in CONTROL_TOOLS and not self.control_allowed():
            raise ToolError(CONTROL_OFF)
        fn = getattr(self, "_tool_" + name)
        return fn(args)

    def _tool_get_status(self, _args: dict) -> dict:
        status = dict(self._need_bridge().remote_status())
        status["ai_control_allowed"] = bool(self.control_allowed())
        status["program_version"] = self.version
        status["language"] = self.language()
        return status

    def _tool_search_games(self, args: dict) -> dict:
        list_name = str(args.get("list") or "playtime")
        rows = self._rows(list_name, str(args.get("query") or ""))
        state = str(args.get("state") or "").strip().lower()
        if state:
            if list_name == "achievements":  # tabs (open/done/checked/skipped) or run state
                rows = [r for r in rows if str(r.get("ach_tab") or "") == state or _state_of(list_name, r) == state]
            else:
                rows = [r for r in rows if _state_of(list_name, r) == state]
        if "min_progress" in args:
            rows = [r for r in rows if _num(r.get("progress")) >= _num(args["min_progress"])]
        if "max_progress" in args:
            rows = [r for r in rows if _num(r.get("progress")) <= _num(args["max_progress"])]
        if "min_hours" in args:
            rows = [r for r in rows if _num(r.get("hours")) >= _num(args["min_hours"])]
        if "max_hours" in args:
            rows = [r for r in rows if _num(r.get("hours")) <= _num(args["max_hours"])]
        if "min_open_achievements" in args:
            rows = [r for r in rows if _open_ach(r) >= int(_num(args["min_open_achievements"]))]
        sort_by = str(args.get("sort_by") or "list")
        keys: dict[str, tuple[Callable[[dict], Any], bool]] = {
            "name": (lambda r: str(r.get("name") or "").lower(), False),
            "progress": (lambda r: _num(r.get("progress")), False),
            "progress_desc": (lambda r: _num(r.get("progress")), True),
            "hours": (lambda r: _num(r.get("hours")), False),
            "hours_desc": (lambda r: _num(r.get("hours")), True),
            "open_achievements": (_open_ach, True),
            "achievements": (lambda r: _num(r.get("ach_total") or r.get("achievements")), True),
        }
        if sort_by in keys:
            key, rev = keys[sort_by]
            rows.sort(key=key, reverse=rev)
        offset = max(0, int(_num(args.get("offset"), 0)))
        limit = max(1, min(int(_num(args.get("limit"), 50)), self._page_limit()))
        items = rows[offset:offset + limit]
        nxt = offset + limit if offset + limit < len(rows) else None
        return {"list": list_name, "total": len(rows), "offset": offset, "count": len(items),
                "next_offset": nxt, "items": items}

    def _tool_find_game(self, args: dict) -> dict:
        query = str(args.get("query") or "").strip()
        if not query:
            raise ToolError("query is empty")
        limit = max(1, min(int(_num(args.get("limit"), 10)), 50))
        out: dict[str, Any] = {"query": query}
        for name in LISTS:
            rows = self._rows(name, query)
            exact = [r for r in rows if str(r.get("appid")) == query or str(r.get("name") or "").lower() == query.lower()]
            rest = [r for r in rows if r not in exact]
            out[name] = {"total": len(rows), "items": (exact + rest)[:limit]}
        return out

    def _tool_library_stats(self, args: dict) -> dict:
        list_name = str(args.get("list") or "playtime")
        rows = self._rows(list_name)
        top = max(0, min(int(_num(args.get("top"), 10)), 50))
        states: dict[str, int] = {}
        for r in rows:
            st = _state_of(list_name, r) or "unknown"
            states[st] = states.get(st, 0) + 1
        out: dict[str, Any] = {"list": list_name, "total": len(rows), "by_state": states}
        if list_name == "free":
            with_ach = [r for r in rows if int(_num(r.get("achievements"))) > 0]
            out["with_achievements"] = len(with_ach)
            out["achievements_total"] = int(sum(_num(r.get("achievements")) for r in rows))
            return out
        hours = [_num(r.get("hours")) for r in rows]
        out["hours_total"] = round(sum(hours), 1)
        out["hours_average"] = round(sum(hours) / len(hours), 2) if hours else 0.0
        known = [r for r in rows if int(_num(r.get("ach_total"), -1)) > 0]
        out["achievements_unlocked"] = int(sum(_num(r.get("ach_unlocked")) for r in known))
        out["achievements_total"] = int(sum(_num(r.get("ach_total")) for r in known))
        out["games_with_achievements"] = len(known)
        if list_name == "achievements":
            tabs: dict[str, int] = {}
            for r in rows:
                tab = str(r.get("ach_tab") or "unknown")
                tabs[tab] = tabs.get(tab, 0) + 1
            out["by_tab"] = tabs
        if top:
            unfinished = [r for r in rows if _num(r.get("progress")) < 1.0 and _state_of(list_name, r) != "excluded"]
            unfinished.sort(key=lambda r: -_num(r.get("progress")))
            out["closest_to_done"] = [{"appid": r.get("appid"), "name": r.get("name"),
                                       "progress": round(_num(r.get("progress")), 3), "hours": r.get("hours"),
                                       "open_achievements": _open_ach(r)} for r in unfinished[:top]]
        return out

    def _tool_get_log(self, args: dict) -> dict:
        n = max(1, min(int(_num(args.get("lines"), 100)), 1000))
        lines = [redact(x) for x in self._need_bridge().remote_log(1000 if args.get("contains") else n)]
        needle = str(args.get("contains") or "").lower()
        if needle:
            lines = [x for x in lines if needle in x.lower()][:n]
        return {"lines": lines}

    def _tool_get_events(self, args: dict) -> dict:
        if self.events is None:
            raise ToolError(self.offline_message)
        return self.events(max(0, int(_num(args.get("since"), 0))))

    def _tool_get_help(self, args: dict) -> Any:
        if self.docs is None:
            raise ToolError("The manual is not bundled with this copy. Online: "
                            "https://github.com/Rheinwolf/steam-idle-automation/wiki")
        pages = _wiki_pages(self.docs)
        topic = str(args.get("topic") or "").strip()
        lang = str(args.get("language") or "en").strip()
        if not topic:
            return {"pages": [{"topic": p, "title": _title_of(self.docs / f"{p}.md")} for p in pages],
                    "languages": ["en", *WIKI_LANGS],
                    "online": "https://github.com/Rheinwolf/steam-idle-automation/wiki"}
        match = next((p for p in pages if p.lower() == topic.lower().replace(" ", "-")), None)
        if match is None:
            low = topic.lower()
            match = next((p for p in pages if low in p.lower()), None)
        if match is None:
            raise ToolError(f"No page '{topic}'. Pages: {', '.join(pages)}")
        return self._page_text(match, lang)

    def _page_text(self, page: str, lang: str) -> str:
        assert self.docs is not None
        f = self.docs / (f"{page}.md" if lang in ("", "en") else f"{lang}-{page}.md")
        if not f.is_file():
            f = self.docs / f"{page}.md"
        text = f.read_text(encoding="utf-8")
        return text if len(text) <= MAX_DOC_CHARS else text[:MAX_DOC_CHARS] + "\n\n[…]"

    def _action(self, action: str, body: Optional[dict] = None) -> dict:
        res = self._need_bridge().remote_action(action, {"action": action, **(body or {})})
        if res.get("ok") is False:
            err = str(res.get("error") or "failed")
            if err == "confirm required":
                err = ("Achievements need confirm=true. Ask the user first: unlocked achievements cannot be "
                       "undone easily.")
            raise ToolError(redact(err))
        return {"ok": True, "message": redact(str(res.get("message") or "ok"))}

    def _tool_start_mode(self, args: dict) -> dict:
        mode = str(args.get("mode") or "")
        if mode not in LISTS:
            raise ToolError("mode must be playtime, achievements or free")
        body = {"confirm": True} if mode == "achievements" and args.get("confirm") is True else {}
        return self._action(f"{mode}_start", body)

    def _tool_stop_mode(self, args: dict) -> dict:
        mode = str(args.get("mode") or "")
        if mode not in LISTS:
            raise ToolError("mode must be playtime, achievements or free")
        return self._action(f"{mode}_stop")

    def _tool_reload_library(self, _args: dict) -> dict:
        return self._action("library_reload")

    def _tool_set_playtime_slots(self, args: dict) -> dict:
        value = int(_num(args.get("value"), 0))
        if not 1 <= value <= 32:
            raise ToolError("value must be 1–32")
        return self._action("set_playtime_slots", {"value": value})

    def _tool_toggle_game(self, args: dict) -> dict:
        appid = int(_num(args.get("appid"), 0))
        if appid <= 0:
            raise ToolError("appid must be a positive number")
        return self._action("game_toggle", {"appid": appid})

    # -- resources & prompts --------------------------------------------------------
    def _resources(self) -> list[dict]:
        off = set(self.blocked())
        out = [] if "get_status" in off else [
            {"uri": "sia://status", "name": "status", "title": "Live status",
             "description": "The current overview as JSON.", "mimeType": "application/json"}]
        if self.docs is not None and "get_help" not in off:
            for p in _wiki_pages(self.docs):
                out.append({"uri": f"sia://help/en/{p}", "name": p, "title": _title_of(self.docs / f"{p}.md"),
                            "description": "Manual page (English; other languages: sia://help/<lang>/<page>).",
                            "mimeType": "text/markdown"})
        return out

    def _read_resource(self, uri: str) -> dict:
        if uri == "sia://status":
            try:  # through call_tool: a turned-off tool is not readable this way either
                text = json.dumps(self.call_tool("get_status", {}), ensure_ascii=False, indent=1)
            except ToolError as exc:
                text = json.dumps({"error": str(exc)})
            except (ConnectionError, TimeoutError, OSError):
                text = json.dumps({"error": self.offline_message})
            return {"contents": [{"uri": uri, "mimeType": "application/json", "text": text}]}
        m = re.fullmatch(r"sia://help/([A-Za-z\-]+)/([A-Za-z0-9\-]+)", uri)
        if m and self.docs is not None and "get_help" not in set(self.blocked()) and m.group(2) in _wiki_pages(self.docs):
            return {"contents": [{"uri": uri, "mimeType": "text/markdown",
                                  "text": self._page_text(m.group(2), m.group(1))}]}
        raise _RpcError(-32002, f"resource not found: {uri}")

    def _prompt(self, name: str) -> dict:
        p = next((x for x in PROMPTS if x["name"] == name), None)
        if p is None:
            raise _RpcError(-32602, f"unknown prompt: {name}")
        return {"description": p["description"],
                "messages": [{"role": "user", "content": {"type": "text", "text": PROMPT_TEXTS[name]}}]}


PROMPTS = [
    {"name": "status_report", "title": "Status report",
     "description": "A short, friendly report: what runs, how far each mode is, when it will be done."},
    {"name": "what_next", "title": "What should I do next?",
     "description": "Looks at the lists and suggests the next sensible step (read-only)."},
]
PROMPT_TEXTS = {
    "status_report": "Use get_status and library_stats (playtime) of Steam Idle Automation and give me a short "
                     "report: what is running, progress of Playtime, Achievements and Free Packages, time left, "
                     "and the five games closest to done.",
    "what_next": "Look at Steam Idle Automation (get_status, library_stats for every list, get_log with 50 lines) "
                 "and suggest what I should do next. Do not start or stop anything.",
}


class _RpcError(Exception):
    def __init__(self, code: int, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message


def _error(mid: Any, code: int, message: str, data: Any = None) -> dict:
    err: dict = {"code": code, "message": message}
    if data is not None:
        err["data"] = data
    return {"jsonrpc": "2.0", "id": mid, "error": err}


# -- HTTP headers of the 2026-07-28 protocol (they repeat parts of the body) -------------
_NAMED = {"tools/call": "name", "prompts/get": "name", "resources/read": "uri"}


def _header_text(value: str) -> str:
    """Plain ASCII as it is, everything else as the protocol's ``=?base64?…?=``."""
    plain = all(0x20 <= ord(c) <= 0x7E for c in value) and value == value.strip()
    if plain and not (value.startswith("=?base64?") and value.endswith("?=")):
        return value
    return "=?base64?" + base64.b64encode(value.encode("utf-8")).decode("ascii") + "?="


def _header_value(value: str) -> Optional[str]:
    if value.startswith("=?base64?") and value.endswith("?="):
        try:
            return base64.b64decode(value[9:-2], validate=True).decode("utf-8")
        except (ValueError, UnicodeDecodeError):
            return None
    return value


def request_headers(msg: Any) -> dict[str, str]:
    """The headers a 2026-07-28 request needs over HTTP; empty for older messages."""
    version = modern_version(msg)
    if version is None:
        return {}
    method = str(msg.get("method") or "")
    out = {"MCP-Protocol-Version": _header_text(version), "Mcp-Method": _header_text(method)}
    if method in _NAMED:
        out["Mcp-Name"] = _header_text(str(msg["params"].get(_NAMED[method]) or ""))
    return out


def header_problem(msg: Any, get: Callable[[str], Optional[str]]) -> Optional[dict]:
    """JSON-RPC error when the headers of a 2026-07-28 request do not repeat its body, else None.
    ``get`` returns a request header or None."""
    version = modern_version(msg)
    if version is None:
        return None
    method = str(msg.get("method") or "")
    want = {"MCP-Protocol-Version": version, "Mcp-Method": method}
    if method in _NAMED:
        want["Mcp-Name"] = str(msg["params"].get(_NAMED[method]) or "")
    for name, body in want.items():
        given = get(name)
        if given is None or _header_value(given.strip()) != body:
            return _error(msg.get("id"), HEADER_MISMATCH,
                          f"Header mismatch: {name} is missing or does not match the body")
    return None


def http_status(msg: Any, answer: Any) -> int:
    """HTTP status of an answer: 2026-07-28 wants 400/404 for some errors, older clients always 200."""
    if modern_version(msg) is None or not isinstance(answer, dict):
        return 200
    code = (answer.get("error") or {}).get("code")
    return {UNSUPPORTED_VERSION: 400, HEADER_MISMATCH: 400, -32601: 404}.get(code, 200)


def tool_names(read_only: Optional[bool] = None) -> Iterable[str]:
    for t in TOOLS:
        if read_only is None or (t["name"] not in CONTROL_TOOLS) == read_only:
            yield t["name"]
