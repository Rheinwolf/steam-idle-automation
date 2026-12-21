"""Entry of the Qt preview build: opens the new Qt window unless told otherwise.

``--classic`` (the preview's "Open classic window"), ``--worker``, ``--mcp`` and
``--self-check`` go to the normal entry point, so the preview EXE is a full
program: the classic Tk window and its idle workers run from it as well.
"""
import sys

from steam_idle import entry

if len(sys.argv) == 1 or sys.argv[1] in ("--qt-smoke-test",):
    sys.argv.insert(1, "--qt-preview")
entry.main()
