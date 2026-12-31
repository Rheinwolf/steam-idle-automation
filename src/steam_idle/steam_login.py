"""Built-in Mini-Browser Steam Login & automatic session renewal (zero third-party deps).

Launches Microsoft Edge (pre-installed on Windows 10/11) or Chrome/Brave in a clean
chromeless ``--app`` popup window backed by an isolated profile folder under
``Documents\\Steam Idle Automation\\steam_login_profile``.

* The user logs in directly on Valve's official HTTPS ``store.steampowered.com/login/``
  page (password, Steam Guard, or mobile QR code) — this app never sees the password.
* While the Mini-Browser is open, a localhost-only DevTools Protocol (CDP) WebSocket
  reads ``sessionid`` + ``steamLoginSecure`` (including ``HttpOnly`` cookies) and
  verifies them via ``verify_session()`` before gracefully closing the browser via
  CDP ``Browser.close`` (flushing cookies cleanly and leaving zero orphan processes).
* Resilient to Microsoft Edge's Windows 11 compat-layer relauncher (passes
  ``--edge-skip-compat-layer-relaunch`` and tracks browser liveness via CDP rather
  than trusting the initial launcher PID alone).
* When the user ticks Steam's "Remember me" option, ``refresh_steam_cookies_headless()``
  can silently renew expired 24-hour ``steamLoginSecure`` tokens overnight without
  re-entering credentials.
"""

from __future__ import annotations

import base64
import json
import os
import shutil
import socket
import struct
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Iterable, Optional

from . import community_login, env_paths, qr_login
from .debug_log import dlog_debug, dlog_info, dlog_warn
from .freepackages import SteamWebSession, verify_session

STEAM_LOGIN_URL = "https://store.steampowered.com/login/?redir="
# Steam's own way to a fresh cookie: whoever is still remembered there comes back signed in (v2.0.0).
STEAM_REFRESH_URL = ("https://login.steampowered.com/jwt/refresh?redir="
                     "https%3A%2F%2Fstore.steampowered.com%2Faccount%2Flicenses%2F")
CLOSE_SECONDS = 10.0            # time for the browser to write the sign-in into its profile
# Steam's sign-in page of the community: a browser that is signed in already gets that site's own cookie from it.
COMMUNITY_LOGIN_URL = "https://steamcommunity.com/login/home/?goto=%2Fmy%2Fbadges"
COMMUNITY_WAIT_SECONDS = 9.0
CREATE_NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0


@dataclass
class LoginCaptureResult:
    ok: bool
    sessionid: str = ""
    steam_login_secure: str = ""
    account_name: str = ""
    reason: str = ""
    cancelled: bool = False
    community_secure: str = ""      # v1.8.9: steamcommunity.com has a cookie of its own
    remembered: bool = True         # False: "Remember me" was not ticked, no quiet renewal possible


SIGNED_OUT = "signed_out"           # the saved sign-in is gone; anything else can work at the next try
SIGNED_OUT_SECONDS = 6.0            # that long the profile gets to load its cookies
renewable: Optional[bool] = None    # v3.7.3: can the login renew itself? None = nobody has looked yet


def set_renewable(value: Optional[bool]) -> None:
    global renewable
    renewable = value


