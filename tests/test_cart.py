"""Marked games into the Steam cart, against a cart that lives in this file. Steam is never asked."""
import base64
import io
import json
import time
import unittest
import urllib.error
import urllib.parse
from pathlib import Path
from types import SimpleNamespace

from steam_idle import bundles_view as view, cart
from steam_idle.i18n import TEXTS, Translator

FIX = json.loads((Path(__file__).parent / "fixtures" / "shared" / "bundles.json").read_text(encoding="utf-8"))["cart"]


def login(expires=None):
    claims = {"exp": time.time() + 3600 if expires is None else expires, "aud": ["web:store"]}
    middle = base64.urlsafe_b64encode(json.dumps(claims).encode()).decode().rstrip("=")
    return f"76561190000000000%7C%7Ch.{middle}.SECRET"


class Answer(io.BytesIO):
    def __init__(self, data, eresult=1):
        super().__init__(json.dumps(data).encode())
        self.headers = {"x-eresult": str(eresult)}


class FakeCart:
    def __init__(self, inside=()):
        self.inside, self.refuse, self.posts, self.addresses = list(inside), set(), [], []
        self.fail_post = self.fail_get = None

    def __call__(self, req, timeout=0):
        url = urllib.parse.urlsplit(req.full_url)
        self.addresses.append(url.path)
        assert "SECRET" in url.query
        if url.path.endswith("/GetCart/v1/"):
            assert req.data is None
            if self.fail_get:
                raise self.fail_get
            return Answer({"response": {"cart": {"line_items": [
                {"bundleid" if k.startswith("bundle") else "packageid": int(k.split(":")[1])} for k in self.inside]}}})
        assert url.path.endswith("/AddItemsToCart/v1/")
        keys = [f"bundle:{i['bundleid']}" if "bundleid" in i else f"sub:{i['packageid']}" for i in json.loads(
            urllib.parse.parse_qs(req.data.decode())["input_json"][0])["items"]]
        self.posts.append(keys)
        if self.fail_post:
            raise self.fail_post
        if self.refuse & set(keys):
            return Answer({"response": {}}, 8)
        self.inside += keys
        return Answer({"response": {"line_item_ids": ["1"]}})


def lines(*keys):
    out = []
    for key in keys:
        kind, number = key.split(":")
        out.append(cart.Line(cart.Mark(kind, int(number), f"Name {number}", 49), kind, int(number), 49))
    return out


