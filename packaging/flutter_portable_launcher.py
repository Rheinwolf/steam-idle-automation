"""One-file launcher for the Flutter/Dart Portable edition (Windows).

A Flutter Windows app is always a folder (exe + flutter_windows.dll + data/).
PyInstaller packs that folder into this single exe: on start it is unpacked to
a temporary folder, the real app is started from there and the launcher waits
until it closes (then the temporary folder is removed again).

``SIA_PORTABLE_DIR`` tells the app where the single exe really lives, so the
"next to the program" data folder (data_config) and the update check use that
folder instead of the temporary one.
"""

from __future__ import annotations

import os
import subprocess
import sys


def main() -> int:
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    app = os.path.join(base, "app", "steam_idle_preview.exe")
    real_dir = os.path.dirname(os.path.abspath(sys.executable))
    env = dict(os.environ, SIA_PORTABLE_DIR=real_dir, SIA_PORTABLE_EXE=os.path.abspath(sys.executable))
    return subprocess.call([app, *sys.argv[1:]], cwd=real_dir, env=env)


if __name__ == "__main__":
    sys.exit(main())
