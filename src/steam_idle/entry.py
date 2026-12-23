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


def _self_check() -> int:
    """v3.7.5: build smoke test – import every module the window needs and use
    steam_cache.db once, without opening a window. 3.7.4 shipped an EXE that
    could not import sqlite3 (PyInstaller excluded it); this catches that."""
    import importlib
    import pkgutil
    import sqlite3
    import tempfile
    from pathlib import Path

    import steam_idle
    from steam_idle import app as _app  # noqa: F401  (the window's own imports)
    from steam_idle import cache_store, window_choice

    failed = [f"window '{kind}': {why}" for kind in window_choice.KINDS if (why := window_choice.problem(kind))]
    for mod in pkgutil.iter_modules(steam_idle.__path__):
        if mod.name in ("entry",):
            continue
        try:
            importlib.import_module(f"steam_idle.{mod.name}")
        except Exception as exc:  # report every broken module, not only the first
            failed.append(f"{mod.name}: {exc!r}")
    with tempfile.TemporaryDirectory() as tmp:
        cache_store.save(Path(tmp) / "free_cache.json", {"self_check": 1})
        ok = cache_store.load(Path(tmp) / "free_cache.json") == {"self_check": 1}
        cache_store.close_all()
    if failed or not ok:
        print("SELF-CHECK FAILED " + "; ".join(failed or ["steam_cache.db round trip"]), flush=True)
        return 1
    print(f"SELF-CHECK OK sqlite {sqlite3.sqlite_version}", flush=True)
    return 0


def main() -> None:
    multiprocessing.freeze_support()
    if len(sys.argv) > 1 and sys.argv[1] == "--self-check":
        _configure_utf8_stdio()
        sys.exit(_self_check())
    if len(sys.argv) > 1 and sys.argv[1] == "--apply-update":
        # v3.9.3: the built-in updater's helper with admin rights (no window).
        # Exit without Python's usual tidy-up: this .exe has just been replaced.
        import os

        from steam_idle import self_update

        try:
            code = self_update.helper_main(sys.argv[2:])
        except Exception:  # noqa: BLE001 - never a PyInstaller error window
            code = self_update.HELPER_FAILED
        os._exit(code)
    if len(sys.argv) > 1 and sys.argv[1] in ("--update-permission", "--update-task"):
        # v4.2.0: the all-users installation may update itself (task of the Windows Task Scheduler, no window)
        import os

        from steam_idle import update_permission

        try:
            code = update_permission.task_main() if sys.argv[1] == "--update-task" \
                else update_permission.set_main(sys.argv[2:])
        except Exception:  # noqa: BLE001
            code = 22
        os._exit(code)
    if len(sys.argv) > 1 and sys.argv[1] == "--mcp":
        # AI assistants (MCP over stdin/stdout): no window, nothing else printed.
        from steam_idle.mcp_stdio import main as mcp_main

        sys.exit(mcp_main())
    if len(sys.argv) > 1 and sys.argv[1] == "--cli":
        # v3.9.8: command line and server mode, no window and no Tk
        from steam_idle.cli import main as cli_main

        code = cli_main(sys.argv[2:])
        try:
            sys.stdout and sys.stdout.flush()
        except (OSError, ValueError):
            pass
        sys.exit(code)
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
    if len(sys.argv) > 1 and sys.argv[1] == "--review":
        # v4.4.1: the year in review, a window of its own for the classic window
        import os

        from steam_idle.qt_ui.review_window import main as review_main

        os._exit(review_main(sys.argv[2:]))
    from steam_idle.window_choice import open_window

    try:
        sys.exit(open_window())
    except Exception as exc:
        try:
            from steam_idle.debug_log import dlog_error
            dlog_error("crash", f"Fatal unhandled GUI error: {exc}", exc_info=True)
        except Exception:
            pass
        raise


if __name__ == "__main__":
    main()
