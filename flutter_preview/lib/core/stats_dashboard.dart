import '../models.dart';
import 'price_target.dart';

/// One game in the value lists ("most expensive hours", "almost at 0.00 €/h").
class GameValue {
  GameValue(this.appid, this.name, this.hours, this.price, this.perHour);
  final int appid;
  final String name;
  final double hours;
  final double price;

  /// null = never played.
  final double? perHour;
}

/// Every number of the statistics dashboard. Same rules as
/// `stats_dashboard.py` in the Python app.
class LibraryStats {
  int total = 0;
  int free = 0;
  int played = 0;
  int unplayed = 0;
  double totalHours = 0;
  double avgHours = 0;
  double medianHours = 0;
  List<(String, int)> buckets = [];
  List<(int, String, double)> topPlayed = [];
  // achievements
  int achGames = 0;
  int achUnlocked = 0;
  int achTotal = 0;
  int achPerfect = 0;
  int achStarted = 0;
  double achAvgPercent = 0;
  // account value
  String currency = 'EUR';
  int priced = 0;
  double valueRegular = 0;
  double valueCurrent = 0;
  double valueLowest = 0;
  int lowestKnown = 0;
  double valueChosen = 0;
  double valueUnplayed = 0;
  double? perHour;
  int atGoal = 0;
  List<GameValue> worstValue = [];
  List<GameValue> closest = [];

  double get saved => (valueRegular - valueCurrent).clamp(0.0, double.infinity);
}

class StatsDashboard {
  StatsDashboard._();

  static const topN = 10;

  /// (key, low inclusive, high exclusive); null = open end.
  static const buckets = <(String, double, double?)>[
    ('never', 0, 0),
    ('lt1', 0, 1),
    ('h1_5', 1, 5),
    ('h5_20', 5, 20),
    ('h20_100', 20, 100),
    ('h100', 100, null),
  ];

  static String bucketKey(double hours) {
    if (hours <= 0) return 'never';
    for (final b in buckets.skip(1)) {
      if (hours >= b.$2 && (b.$3 == null || hours < b.$3!)) return b.$1;
    }
    return buckets.last.$1;
  }

  static double _c(int? cents) => (cents ?? 0) / 100.0;

  static int? _orNull(int? v) => (v == null || v == 0) ? null : v;

  static LibraryStats compute(Iterable<PreviewGame> games, Map<int, StorePrice> store, Map<int, double> own,
      [String source = PriceTarget.sourceRegular]) {
    final list = games.toList();
    final s = LibraryStats()..total = list.length;
    final counts = {for (final b in buckets) b.$1: 0};
    final playedHours = <double>[];
    final percents = <double>[];
    final values = <GameValue>[];
    var pricedHours = 0.0;
    for (final g in list) {
      if (g.isFree) s.free++;
      final hours = g.playtimeMinutes / 60.0;
      counts[bucketKey(hours)] = counts[bucketKey(hours)]! + 1;
      if (hours > 0) {
        playedHours.add(hours);
        s.totalHours += hours;
      }
      if (g.achTotal > 0) {
        s.achGames++;
        final unlocked = g.achUnlocked.clamp(0, g.achTotal);
        s.achUnlocked += unlocked;
        s.achTotal += g.achTotal;
        percents.add(unlocked / g.achTotal * 100.0);
        if (unlocked > 0) s.achStarted++;
        if (unlocked >= g.achTotal) s.achPerfect++;
      }
      if (g.isFree || g.isFamily) continue;
      final sp = store[g.appid];
      if (sp != null && sp.currency.isNotEmpty) s.currency = sp.currency;
      if (sp != null && !sp.free) {
        final regular = _orNull(sp.regularCents) ?? sp.finalCents;
        s.valueRegular += _c(regular);
        s.valueCurrent += _c(sp.finalCents ?? sp.regularCents);
        if (sp.lowestCents != null) {
          s.lowestKnown++;
          s.valueLowest += _c(sp.lowestCents);
        } else {
          s.valueLowest += _c(regular);
        }
      }
      final price = PriceTarget.choosePrice(g.appid, sp, own, source);
      if (price == null || price <= 0) continue;
      s.priced++;
      s.valueChosen += price;
      if (hours <= 0) {
        s.valueUnplayed += price;
        values.add(GameValue(g.appid, g.name, 0, price, null));
        continue;
      }
      pricedHours += hours;
      final per = price / hours;
      if (per < PriceTarget.rounding) s.atGoal++;
      values.add(GameValue(g.appid, g.name, hours, price, per));
    }
    s.played = playedHours.length;
    s.unplayed = s.total - s.played;
    if (playedHours.isNotEmpty) {
      s.avgHours = s.totalHours / playedHours.length;
      final sorted = [...playedHours]..sort();
      final mid = sorted.length ~/ 2;
      s.medianHours = sorted.length.isOdd ? sorted[mid] : (sorted[mid - 1] + sorted[mid]) / 2;
    }
    s.buckets = [for (final b in buckets) (b.$1, counts[b.$1]!)];
    final byPlay = [...list]..sort((a, b) {
        final c = b.playtimeMinutes.compareTo(a.playtimeMinutes);
        return c != 0 ? c : a.name.toLowerCase().compareTo(b.name.toLowerCase());
      });
    s.topPlayed = [
      for (final g in byPlay.take(topN))
        if (g.playtimeMinutes > 0) (g.appid, g.name, g.playtimeMinutes / 60.0)
    ];
    if (percents.isNotEmpty) s.achAvgPercent = percents.reduce((a, b) => a + b) / percents.length;
    if (pricedHours > 0) s.perHour = (s.valueChosen - s.valueUnplayed) / pricedHours;
    final playedValues = values.where((v) => v.perHour != null).toList();
    int byName(GameValue a, GameValue b) => a.name.toLowerCase().compareTo(b.name.toLowerCase());
    s.worstValue = ([...playedValues]..sort((a, b) {
            final c = b.perHour!.compareTo(a.perHour!);
            return c != 0 ? c : byName(a, b);
          }))
        .take(topN)
        .toList();
    s.closest = (playedValues.where((v) => v.perHour! >= PriceTarget.rounding).toList()
          ..sort((a, b) {
            final c = a.perHour!.compareTo(b.perHour!);
            return c != 0 ? c : byName(a, b);
          }))
        .take(topN)
        .toList();
    return s;
  }

  static String _group(String digits, String sep) {
    final out = StringBuffer();
    for (var i = 0; i < digits.length; i++) {
      if (i > 0 && (digits.length - i) % 3 == 0) out.write(sep);
      out.write(digits[i]);
    }
    return out.toString();
  }

  static String _number(double value, int decimals, bool german) {
    final neg = value < 0;
    final fixed = value.abs().toStringAsFixed(decimals);
    final parts = fixed.split('.');
    final whole = _group(parts[0], german ? '.' : ',');
    final text = parts.length > 1 ? '$whole${german ? ',' : '.'}${parts[1]}' : whole;
    return neg ? '-$text' : text;
  }

  /// `1234.5` -> `1.234,50 €` (German) or `1,234.50 €` (English).
  static String money(double value, [String currency = 'EUR', bool german = true]) {
    final text = _number(value, 2, german);
    return currency.toUpperCase() == 'EUR' ? '$text €' : '$text $currency';
  }

  static String hoursText(double hours, [bool german = true]) =>
      '${_number(hours, hours >= 100 ? 0 : 1, german)} h';

  static String count(int n, [bool german = true]) => _number(n.toDouble(), 0, german);
}
