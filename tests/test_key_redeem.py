"""Tests for redeeming many Steam keys (checklist item G)."""

import io
import json
import os
import sys
import time
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import key_redeem as kr  # noqa: E402
from steam_idle.freepackages import SteamWebSession  # noqa: E402


class _Resp(io.BytesIO):
    def __init__(self, body: str, status: int = 200):
        super().__init__(body.encode())
        self.status = status

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


class KeyRedeemTests(unittest.TestCase):
    def test_extract_keys_from_messy_text(self):
        text = ("Your keys: abcde-fghij-klmno and AAAAA-BBBBB-CCCCC-DDDDD-EEEEE\n"
                "again ABCDE-FGHIJ-KLMNO, not a key: ABCD-EFGHI-JKLMN, too long ABCDEF-GHIJK-LMNOP; "
                "4 blocks 11111-22222-33333-44444")
        self.assertEqual(kr.extract_keys(text),
                         ["ABCDE-FGHIJ-KLMNO", "AAAAA-BBBBB-CCCCC-DDDDD-EEEEE", "11111-22222-33333-44444"])

    def test_mask_hides_all_but_the_first_block(self):
        self.assertEqual(kr.mask("ABCDE-FGHIJ-KLMNO"), "ABCDE-*****-*****")

    def test_interpret_success_and_codes(self):
        ok = kr.interpret_response("K", 200, json.dumps({
            "success": 1, "purchase_result_details": 0,
            "purchase_receipt_info": {"line_items": [{"packageid": 42, "line_item_description": "Portal"}]}}))
        self.assertEqual((ok.state, ok.packages, ok.title), (kr.STATE_REDEEMED, [(42, "Portal")], "Portal"))
        for code, state in ((9, kr.STATE_OWNED), (14, kr.STATE_INVALID), (15, kr.STATE_USED),
                            (24, kr.STATE_BASE_GAME), (13, kr.STATE_REGION), (53, kr.STATE_RATE_LIMIT),
                            (36, kr.STATE_FAILED)):
            r = kr.interpret_response("K", 200, json.dumps({"success": 2, "purchase_result_details": code}))
            self.assertEqual((r.state, r.code), (state, code))
            self.assertIn(f"(code {code})", r.detail)
        self.assertEqual(kr.interpret_response("K", 403, "").state, kr.STATE_AUTH)
        self.assertEqual(kr.interpret_response("K", 200, "<html>login</html>").state, kr.STATE_AUTH)
        self.assertEqual(kr.interpret_response("K", 500, "").state, kr.STATE_FAILED)

    def test_redeem_key_posts_key_and_sessionid(self):
        seen = {}

        def opener(req, timeout=20):
            seen["url"], seen["body"] = req.full_url, req.data.decode()
            return _Resp(json.dumps({"success": 2, "purchase_result_details": 9}))

        r = kr.redeem_key("ABCDE-FGHIJ-KLMNO", SteamWebSession("sid123", "secure"), opener=opener)
        self.assertEqual(r.state, kr.STATE_OWNED)
        self.assertEqual(seen["url"], kr.REGISTER_URL)
        self.assertIn("product_key=ABCDE-FGHIJ-KLMNO", seen["body"])
        self.assertIn("sessionid=sid123", seen["body"])
        self.assertEqual(kr.redeem_key("X", SteamWebSession("", "")).state, kr.STATE_AUTH)

    def test_redeem_all_stops_on_rate_limit_and_keeps_the_rest_waiting(self):
        answers = {"A": kr.STATE_REDEEMED, "B": kr.STATE_RATE_LIMIT}
        sent, sleeps = [], []
        results = kr.redeem_all(["A", "B", "C", "D"],
                                lambda k: (sent.append(k), kr.RedeemResult(k, answers.get(k, kr.STATE_REDEEMED)))[1],
                                delay=3, sleep=sleeps.append)
        self.assertEqual(sent, ["A", "B"])
        self.assertEqual([r.state for r in results],
                         [kr.STATE_REDEEMED, kr.STATE_RATE_LIMIT, kr.STATE_WAITING, kr.STATE_WAITING])
        self.assertEqual(sleeps, [3])
        self.assertEqual(kr.summary(results)[kr.STATE_WAITING], 2)

    def test_redeem_all_honours_stop(self):
        flag = {"stop": False}

        def send(k):
            flag["stop"] = True
            return kr.RedeemResult(k, kr.STATE_REDEEMED)
        results = kr.redeem_all(["A", "B"], send, should_stop=lambda: flag["stop"], delay=0)
        self.assertEqual([r.state for r in results], [kr.STATE_REDEEMED, kr.STATE_WAITING])

    def test_history_is_masked_and_skips_waiting(self):
        with tempfile.TemporaryDirectory() as raw:
            kr.append_history(Path(raw), [kr.RedeemResult("ABCDE-FGHIJ-KLMNO", kr.STATE_REDEEMED, 0, [(1, "X")]),
                                          kr.RedeemResult("ZZZZZ-YYYYY-XXXXX", kr.STATE_WAITING)], now=100)
            rows = kr.load_history(Path(raw))
            self.assertEqual(rows, [{"key": "ABCDE-*****-*****", "state": "redeemed", "code": 0,
                                     "packages": [[1, "X"]], "time": 100}])
            self.assertNotIn("FGHIJ", (Path(raw) / kr.HISTORY_FILE).read_text())


