import 'dart:convert';

/// JSON a person can read in Notepad: one entry per line instead of one endless
/// line. Containers holding only plain values (`[appid, subid, "name"]`,
/// `{"ok": true, …}`) stay on one line, everything else is indented. Same layout
/// as the Python app (`steam_idle/readable_json.py`), so both read each other's files.
///
/// v3.6.0: every object is written with its keys in reading order, A to Z and
/// 0 to infinity (numbers by value: `"9"` before `"10"`, `"app:372000"` before
/// `"app:1691280"`). Lists keep their order, there it can mean something.
String readableJson(Object? value, {String indent = '  '}) {
  value = sortedForPeople(value);
  final out = StringBuffer();
  bool isFlat(Object? v) {
    if (v is Map) return v.values.every((x) => x is! Map && x is! List);
    if (v is List) return v.every((x) => x is! Map && x is! List);
    return true;
  }

  String oneLine(Object? v) {
    if (v is Map) {
      if (v.isEmpty) return '{}';
      return '{${v.entries.map((e) => '${jsonEncode(e.key.toString())}: ${jsonEncode(e.value)}').join(', ')}}';
    }
    if (v is List) {
      if (v.isEmpty) return '[]';
      return '[${v.map(jsonEncode).join(', ')}]';
    }
    return jsonEncode(v);
  }

  void write(Object? v, int level) {
    if (isFlat(v)) {
      out.write(oneLine(v));
      return;
    }
    final pad = indent * level;
    final inner = indent * (level + 1);
    if (v is Map) {
      out.write('{\n');
      final entries = v.entries.toList();
      for (var i = 0; i < entries.length; i++) {
        out.write('$inner${jsonEncode(entries[i].key.toString())}: ');
        write(entries[i].value, level + 1);
        out.write(i < entries.length - 1 ? ',\n' : '\n');
      }
      out.write('$pad}');
    } else if (v is List) {
      out.write('[\n');
      for (var i = 0; i < v.length; i++) {
        out.write(inner);
        write(v[i], level + 1);
        out.write(i < v.length - 1 ? ',\n' : '\n');
      }
      out.write('$pad]');
    }
  }

  write(value, 0);
  out.write('\n');
  return out.toString();
}

final RegExp _digitRun = RegExp(r'\d+');

List<(bool, String)> _runs(String s) {
  final out = <(bool, String)>[];
  var pos = 0;
  for (final m in _digitRun.allMatches(s)) {
    if (m.start > pos) out.add((false, s.substring(pos, m.start)));
    out.add((true, m.group(0)!));
    pos = m.end;
  }
  if (pos < s.length) out.add((false, s.substring(pos)));
  return out;
}

int _cmpStr(String a, String b) => a == b ? 0 : (a.compareTo(b) < 0 ? -1 : 1);

/// "A to Z, 0 to infinity": digit runs by value, text case-insensitive, digit runs
/// before text runs, the raw text as the last tie-breaker. Same rule as Python's
/// `natural_key` (`steam_idle/readable_json.py`).
int naturalCompare(String a, String b) {
  final ra = _runs(a), rb = _runs(b);
  for (var i = 0; i < ra.length && i < rb.length; i++) {
    final (da, ta) = ra[i];
    final (db, tb) = rb[i];
    if (da != db) return da ? -1 : 1;
    int c;
    if (da) {
      final na = ta.replaceFirst(RegExp(r'^0+'), '');
      final nb = tb.replaceFirst(RegExp(r'^0+'), '');
      final xa = na.isEmpty ? '0' : na, xb = nb.isEmpty ? '0' : nb;
      c = xa.length != xb.length ? (xa.length < xb.length ? -1 : 1) : _cmpStr(xa, xb);
    } else {
      c = _cmpStr(ta.toLowerCase(), tb.toLowerCase());
    }
    if (c != 0) return c;
  }
  if (ra.length != rb.length) return ra.length < rb.length ? -1 : 1;
  return _cmpStr(a, b);
}

/// A copy of [value] with every map's keys in [naturalCompare] order (lists keep theirs).
Object? sortedForPeople(Object? value) {
  if (value is Map) {
    final keys = value.keys.toList()..sort((a, b) => naturalCompare(a.toString(), b.toString()));
    return {for (final k in keys) k.toString(): sortedForPeople(value[k])};
  }
  if (value is List) return [for (final v in value) sortedForPeople(v)];
  return value;
}
