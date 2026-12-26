"""Which addresses this PC has (v5.2.3): every network adapter by itself, and the address the internet sees.

``remote_server.local_addresses`` answers another question: which address a phone can use. It cannot tell a VPN from
the home network, because both hand out 10.x addresses. The adapters can: Windows says what kind each of them is,
Linux and macOS give them telling names.
"""
from __future__ import annotations

import ctypes
import ctypes.util
import ipaddress
import re
import socket
import struct
import sys
import urllib.request
from typing import Any, Callable, NamedTuple, Optional

from .debug_log import dlog_debug, dlog_warn

WIFI, LAN, HOME, MOBILE, VPN, TAILSCALE, OTHER, VIRTUAL = KINDS = (
    "wifi", "lan", "home", "mobile", "vpn", "tailscale", "other", "virtual")
TRACE_URL = "https://www.cloudflare.com/cdn-cgi/trace"     # says from which address one came, nothing else
MAX = 12

_VPN = re.compile(r"vpn|wireguard|wintun|warp|^(?:u?tun|tap|wg|ppp|ipsec|gpd)[-_\d]*|tap-windows|proton|mullvad|nordlynx|zerotier", re.I)
_VIRTUAL = re.compile(r"vethernet|hyper-v|virtualbox|vmware|host-only|docker|^br-|^virbr|^veth|^vmnet|^bridge\d|wsl|bluetooth", re.I)
_WIFI = re.compile(r"^wl|wi-?fi|wlan|wireless|802\.11", re.I)
_LAN = re.compile(r"^(?:eth|enp|eno|ens|enx)|ethernet", re.I)
_CARRIER = ipaddress.ip_network("100.64.0.0/10")            # Tailscale's addresses, and some mobile networks'
_CLAT = ipaddress.ip_network("192.0.0.0/29")                # stands in for IPv4 where there is only IPv6


class Address(NamedTuple):
    ip: str
    kind: str
    net: str = ""           # name of the adapter


def kind_of(name: str, about: str = "", if_type: int = 0, ip: str = "") -> str:
    """What stands behind an adapter. ``if_type``: Windows' number for its kind (IANA)."""
    text = f"{name}\n{about}"
    try:
        carrier = ipaddress.ip_address(ip) in _CARRIER
    except ValueError:
        carrier = False
    if if_type in (243, 244):
        return MOBILE
    if "tailscale" in text.lower() or carrier:
        return TAILSCALE
    if _VPN.search(name) or _VPN.search(about) or if_type in (23, 53, 131):     # PPP, "virtual", tunnel
        return VPN
    if _VIRTUAL.search(name) or _VIRTUAL.search(about):
        return VIRTUAL
    if if_type == 71 or _WIFI.search(name):
        return WIFI
    if if_type == 6 or _LAN.search(name):
        return LAN
    return HOME if re.fullmatch(r"en\d+", name) else OTHER      # a Mac calls Wi-Fi and cable the same


def useful(ip: str) -> bool:
    """No address of this PC to itself, and none it only made up because nobody gave it one."""
    try:
        a = ipaddress.ip_address(ip)
    except ValueError:
        return False
    return not (a.is_loopback or a.is_link_local or a.is_unspecified or a.is_multicast)


def tidy(found: list[Address]) -> list[Address]:
    """One address for each adapter, IPv4 where there is one; adapters of virtual machines only when nothing else is there."""
    by_net: dict[str, list[Address]] = {}
    for a in found:
        if useful(a.ip):
            by_net.setdefault(a.net, []).append(a)
    out = []
    for rows in by_net.values():
        four = [a for a in rows if ":" not in a.ip]
        real = [a for a in four if ipaddress.ip_address(a.ip) not in _CLAT]
        six = [a for a in rows if ":" in a.ip]
        out += real or six[:1] or four
    out = [a for a in out if a.kind != VIRTUAL] or out
    return sorted(out, key=lambda a: (KINDS.index(a.kind), a.net))[:MAX]


def addresses() -> list[Address]:
    """All of them, best first. Never raises; an empty list means the system did not say."""
    try:
        return tidy(_windows() if sys.platform == "win32" else _unix())
    except (OSError, AttributeError, ValueError, ctypes.ArgumentError) as exc:
        dlog_warn("net", f"adapters not read: {exc.__class__.__name__}")
        return []


# -- Windows ---------------------------------------------------------------------------------------
class _SockAddr(ctypes.Structure):
    _fields_ = [("address", ctypes.c_void_p), ("length", ctypes.c_int)]


class _Unicast(ctypes.Structure):
    pass


_Unicast._fields_ = [("length", ctypes.c_uint32), ("flags", ctypes.c_uint32), ("next", ctypes.POINTER(_Unicast)),
                     ("address", _SockAddr)]


class _Adapter(ctypes.Structure):       # IP_ADAPTER_ADDRESSES, as far as it is read here
    pass


