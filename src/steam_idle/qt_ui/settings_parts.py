"""The settings blocks that need their own code: login, phone, AI apps, encryption …

Schedules and caches are bigger and live in :mod:`part_schedule` and :mod:`part_cache`.
"""
from __future__ import annotations

import contextlib
import io
import webbrowser
from pathlib import Path
from typing import Optional

from PySide6.QtCore import QUrl
from PySide6.QtGui import QDesktopServices

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (CaptionLabel, FluentIcon as FIF, LineEdit, MessageBoxBase, PasswordLineEdit,
                                SubtitleLabel, SwitchButton)

from .. import (autostart, beat_times, cli, config as cfg, key_vault, other_device, pictures, price_target,
                rank_hunter, pace_templates, safe_store, secret_box, self_update, transfer_pack, tray,
                unlock_pacing as up, update_auto, update_permission, __version__)
from ..cache_manager import describe_bytes
from ..cleanup import cleanup_steam_leftovers, restart_steam
from ..library import find_steam_folder
from . import settings_fields as sf
from .collections_dialog import open_collections
from .common import TextDialog, ask, in_background, mnemonic_safe, plain, tell
from .part_accounts import AccountBackups, Accounts
from .part_ai import Ai, AiRules
from .part_base import Part
from .part_browser import Browser, BrowserRules
from .part_inventory_log import CacheIndex, InventoryLogPart
from .part_market import MarketPart
from .part_market_history import MarketHistoryPart
from .part_market_watch import MarketWatchPart
from .part_packages import PackagesPart
from .part_card_buy import CardBuyPart
from .part_swap import CardSwapPart
from .part_store_pictures import StorePicturesPart
from .part_cache import CachePlace, CacheTable
from .part_chat import ChatPart, ChatSyncPart
from .part_catalog import CatalogPart, CatalogStatistics, ProfileCheck
from .part_events import SteamEvents
from .part_friends import FriendAchievements, FriendHours, GameNight
from .part_hidden import HiddenGames
from .part_card_watch import CardWatch
from .part_giveaways import Giveaways
from .milestone_dialog import Milestones
from .part_news import GameNews
from .part_releases import Releases
from .paid_dialog import Paid
from .wish_dialog import Wishes
from .part_save_guard import SaveGuard
from .part_shot_guard import ShotGuard
from .room_tab import Room
from .diary_dialog import Diary
from .trophies_dialog import Trophies
from .pile_dialog import Pile
from .downloads_dialog import Downloads
from .gone_dialog import Gone
from .addons_dialog import Addons
from .launch_dialog import Launch
from .players_dialog import Players
from .cloud_dialog import Cloud
from .mods_dialog import Mods
from .jotter_dialog import Jotter
from .shops_dialog import Shops
from .companions_dialog import Companions
from .steam_check_dialog import SteamCheck
from .steam_level_dialog import SteamLevel
from .perfect_dialog import Perfect
from .part_invisible import InvisibleState
from .part_fonts import DicePart, FontsPart
from .part_languages import DialectsPart, LanguagesPart
from .part_morning import MorningReport
from .part_rgb import RgbDevices
from .part_family import SteamFamily
from .part_folders import FoldersPart
from .part_outlets import OUTLET_PARTS
from .part_phones import PhonesPart
from .part_push import OwnPushPart, PhonePushPart
from .part_pair import CodePart, PairPart
from .part_relay import RelayPart, RelayTools, TailscalePart
from .part_net import Net, NetAddresses, NetHistoryPart
from .part_power import PowerState
from .part_tripwire import Tripwire
from .part_schedule import ScheduleRules
from .storage_dialog import open_storage


class HelpText(Part):
    """A button that opens a longer explanation."""
    KEYS = ("", "", "")   # button, title, text

    def build(self) -> None:
        button, title, text = self.KEYS
        self.row(self.button(button, lambda: TextDialog(plain(self.t(title)), self.t(text), self.win,
                                                        plain(self.t("coll_close"))).exec(), FIF.INFO))


