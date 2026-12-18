"""Steam's purchase result codes (EPurchaseResultDetail) for free-license claims.

Generated from SteamKit's ``enums.steamd`` (all 84 values, 0-83) by the maintainers. Each code
has a group that decides how the app reacts, plus a short message in English and German so the
"Note" column shows what Steam meant, in the app's language. The same table lives in the
Flutter app (``lib/core/purchase_result.dart``); keep both in sync.
"""
from __future__ import annotations

import html
import re
from typing import NamedTuple, Optional

GROUP_OWNED = "owned"            # already in the library -> mark as owned
GROUP_RATE_LIMIT = "rate_limit"  # Steam's activation limit -> pause the pipeline
GROUP_BASE_GAME = "base_game"    # needs a base game -> skip (category base_game)
GROUP_UNAVAILABLE = "unavailable"  # region lock / retired / excluded -> skip (category rejected)
GROUP_TEMPORARY = "temporary"    # transient Steam hiccup -> retry later
GROUP_ACCOUNT = "account"        # problem with the Steam account itself -> show clearly, retry later
GROUP_OTHER = "other"            # payment-only codes that should never happen for free packages


class PurchaseResult(NamedTuple):
    code: int
    name: str
    group: str
    en: str
    de: str

    def message(self, lang: str = "en") -> str:
        return self.de if (lang or "").lower().startswith("de") else self.en


