"""Sets up the user's own letter box at Cloudflare and checks the way through Tailscale (v4.5.9).

The user makes a token on a prefilled page of Cloudflare and pastes it once. The program puts
``relay_worker.js`` into their account with it and forgets it: it is neither stored nor written to the log.
"""
from __future__ import annotations

import datetime
import json
import os
import re
import secrets
import shutil
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Callable, Optional

from . import remote_relay as rr
from .remote_server import address_kind

CLOUDFLARE = "https://api.cloudflare.com/client/v4"
SIGN_UP = "https://dash.cloudflare.com/sign-up"
COMPATIBILITY = "2026-06-01"
# what "disconnect" writes into the settings
FORGET = {"remote_relay": False, "remote_relay_url": "", "remote_relay_access": "", "remote_relay_key": ""}
CLASS, MIGRATION = "RelayBox", "v1"
READY_SECONDS = 150.0               # a new address at Cloudflare needs a moment until the world knows it
_LETTERS = "abcdefghijkmnpqrstuvwxyz23456789"


def token_url() -> str:
    """Cloudflare's page "create token" with the two rights already chosen."""
    rights = [{"key": "workers_scripts", "type": "edit"}, {"key": "account_settings", "type": "read"}]
    return "https://dash.cloudflare.com/profile/api-tokens?" + urllib.parse.urlencode({
        "permissionGroupKeys": json.dumps(rights, separators=(",", ":")), "accountId": "*", "zoneId": "all",
        "name": "Steam Idle Automation"})


def worker_source() -> str:
    """``relay_worker.js`` next to this module, in the source tree and in the built program."""
    base = getattr(sys, "_MEIPASS", None)
    places = [Path(__file__).resolve().parent, *([Path(base) / "steam_idle"] if base else [])]
    for place in places:
        if (place / "relay_worker.js").is_file():
            return (place / "relay_worker.js").read_text(encoding="utf-8")
    raise SetupError("http", "relay_worker.js")


class SetupError(Exception):
    """code: token (wrong or expired) | rights | account | net | http | slow"""

    def __init__(self, code: str, detail: str = "") -> None:
        super().__init__(detail or code)
        self.code, self.detail = code, detail


def _multipart(metadata: dict[str, Any], source: str) -> tuple[bytes, str]:
    edge = "sia" + secrets.token_hex(16)
    parts = (('name="metadata"', "application/json", json.dumps(metadata)),
             ('name="worker.js"; filename="worker.js"', "application/javascript+module", source))
    body = "".join(f"--{edge}\r\nContent-Disposition: form-data; {name}\r\nContent-Type: {kind}\r\n\r\n{text}\r\n"
                   for name, kind, text in parts) + f"--{edge}--\r\n"
    return body.encode("utf-8"), f"multipart/form-data; boundary={edge}"


class Cloudflare:
    def __init__(self, token: str, *, base: str = CLOUDFLARE,
                 opener: Callable[..., Any] = urllib.request.urlopen) -> None:
        self._token, self._base, self._opener = token, base, opener

    def call(self, method: str, path: str, body: Any = None, kind: str = "application/json", *, missing: Any = None) -> Any:
        """``result`` of the answer. ``missing`` is returned instead of an error 404 when given."""
        data = body if isinstance(body, bytes) or body is None else json.dumps(body).encode("utf-8")
        headers = {"Authorization": "Bearer " + self._token, "User-Agent": rr.USER_AGENT}
        if data is not None:
            headers["Content-Type"] = kind
        try:
            with self._opener(urllib.request.Request(self._base + path, data=data, headers=headers, method=method),
                              timeout=40) as answer:
                return json.loads(answer.read()).get("result")
        except urllib.error.HTTPError as exc:
            with exc:
                try:
                    problems = json.loads(exc.read()).get("errors") or []
                    text = "; ".join(f"{p.get('message')} ({p.get('code')})" for p in problems)
                except (ValueError, AttributeError, OSError):
                    text = ""
            if exc.code == 404 and missing is not None:
                return missing
            text = (text or f"HTTP {exc.code}")[:300]
            code = {400: "token" if "header" in text.lower() or "token" in text.lower() else "http",
                    401: "token", 403: "rights"}.get(exc.code, "net" if exc.code >= 500 else "http")
            raise SetupError(code, text) from exc
        except OSError as exc:
            reason = getattr(exc, "reason", None)
            raise SetupError("net", type(reason if isinstance(reason, Exception) else exc).__name__) from exc
        except (ValueError, AttributeError) as exc:
            raise SetupError("http", "answer") from exc


def clean_token(text: str) -> str:
    """"" = this cannot be a token."""
    found = re.fullmatch(r"(?:Bearer\s+)?([-_A-Za-z0-9]{30,200})", (text or "").strip())
    return found[1] if found else ""


def _word(length: int) -> str:
    return "".join(secrets.choice(_LETTERS) for _ in range(length))