def find_chromium_browser(extra_paths: Optional[Iterable[Path]] = None) -> Optional[Path]:
    """Locate Microsoft Edge, Chrome, Brave, or Chromium for the Mini-Browser window."""
    candidates: list[Path] = list(extra_paths or [])
    if sys.platform == "win32":
        pf86 = os.environ.get("ProgramFiles(x86)", "")
        pf = os.environ.get("ProgramFiles", "")
        local = os.environ.get("LocalAppData", "")
        for base, rel in (
            (pf86, "Microsoft/Edge/Application/msedge.exe"),
            (pf, "Microsoft/Edge/Application/msedge.exe"),
            (local, "Microsoft/Edge/Application/msedge.exe"),
            (pf, "Google/Chrome/Application/chrome.exe"),
            (pf86, "Google/Chrome/Application/chrome.exe"),
            (local, "Google/Chrome/Application/chrome.exe"),
            (pf, "BraveSoftware/Brave-Browser/Application/brave.exe"),
            (local, "BraveSoftware/Brave-Browser/Application/brave.exe"),
            (local, "Vivaldi/Application/vivaldi.exe"),
        ):
            if base:
                candidates.append(Path(base) / rel)
    elif sys.platform == "darwin":
        for apps_root in (Path("/Applications"), Path.home() / "Applications"):
            candidates.extend([
                apps_root / "Google Chrome.app/Contents/MacOS/Google Chrome",
                apps_root / "Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
                apps_root / "Brave Browser.app/Contents/MacOS/Brave Browser",
                apps_root / "Chromium.app/Contents/MacOS/Chromium",
                apps_root / "Vivaldi.app/Contents/MacOS/Vivaldi",
            ])
    else:
        for cmd in (
            "google-chrome", "google-chrome-stable", "chromium", "chromium-browser",
            "brave-browser", "microsoft-edge", "microsoft-edge-stable", "vivaldi", "vivaldi-stable",
        ):
            found = shutil.which(cmd)
            if found:
                candidates.append(Path(found))
        for fixed in (
            Path("/usr/bin/google-chrome"),
            Path("/usr/bin/chromium"),
            Path("/usr/bin/chromium-browser"),
            Path("/snap/bin/chromium"),
            Path("/usr/bin/brave-browser"),
            Path("/usr/bin/microsoft-edge"),
        ):
            candidates.append(fixed)

    for path in candidates:
        try:
            if path.is_file():
                return path
        except OSError:
            continue
    return None


def _pick_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


# -- minimal RFC 6455 WebSocket client for localhost CDP ---------------------

def encode_ws_frame(payload: bytes, opcode: int = 0x1, mask_key: Optional[bytes] = None) -> bytes:
    """Encode one masked client->server WebSocket frame (RFC 6455)."""
    mask = mask_key if (mask_key is not None and len(mask_key) == 4) else os.urandom(4)
    header = bytearray([0x80 | (opcode & 0x0F)])
    n = len(payload)
    if n < 126:
        header.append(0x80 | n)
    elif n < 65536:
        header.append(0x80 | 126)
        header += struct.pack("!H", n)
    else:
        header.append(0x80 | 127)
        header += struct.pack("!Q", n)
    header += mask
    masked = bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
    return bytes(header) + masked


def _recv_exact(sock: socket.socket, n: int) -> bytes:
    out = bytearray()
    while len(out) < n:
        chunk = sock.recv(n - len(out))
        if not chunk:
            raise EOFError("WebSocket closed")
        out += chunk
    return bytes(out)


def recv_ws_message(sock: socket.socket) -> str:
    """Receive one full text message (handling fragmentation and Ping/Pong frames)."""
    fragments: list[bytes] = []
    while True:
        b1, b2 = _recv_exact(sock, 2)
        fin = bool(b1 & 0x80)
        opcode = b1 & 0x0F
        masked = bool(b2 & 0x80)
        length = b2 & 0x7F
        if length == 126:
            length = struct.unpack("!H", _recv_exact(sock, 2))[0]
        elif length == 127:
            length = struct.unpack("!Q", _recv_exact(sock, 8))[0]
        mask = _recv_exact(sock, 4) if masked else b""
        data = _recv_exact(sock, length)
        if masked:
            data = bytes(b ^ mask[i % 4] for i, b in enumerate(data))

        if opcode == 0x8:  # Close
            raise EOFError("WebSocket closed by peer")
        if opcode == 0x9:  # Ping -> reply Pong
            sock.sendall(encode_ws_frame(data, opcode=0xA))
            continue
        if opcode == 0xA:  # Pong
            continue
        if opcode in (0x0, 0x1, 0x2):
            fragments.append(data)
            if fin:
                return b"".join(fragments).decode("utf-8", errors="replace")


def _cdp_websocket_url(port: int, timeout: float = 1.5) -> Optional[str]:
    url = f"http://127.0.0.1:{port}/json/version"
    try:
        with urllib.request.urlopen(url, timeout=timeout) as resp:
            info = json.loads(resp.read().decode("utf-8", errors="replace"))
        ws = info.get("webSocketDebuggerUrl")
        return str(ws) if ws else None
    except (urllib.error.URLError, TimeoutError, OSError, ValueError):
        return None