class CompareModes(HelpText):
    KEYS = ("compare_modes_btn", "compare_modes_title", "compare_modes_body")


class CookieHelp(HelpText):
    KEYS = ("free_cookie_help_btn", "free_cookie_help_title", "free_cookie_help_body")


class AchievementCount(HelpText):
    KEYS = ("ach_count_explain_btn", "ach_count_explain_title", "ach_count_explain")


class Login(Part):
    def build(self) -> None:
        login = self.win.steam_login
        self.open = self.button("free_mini_login_long_btn", login.sign_in, FIF.GLOBE, primary=True)
        self.test = self.button("free_verify_btn", self._verify, FIF.ACCEPT)
        self.forget = self.button("free_clear_profile_btn", login.forget_profile, FIF.DELETE)
        self.row(self.open, self.test, self.forget)
        self.state = self.note()
        login.status.connect(lambda _text: self.sync())
        login.changed.connect(self.page.sync)

    def _verify(self) -> None:
        if not self.win.steam_login.verify():
            tell(self.win, self.t("free_need_cookies"), error=True)

    def sync(self) -> None:
        login = self.win.steam_login
        self.open.setText(mnemonic_safe(plain(self.t("free_mini_login_cancel_btn" if login.busy
                                                     else "free_mini_login_long_btn"))))
        self.test.setEnabled(not login.busy)
        self.forget.setEnabled(not login.busy)
        self.say(self.state, login.text or plain(self.t(
            "free_session_ready_badge" if login.configured else "free_session_missing_badge")))


ITAD_KEYS = "https://isthereanydeal.com/apps/my/"


class Prices(Part):
    def build(self) -> None:
        self.key = self.button("itad_get_key", lambda: QDesktopServices.openUrl(QUrl(ITAD_KEYS)), FIF.CERTIFICATE)
        self.row(self.key, self.button("price_reload", self.win.live.reload_prices, FIF.SYNC),
                 self.button("price_import_csv", self._import, FIF.DOCUMENT))

    def shown(self) -> bool:
        return sf._prices(self.page.shown())

    def sync(self) -> None:
        self.key.setVisible(sf._lowest(self.page.shown()))

    def _import(self) -> None:
        file = self.pick_file("price_import_csv", "CSV (*.csv *.txt);;* (*)")
        if file is not None:
            self.import_file(file)

    def import_file(self, file: Path) -> None:
        path = cfg.DATA_DIR / price_target.OWN_FILE_NAME
        try:
            text = file.read_text(encoding="utf-8-sig", errors="replace")
            found, bad = price_target.parse_csv(text, {g.name: g.appid for g in self.win.games()})
            price_target.save_own(path, {**price_target.load_own(path), **found})
        except OSError as exc:
            tell(self.win, str(exc), error=True)
            return
        self.done(self.t("price_imported", count=len(found), bad=len(bad)))
        self.win.live.refresh_targets()


class BeatTimes(Part):
    def build(self) -> None:
        self.row(self.button("igdb_get_key", lambda: webbrowser.open(beat_times.KEY_PAGE), FIF.LINK),
                 self.button("beat_reload", self.win.live.reload_beat, FIF.SYNC),
                 self.button("beat_import_csv", self._import, FIF.DOCUMENT))

    def shown(self) -> bool:
        return sf._beat_used(self.page.shown())

    def _import(self) -> None:
        file = self.pick_file("beat_import_csv", "CSV (*.csv *.txt);;* (*)")
        if file is not None:
            self.import_file(file)

    def import_file(self, file: Path) -> None:
        path = cfg.DATA_DIR / beat_times.OWN_FILE_NAME
        try:
            text = file.read_text(encoding="utf-8-sig", errors="replace")
            found, bad = beat_times.parse_csv(text, {g.name: g.appid for g in self.win.games()})
            beat_times.save_own(path, {**beat_times.load_own(path), **found})
        except OSError as exc:
            tell(self.win, str(exc), error=True)
            return
        self.done(self.t("beat_imported", count=len(found), bad=len(bad)))
        self.win.live.refresh_targets()