class KeyWindowTests(unittest.TestCase):
    def test_window_redeems_pasted_keys(self):
        if sys.platform != "win32" and not os.environ.get("DISPLAY"):
            self.skipTest("No display available for Tk smoke test")
        import tkinter as tk
        from steam_idle import app as app_mod
        from steam_idle import config as cfg
        from steam_idle.app import App, apply_theme
        from steam_idle.config import Settings, save_settings
        from steam_idle.debug_log import get_logger

        orig_data_dir = cfg.DATA_DIR
        dlog = get_logger()
        orig_level, orig_path = dlog.level, dlog.path
        try:
            with tempfile.TemporaryDirectory() as tmp:
                cfg.set_data_dir(Path(tmp))
                save_settings(Settings(debug_log_level="off", steam_path="__nonexistent__",
                                       free_sessionid="s", free_steam_login_secure="1%7C%7Cx"), cfg.CONFIG_FILE)
                root = tk.Tk()
                root.withdraw()
                apply_theme(root)
                app = App(root)
                try:
                    sent = []

                    def fake_redeem(key, session, opener=None):
                        sent.append(key)
                        return kr.RedeemResult(key, kr.STATE_REDEEMED, 0, [(1, "Game " + key[:1])])
                    with mock.patch.object(app_mod.key_redeem, "redeem_key", fake_redeem), \
                            mock.patch.object(app_mod.key_redeem, "DEFAULT_DELAY_SECONDS", 0), \
                            mock.patch.object(app_mod.messagebox, "askyesno", lambda *a, **k: True), \
                            mock.patch.object(app_mod.messagebox, "showerror", lambda *a, **k: None), \
                            mock.patch.object(app_mod.messagebox, "showwarning",
                                              lambda *a, **k: self.fail("no login in test")):
                        for key, val in (("free_sessionid", "s"), ("free_steam_login_secure", "1%7C%7Cx")):
                            if key in app.vars:
                                app.vars[key].set(val)
                        app._open_key_redeem()
                        win = [w for w in root.winfo_children() if isinstance(w, tk.Toplevel)][-1]

                        def find(widget, cls):
                            for child in widget.winfo_children():
                                if child.winfo_class() == cls:
                                    return child
                                hit = find(child, cls)
                                if hit is not None:
                                    return hit
                            return None

                        find(win, "Text").insert("1.0", "aaaaa-bbbbb-ccccc / DDDDD-EEEEE-FFFFF")
                        start = [b for b in win.winfo_children()[0].winfo_children()[-1].winfo_children()
                                 if str(b.cget("text")) == app.t("keys_start")][0]
                        start.invoke()
                        tree = find(win, "Treeview")
                        end = time.monotonic() + 5
                        while time.monotonic() < end and (len(sent) < 2 or "wait" in str(tree.item(
                                tree.get_children()[-1], "values"))):
                            root.update()
                            time.sleep(0.02)
                        root.update()
                        self.assertEqual(sent, ["AAAAA-BBBBB-CCCCC", "DDDDD-EEEEE-FFFFF"])
                        self.assertEqual(tree.item("AAAAA-BBBBB-CCCCC", "values")[2], "Game A")
                        self.assertTrue((Path(tmp) / kr.HISTORY_FILE).exists())
                        win.destroy()
                finally:
                    app._dlog.remove_listener(app._on_dlog_entry)
                    root.destroy()
        finally:
            cfg.set_data_dir(orig_data_dir)
            dlog.configure(path=orig_path, level=orig_level)


if __name__ == "__main__":
    unittest.main()
