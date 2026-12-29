"""Background worker: pretends to be one Steam game for a given time.

Usage (from the project folder)::

    python -m steam_idle.worker --appid 440 --minutes 2
    python -m steam_idle.worker --appid 440 --hours 12 --achievements
    python -m steam_idle.worker --appid 440 --achievements-only
    python -m steam_idle.worker --appid 440 --list-achievements
    python -m steam_idle.worker --appid 440 --unlock ACH_A,ACH_B --lock ACH_C

The worker registers with the running Steam client under the given AppID, so
Steam shows the game as running and counts playtime. The real game is never
started. When the time is up – or when it is asked to stop – it shuts the
Steam API down cleanly.

Every status line starts with ``STATUS <state>`` so that the GUI can read it:
``starting``, ``running``, ``achievements``, ``finished``, ``stopped``, ``error``.

Exit codes: 0 = finished or stopped, 2 = DLL problem, 3 = Steam init failed,
6 = Steam refuses this game (no licence).
"""

from __future__ import annotations

import argparse
import json
import os
import signal
import subprocess
import sys
import tempfile
import time
from datetime import datetime
from pathlib import Path
from typing import Optional

if __package__ in (None, ""):  # allow "python worker.py" as well
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from steam_idle.steamworks import Steamworks, SteamworksError, environment_for, find_dll  # noqa: E402
    from steam_idle.steamclient import SteamClientSession, is_steamclient  # noqa: E402
    from steam_idle import handoff as _handoff  # noqa: E402
else:
    from .steamworks import Steamworks, SteamworksError, environment_for, find_dll
    from .steamclient import SteamClientSession, is_steamclient
    from . import handoff as _handoff

EXIT_OK = 0
EXIT_DLL = 2
EXIT_INIT = 3
EXIT_NO_LICENCE = 6  # v1.7.5: Steam runs and is online, but refuses this game

# In achievements-only mode the worker keeps Steam's callbacks running this long after
# StoreStats, so the client has time to send the unlocks to the Steam servers.
ACHIEVEMENT_FLUSH_SECONDS = 5.0

REFUSED_RETRY_SECONDS = 2.0

_stop_requested = False

# v1.2.5: set from --stop-file. Once the window hands this worker over to the
# next program version, "<stop file>.handoff" exists and every line is also
# appended to "<stop file>.out" (the pipe to the old window is gone then).
_handoff_file: Optional[str] = None
_out_file: Optional[str] = None
_stdout_broken = False


def _request_stop(*_args) -> None:
    global _stop_requested
    _stop_requested = True


def _names_path(given: str) -> str:
    """The list written by achievement_view._names_file: only from the temp folder, never another file."""
    base = os.path.realpath(tempfile.gettempdir())
    full = os.path.realpath(os.path.join(base, given))
    if not full.startswith(base.rstrip(os.sep) + os.sep):
        raise OSError("outside of the temp folder")
    if not os.path.basename(full).startswith("sia-names-"):
        raise OSError("not a list of names")
    return full