def _cdp_has_open_pages(port: int, timeout: float = 1.5) -> Optional[bool]:
    """Return True if at least one page target is open, False if all closed, None if CDP is unreachable."""
    url = f"http://127.0.0.1:{port}/json/list"
    try:
        with urllib.request.urlopen(url, timeout=timeout) as resp:
            targets = json.loads(resp.read().decode("utf-8", errors="replace"))
        if not isinstance(targets, list):
            return False
        return any(isinstance(t, dict) and t.get("type") == "page" for t in targets)
    except (urllib.error.URLError, TimeoutError, OSError, ValueError):
        return None


def _cdp_command(ws_url: str, method: str, params: Optional[dict] = None,
                 timeout: float = 4.0) -> Optional[dict]:
    """Send one CDP JSON-RPC command over localhost WebSocket and return its ``result`` dict."""
    parsed = urllib.parse.urlparse(ws_url)
    host = parsed.hostname or "127.0.0.1"
    port = parsed.port or 80
    path = parsed.path or "/"
    if parsed.query:
        path += "?" + parsed.query

    try:
        # v1.2.7: connecting can fail too (window closed by the user -> "connection refused",
        # dying browser -> timeout). Both count as "unreachable" like every other socket error,
        # otherwise the exception escaped and left the login button stuck on "Cancel login".
        sock = socket.create_connection((host, port), timeout=timeout)
    except OSError:
        return None
    sock.settimeout(timeout)
    try:
        key = base64.b64encode(os.urandom(16)).decode("ascii")
        handshake = (
            f"GET {path} HTTP/1.1\r\n"
            f"Host: {host}:{port}\r\n"
            "Upgrade: websocket\r\n"
            "Connection: Upgrade\r\n"
            f"Sec-WebSocket-Key: {key}\r\n"
            "Sec-WebSocket-Version: 13\r\n\r\n"
        )
        sock.sendall(handshake.encode("ascii"))
        buf = b""
        while b"\r\n\r\n" not in buf:
            chunk = sock.recv(4096)
            if not chunk:
                return None
            buf += chunk
        status_line = buf.split(b"\r\n", 1)[0]
        if b"101 " not in status_line:
            return None

        req_id = 1
        payload: dict = {"id": req_id, "method": method}
        if params:
            payload["params"] = params
        sock.sendall(encode_ws_frame(json.dumps(payload).encode("utf-8")))
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            msg = json.loads(recv_ws_message(sock))
            if msg.get("id") == req_id:
                res = msg.get("result")
                return res if isinstance(res, dict) else {}
        return None
    except (OSError, EOFError, ValueError):
        return None
    finally:
        try:
            sock.close()
        except OSError:
            pass


def _cdp_fetch_cookies(ws_url: str, timeout: float = 4.0) -> Optional[list[dict]]:
    """Query ``Storage.getCookies`` over localhost CDP WebSocket. Returns ``None`` if unreachable."""
    res = _cdp_command(ws_url, "Storage.getCookies", timeout=timeout)
    if res is None:
        return None
    cookies = res.get("cookies")
    return cookies if isinstance(cookies, list) else []


def _cdp_browser_close(ws_url: str) -> None:
    """Gracefully ask Chromium/Edge to flush cookies and close the entire isolated instance."""
    _cdp_command(ws_url, "Browser.close", timeout=2.0)


def login_is_remembered(cookies: Iterable[dict]) -> bool:
    """Does Steam's long-lived sign-in outlast the browser? Only then can it be renewed quietly."""
    return any(isinstance(c, dict) and str(c.get("name") or "").startswith("steamRefresh") and not c.get("session")
               and str(c.get("domain") or "").lower().lstrip(".") == "login.steampowered.com" for c in cookies)


def _close_browser(proc: subprocess.Popen, ws_url: Optional[str], port: int) -> None:
    """Let the browser end by itself; only one that does not is ended.

    Before v2.0.0 it was ended right after "please close". Then it often had no time to save its
    cookies, the sign-in was lost and the quiet renewal never worked.
    """
    if ws_url:
        dlog_debug("login", "Sending CDP Browser.close to flush cookies cleanly.")
        launcher_gone = proc.poll() is not None     # Edge can hand over to a child process
        _cdp_browser_close(ws_url)
        until = time.monotonic() + CLOSE_SECONDS
        while time.monotonic() < until:
            if launcher_gone:
                if _cdp_websocket_url(port, timeout=0.5) is None:
                    time.sleep(1.5)                 # the port closes a little before the files do
                    return
            elif proc.poll() is not None:
                return
            time.sleep(0.1)
        dlog_warn("login", "Mini-Browser did not close by itself; the sign-in may not be saved.")
    _terminate_process(proc)


