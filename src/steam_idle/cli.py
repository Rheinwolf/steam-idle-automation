"""The command line (v1.5.5): start, stop and watch Steam Idle Automation without its window.

    steam-idle status                 what runs right now (window or server mode)
    steam-idle start playtime         start in the running program
    steam-idle stop all               stop in the running program
    steam-idle serve                  run without a window until Ctrl+C / "quit"
    steam-idle check                  is everything there? (Steam, login, data folder)

From source: ``PYTHONPATH=src python -m steam_idle.cli status``. Packaged programs:
``SteamIdleAutomation.exe --cli status`` or the ``steam-idle.cmd`` next to it.

The output is English on purpose: like git or docker, scripts read it. With
``--json`` it is a machine-readable object. Exit codes are listed in EXIT_HELP.
"""
from __future__ import annotations

import argparse
import dataclasses
import getpass
import json
import os
import shutil
import signal
import subprocess
import sys
import time
from typing import Any, Optional

from . import __version__, config as cfg, env_paths, folder_desk, plans, playlists, version_back
from .secret_box import SECRET_KEYS

EXIT_OK, EXIT_FAILED, EXIT_USAGE, EXIT_NOT_RUNNING, EXIT_STEAM, EXIT_BUSY = 0, 1, 2, 3, 4, 5
EXIT_HELP = """exit codes:
  0  done
  1  the program refused or an error happened
  2  wrong command line
  3  neither the window nor the server mode is running
  4  Steam is not there or nobody is logged in
  5  the program is already running
"""
NOT_RUNNING_TEXT = "Steam Idle Automation is not running. Start the window, or run: steam-idle serve"


def out(text: str = "") -> None:
    if sys.stdout is None:
        return
    try:
        print(text, flush=True)
    except (OSError, ValueError):
        pass


def err(text: str) -> None:
    if sys.stderr is not None:
        try:
            print(text, file=sys.stderr, flush=True)
        except (OSError, ValueError):
            pass


def _json(data: Any) -> None:
    out(json.dumps(data, ensure_ascii=False, indent=2))


# -- talking to the running program ---------------------------------------------------------------
def _client():
    from .control import ControlClient, NotRunning
    try:
        client = ControlClient()
        client.call("ping", timeout=8.0)
        return client
    except NotRunning:
        return None


def _call(cmd: str, body: Optional[dict] = None) -> tuple[int, dict]:
    from .control import NotRunning
    client = _client()
    if client is None:
        return EXIT_NOT_RUNNING, {"ok": False, "error": NOT_RUNNING_TEXT}
    try:
        answer = client.call(cmd, body)
    except NotRunning:
        return EXIT_NOT_RUNNING, {"ok": False, "error": NOT_RUNNING_TEXT}
    return (EXIT_OK if answer.get("ok", True) else EXIT_FAILED), answer


def _report(code: int, answer: dict, as_json: bool, text: str = "") -> int:
    if as_json:
        _json(answer)
    elif code != EXIT_OK:
        err(str(answer.get("error") or "failed"))
    else:
        out(text or str(answer.get("message") or "ok"))
    return code


