"""The rank hunter in the classic window (v4.4.4) and the translated reasons of a cooldown."""

import unittest

from steam_idle import claim_reason, i18n, i18n_claim_reason, purchase_result, rank_hunter as rh
from steam_idle import rank_words
from steam_idle.freepackages import LOGIN_REDIRECT_LIMIT_DETAIL


def german(key, **kw):
    return i18n.Translator("de")(key, **kw)


class ClaimReasonTest(unittest.TestCase):
    def test_every_language_has_every_text(self):
        self.assertEqual(set(i18n_claim_reason.LANGS), set(i18n.TEXTS))
        for key, row in i18n_claim_reason._ROWS.items():
            self.assertEqual(len(row), 17, key)
            for lang in i18n_claim_reason.LANGS:
                for name in ("used", "limit", "minutes", "n", "detail"):
                    self.assertEqual("{%s}" % name in row[0], "{%s}" % name in i18n.TEXTS[lang][key], (lang, key))

    def test_the_line_from_the_photo_is_german_now(self):
        line = german("free_cooldown_banner", clock="1:18:37", reason=claim_reason.shown(LOGIN_REDIRECT_LIMIT_DETAIL, german))
        self.assertIn("Steam leitet das Hinzufügen zur Login-Seite um", line)
        self.assertNotIn("Steam sends", line)

    def test_every_reason_of_a_cooldown(self):
        for text, part in (("HTTP 429 while reading store page", "Zu viele Anfragen"),
                           ("probe: HTTP 429", "Zu viele Anfragen"),
                           ("rate limited (success=84)", "Aktivierungslimit"),
                           (purchase_result.describe(53, "en"), "Aktivierungslimit"),
                           ("store lookup error", "Shop-Seite"),
                           ("Steam limit reached: 49/50 in 60 min", "49 von 50 in 60 Min."),
                           (f"3 consecutive Steam rejections ({LOGIN_REDIRECT_LIMIT_DETAIL}) – likely Steam's activation limit",
                            "3-mal hintereinander abgelehnt, vermutlich das Aktivierungslimit (Steam leitet")):
            self.assertIn(part, claim_reason.shown(text, german), text)

    def test_unknown_words_stay(self):
        for text in ("", "Steam: Etwas ganz anderes (code 53)", "SubID 5 added"):
            self.assertEqual(claim_reason.shown(text, german), text)


class WordsTest(unittest.TestCase):

    def test_never_and_far_away_have_no_date(self):
        words = rank_words.Words(i18n.Translator("de"))
        opts = rh.normalize_options({"rank_goals": "20k"})
        for per_day in (0.0, 0.0001):
            r = rh.report(100.0, rh.Pace(per_day, "measured", 24), opts)
            self.assertEqual(words.rows(r, lambda _d: self.fail("no date"))[1][3], "–")


if __name__ == "__main__":
    unittest.main()
