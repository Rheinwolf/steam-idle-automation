"""One package Steam refuses must not hold up the rest, and Steam's own words must stay visible (31.12.2026).

Steam forwards the website's claim form to checkout.steampowered.com, where the store login does not count.
The login page it ended on was read as the activation limit: Steam's reason was lost, and so were the other
packages the program tries before it waits.
"""

from __future__ import annotations

import io
import json
import sys
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from steam_idle import freepackages  # noqa: E402
from steam_idle.freepackages import (  # noqa: E402
    CLAIM_ERROR, CLAIM_SKIPPED, LOGIN_REDIRECT_DETAIL, SKIP_CAT_BASE_GAME, SKIP_CAT_REJECTED, ClaimedHistory,
    FreeItem, SteamWebSession, _claim_free_license_once, claim_free_batch, claim_free_license, load_claimed, preset_filter,
    save_claimed,
)

BASE_PRODUCT = ("Bevor Sie Ihrem Steam-Account dieses Produkt hinzufügen können, "
                "müssen Sie das Basisprodukt besitzen.")
CHECKOUT_LOGIN = "https://checkout.steampowered.com/login/?redir=checkout%2Faddfreelicense"


class Answer(io.BytesIO):
    status = 200

    def __init__(self, body: str, url: str) -> None:
        super().__init__(body.encode())
        self.url = url

    def geturl(self) -> str:
        return self.url


class Steam:
    """Steam as it answers today: the first address decides, the second one ends on a login page."""

    def __init__(self, refuse) -> None:
        self.refuse = refuse            # subid -> None (added) or (HTTP code, body)
        self.claims: list[int] = []
        self.forms = 0

    def __call__(self, req, timeout=20):
        if "/freelicense/addfreelicense/" not in req.full_url:
            self.forms += 1
            return Answer("<html>Sign In</html>", CHECKOUT_LOGIN)
        subid = int(req.full_url.split("/")[-1].split("?")[0])
        self.claims.append(subid)
        code, body = self.refuse(subid) or (200, "[]")
        if code >= 400:
            raise urllib.error.HTTPError(req.full_url, code, "x", {}, io.BytesIO(body.encode()))
        return Answer(body, req.full_url)


def claim_one(code: int, body: str):
    steam = Steam(lambda _s: (code, body))
    return (*_claim_free_license_once(1, SteamWebSession("s", "l"), opener=steam), steam)


class SteamAnswerTests(unittest.TestCase):
    def test_the_login_page_of_the_second_address_never_replaces_the_first_answer(self) -> None:
        for code, body, start in ((500, "", "HTTP 500"), (404, "null", "unexpected HTTP 404"),
                                  (200, '{"success": 2}', "Steam error (success=2")):
            status, detail, steam = claim_one(code, body)
            self.assertEqual((status, steam.forms), (CLAIM_ERROR, 1))
            self.assertTrue(detail.startswith(start), detail)

    def test_an_unknown_sentence_from_steam_is_shown_word_for_word(self) -> None:
        sentence = "Dieses Paket macht heute Urlaub."
        for body in (json.dumps({"error": sentence}), json.dumps(sentence),
                     f'<div id="error_box">{sentence}</div>'):
            for code in (200, 400, 500):
                status, detail, steam = claim_one(code, body)
                self.assertEqual((status, detail, steam.forms), (CLAIM_ERROR, f"Steam: {sentence}", 0))

    def test_a_missing_base_product_is_recognised(self) -> None:
        for sentence in (BASE_PRODUCT, "You must own the base product before adding this product."):
            for body in (json.dumps({"error": sentence}), f'<div id="error_box">{sentence}</div>'):
                status, detail, _steam = claim_one(200, body)
                self.assertEqual(status, CLAIM_SKIPPED)
                self.assertIn(sentence, detail)
                self.assertEqual(freepackages._classify_skip_category(detail), SKIP_CAT_BASE_GAME)

    def test_a_valid_login_sent_to_the_login_page_is_an_ordinary_refusal(self) -> None:
        session = SteamWebSession("s", "l")
        with mock.patch.object(freepackages, "verify_session", return_value=(True, "")), \
                mock.patch.object(SteamWebSession, "open",
                                  lambda *_a, **_k: Answer("", "https://store.steampowered.com/login/")):
            self.assertEqual(claim_free_license(1, session), (CLAIM_ERROR, LOGIN_REDIRECT_DETAIL))

    def test_the_log_names_the_answer_but_no_token(self) -> None:
        lines: list[str] = []
        with mock.patch.object(freepackages, "dlog_debug", lambda _a, line: lines.append(line)):
            claim_one(404, "<p>Oh no</p> steamLoginSecure=76561198000000000%7C%7CeyJhbGciOiJFZERTQSJ9.abc-def_ghi")
        said = next(line for line in lines if "unexplained" in line)
        self.assertIn("Oh no", said)
        self.assertNotIn("eyJ", said)