_TABLE: dict[int, PurchaseResult] = {
    0: PurchaseResult(0, 'NoDetail', GROUP_OTHER,
                       'No details',
                       'Keine Details'),
    1: PurchaseResult(1, 'AVSFailure', GROUP_OTHER,
                       'Address verification failed',
                       'Adressprüfung fehlgeschlagen'),
    2: PurchaseResult(2, 'InsufficientFunds', GROUP_OTHER,
                       'Insufficient funds',
                       'Nicht genügend Guthaben'),
    3: PurchaseResult(3, 'ContactSupport', GROUP_ACCOUNT,
                       'Please contact Steam Support',
                       'Bitte wenden Sie sich an den Steam-Support'),
    4: PurchaseResult(4, 'Timeout', GROUP_TEMPORARY,
                       'Steam timed out – try again later',
                       'Zeitüberschreitung bei Steam – später erneut versuchen'),
    5: PurchaseResult(5, 'InvalidPackage', GROUP_UNAVAILABLE,
                       'This package is invalid or no longer available',
                       'Dieses Paket ist ungültig oder nicht mehr erhältlich'),
    6: PurchaseResult(6, 'InvalidPaymentMethod', GROUP_OTHER,
                       'Invalid payment method',
                       'Ungültige Zahlungsmethode'),
    7: PurchaseResult(7, 'InvalidData', GROUP_OTHER,
                       'Steam received invalid data',
                       'Steam hat ungültige Daten erhalten'),
    8: PurchaseResult(8, 'OthersInProgress', GROUP_TEMPORARY,
                       'Another purchase is still in progress',
                       'Ein anderer Kauf läuft noch'),
    9: PurchaseResult(9, 'AlreadyPurchased', GROUP_OWNED,
                       'You already own this product',
                       'Sie besitzen dieses Produkt bereits'),
    10: PurchaseResult(10, 'WrongPrice', GROUP_OTHER,
                       'Price mismatch',
                       'Preis stimmt nicht überein'),
    11: PurchaseResult(11, 'FraudCheckFailed', GROUP_ACCOUNT,
                       "Steam's fraud check blocked this",
                       'Von Steams Betrugsprüfung blockiert'),
    12: PurchaseResult(12, 'CancelledByUser', GROUP_OTHER,
                       'Cancelled',
                       'Abgebrochen'),
    13: PurchaseResult(13, 'RestrictedCountry', GROUP_UNAVAILABLE,
                       'This product is not available in your country',
                       'Dieses Produkt ist in Ihrem Land nicht erhältlich'),
    14: PurchaseResult(14, 'BadActivationCode', GROUP_OTHER,
                       'Invalid activation code',
                       'Ungültiger Aktivierungscode'),
    15: PurchaseResult(15, 'DuplicateActivationCode', GROUP_OTHER,
                       'Activation code already used',
                       'Aktivierungscode bereits verwendet'),
    16: PurchaseResult(16, 'UseOtherPaymentMethod', GROUP_OTHER,
                       'Use another payment method',
                       'Andere Zahlungsmethode verwenden'),
    17: PurchaseResult(17, 'UseOtherFunctionSource', GROUP_OTHER,
                       'Use another funding source',
                       'Andere Geldquelle verwenden'),
    18: PurchaseResult(18, 'InvalidShippingAddress', GROUP_OTHER,
                       'Invalid shipping address',
                       'Ungültige Lieferadresse'),
    19: PurchaseResult(19, 'RegionNotSupported', GROUP_UNAVAILABLE,
                       'This product is not available in your region',
                       'Dieses Produkt ist in Ihrer Region nicht erhältlich'),
    20: PurchaseResult(20, 'AcctIsBlocked', GROUP_ACCOUNT,
                       'Your account is blocked from purchases',
                       'Ihr Account ist für Käufe gesperrt'),
    21: PurchaseResult(21, 'AcctNotVerified', GROUP_ACCOUNT,
                       'Your account is not verified',
                       'Ihr Account ist nicht verifiziert'),
    22: PurchaseResult(22, 'InvalidAccount', GROUP_ACCOUNT,
                       'Invalid account',
                       'Ungültiger Account'),
    23: PurchaseResult(23, 'StoreBillingCountryMismatch', GROUP_ACCOUNT,
                       'Store country and billing country do not match',
                       'Shop-Land und Rechnungsland stimmen nicht überein'),
    24: PurchaseResult(24, 'DoesNotOwnRequiredApp', GROUP_BASE_GAME,
                       'This product requires the base game, which you do not own',
                       'Für dieses Produkt wird das Basisspiel benötigt, das Sie nicht besitzen'),
    25: PurchaseResult(25, 'CanceledByNewTransaction', GROUP_TEMPORARY,
                       'Cancelled by a newer transaction',
                       'Durch eine neuere Transaktion abgebrochen'),
    26: PurchaseResult(26, 'ForceCanceledPending', GROUP_TEMPORARY,
                       'Pending transaction was cancelled',
                       'Offene Transaktion wurde abgebrochen'),
    27: PurchaseResult(27, 'FailCurrencyTransProvider', GROUP_OTHER,
                       'Currency provider error',
                       'Fehler beim Währungsanbieter'),
    28: PurchaseResult(28, 'FailedCyberCafe', GROUP_ACCOUNT,
                       'Not allowed for cyber café accounts',
                       'Für Internetcafé-Accounts nicht erlaubt'),
    29: PurchaseResult(29, 'NeedsPreApproval', GROUP_OTHER,
                       'Needs pre-approval',
                       'Vorab-Genehmigung nötig'),
    30: PurchaseResult(30, 'PreApprovalDenied', GROUP_OTHER,
                       'Pre-approval denied',
                       'Vorab-Genehmigung abgelehnt'),
    31: PurchaseResult(31, 'WalletCurrencyMismatch', GROUP_OTHER,
                       'Wallet currency mismatch',
                       'Guthaben-Währung passt nicht'),
    32: PurchaseResult(32, 'EmailNotValidated', GROUP_ACCOUNT,
                       'Please verify your e-mail address first',
                       'Bitte bestätigen Sie zuerst Ihre E-Mail-Adresse'),
    33: PurchaseResult(33, 'ExpiredCard', GROUP_OTHER,
                       'Card expired',
                       'Karte abgelaufen'),
    34: PurchaseResult(34, 'TransactionExpired', GROUP_TEMPORARY,
                       'Transaction expired',
                       'Transaktion abgelaufen'),
    35: PurchaseResult(35, 'WouldExceedMaxWallet', GROUP_OTHER,
                       'Would exceed the maximum wallet balance',
                       'Würde das maximale Guthaben überschreiten'),
    36: PurchaseResult(36, 'MustLoginPS3AppForPurchase', GROUP_OTHER,
                       'Must be bought via the PS3 app',
                       'Muss über die PS3-App gekauft werden'),
    37: PurchaseResult(37, 'CannotShipToPOBox', GROUP_OTHER,
                       'Cannot ship to a P.O. box',
                       'Kein Versand an Postfächer'),
    38: PurchaseResult(38, 'InsufficientInventory', GROUP_UNAVAILABLE,
                       'Out of stock',
                       'Nicht vorrätig'),
    39: PurchaseResult(39, 'CannotGiftShippedGoods', GROUP_OTHER,
                       'Physical goods cannot be gifted',
                       'Versandware kann nicht verschenkt werden'),
    40: PurchaseResult(40, 'CannotShipInternationally', GROUP_OTHER,
                       'Cannot ship internationally',
                       'Kein internationaler Versand'),
    41: PurchaseResult(41, 'BillingAgreementCancelled', GROUP_OTHER,
                       'Billing agreement cancelled',
                       'Zahlungsvereinbarung gekündigt'),
    42: PurchaseResult(42, 'InvalidCoupon', GROUP_OTHER,
                       'Invalid coupon',
                       'Ungültiger Gutschein'),
    43: PurchaseResult(43, 'ExpiredCoupon', GROUP_OTHER,
                       'Coupon expired',
                       'Gutschein abgelaufen'),
    44: PurchaseResult(44, 'AccountLocked', GROUP_ACCOUNT,
                       'Your account is locked',
                       'Ihr Account ist gesperrt'),
    45: PurchaseResult(45, 'OtherAbortableInProgress', GROUP_TEMPORARY,
                       'Another transaction is still in progress',
                       'Eine andere Transaktion läuft noch'),
    46: PurchaseResult(46, 'ExceededSteamLimit', GROUP_RATE_LIMIT,
                       "Steam's limit was exceeded",
                       'Steam-Limit überschritten'),
    47: PurchaseResult(47, 'OverlappingPackagesInCart', GROUP_UNAVAILABLE,
                       'Overlaps with a package you already have',
                       'Überschneidet sich mit einem Paket, das Sie schon haben'),
    48: PurchaseResult(48, 'NoWallet', GROUP_OTHER,
                       'No Steam wallet',
                       'Kein Steam-Guthaben'),
    49: PurchaseResult(49, 'NoCachedPaymentMethod', GROUP_OTHER,
                       'No saved payment method',
                       'Keine gespeicherte Zahlungsmethode'),
    50: PurchaseResult(50, 'CannotRedeemCodeFromClient', GROUP_OTHER,
                       'Code cannot be redeemed in the client',
                       'Code kann nicht im Client eingelöst werden'),
    51: PurchaseResult(51, 'PurchaseAmountNoSupportedByProvider', GROUP_OTHER,
                       'Amount not supported by the payment provider',
                       'Betrag vom Zahlungsanbieter nicht unterstützt'),
    52: PurchaseResult(52, 'OverlappingPackagesInPendingTransaction', GROUP_TEMPORARY,
                       'Overlaps with a pending transaction',
                       'Überschneidet sich mit einer offenen Transaktion'),
    53: PurchaseResult(53, 'RateLimited', GROUP_RATE_LIMIT,
                       "Too many activations – Steam's limit is reached, try again later",
                       'Zu viele Aktivierungen – Steam-Limit erreicht, später erneut versuchen'),
    54: PurchaseResult(54, 'OwnsExcludedApp', GROUP_UNAVAILABLE,
                       'You own a product that excludes this one',
                       'Sie besitzen ein Produkt, das dieses ausschließt'),
    55: PurchaseResult(55, 'CreditCardBinMismatchesType', GROUP_OTHER,
                       'Card type mismatch',
                       'Kartentyp passt nicht'),
    56: PurchaseResult(56, 'CartValueTooHigh', GROUP_OTHER,
                       'Cart value too high',
                       'Warenkorbwert zu hoch'),
    57: PurchaseResult(57, 'BillingAgreementAlreadyExists', GROUP_OTHER,
                       'Billing agreement already exists',
                       'Zahlungsvereinbarung existiert bereits'),
    58: PurchaseResult(58, 'POSACodeNotActivated', GROUP_OTHER,
                       'Retail code not activated',
                       'Handelscode nicht aktiviert'),
    59: PurchaseResult(59, 'CannotShipToCountry', GROUP_OTHER,
                       'Cannot ship to your country',
                       'Kein Versand in Ihr Land'),
    60: PurchaseResult(60, 'HungTransactionCancelled', GROUP_TEMPORARY,
                       'Stuck transaction was cancelled',
                       'Hängende Transaktion wurde abgebrochen'),
    61: PurchaseResult(61, 'PaypalInternalError', GROUP_TEMPORARY,
                       'PayPal internal error',
                       'Interner PayPal-Fehler'),
    62: PurchaseResult(62, 'UnknownGlobalCollectError', GROUP_TEMPORARY,
                       'Payment provider error',
                       'Fehler beim Zahlungsanbieter'),
    63: PurchaseResult(63, 'InvalidTaxAddress', GROUP_OTHER,
                       'Invalid tax address',
                       'Ungültige Steueradresse'),
    64: PurchaseResult(64, 'PhysicalProductLimitExceeded', GROUP_OTHER,
                       'Limit for physical products exceeded',
                       'Limit für physische Produkte überschritten'),
    65: PurchaseResult(65, 'PurchaseCannotBeReplayed', GROUP_TEMPORARY,
                       'Purchase cannot be repeated',
                       'Kauf kann nicht wiederholt werden'),
    66: PurchaseResult(66, 'DelayedCompletion', GROUP_TEMPORARY,
                       'Completion delayed – check your licenses later',
                       'Abschluss verzögert – Lizenzen später prüfen'),
    67: PurchaseResult(67, 'BundleTypeCannotBeGifted', GROUP_OTHER,
                       'This bundle cannot be gifted',
                       'Dieses Paket kann nicht verschenkt werden'),
    68: PurchaseResult(68, 'BlockedByUSGov', GROUP_UNAVAILABLE,
                       'Blocked by U.S. government restrictions',
                       'Durch US-Regierungsauflagen gesperrt'),
    69: PurchaseResult(69, 'ItemsReservedForCommercialUse', GROUP_UNAVAILABLE,
                       'Reserved for commercial use',
                       'Für gewerbliche Nutzung reserviert'),
    70: PurchaseResult(70, 'GiftAlreadyOwned', GROUP_OWNED,
                       'Already owned',
                       'Bereits im Besitz'),
    71: PurchaseResult(71, 'GiftInvalidForRecipientRegion', GROUP_UNAVAILABLE,
                       'Not valid in this region',
                       'In dieser Region ungültig'),
    72: PurchaseResult(72, 'GiftPricingImbalance', GROUP_OTHER,
                       'Gift pricing mismatch',
                       'Geschenkpreis passt nicht'),
    73: PurchaseResult(73, 'GiftRecipientNotSpecified', GROUP_OTHER,
                       'No gift recipient',
                       'Kein Geschenkempfänger'),
    74: PurchaseResult(74, 'ItemsNotAllowedForCommercialUse', GROUP_UNAVAILABLE,
                       'Not allowed for commercial use',
                       'Für gewerbliche Nutzung nicht erlaubt'),
    75: PurchaseResult(75, 'BusinessStoreCountryCodeMismatch', GROUP_UNAVAILABLE,
                       'Business store country mismatch',
                       'Land des Business-Shops passt nicht'),
    76: PurchaseResult(76, 'UserAssociatedWithManyCafes', GROUP_ACCOUNT,
                       'Account linked to too many cafés',
                       'Account mit zu vielen Cafés verknüpft'),
    77: PurchaseResult(77, 'UserNotAssociatedWithCafe', GROUP_ACCOUNT,
                       'Account not linked to a café',
                       'Account mit keinem Café verknüpft'),
    78: PurchaseResult(78, 'AddressInvalid', GROUP_OTHER,
                       'Invalid address',
                       'Ungültige Adresse'),
    79: PurchaseResult(79, 'CreditCardNumberInvalid', GROUP_OTHER,
                       'Invalid card number',
                       'Ungültige Kartennummer'),
    80: PurchaseResult(80, 'CannotShipToMilitaryPostOffice', GROUP_OTHER,
                       'Cannot ship to military post offices',
                       'Kein Versand an Militärpostämter'),
    81: PurchaseResult(81, 'BillingNameInvalidResemblesCreditCard', GROUP_OTHER,
                       'Billing name looks like a card number',
                       'Rechnungsname sieht aus wie eine Kartennummer'),
    82: PurchaseResult(82, 'PaymentMethodTemporarilyUnavailable', GROUP_TEMPORARY,
                       'Temporarily unavailable',
                       'Vorübergehend nicht verfügbar'),
    83: PurchaseResult(83, 'PaymentMethodNotSupportedForProduct', GROUP_OTHER,
                       'Not supported for this product',
                       'Für dieses Produkt nicht unterstützt'),
}

