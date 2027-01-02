"""Both phone apps can do the same (v3.1.4): whoever builds something into one of them hears here that the other one lacks it.

What only one app has stands below with its reason. Everything else that turns up on one side only is a gap.
"""
import re
import unittest
from pathlib import Path

MOBILE = Path(__file__).resolve().parent.parent / "mobile"
KOTLIN = MOBILE / "android-native/app/src"
SWIFT = MOBILE / "ios-native"

# ---- settings that travel between the devices ----
ANDROID_SETTINGS = {
    "shots": "iOS lets no app forbid screenshots",
    "line_": "an iPhone app may not keep a line open in the background, Apple's push service does that",
    "update_": "Apple does not let an app update itself; the iPhone only says that there is something new (app_tell)",
}
IPHONE_SETTINGS = {"app_tell": "Android has update_mode for it"}

# ---- texts, as a sign of functions ----
#: begins of names; everything here is about something the other system does not have, or a matter of design
ANDROID_TEXTS = {
    "upd_": "updates itself", "back_": "goes back to an older version", "push_": "keeps its own line open, and ntfy links exist on Android only",
    "live_update": "Android's name for the Live Activity", "wallpaper": "colours from the wallpaper", "scheme_system": "", "minutes_n": "",
    "notify_blocked": "names Android", "net_ask": "permission of Android 17", "n_channel": "Android's channels", "chat_shots": "iOS lets no app forbid screenshots",
    "name_sys": "Android tells an app its name", "name_none": "", "pair_again": "from the old app",
    "wg_": "the app's own page for a widget; the iPhone's stands in iOS (Edit Widget)",
    "ach_progress": "only the wording: the iPhone writes d_of_n", "back": "iOS names its back button itself", "d_share": "iOS names its share button itself",
    "nt_other_android": "nt_other_ios is the same line for iOS", "start_hint": "only a line below the choice", "vo_privacy": "vo_privacy_ios is the same line for iOS",
}
IPHONE_TEXTS = {
    "ios_": "design of the iPhone app, Apple's rules and names", "lv_": "Live Activity", "in_": "Siri, Shortcuts and Control Center", "wd_": "widgets", "w_": "widgets", "wi_": "the page about the widget; Android's is wg_",
    "vo_denied": "Android's own speech window asks and listens", "vo_listening": "", "vo_privacy_ios": "vo_privacy is the same line for Android",
    "nt_other_ios": "nt_other_android is the same line for Android", "push_own_ios": "when iOS lets the app look", "ch_shut": "the Keychain is locked after a restart",
    "state_live": "Android's cards say it with their button", "state_idle": "", "progress_done": "example in the design settings",
    "notify_blocked_ios": "names iOS", "name_": "an iPhone needs a Shortcut for its name",
    "nt_version_ios": "how late such a message can be on an iPhone without push",
    "load_more": "the button for a PC that did not answer; Android asks again by itself",
}


def used(root: Path, pattern: str) -> str:
    return "\n".join(p.read_text(encoding="utf-8") for p in sorted(root.rglob(pattern)) if "test" not in str(p.relative_to(root)).lower())


def begins(name: str, allowed: dict) -> bool:
    return any(name == a or a.endswith("_") and name.startswith(a) or name.startswith(a + "_") for a in allowed)


class PhoneParity(unittest.TestCase):
    maxDiff = None

    @classmethod
    def setUpClass(cls) -> None:
        cls.kotlin, cls.swift = used(KOTLIN, "*.kt"), used(SWIFT, "*.swift")

    def settings(self) -> tuple:
        kotlin = (KOTLIN / "main/kotlin/io/github/rheinwolf/steamidle/remote/core/Prefs.kt").read_text(encoding="utf-8")
        swift = (SWIFT / "SIARemote/Core/AppPrefs.swift").read_text(encoding="utf-8")
        return set(re.findall(r'(?:flag|pick)\("([a-z_]+)"', kotlin)), set(re.findall(r'\.(?:flag|pick)\("([a-z_]+)"', swift))

    def test_same_shared_settings(self) -> None:
        android, iphone = self.settings()
        self.assertGreater(len(android & iphone), 30)  # the search still finds them
        self.assertEqual([], sorted(n for n in android - iphone if not begins(n, ANDROID_SETTINGS)), "missing in AppPrefs.swift")
        self.assertEqual([], sorted(n for n in iphone - android if not begins(n, IPHONE_SETTINGS)), "missing in Prefs.kt")

    def test_same_texts(self) -> None:
        names = [line.split("\t")[0] for line in (MOBILE / "shared/strings/en.tsv").read_text(encoding="utf-8").splitlines() if "\t" in line]

        def knows(code: str, name: str) -> bool:
            if f'"{name}"' in code:
                return True
            # names put together: t("chat_note_$it"), t("d_area_\(x.id)"); the longest begin that a string of the app has
            parts = name.split("_")
            return any(re.search(rf'"{re.escape("_".join(parts[:i]) + "_")}(?:\$|\\\()', code) for i in range(1, len(parts)))

        android = {n for n in names if knows(self.kotlin, n)}
        iphone = {n for n in names if knows(self.swift, n)}
        self.assertGreater(len(android & iphone), 300)
        self.assertEqual([], sorted(n for n in android - iphone if not begins(n, ANDROID_TEXTS)), "the iPhone app does not have it")
        self.assertEqual([], sorted(n for n in iphone - android if not begins(n, IPHONE_TEXTS)), "the Android app does not have it")

    def test_a_game_button_says_what_it_wants_and_asks_first(self) -> None:
        """v3.1.9: with an old picture on the phone "Start" stopped the game, and single games were stopped without the question."""
        web = (MOBILE.parent / "src/steam_idle/remote_web/index.html").read_text(encoding="utf-8")
        for name, code, call in (("Android", self.kotlin, r'act\("game_toggle"[^\n]*'), ("iPhone", self.swift, r'action\("game_toggle"[^\n]*'), ("browser", web, r"act\('game_toggle'[^\n]*")):
            calls = re.findall(call, code)
            self.assertTrue(calls, name)
            self.assertEqual([], [c for c in calls if "want" not in c], name)
        # whoever starts or stops a game goes through the question
        self.assertEqual(2, len(re.findall(r"asking\((?:g|row)\.running", self.kotlin)))
        self.assertEqual(self.swift.count("@State private var askStop"), self.swift.count("model.prefs.confirmStop { askStop = true }"))
        self.assertEqual(4, self.swift.count("isPresented: $askStop"))

    def test_a_silent_pc_is_not_asked_for_ever(self) -> None:
        """v3.4.2: the pages "Make room" and "Play diary" asked a PC that no longer answers every other second, for as long as they were open."""
        for name, code in (("Android", self.kotlin), ("iPhone", self.swift)):
            self.assertGreaterEqual(len(re.findall(r"missed >= 10", code)), 12, name)
            self.assertIn('"dy_failed"', code, name)
            self.assertIn('"pl_failed"', code, name)
            self.assertIn('"dn_failed"', code, name)


if __name__ == "__main__":
    unittest.main()
