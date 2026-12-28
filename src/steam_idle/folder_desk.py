"""The table "Folders" of the settings without its window: chosen places, one move at a time, the words for it.

Both windows of the Python app (``folders_ui.py`` and ``qt_ui/part_folders.py``) show the same desk.
The work itself does :mod:`folder_move`.
"""
from __future__ import annotations

import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Optional

from . import config as cfg, folder_merge, folder_move as fm
from .cache_manager import describe_bytes
from .debug_log import dlog_error, dlog_info

RESTART = "restart"


@dataclass(frozen=True)
class Row:
    place: str
    path: str
    default: bool
    target: str          # "" = stays; goes along with the data folder or was chosen


class Desk:
    """``later`` runs a call on the thread of the window. ``hold`` stops (True) the store pictures meanwhile."""

    def __init__(self, settings: Callable[[], Any], save: Callable[[Any], None],
                 later: Callable[[Callable[[], None]], None], hold: Callable[[bool], None] = lambda _on: None) -> None:
        self._settings, self._save, self._later, self._hold = settings, save, later, hold
        self.targets: dict[str, str] = {}
        self.sizes: dict[str, tuple[int, int]] = {}
        self.mover: Optional[fm.Mover] = None
        self.error = ""
        self._last: Optional[fm.Mover] = None

    @property
    def busy(self) -> bool:
        return self.mover is not None

    # -- choosing ----------------------------------------------------------------------------------
    def choose(self, place: str, folder: Any) -> None:
        self.targets[place] = str(fm.suggest(place, Path(folder)))

    def standard(self, place: str) -> None:
        self.targets[place] = fm.STANDARD

    def target(self, place: str, target: str) -> None:
        self.targets[place] = target

    def all_in_one(self, folder: Any) -> None:
        self.targets = {place: fm.STANDARD for place in fm.PLACES}
        if folder:
            self.choose(fm.DATA, folder)

    def discard(self) -> None:
        self.targets = {}

    def plan(self) -> fm.Plan:
        return fm.make_plan(self.targets, self._settings())

    def rows(self) -> list[Row]:
        s, going, self.error = self._settings(), {}, ""
        if self.targets:
            try:
                going = {step.place: str(step.dst) for step in self.plan().steps}
            except fm.MoveError as exc:
                self.error = exc.code
                if exc.code != fm.E_SAME:
                    going = {p: v for p, v in self.targets.items() if v and not v.startswith(":")}
                self._error = exc
        return [Row(p, str(fm.current(p, s)), fm.is_default(p, s), going.get(p, "")) for p in fm.PLACES]

    def error_text(self, t: Any) -> str:
        return error_text(t, self._error, stays=False) if self.error else ""

    def count(self, done: Callable[[], None]) -> None:
        """Fill :attr:`sizes` in the background."""
        s = self._settings()
        places = [(p, fm.current(p, s)) for p in fm.PLACES]

        def work() -> None:
            sizes = {p: fm.measure([fm.Step(p, folder, folder)]) for p, folder in places}

            def show() -> None:
                self.sizes = sizes
                done()
            self._later(show)

        threading.Thread(target=work, name="folder-sizes", daemon=True).start()

    # -- moving ------------------------------------------------------------------------------------
    def question(self, t: Any, plan: fm.Plan) -> str:
        for s in plan.steps:
            if s.place not in self.sizes:            # still being counted
                self.sizes[s.place] = fm.measure([s])
        return question_text(t, plan, self.sizes, self.targets)

    def connect(self, folder: Any) -> tuple[fm.Plan, folder_merge.Found]:
        """The folder the program used before, for example after a reinstall: use it and merge ours into it."""
        return folder_merge.connect_plan(folder, self._settings())

    def merge(self, plan: fm.Plan) -> tuple[fm.Plan, folder_merge.Found]:
        """The chosen new place already holds data: merge instead of choosing one side."""
        taken = plan.taken()
        if fm.DATA in taken:
            return self.connect(plan.data)
        plan.answer(fm.MERGE)
        folder_merge._check(plan.steps)
        return plan, folder_merge.Found(next(s.dst for s in plan.steps if s.place in taken), taken)

    def start(self, plan: fm.Plan, done: Callable[[Any], None]) -> None:
        """``done`` gets :data:`RESTART` (start the program again now), a ``Result`` or the ``MoveError``."""
        settings = self._settings()
        self.mover = self._last = mover = fm.mover_for(plan, settings)
        fm.MOVING.set()
        pictures = any(s.place == fm.PICTURES for s in plan.steps)
        dlog_info("folders", "moving " + "; ".join(f"{s.place}: {s.src} -> {s.dst} {s.conflict}" for s in plan.steps))

        def work() -> None:
            result: Any
            try:
                if pictures:
                    self._hold(True)
                mover.copy(final=False)
                if plan.restart:
                    self._save(settings)
                    fm.save_journal(plan, mover, settings)
                    result = RESTART
                else:
                    result = fm.finish_now(plan, mover, settings, self._save)
            except Exception as exc:  # noqa: BLE001 - shown to the user, the old place still counts
                mover.undo()
                result = exc if isinstance(exc, fm.MoveError) else fm.MoveError(fm.E_READ, "", f"{type(exc).__name__}: {exc}")
                dlog_error("folders", f"not moved: {result}")
            if pictures and result is not RESTART:
                self._hold(False)

            def finish() -> None:
                self.mover = None
                if result is not RESTART:
                    fm.MOVING.clear()
                if not isinstance(result, Exception):
                    self.targets = {}
                done(result)
            self._later(finish)

        threading.Thread(target=work, name="folder-move", daemon=True).start()

    def give_up(self) -> None:
        """The restart is not possible after all: as if nothing had happened."""
        fm.drop_journal()
        mover = self._last

        def work() -> None:
            try:
                if mover is not None:
                    mover.undo()
            finally:
                fm.MOVING.clear()
            self._hold(False)
        threading.Thread(target=work, name="folder-undo", daemon=True).start()

    def cancel(self) -> None:
        if self.mover is not None:
            self.mover.cancel.set()