def _duration(seconds: float) -> str:
    minutes = int(seconds // 60)
    days, minutes = divmod(minutes, 1440)
    hours, minutes = divmod(minutes, 60)
    return (f"{days} d " if days else "") + (f"{hours} h " if hours or days else "") + f"{minutes} min"


def format_status(answer: dict) -> str:
    app, st = answer["app"], answer["status"]
    p, a, lib, srv = st["playtime"], st["achievements"], st["library"], st.get("server") or {}
    kind = "server mode" if app["kind"] == "server" else "window"
    lines = [f"Steam Idle Automation {app['version']} ({kind}, running for "
             f"{_duration(max(0, time.time() - app['started']))})"]
    library = "loading …" if lib["loading"] and not lib["total"] else f"{lib['total']} titles"
    lines.append(f"  Library       {library}")

    def mode(on: bool, data: dict, text: str) -> str:
        if not on:
            return f"off · {text}"
        state = "waiting for new games" if data["standby"] else f"{data['active']} running of {data['slots']} slots"
        return f"ON · {state} · {text} · left {data['eta']}" + (f" ({data['eta_sub']})" if data["eta_sub"] else "")

    lines.append("  Playtime      " + mode(p["running"], p, f"{p['done']}/{p['total']} games done "
                                                            f"({p['progress'] * 100:.1f} %)"))
    lines.append("  Achievements  " + mode(a["running"], a, f"{a['unlocked']}/{a['total']} unlocked, "
                                                            f"{a['open_games']} games open"))
    free = st.get("free") or {}
    if free.get("running"):
        lines.append(f"  Free packages ON · {free['claimed_session']} claimed, {free['waiting']} waiting")
    if srv:
        from .steam_state import TEXTS
        lines.append(f"  Steam         {TEXTS.get(srv['steam'], srv['steam'])}")
        notes = []
        if srv["starting"]:
            notes.append("about to start: " + ", ".join(srv["starting"]))
        if srv["own_play"]:
            notes.append("paused while you play yourself")
        if srv.get("other_device"):
            notes.append("paused while you play on another device: " + ", ".join(srv["other_device"]))
        if srv.get("downloads"):
            notes.append("paused so that Steam can download")
        if srv["schedule_paused"]:
            notes.append("paused by the schedule: " + ", ".join(srv["schedule_paused"]))
        lines += [f"  Note          {n}" for n in notes]
    for g in st["active"][:40]:
        value = (f"{g['ach_unlocked']}/{g['ach_total']} achievements" if g["mode"] == "achievements" else
                 f"{g['hours']:.1f} h" + (f" of {g['target_hours']:.1f} h" if g["target_hours"] else ""))
        lines.append(f"    ▶ {g['appid']:>8}  {g['name'][:44]:<44}  {value}")
    if len(st["active"]) > 40:
        lines.append(f"    … and {len(st['active']) - 40} more")
    return "\n".join(lines)


def cmd_status(args) -> int:
    while True:
        code, answer = _call("status")
        if args.watch and not args.json and sys.stdout is not None and sys.stdout.isatty():
            out("\033[2J\033[H" + time.strftime("%H:%M:%S"))
        _report(code, answer, args.json, format_status(answer) if code == EXIT_OK else "")
        if args.watch is None or code == EXIT_NOT_RUNNING:
            return code
        time.sleep(max(1.0, args.watch))


def cmd_start(args) -> int:
    if args.mode == "achievements" and not args.yes:
        err("Unlocking achievements changes your Steam profile for good. Say yes to that: "
            "steam-idle start achievements --yes")
        return EXIT_USAGE
    body = {"action": f"{args.mode}_start", "args": {"confirm": True} if args.mode == "achievements" else {}}
    return _report(*_call("action", body), args.json)


def cmd_stop(args) -> int:
    modes = ("playtime", "achievements") if args.mode == "all" else (args.mode,)
    worst = EXIT_OK
    for mode in modes:
        code = _report(*_call("action", {"action": f"{mode}_stop"}), args.json)
        worst = max(worst, code)
        if code == EXIT_NOT_RUNNING:
            break
    return worst


def cmd_game(args) -> int:
    return _report(*_call("action", {"action": "game_toggle", "args": {"appid": args.appid}}), args.json)


def cmd_slots(args) -> int:
    return _report(*_call("action", {"action": "set_playtime_slots", "args": {"value": args.number}}), args.json)


def cmd_reload(args) -> int:
    return _report(*_call("action", {"action": "library_reload"}), args.json)


def cmd_list(args) -> int:
    code, answer = _call("list", {"list": args.list, "filter": args.filter, "query": args.search,
                                  "limit": args.limit, "offset": args.offset})
    if code != EXIT_OK or args.json:
        return _report(code, answer, args.json)
    for g in answer["items"]:
        if args.list == "achievements":
            total = "?" if g["ach_total"] < 0 else g["ach_total"]
            value = f"{g['ach_unlocked']}/{total}"
        else:
            value = f"{g['hours']:.1f} h"
        out(f"{g['appid']:>8}  {g['state']:<8}  {value:>10}  {g['name']}")
    shown = len(answer["items"])
    if shown < answer["total"]:
        err(f"{shown} of {answer['total']} shown (--limit, --offset)")
    return code


def cmd_log(args) -> int:
    seen: list[str] = []
    while True:
        code, answer = _call("log", {"lines": max(args.lines, 200) if args.follow else args.lines})
        if code != EXIT_OK:
            return _report(code, answer, args.json)
        lines = list(reversed(answer["lines"]))
        if args.json:
            _json(lines)
            return code
        fresh = lines[-args.lines:]
        if seen:
            last = max((i for i, line in enumerate(lines) if line == seen[-1]), default=-1)
            fresh = lines[last + 1:]
        for line in fresh:
            out(line)
        if not args.follow:
            return code
        seen = lines or seen
        time.sleep(2.0)


def cmd_quit(args) -> int:
    client = _client()
    code, answer = _call("quit")
    if code == EXIT_OK and client is not None and not args.json:
        deadline = time.monotonic() + 45
        while _client() is not None and time.monotonic() < deadline:
            time.sleep(0.5)
        return _report(code, answer, False, "stopped" if _client() is None else "still closing its games …")
    return _report(code, answer, args.json)


# -- phone remote ---------------------------------------------------------------------------------------
def cmd_remote(args) -> int:
    from . import remote_server, remote_tls
    if args.switch in ("on", "off"):
        code = _config_set("remote_enabled", args.switch == "on", quiet=True)
        if code != EXIT_OK:
            return code
        if args.switch == "off":
            out("The phone remote is off.")
            return EXIT_OK
    s = cfg.load_settings()
    if not s.remote_enabled:
        out("The phone remote is off. Switch it on: steam-idle remote on")
        return EXIT_OK
    if not s.remote_token:
        out("The phone remote is on. The pairing code is made at the next start of the window or of: "
            "steam-idle serve")
        return EXIT_OK
    fingerprint = ""
    if s.remote_tls:
        try:
            info = remote_tls.CertStore(cfg.DATA_DIR).ensure("never", s.remote_cert_every, s.remote_cert_unit,
                                                             starting=False)
            fingerprint = info.fingerprint
        except (OSError, RuntimeError):
            pass
    ips = [args.address] if args.address else [ip for ip, _ in remote_server.local_addresses()]
    if not ips:
        err("This computer has no network address a phone could use. Name one: --address 192.168.1.10")
        return EXIT_FAILED
    url = remote_server.remote_url(ips[0], s.remote_port, s.remote_token, fingerprint, s.remote_pair_secret)
    out(f"Address       {'https' if fingerprint else 'http'}://{ips[0]}:{s.remote_port}/")
    out(f"Pairing code  {remote_server.pretty_token(s.remote_token)}")
    if len(ips) > 1:
        out(f"Also          {', '.join(ips[1:])}")
    if not args.no_qr:
        _print_qr(url, "Type the address and the code into the phone app.")
    return EXIT_OK


def _print_qr(link: str, instead: str) -> None:
    from . import qr
    rows = qr.matrix(link, strong=False)
    if rows is None:
        out(f"No QR code: the Python package '{qr.PACKAGE}' is missing (pip install {qr.PACKAGE}). {instead}")
        return
    out("Scan with the phone app (keep it to yourself, it is the key to your remote):")
    n = len(rows)
    dark = [[0 <= x < n and 0 <= y < n and rows[y][x] for x in range(-2, n + 2)] for y in range(-2, n + 3)]
    for y in range(0, len(dark) - 1, 2):  # two rows per line; light modules are drawn (dark terminals)
        out("".join(" ▄▀█"[2 * (not up) + (not down)] for up, down in zip(dark[y], dark[y + 1])))


# -- the paired phones -------------------------------------------------------------------------------------
def _phone_list(s: cfg.Settings):
    """The list in the settings, for when no program is running; ``s`` takes over what changes."""
    from . import phones, remote_server, remote_tls

    def renew() -> None:
        s.remote_token, s.remote_pair_secret = remote_server.generate_token(), remote_tls.new_pair_secret()
    return phones.Phones(lambda: s, lambda **values: vars(s).update(values), renew)


def cmd_phones(args) -> int:
    """Every paired phone by itself (v2.5.7): see them, name them, change their rights, sign one off."""
    from . import phones
    from .i18n import Translator
    from .phones import SHARED, PhoneError
    t = Translator("en")
    if args.do != "list" and not args.phone or args.do in ("role", "rename") and not args.value:
        err(f"Which one? steam-idle phones {args.do} PHONE" + {"role": " read|control|admin", "rename": " NAME"}.get(args.do, ""))
        return EXIT_USAGE
    client, s = _client(), cfg.load_settings()
    here = _phone_list(s) if client is None else None

    def call(body: dict) -> dict:
        if here is None:
            return client.call("phones", body)
        try:
            if body:
                here.manage(body["do"], body["id"], body)
        except PhoneError as exc:
            return {"ok": False, "error": exc.code}
        return {"ok": True, "phones": here.rows(), "shared": here.shared_row()}

    got = call({})
    if not got.get("ok"):
        err(str(got.get("error")))
        return EXIT_FAILED
    if args.do != "list":
        wanted = args.phone.casefold()
        ids = [p["id"] for p in got["phones"] if p["id"] == wanted] \
            or [p["id"] for p in got["phones"] if p["name"].casefold() == wanted]
        if args.do == "remove" and wanted == SHARED:
            ids = [SHARED]
        if len(ids) != 1:
            err("No such phone. All of them: steam-idle phones" if not ids
                else f"Several phones have this name. Use the ID: {', '.join(ids)}")
            return EXIT_USAGE
        if args.do == "role" and args.value not in ("read", "control", "admin"):
            err("The rights are: read, control, admin")
            return EXIT_USAGE
        got = call({"do": args.do, "id": ids[0], {"role": "role", "rename": "name"}.get(args.do, "_"): args.value})
        if not got.get("ok"):
            err(t("ph_err_" + str(got.get("error"))))
            return EXIT_FAILED
        if here is not None:
            here.tick()
            keys = ("remote_phones", "remote_token", "remote_pair_secret")
            code = _config_store({key: getattr(s, key) for key in keys})
            if code != EXIT_OK:
                return code
    if args.json:
        _json({"phones": got["phones"], "shared": got["shared"]})
        return EXIT_OK

    def seen(row: dict) -> str:
        return time.strftime("%Y-%m-%d %H:%M", time.localtime(row["seen"])) + f" ({row['way']})" if row["seen"] else "never"
    options = phones.rights_from(s)
    for p in got["phones"]:
        day, old = phones.patch_of(p, options)
        patch = f"  security update {day}" + (" (out of date)" if old else "") if day else ""
        out(f"{p['id']}  {p['role']:<8}  {p['name'][:32]:<32}  last seen {seen(p)}{patch}")
    if not got["phones"]:
        out(t("ph_nobody"))
    out(f"{SHARED:<12}  {got['shared']['role']:<8}  {'browsers and older apps':<32}  last seen {seen(got['shared'])}")
    return EXIT_OK


# -- phone remote on the road ------------------------------------------------------------------------------
def cmd_notify_test(args) -> int:
    """A test message to Discord, Telegram, Home Assistant or the own address, for computers without a window."""
    from . import outlets
    from .i18n import Translator
    t = Translator("en")
    o = outlets.options_from(cfg.load_settings())
    targets = [args.target] if args.target else [x for x in outlets.TARGETS if outlets.ready(x, o)]
    failed = not targets
    if failed:
        err(t("out_missing") + " (steam-idle config list out_)")
    for target in targets:
        name = t("out_" + target)
        if not outlets.ready(target, o):
            err(f"{name}: {t('out_missing')} (steam-idle config list out_{target})")
            failed = True
            continue
        try:
            outlets.send_test(target, o, t)
        except outlets.OutletError as exc:
            err(f"{name}: " + t("out_err_" + exc.code, error=exc.detail))
            failed = True
        else:
            out(f"{name}: OK")
    return EXIT_FAILED if failed else EXIT_OK


def cmd_relay(args) -> int:
    """The mailbox in the user's own Cloudflare account, for computers without a window."""
    from . import relay_setup, remote_relay
    from .i18n import Translator
    t = Translator("en")
    s = cfg.load_settings()
    if args.what == "setup":
        if sys.stdin.isatty():
            out(f"1. Free account:      {relay_setup.SIGN_UP}\n2. Create the token:  {relay_setup.token_url()}")
            token = getpass.getpass("3. Paste it here (it is used once and not stored): ")
        else:
            token = sys.stdin.readline()
        try:
            got = relay_setup.set_up(token, s.remote_relay_url, relay_setup.keys_of_old_box(s), step=lambda n: out(t(f"rl_step_{n}")))
        except relay_setup.SetupError as exc:
            err(t("rl_setup_" + exc.code, error=exc.detail))
            return EXIT_FAILED
        code = _config_store(got | {"remote_relay": True})
        if code == EXIT_OK:
            out(t("rl_done"))
        return code
    if args.what == "pair":
        client = _client()
        if client is None:
            err("The phone needs an answer, so the program has to run: open the window or start: steam-idle serve")
            return EXIT_FAILED
        got = client.call("relay_pair", {})
        if not got.get("ok"):
            err(str(got.get("error")))
            return EXIT_FAILED
        out(t("rl_pair_hint"))
        if not args.no_qr:
            _print_qr(got["link"], "Copy the link into the phone app.")
        out(got["link"])
        out(t("rl_pair_left", time=time.strftime("%H:%M", time.localtime(got["until"])), n=got["phones"]))
        return EXIT_OK
    if args.what in ("on", "off", "remove"):
        code = _config_store(relay_setup.FORGET if args.what == "remove" else {"remote_relay": args.what == "on"})
        if code != EXIT_OK:
            return code
        s = cfg.load_settings()
    o = remote_relay.options_from(s)
    if not remote_relay.is_set_up(o):
        out(t("rl_state_setup") + " steam-idle relay setup")
        return EXIT_OK
    out(f"{t('rl_url')}: {o['remote_relay_url']}")
    if not o["remote_relay"]:
        out(t("rl_state_off") + " steam-idle relay on")
        return EXIT_OK
    if not (s.remote_enabled and s.remote_tls and s.remote_pair_secret):
        out(t("rl_state_home"))
        return EXIT_OK
    if args.what != "test":
        return EXIT_OK
    access = _phone_list(s).road_access(o["remote_relay_access"], "", remote_relay.phone_access)
    begin = time.monotonic()
    try:
        status, _content = remote_relay.call_as_phone(
            o["remote_relay_url"], access, o["remote_relay_key"],
            s.remote_pair_secret, "GET", remote_relay.API + "ping")
        if status != 200:
            raise remote_relay.RelayError("http", f"HTTP {status}")
    except remote_relay.RelayError as exc:
        err(t("rl_err_" + exc.code, error=exc.detail))
        return EXIT_FAILED
    out(t("rl_test_ok", ms=round((time.monotonic() - begin) * 1000)))
    return EXIT_OK


# -- settings ----------------------------------------------------------------------------------------------
def _shown(key: str, value: Any) -> Any:
    if key in SECRET_KEYS:
        return "(set)" if value else "(not set)"
    return value


def _convert(key: str, text: str) -> Any:
    """The text as the type of the setting; ValueError with a helpful message."""
    default = getattr(cfg.Settings(), key)
    if isinstance(default, bool):
        low = text.strip().lower()
        if low in ("1", "true", "yes", "on"):
            return True
        if low in ("0", "false", "no", "off"):
            return False
        raise ValueError(f"{key} is a switch: on or off")
    if isinstance(default, (int, float)):
        try:
            return type(default)(text.strip().replace(",", "."))
        except ValueError:
            raise ValueError(f"{key} needs a number") from None
    if isinstance(default, (list, dict)):
        if isinstance(default, list) and key in cfg.ID_SET_KEYS:
            return cfg.parse_excluded(text)
        try:
            value = json.loads(text)
        except ValueError:
            raise ValueError(f"{key} needs JSON") from None
        if not isinstance(value, type(default)):
            raise ValueError(f"{key} needs a JSON {'list' if isinstance(default, list) else 'object'}")
        return value
    return text.strip()


def _config_set(key: str, value: Any, quiet: bool = False) -> int:
    return _config_store({key: value}, quiet)


def _config_store(values: dict[str, Any], quiet: bool = True) -> int:
    s = cfg.load_settings()
    for key, value in values.items():
        setattr(s, key, value)
    plans.follow(s, values, lambda ident: playlists.label(Translator(s.language), s, ident))
    bad = s.validate()
    for key in values:
        if key in bad:
            err(f"{key}: this value is not allowed")
            return EXIT_USAGE
    try:
        cfg.save_settings(s)
    except (OSError, RuntimeError) as exc:
        err(f"config.json could not be written: {exc}")
        return EXIT_FAILED
    if not quiet:
        stored = cfg.load_settings()
        for key in values:
            out(f"{key} = {json.dumps(_shown(key, getattr(stored, key)), ensure_ascii=False)}")
    client = _client()
    if client is not None and client.kind == "server":
        client.call("reload")
    elif client is not None:
        err("Note: the open window takes this over at its next start.")
    return EXIT_OK


def cmd_config(args) -> int:
    fields = [f.name for f in dataclasses.fields(cfg.Settings)]
    if args.config_cmd == "path":
        out(str(cfg.CONFIG_FILE))
        return EXIT_OK
    if args.config_cmd == "list":
        s, plain = cfg.load_settings(), cfg.Settings()
        data = {k: _shown(k, getattr(s, k)) for k in fields
                if (args.search or "").lower() in k and (not args.changed or getattr(s, k) != getattr(plain, k))}
        if args.json:
            _json(data)
        else:
            for k, v in data.items():
                out(f"{k} = {json.dumps(v, ensure_ascii=False)}")
        return EXIT_OK
    if args.key not in fields:
        near = [k for k in fields if args.key.lower() in k]
        err(f"Unknown setting {args.key!r}." + (f" Similar: {', '.join(near[:8])}" if near else
                                                " All names: steam-idle config list"))
        return EXIT_USAGE
    if args.config_cmd == "get":
        value = _shown(args.key, getattr(cfg.load_settings(), args.key))
        out(json.dumps(value, ensure_ascii=False) if args.json or not isinstance(value, str) else value)
        return EXIT_OK
    text = args.value
    if args.stdin:
        if sys.stdin is None:
            text = ""
        elif args.key in SECRET_KEYS and sys.stdin.isatty():
            text = getpass.getpass(f"{args.key} (nothing is shown while you type): ")
        else:
            text = sys.stdin.readline().rstrip("\r\n")
    elif text is None:
        err("Which value? steam-idle config set KEY VALUE (or --stdin)")
        return EXIT_USAGE
    elif args.key in SECRET_KEYS and text:
        err(f"{args.key} is a secret and would stay in the history of your shell. Pass it in like this: "
            f"steam-idle config set {args.key} --stdin   (then type it and press Enter)")
        return EXIT_USAGE
    try:
        value = _convert(args.key, text)
    except ValueError as exc:
        err(str(exc))
        return EXIT_USAGE
    return _config_set(args.key, value)


# -- diagnosis -----------------------------------------------------------------------------------------------
def cmd_check(args) -> int:
    from . import steam_state
    from .library import find_steam_folder
    from .steamworks import SteamworksError, find_dll
    s = cfg.load_settings()
    folder = find_steam_folder(s.steam_path)
    try:
        library = str(find_dll(steam_path=s.steam_path, mode=s.steam_library))
    except SteamworksError:
        library = ""
    state = steam_state.probe(s.steam_path)
    client = _client()
    data = {
        "version": __version__, "python": sys.version.split()[0], "system": sys.platform,
        "data_folder": str(cfg.DATA_DIR), "data_folder_writable": cfg._is_writable(cfg.DATA_DIR),
        "steam_folder": str(folder or ""), "steam_library": library, "steam": state,
        "steam_ready": state in steam_state.READY, "web_api_key": s.has_web_api, "steam_id": bool(s.steam_id.strip()),
        "running": client.kind if client else "",
    }
    if args.json:
        _json(data)
    else:
        mark = {True: "✓", False: "✗"}
        out(f"Steam Idle Automation {__version__} · Python {data['python']} · {data['system']}")
        out(f"  {mark[data['data_folder_writable']]} Data folder     {data['data_folder']}")
        out(f"  {mark[bool(folder)]} Steam folder    {data['steam_folder'] or 'not found'}")
        out(f"  {mark[bool(library)]} Steam library   {library or 'not found'}")
        out(f"  {mark[data['steam_ready']]} Steam           {steam_state.TEXTS[state]}")
        out(f"  {'✓' if s.has_web_api else '–'} Web API key     "
            + ("set" if s.has_web_api else "not set (optional; without it the list comes from the Steam folder)"))
        out(f"  {'✓' if client else '–'} Running         " + (client.kind if client else "no"))
    return EXIT_OK if data["steam_ready"] and library and data["data_folder_writable"] else EXIT_STEAM


# -- server mode -------------------------------------------------------------------------------------------------
def _serve_overrides(args) -> dict:
    values = {"max_parallel": args.slots, "slot_share_total": args.slots,
              "hours_per_game": args.hours, "skip_above_hours": args.target,
              "achievements_max_parallel": args.achievement_slots, "steam_path": args.steam_path,
              "auto_refresh_minutes": args.refresh}
    found = {k: v for k, v in values.items() if v is not None}
    if args.exit_when_done:
        found["watch_for_new_games"] = False
    if args.playlist is not None:
        found["playlist_active"] = _playlist_id(args.playlist)
    return found


def _playlist_id(wanted: str) -> str:
    """``--playlist``: the name of a list, a word of :data:`playlists.WORDS` or "library"; an unknown name ends the command."""
    key, lists = wanted.strip().casefold(), cfg.load_settings().playlists
    for p in lists:
        if key in (p["name"].casefold(), p["id"].casefold()):
            return p["id"]
    for ident, word in playlists.WORDS.items():
        if key in (word, ident):
            return ident
    if key in ("", "library"):
        return ""
    names = ", ".join(p["name"] for p in lists) or "none"
    err(f"No playlist is called {wanted!r}. Known: {names}; also: {', '.join(playlists.WORDS.values())}, library.")
    raise SystemExit(EXIT_USAGE)


def self_command() -> list[str]:
    if getattr(sys, "frozen", False):
        return [env_paths.appimage() or sys.executable, "--cli"]
    return [sys.executable, "-m", "steam_idle.cli"]


def command_text(*args: str) -> str:
    """The command a person types, with the path of this installation."""
    if not getattr(sys, "frozen", False):
        return " ".join(["steam-idle" if shutil.which("steam-idle") else "python -m steam_idle.cli", *args])
    if sys.platform == "win32":
        short = os.path.join(os.path.dirname(sys.executable), "steam-idle.cmd")
        return " ".join([f'"{short}"' if os.path.isfile(short) else f'"{sys.executable}" --cli', *args])
    if shutil.which("steam-idle"):
        return " ".join(["steam-idle", *args])
    return " ".join([f'"{env_paths.appimage() or sys.executable}" --cli', *args])


def _serve_background(argv: list[str]) -> int:
    env = dict(os.environ)
    env["PYINSTALLER_RESET_ENVIRONMENT"] = "1"  # a portable .exe unpacks itself again instead of sharing our folder
    if not getattr(sys, "frozen", False):
        from pathlib import Path
        env["PYTHONPATH"] = str(Path(__file__).resolve().parent.parent) + os.pathsep + env.get("PYTHONPATH", "")
    extra: dict = {"start_new_session": True}
    if sys.platform == "win32":
        extra = {"creationflags": 0x00000008 | 0x00000200}  # DETACHED_PROCESS, new process group
    child = subprocess.Popen([*self_command(), *argv], env=env, stdin=subprocess.DEVNULL,
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, close_fds=True, **extra)
    deadline = time.monotonic() + 30
    while time.monotonic() < deadline:
        if _client() is not None:
            out(f"Server mode runs in the background (PID {child.pid}). Watch it: steam-idle status · "
                "end it: steam-idle quit")
            return EXIT_OK
        if child.poll() is not None:
            err(f"The server mode ended at once. See the log file: {cfg.LOG_FILE}")
            return child.returncode or EXIT_FAILED
        time.sleep(0.3)
    err("The server mode did not answer within 30 seconds.")
    return EXIT_FAILED


def cmd_serve(args) -> int:
    from . import autostart, control, headless
    if _client() is not None:
        err("Steam Idle Automation is already running (window or server mode). Two at the same time would "
            "fight over the same games. Use: steam-idle status / start / stop")
        return EXIT_BUSY
    version_back.come_back()
    folder_desk.finish_at_start()                # a move of folders that waited for this start
    s = cfg.load_settings()
    plans.take_over(s)
    choice = args.mode or s.server_start
    modes = tuple(autostart.resume_modes()) if choice == "resume" else headless.START_MODES[choice]
    if args.mode in ("achievements", "both") and not args.yes:
        err("Unlocking achievements changes your Steam profile for good. Say yes to that with --yes.")
        return EXIT_USAGE
    problems = [p for p in s.validate()]
    if problems:
        err("config.json has values that do not work: " + ", ".join(problems))
        return EXIT_USAGE
    if args.background:
        rest = [a for a in args.raw if a not in ("--background", "-b")]
        return _serve_background(rest)

    def pick(value, default):
        return default if value is None else value

    options = headless.Options(
        modes=tuple(m for m in modes if m in ("playtime", "achievements")),
        wait_minutes=pick(args.wait_steam, s.server_wait_minutes),
        check_seconds=pick(args.check_steam, s.server_check_seconds),
        status_minutes=pick(args.status_every, s.server_status_minutes),
        exit_when_done=args.exit_when_done or s.server_exit_when_done,
        remote=s.server_remote and not args.no_remote, ai=s.server_ai and not args.no_ai, browser=not args.no_browser,
        duration_hours=args.duration or 0.0, only=frozenset(args.only or ()), overrides=_serve_overrides(args))
    engine = headless.Engine(options, echo=(lambda _line: None) if args.quiet else out)
    from .remote_server import UiThreadBridge
    engine.control = control.ControlServer(
        UiThreadBridge(engine, engine.post), kind=control.KIND_SERVER, on_quit=engine.request_stop,
        on_reload=lambda: engine.post(engine.reload_settings),
        allow_achievements=lambda: engine.settings.cli_achievements, phones=engine.phones, relay=engine.phone_relay)
    for name in ("SIGINT", "SIGTERM", "SIGBREAK", "SIGHUP"):
        if hasattr(signal, name):
            signal.signal(getattr(signal, name), engine.request_stop)
    try:
        engine.control.start()
    except OSError as exc:
        err(f"The command line cannot reach this server ({exc}); it runs anyway.")
    try:
        return engine.run()
    finally:
        engine.control.stop()


def cmd_version(args) -> int:
    if args.json:
        _json({"version": __version__})
    else:
        out(f"Steam Idle Automation {__version__}")
    return EXIT_OK


# -- arguments ---------------------------------------------------------------------------------------------------
def _positive(text: str) -> float:
    value = float(text.replace(",", "."))
    if not 0 <= value < 1e6:
        raise argparse.ArgumentTypeError("a number from 0 on")
    return value


def _slots(text: str) -> int:
    value = int(text)
    if not 1 <= value <= cfg.STEAM_PARALLEL_LIMIT:
        raise argparse.ArgumentTypeError(f"1 to {cfg.STEAM_PARALLEL_LIMIT}")
    return value


def _appids(text: str) -> list[int]:
    ids = [int(x) for x in text.replace(",", " ").split()]
    if not ids or min(ids) <= 0:
        raise argparse.ArgumentTypeError("AppIDs separated by commas")
    return ids


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="steam-idle", description="Steam Idle Automation on the command line.", epilog=EXIT_HELP,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--version", action="version", version=f"Steam Idle Automation {__version__}")
    sub = parser.add_subparsers(dest="cmd", metavar="COMMAND", required=True)

    def add(name: str, fn, text: str, json_flag: bool = True, **kw):
        p = sub.add_parser(name, help=text, description=text, **kw)
        p.set_defaults(fn=fn)
        if json_flag:
            p.add_argument("--json", action="store_true", help="print a JSON object")
        return p

    p = add("status", cmd_status, "show what runs right now")
    p.add_argument("--watch", "-w", type=_positive, nargs="?", const=5.0, metavar="SECONDS",
                   help="show it again every SECONDS (5)")
    p = add("start", cmd_start, "start a function in the running program")
    p.add_argument("mode", nargs="?", choices=("playtime", "achievements"), default="playtime")
    p.add_argument("--yes", action="store_true", help="needed for achievements: they cannot be taken back quietly")
    p = add("stop", cmd_stop, "stop a function in the running program")
    p.add_argument("mode", nargs="?", choices=("playtime", "achievements", "all"), default="all")
    p = add("game", cmd_game, "start a single game, or stop it when it runs")
    p.add_argument("appid", type=int)
    p = add("slots", cmd_slots, "change how many games idle at the same time")
    p.add_argument("number", type=_slots)
    add("reload", cmd_reload, "load the library again")
    p = add("list", cmd_list, "list the games")
    p.add_argument("list", nargs="?", choices=("playtime", "achievements"), default="playtime")
    p.add_argument("--filter", "-f", choices=("all", "running", "open", "done", "checked"), default="all")
    p.add_argument("--search", "-s", default="", help="part of the name or AppID")
    p.add_argument("--limit", "-n", type=int, default=50)
    p.add_argument("--offset", type=int, default=0)
    p = add("log", cmd_log, "show the latest log lines")
    p.add_argument("--lines", "-n", type=int, default=30)
    p.add_argument("--follow", "-f", action="store_true", help="keep showing new lines")
    add("quit", cmd_quit, "end the server mode (closes its games cleanly)")

    p = add("serve", cmd_serve, "run without a window (server mode)", json_flag=False,
            epilog="Options left out come from the settings (config.json). Options given here count for this "
                   "run only.")
    p.add_argument("mode", nargs="?", choices=cfg.SERVER_STARTS, help="what to start (setting server_start)")
    p.add_argument("--yes", action="store_true", help="needed when achievements are named here")
    p.add_argument("--background", "-b", action="store_true", help="give the terminal back, keep running")
    p.add_argument("--slots", type=_slots, help="games at the same time (1–32)")
    p.add_argument("--achievement-slots", type=_slots, help="games unlocking at the same time (1–32)")
    p.add_argument("--hours", type=_positive, help="hours per game and run, 0 = no limit")
    p.add_argument("--target", type=_positive, help="idle each game up to this playtime in hours, 0 = no target")
    p.add_argument("--only", type=_appids, metavar="APPIDS", help="only these games, e.g. 440,570")
    p.add_argument("--playlist", metavar="NAME",
                   help='what Playtime takes: the name of a playlist, "paid", "free", "paid-first", "free-first", "touch" or "library"')
    p.add_argument("--duration", type=_positive, metavar="HOURS", help="end the server after so many hours")
    p.add_argument("--exit-when-done", action="store_true", help="end when nothing is left to do")
    p.add_argument("--wait-steam", type=_positive, metavar="MINUTES", help="wait so long for Steam, 0 = forever")
    p.add_argument("--check-steam", type=_positive, metavar="SECONDS",
                   help="ask again whether Steam is still there, 0 = never")
    p.add_argument("--status-every", type=_positive, metavar="MINUTES", help="status line in the log, 0 = never")
    p.add_argument("--refresh", type=int, metavar="MINUTES", help="load the library again, 0 = never")
    p.add_argument("--steam-path", help="Steam folder, when it is not found by itself")
    p.add_argument("--no-remote", action="store_true", help="do not serve the phone remote")
    p.add_argument("--no-ai", action="store_true", help="do not serve the AI endpoint")
    p.add_argument("--no-browser", action="store_true", help="do not let the browser extension in")
    p.add_argument("--quiet", "-q", action="store_true", help="no output (the log file is still written)")

    p = add("remote", cmd_remote, "phone remote: switch it on or off, show address, code and QR code", json_flag=False)
    p.add_argument("switch", nargs="?", choices=("show", "on", "off"), default="show")
    p.add_argument("--address", help="address the phone should use")
    p.add_argument("--no-qr", action="store_true")

    p = add("phones", cmd_phones, "the paired phones: list them, change their rights, sign one off")
    p.add_argument("do", nargs="?", choices=("list", "role", "rename", "remove"), default="list")
    p.add_argument("phone", nargs="?", help='ID or name; "shared" with remove = a new code for browsers and older apps')
    p.add_argument("value", nargs="?", help="role: read, control or admin; rename: the new name")

    p = add("relay", cmd_relay, "phone remote on the road through your own Cloudflare account, without a VPN", json_flag=False)
    p.add_argument("what", nargs="?", choices=("show", "setup", "pair", "test", "on", "off", "remove"), default="show",
                   help="pair: a QR code for a phone that is not in this network (v2.7.2)")
    p.add_argument("--no-qr", action="store_true", help="with pair: only the link")

    p = add("notify-test", cmd_notify_test, "test message to Discord, Telegram, Home Assistant or your own address", json_flag=False)
    p.add_argument("target", nargs="?", choices=("discord", "telegram", "home", "web"), help="only this one (default: all that are set up)")

    p = add("config", None, "read and change settings", json_flag=False)
    p.set_defaults(fn=cmd_config)
    csub = p.add_subparsers(dest="config_cmd", metavar="ACTION", required=True)
    c = csub.add_parser("list", help="all settings (secrets are never shown)")
    c.add_argument("search", nargs="?", default="", help="only names with this text")
    c.add_argument("--changed", action="store_true", help="only settings that differ from the default")
    c.add_argument("--json", action="store_true")
    c = csub.add_parser("get", help="one setting")
    c.add_argument("key")
    c.add_argument("--json", action="store_true")
    c = csub.add_parser("set", help="change one setting")
    c.add_argument("key")
    c.add_argument("value", nargs="?")
    c.add_argument("--stdin", action="store_true", help="read the value from the input (for keys and passwords)")
    csub.add_parser("path", help="where config.json is")

    add("check", cmd_check, "is everything there? Steam, login, data folder")
    add("version", cmd_version, "show the version")
    return parser


# -- Windows: a program without a console gets one back ----------------------------------------------------------------
def _windows_streams() -> None:
    """The .exe is a window program, so Windows gives it no console. Use what the caller
    passed (pipe, file), otherwise write into the console the command was typed in."""
    if sys.platform != "win32" or (sys.stdout is not None and sys.stderr is not None):
        return
    import ctypes
    import msvcrt
    k32 = ctypes.windll.kernel32  # type: ignore[attr-defined]
    k32.GetStdHandle.restype = ctypes.c_void_p
    k32.GetFileType.argtypes = [ctypes.c_void_p]
    given = {n: k32.GetStdHandle(n) for n in (-10, -11, -12)}  # before AttachConsole changes them
    attached = bool(k32.AttachConsole(-1))

    def usable(handle) -> bool:
        return bool(handle) and handle != ctypes.c_void_p(-1).value and k32.GetFileType(handle) != 0

    for number, name, mode, console in ((-11, "stdout", "w", "CONOUT$"), (-12, "stderr", "w", "CONOUT$"),
                                        (-10, "stdin", "r", "CONIN$")):
        if getattr(sys, name) is not None:
            continue
        try:
            if usable(given[number]):
                flags = os.O_RDONLY if mode == "r" else os.O_WRONLY
                stream = os.fdopen(msvcrt.open_osfhandle(given[number], flags | os.O_TEXT), mode,  # type: ignore
                                   encoding="utf-8", errors="replace")
            elif attached:
                stream = open(console, mode, encoding="utf-8", errors="replace")
            else:
                continue
        except OSError:
            continue
        setattr(sys, name, stream)
    if attached:
        k32.SetConsoleOutputCP(65001)


def main(argv: Optional[list[str]] = None) -> int:
    _windows_streams()
    for name in ("stdout", "stderr"):
        stream = getattr(sys, name, None)
        if stream is not None and hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except (OSError, ValueError):
                pass
    raw = list(sys.argv[1:] if argv is None else argv)
    try:
        args = build_parser().parse_args(raw)
    except SystemExit as exc:
        return int(exc.code or 0)
    args.raw = raw
    try:
        return int(args.fn(args))
    except KeyboardInterrupt:
        return 130


if __name__ == "__main__":
    sys.exit(main())
