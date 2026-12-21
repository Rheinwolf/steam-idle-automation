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
    from steam_idle import cache_store

    failed = []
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
    if len(sys.argv) > 1 and sys.argv[1] == "--mcp":
        # AI assistants (MCP over stdin/stdout): no window, nothing else printed.
        from steam_idle.mcp_stdio import main as mcp_main

        sys.exit(mcp_main())
    _configure_utf8_stdio()
    if len(sys.argv) > 1 and sys.argv[1] == "--qt-preview":
        # Preview of the new Qt interface (PySide6). Only in builds that bundle PySide6.
        try:
            from steam_idle.qt_ui.main import main as qt_main
        except ImportError as exc:
            print(f"Qt preview not available in this build: {exc}", flush=True)
            sys.exit(2)
        sys.exit(qt_main())
    if len(sys.argv) > 1 and sys.argv[1] == "--classic":
        del sys.argv[1]   # the Qt preview opens the classic window this way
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
