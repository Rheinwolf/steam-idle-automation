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
    """v1.3.2: build smoke test – import every module the window needs and use
    steam_cache.db once, without opening a window. 1.3.1 shipped an EXE that
    could not import sqlite3 (PyInstaller excluded it); this catches that."""
    import importlib
    import pkgutil
    import sqlite3
    import tempfile
    from pathlib import Path

    import steam_idle
    from steam_idle import cache_store, window_choice

    failed = [f"window: {why}"] if (why := window_choice.problem()) else []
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
    from steam_idle.i18n import TEXTS
    from steam_idle import language_files
    # what came with the program has to be complete; what somebody else put there is their business
    failed += [f"language {code}" for code in {"en", *language_files.offers()} & {"en", *TEXTS} if len(TEXTS.get(code, {})) < 1000]
    from steam_idle import licences
    if getattr(sys, "frozen", False) and licences.folder() is None:
        failed.append("the folder with the licences is missing")
    if failed or not ok:
        print("SELF-CHECK FAILED " + "; ".join(failed or ["steam_cache.db round trip"]), flush=True)
        return 1
    print(f"SELF-CHECK OK sqlite {sqlite3.sqlite_version} languages {len(TEXTS)}", flush=True)
    return 0


def main() -> None:
    multiprocessing.freeze_support()
    if len(sys.argv) > 1 and sys.argv[1] == "--self-check":
        _configure_utf8_stdio()
        sys.exit(_self_check())
    if len(sys.argv) > 1 and sys.argv[1] == "--apply-update":
        # v1.5.0: the built-in updater's helper with admin rights (no window).
        # Exit without Python's usual tidy-up: this .exe has just been replaced.
        import os

        from steam_idle import self_update

        try:
            code = self_update.helper_main(sys.argv[2:])
        except Exception:  # noqa: BLE001 - never a PyInstaller error window
            code = self_update.HELPER_FAILED
        os._exit(code)
    if len(sys.argv) > 1 and sys.argv[1] in ("--update-permission", "--update-task"):
        # v1.7.7: the all-users installation may update itself (task of the Windows Task Scheduler, no window)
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
        # v1.5.5: command line and server mode, no window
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
