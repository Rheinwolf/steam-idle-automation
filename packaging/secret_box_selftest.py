"""Windows-only self test of the DPAPI code, shared with the Flutter app (run by CI).

    python packaging/secret_box_selftest.py write   # seal a value for Dart
    python packaging/secret_box_selftest.py check   # open the value Dart sealed

The exchange file is always ``shared.json`` in the current folder (no path from outside).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from steam_idle import secret_box  # noqa: E402

SHARED = Path.cwd() / "shared.json"


def main(argv: list[str]) -> int:
    if sys.platform != "win32":
        print("skipped (not Windows)")
        return 0
    if not secret_box.available():
        raise SystemExit("DPAPI not available")
    mode = argv[0] if argv else ""
    if mode not in ("write", "check"):
        raise SystemExit("usage: secret_box_selftest.py write|check")
    if mode == "write":
        SHARED.write_text(json.dumps({"python": secret_box.seal("sealed-by-python"), "expect": "sealed-by-python"}),
                        encoding="utf-8")
    else:
        data = json.loads(SHARED.read_text(encoding="utf-8"))
        plain, ok = secret_box.open_value(data.get("dart"))
        if not ok or plain != "sealed-by-dart":
            raise SystemExit("cannot open the value Dart sealed")
    print("secret box ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
