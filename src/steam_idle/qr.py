"""QR codes for pairing the phone, made by the package ``qrcodegen`` (Project Nayuki, MIT).

Until v4.1.0 a copy of that file lay in this folder. The package is a normal dependency now
(requirements.txt); its licence text is in ``third_party/qrcodegen/LICENSE.md``. The program files
always contain it. A source start without it still works: the code can be typed by hand.
"""

from __future__ import annotations

from typing import Optional

PACKAGE = "qrcodegen"


def matrix(text: str, strong: bool = True) -> Optional[list[list[bool]]]:
    """Rows of modules (``True`` = dark) without a margin; ``None`` when the package is missing.

    ``strong``: 15 % instead of 7 % of the code may be unreadable, for a slightly larger code.
    """
    try:
        from qrcodegen import QrCode
    except ImportError:
        return None
    code = QrCode.encode_text(text, QrCode.Ecc.MEDIUM if strong else QrCode.Ecc.LOW)
    size = range(code.get_size())
    return [[code.get_module(x, y) for x in size] for y in size]
