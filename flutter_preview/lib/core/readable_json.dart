import 'dart:convert';

/// JSON a person can read in Notepad: one entry per line instead of one endless
/// line. Containers holding only plain values (`[appid, subid, "name"]`,
/// `{"ok": true, …}`) stay on one line, everything else is indented. Same layout
/// as the Python app (`steam_idle/readable_json.py`), so both read each other's files.
String readableJson(Object? value, {String indent = '  '}) {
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
