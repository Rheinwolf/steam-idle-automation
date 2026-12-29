"""Settings block of "Buy missing cards" (v3.2.7): the way to the page."""
from __future__ import annotations

import contextlib
import io

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import FluentIcon as FIF

from .card_buy_dialog import open_card_buy
from .part_base import Part


class CardBuyPart(Part):
    def build(self) -> None:
        self.row(self.button("buy_btn", lambda: open_card_buy(self.win), FIF.SHOPPING_CART, primary=True))
