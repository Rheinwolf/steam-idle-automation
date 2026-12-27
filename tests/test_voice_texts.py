"""The examples the phone shows must be sentences the PC understands, in every language (v3.1.1)."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "packaging"))

import voice_l10n  # noqa: E402
from steam_idle import voice  # noqa: E402
from steam_idle.voice_words import LANGS  # noqa: E402
from test_voice import snap  # noqa: E402

GAME = "Buckshot Roulette"
WANTED = {"vo_ex_start": ("game_start", {}), "vo_ex_stop": ("game_stop", {}), "vo_ex_all": ("stop_all", {}), "vo_ex_part": ("start", {"part": "playtime"}),
          "vo_ex_slots": ("slots", {"value": 12}), "vo_ex_open": ("open", {}), "vo_ex_status": ("status", {})}


class Examples(unittest.TestCase):
    def test_every_example_is_understood(self):
        for lang in LANGS:
            texts = voice_l10n.texts(lang)
            for key, (kind, more) in WANTED.items():
                said = texts[key].replace("%1$s", GAME)
                with self.subTest(lang=lang, said=said):
                    got = voice.understand(said, lang, snap())
                    self.assertEqual((got["kind"], got["sure"]), (kind, True))
                    for name, value in more.items():
                        self.assertEqual(got[name], value)
                    if "%1$s" in texts[key]:
                        self.assertEqual(got["games"][0]["name"], GAME)

    def test_the_phones_have_these_texts(self):
        for lang in LANGS:
            lines = (voice_l10n.PHONE / f"{lang}.tsv").read_text(encoding="utf-8").splitlines()
            with self.subTest(lang=lang):
                self.assertEqual([x for x in lines if x.startswith(voice_l10n.MINE)], [f"{k}\t{v}" for k, v in voice_l10n.texts(lang).items()],
                                 "run packaging/voice_l10n.py and packaging/gen_mobile_strings.py")


if __name__ == "__main__":
    unittest.main()
