"""v4.4.7: the new window also loads sign-in, catalog and profile check after the overview."""
import importlib.util
import unittest
from unittest import mock

from steam_idle import community_login
from steam_idle.library import Game

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
if HAVE_QT:
    import test_qt_tools as tools


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtStartOrderTest(unittest.TestCase):
    if HAVE_QT:      # the window of test_qt_tools without its tests
        setUpClass = classmethod(lambda cls: tools.QtToolsTest.setUpClass.__func__(cls))
        setUp, tearDown, spin = (getattr(tools.QtToolsTest, n) for n in ("setUp", "tearDown", "spin"))

    def test_library_first_then_the_rest(self):
        e, clock = self.engine, [1000.0]
        order = e._start_order
        order.clock, order._began = (lambda: clock[0]), 1000.0
        e._maybe_start_catalog, e.start_profile_scan = mock.Mock(), mock.Mock()
        order._left = [type(s)(s.name, {"catalog": e._maybe_start_catalog, "profile": e.start_profile_scan}.get(
            s.name, s.run), s.busy) for s in order._left]
        with mock.patch.object(self.win.steam_login, "restore") as restore, \
                mock.patch.object(e, "_catalog_library") as library:
            e._loaded([Game(10, "Ten", 5, True, "game")], None, True)
            library.assert_not_called()
            for _ in range(20):
                clock[0] += 1
                order.tick(True)
                self.spin()
            restore.assert_called_once()
            e._maybe_start_catalog.assert_called_once()
            e.start_profile_scan.assert_called_once()
            self.assertTrue(order.done)
            e._loaded([Game(10, "Ten", 5, True, "game")], None, True)
            library.assert_called_once()

    def test_family_waits_for_the_sign_in(self):
        e = self.engine
        e._family_waits = True
        with mock.patch.object(community_login, "secure_for", side_effect=lambda v: v) as ask:
            e._family_catch_up()
            self.assertFalse(e._family_asking)
            e._start_order._left.clear()
            e._family_catch_up()
            for _ in range(50):
                if ask.called:
                    break
                self.spin()
        ask.assert_called_once()
        self.assertFalse(e._family_waits)


if __name__ == "__main__":
    unittest.main()