_Adapter._fields_ = [
    ("length", ctypes.c_uint32), ("index", ctypes.c_uint32), ("next", ctypes.POINTER(_Adapter)), ("name", ctypes.c_char_p),
    ("unicast", ctypes.POINTER(_Unicast)), ("anycast", ctypes.c_void_p), ("multicast", ctypes.c_void_p), ("dns", ctypes.c_void_p),
    ("dns_suffix", ctypes.c_void_p), ("about", ctypes.c_wchar_p), ("friendly", ctypes.c_wchar_p),
    ("mac", ctypes.c_ubyte * 8), ("mac_length", ctypes.c_uint32), ("flags", ctypes.c_uint32), ("mtu", ctypes.c_uint32),
    ("if_type", ctypes.c_uint32), ("status", ctypes.c_int)]


def _windows() -> list[Address]:
    ask = ctypes.WinDLL("iphlpapi").GetAdaptersAddresses     # type: ignore[attr-defined]
    ask.argtypes = [ctypes.c_uint32, ctypes.c_uint32, ctypes.c_void_p, ctypes.c_void_p, ctypes.POINTER(ctypes.c_uint32)]
    ask.restype = ctypes.c_uint32
    size = ctypes.c_uint32(32768)
    for _ in range(4):
        room = ctypes.create_string_buffer(size.value)
        code = ask(socket.AF_UNSPEC, 0x2 | 0x4 | 0x8, None, room, ctypes.byref(size))   # without anycast, multicast, DNS
        if code != 111:             # it needs more room
            break
    if code == 232:                 # no adapter at all
        return []
    if code:
        raise OSError(code)
    out, at = [], ctypes.cast(room, ctypes.POINTER(_Adapter))
    while at:
        a = at.contents
        if a.status == 1 and a.if_type != 24:       # up, and not the loopback
            name, about, one = a.friendly or "", a.about or "", a.unicast
            while one:
                ip = _ip(one.contents.address.address, one.contents.address.length)
                if ip:
                    out.append(Address(ip, kind_of(name, about, a.if_type, ip), name))
                one = one.contents.next
        at = a.next
    return out


# -- Linux and macOS -------------------------------------------------------------------------------
class _IfAddrs(ctypes.Structure):
    pass


_IfAddrs._fields_ = [("next", ctypes.POINTER(_IfAddrs)), ("name", ctypes.c_char_p), ("flags", ctypes.c_uint),
                     ("address", ctypes.c_void_p), ("netmask", ctypes.c_void_p), ("other", ctypes.c_void_p), ("data", ctypes.c_void_p)]


def _unix() -> list[Address]:
    libc = ctypes.CDLL(None, use_errno=True)
    libc.getifaddrs.argtypes, libc.freeifaddrs.argtypes = [ctypes.POINTER(ctypes.POINTER(_IfAddrs))], [ctypes.POINTER(_IfAddrs)]
    libc.freeifaddrs.restype = None
    first = ctypes.POINTER(_IfAddrs)()
    if libc.getifaddrs(ctypes.byref(first)):
        raise OSError(ctypes.get_errno())
    out, at = [], first
    try:
        while at:
            a = at.contents
            if a.flags & 0x1 and not a.flags & 0x8:         # up, and not the loopback
                name, ip = (a.name or b"").decode("utf-8", "replace"), _ip(a.address)
                if ip:
                    out.append(Address(ip, kind_of(name, ip=ip), name))
            at = a.next
    finally:
        libc.freeifaddrs(first)
    return out


def _ip(where: Optional[int], length: int = 28) -> str:
    """The address in a ``sockaddr``, "" = another family."""
    if not where or length < 8:
        return ""
    head = ctypes.string_at(where, 2)
    # macOS puts the length in front of the family
    family = head[1] if sys.platform == "darwin" else struct.unpack("=H", head)[0]
    if family == socket.AF_INET:
        return socket.inet_ntop(socket.AF_INET, ctypes.string_at(where + 4, 4))
    if family == socket.AF_INET6 and length >= 24:
        return socket.inet_ntop(socket.AF_INET6, ctypes.string_at(where + 8, 16))
    return ""


# -- what the internet sees ------------------------------------------------------------------------
def read_trace(text: str) -> Optional[dict[str, str]]:
    """``{"ip", "country"}`` of Cloudflare's answer."""
    rows = dict(line.split("=", 1) for line in text.splitlines() if "=" in line)
    ip, country = rows.get("ip", "").strip(), rows.get("loc", "").strip().upper()
    if not useful(ip):
        return None
    return {"ip": ip, "country": country if re.fullmatch(r"[A-Z]{2}", country) and country not in ("XX", "T1") else ""}


def public_address(timeout: float = 5.0, opener: Callable[..., Any] = urllib.request.urlopen) -> Optional[dict[str, str]]:
    request = urllib.request.Request(TRACE_URL, headers={"User-Agent": "Mozilla/5.0", "Cache-Control": "no-cache"})
    try:
        with opener(request, timeout=timeout) as answer:
            return read_trace(answer.read(4096).decode("utf-8", "replace"))
    except (OSError, ValueError) as exc:        # URLError and timeouts are OSErrors
        dlog_debug("net", f"public address not read: {exc.__class__.__name__}")
        return None