def script_name(url: str) -> str:
    """The box of an earlier setup is replaced instead of making a second one."""
    found = re.fullmatch(r"https://(steam-idle-relay-[a-z0-9]+)\.[-a-z0-9]+\.workers\.dev", url or "")
    return found[1] if found else "steam-idle-relay-" + _word(5)


def set_up(token: str, old_url: str = "", keep: tuple[str, str] = ("", ""), *, step: Callable[[int], None] = lambda _n: None,
           base: str = CLOUDFLARE, opener: Callable[..., Any] = urllib.request.urlopen,
           ready: Optional[Callable[[str, str], bool]] = None, sleep: Callable[[float], None] = time.sleep,
           stop: Callable[[], bool] = lambda: False) -> dict[str, str]:
    """Puts the box into the account; returns the settings to store. Raises :class:`SetupError`.
    ``keep`` = PC key and letter key of a box that only gets its new program.
    ``step`` is called with 1 (account), 2 (box), 3 (waiting until it answers)."""
    token = clean_token(token)
    if not token:
        raise SetupError("token")
    cf = Cloudflare(token, base=base, opener=opener)
    step(1)
    accounts = [a for a in cf.call("GET", "/accounts?per_page=50") or [] if isinstance(a, dict) and a.get("id")]
    if not accounts:
        raise SetupError("account")
    name = script_name(old_url)
    account, script = None, None
    for a in accounts:              # nearly always one; the box may already be in one of them
        home = f"/accounts/{urllib.parse.quote(str(a['id']))}/workers"
        script = next((s for s in cf.call("GET", home + "/scripts") or [] if s.get("id") == name), None)
        account = account or home
        if script:
            account = home
            break
    assert account is not None
    found = cf.call("GET", account + "/subdomain", missing={}) or {}
    sub = str(found.get("subdomain") or "")
    for attempt in range(3):
        if sub:
            break
        try:
            sub = str((cf.call("PUT", account + "/subdomain", {"subdomain": "sia-" + _word(8)}) or {}).get("subdomain") or "")
        except SetupError as exc:
            if exc.code != "http" or attempt == 2:
                raise
    if not re.fullmatch(r"[-a-z0-9]+", sub):
        raise SetupError("http", "workers.dev")
    step(2)
    access, key = keep if script and all(keep) else (rr.new_key(), rr.new_key())
    metadata: dict[str, Any] = {
        "main_module": "worker.js", "compatibility_date": COMPATIBILITY, "observability": {"enabled": False},
        "bindings": [{"type": "durable_object_namespace", "name": "BOX", "class_name": CLASS},
                     {"type": "secret_text", "name": "ACCESS_PC", "text": access},
                     {"type": "secret_text", "name": "ACCESS", "text": rr.phone_access(access)}]}
    if not (script and script.get("migration_tag") == MIGRATION):
        metadata["migrations"] = {"new_tag": MIGRATION, "new_sqlite_classes": [CLASS]}
    if script:              # what the owner added by hand (Apple's push key, docs/APPLE.md) stays
        metadata["keep_bindings"] = ["secret_text"]
    body, kind = _multipart(metadata, worker_source())
    cf.call("PUT", f"{account}/scripts/{name}", body, kind)
    cf.call("POST", f"{account}/scripts/{name}/subdomain", {"enabled": True, "previews_enabled": False})
    url = f"https://{name}.{sub}.workers.dev"
    step(3)
    ready = ready or answers
    tries = int(READY_SECONDS / 3)
    for _ in range(tries):
        if stop():
            raise SetupError("slow")
        if ready(url, access):
            return {"remote_relay_url": url, "remote_relay_access": access, "remote_relay_key": key}
        sleep(3)
    raise SetupError("slow")


def keys_of_old_box(settings: Any) -> tuple[str, str]:
    """For the command line: the keys of a box that works, but with an older program; else ("", "")."""
    o = rr.options_from(settings)
    if not rr.is_set_up(o) or answers(o["remote_relay_url"], o["remote_relay_access"]) \
            or not answers(o["remote_relay_url"], o["remote_relay_access"], 1):
        return "", ""
    return o["remote_relay_access"], o["remote_relay_key"]


def answers(url: str, access: str, version: int = rr.RELAY_VERSION) -> bool:
    """The box is there and has the version this program needs."""
    try:
        got = json.loads(rr.request(url, access, "/health", timeout=10))
        return got.get("relay") == 1 and int(got.get("version") or 0) >= version
    except (rr.RelayError, ValueError, AttributeError, TypeError):
        return False