# -- words -----------------------------------------------------------------------------------------
def progress_text(t: Any, p: fm.Progress) -> str:
    key = {"delete": "fold_deleting", "merge": "fold_merging"}.get(p.phase, "fold_copying")
    return t(key, done=p.files, total=p.total_files, percent=round(100 * p.share)) + "\n" + p.name


def question_text(t: Any, plan: fm.Plan, sizes: dict[str, tuple[int, int]], chosen: Any = ()) -> str:
    """The question before a move. A place without files that only goes along is not worth a line."""
    moved = [sizes.get(s.place, (0, 0)) for s in plan.steps if s.conflict != fm.ADOPT]
    steps = [s for s in plan.steps if s.place in chosen or sizes.get(s.place, (0, 0))[0]] or plan.steps
    lines = [f"{t('fold_' + s.place)}\n    {s.src}\n    → {s.dst}" for s in steps]
    parts = [t("fold_ask", files=sum(n for n, _b in moved), size=describe_bytes(sum(b for _n, b in moved)),
               list="\n".join(lines))]
    cloud = next((s.dst for s in plan.steps if fm.in_cloud(s.dst)), None)
    if cloud is not None:
        parts.append(t("fold_ask_cloud", path=cloud))
    if plan.restart:
        parts.append(t("fold_ask_restart"))
    return "\n\n".join(parts)


# secrets by what the person calls them; several belong together
_SECRETS = {"api_key": "api_key", "itad_key": "itad_key", "igdb_client_secret": "igdb_client_secret", "sgdb_key": "sgdb_key",
            "ladder_key": "ladder_key", "ai_key": "fold_secret_ai", "browser_key": "bx_title", "free_sessionid": "fold_secret_login",
            "free_steam_login_secure": "fold_secret_login", "remote_token": "fold_secret_phone",
            "remote_pair_secret": "fold_secret_phone", "remote_phones": "fold_secret_phone",
            "push_topic": "fold_secret_push", "push_token": "fold_secret_push",
            "out_discord_url": "out_discord", "out_telegram_token": "out_telegram", "out_telegram_chat": "out_telegram",
            "out_home_token": "out_home", "out_home_hook": "out_home", "out_web_url": "out_web", "out_web_token": "out_web",
            "remote_relay_access": "rl_title", "remote_relay_key": "rl_title"}