def extract_steam_store_cookies(cookies: Iterable[dict]) -> tuple[str, str]:
    """Extract ``(sessionid, steamLoginSecure)`` for ``store.steampowered.com`` from CDP cookie dicts."""
    best_sid = ""
    best_sid_rank = -1
    best_login = ""
    best_login_rank = -1

    for c in cookies:
        if not isinstance(c, dict):
            continue
        name = str(c.get("name") or "")
        value = str(c.get("value") or "").strip()
        if not value or name not in ("sessionid", "steamLoginSecure"):
            continue
        domain = str(c.get("domain") or "").lower().lstrip(".")
        if domain == "store.steampowered.com":
            rank = 3
        elif domain == "steampowered.com":
            rank = 2
        elif domain.endswith(".steampowered.com") and not domain.startswith(("help.", "login.", "checkout.")):
            rank = 1
        else:
            continue

        if name == "sessionid" and rank > best_sid_rank:
            best_sid, best_sid_rank = value, rank
        elif name == "steamLoginSecure" and ("%7C%7C" in value or "||" in value) and rank > best_login_rank:
            best_login, best_login_rank = value, rank

    return best_sid, best_login


def extract_community_cookie(cookies: Iterable[dict]) -> str:
    """The ``steamLoginSecure`` of ``steamcommunity.com``, "" when there is none."""
    for c in cookies:
        if isinstance(c, dict) and c.get("name") == "steamLoginSecure" \
                and str(c.get("domain") or "").lower().lstrip(".") == "steamcommunity.com":
            return str(c.get("value") or "").strip()
    return ""


def _community_cookie(ws_url: str, store_secure: str, stop: threading.Event) -> str:
    """Wait for the community's own cookie; after a moment its sign-in page is asked for it.

    Without one the login still counts: the store works, only the community pages do not.
    """
    steamid, _token = community_login.split(store_secure)
    if steamid is None:
        return ""
    start, asked = time.monotonic(), False
    while not stop.is_set() and time.monotonic() - start < COMMUNITY_WAIT_SECONDS:
        cookies = _cdp_fetch_cookies(ws_url, timeout=3.0)
        if cookies is None:
            break
        value = extract_community_cookie(cookies)
        if community_login.usable(value, steamid):
            community_login.remember(value)
            dlog_info("login", "steamcommunity.com login captured too")
            return value
        if not asked and time.monotonic() - start >= 1.5:
            asked = True
            _cdp_command(ws_url, "Target.createTarget", {"url": COMMUNITY_LOGIN_URL, "background": True}, timeout=3.0)
        time.sleep(0.3)
    dlog_info("login", "no steamcommunity.com login in the Mini-Browser")
    return ""


def _cleanup_stale_profile_processes(profile_dir: Path) -> None:
    """Close any leftover Mini-Browser process holding a lock on ``profile_dir`` (never touches user's browser)."""
    resolved = str(profile_dir.resolve())
    marker = resolved.lower()
    if "steam_login_profile" not in marker:
        return  # safety guard: only ever target our dedicated isolated profile folder
    dlog_debug("login", f"Checking stale browser processes locking profile: {profile_dir}")
    if sys.platform != "win32":
        pkill = shutil.which("pkill")
        if pkill:
            try:
                subprocess.run(
                    [pkill, "-f", "--", "--user-data-dir=" + env_paths.ere_escape(resolved)],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    stdin=subprocess.DEVNULL,
                    timeout=5,
                )
            except Exception as exc:
                dlog_debug("login", f"POSIX stale profile cleanup skipped/error: {exc}")
        return
    ps = (
        "$m = '" + marker.replace("'", "''") + "'; "
        "Get-CimInstance Win32_Process -Filter \"Name='msedge.exe' OR Name='chrome.exe' OR Name='brave.exe'\" "
        "-ErrorAction SilentlyContinue | "
        "Where-Object { $_.CommandLine -and $_.CommandLine.ToLower().Contains($m) } | "
        "ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }"
    )
    try:
        subprocess.run(
            ["powershell", "-NoProfile", "-NonInteractive", "-WindowStyle", "Hidden", "-Command", ps],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            stdin=subprocess.DEVNULL,
            timeout=5,
            creationflags=CREATE_NO_WINDOW,
        )
    except Exception as exc:
        dlog_debug("login", f"Stale profile cleanup skipped/error: {exc}")


