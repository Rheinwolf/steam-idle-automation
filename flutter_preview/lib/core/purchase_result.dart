// Steam's purchase result codes (EPurchaseResultDetail) for free-license claims.
//
// Generated from SteamKit's enums.steamd (all 84 values, 0-83). Same table as the Python app
// (src/steam_idle/purchase_result.py); keep both in sync.

import 'l10n.dart';

const String kGroupOwned = 'owned';
const String kGroupRateLimit = 'rate_limit';
const String kGroupBaseGame = 'base_game';
const String kGroupUnavailable = 'unavailable';
const String kGroupTemporary = 'temporary';
const String kGroupAccount = 'account';
const String kGroupOther = 'other';

class PurchaseResult {
  final int code;
  final String name;
  final String group;
  final String en;
  final String de;
  const PurchaseResult(this.code, this.name, this.group, this.en, this.de);
  String message(String lang) => lang.toLowerCase().startsWith('de') ? de : en;
}

/// Follows the app language (Settings › Themes › Language).
String get _lang => L10n.language == 'de' ? 'de' : 'en';

String steamLanguageParam() => _lang == 'de' ? 'german' : 'english';

const Map<int, PurchaseResult> kPurchaseResults = {
  0: PurchaseResult(0, 'NoDetail', kGroupOther,
      'No details',
      'Keine Details'),
  1: PurchaseResult(1, 'AVSFailure', kGroupOther,
      'Address verification failed',
      'Adressprüfung fehlgeschlagen'),
  2: PurchaseResult(2, 'InsufficientFunds', kGroupOther,
      'Insufficient funds',
      'Nicht genügend Guthaben'),
  3: PurchaseResult(3, 'ContactSupport', kGroupAccount,
      'Please contact Steam Support',
      'Bitte wenden Sie sich an den Steam-Support'),
  4: PurchaseResult(4, 'Timeout', kGroupTemporary,
      'Steam timed out – try again later',
      'Zeitüberschreitung bei Steam – später erneut versuchen'),
  5: PurchaseResult(5, 'InvalidPackage', kGroupUnavailable,
      'This package is invalid or no longer available',
      'Dieses Paket ist ungültig oder nicht mehr erhältlich'),
  6: PurchaseResult(6, 'InvalidPaymentMethod', kGroupOther,
      'Invalid payment method',
      'Ungültige Zahlungsmethode'),
  7: PurchaseResult(7, 'InvalidData', kGroupOther,
      'Steam received invalid data',
      'Steam hat ungültige Daten erhalten'),
  8: PurchaseResult(8, 'OthersInProgress', kGroupTemporary,
      'Another purchase is still in progress',
      'Ein anderer Kauf läuft noch'),
  9: PurchaseResult(9, 'AlreadyPurchased', kGroupOwned,
      'You already own this product',
      'Sie besitzen dieses Produkt bereits'),
  10: PurchaseResult(10, 'WrongPrice', kGroupOther,
      'Price mismatch',
      'Preis stimmt nicht überein'),
  11: PurchaseResult(11, 'FraudCheckFailed', kGroupAccount,
      'Steam\'s fraud check blocked this',
      'Von Steams Betrugsprüfung blockiert'),
  12: PurchaseResult(12, 'CancelledByUser', kGroupOther,
      'Cancelled',
      'Abgebrochen'),
  13: PurchaseResult(13, 'RestrictedCountry', kGroupUnavailable,
      'This product is not available in your country',
      'Dieses Produkt ist in Ihrem Land nicht erhältlich'),
  14: PurchaseResult(14, 'BadActivationCode', kGroupOther,
      'Invalid activation code',
      'Ungültiger Aktivierungscode'),
  15: PurchaseResult(15, 'DuplicateActivationCode', kGroupOther,
      'Activation code already used',
      'Aktivierungscode bereits verwendet'),
  16: PurchaseResult(16, 'UseOtherPaymentMethod', kGroupOther,
      'Use another payment method',
      'Andere Zahlungsmethode verwenden'),
  17: PurchaseResult(17, 'UseOtherFunctionSource', kGroupOther,
      'Use another funding source',
      'Andere Geldquelle verwenden'),
  18: PurchaseResult(18, 'InvalidShippingAddress', kGroupOther,
      'Invalid shipping address',
      'Ungültige Lieferadresse'),
  19: PurchaseResult(19, 'RegionNotSupported', kGroupUnavailable,
      'This product is not available in your region',
      'Dieses Produkt ist in Ihrer Region nicht erhältlich'),
  20: PurchaseResult(20, 'AcctIsBlocked', kGroupAccount,
      'Your account is blocked from purchases',
      'Ihr Account ist für Käufe gesperrt'),
  21: PurchaseResult(21, 'AcctNotVerified', kGroupAccount,
      'Your account is not verified',
      'Ihr Account ist nicht verifiziert'),
  22: PurchaseResult(22, 'InvalidAccount', kGroupAccount,
      'Invalid account',
      'Ungültiger Account'),
  23: PurchaseResult(23, 'StoreBillingCountryMismatch', kGroupAccount,
      'Store country and billing country do not match',
      'Shop-Land und Rechnungsland stimmen nicht überein'),
  24: PurchaseResult(24, 'DoesNotOwnRequiredApp', kGroupBaseGame,
      'This product requires the base game, which you do not own',
      'Für dieses Produkt wird das Basisspiel benötigt, das Sie nicht besitzen'),
  25: PurchaseResult(25, 'CanceledByNewTransaction', kGroupTemporary,
      'Cancelled by a newer transaction',
      'Durch eine neuere Transaktion abgebrochen'),
  26: PurchaseResult(26, 'ForceCanceledPending', kGroupTemporary,
      'Pending transaction was cancelled',
      'Offene Transaktion wurde abgebrochen'),
  27: PurchaseResult(27, 'FailCurrencyTransProvider', kGroupOther,
      'Currency provider error',
      'Fehler beim Währungsanbieter'),
  28: PurchaseResult(28, 'FailedCyberCafe', kGroupAccount,
      'Not allowed for cyber café accounts',
      'Für Internetcafé-Accounts nicht erlaubt'),
  29: PurchaseResult(29, 'NeedsPreApproval', kGroupOther,
      'Needs pre-approval',
      'Vorab-Genehmigung nötig'),
  30: PurchaseResult(30, 'PreApprovalDenied', kGroupOther,
      'Pre-approval denied',
      'Vorab-Genehmigung abgelehnt'),
  31: PurchaseResult(31, 'WalletCurrencyMismatch', kGroupOther,
      'Wallet currency mismatch',
      'Guthaben-Währung passt nicht'),
  32: PurchaseResult(32, 'EmailNotValidated', kGroupAccount,
      'Please verify your e-mail address first',
      'Bitte bestätigen Sie zuerst Ihre E-Mail-Adresse'),
  33: PurchaseResult(33, 'ExpiredCard', kGroupOther,
      'Card expired',
      'Karte abgelaufen'),
  34: PurchaseResult(34, 'TransactionExpired', kGroupTemporary,
      'Transaction expired',
      'Transaktion abgelaufen'),
  35: PurchaseResult(35, 'WouldExceedMaxWallet', kGroupOther,
      'Would exceed the maximum wallet balance',
      'Würde das maximale Guthaben überschreiten'),
  36: PurchaseResult(36, 'MustLoginPS3AppForPurchase', kGroupOther,
      'Must be bought via the PS3 app',
      'Muss über die PS3-App gekauft werden'),
  37: PurchaseResult(37, 'CannotShipToPOBox', kGroupOther,
      'Cannot ship to a P.O. box',
      'Kein Versand an Postfächer'),
  38: PurchaseResult(38, 'InsufficientInventory', kGroupUnavailable,
      'Out of stock',
      'Nicht vorrätig'),
  39: PurchaseResult(39, 'CannotGiftShippedGoods', kGroupOther,
      'Physical goods cannot be gifted',
      'Versandware kann nicht verschenkt werden'),
  40: PurchaseResult(40, 'CannotShipInternationally', kGroupOther,
      'Cannot ship internationally',
      'Kein internationaler Versand'),
  41: PurchaseResult(41, 'BillingAgreementCancelled', kGroupOther,
      'Billing agreement cancelled',
      'Zahlungsvereinbarung gekündigt'),
  42: PurchaseResult(42, 'InvalidCoupon', kGroupOther,
      'Invalid coupon',
      'Ungültiger Gutschein'),
  43: PurchaseResult(43, 'ExpiredCoupon', kGroupOther,
      'Coupon expired',
      'Gutschein abgelaufen'),
  44: PurchaseResult(44, 'AccountLocked', kGroupAccount,
      'Your account is locked',
      'Ihr Account ist gesperrt'),
  45: PurchaseResult(45, 'OtherAbortableInProgress', kGroupTemporary,
      'Another transaction is still in progress',
      'Eine andere Transaktion läuft noch'),
  46: PurchaseResult(46, 'ExceededSteamLimit', kGroupRateLimit,
      'Steam\'s limit was exceeded',
      'Steam-Limit überschritten'),
  47: PurchaseResult(47, 'OverlappingPackagesInCart', kGroupUnavailable,
      'Overlaps with a package you already have',
      'Überschneidet sich mit einem Paket, das Sie schon haben'),
  48: PurchaseResult(48, 'NoWallet', kGroupOther,
      'No Steam wallet',
      'Kein Steam-Guthaben'),
  49: PurchaseResult(49, 'NoCachedPaymentMethod', kGroupOther,
      'No saved payment method',
      'Keine gespeicherte Zahlungsmethode'),
  50: PurchaseResult(50, 'CannotRedeemCodeFromClient', kGroupOther,
      'Code cannot be redeemed in the client',
      'Code kann nicht im Client eingelöst werden'),
  51: PurchaseResult(51, 'PurchaseAmountNoSupportedByProvider', kGroupOther,
      'Amount not supported by the payment provider',
      'Betrag vom Zahlungsanbieter nicht unterstützt'),
  52: PurchaseResult(52, 'OverlappingPackagesInPendingTransaction', kGroupTemporary,
      'Overlaps with a pending transaction',
      'Überschneidet sich mit einer offenen Transaktion'),
  53: PurchaseResult(53, 'RateLimited', kGroupRateLimit,
      'Too many activations – Steam\'s limit is reached, try again later',
      'Zu viele Aktivierungen – Steam-Limit erreicht, später erneut versuchen'),
  54: PurchaseResult(54, 'OwnsExcludedApp', kGroupUnavailable,
      'You own a product that excludes this one',
      'Sie besitzen ein Produkt, das dieses ausschließt'),
  55: PurchaseResult(55, 'CreditCardBinMismatchesType', kGroupOther,
      'Card type mismatch',
      'Kartentyp passt nicht'),
  56: PurchaseResult(56, 'CartValueTooHigh', kGroupOther,
      'Cart value too high',
      'Warenkorbwert zu hoch'),
  57: PurchaseResult(57, 'BillingAgreementAlreadyExists', kGroupOther,
      'Billing agreement already exists',
      'Zahlungsvereinbarung existiert bereits'),
  58: PurchaseResult(58, 'POSACodeNotActivated', kGroupOther,
      'Retail code not activated',
      'Handelscode nicht aktiviert'),
  59: PurchaseResult(59, 'CannotShipToCountry', kGroupOther,
      'Cannot ship to your country',
      'Kein Versand in Ihr Land'),
  60: PurchaseResult(60, 'HungTransactionCancelled', kGroupTemporary,
      'Stuck transaction was cancelled',
      'Hängende Transaktion wurde abgebrochen'),
  61: PurchaseResult(61, 'PaypalInternalError', kGroupTemporary,
      'PayPal internal error',
      'Interner PayPal-Fehler'),
  62: PurchaseResult(62, 'UnknownGlobalCollectError', kGroupTemporary,
      'Payment provider error',
      'Fehler beim Zahlungsanbieter'),
  63: PurchaseResult(63, 'InvalidTaxAddress', kGroupOther,
      'Invalid tax address',
      'Ungültige Steueradresse'),
  64: PurchaseResult(64, 'PhysicalProductLimitExceeded', kGroupOther,
      'Limit for physical products exceeded',
      'Limit für physische Produkte überschritten'),
  65: PurchaseResult(65, 'PurchaseCannotBeReplayed', kGroupTemporary,
      'Purchase cannot be repeated',
      'Kauf kann nicht wiederholt werden'),
  66: PurchaseResult(66, 'DelayedCompletion', kGroupTemporary,
      'Completion delayed – check your licenses later',
      'Abschluss verzögert – Lizenzen später prüfen'),
  67: PurchaseResult(67, 'BundleTypeCannotBeGifted', kGroupOther,
      'This bundle cannot be gifted',
      'Dieses Paket kann nicht verschenkt werden'),
  68: PurchaseResult(68, 'BlockedByUSGov', kGroupUnavailable,
      'Blocked by U.S. government restrictions',
      'Durch US-Regierungsauflagen gesperrt'),
  69: PurchaseResult(69, 'ItemsReservedForCommercialUse', kGroupUnavailable,
      'Reserved for commercial use',
      'Für gewerbliche Nutzung reserviert'),
  70: PurchaseResult(70, 'GiftAlreadyOwned', kGroupOwned,
      'Already owned',
      'Bereits im Besitz'),
  71: PurchaseResult(71, 'GiftInvalidForRecipientRegion', kGroupUnavailable,
      'Not valid in this region',
      'In dieser Region ungültig'),
  72: PurchaseResult(72, 'GiftPricingImbalance', kGroupOther,
      'Gift pricing mismatch',
      'Geschenkpreis passt nicht'),
  73: PurchaseResult(73, 'GiftRecipientNotSpecified', kGroupOther,
      'No gift recipient',
      'Kein Geschenkempfänger'),
  74: PurchaseResult(74, 'ItemsNotAllowedForCommercialUse', kGroupUnavailable,
      'Not allowed for commercial use',
      'Für gewerbliche Nutzung nicht erlaubt'),
  75: PurchaseResult(75, 'BusinessStoreCountryCodeMismatch', kGroupUnavailable,
      'Business store country mismatch',
      'Land des Business-Shops passt nicht'),
  76: PurchaseResult(76, 'UserAssociatedWithManyCafes', kGroupAccount,
      'Account linked to too many cafés',
      'Account mit zu vielen Cafés verknüpft'),
  77: PurchaseResult(77, 'UserNotAssociatedWithCafe', kGroupAccount,
      'Account not linked to a café',
      'Account mit keinem Café verknüpft'),
  78: PurchaseResult(78, 'AddressInvalid', kGroupOther,
      'Invalid address',
      'Ungültige Adresse'),
  79: PurchaseResult(79, 'CreditCardNumberInvalid', kGroupOther,
      'Invalid card number',
      'Ungültige Kartennummer'),
  80: PurchaseResult(80, 'CannotShipToMilitaryPostOffice', kGroupOther,
      'Cannot ship to military post offices',
      'Kein Versand an Militärpostämter'),
  81: PurchaseResult(81, 'BillingNameInvalidResemblesCreditCard', kGroupOther,
      'Billing name looks like a card number',
      'Rechnungsname sieht aus wie eine Kartennummer'),
  82: PurchaseResult(82, 'PaymentMethodTemporarilyUnavailable', kGroupTemporary,
      'Temporarily unavailable',
      'Vorübergehend nicht verfügbar'),
  83: PurchaseResult(83, 'PaymentMethodNotSupportedForProduct', kGroupOther,
      'Not supported for this product',
      'Für dieses Produkt nicht unterstützt'),
};