class GamePictures(Part):
    """Where the pictures of the library list come from, and what lies in the cache folder."""

    def build(self) -> None:
        self.row(self.button("sgdb_get_key", lambda: webbrowser.open(pictures.KEY_PAGE), FIF.LINK),
                 self.button("pic_retry_now", self._again, FIF.SYNC))
        self.state = self.note()
        self.problem = self.note()
        self._counting = False

    def tick(self) -> None:
        bad = self.win.pictures.finder.error == pictures.ERR_KEY
        self.say(self.problem, self.t("pic_err_key") if bad else "")
        if not self._counting:
            self._counting = True
            in_background(self, self.win.pictures.store.stats, self._counted)

    def _counted(self, res) -> None:
        self._counting = False
        if isinstance(res, pictures.Stats):
            self.say(self.state, self.t("pic_state", files=f"{res.files:,}", size=describe_bytes(res.size),
                                        sgdb=f"{res.sgdb:,}", missing=f"{res.missing:,}"))

    def _again(self) -> None:
        self.win.pictures.search_again()
        self.tick()


class RankKey(Part):
    def build(self) -> None:
        self.row(self.button("rk_key_btn", lambda: webbrowser.open(rank_hunter.LADDER_KEY_PAGE), FIF.LINK))


class PaceFriend(Part):
    def build(self) -> None:
        self.check = self.button("pace_check", self._check, FIF.PEOPLE)
        self.row(self.check)
        self.state = self.note()

    def shown(self) -> bool:
        return sf._friend(self.s)

    def _check(self) -> None:
        asked, key = (self.s.ach_pace_friend, self.s.ach_pace_more), self.s.api_key
        people = up.profiles(up.options_from(self.s))
        if up.parse_friend(asked[0]) is None:
            self.say(self.state, self.t("pace_err_invalid"))
            return
        self.check.setEnabled(False)
        self.say(self.state, self.t("pace_checking"))

        def look(text: str) -> tuple:
            try:
                return ("", *up.check_friend(key, text)[1:])
            except up.FriendError as exc:
                return ("private" if exc.code == "no_data" else exc.code, "", 0)

        def done(res) -> None:
            self.check.setEnabled(True)
            if asked != (self.s.ach_pace_friend, self.s.ach_pace_more):   # edited meanwhile
                self.say(self.state, "")
                return
            if isinstance(res, Exception):
                res = [("network", "", 0)]
            lines = [self.t("pace_err_" + code) if code else self.t("pace_ok", name=name, n=n) for code, name, n in res]
            self.say(self.state, lines[0] if len(lines) == 1 else
                     "\n".join(f"{i}: {line}" for i, line in enumerate(lines, 1)))

        in_background(self, lambda: [look(person) for person in people], done)


class PaceTemplates(Part):
    """Kept unlock pace templates: how many games have one, and away with them (v2.5.4)."""

    def build(self) -> None:
        self.state = self.note()
        self.row(self.button("pace_forget", self._forget, FIF.DELETE))
        self._count()

    def _count(self) -> None:
        self.say(self.state, self.t("pace_kept", n=len(pace_templates.kept(pace_templates.folder()))))

    def _forget(self) -> None:
        pace_templates.forget(pace_templates.folder())
        self._count()


class DoneLists(Part):
    def build(self) -> None:
        self.row(self.button("reset", self._reset, FIF.DELETE))

    def _reset(self) -> None:
        if ask(self.win, self.t("confirm_reset")):
            self.win.live.post(self.win.live.engine.forget_done)


class UpdateCheck(Part):
    def build(self) -> None:
        self.row(self.button("check_updates_now_btn", lambda: self.win.updates.check(manual=True), FIF.SYNC),
                 self.button("upd_log_btn", lambda: self.win.updates.show_log(), FIF.HISTORY))