def clear_login_profile(profile_dir: Path) -> bool:
    """Remove the isolated Mini-Browser profile directory (signs out saved Steam login)."""
    community_login.forget()
    set_renewable(None)
    _cleanup_stale_profile_processes(profile_dir)
    if not profile_dir.exists():
        dlog_debug("login", f"clear_login_profile: directory does not exist ({profile_dir})")
        return False
    try:
        shutil.rmtree(profile_dir)
        dlog_info("login", f"Cleared Mini-Browser login profile: {profile_dir}")
        return True
    except OSError as exc:
        dlog_warn("login", f"Could not clear Mini-Browser login profile ({profile_dir}): {exc}")
        return False


def _terminate_process(proc: subprocess.Popen) -> None:
    if proc.poll() is not None:
        return
    try:
        proc.terminate()
        proc.wait(timeout=3.0)
    except Exception:
        try:
            proc.kill()
            proc.wait(timeout=2.0)
        except Exception:
            pass


def capture_steam_login(
    profile_dir: Path,
    *,
    headless: bool = False,
    timeout_seconds: float = 300.0,
    ignore_expired_token: str = "",
    stop_event: Optional[threading.Event] = None,
    on_status: Optional[Callable[[str], None]] = None,
    browser_path: Optional[Path] = None,
    verify_fn: Callable[[SteamWebSession], tuple[bool, str]] = verify_session,
) -> LoginCaptureResult:
    """Open the Steam Login Mini-Browser (or silent headless refresh) and capture valid cookies.

    Only returns ``ok=True`` once ``verify_fn`` confirms the captured ``sessionid`` +
    ``steamLoginSecure`` pair is genuinely signed in on ``store.steampowered.com``.
    """
    stop = stop_event or threading.Event()
    exe = browser_path or find_chromium_browser()
    if exe is None:
        dlog_warn("login", "No Chromium browser (Edge/Chrome/Brave) found for Mini-Browser login.")
        return LoginCaptureResult(ok=False, reason="No Chromium browser (Edge/Chrome/Brave) found.")

    profile_dir.mkdir(parents=True, exist_ok=True)
    # Clear any stale orphan still locking our isolated profile folder so Edge/Chrome opens cleanly
    if browser_path is None:
        _cleanup_stale_profile_processes(profile_dir)
    port = _pick_free_port()
    target_url = STEAM_REFRESH_URL if headless else STEAM_LOGIN_URL

    cmd = [
        str(exe),
        f"--user-data-dir={profile_dir}",
        f"--remote-debugging-port={port}",
        "--remote-debugging-address=127.0.0.1",
        "--no-first-run",
        "--no-default-browser-check",
        "--disable-extensions",
        "--disable-sync",
        "--disable-background-mode",
        "--no-service-autorun",
    ]
    if exe.name.lower() == "msedge.exe":
        # Prevent Windows 11 Edge compat-layer from re-spawning a child PID and exiting the launcher immediately
        cmd.append("--edge-skip-compat-layer-relaunch")
    if headless:
        cmd.extend(["--headless=new", "--disable-gpu", target_url])
    else:
        cmd.extend([f"--app={target_url}", "--window-size=540,740"])

    dlog_info("login", f"Launching Mini-Browser ({exe.name}, headless={headless}, port={port}, target={target_url})")
    dlog_debug("login", f"Mini-Browser cmd={cmd}")

    creationflags = CREATE_NO_WINDOW if headless else 0
    try:
        proc = subprocess.Popen(
            cmd,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            stdin=subprocess.DEVNULL,
            creationflags=creationflags,
        )
    except OSError as exc:
        dlog_warn("login", f"Failed to start Mini-Browser ({exe}): {exc}")
        return LoginCaptureResult(ok=False, reason=str(exc))

    dlog_debug("login", f"Mini-Browser started pid={getattr(proc, 'pid', None)}")
    ws_url: Optional[str] = None
    if not headless:
        window_open.set()
    try:
        if on_status is not None:
            on_status("starting")
        # Wait for CDP to come up — DO NOT abort immediately on proc.poll() != None because
        # Edge/Chrome launchers can re-parent into a child process that keeps CDP alive!
        ws_deadline = time.monotonic() + 15.0
        proc_exited_at: Optional[float] = None
        while not stop.is_set() and time.monotonic() < ws_deadline:
            ws_url = _cdp_websocket_url(port)
            if ws_url:
                dlog_debug("login", f"CDP ready on port={port} ws_url={ws_url}")
                break
            if proc.poll() is not None:
                rc = getattr(proc, "returncode", None)
                if proc_exited_at is None:
                    proc_exited_at = time.monotonic()
                    dlog_debug("login", f"Initial browser launcher pid={getattr(proc, 'pid', None)} exited (rc={rc}); still waiting up to 5s for child CDP on port={port}")
                elif time.monotonic() - proc_exited_at >= 5.0:
                    dlog_warn("login", f"Mini-Browser exited before CDP became reachable (rc={rc})")
                    return LoginCaptureResult(ok=False, cancelled=True, reason="window_closed")
            time.sleep(0.25)

        if stop.is_set():
            dlog_info("login", "Mini-Browser login cancelled before CDP ready.")
            return LoginCaptureResult(ok=False, cancelled=True, reason="cancelled")
        if not ws_url:
            dlog_warn("login", f"Mini-Browser DevTools port={port} did not respond within 15s.")
            return LoginCaptureResult(ok=False, reason="Mini-Browser DevTools port did not respond.")

        if on_status is not None:
            on_status("waiting_login")

        deadline = time.monotonic() + max(5.0, float(timeout_seconds))
        last_failed_pair: tuple[str, str] = ("", ignore_expired_token.strip())
        last_verify_at = 0.0
        empty_since: Optional[float] = None
        last_cookie_sig: Optional[tuple[int, bool, bool]] = None
        cdp_miss_streak = 0
        no_page_streak = 0

        while not stop.is_set() and time.monotonic() < deadline:
            cookies = _cdp_fetch_cookies(ws_url, timeout=3.0)
            if cookies is None:
                cdp_miss_streak += 1
                dlog_debug("login", f"CDP Storage.getCookies returned None (streak={cdp_miss_streak})")
                if cdp_miss_streak >= 2:
                    dlog_info("login", "Mini-Browser closed (CDP unreachable).")
                    return LoginCaptureResult(ok=False, cancelled=True, reason="window_closed")
            else:
                cdp_miss_streak = 0
                if not headless:
                    has_pages = _cdp_has_open_pages(port, timeout=1.5)
                    if has_pages is False:
                        no_page_streak += 1
                        dlog_debug("login", f"CDP /json/list reported 0 open pages (streak={no_page_streak})")
                        if no_page_streak >= 2:
                            dlog_info("login", "Mini-Browser window closed by user (0 open pages).")
                            return LoginCaptureResult(ok=False, cancelled=True, reason="window_closed")
                    elif has_pages is True:
                        no_page_streak = 0

                sid, login_sec = extract_steam_store_cookies(cookies)
                sig = (len(cookies), bool(sid), bool(login_sec))
                if sig != last_cookie_sig:
                    dlog_debug(
                        "login",
                        f"CDP cookies snapshot: total={len(cookies)}, session cookie {'yes' if sid else 'no'}, "
                        f"store sign-in {'yes' if login_sec else 'no'}",
                    )
                    last_cookie_sig = sig
                if headless:                # nothing here that Steam could turn into a login: no use waiting
                    if login_sec or login_is_remembered(cookies):
                        empty_since = None
                    elif empty_since is None:
                        empty_since = time.monotonic()
                    elif time.monotonic() - empty_since >= SIGNED_OUT_SECONDS:
                        dlog_info("login", "The Mini-Browser profile is not signed in (any more): sign in once under Free Packages.")
                        return LoginCaptureResult(ok=False, reason=SIGNED_OUT)
                if login_sec:
                    now = time.monotonic()
                    pair = (sid, login_sec)
                    should_check = (
                        (login_sec != ignore_expired_token.strip() and pair != last_failed_pair)
                        or (now - last_verify_at >= 4.0)
                    )
                    if should_check:
                        last_verify_at = now
                        sess = SteamWebSession(sid or "pending", login_sec)
                        ok, info = verify_fn(sess)
                        dlog_debug("login", f"verify_session on captured cookies -> ok={ok} info={info!r}")
                        if ok:
                            final_sid = sess.current_sessionid() or sid
                            if final_sid and final_sid != "pending":
                                dlog_info("login", f"Mini-Browser login verified for account={info!r} (headless={headless})")
                                community = _community_cookie(ws_url, login_sec, stop)
                                if not headless:
                                    qr_login.drop_other_token(profile_dir, login_sec)
                                remembered = login_is_remembered(_cdp_fetch_cookies(ws_url, timeout=3.0) or cookies)
                                dlog_info("login", f"sign-in kept for quiet renewal: {'yes' if remembered else 'no'}")
                                set_renewable(remembered)
                                return LoginCaptureResult(
                                    ok=True,
                                    sessionid=final_sid,
                                    steam_login_secure=login_sec,
                                    account_name=info,
                                    community_secure=community,
                                    remembered=remembered,
                                )
                        last_failed_pair = pair

            step_end = time.monotonic() + 0.8
            while not stop.is_set() and time.monotonic() < step_end:
                time.sleep(0.15)

        if stop.is_set():
            dlog_info("login", "Mini-Browser login cancelled via stop_event.")
            return LoginCaptureResult(ok=False, cancelled=True, reason="cancelled")
        dlog_warn("login", f"Mini-Browser login timed out after {timeout_seconds:.0f}s (headless={headless}).")
        return LoginCaptureResult(ok=False, reason="timeout")
    finally:
        try:
            _close_browser(proc, ws_url, port)
        finally:
            if not headless:
                window_open.clear()
        dlog_debug("login", f"Mini-Browser cleanup done pid={getattr(proc, 'pid', None)} rc={proc.poll()}")


