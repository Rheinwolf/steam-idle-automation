"""The card swaps on the Inventory page (v5.0.3), with a desk that never asks Steam."""
from unittest import mock

from steam_idle import card_swap as cs

from tests import test_qt_inventory as tqi
from tests.test_card_swap import ANNA, BEN, items


class SwapViewTest(tqi.InventoryPageTest):
    """Uses the window of the inventory tests, not their tests."""

    def setUp(self):
        super().setUp()
        from steam_idle.qt_ui import swap_view
        self.sv, self.browsed, self.dialogs, self.yes = swap_view, [], [], True
        test = self

        class Dialog:
            def __init__(self, _win, *texts):
                test.dialogs.append(texts)

            def exec(self):
                return test.yes
        for p in (mock.patch.object(swap_view.webbrowser, "open", self.browsed.append),
                  mock.patch.object(swap_view, "PlanDialog", Dialog),
                  mock.patch.object(swap_view, "tell", lambda _w, text, **_k: self.told.append(text))):
            p.start()
        self.view = self.page.swap
        desk = self.page.desk
        desk.items = items(("A", 3), ("B", 1))
        finder = cs.Finder(desk)
        finder.book.friends = {ANNA: cs.Person(ANNA, "Anna"), BEN: cs.Person(BEN, "Ben")}
        finder.book.shelves = {ANNA: cs.Shelf(1.0, cs.OK, cs.cards_of(items(("C", 2)))), BEN: cs.Shelf(1.0, cs.PRIVATE)}
        self.view.finder = finder
        self.page.set_view("swap")
        self.wait()

    def test_people_and_their_swaps(self):
        self.assertEqual([r.person.name for r in self.view.people.model.rows()], ["Anna", "Ben"])
        self.assertEqual([(p.give.name, p.get.name) for p in self.view.pairs.model.rows()], [("A", "C")])
        self.assertTrue(self.view.open_btn.isEnabled())
        self.view.people.select(lambda r: r.person.id == BEN)
        self.spin()
        self.assertEqual(self.view.pairs.model.rows(), [])
        self.assertIn("private", self.view.note.text())
        self.assertFalse(self.view.open_btn.isEnabled())

    def test_the_page_opens_only_after_the_list_was_shown(self):
        self.yes = False
        self.view.open_btn.click()
        self.assertEqual((len(self.dialogs), self.browsed), (1, []))
        self.assertIn("1 × A (Game)", self.dialogs[0][2])
        self.yes = True
        self.view.open_btn.click()
        self.wait()
        self.assertEqual(len(self.browsed), 1)
        self.assertTrue(self.browsed[0].startswith("https://steamcommunity.com/tradeoffer/new/?partner=2"))
        self.assertTrue(self.view.rows[0].opened)
        self.view.copy_btn.click()
        self.assertIn("1 × A (Game)", self.app.clipboard().text())

    def test_people_by_link_hidden_and_removed(self):
        self.assertFalse(self.view.take_link("nonsense"))
        third = "76561197960265732"
        self.assertTrue(self.view.take_link("https://steamcommunity.com/tradeoffer/new/?partner=4&token=tok"))
        self.wait()
        self.assertEqual(self.s.swap_people, [{"id": third, "name": "", "token": "tok"}])
        self.assertFalse(self.view.take_link(third, cs.Person(ANNA)))
        self.view.remove(cs.Person(third))
        self.view.hide_person(cs.Person(BEN))
        self.wait()
        self.assertEqual([r.person.id for r in self.view.people.model.rows()], [ANNA])
        self.view.skip_games({10})
        self.wait()
        self.assertEqual((self.s.swap_skip_games, self.view.pairs.model.rows()), ("10", []))

    def test_menus_and_the_way_to_the_settings(self):
        row = self.view.rows[0]
        self.assertEqual(len(self.view.person_menu(row).actions()), 6)
        self.assertEqual(len(self.view.pair_menu(row.pairs[0]).actions()), 3)
        self.view.options_btn.click()
        self.spin(0.3)
        self.assertIs(self.win.stackedWidget.currentWidget(), self.win.settings_page)

    def test_a_narrow_window_gets_a_list_instead_of_cut_tabs(self):
        from PySide6.QtCore import QSize
        self.assertTrue(self.page.tabs.isVisible())
        self.assertFalse(self.page.cards[0].isVisible())
        with mock.patch.object(self.page.tabs, "sizeHint", lambda: QSize(5000, 30)):
            self.page._fit_top()
        self.spin()
        self.assertFalse(self.page.tabs.isVisible())
        self.assertTrue(self.page.view_box.isVisible())
        self.page.view_box.setCurrentIndex(0)
        self.spin()
        self.assertEqual(self.page.view, "items")
        self.assertTrue(self.page.cards[0].isVisible())

    def test_another_account_leaves_nothing_behind(self):
        self.view.forget()
        self.assertEqual((self.view.people.model.rows(), self.view.pairs.model.rows()), ([], []))


# the tests of the parent run in their own file
for _name in dir(tqi.InventoryPageTest):
    if _name.startswith("test_"):
        setattr(SwapViewTest, _name, None)
