"""Unified entry point for packaged executables (GUI and ``--worker`` mode)."""

from __future__ import annotations

import multiprocessing
import sys


def _configure_utf8_stdio() -> None:
    for name in ("stdout", "stderr"):
        stream = getattr(sys, name, None)
        if stream is not None and hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def main() -> None:
    multiprocessing.freeze_support()
    if len(sys.argv) > 1 and sys.argv[1] == "--mcp":
        # AI assistants (MCP over stdin/stdout): no window, nothing else printed.
        from steam_idle.mcp_stdio import main as mcp_main

        sys.exit(mcp_main())
    _configure_utf8_stdio()
    if len(sys.argv) > 1 and sys.argv[1] == "--worker":
        from steam_idle.worker import main as worker_main

        try:
            sys.exit(worker_main(sys.argv[2:]))
        except Exception as exc:
            # Never show a blocking PyInstaller error popup from a background worker process
            msg = f"[worker] STATUS error {exc}"
            try:
                print(msg, flush=True)
            except Exception:
                pass
            sys.exit(1)
    from steam_idle.app import main as app_main

    try:
        app_main()
    except Exception as exc:
        try:
            from steam_idle.debug_log import dlog_error
            dlog_error("crash", f"Fatal unhandled GUI error: {exc}", exc_info=True)
        except Exception:
            pass
        raise


if __name__ == "__main__":
    main()
