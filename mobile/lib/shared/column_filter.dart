/// Search box per table column ("column filter").
///
/// Same rules as the Python program (`src/steam_idle/column_filter.py`):
/// * plain text: the cell contains it, case ignored (`portal`)
/// * several words: every word, any order (`half life`)
/// * `!word`: the cell does NOT contain it (`!demo`, `portal !demo`)
/// * `>5` `<5` `>=5` `<=5` `=5`: compares the first number in the cell
///   (`>20` matches "21.5h / 26h", `<50` matches "45 %"); `!>5` negates
/// * `5..10`: first number from 5 to 10
/// * `a | b`: either one matches
/// A row is shown when every filled-in box matches.
library;

final RegExp _number = RegExp(r'-?\d+(?:[.,]\d+)?');
final RegExp _compare = RegExp(r'^(>=|<=|>|<|=)\s*(-?\d+(?:[.,]\d+)?)$');
final RegExp _range = RegExp(r'^(-?\d+(?:[.,]\d+)?)\s*\.\.\s*(-?\d+(?:[.,]\d+)?)$');
final RegExp _thousands = RegExp(r'(?<=\d)[,\u00a0\u202f ](?=\d{3}\b)');

double _num(String s) => double.parse(s.replaceAll(',', '.'));

/// First number in a cell ("1,234" counts as 1234).
double? firstNumber(String value) {
  final compact = value.replaceAll(_thousands, '');
  final m = _number.firstMatch(compact);
  return m == null ? null : _num(m.group(0)!);
}

bool _matchOne(String query, String value) {
  final q = query.trim();
  if (q.isEmpty) return true;
  final cmp = _compare.firstMatch(q);
  if (cmp != null) {
    final n = firstNumber(value);
    if (n == null) return false;
    final target = _num(cmp.group(2)!);
    switch (cmp.group(1)) {
      case '>':
        return n > target;
      case '<':
        return n < target;
      case '>=':
        return n >= target;
      case '<=':
        return n <= target;
      default:
        return n == target;
    }
  }
  final rng = _range.firstMatch(q);
  if (rng != null) {
    final n = firstNumber(value);
    var lo = _num(rng.group(1)!);
    var hi = _num(rng.group(2)!);
    if (lo > hi) {
      final t = lo;
      lo = hi;
      hi = t;
    }
    return n != null && n >= lo && n <= hi;
  }
  if (q.startsWith('!') && q.length > 1) {
    final rest = q.substring(1).trim();
    if (_compare.hasMatch(rest) || _range.hasMatch(rest)) return !_matchOne(rest, value);
  }
  final hay = value.toLowerCase();
  for (final word in q.toLowerCase().split(RegExp(r'\s+'))) {
    if (word.isEmpty) continue;
    if (word.startsWith('!') && word.length > 1) {
      if (hay.contains(word.substring(1))) return false;
    } else if (!hay.contains(word)) {
      return false;
    }
  }
  return true;
}

/// True when [value] fits [query].
bool cellMatches(String query, String value) {
  final parts = query.split('|');
  if (parts.length > 1) {
    final filled = parts.where((p) => p.trim().isNotEmpty).toList();
    if (filled.isEmpty) return true;
    return filled.any((p) => _matchOne(p, value));
  }
  return _matchOne(query, value);
}

/// True when every non-empty query in [queries] matches its column in [values].
bool rowMatches(Map<String, String> queries, Map<String, String> values) {
  for (final e in queries.entries) {
    if (e.value.trim().isEmpty) continue;
    if (!cellMatches(e.value, values[e.key] ?? '')) return false;
  }
  return true;
}

bool filtersActive(Map<String, String> queries) => queries.values.any((q) => q.trim().isNotEmpty);