class Setup:
    """The setup in a thread of its own; the windows look at ``running`` and ``text`` once a second."""

    def __init__(self, tr: Callable[[], Callable[..., str]], done: Callable[[dict[str, str]], None],
                 work: Callable[..., dict[str, str]] = set_up) -> None:
        self._tr, self._done, self._work = tr, done, work
        self.running, self.failed, self.text = False, False, ""

    def start(self, token: str, old_url: str, keep: tuple[str, str] = ("", "")) -> None:
        if self.running:
            return
        self.running, self.failed, self.text = True, False, self._tr()("rl_step_1")
        threading.Thread(target=self._run, args=(token, old_url, keep), name="phone-relay-setup", daemon=True).start()

    def _step(self, number: int) -> None:
        self.text = self._tr()(f"rl_step_{number}")

    def _run(self, token: str, old_url: str, keep: tuple[str, str]) -> None:
        t = self._tr()
        try:
            self._done(self._work(token, old_url, keep, step=self._step))
            self.text = t("rl_done")
        except SetupError as exc:
            self.failed, self.text = True, t("rl_setup_" + exc.code, error=exc.detail)
        except Exception as exc:  # noqa: BLE001 - the button must come back
            self.failed, self.text = True, t("rl_setup_http", error=type(exc).__name__)
        finally:
            self.running = False


def said(t: Callable[..., str], relay: dict[str, Any], setup: Setup) -> str:
    """The line under the buttons: what the setup or the last test says. ``relay`` = ``Relay.state()``."""
    return t("rl_testing") if relay["testing"] else setup.text or relay["tested"]


# -- Tailscale: the other way, and why it may not work ----------------------------------------------------
PHONES = ("ios", "android")


def tailscale_program() -> str:
    places = [shutil.which("tailscale"), "/Applications/Tailscale.app/Contents/MacOS/Tailscale",
              *(str(Path(os.environ[v]) / "Tailscale" / "tailscale.exe")
                for v in ("ProgramFiles", "ProgramFiles(x86)") if os.environ.get(v))]
    return next((p for p in places if p and Path(p).is_file()), "")


def tailscale_status(program: str) -> dict[str, Any]:
    flags = {"creationflags": subprocess.CREATE_NO_WINDOW} if sys.platform == "win32" else {}
    done = subprocess.run([program, "status", "--json"], capture_output=True, timeout=15, check=False,
                          stdin=subprocess.DEVNULL, **flags)
    got = json.loads(done.stdout.decode("utf-8", "replace"))
    return got if isinstance(got, dict) else {}


def _seen(text: Any) -> str:
    """Steam-style local time of ``LastSeen``; "" = never."""
    try:
        at = datetime.datetime.fromisoformat(re.sub(r"\.\d+", "", str(text)).replace("Z", "+00:00"))
        return at.astimezone().strftime("%Y-%m-%d %H:%M") if at.year > 2000 else ""
    except (ValueError, OSError, OverflowError):
        return ""


def check_tailscale(t: Callable[..., str], home: Optional[rr.Home], *,
                    program: Callable[[], str] = tailscale_program,
                    status: Callable[[str], dict[str, Any]] = tailscale_status,
                    reach: Optional[Callable[[str, rr.Home], bool]] = None) -> list[tuple[bool, str]]:
    """What works and what does not, in the order one would look for the fault. Takes up to 20 seconds."""
    path = program()
    if not path:
        return [(False, t("rl_ts_missing"))]
    try:
        got = status(path)
    except (OSError, ValueError, subprocess.SubprocessError):
        got = {}
    me = got.get("Self") or {}
    mine = next((ip for ip in me.get("TailscaleIPs") or [] if address_kind(str(ip)) == "tailscale"), "")
    if got.get("BackendState") != "Running" or not mine:
        return [(False, t("rl_ts_off"))]
    out = [(True, t("rl_ts_on", ip=mine))]
    if home is None:
        out.append((False, t("rl_state_home")))
    elif (reach or _reach)(mine, home):
        out.append((True, t("rl_ts_server")))
    else:
        out.append((False, t("rl_ts_no_server", port=home.port)))
    phones = [p for p in (got.get("Peer") or {}).values() if str(p.get("OS") or "").lower() in PHONES]
    if not phones:
        out.append((False, t("rl_ts_no_phone")))
    for p in phones:
        name, seen = str(p.get("HostName") or p.get("OS")), _seen(p.get("LastSeen"))
        out.append((True, t("rl_ts_phone_on", name=name)) if p.get("Online")
                   else (False, t("rl_ts_phone_off", name=name, time=seen or "–")))
    if all(ok for ok, _text in out):
        out.append((True, t("rl_ts_scan", ip=mine)))
    return out


def _reach(ip: str, home: rr.Home) -> bool:
    import socket
    try:
        with socket.create_connection((ip, home.port), timeout=4):
            return True
    except OSError:
        return False


class TailscaleCheck:
    """The check in a thread of its own, for the windows."""

    def __init__(self, tr: Callable[[], Callable[..., str]], server: Callable[[], Any]) -> None:
        self._tr, self._server = tr, server
        self.running, self.text = False, ""

    def start(self) -> None:
        if self.running:
            return
        self.running, self.text = True, self._tr()("rl_testing")
        threading.Thread(target=self._run, name="tailscale-check", daemon=True).start()

    def _run(self) -> None:
        try:
            rows = check_tailscale(self._tr(), rr.home_of(self._server()))
            self.text = "\n".join(("✓ " if ok else "✗ ") + text for ok, text in rows)
        except Exception as exc:  # noqa: BLE001 - the button must come back
            self.text = "✗ " + type(exc).__name__
        finally:
            self.running = False