class RoundTests(unittest.TestCase):
    def run_round(self, count: int, refuse, history: ClaimedHistory | None = None):
        self.history = history or ClaimedHistory()
        self.steam = Steam(refuse)
        self.shown: list[tuple[str, str, str]] = []
        items = [FreeItem(appid=10_000 + s, subid=s, name=f"Game {s}") for s in range(1, count + 1)]

        def pick(order, without):
            return next((it for it in order if it.key not in without and it.key not in self.history.skipped
                         and it.subid not in self.history.subids), None)

        return claim_free_batch(
            preset_filter("all"), SteamWebSession("s", "l"), set(), set(), self.history,
            item_provider=lambda without: pick(items, without),
            deep_probe_provider=lambda without: pick(items[::-1], without),
            on_item_event=lambda it, st, why: self.shown.append((it.name, st, why)),
            claim_fn=lambda subid, session: _claim_free_license_once(subid, session, opener=self.steam),
            use_store_search=False, batch_size=0, request_delay=0, window_limit=30, window_minutes=90)

    def test_a_refused_package_in_front_does_not_stop_the_round(self) -> None:
        stats = self.run_round(10, lambda s: (404, "null") if s == 1 else None)
        self.assertFalse(stats.rate_limited)
        self.assertEqual(stats.claimed, 9)
        self.assertEqual([e.category for e in self.history.skipped.values()], [SKIP_CAT_REJECTED])
        self.assertEqual(self.steam.claims, [1, 10, *range(2, 10)])  # one look with a random one, dropped for good

    def test_a_missing_base_product_costs_one_try_and_no_pause(self) -> None:
        stats = self.run_round(10, lambda s: (200, json.dumps({"error": BASE_PRODUCT})) if s == 1 else None)
        self.assertEqual((stats.rate_limited, stats.claimed, self.steam.claims.count(1)), (False, 9, 1))
        entry, = self.history.skipped.values()
        self.assertEqual(entry.category, SKIP_CAT_BASE_GAME)
        self.assertIn(BASE_PRODUCT, entry.reason)
        self.assertIn(("Game 1", CLAIM_SKIPPED, entry.reason), self.shown)

    def test_one_package_and_two_random_ones_before_every_pause(self) -> None:
        for history in (None, ClaimedHistory()):
            if history is not None:
                history.fill_window(30, 90)     # our own counter says it is full: Steam still has the last word
            stats = self.run_round(10, lambda _s: (500, ""), history)
            self.assertTrue(stats.rate_limited)
            self.assertIn("3 consecutive", stats.rate_limit_reason)
            self.assertEqual(self.steam.claims, [1, 10, 9])
            self.assertFalse(self.history.skipped)

    def test_one_of_the_two_random_ones_is_enough(self) -> None:
        stats = self.run_round(10, lambda s: (404, "null") if s in (1, 10) else None)
        self.assertEqual((stats.rate_limited, stats.claimed), (False, 8))
        self.assertEqual(self.steam.claims[:3], [1, 10, 9])

    def test_every_check_draws_others_also_after_a_restart(self) -> None:
        history = ClaimedHistory()
        drawn: list[int] = []
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "claimed_free.json"
            for _round in range(4):
                self.run_round(9, lambda _s: (500, ""), history)
                drawn += self.steam.claims[1:]
                save_claimed(history, path)
                history = load_claimed(path)
            self.assertEqual(sorted(drawn), list(range(2, 10)))         # eight draws, no package twice
            self.run_round(9, lambda _s: (500, ""), history)            # all had their turn: it starts over
            self.assertEqual(len(self.steam.claims), 3)

    def test_the_last_package_alone_is_no_limit(self) -> None:
        stats = self.run_round(1, lambda _s: (500, ""))
        self.assertEqual((stats.rate_limited, self.steam.claims), (False, [1]))
        self.assertFalse(self.history.skipped)

    def test_three_refused_in_a_row_are_no_limit_while_random_ones_pass(self) -> None:
        stats = self.run_round(10, lambda s: (404, "null") if s < 4 else None)
        self.assertFalse(stats.rate_limited)
        self.assertEqual(stats.claimed, 7)
        self.assertEqual({e.subid for e in self.history.skipped.values()}, {1, 2, 3})


if __name__ == "__main__":
    unittest.main()