class UpdatePermission(Part):
    """All-users installation: one question of Windows for good instead of one per update (v1.7.7)."""

    def build(self) -> None:
        self.copy = self_update.detect_copy()
        self.needed = update_permission.protected(self.copy) and self_update.needs_elevation(self.copy)
        self.given: Optional[bool] = None
        self.asking = False
        self.state = self.note()
        self.allow = self.button("upd_perm_allow_btn", lambda: self.change(True), FIF.CERTIFICATE)
        self.revoke = self.button("upd_perm_revoke_btn", lambda: self.change(False), FIF.CANCEL)
        self.row(self.allow, self.revoke)
        self.note(self.t("upd_perm_hint"))
        if self.needed:
            self.look()

    def shown(self) -> bool:
        return self.needed and self.s.update_mode != update_auto.OFF

    def sync(self) -> None:
        self.say(self.state, "" if self.given is None else self.t("upd_perm_on" if self.given else "upd_perm_off"))
        self.allow.setVisible(self.given is not True)
        self.revoke.setVisible(self.given is True)
        for b in (self.allow, self.revoke):
            b.setEnabled(not self.asking)

    def look(self) -> None:
        def answer(given) -> None:
            self.given = given is True
            self.sync()

        in_background(self, lambda: update_permission.granted(self.copy), answer)

    def change(self, on: bool) -> None:
        def answer(res) -> None:
            self.asking = False
            if isinstance(res, Exception):
                self.done(self.t("upd_perm_failed", error=str(res)), error=True)
            self.look()
            self.win.updates.ask_alone()

        self.asking = True
        self.sync()
        in_background(self, lambda: update_permission.ask(on, self.copy), answer)


class Autostart(Part):
    def build(self) -> None:
        self.box = SwitchButton(self)
        self.box.setOnText(self.t("qt_on"))
        self.box.setOffText(self.t("qt_off"))
        self.box.checkedChanged.connect(self.set)
        self.row(self.box, title=plain(self.t("autostart")))

    def set(self, on: bool) -> None:
        try:
            autostart.set_enabled(on)
        except OSError as exc:
            self.done(self.t("autostart_failed", error=str(exc)), error=True)
            self.sync()
            return
        self.win.set_option("autostart", bool(on))
        self.done(self.t("autostart_on" if on else "autostart_off"))

    def sync(self) -> None:
        self.box.blockSignals(True)
        self.box.setChecked(autostart.is_enabled())
        self.box.blockSignals(False)


class SetupGuide(Part):
    """The setup assistant once more."""

    def build(self) -> None:
        self.row(self.button("sg_again", self._open, FIF.LEAF))

    def _open(self) -> None:
        from .guide_dialog import open_guide
        open_guide(self.win)


class RiskPart(Part):
    """v4.1.9: what Steam thinks of the program, and the licences of everything in it."""

    def build(self) -> None:
        self.row(self.button("risk_title", self._open, FIF.INFO), self.button("risk_licences", self._licences, FIF.CERTIFICATE))

    def _open(self) -> None:
        from .risk_dialog import open_risk
        open_risk(self.win)

    def _licences(self) -> None:
        from .risk_dialog import open_licences
        open_licences()


class TrayIconPlace(Part):
    """Windows decides which icons are visible; the button opens the page where the user can change that."""

    def build(self) -> None:
        self.row(self.button("tray_taskbar_btn", self._open, FIF.SETTING))

    def shown(self) -> bool:
        return tray.is_supported()

    def _open(self) -> None:
        try:
            tray.open_taskbar_settings()
        except OSError as exc:
            self.done(str(exc), error=True)


