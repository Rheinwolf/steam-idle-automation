"""Self test of the sia1: secrets and the transfer package, shared with the Flutter app (run by CI).

    python packaging/secret_box_selftest.py write   # seal values + a transfer package for Dart
    python packaging/secret_box_selftest.py check   # open what Dart sealed

Both programs use the master key in ``SIA_KEY_DIR`` (a temp folder): on Windows it is
guarded by the real DPAPI, so this also proves both apps unwrap the same key. The
exchange file is always ``shared.json`` in the current folder (no path from outside).
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from steam_idle import key_vault, secret_box, transfer_pack  # noqa: E402

SHARED = Path.cwd() / "shared.json"
PASSWORD = "selftest password 1234"
FAST = {"m": 8192, "t": 1, "p": 2}


def main(argv: list[str]) -> int:
    if not os.environ.get("SIA_KEY_DIR"):
        raise SystemExit("set SIA_KEY_DIR to a temp folder")
    mode = argv[0] if argv else ""
    if mode not in ("write", "check"):
        raise SystemExit("usage: secret_box_selftest.py write|check")
    if not secret_box.available():
        raise SystemExit("no master key: " + key_vault.last_error())
    if sys.platform == "win32" and key_vault.vault_name() != "dpapi":
        raise SystemExit("Windows must guard the master key with DPAPI, got " + key_vault.vault_name())
    if mode == "write":
        legacy = ""
        backend = secret_box.legacy_backend()
        if backend is not None:  # a dpapi1: value of v3.6.5–v3.7.8 for Dart to open
            import base64
            legacy = "dpapi1:" + base64.b64encode(backend.protect("old-dpapi-value".encode())).decode()
        SHARED.write_text(json.dumps({
            "python": secret_box.seal("sealed-by-python äöü"), "expect": "sealed-by-python äöü", "legacy": legacy,
            "pack": transfer_pack.seal({"secrets": {"api_key": "from-python"}}, PASSWORD, FAST),
        }), encoding="utf-8")
    else:
        data = json.loads(SHARED.read_text(encoding="utf-8"))
        plain, ok = secret_box.open_value(data.get("dart"))
        if not ok or plain != "sealed-by-dart äöü":
            raise SystemExit("cannot open the value Dart sealed")
        content = transfer_pack.open_pack(data.get("dart_pack"), PASSWORD)
        if transfer_pack.secrets_of(content) != {"api_key": "from-dart"}:
            raise SystemExit("cannot open the transfer package Dart wrote")
    print(f"secret box ok ({key_vault.vault_name()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
