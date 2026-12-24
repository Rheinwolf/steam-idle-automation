"""Real notifications of Windows with buttons and a bar that counts down (v4.7.3).

The icon next to the clock can only show a text. Windows itself can do more, but wants to know who is
speaking: a program without a Store package signs in under a name of its own in the registry of the user.
Needs the ``winrt-*`` packages of requirements-qt.txt; everywhere else :meth:`Toasts.show` says ``False`` and
the caller shows its notice another way.
"""
from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Optional
from xml.sax.saxutils import quoteattr, escape

from .debug_log import dlog_info, dlog_warn

APP_ID = "Rheinwolf.SteamIdleAutomation"
KEY = r"Software\Classes\AppUserModelId" + "\\" + APP_ID


def toast_xml(title: str, text: str, buttons: Iterable[tuple[str, str]] = (), status: Optional[str] = None) -> str:
    """``buttons``: (answer, text on it). ``status``: with a bar, whose numbers come from :func:`bar_values`."""
    actions = "".join(f"<action activationType=\"foreground\" arguments={quoteattr(answer)} content={quoteattr(label)}/>"
                      for answer, label in buttons)
    bar = "" if status is None else \
        f"<progress value=\"{{value}}\" valueStringOverride=\"{{left}}\" status={quoteattr(status)}/>"
    return ("<toast duration=\"long\" launch=\"open\"><visual><binding template=\"ToastGeneric\">"
            f"<text>{escape(title)}</text><text>{escape(text)}</text>{bar}</binding></visual>"
            + (f"<actions>{actions}</actions>" if actions else "") + "</toast>")


def bar_values(fraction: float, left: str) -> dict[str, str]:
    return {"value": f"{max(0.0, min(1.0, fraction)):.3f}", "left": left}


def sign_in(name: str, icon: str) -> None:
    """Name and picture that stand above our notifications."""
    import winreg
    with winreg.CreateKey(winreg.HKEY_CURRENT_USER, KEY) as key:
        winreg.SetValueEx(key, "DisplayName", 0, winreg.REG_SZ, name)
        if icon:
            winreg.SetValueEx(key, "IconUri", 0, winreg.REG_SZ, icon)


class Toasts:
    """``answer(tag, button)`` is called on a thread of Windows; ``open`` = a click on the notification itself."""

    def __init__(self, name: str, icon: str, answer: Callable[[str, str], None]) -> None:
        self.name, self.icon, self.answer = name, icon, answer
        self.failed = sys.platform != "win32"
        self._notifier: Any = None
        self._shown: dict[str, Any] = {}        # Windows only calls back as long as we keep hold of them

    def _open(self) -> Any:
        if self._notifier is None and not self.failed:
            try:
                from winrt.windows.ui.notifications import ToastNotificationManager
                sign_in(self.name, self.icon)
                self._notifier = ToastNotificationManager.create_toast_notifier(APP_ID)
            except Exception as exc:  # noqa: BLE001 - an old Windows, or notifications were removed from it
                self.failed = True
                dlog_warn("toast", f"no notifications of Windows: {exc}")
        return self._notifier

    def state(self) -> tuple[str, str]:
        """What Windows says: may this program notify, and does a focus session keep things quiet?"""
        notifier = self._open()
        if notifier is None:
            return "none", ""
        setting = mode = "unknown"
        try:
            # a name Windows has never shown anything for has no setting yet: showing something creates it
            setting = notifier.setting.name
        except Exception as exc:  # noqa: BLE001
            dlog_info("toast", f"setting unknown: {exc}")
        try:
            from winrt.windows.ui.notifications import ToastNotificationManager
            mode = ToastNotificationManager.get_default().notification_mode.name
        except Exception as exc:  # noqa: BLE001 - only Windows 11 tells
            dlog_info("toast", f"mode unknown: {exc}")
        return setting, mode

    def heard(self) -> bool:
        """Will a notification pop up? Not if it was switched off or a focus session keeps things quiet."""
        setting, mode = self.state()
        dlog_info("toast", f"notifications of Windows: {setting} {mode}")
        return setting in ("ENABLED", "unknown") and mode in ("UNRESTRICTED", "unknown")

    def show(self, tag: str, title: str, text: str, buttons: Iterable[tuple[str, str]] = (),
             status: Optional[str] = None, values: Optional[dict[str, str]] = None) -> bool:
        notifier = self._open()
        if notifier is None:
            return False
        try:
            from winrt.windows.data.xml.dom import XmlDocument
            from winrt.windows.ui.notifications import NotificationData, ToastActivatedEventArgs, ToastNotification
            self.hide(tag)
            doc = XmlDocument()
            doc.load_xml(toast_xml(title, text, buttons, status))
            toast = ToastNotification(doc)
            toast.tag = tag
            if values:
                toast.data = NotificationData(values)

            def activated(_toast: Any, args: Any) -> None:
                try:
                    button = args.as_(ToastActivatedEventArgs).arguments
                except Exception:  # noqa: BLE001 - then it was a click somewhere on it
                    button = "open"
                self.answer(tag, button or "open")

            toast.add_activated(activated)
            notifier.show(toast)
            self._shown[tag] = toast
            return True
        except Exception as exc:  # noqa: BLE001
            dlog_warn("toast", f"notification not shown: {exc}")
            return False

    def update(self, tag: str, values: dict[str, str]) -> None:
        """New numbers for the bar; the notification itself stays where it is."""
        if tag not in self._shown:
            return
        try:
            from winrt.windows.ui.notifications import NotificationData
            self._notifier.update(NotificationData(values), tag)
        except Exception as exc:  # noqa: BLE001
            dlog_info("toast", f"bar not moved: {exc}")

    def hide(self, tag: str) -> None:
        toast = self._shown.pop(tag, None)
        if toast is not None:
            try:
                self._notifier.hide(toast)
            except Exception as exc:  # noqa: BLE001 - it was wiped away already
                dlog_info("toast", f"notification not hidden: {exc}")

    def __contains__(self, tag: str) -> bool:
        return tag in self._shown