class SteamTools(Part):
    ANSWERS = {"restarted": "restart_steam_ok", "shutdown_timeout": "restart_steam_timeout",
               "unsupported": "restart_steam_unsupported", "steam_not_found": "steam_not_found"}

    def build(self) -> None:
        self.buttons = [self.button("cleanup_now_btn", self._clean, FIF.BROOM),
                        self.button("restart_steam_btn", self._restart, FIF.SYNC)]
        self.row(*self.buttons)
        self.row(self.button("storage_win_open", lambda: open_storage(self.win), FIF.SAVE),
                 self.button("coll_open", lambda: open_collections(self.win), FIF.TAG))

    def _steam(self):
        """The Steam folder, or None after telling why it cannot be used now."""
        if self.win.live.busy():
            tell(self.win, self.t("busy"), error=True)
            return None
        folder = find_steam_folder(self.s.steam_path)
        if folder is None:
            tell(self.win, self.t("steam_not_found"), error=True)
        return folder

    def _run(self, work, text) -> None:
        for b in self.buttons:
            b.setEnabled(False)

        def done(res) -> None:
            for b in self.buttons:
                b.setEnabled(True)
            ok, message = (False, str(res)) if isinstance(res, Exception) else text(res)
            self.done(message, error=not ok)

        in_background(self, work, done)

    def _clean(self) -> None:
        folder = self._steam()
        if folder is not None:
            self._run(lambda: cleanup_steam_leftovers(folder), lambda r: (True, self.t(
                "cleanup_done", shader=r.shadercache_removed, reg=r.registry_removed) if r.total
                else self.t("cleanup_nothing")))

    def _restart(self) -> None:
        folder = self._steam()
        if folder is not None and ask(self.win, self.t("confirm_restart_steam")):
            self.log(self.t("restarting_steam"))
            self._run(lambda: restart_steam(folder),
                      lambda r: (r[0], self.t(self.ANSWERS.get(r[1], "restart_steam_error"))))


class OtherDevice(Part):
    def build(self) -> None:
        self.test = self.button("od_test", self._test, FIF.SEARCH)
        self.row(self.test)
        self.state = self.note()

    def _test(self) -> None:
        self.test.setEnabled(False)
        self.say(self.state, self.t("od_testing"))

        def done(res) -> None:
            self.test.setEnabled(True)
            self.say(self.state, f"{res.__class__.__name__}: {res}" if isinstance(res, Exception)
                     else self.describe(res))

        in_background(self, self.win.live.engine.probe_other, done)

    def _game(self, appid: int, name: str) -> str:
        known = next((g.name for g in self.win.games() if g.appid == appid), "")
        return name or known or (f"App {appid}" if appid else self.t("od_nonsteam_game"))

    def describe(self, res: other_device.Result) -> str:
        t = self.t
        hits = ", ".join(t("od_on", game=self._game(h.appid, h.name), device=h.device or t("od_elsewhere"))
                         for h in res.hits)
        lines = [t("od_found", games=hits) if hits else t("od_none") if res.answered else "",
                 " · ".join(f"{t('od_src_' + src)}: {t('od_state_' + res.states[src])}"
                            for src in other_device.SOURCES if src in res.states)]
        for dev in res.devices:
            games = ", ".join(self._game(a, n) for a, n in dev.games[:5])
            if len(dev.games) > 5:
                games += f" … +{len(dev.games) - 5}"
            lines.append(f"• {dev.name}{' (' + t('od_this_pc') + ')' if dev.here else ''}: "
                         + ((games or t("od_idle")) if dev.reachable else t("od_state_error")))
        return "\n".join(line for line in lines if line)


# -- the command line --------------------------------------------------------------------------
class CommandLine(Part):
    def build(self) -> None:
        for key, word in (("cli_try", "status"), ("cli_serve", "serve")):
            line = LineEdit(self)
            line.setReadOnly(True)
            line.setText(cli.command_text(word))
            line.setCursorPosition(0)
            line.setMinimumWidth(320)
            self.row(line, self.button("ai_copy", lambda x=line: self.copy(x.text()), FIF.COPY),
                     title=plain(self.t(key)).rstrip(":："))