class CartTest(unittest.TestCase):
    def setUp(self):
        self.steam = FakeCart()
        self.client = cart.Client(login(), opener=self.steam)

    def add(self, *keys, **kw):
        added = self.client.add(lines(*keys), pause=lambda _s: None, **kw)
        return [x.key for x in added.done], [x.key for x in added.missing]

    def test_plan_with_todays_prices(self):
        def opener(_req, timeout=0):
            return Answer({"response": {"store_items": FIX["answer"]}})
        plan = cart.check([cart.Mark(*m) for m in FIX["marks"]], FIX["owned"], FIX["in_cart"], FIX["limit"], opener=opener)
        self.assertEqual([[x.mark.key, x.key, x.price] for x in plan.lines], FIX["lines"])
        self.assertEqual([[m.key, why] for m, why in plan.left_out], FIX["left_out"])
        self.assertEqual((plan.total, [x.mark.key for x in plan.dearer]), (FIX["total"], FIX["dearer"]))
        for lang in TEXTS:
            text = view.plan_text(Translator(lang), plan, 3)
            self.assertNotIn("cart_why", text)
            self.assertIn("EDGE&TRIGGER", text)

    def test_puts_everything_in_batches(self):
        keys, moved = [f"sub:{i}" for i in range(1, 24)] + ["bundle:7"], []
        done, missing = self.add(*keys, on_progress=lambda *a: moved.append(a))
        self.assertEqual((done, missing, self.steam.inside), (keys, [], keys))
        self.assertEqual([len(p) for p in self.steam.posts], [10, 10, 4])
        self.assertEqual(moved, [(10, 24), (20, 24), (24, 24)])

    def test_nothing_but_the_cart_is_ever_called(self):
        """The app must not be able to buy: only these two addresses exist."""
        self.add("sub:1")
        self.assertEqual(set(self.steam.addresses), {f"/IAccountCartService/{m}/v1/" for m in ("GetCart", "AddItemsToCart")})
        source = Path(cart.__file__).read_text(encoding="utf-8").casefold()
        for word in ("checkout", "finalizetransaction", "inittransaction", "purchase/"):
            self.assertNotIn(word, source)

    def test_one_refused_game_does_not_keep_the_others_out(self):
        self.steam.refuse = {"sub:2"}
        self.assertEqual(self.add("sub:1", "sub:2", "sub:3"), (["sub:1", "sub:3"], ["sub:2"]))
        self.assertEqual(self.steam.posts, [["sub:1", "sub:2", "sub:3"], ["sub:1"], ["sub:2"], ["sub:3"]])

    def test_lost_connection_is_looked_up_and_never_sent_twice(self):
        self.steam.fail_post, self.steam.inside = OSError("gone"), ["sub:1"]
        self.assertEqual(self.add("sub:1", "sub:2"), (["sub:1"], ["sub:2"]))
        self.assertEqual(len(self.steam.posts), 1)
        self.steam.inside = []
        with self.assertRaises(cart.CartError) as caught:
            self.add("sub:1")
        self.assertEqual(caught.exception.kind, cart.NETWORK)

    def test_stopping_does_not_call_the_rest_refused(self):
        done, missing = self.add("sub:1", "sub:2", "sub:3", batch=1, should_stop=lambda: len(self.steam.posts) >= 2)
        self.assertEqual((done, missing), (["sub:1", "sub:2"], []))

    def test_errors_in_words_without_the_login(self):
        for secret in ("", login(5.0), "76561190000000000%7C%7Cbroken"):
            with self.assertRaises(cart.CartError) as caught:
                cart.Client(secret, opener=self.steam).content()
            self.assertEqual(caught.exception.kind, cart.LOGIN)
        for code, kind in ((401, cart.LOGIN), (403, cart.LOGIN), (429, cart.BUSY), (503, cart.BUSY), (404, cart.CHANGED)):
            self.steam.fail_get = urllib.error.HTTPError("https://x/?access_token=SECRET", code, "SECRET", {}, None)
            with self.assertRaises(cart.CartError) as caught:
                self.client.content()
            self.assertEqual(caught.exception.kind, kind)
            for lang in TEXTS:
                self.assertNotIn("SECRET", view.error_text(Translator(lang), caught.exception))
        self.assertIsNone(caught.exception.__cause__)

    def test_marks(self):
        marks = cart.Marks()
        a, b = cart.Mark("app", 1, "A", 49), cart.Mark("sub", 1, "B", 200)
        self.assertEqual((marks.toggle(a), marks.toggle(b), len(marks), marks.total), (True, True, 2, 249))
        self.assertFalse(marks.toggle(a))
        self.assertNotIn("app:1", marks)
        marks.set([a, a, b])
        self.assertEqual([m.key for m in marks.all()], ["sub:1", "app:1"])
        marks.drop(["sub:1", "nothing"])
        marks.clear()
        self.assertEqual(len(marks), 0)

    def test_options(self):
        odd = SimpleNamespace(cart_max_items=0, cart_batch="x", cart_pause_ms=10**9, cart_open="?", cart_warn_total=float("nan"))
        self.assertEqual(cart.options_from(odd), {"cart_max_items": 1, "cart_batch": 10, "cart_pause_ms": 10000,
                                                  "cart_confirm": True, "cart_unmark": True, "cart_open": "browser", "cart_warn_total": 50.0})


if __name__ == "__main__":
    unittest.main()
