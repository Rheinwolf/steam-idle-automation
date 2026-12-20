"""Entry point of ``steam_worker_x64.exe`` (only shipped inside the Windows ARM64 build).

The ARM64 window cannot load Valve's x64-only Steam DLL, so it starts this
x64 helper for every game instead. Accepts the same arguments as
``SteamIdleAutomation.exe --worker …`` (the leading ``--worker`` is optional).
"""

from __future__ import annotations

import sys

from steam_idle.entry import main

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in ("--worker",):
        sys.argv.insert(1, "--worker")
    main()