def parse_args(argv: Optional[list[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Idle one Steam game in the background.")
    parser.add_argument("--appid", type=int, required=True, help="Steam AppID of the game")
    duration = parser.add_mutually_exclusive_group()
    duration.add_argument("--hours", type=float, help="how long to run (default: 12)")
    duration.add_argument("--minutes", type=float, help="how long to run, in minutes")
    parser.add_argument("--achievements", action="store_true", help="unlock achievements")
    parser.add_argument("--achievements-only", action="store_true",
                        help="unlock achievements, then quit at once (no playtime idling)")
    parser.add_argument("--achievements-max", type=int, default=0,
                        help="maximum achievements to unlock per run (0 = all)")
    parser.add_argument("--achievements-delay", type=float, default=0.0,
                        help="seconds to wait between each unlocked achievement (0 = instant)")
    parser.add_argument("--achievements-natural", action="store_true",
                        help="natural unlocking: most common achievements first (worldwide unlock rate)")
    parser.add_argument("--achievements-delay-max", type=float, default=0.0,
                        help="random pause between --achievements-delay and this many seconds")
    parser.add_argument("--achievements-pacing", default="", metavar="mode=global;hours=10;…",
                        help="playthrough pace: order and pauses from the worldwide unlock rates or a public "
                             "profile (replaces the delay options, see unlock_pacing.py)")
    parser.add_argument("--dlc-sets", default="", choices=("", "missing", "all"),
                        help="leave out achievements of DLCs this account does not have "
                             "(all = archived sets as well, see dlc_sets.py)")
    parser.add_argument("--set-goals", default="", metavar="pick=common;base=100%;3=50%",
                        help="unlock every achievement set only up to its goal (see ach_sets.py)")
    parser.add_argument("--sets-language", default="english",
                        help="achievement view: language for the names of the sets")
    parser.add_argument("--names-file", default="",
                        help="achievement view: JSON file with \"unlock\" and \"lock\", for long lists")
    parser.add_argument("--list-achievements", action="store_true",
                        help="print every achievement as 'ACH_ITEM <json>' and exit")
    parser.add_argument("--unlock", default="", help="comma-separated achievement API names to unlock")
    parser.add_argument("--lock", default="", help="comma-separated achievement API names to lock again")
    parser.add_argument("--allow-protected", action="store_true",
                        help="achievement view: also try protected achievements (Steam usually ignores it)")
    parser.add_argument("--list-stats", action="store_true",
                        help="stats editor: print every numeric stat of the game (STAT_ITEM lines)")
    parser.add_argument("--set-stat", action="append", default=[], metavar="NAME=i:123|NAME=f:1.5",
                        help="stats editor: set one stat (repeatable)")
    parser.add_argument("--reset-stats", action="store_true", help="stats editor: reset every stat of the game")
    parser.add_argument("--reset-achievements-too", action="store_true",
                        help="with --reset-stats: lock every achievement again as well")
    parser.add_argument("--save-wait", type=float, default=0.0,
                        help="seconds to stay connected after a change so Steam uploads it")
    parser.add_argument("--dll", help="path to steam_api64.dll")
    parser.add_argument("--steam-path", default="",
                        help="Steam folder (for the protected-achievement list; found automatically if empty)")
    parser.add_argument("--parent-pid", type=int, help="stop when this process exits")
    parser.add_argument("--stop-file", help="stop as soon as this file exists")
    parser.add_argument("--probe", action="store_true",
                        help="only ask whether Steam is running and logged in, then exit (starts no game)")
    parser.add_argument("--persona", action="store_true",
                        help="like --probe, and also print the friends status of the signed-in person")
    parser.add_argument("--debug", action="store_true", help="emit verbose DEBUG lines for full trace logging")
    args = parser.parse_args(argv)
    if args.appid <= 0:
        parser.error("--appid must be a positive number")
    if args.achievements_max < 0:
        parser.error("--achievements-max must be zero or positive")
    if args.achievements_delay < 0:
        parser.error("--achievements-delay must be zero or positive")
    if args.achievements_delay_max < 0:
        parser.error("--achievements-delay-max must be zero or positive")
    if args.minutes is not None:
        args.seconds = args.minutes * 60
    else:
        args.seconds = (args.hours if args.hours is not None else 12.0) * 3600
    if args.seconds < 0:
        parser.error("the duration must be zero or greater")
    if args.achievements_only:
        args.achievements = True
        args.seconds = ACHIEVEMENT_FLUSH_SECONDS
    args.unlock_names = split_names(args.unlock)
    args.lock_names = split_names(args.lock)
    if args.names_file:
        try:
            with open(_names_path(args.names_file), encoding="utf-8") as handle:
                names = json.load(handle)
            args.unlock_names += [str(n) for n in names.get("unlock", ())]
            args.lock_names += [str(n) for n in names.get("lock", ())]
        except (OSError, ValueError, AttributeError, TypeError) as exc:
            parser.error(f"--names-file: {exc.__class__.__name__}")
    if args.set_goals:
        try:
            args.goals = _set_modules()[0].decode_goals(args.set_goals)
        except ValueError as exc:
            parser.error(f"--set-goals: {exc}")
    args.stat_changes = []
    for item in args.set_stat:
        parsed = _parse_set_stat(item)
        if parsed is None:
            parser.error(f"--set-stat expects NAME=i:123 or NAME=f:1.5, got {item!r}")
        args.stat_changes.append(parsed)
    args.stats = bool(args.list_stats or args.stat_changes or args.reset_stats)
    if args.save_wait < 0:
        parser.error("--save-wait must be zero or positive")
    args.manage = bool(args.list_achievements or args.unlock_names or args.lock_names or args.stats)
    if args.manage:
        args.achievements = False
        args.achievements_only = False
        args.seconds = ACHIEVEMENT_FLUSH_SECONDS if (args.unlock_names or args.lock_names) else 0.0
        if args.stat_changes or args.reset_stats:
            args.seconds = max(args.seconds, args.save_wait or ACHIEVEMENT_FLUSH_SECONDS)
    return args


def _set_modules():
    """``ach_sets, dlc_sets``; loaded late, a plain playtime worker needs neither."""
    if __package__ in (None, ""):
        from steam_idle import ach_sets, dlc_sets
    else:
        from . import ach_sets, dlc_sets
    return ach_sets, dlc_sets


def _parse_set_stat(text: str):
    if __package__ in (None, ""):
        from steam_idle.stats_editor import parse_set_stat
    else:
        from .stats_editor import parse_set_stat
    return parse_set_stat(text)


def split_names(text: str) -> list[str]:
    """``"A, B,,C"`` -> ``["A", "B", "C"]`` (order kept, duplicates removed)."""
    seen: list[str] = []
    for part in (text or "").split(","):
        name = part.strip()
        if name and name not in seen:
            seen.append(name)
    return seen


def _configure_utf8_stdio() -> None:
    for name in ("stdout", "stderr"):
        stream = getattr(sys, name, None)
        if stream is not None and hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def _write_out_file(line: str) -> None:
    if not _handoff_file or not _out_file or not os.path.exists(_handoff_file):
        return
    try:
        with open(_out_file, "a", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
    except OSError:
        pass


def say(appid: int, message: str) -> None:
    global _stdout_broken
    line = f"[{appid}] {message}"
    _write_out_file(line)
    if sys.stdout is None or _stdout_broken:
        return
    try:
        try:
            print(line, flush=True)
        except UnicodeEncodeError:
            buf = getattr(sys.stdout, "buffer", None)
            if buf is not None:
                buf.write((line + "\n").encode("utf-8", "replace"))
                buf.flush()
            else:
                print(line.encode("ascii", "replace").decode("ascii"), flush=True)
    except (OSError, ValueError):
        # The window that read our output is gone (closed for an update). Keep
        # running; the output now only goes to the .out file.
        _stdout_broken = True
        try:
            sys.stdout = open(os.devnull, "w", encoding="utf-8")
        except OSError:
            pass


def status(appid: int, state: str, detail: str = "") -> None:
    say(appid, f"STATUS {state}" + (f" {detail}" if detail else ""))


def parent_alive(pid: int) -> bool:
    """Return True while the process ``pid`` is still running."""
    if sys.platform == "win32":
        import ctypes

        kernel32 = ctypes.windll.kernel32  # type: ignore[attr-defined]
        PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
        STILL_ACTIVE = 259
        handle = kernel32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
        if not handle:
            return False
        try:
            code = ctypes.c_ulong()
            if not kernel32.GetExitCodeProcess(handle, ctypes.byref(code)):
                return False
            return code.value == STILL_ACTIVE
        finally:
            kernel32.CloseHandle(handle)
    try:
        os.kill(pid, 0)
    except OSError:
        return False
    return True


def format_duration(seconds: float) -> str:
    seconds = int(round(seconds))
    hours, rest = divmod(seconds, 3600)
    minutes, secs = divmod(rest, 60)
    return f"{hours}:{minutes:02d}:{secs:02d}"


def relaunch_with_environment(argv: list[str], appid: int) -> int:
    """Start this worker again with SteamAppId/SteamGameId in its environment.

    The Steam DLL reads these variables from the process environment when it
    initializes, so they have to exist before the process starts.
    """
    frozen = bool(getattr(sys, "frozen", False))
    cmd = [sys.executable, "--worker", *argv] if frozen else [sys.executable, "-m", "steam_idle.worker", *argv]
    env = environment_for(appid)
    if not frozen:
        src = str(Path(__file__).resolve().parent.parent)
        env["PYTHONPATH"] = src + os.pathsep + env.get("PYTHONPATH", "")
    kwargs = {}
    if sys.stdout is not None:
        kwargs["stdout"] = sys.stdout
    if sys.stderr is not None:
        kwargs["stderr"] = sys.stderr
    child = subprocess.Popen(cmd, env=env, **kwargs)
    try:
        return child.wait()
    except KeyboardInterrupt:
        child.wait()
        return EXIT_OK


def _protected_names(appid: int, steam_path: str = "") -> set[str]:
    """Protected achievement names from Steam's local schema cache (empty when unknown)."""
    try:
        if __package__ in (None, ""):
            from steam_idle.library import find_steam_folder, read_protected_achievements
        else:
            from .library import find_steam_folder, read_protected_achievements
        return read_protected_achievements(find_steam_folder(steam_path or ""), appid)
    except Exception:  # never let a cache problem stop the worker
        return set()


def _closed_sets(steam: Steamworks, appid: int, mode: str, language: str = "english",
                 always: bool = False) -> tuple[dict, dict, Optional[dict]]:
    """v2.4.5: achievement -> the DLC this account lacks, the sets as Steam lists them, and Steam's whole answer.

    All empty when a question stays unanswered: then nothing is left out. ``always``: the answer is wanted
    without a mode as well (goals of the sets, v2.5.9)."""
    if not mode and not always:
        return {}, {}, None
    dlc_sets, answer = _set_modules()[1], None
    try:
        answer = dlc_sets.fetch_list(appid, language)
        sets = dlc_sets.parse_sets(answer) if mode else {}
        if any(s.dlc for s in sets.values()) and steam.owns_app(appid) is not True:
            return {}, {}, answer       # Steam does not even admit the game itself, so its answers mean nothing here
        return dlc_sets.closed(sets, steam.owns_app, mode), sets, answer
    except Exception as exc:  # noqa: BLE001 - never let a side question stop the worker
        say(appid, f"DEBUG DLC sets unknown: {exc.__class__.__name__}")
        return {}, {}, answer


def _beyond_goals(steam: Steamworks, goals, answer: Optional[dict], closed: set) -> list[str]:
    """v2.5.9: locked achievements past the goal of their set. Without Steam's list nothing is unlocked at all."""
    if goals is None:
        return []
    if answer is None:
        raise SteamworksError("the goals of the achievement sets need Steam's list, and it did not answer")
    sets = _set_modules()[0]
    book = sets.parse(answer)
    return sets.within(steam.achievement_states(), closed, book.group_of, goals, book.rates)[1]


def _global_rates(appid: int) -> dict[str, float]:
    """Worldwide unlock rate per achievement (empty without network)."""
    try:
        if __package__ in (None, ""):
            from steam_idle.achievement_view import fetch_global_percentages
        else:
            from .achievement_view import fetch_global_percentages
        return fetch_global_percentages(appid)
    except Exception:
        return {}


def probe(args: argparse.Namespace) -> int:
    """v1.5.5: is Steam running and logged in? Connects without an AppID, so no game shows up.

    Second opinion (``SteamAppId`` set by the caller): the connection a real worker makes,
    which also works while Steam is in offline mode."""
    try:
        steam = SteamClientSession(find_dll(args.dll, steam_path=args.steam_path), log=lambda _m: None)
        try:
            steam.init()
        except SteamworksError as exc:
            status(0, "error", str(exc))
            return EXIT_INIT
        try:
            online = bool(os.environ.get("SteamAppId")) or steam.logged_on()
            if online and args.persona:
                try:
                    status(0, "persona", str(steam.persona_state()))
                except SteamworksError as exc:      # Steam is there, it only does not tell
                    say(0, f"persona: {exc}")
        finally:
            steam.shutdown()
        if not online:
            status(0, "error", "ConnectToGlobalUser: nobody is signed in, or Steam has no connection")
            return EXIT_INIT
    except SteamworksError as exc:
        status(0, "error", str(exc))
        return EXIT_DLL
    status(0, "probe", "ok")
    return EXIT_OK


def _pacing_planner(args: argparse.Namespace):
    """The ``planner`` for :meth:`Steamworks.unlock_achievements`, or None without a pace mode."""
    text = getattr(args, "achievements_pacing", "")
    if not text:
        return None
    if __package__ in (None, ""):
        from steam_idle import pace_templates, unlock_pacing as pacing
    else:
        from . import pace_templates, unlock_pacing as pacing
    options = pacing.decode_options(text)
    if not pacing.is_active(options):
        return None
    appid = args.appid

    def planner(locked: list[str], names: list[str]) -> list[tuple[str, float]]:
        times = None
        if options["ach_pace_mode"] == pacing.MODE_FRIEND:
            found = pace_templates.find(options, os.environ.get(pacing.KEY_ENV, ""), appid, names,
                                        pace_templates.env_folder())
            times, many = found.times, len(pacing.profiles(options)) > 1
            for number, why in found.reasons:       # numbers, no names: the log can be sent to others
                say(appid, f"Playthrough pace: profile {f'{number} ' if many else ''}not usable for this game ({why})")
            if times is not None:
                say(appid, f"Playthrough pace: {f'profile {found.number}, ' if many else ''}{found.cover} % of the "
                           f"achievements with an unlock time{' (kept template)' if found.kept else ''}")
            else:
                say(appid, "Playthrough pace: " + ("game left alone" if options["ach_pace_fallback"] == "skip"
                                                   else "using the worldwide unlock rates"))
        rates = _global_rates(appid)
        plan = pacing.build_plan(locked, names, rates, options, times)
        if args.achievements_max > 0:
            plan = plan[:args.achievements_max]
        clock = pacing.clock_plan(plan, datetime.now(), options)
        say(appid, f"Playthrough pace: {len(plan)} achievement(s) over about "
                   f"{format_duration(sum(row[1] for row in clock))} ({len(rates)} worldwide unlock rate(s))"
                   + (f", nothing between {options['ach_pace_night_from']}:00 and {options['ach_pace_night_to']}:00"
                      if options["ach_pace_night"] else ""))
        return plan

    # asked again right before each pause: the clock may have moved on differently than planned
    planner.settle = lambda wait: pacing.night_wait(datetime.now(), wait, options)
    return planner


def _refused(exc: SteamworksError, dll: Path, steam_path: str = "", appid: int = 0) -> bool:
    """Is it this game Steam turns away, and not every program (v1.7.5)?

    ``ConnectToGlobalUser`` fails for both. A second process without an AppID gets through when Steam is
    online and somebody is signed in. Offline mode stays an ordinary error: Steam knows too little then.
    """
    if "ConnectToGlobalUser" not in str(exc):
        return False
    if __package__ in (None, ""):
        from steam_idle import steam_state
    else:
        from . import steam_state
    answer = steam_state.second_opinion(steam_path, library=Path(dll) if is_steamclient(dll) else None)
    if answer != steam_state.OK:        # the program itself asks once more (headless.py, v2.3.6)
        say(appid, f"Second opinion: {steam_state.TEXTS[answer]}")
    return answer == steam_state.OK


def run(args: argparse.Namespace) -> int:
    global _handoff_file, _out_file
    appid = args.appid
    if args.stop_file:
        try:
            _handoff_file = str(_handoff.handoff_path(args.stop_file))
            _out_file = str(_handoff.out_path(args.stop_file))
        except OSError:  # not a stop file of ours: no hand-over for this worker
            _handoff_file = _out_file = None
    debug = bool(getattr(args, "debug", False))
    endless = args.seconds == 0 and not args.achievements_only and not getattr(args, "manage", False)
    if debug:
        say(
            appid,
            f"DEBUG start pid={os.getpid()} seconds={args.seconds:.1f} endless={endless} "
            f"ach={args.achievements} ach_only={args.achievements_only} "
            f"ach_max={args.achievements_max} ach_delay={args.achievements_delay} "
            f"parent_pid={args.parent_pid} stop_file={bool(args.stop_file)}",
        )
    status(appid, "starting", "duration=endless" if endless else f"duration={format_duration(args.seconds)}")
    try:
        dll = find_dll(args.dll)
        if debug:
            say(appid, f"DEBUG dll={dll}")
        session = SteamClientSession if is_steamclient(dll) else Steamworks
        steam = session(dll, log=lambda m: say(appid, m))
    except SteamworksError as exc:
        status(appid, "error", str(exc))
        return EXIT_DLL

    try:
        method = steam.init()
    except SteamworksError as exc:
        if not _refused(exc, dll, getattr(args, "steam_path", "") or "", appid):
            status(appid, "error", str(exc))
            return EXIT_INIT
        # Steam may have been busy signing in a moment ago, so the game gets one more chance.
        time.sleep(REFUSED_RETRY_SECONDS)
        try:
            steam = session(dll, log=lambda m: say(appid, m))
            method = steam.init()
        except SteamworksError:
            status(appid, "no_licence", "Steam is signed in, but this account has no licence for this game")
            return EXIT_NO_LICENCE

    stop_logged = False

    def should_stop() -> bool:
        nonlocal stop_logged
        if _stop_requested:
            return True
        if args.stop_file and os.path.exists(args.stop_file):
            if not stop_logged:
                say(appid, "Stop file found")
                stop_logged = True
            return True
        if args.parent_pid and not _handoff.owner_alive(args.parent_pid, _handoff_file, alive=parent_alive):
            if not stop_logged:
                say(appid, "Parent process is gone")
                stop_logged = True
            return True
        return False

    if getattr(args, "manage", False):
        return _manage_achievements(steam, args, should_stop, method, dll.name)

    try:
        say(appid, f"Connected to Steam via {method} ({dll.name})")
        if args.achievements:
            status(appid, "achievements")
            try:
                planner = _pacing_planner(args)
                if args.achievements_delay > 0 or planner is not None:
                    on_unlock = lambda n, planned, name: say(appid, f"Achievement {n}/{planned}: {name}")
                elif debug:
                    on_unlock = lambda n, planned, name: say(appid, f"DEBUG Achievement {n}/{planned}: {name}")
                else:
                    on_unlock = None
                protected = _protected_names(appid, getattr(args, "steam_path", ""))
                if protected:
                    say(appid, f"{len(protected)} protected achievement(s) skipped "
                               "(server-only, Steam ignores a client unlock)")
                goals = getattr(args, "goals", None)
                shut, sets, answer = _closed_sets(steam, appid, getattr(args, "dlc_sets", ""), always=goals is not None)
                beyond = _beyond_goals(steam, goals, answer, protected | set(shut))

                def on_start(done: int, count: int) -> None:
                    # always, not only with --debug: the window counts from this number (v2.1.8)
                    say(appid, f"DEBUG Achievements at start: {done}/{count}")
                    if not getattr(args, "dlc_sets", "") and goals is None:
                        return
                    dlc_sets = _set_modules()[1]
                    found = dlc_sets.report((n for n in steam.last_skipped if n not in protected), shut, sets, beyond)
                    say(appid, f"DEBUG {dlc_sets.LINE}{found}")
                    if text := dlc_sets.sentence(found):
                        say(appid, f"Left out: {text}" if beyond else f"Out of reach on this account: {text}")

                order = None
                if planner is None and getattr(args, "achievements_natural", False):
                    order = _global_rates(appid)
                    say(appid, f"Natural unlocking: {len(order)} worldwide unlock rate(s), most common first"
                               if order else "Natural unlocking: no worldwide unlock rates, game order kept")
                unlocked, total, remaining = steam.unlock_achievements(
                    max_count=args.achievements_max,
                    delay_seconds=args.achievements_delay,
                    should_stop=should_stop,
                    on_unlock=on_unlock,
                    skip=protected | set(shut) | set(beyond),
                    order=order,
                    delay_max_seconds=getattr(args, "achievements_delay_max", 0.0),
                    planner=planner,
                    settle=getattr(planner, "settle", None),
                    on_wait=lambda n, planned, wait: say(
                        appid, f"Next achievement ({n}/{planned}) in {format_duration(wait)}"),
                    on_start=on_start,
                )
                if steam.last_refused:
                    say(appid, f"{steam.last_refused} achievement(s) refused by Steam")
                say(appid, f"Achievements: {unlocked} newly unlocked, {total} in total, {remaining} remaining, "
                           f"{sum(1 for n in steam.last_skipped if n in protected)} protected")
            except SteamworksError as exc:
                say(appid, f"Achievements skipped: {exc}")
                if args.achievements_only:
                    steam.shutdown()
                    status(appid, "error", str(exc))
                    return EXIT_OK

        if should_stop():
            finished = False
        else:
            status(appid, "saving" if args.achievements_only else "running")
            started = time.monotonic()
            end = None if endless else (started + args.seconds)
            last_report = started
            while not should_stop():
                now = time.monotonic()
                if end is not None and now >= end:
                    break
                steam.run_callbacks()
                if now - last_report >= 600:  # progress every 10 minutes
                    if end is None:
                        say(appid, f"Running for {format_duration(now - started)} (endless)")
                    else:
                        say(appid, f"Running for {format_duration(now - started)}, {format_duration(end - now)} left")
                    last_report = now
                time.sleep(0.25 if args.achievements_only else 1.0)
            finished = end is not None and time.monotonic() >= end
    finally:
        if debug:
            say(appid, f"DEBUG shutdown stop_requested={_stop_requested}")
        steam.shutdown()
    status(appid, "finished" if finished else "stopped")
    return EXIT_OK


def _manage_achievements(steam: Steamworks, args: argparse.Namespace, should_stop, method: str,
                         dll_name: str) -> int:
    """Achievement view: list every achievement, or unlock/lock exactly the named ones."""
    appid = args.appid
    try:
        say(appid, f"Connected to Steam via {method} ({dll_name})")
        protected = _protected_names(appid, getattr(args, "steam_path", ""))
        status(appid, "achievements")
        shut, _sets, answer = _closed_sets(steam, appid, getattr(args, "dlc_sets", ""),
                                           getattr(args, "sets_language", "english"))
        if args.list_achievements:
            items = steam.list_achievements(skip=protected)
            if answer is not None:
                sets = _set_modules()[0]
                book = sets.parse(answer)
                say(appid, sets.LINE + json.dumps(sets.describe(book, shut), ensure_ascii=False))
                for item in items:
                    item["set"] = book.group_of(item["name"]).id
                    if item["name"] in shut:
                        item["closed"] = sets.MISSING if shut[item["name"]] else sets.ARCHIVED
            for item in items:
                say(appid, "ACH_ITEM " + json.dumps(item, ensure_ascii=False))
            say(appid, f"ACH_LIST_DONE {len(items)}")
        changed_stats = _manage_stats(steam, args) if getattr(args, "stats", False) else False
        if changed_stats and not (args.unlock_names or args.lock_names):
            status(appid, "saving")
            end = time.monotonic() + args.seconds  # let Steam send the change to its servers
            while time.monotonic() < end and not should_stop():
                steam.run_callbacks()
                time.sleep(0.25)
        if args.unlock_names or args.lock_names:
            skip = set() if getattr(args, "allow_protected", False) else protected
            results = steam.set_achievements(args.unlock_names, args.lock_names, skip=skip, closed=shut)
            for name, result in results:
                say(appid, f"ACH_SET {result} {name}")
            status(appid, "saving")
            end = time.monotonic() + args.seconds  # let Steam send the change to its servers
            while time.monotonic() < end and not should_stop():
                steam.run_callbacks()
                time.sleep(0.25)
            # When Steam's servers turn a change down, the client puts the old state back without another word.
            now = steam.achievement_states(load=False) if any(r in ("unlocked", "locked") for _, r in results) else {}
            wanted = {"unlocked": True, "locked": False}
            back = {n for n, r in results if r in wanted and now.get(n, wanted[r]) != wanted[r]}
            for name in sorted(back):
                say(appid, f"ACH_SET reverted {name}")
            changed = sum(1 for n, r in results if r in wanted and n not in back)
            say(appid, f"ACH_SET_DONE {changed}/{len(results)}")
    except SteamworksError as exc:
        status(appid, "error", str(exc))
        steam.shutdown()
        return EXIT_OK
    steam.shutdown()
    status(appid, "finished")
    return EXIT_OK


def _stat_schema(appid: int, steam_path: str = "") -> list:
    try:
        if __package__ in (None, ""):
            from steam_idle.library import find_steam_folder
            from steam_idle.stats_editor import read_stat_schema
        else:
            from .library import find_steam_folder
            from .stats_editor import read_stat_schema
        return read_stat_schema(find_steam_folder(steam_path or ""), appid)
    except Exception:  # never let a cache problem stop the worker
        return []


def _manage_stats(steam: Steamworks, args: argparse.Namespace) -> bool:
    """Stats editor: list / set / reset. Returns True when something was changed."""
    appid = args.appid
    changed = False
    if args.reset_stats:
        ok = steam.reset_all_stats(achievements_too=args.reset_achievements_too)
        say(appid, f"STAT_RESET {'ok' if ok else 'failed'}")
        changed = changed or ok
    if args.stat_changes:
        results = steam.set_stats(args.stat_changes)
        for name, result in results:
            say(appid, f"STAT_SET {result} {name}")
        count = sum(1 for _, r in results if r == "set")
        say(appid, f"STAT_SET_DONE {count}/{len(results)}")
        changed = changed or count > 0
    if args.list_stats:
        defs = _stat_schema(appid, getattr(args, "steam_path", ""))
        values = dict(steam.list_stats([(d.name, d.kind) for d in defs])) if defs else {}
        for d in defs:
            value = values.get(d.name)
            say(appid, "STAT_ITEM " + json.dumps({
                "name": d.name, "display": d.display, "kind": d.kind, "value": value, "ok": value is not None,
                "default": d.default, "min": d.min, "max": d.max, "max_change": d.max_change,
                "increment_only": d.increment_only, "protected": d.protected,
            }, ensure_ascii=False))
        say(appid, f"STAT_LIST_DONE {len(defs)}")
    return changed


def main(argv: Optional[list[str]] = None) -> int:
    _configure_utf8_stdio()
    argv = list(sys.argv[1:] if argv is None else argv)
    args = parse_args(argv)
    if args.probe or args.persona:
        return probe(args)
    if os.environ.get("SteamAppId") != str(args.appid):
        return relaunch_with_environment(argv, args.appid)
    signal.signal(signal.SIGINT, _request_stop)
    signal.signal(signal.SIGTERM, _request_stop)
    if hasattr(signal, "SIGBREAK"):
        signal.signal(signal.SIGBREAK, _request_stop)  # Ctrl+Break / console close on Windows
    return run(args)


if __name__ == "__main__":
    sys.exit(main())