_LANG = "en"


def set_message_language(lang: str) -> None:
    """Language for Steam messages: ``"de"`` or ``"en"`` (default)."""
    global _LANG
    _LANG = "de" if (lang or "").lower().startswith("de") else "en"


def message_language() -> str:
    return _LANG


def steam_language_param() -> str:
    """Value for Steam's ``?l=`` parameter so Steam's own pages answer in the app's language."""
    return "german" if _LANG == "de" else "english"


def lookup(code: Optional[int]) -> Optional[PurchaseResult]:
    if code is None:
        return None
    return _TABLE.get(int(code))


def all_codes() -> list[PurchaseResult]:
    return [_TABLE[k] for k in sorted(_TABLE)]


def describe(code: int, lang: Optional[str] = None) -> str:
    """Human message for a code, always ending in ``(code N)`` so it can be parsed back."""
    res = lookup(code)
    text = res.message(lang or _LANG) if res else ("Unbekannter Steam-Code" if (lang or _LANG) == "de" else "Unknown Steam code")
    return f"Steam: {text} (code {int(code)})"


_CODE_RE = re.compile(r"\(code (\d+)\)")


def code_from_detail(detail: str) -> Optional[int]:
    """Read the ``(code N)`` back out of a detail text written by :func:`describe`."""
    m = _CODE_RE.search(detail or "")
    return int(m.group(1)) if m else None


_TAG_RE = re.compile(r"<[^>]+>")
_ERROR_BLOCK_RES = (
    re.compile(r'<div[^>]+id="error_box"[^>]*>(.*?)</div>', re.S | re.I),
    re.compile(r'<div[^>]+class="[^"]*\berror\b[^"]*"[^>]*>(.*?)</div>', re.S | re.I),
    re.compile(r'<h2[^>]*>\s*(?:Error|Fehler)[^<]*</h2>\s*(?:<[^>]+>\s*)*([^<]{8,400})', re.S | re.I),
)


def extract_page_error(body: str) -> str:
    """Pull Steam's own error sentence out of an HTML error page (empty if none found).

    Steam renders it in the account language (or the ``?l=`` language), so the user sees
    exactly what the website would show.
    """
    if not body or "<" not in body:
        return ""
    for rx in _ERROR_BLOCK_RES:
        m = rx.search(body)
        if not m:
            continue
        text = html.unescape(_TAG_RE.sub(" ", m.group(1)))
        text = " ".join(text.split())
        if 8 <= len(text) <= 400 and "{" not in text:
            return text
    return ""