# -- encryption and moving to another computer -------------------------------------------------
class PasswordDialog(MessageBoxBase):
    def __init__(self, win, confirm: bool) -> None:
        super().__init__(win)
        t = self.t = win.t
        self.confirm = confirm
        self.viewLayout.addWidget(SubtitleLabel(t("transfer_password_title"), self))
        intro = CaptionLabel(t("transfer_password_export" if confirm else "transfer_password_import",
                               n=transfer_pack.MIN_PASSWORD), self)
        intro.setWordWrap(True)
        intro.setMinimumWidth(400)
        self.viewLayout.addWidget(intro)
        self.edits = []
        for key in ("transfer_password", "transfer_password_again")[:2 if confirm else 1]:
            edit = PasswordLineEdit(self)
            edit.setPlaceholderText(plain(t(key)).rstrip(":"))
            self.viewLayout.addWidget(edit)
            self.edits.append(edit)
        self.problem = CaptionLabel("", self)
        self.problem.setTextColor("#b3261e", "#ff9c94")
        self.viewLayout.addWidget(self.problem)
        self.cancelButton.setText(t("transfer_cancel"))
        self.yesButton.setText("OK")

    def validate(self) -> bool:   # called by the OK button
        pw = self.edits[0].text()
        if self.confirm and len(pw) < transfer_pack.MIN_PASSWORD:
            self.problem.setText(self.t("transfer_password_short", n=transfer_pack.MIN_PASSWORD))
            return False
        if self.confirm and pw != self.edits[1].text():
            self.problem.setText(self.t("transfer_password_mismatch"))
            return False
        return bool(pw)

    @classmethod
    def get(cls, win, confirm: bool) -> str:
        dialog = cls(win, confirm)
        return dialog.edits[0].text() if dialog.exec() else ""


class Security(Part):
    def build(self) -> None:
        self.state = self.note()
        self.buttons = [self.button("transfer_export", self._export, FIF.SHARE),
                        self.button("transfer_import", self._import, FIF.DOWNLOAD)]
        self.row(*self.buttons)
        self.note(self.t("transfer_hint"))
        self.pattern = f"{plain(self.t('transfer_filetype'))} (*{transfer_pack.SUFFIX})"
        # the key may come from the system's key ring, which can take a moment
        in_background(self, lambda: (key_vault.master_key(), key_vault.vault_name(), key_vault.last_error()),
                      self._show_state)

    def _show_state(self, res) -> None:
        if isinstance(res, Exception):
            self.say(self.state, str(res))
            return
        key, vault, error = res
        name = self.t("vault_" + (vault or "file").replace("-", "_"))
        text = (self.t("security_state_locked", vault=name, error=error or "?") if key is None
                else self.t("security_state_ok", vault=name))
        if key is not None and vault == "file":
            text += " " + self.t("vault_file_warning", path=str(key_vault.key_file()))
        self.say(self.state, text)

    def _busy(self, on: bool) -> None:
        for b in self.buttons:
            b.setEnabled(not on)

    def _export(self) -> None:
        t = self.t
        content = transfer_pack.build_content({k: str(getattr(self.s, k, "") or "") for k in secret_box.SECRET_KEYS},
                                              cfg.DATA_DIR, f"python {__version__}")
        if not content["secrets"]:
            tell(self.win, t("transfer_nothing"), error=True)
            return
        password = PasswordDialog.get(self.win, confirm=True)
        target = password and self.pick_target("transfer_export", transfer_pack.default_name(), self.pattern)
        if not target:
            return
        if not target.suffix:
            target = target.with_suffix(transfer_pack.SUFFIX)
        self._busy(True)

        def done(res) -> None:
            self._busy(False)
            if isinstance(res, Exception):
                tell(self.win, str(res), error=True)
            else:
                self.done(t("transfer_exported", file=target.name, n=len(content["secrets"])))

        in_background(self, lambda: transfer_pack.write_file(target, content, password), done)

    def _import(self) -> None:
        source = self.pick_file("transfer_import", self.pattern + ";;* (*)")
        password = PasswordDialog.get(self.win, confirm=False) if source else ""
        if source and password:
            self._busy(True)
            in_background(self, lambda: transfer_pack.read_file(source, password), self._imported)

    def _imported(self, content) -> None:
        self._busy(False)
        t = self.t
        if isinstance(content, Exception):
            wrong = isinstance(content, transfer_pack.TransferError) and content.code == "password"
            tell(self.win, t("transfer_wrong_password" if wrong else "transfer_bad_file"), error=True)
            return
        secrets = transfer_pack.secrets_of(content)
        try:
            files = transfer_pack.restore_files(content, cfg.DATA_DIR)
        except (OSError, safe_store.StoreError) as exc:
            tell(self.win, str(exc), error=True)
            return
        if secrets.get("free_sessionid") or secrets.get("free_steam_login_secure"):
            self.win.set_option("free_save_cookies", True)
        for key, value in secrets.items():
            self.win.set_option(key, value)
        text = t("transfer_imported", n=len(secrets))
        self.done(text + (" " + t("transfer_imported_remote") if files else ""))
        self.page.sync()


