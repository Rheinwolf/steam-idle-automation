"""Unified entry point for packaged executables (GUI and ``--worker`` mode)."""

from __future__ import annotations

import multiprocessing
import sys


def main() -> None:
    multiprocessing.freeze_support()
    if len(sys.argv) > 1 and sys.argv[1] == "--worker":
        from steam_idle.worker import main as worker_main

        sys.exit(worker_main(sys.argv[2:]))
    from steam_idle.app import main as app_main

    app_main()


if __name__ == "__main__":
    main()