PurchaseResult? lookupPurchaseResult(int? code) => code == null ? null : kPurchaseResults[code];

/// Human message for a code, always ending in "(code N)" so it can be parsed back.
String describePurchaseResult(int code, [String? lang]) {
  final l = lang ?? _lang;
  final res = kPurchaseResults[code];
  final text = res?.message(l) ?? (l == 'de' ? 'Unbekannter Steam-Code' : 'Unknown Steam code');
  return 'Steam: $text (code $code)';
}

final RegExp _codeRe = RegExp(r'\(code (\d+)\)');

int? codeFromDetail(String detail) {
  final m = _codeRe.firstMatch(detail);
  return m == null ? null : int.parse(m.group(1)!);
}

final RegExp _tagRe = RegExp(r'<[^>]+>');
final List<RegExp> _errorBlockRes = [
  RegExp(r'<div[^>]+id="error_box"[^>]*>(.*?)</div>', dotAll: true, caseSensitive: false),
  RegExp(r'<div[^>]+class="[^"]*\berror\b[^"]*"[^>]*>(.*?)</div>', dotAll: true, caseSensitive: false),
  RegExp(r'<h2[^>]*>\s*(?:Error|Fehler)[^<]*</h2>\s*(?:<[^>]+>\s*)*([^<]{8,400})', dotAll: true, caseSensitive: false),
];

String _unescape(String s) => s
    .replaceAll('&amp;', '&')
    .replaceAll('&lt;', '<')
    .replaceAll('&gt;', '>')
    .replaceAll('&quot;', '"')
    .replaceAll('&#39;', "'")
    .replaceAll('&#039;', "'")
    .replaceAll('&nbsp;', ' ');

/// Pull Steam's own error sentence out of an HTML error page (empty if none found).
String extractPageError(String body) {
  if (body.isEmpty || !body.contains('<')) return '';
  for (final rx in _errorBlockRes) {
    final m = rx.firstMatch(body);
    if (m == null) continue;
    final text = _unescape(m.group(1)!.replaceAll(_tagRe, ' ')).split(RegExp(r'\s+')).where((w) => w.isNotEmpty).join(' ');
    if (text.length >= 8 && text.length <= 400 && !text.contains('{')) return text;
  }
  return '';
}