_refresh_lock = threading.Lock()
window_open = threading.Event()     # somebody is signing in right now


def refresh_steam_cookies_headless(
    profile_dir: Path,
    *,
    ignore_expired_token: str = "",
    stop_event: Optional[threading.Event] = None,
    timeout_seconds: float = 20.0,
) -> LoginCaptureResult:
    """Silently renew ``sessionid`` + ``steamLoginSecure`` using the saved Mini-Browser profile.

    One at a time: opening the profile ends every other browser that still has it open. After an
    update Free Packages and the start of the window ask at almost the same moment (v1.8.1).
    """
    if not profile_dir.is_dir():
        return LoginCaptureResult(ok=False, reason="no_profile")
    while True:
        if window_open.is_set():        # a second browser would close the sign-in window
            return LoginCaptureResult(ok=False, reason="window_open")
        if stop_event is not None and stop_event.is_set():      # asked first: the lock may be free by now
            return LoginCaptureResult(ok=False, cancelled=True, reason="cancelled")
        if _refresh_lock.acquire(timeout=0.2):
            break
    try:
        kept = qr_login.renew_saved(profile_dir, ignore_expired_token)      # v2.0.3: approved on the phone once
        if kept is not None and kept.ok:
            if kept.community_secure:
                community_login.remember(kept.community_secure)
            set_renewable(True)
            return LoginCaptureResult(ok=True, sessionid=kept.sessionid, steam_login_secure=kept.steam_login_secure,
                                      account_name=kept.account_name, community_secure=kept.community_secure)
        if kept is not None and not any((profile_dir / name).exists() for name in ("Local State", "Default")):
            if kept.reason in (qr_login.ERR_DENIED, qr_login.ERR_EXPIRED):
                set_renewable(False)
            return LoginCaptureResult(ok=False, reason=kept.reason)     # the Mini-Browser was never used here
        res = capture_steam_login(
            profile_dir,
            headless=True,
            timeout_seconds=timeout_seconds,
            ignore_expired_token=ignore_expired_token,
            stop_event=stop_event,
        )
        # A sign-in from the phone that only had a bad moment is still there.
        if res.reason == SIGNED_OUT and (kept is None or kept.reason in (qr_login.ERR_DENIED, qr_login.ERR_EXPIRED)):
            set_renewable(False)
        return res
    finally:
        _refresh_lock.release()