def lost_text(t: Any, lost: list[str]) -> str:
    names = dict.fromkeys(t(_SECRETS[k]).strip(" :") if k in _SECRETS else k for k in lost)
    return t("fold_connect_lost", list=", ".join(names)) if names else ""


def connect_text(t: Any, plan: fm.Plan, found: folder_merge.Found) -> str:
    """What lies in the folder and what will happen to it."""
    places = "; ".join(t("fold_" + p) for p in found.places)
    if fm.DATA in found.places:
        when = time.strftime("%Y-%m-%d %H:%M", time.localtime(found.used)) if found.used else "?"
        parts = [t("fold_connect_ask", path=found.root, places=places, when=when, games=found.games)]
    else:
        parts = [t("fold_connect_caches", path=found.root, places=places)]
    if found.account:
        parts.append(t("fold_connect_account", account=found.account))
    if found.missing:
        parts.append(t("fold_connect_missing", list=", ".join(found.missing)))
    if found.lost:
        parts.append(lost_text(t, found.lost))
    if any(fm.in_cloud(s.dst) for s in plan.steps):
        parts.append(t("fold_ask_cloud", path=found.root))
    if plan.restart:
        parts.append(t("fold_ask_restart"))
    return "\n\n".join(parts)


def merge_question(t: Any, plan: fm.Plan) -> str:
    return t("fold_merge_ask", places=", ".join(t("fold_" + p) for p in plan.taken()))


def taken_text(t: Any, plan: fm.Plan) -> str:
    return t("fold_taken", places=", ".join(t("fold_" + p) for p in plan.taken()))


def error_text(t: Any, exc: fm.MoveError, *, stays: bool = True) -> str:
    detail = describe_bytes(int(exc.detail)) if exc.code == fm.E_SPACE and exc.detail.isdigit() else exc.detail
    text = t("fold_err_" + exc.code, path=exc.path, detail=detail).strip()
    return f"{text}\n{t('fold_err_stays')}" if stays else text


def result_text(t: Any, result: fm.Result) -> str:
    if result.error is not None:
        return error_text(t, result.error)
    lines = []
    if result.files:
        lines.append(t("fold_done", files=result.files, size=describe_bytes(result.size)))
    joined = [(place, dst) for place, _src, dst in result.moved if place in result.merged]
    if joined:                                       # the other places went along, one line is enough
        lines.append(t("fold_done_merge", path=joined[0][1]))
    lines += [f"{t('fold_' + place)}: {dst}" for place, _src, dst in result.moved
              if place not in (*result.adopted, *result.merged)]
    lines += [t("fold_done_adopt", path=dst) for place, _src, dst in result.moved if place in result.adopted]
    for key, paths in (("fold_left", result.left), ("fold_both", result.both)):
        if paths:
            lines.append(t(key, n=len(paths), path=paths[0]))
    lines += [t("fold_replaced", path=path) for path in result.replaced]
    if result.lost:
        lines += ["", lost_text(t, result.lost)]
    return "\n".join(lines)


def finish_at_start(report: Optional[Callable[[fm.Progress], None]] = None) -> Optional[fm.Result]:
    """First thing at every start of a window or the server: finish a move that needed the restart."""
    try:
        return fm.resume(report)
    except Exception as exc:  # noqa: BLE001 - a start must never fail because of this
        dlog_error("folders", f"unfinished move: {exc}")
        return None


def start_texts() -> Any:
    """The language of the user before the settings are loaded for good."""
    from .i18n import Translator
    return Translator(cfg.load_settings().language)