PARTS: dict[str, type[Part]] = {
    "languages": LanguagesPart, "dialects": DialectsPart, "fonts": FontsPart, "font_dice": DicePart,
    "compare_modes": CompareModes, "steam_login": Login, "cookie_help": CookieHelp, "prices": Prices,
    "beat_times": BeatTimes, "pictures": GamePictures, "rank_key": RankKey,
    "store_pictures": StorePicturesPart, "packages": PackagesPart, "market": MarketPart, "market_history": MarketHistoryPart, "market_watch": MarketWatchPart,
    "cache_index": CacheIndex, "inventory_log": InventoryLogPart, "card_swap": CardSwapPart,
    "pace_friend": PaceFriend, "pace_templates": PaceTemplates, "ach_count": AchievementCount, "folders": FoldersPart, "done_lists": DoneLists,
    "autostart": Autostart, "setup_guide": SetupGuide, "risk": RiskPart, "tray_icon": TrayIconPlace, "update_check": UpdateCheck, "update_permission": UpdatePermission, "steam_tools": SteamTools, "schedule": ScheduleRules, "other_device": OtherDevice,
    "remote": PairPart, "remote_code": CodePart, "ai": Ai, "ai_rules": AiRules, "browser": Browser, "browser_rules": BrowserRules, "cli": CommandLine, "cache_place": CachePlace, "cache_table": CacheTable,
    "catalog": CatalogPart, "profile_check": ProfileCheck, "catalog_stats": CatalogStatistics, "security": Security,
    "accounts": Accounts, "account_backups": AccountBackups, "events": SteamEvents, "friends": FriendHours, "card_buy": CardBuyPart, "card_watch": CardWatch, "invisible": InvisibleState, "hidden": HiddenGames, "friend_achievements": FriendAchievements, "game_night": GameNight, "giveaways": Giveaways, "releases": Releases, "perfect": Perfect, "paid": Paid, "wishes": Wishes, "level": SteamLevel, "steam_check": SteamCheck, "save_guard": SaveGuard, "shot_guard": ShotGuard, "room": Room, "diary": Diary, "trophies": Trophies, "pile": Pile, "downloads": Downloads, "gone": Gone, "addons": Addons, "launch": Launch, "players": Players, "cloud": Cloud, "mods": Mods, "jotter": Jotter, "companions": Companions, "shops": Shops, "news": GameNews, "milestones": Milestones, "tripwire": Tripwire, "net": Net, "net_history": NetHistoryPart, "net_ip": NetAddresses, "power": PowerState, "morning": MorningReport, "rgb": RgbDevices, "family": SteamFamily,
    "push": PhonePushPart, "push_own": OwnPushPart, "phones": PhonesPart, "chat": ChatPart, "chat_sync": ChatSyncPart, "relay": RelayPart, "relay_tools": RelayTools, "tailscale": TailscalePart,
    **OUTLET_PARTS,
}
