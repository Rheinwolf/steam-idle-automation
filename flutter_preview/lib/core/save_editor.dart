// Savegame editor (v3.8.4) – Dart port of src/steam_idle/save_editor.py.
//
// Opens a game's save files, shows them as a flat list of entries (path, type, value),
// lets the user change values and writes them back *in their own format*:
//   json     – only the edited values are spliced into the original text (layout kept byte for byte)
//   ini      – line by line, comments and spacing kept
//   xml      – element texts and attributes spliced in place (Unity prefs on Linux), comments kept
//   plist    – XML property lists (binary plists open in the hex view)
//   sqlite   – one entry per cell, UPDATE … WHERE rowid = ? in one transaction
//   registry – Windows registry values via reg.exe (Unity PlayerPrefs strings: REG_BINARY + \0)
//   text     – one entry per line
//   hex      – fallback: hex rows, byte patches, typed value search
// gzip/zlib-packed saves are unpacked and packed again. Before each save the file is copied to
// <backup root>/<appid>/<stamp>-<name> (+ .json sidecar); restoreLast() undoes a save.
//
// No flutter import: usable from tests and isolates.

import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

import 'package:crypto/crypto.dart';
import 'package:sqlite3/sqlite3.dart';

const kSedFormats = ['json', 'ini', 'xml', 'plist', 'sqlite', 'registry', 'text', 'hex'];
const kSedKinds = ['str', 'int', 'float', 'bool', 'null', 'bytes', 'date'];
const kSedIndents = ['auto', '0', '2', '4', 'tab'];
const kSedEncodings = ['auto', 'utf-8', 'utf-16', 'cp1252', 'latin-1'];
const kSedEndians = ['little', 'big'];
const kSedHexTypes = ['auto', 'int8', 'int16', 'int32', 'int64', 'float', 'double', 'utf8', 'utf16', 'hex'];
const _side = '.json';

const kSedExtensions = {
  '.json': 'json', '.jsn': 'json',
  '.ini': 'ini', '.cfg': 'ini', '.conf': 'ini', '.inf': 'ini', '.properties': 'ini',
  '.xml': 'xml', '.config': 'xml',
  '.plist': 'plist',
  '.db': 'sqlite', '.sqlite': 'sqlite', '.sqlite3': 'sqlite', '.db3': 'sqlite',
  '.txt': 'text', '.log': 'text', '.csv': 'text', '.lua': 'text', '.yaml': 'text', '.yml': 'text',
};
final _sqliteMagic = ascii.encode('SQLite format 3') + [0];
final _bplistMagic = ascii.encode('bplist00');

class SedError implements Exception {
  SedError(this.message);
  final String message;
  @override
  String toString() => message;
}

class SedChangedOnDisk extends SedError {
  SedChangedOnDisk(super.message);
}

class SedTypeMismatch extends SedError {
  SedTypeMismatch(super.message);
}

// ----------------------------------------------------------------------------- options

int _int(Object? v, int def, int lo, int hi) {
  final n = int.tryParse('${v ?? ''}'.trim());
  if (n == null) return def;
  return n.clamp(lo, hi);
}

class SedOptions {
  SedOptions({
    this.backup = true,
    this.backupKeep = 20,
    this.fullBackup = false,
    this.confirm = true,
    this.keepTypes = true,
    this.checkChanged = true,
    this.decompress = true,
    this.hexFallback = true,
    this.maxMb = 64,
    this.sqliteRows = 5000,
    this.matchCase = false,
    this.regex = false,
    this.keys = true,
    this.values = true,
    this.whole = false,
    this.hexWidth = 16,
    this.endian = 'little',
    this.jsonIndent = 'auto',
    this.encoding = 'auto',
    this.registry = true,
    this.listAll = false,
    this.formatMap = '',
  });

  bool backup, fullBackup, confirm, keepTypes, checkChanged, decompress, hexFallback;
  int backupKeep, maxMb, sqliteRows, hexWidth;
  bool matchCase, regex, keys, values, whole, registry, listAll;
  String endian, jsonIndent, encoding, formatMap;

  /// From config.json keys `save_editor_*` (same names and defaults as the Python app).
  factory SedOptions.fromConfig(Map<String, dynamic> raw) {
    bool b(String k, bool d) => raw.containsKey('save_editor_$k') ? raw['save_editor_$k'] == true : d;
    String pick(String k, List<String> allowed, String d) {
      final v = '${raw['save_editor_$k'] ?? d}'.toLowerCase();
      return allowed.contains(v) ? v : d;
    }

    return SedOptions(
      backup: b('backup', true),
      backupKeep: _int(raw['save_editor_backup_keep'], 20, 0, 999),
      fullBackup: b('full_backup', false),
      confirm: b('confirm', true),
      keepTypes: b('keep_types', true),
      checkChanged: b('check_changed', true),
      decompress: b('decompress', true),
      hexFallback: b('hex_fallback', true),
      maxMb: _int(raw['save_editor_max_mb'], 64, 1, 4096),
      sqliteRows: _int(raw['save_editor_sqlite_rows'], 5000, 10, 1000000),
      matchCase: b('case', false),
      regex: b('regex', false),
      keys: b('keys', true),
      values: b('values', true),
      whole: b('whole', false),
      hexWidth: _int(raw['save_editor_hex_width'], 16, 4, 64),
      endian: pick('endian', kSedEndians, 'little'),
      jsonIndent: pick('json_indent', kSedIndents, 'auto'),
      encoding: pick('encoding', kSedEncodings, 'auto'),
      registry: b('registry', true),
      listAll: b('list_all', false),
      formatMap: SaveEditor.normalizeFormatMap(raw['save_editor_format_map']),
    );
  }

  Map<String, dynamic> toConfig() => {
        'save_editor_backup': backup,
        'save_editor_backup_keep': backupKeep,
        'save_editor_full_backup': fullBackup,
        'save_editor_confirm': confirm,
        'save_editor_keep_types': keepTypes,
        'save_editor_check_changed': checkChanged,
        'save_editor_decompress': decompress,
        'save_editor_hex_fallback': hexFallback,
        'save_editor_max_mb': maxMb,
        'save_editor_sqlite_rows': sqliteRows,
        'save_editor_case': matchCase,
        'save_editor_regex': regex,
        'save_editor_keys': keys,
        'save_editor_values': values,
        'save_editor_whole': whole,
        'save_editor_hex_width': hexWidth,
        'save_editor_endian': endian,
        'save_editor_json_indent': jsonIndent,
        'save_editor_encoding': encoding,
        'save_editor_registry': registry,
        'save_editor_list_all': listAll,
        'save_editor_format_map': formatMap,
      };

  SedOptions copy() => SedOptions.fromConfig(toConfig());
}

// ----------------------------------------------------------------------------- entries

class SedEntry {
  SedEntry(this.path, this.key, this.value, this.kind, this.ref, {this.editable = true});
  final String path;
  final String key;
  final Object? value;
  final String kind;
  final Object? ref;
  final bool editable;

  String text() => SaveEditor.valueText(value, kind);
}

class SedChange {
  SedChange(this.path, this.oldText, this.newText);
  final String path, oldText, newText;
}

final _intRe = RegExp(r'^[+-]?\d+$');
final _floatRe = RegExp(r'^[+-]?(\d+\.\d*|\.\d+|\d+)([eE][+-]?\d+)?$');
const _true = {'true', 'yes', 'on'};
const _false = {'false', 'no', 'off'};

String _hex(List<int> b) => b.map((x) => x.toRadixString(16).padLeft(2, '0')).join(' ');

String _pyFloat(double d) {
  if (d.isNaN) return 'nan';
  if (d.isInfinite) return d > 0 ? 'inf' : '-inf';
  if (d == d.truncateToDouble() && d.abs() < 1e16) return '${d.toInt()}.0';
  return d.toString();
}

class SaveEditor {
  // ---- options helpers
  static Map<String, String> parseFormatMap(Object? text) {
    final out = <String, String>{};
    for (final part in '${text ?? ''}'.split(RegExp(r'[;,\n]'))) {
      final i = part.indexOf('=');
      if (i < 0) continue;
      final ext = part.substring(0, i).trim().toLowerCase();
      final fmt = part.substring(i + 1).trim().toLowerCase();
      if (ext.isEmpty || !kSedFormats.contains(fmt) || fmt == 'registry') continue;
      out[ext.startsWith('.') ? ext : '.$ext'] = fmt;
    }
    return out;
  }

  static String normalizeFormatMap(Object? text) {
    final m = parseFormatMap(text);
    final keys = m.keys.toList()..sort();
    return keys.map((k) => '${k.substring(1)}=${m[k]}').join('; ');
  }

  // ---- values
  static String valueText(Object? value, String kind) {
    if (kind == 'null' || value == null) return 'null';
    if (kind == 'bool') return value == true ? 'true' : 'false';
    if (kind == 'bytes') return _hex(value as List<int>);
    if (kind == 'float' && value is double) return _pyFloat(value);
    return '$value';
  }

  static String kindOf(Object? v) {
    if (v == null) return 'null';
    if (v is bool) return 'bool';
    if (v is int) return 'int';
    if (v is double) return 'float';
    if (v is Uint8List || v is List<int>) return 'bytes';
    if (v is DateTime) return 'date';
    return 'str';
  }

  static String inferKind(String text) {
    final s = text.trim();
    if (_intRe.hasMatch(s)) return 'int';
    if (_floatRe.hasMatch(s)) return 'float';
    if (_true.contains(s.toLowerCase()) || _false.contains(s.toLowerCase())) return 'bool';
    return 'str';
  }

  static (Object?, String) parseValue(String s, String kind, {bool keepTypes = true}) {
    try {
      switch (kind) {
        case 'int':
          final t = s.trim().toLowerCase();
          if (t.startsWith('0x') || t.startsWith('-0x')) {
            final neg = t.startsWith('-');
            final v = int.parse(t.substring(neg ? 3 : 2), radix: 16);
            return (neg ? -v : v, 'int');
          }
          return (int.parse(s.trim()), 'int');
        case 'float':
          return (double.parse(s.trim().replaceAll(',', '.')), 'float');
        case 'bool':
          final low = s.trim().toLowerCase();
          if (_true.contains(low) || low == '1') return (true, 'bool');
          if (_false.contains(low) || low == '0') return (false, 'bool');
          throw const FormatException();
        case 'null':
          if (['', 'null', 'none'].contains(s.trim().toLowerCase())) return (null, 'null');
          throw const FormatException();
        case 'bytes':
          final h = s.replaceAll(RegExp(r'[\s:]'), '');
          if (h.length.isOdd || !RegExp(r'^[0-9a-fA-F]*$').hasMatch(h)) throw const FormatException();
          return (Uint8List.fromList([for (var i = 0; i < h.length; i += 2) int.parse(h.substring(i, i + 2), radix: 16)]), 'bytes');
        case 'date':
          return (DateTime.parse(s.trim()), 'date');
      }
      return (s, 'str');
    } on FormatException {
      if (keepTypes) throw SedTypeMismatch("'$s' is not $kind");
    }
    if (s.trim().toLowerCase() == 'null') return (null, 'null');
    final guess = inferKind(s);
    return guess != 'str' ? parseValue(s, guess) : (s, 'str');
  }

  static String _keyPart(Object key) {
    if (key is int) return '[$key]';
    final k = '$key';
    if (RegExp(r'^[A-Za-z_][A-Za-z0-9_\-]*$').hasMatch(k)) return '.$k';
    return '[${jsonEncode(k)}]';
  }

  static String joinPath(List<Object> parts) {
    final t = parts.map(_keyPart).join();
    return t.startsWith('.') ? t.substring(1) : t;
  }

  // ---- text helpers
  static (String, String) decodeText(List<int> data, [String encoding = 'auto']) {
    if (encoding != 'auto') return (_decodeWith(data, encoding), encoding);
    if (data.length >= 3 && data[0] == 0xEF && data[1] == 0xBB && data[2] == 0xBF) {
      return (utf8.decode(data.sublist(3)), 'utf-8-sig');
    }
    if (data.length >= 2 && ((data[0] == 0xFF && data[1] == 0xFE) || (data[0] == 0xFE && data[1] == 0xFF))) {
      return (_decodeWith(data, 'utf-16'), 'utf-16');
    }
    return (utf8.decode(data), 'utf-8');
  }

  static String _decodeWith(List<int> data, String enc) {
    switch (enc) {
      case 'utf-16':
        var le = true;
        var start = 0;
        if (data.length >= 2 && data[0] == 0xFE && data[1] == 0xFF) {
          le = false;
          start = 2;
        } else if (data.length >= 2 && data[0] == 0xFF && data[1] == 0xFE) {
          start = 2;
        }
        final units = <int>[];
        for (var i = start; i + 1 < data.length; i += 2) {
          units.add(le ? data[i] | (data[i + 1] << 8) : (data[i] << 8) | data[i + 1]);
        }
        return String.fromCharCodes(units);
      case 'latin-1':
      case 'cp1252':
        return latin1.decode(data);
      default:
        return utf8.decode(data);
    }
  }

  static List<int> encodeText(String text, String encoding) {
    switch (encoding) {
      case 'utf-8-sig':
        return [0xEF, 0xBB, 0xBF, ...utf8.encode(text)];
      case 'utf-16':
        final out = <int>[0xFF, 0xFE];
        for (final u in text.codeUnits) {
          out..add(u & 0xFF)..add(u >> 8);
        }
        return out;
      case 'latin-1':
      case 'cp1252':
        return latin1.encode(text);
      default:
        return utf8.encode(text);
    }
  }

  static bool looksTextual(List<int> data) {
    if (data.isEmpty) return true;
    final head = data.length > 65536 ? data.sublist(0, 65536) : data;
    final utf16 = head.length >= 2 && ((head[0] == 0xFF && head[1] == 0xFE) || (head[0] == 0xFE && head[1] == 0xFF));
    if (!utf16 && head.take(4096).contains(0)) return false;
    String text;
    try {
      text = decodeText(head).$1;
    } on FormatException {
      // a multi-byte char may be cut at the end of the head
      if (data.length > 65536) {
        try {
          text = utf8.decode(head, allowMalformed: false).toString();
        } on FormatException {
          final cut = head.lastIndexOf(10);
          if (cut <= 0) return false;
          try {
            text = utf8.decode(head.sublist(0, cut));
          } on FormatException {
            return false;
          }
        }
      } else {
        return false;
      }
    }
    final bad = text.runes.where((c) => c < 32 && c != 13 && c != 10 && c != 9 && c != 12).length;
    return bad <= (text.length ~/ 200 < 1 ? 1 : text.length ~/ 200);
  }

  // ---- gzip / zlib
  static (List<int>, String) unwrap(List<int> data) {
    if (data.length > 2 && data[0] == 0x1F && data[1] == 0x8B) {
      try {
        return (gzip.decode(data), 'gzip');
      } catch (_) {
        return (data, '');
      }
    }
    if (data.length > 2 && data[0] == 0x78 && const [0x01, 0x5E, 0x9C, 0xDA].contains(data[1])) {
      try {
        return (zlib.decode(data), 'zlib');
      } catch (_) {
        return (data, '');
      }
    }
    return (data, '');
  }

  static bool _startsWith(List<int> data, List<int> magic) {
    if (data.length < magic.length) return false;
    for (var i = 0; i < magic.length; i++) {
      if (data[i] != magic[i]) return false;
    }
    return true;
  }

  static String _ext(String path) {
    final name = path.split(RegExp(r'[\\/]')).last;
    final i = name.lastIndexOf('.');
    return i <= 0 ? '' : name.substring(i).toLowerCase();
  }

  // ---- format detection
  static String detectFormat(String? path, List<int> data, [SedOptions? options]) {
    options ??= SedOptions();
    final ext = path == null ? '' : _ext(path);
    final own = parseFormatMap(options.formatMap)[ext];
    if (own != null) return own;
    if (_startsWith(data, _sqliteMagic)) return 'sqlite';
    if (_startsWith(data, _bplistMagic)) return 'plist';
    final byExt = kSedExtensions[ext];
    if (!looksTextual(data)) return 'hex';
    String text;
    try {
      text = decodeText(data, options.encoding).$1;
    } catch (_) {
      return 'hex';
    }
    final s = text.replaceFirst(RegExp('^[\ufeff \t\r\n]+'), '');
    if (byExt == 'plist' || (s.startsWith('<?xml') && s.substring(0, s.length < 400 ? s.length : 400).contains('<plist')) ||
        s.startsWith('<plist')) {
      try {
        PlistXml.parse(text);
        return 'plist';
      } catch (_) {}
    }
    if (s.startsWith('{') || s.startsWith('[') || byExt == 'json') {
      try {
        jsonDecode(text);
        return 'json';
      } catch (_) {}
    }
    if (s.startsWith('<')) {
      try {
        XmlSplice.parse(text);
        return 'xml';
      } catch (_) {}
    }
    if (byExt == 'ini' || byExt == 'text') return byExt!;
    final lines = text.split(RegExp(r'\r?\n')).map((l) => l.trim()).where((l) => l.isNotEmpty).toList();
    if (lines.isNotEmpty) {
      final kv = lines
          .where((l) => _sectionRe.hasMatch(l) || (l.contains('=') && !_isComment(l)) || _isComment(l))
          .length;
      final need = (lines.length * 0.8).floor();
      if (kv >= (need < 1 ? 1 : need) && lines.any((l) => l.contains('='))) return 'ini';
    }
    return 'text';
  }

  static String guessFormat(String path, [SedOptions? options]) {
    options ??= SedOptions();
    final ext = _ext(path);
    final own = parseFormatMap(options.formatMap)[ext];
    if (own != null) return own;
    List<int> head;
    try {
      final f = File(path).openSync();
      try {
        head = f.readSync(4096);
      } finally {
        f.closeSync();
      }
    } catch (_) {
      return '';
    }
    if (_startsWith(head, _sqliteMagic)) return 'sqlite';
    if (_startsWith(head, _bplistMagic)) return 'plist';
    if (head.length > 1 && head[0] == 0x1F && head[1] == 0x8B) return 'gzip';
    if (head.length > 1 && head[0] == 0x78 && const [0x01, 0x5E, 0x9C, 0xDA].contains(head[1])) return 'zlib';
    if (kSedExtensions.containsKey(ext)) return kSedExtensions[ext]!;
    if (!looksTextual(head)) return 'hex';
    var i = 0;
    if (head.length >= 3 && head[0] == 0xEF && head[1] == 0xBB && head[2] == 0xBF) i = 3;
    while (i < head.length && const [32, 9, 13, 10].contains(head[i])) {
      i++;
    }
    if (i < head.length && (head[i] == 0x7B || head[i] == 0x5B)) return 'json';
    if (i < head.length && head[i] == 0x3C) return 'xml';
    return 'text';
  }

  static (int, int, String) fileStamp(String path) {
    try {
      final f = File(path);
      final st = f.statSync();
      return (st.size, st.modified.microsecondsSinceEpoch, sha256.convert(f.readAsBytesSync()).toString());
    } catch (_) {
      return (0, 0, '');
    }
  }

  /// Open a save file; [fmt] forces a format ('hex' for the raw view).
  static SedDocument openFile(String path, [SedOptions? options, String fmt = '']) {
    options ??= SedOptions();
    final file = File(path);
    final size = file.lengthSync();
    final readonly = size > options.maxMb * 1024 * 1024;
    final raw = file.readAsBytesSync();
    var data = raw as List<int>;
    var wrap = '';
    if (options.decompress && fmt != 'hex') {
      (data, wrap) = unwrap(raw);
    }
    if (fmt.isEmpty) fmt = detectFormat(path, data, options);
    if (fmt == 'sqlite' && wrap.isNotEmpty) fmt = 'hex';
    SedDocument doc;
    try {
      doc = switch (fmt) {
        'sqlite' => SqliteDoc(path, options)..load(),
        'json' => JsonDoc(path, options)..load(data),
        'plist' => _startsWith(data, _bplistMagic) ? (HexDoc(path, options)..load(data)) : (PlistDoc(path, options)..load(data)),
        'xml' => XmlDoc(path, options)..load(data),
        'ini' => IniDoc(path, options)..load(data),
        'text' => TextDoc(path, options)..load(data),
        _ => HexDoc(path, options)..load(data),
      };
    } catch (e) {
      if (e is SedError) rethrow;
      if (!options.hexFallback || fmt == 'hex') throw SedError('$e');
      doc = HexDoc(path, options)..load(data);
    }
    doc.wrap = doc.fmt == 'sqlite' ? '' : wrap;
    doc.readonly = readonly;
    doc.stamp = fileStamp(path);
    return doc;
  }

  static RegistryDoc openRegistry(String key, [SedOptions? options, RegBackend? backend]) {
    backend ??= Platform.isWindows ? RegExeBackend() : null;
    if (backend == null) throw SedError('registry only on Windows');
    return RegistryDoc(key, backend, options ?? SedOptions())..load();
  }

  // ---- files of a game
  static List<SedFile> listFiles({String? cloud, List<(String, String, String)> places = const [], SedOptions? options, int limit = 20000}) {
    options ??= SedOptions();
    final all = <(String, String, String)>[if (cloud != null) ('Steam Cloud', cloud, 'dir'), ...places];
    final out = <SedFile>[];
    final seen = <String>{};
    for (final (label, root, kind) in all) {
      final items = <(String, String)>[];
      if (kind == 'file' || FileSystemEntity.isFileSync(root)) {
        if (FileSystemEntity.isFileSync(root)) items.add((root, root.split(RegExp(r'[\\/]')).last));
      } else if (Directory(root).existsSync()) {
        for (final e in Directory(root).listSync(recursive: true, followLinks: false)) {
          if (e is File) {
            var rel = e.path.substring(root.length).replaceAll('\\', '/');
            while (rel.startsWith('/')) {
              rel = rel.substring(1);
            }
            items.add((e.path, rel));
          }
        }
      }
      items.sort((a, b) => a.$2.toLowerCase().compareTo(b.$2.toLowerCase()));
      for (final (p, rel) in items) {
        String key;
        try {
          key = File(p).resolveSymbolicLinksSync();
        } catch (_) {
          key = p;
        }
        if (!seen.add(key)) continue;
        final fmt = guessFormat(p, options);
        if (!options.listAll && fmt.isEmpty) continue;
        final st = File(p).statSync();
        out.add(SedFile(p, label, rel, st.size, st.modified, fmt));
        if (out.length >= limit) return out;
      }
    }
    return out;
  }

  // ---- search & replace
  static bool Function(String) _matcher(String query, SedOptions o) {
    if (o.regex) {
      final rx = RegExp(query, caseSensitive: o.matchCase);
      if (o.whole) {
        return (s) {
          final m = rx.firstMatch(s);
          return m != null && m.start == 0 && m.end == s.length;
        };
      }
      return rx.hasMatch;
    }
    if (o.whole) return o.matchCase ? (s) => s == query : (s) => s.toLowerCase() == query.toLowerCase();
    final q = o.matchCase ? query : query.toLowerCase();
    return o.matchCase ? (s) => s.contains(q) : (s) => s.toLowerCase().contains(q);
  }

  static List<(SedEntry, String)> search(Iterable<SedEntry> entries, String query, [SedOptions? o]) {
    o ??= SedOptions();
    if (query.isEmpty) return [];
    final bool Function(String) ok;
    try {
      ok = _matcher(query, o);
    } on FormatException catch (e) {
      throw SedError(e.message);
    }
    final out = <(SedEntry, String)>[];
    for (final e in entries) {
      if (o.keys && ok(e.path)) {
        out.add((e, 'key'));
      } else if (o.values && ok(e.text())) {
        out.add((e, 'value'));
      }
    }
    return out;
  }

  static String replaceText(String old, String query, String repl, SedOptions o) {
    if (o.whole) return repl;
    if (o.regex) {
      return old.replaceAllMapped(RegExp(query, caseSensitive: o.matchCase), (m) {
        return repl.replaceAllMapped(RegExp(r'\\(\d)'), (g) => m.group(int.parse(g[1]!)) ?? '');
      });
    }
    return old.replaceAll(RegExp(RegExp.escape(query), caseSensitive: o.matchCase), repl);
  }

  static (int, List<String>) replaceAll(SedDocument doc, String query, String repl, [SedOptions? o]) {
    o ??= doc.options;
    if (query.isEmpty) return (0, []);
    final only = o.copy()
      ..keys = false
      ..values = true;
    var changed = 0;
    final errors = <String>[];
    for (final (e, _) in search(doc.entries(), query, only)) {
      if (!e.editable) continue;
      final text = replaceText(e.text(), query, repl, o);
      if (text == e.text()) continue;
      try {
        doc.set(e, text);
        changed++;
      } on SedError catch (err) {
        errors.add('${e.path}: $err');
      }
    }
    return (changed, errors);
  }

  // ---- hex value search
  static List<(String, Uint8List)> encodeNeedle(String text, [String typ = 'auto', String endian = 'little']) {
    final s = text.trim();
    final e = endian == 'little' ? Endian.little : Endian.big;
    final out = <(String, Uint8List)>[];
    if (typ == 'hex') {
      final (v, _) = parseValue(s, 'bytes');
      return [('hex', v as Uint8List)];
    }
    final isInt = _intRe.hasMatch(s);
    if ((typ == 'auto' && !isInt) || typ == 'utf8') out.add(('utf8', Uint8List.fromList(utf8.encode(s))));
    if ((typ == 'auto' && !isInt) || typ == 'utf16') {
      final b = <int>[];
      for (final u in s.codeUnits) {
        if (endian == 'little') {
          b..add(u & 0xFF)..add(u >> 8);
        } else {
          b..add(u >> 8)..add(u & 0xFF);
        }
      }
      out.add(('utf16', Uint8List.fromList(b)));
    }
    if (isInt) {
      final n = BigInt.parse(s);
      for (final (label, size, lo, hi) in [
        ('int8', 1, BigInt.from(-128), BigInt.from(255)),
        ('int16', 2, BigInt.from(-32768), BigInt.from(65535)),
        ('int32', 4, BigInt.from(-2147483648), BigInt.from(4294967295)),
        ('int64', 8, -(BigInt.one << 63), (BigInt.one << 64) - BigInt.one),
      ]) {
        if ((typ == 'auto' || typ == label) && n >= lo && n <= hi) {
          final bd = ByteData(8);
          final v = n.toUnsigned(64).toInt();
          bd.setUint64(0, v, Endian.little);
          var bytes = bd.buffer.asUint8List(0, size).toList();
          if (e == Endian.big) bytes = bytes.reversed.toList();
          out.add((label, Uint8List.fromList(bytes)));
        }
      }
    }
    final fs = s.replaceAll(',', '.');
    if (_floatRe.hasMatch(fs)) {
      final f = double.parse(fs);
      if (typ == 'auto' || typ == 'float') {
        final bd = ByteData(4)..setFloat32(0, f, e);
        out.add(('float', bd.buffer.asUint8List()));
      }
      if (typ == 'auto' || typ == 'double') {
        final bd = ByteData(8)..setFloat64(0, f, e);
        out.add(('double', bd.buffer.asUint8List()));
      }
    }
    if (typ != 'auto' && out.isEmpty) throw SedError("'$s' is not $typ");
    return out;
  }

  static List<int> findBytes(List<int> data, List<int> needle, [int limit = 10000]) {
    final out = <int>[];
    if (needle.isEmpty) return out;
    outer:
    for (var i = 0; i + needle.length <= data.length && out.length < limit; i++) {
      for (var j = 0; j < needle.length; j++) {
        if (data[i + j] != needle[j]) continue outer;
      }
      out.add(i);
    }
    return out;
  }

  static List<(int, String, Uint8List)> hexSearch(HexDoc doc, String text, [String typ = 'auto']) {
    final hits = <(int, String, Uint8List)>[];
    for (final (label, needle) in encodeNeedle(text, typ, doc.options.endian)) {
      for (final off in findBytes(doc.data, needle)) {
        hits.add((off, label, needle));
      }
    }
    hits.sort((a, b) => a.$1 != b.$1 ? a.$1.compareTo(b.$1) : a.$2.compareTo(b.$2));
    return hits;
  }

  static Uint8List hexReplace(HexDoc doc, int offset, String label, String newText) {
    final enc = {for (final (l, b) in encodeNeedle(newText, label, doc.options.endian)) l: b};
    final raw = enc[label];
    if (raw == null) throw SedError(label);
    const lens = {'int8': 1, 'int16': 2, 'int32': 4, 'int64': 8, 'float': 4, 'double': 8};
    if (lens.containsKey(label) && raw.length != lens[label]) throw SedError('length');
    doc.patch(offset, raw);
    return raw;
  }

  static List<(int, int, int)> compareSnapshots(List<int> before, List<int> after, [int limit = 5000]) {
    final out = <(int, int, int)>[];
    final n = before.length < after.length ? before.length : after.length;
    for (var i = 0; i < n && out.length < limit; i++) {
      if (before[i] != after[i]) out.add((i, before[i], after[i]));
    }
    return out;
  }

  // ---- backups
  static String _stamp(DateTime t) {
    String two(int v) => v.toString().padLeft(2, '0');
    return '${t.year}${two(t.month)}${two(t.day)}-${two(t.hour)}${two(t.minute)}${two(t.second)}';
  }

  static String _safeName(String name) {
    final s = name.replaceAll(RegExp(r'[^A-Za-z0-9._-]+'), '_');
    return s.isEmpty ? 'file' : (s.length > 80 ? s.substring(0, 80) : s);
  }

  static final String _sep = Platform.pathSeparator;

  static void atomicWriteBytes(String path, List<int> data) {
    final f = File(path);
    final tmp = File('${f.parent.path}$_sep.${f.uri.pathSegments.last}.$pid.edit.tmp');
    try {
      tmp.writeAsBytesSync(data, flush: true);
      tmp.renameSync(path);
    } finally {
      if (tmp.existsSync()) {
        try {
          tmp.deleteSync();
        } catch (_) {}
      }
    }
  }

  static String backupFile(String path, String root, {int appid = 0, int keep = 20, DateTime? now}) {
    now ??= DateTime.now();
    final folder = Directory('$root$_sep${appid > 0 ? appid : 'files'}')..createSync(recursive: true);
    final base = _safeName(path.split(RegExp(r'[\\/]')).last);
    var target = '${folder.path}$_sep${_stamp(now)}-$base';
    var n = 1;
    while (File(target).existsSync() || File('$target$_side').existsSync()) {
      n++;
      target = '${folder.path}$_sep${_stamp(now)}-$n-$base';
    }
    File(path).copySync(target);
    final extra = <String>[];
    for (final suffix in ['-wal', '-shm']) {
      if (File('$path$suffix').existsSync()) {
        File('$path$suffix').copySync('$target$suffix');
        extra.add(suffix);
      }
    }
    final meta = <String, dynamic>{
      'appid': appid,
      'created': now.millisecondsSinceEpoch / 1000.0,
      'kind': 'file',
      'original': File(path).absolute.path,
      'size': File(target).lengthSync(),
      'tool': 'Steam Idle Automation save editor',
      if (extra.isNotEmpty) 'sidecars': extra,
    };
    File('$target$_side').writeAsStringSync(const JsonEncoder.withIndent(' ').convert(meta));
    if (keep > 0) prune(root, appid, keep);
    return target;
  }

  static String backupRegistry(String key, List<RegValue> values, String root, {int appid = 0, int keep = 20, DateTime? now}) {
    now ??= DateTime.now();
    final folder = Directory('$root$_sep${appid > 0 ? appid : 'files'}')..createSync(recursive: true);
    var target = '${folder.path}$_sep${_stamp(now)}-registry.reg';
    var n = 1;
    while (File(target).existsSync()) {
      n++;
      target = '${folder.path}$_sep${_stamp(now)}-$n-registry.reg';
    }
    File(target).writeAsBytesSync(encodeText(exportReg(key, values), 'utf-16'));
    File('$target$_side').writeAsStringSync(const JsonEncoder.withIndent(' ').convert({
      'appid': appid,
      'created': now.millisecondsSinceEpoch / 1000.0,
      'kind': 'registry',
      'original': key,
      'tool': 'Steam Idle Automation save editor',
    }));
    if (keep > 0) prune(root, appid, keep);
    return target;
  }

  static List<SedBackup> listBackups(String root, [int appid = 0]) {
    final folder = Directory('$root$_sep${appid > 0 ? appid : 'files'}');
    final out = <SedBackup>[];
    if (!folder.existsSync()) return out;
    for (final e in folder.listSync()) {
      if (e is! File || !e.path.endsWith(_side)) continue;
      final target = e.path.substring(0, e.path.length - _side.length);
      if (!File(target).existsSync()) continue;
      try {
        final meta = jsonDecode(e.readAsStringSync()) as Map<String, dynamic>;
        out.add(SedBackup(target, '${meta['original'] ?? ''}', ((meta['created'] ?? 0) as num).toDouble(),
            '${meta['kind'] ?? 'file'}', ((meta['size'] ?? 0) as num).toInt()));
      } catch (_) {}
    }
    out.sort((a, b) => a.created != b.created ? b.created.compareTo(a.created) : b.path.compareTo(a.path));
    return out;
  }

  static List<String> prune(String root, int appid, int keep) {
    final gone = <String>[];
    for (final b in listBackups(root, appid).skip(keep)) {
      for (final p in [b.path, '${b.path}$_side', '${b.path}-wal', '${b.path}-shm']) {
        try {
          final f = File(p);
          if (f.existsSync()) {
            f.deleteSync();
            if (p == b.path) gone.add(p);
          }
        } catch (_) {}
      }
    }
    return gone;
  }

  static Future<String> restoreBackup(SedBackup item, {String? target}) async {
    if (item.kind == 'registry') {
      final r = await Process.run('reg', ['import', item.path]);
      if (r.exitCode != 0) throw SedError('reg import failed');
      return item.path;
    }
    final dest = target ?? item.original;
    if (dest.isEmpty) throw SedError('no original path');
    File(dest).parent.createSync(recursive: true);
    atomicWriteBytes(dest, File(item.path).readAsBytesSync());
    for (final suffix in ['-wal', '-shm']) {
      final side = File('${item.path}$suffix');
      final live = File('$dest$suffix');
      if (side.existsSync()) {
        side.copySync(live.path);
      } else if (live.existsSync()) {
        try {
          live.deleteSync();
        } catch (_) {}
      }
    }
    return dest;
  }

  static Future<String?> restoreLast(String root, String original, [int appid = 0]) async {
    final want = File(original).absolute.path;
    for (final b in listBackups(root, appid)) {
      if (b.kind == 'file' && b.original == want) return restoreBackup(b);
    }
    return null;
  }

  static String describeChanges(SedDocument doc, [int limit = 200]) {
    final lines = [for (final c in doc.changes.take(limit)) '${c.path}: ${c.oldText}  →  ${c.newText}'];
    if (doc.changes.length > limit) lines.add('… +${doc.changes.length - limit}');
    return lines.join('\n');
  }

  static String? b64View(String value) {
    final s = value.trim();
    if (s.length < 8 || s.length % 4 != 0 || !RegExp(r'^[A-Za-z0-9+/=]+$').hasMatch(s)) return null;
    try {
      final raw = base64.decode(s);
      final text = utf8.decode(raw);
      return looksTextual(raw) ? text : null;
    } catch (_) {
      return null;
    }
  }

  // ---- registry export (.reg)
  static String exportReg(String key, List<RegValue> values) {
    final lines = ['Windows Registry Editor Version 5.00', ''];
    final byKey = <String, List<RegValue>>{};
    for (final v in values) {
      byKey.putIfAbsent(v.key, () => []).add(v);
    }
    final keys = byKey.keys.toList()..sort();
    for (final k in keys.isEmpty ? [key] : keys) {
      lines.add('[$k]');
      for (final v in byKey[k] ?? const <RegValue>[]) {
        final name = v.name.isEmpty ? '@' : jsonEncode(v.name);
        if (v.type == RegValue.dword) {
          lines.add('$name=dword:${((v.data as int) & 0xFFFFFFFF).toRadixString(16).padLeft(8, '0')}');
        } else if (v.type == RegValue.sz) {
          lines.add('$name=${jsonEncode('${v.data}')}');
        } else {
          List<int> raw;
          if (v.type == RegValue.qword) {
            final bd = ByteData(8)..setUint64(0, v.data as int, Endian.little);
            raw = bd.buffer.asUint8List();
          } else if (v.type == RegValue.expandSz) {
            raw = [for (final u in '${v.data}\u0000'.codeUnits) ...[u & 0xFF, u >> 8]];
          } else if (v.type == RegValue.multiSz) {
            raw = [for (final u in '${(v.data as List).join('\u0000')}\u0000\u0000'.codeUnits) ...[u & 0xFF, u >> 8]];
          } else {
            raw = (v.data as List<int>?) ?? const [];
          }
          final tag = v.type == RegValue.binary ? 'hex' : 'hex(${v.type.toRadixString(16)})';
          lines.add('$name=$tag:${raw.map((b) => b.toRadixString(16).padLeft(2, '0')).join(',')}');
        }
      }
      lines.add('');
    }
    return lines.join('\r\n');
  }
}

class SedFile {
  SedFile(this.path, this.root, this.rel, this.size, this.modified, this.fmt);
  final String path, root, rel, fmt;
  final int size;
  final DateTime modified;
}

class SedBackup {
  SedBackup(this.path, this.original, this.created, this.kind, this.size);
  final String path, original, kind;
  final double created;
  final int size;
}

// ----------------------------------------------------------------------------- documents

abstract class SedDocument {
  SedDocument(this.path, this.options);
  final String? path;
  final SedOptions options;
  final changes = <SedChange>[];
  String wrap = '';
  bool readonly = false;
  (int, int, String) stamp = (0, 0, '');
  String label = '';
  String get fmt;

  List<SedEntry> entries();
  bool get dirty => changes.isNotEmpty;

  SedEntry set(SedEntry entry, String text, [String? kind]) {
    if (readonly) throw SedError('read-only');
    if (!entry.editable) throw SedError('not editable');
    final want = kind ?? entry.kind;
    if (kind != null && kind != entry.kind && options.keepTypes) throw SedTypeMismatch('${entry.kind} -> $kind');
    final (value, newKind) = SaveEditor.parseValue(text, want, keepTypes: options.keepTypes);
    final old = entry.text();
    setValue(entry, value, newKind);
    final ne = SedEntry(entry.path, entry.key, value, newKind, entry.ref);
    if (old != ne.text() || entry.kind != newKind) changes.add(SedChange(entry.path, old, ne.text()));
    return ne;
  }

  void setValue(SedEntry entry, Object? value, String kind);
  List<int> dumps();

  /// Write the changes back; returns the backup made first (or null).
  String? save({String? backupRoot, int appid = 0, DateTime? now}) {
    if (readonly) throw SedError('read-only');
    final p = path;
    if (p == null) throw SedError('no file');
    if (options.checkChanged && stamp != (0, 0, '') && SaveEditor.fileStamp(p) != stamp) throw SedChangedOnDisk(p);
    String? made;
    if (options.backup && backupRoot != null) {
      made = SaveEditor.backupFile(p, backupRoot, appid: appid, keep: options.backupKeep, now: now);
    }
    write();
    stamp = SaveEditor.fileStamp(p);
    changes.clear();
    afterSave();
    return made;
  }

  void afterSave() {}

  void write() {
    var data = dumps();
    if (wrap == 'gzip') {
      data = GZipCodec(level: 6).encode(data);
    } else if (wrap == 'zlib') {
      data = ZLibCodec().encode(data);
    }
    SaveEditor.atomicWriteBytes(path!, data);
  }
}

// -- JSON: spans of every scalar, edits spliced into the original text

Map<String, (int, int)> jsonSpans(String text) {
  final spans = <String, (int, int)>{};
  final n = text.length;
  int ws(int i) {
    while (i < n && ' \t\r\n\ufeff'.contains(text[i])) {
      i++;
    }
    return i;
  }

  int stringEnd(int i) {
    i++;
    while (i < n) {
      final c = text[i];
      if (c == '\\') {
        i += 2;
        continue;
      }
      if (c == '"') return i + 1;
      i++;
    }
    throw const FormatException('unterminated string');
  }

  final lit = RegExp(r'-?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?|true|false|null');
  int value(int i, List<Object> path) {
    i = ws(i);
    final c = text[i];
    if (c == '{') {
      i = ws(i + 1);
      if (text[i] == '}') return i + 1;
      while (true) {
        i = ws(i);
        final end = stringEnd(i);
        final key = jsonDecode(text.substring(i, end)) as String;
        i = ws(end);
        i = value(i + 1, [...path, key]);
        i = ws(i);
        if (text[i] == ',') {
          i++;
          continue;
        }
        return i + 1;
      }
    }
    if (c == '[') {
      i = ws(i + 1);
      if (text[i] == ']') return i + 1;
      var k = 0;
      while (true) {
        i = value(i, [...path, k]);
        k++;
        i = ws(i);
        if (text[i] == ',') {
          i++;
          continue;
        }
        return i + 1;
      }
    }
    int end;
    if (c == '"') {
      end = stringEnd(i);
    } else {
      final m = lit.matchAsPrefix(text, i);
      if (m == null) throw FormatException('bad JSON at $i');
      end = m.end;
    }
    spans[_pkey(path)] = (i, end);
    return end;
  }

  value(0, []);
  return spans;
}

String _pkey(List<Object> path) => jsonEncode(path);

abstract class _TreeDoc extends SedDocument {
  _TreeDoc(super.path, super.options);
  Object? root;

  @override
  List<SedEntry> entries() {
    final out = <SedEntry>[];
    void flat(Object? node, List<Object> prefix) {
      if (node is Map) {
        if (node.isEmpty) {
          out.add(SedEntry(prefix.isEmpty ? '{}' : SaveEditor.joinPath(prefix), prefix.isEmpty ? '' : '${prefix.last}', '{}', 'str',
              prefix, editable: false));
        }
        node.forEach((k, v) => flat(v, [...prefix, '$k']));
      } else if (node is List && node is! Uint8List) {
        if (node.isEmpty) {
          out.add(SedEntry(prefix.isEmpty ? '[]' : SaveEditor.joinPath(prefix), prefix.isEmpty ? '' : '${prefix.last}', '[]', 'str',
              prefix, editable: false));
        }
        for (var i = 0; i < node.length; i++) {
          flat(node[i], [...prefix, i]);
        }
      } else {
        out.add(SedEntry(SaveEditor.joinPath(prefix), prefix.isEmpty ? '' : '${prefix.last}', node, SaveEditor.kindOf(node), prefix));
      }
    }

    flat(root, []);
    return out;
  }

  void treeSet(List<Object> ref, Object? value) {
    if (ref.isEmpty) {
      root = value;
      return;
    }
    Object? node = root;
    for (final k in ref.sublist(0, ref.length - 1)) {
      node = node is Map ? node[k] : (node as List)[k as int];
    }
    if (node is Map) {
      node[ref.last] = value;
    } else {
      (node as List)[ref.last as int] = value;
    }
  }

  @override
  void setValue(SedEntry entry, Object? value, String kind) => treeSet((entry.ref as List).cast<Object>(), value);
}

class JsonDoc extends _TreeDoc {
  JsonDoc(super.path, super.options);
  @override
  String get fmt => 'json';
  late String text;
  late String encoding;
  late Map<String, (int, int)> spans;
  final edits = <String, Object?>{};
  bool trailingNl = false, crlf = false, ensureAscii = false, compact = false;
  Object? indent; // null | int | '\t'

  void load(List<int> data) {
    final (t, enc) = SaveEditor.decodeText(data, options.encoding);
    text = t;
    encoding = enc;
    root = jsonDecode(t);
    spans = jsonSpans(t);
    edits.clear();
    final stripped = t.replaceFirst(RegExp('^\ufeff'), '');
    trailingNl = t.endsWith('\n');
    crlf = t.contains('\r\n');
    ensureAscii = RegExp(r'\\u[0-9a-fA-F]{4}').hasMatch(t) && !t.runes.any((c) => c > 127);
    final m = RegExp(r'[\[{]\r?\n([ \t]+)\S').firstMatch(stripped);
    indent = m == null ? null : (m.group(1)!.startsWith('\t') ? '\t' : m.group(1)!.length);
    compact = indent == null && !RegExp(r'":\s').hasMatch(stripped);
  }

  @override
  void setValue(SedEntry entry, Object? value, String kind) {
    super.setValue(entry, value, kind);
    edits[_pkey((entry.ref as List).cast<Object>())] = value;
  }

  String _lit(Object? v) {
    var s = jsonEncode(v is double ? v : v);
    if (v is double) s = _pyFloat(v);
    if (ensureAscii) {
      s = s.replaceAllMapped(RegExp(r'[^\x00-\x7f]'), (m) => '\\u${m[0]!.codeUnitAt(0).toRadixString(16).padLeft(4, '0')}');
    }
    return s;
  }

  @override
  List<int> dumps() {
    final choice = options.jsonIndent;
    Object? ind;
    var cmp = false;
    if (choice == 'auto') {
      if (edits.keys.every(spans.containsKey)) {
        var out = text;
        final keys = edits.keys.toList()..sort((a, b) => spans[b]!.$1.compareTo(spans[a]!.$1));
        for (final k in keys) {
          final (a, b) = spans[k]!;
          out = out.substring(0, a) + _lit(edits[k]) + out.substring(b);
        }
        return SaveEditor.encodeText(out, encoding);
      }
      ind = indent;
      cmp = compact;
    } else {
      ind = choice == '0' ? null : (choice == 'tab' ? '\t' : int.parse(choice));
      cmp = choice == '0';
    }
    var out = _encodeJson(root, ind, cmp ? ':' : ': ', cmp ? ',' : (ind != null ? ',' : ', '), '');
    if (crlf) out = out.replaceAll('\n', '\r\n');
    if (trailingNl) out += crlf ? '\r\n' : '\n';
    return SaveEditor.encodeText(out, encoding);
  }

  String _encodeJson(Object? v, Object? ind, String colon, String comma, String cur) {
    if (v is Map) {
      if (v.isEmpty) return '{}';
      if (ind == null) {
        return '{${v.entries.map((e) => '${_lit('${e.key}')}$colon${_encodeJson(e.value, ind, colon, comma, cur)}').join(comma)}}';
      }
      final next = cur + (ind is int ? ' ' * ind : '$ind');
      return '{\n${v.entries.map((e) => '$next${_lit('${e.key}')}$colon${_encodeJson(e.value, ind, colon, comma, next)}').join('$comma\n')}\n$cur}';
    }
    if (v is List) {
      if (v.isEmpty) return '[]';
      if (ind == null) return '[${v.map((e) => _encodeJson(e, ind, colon, comma, cur)).join(comma)}]';
      final next = cur + (ind is int ? ' ' * ind : '$ind');
      return '[\n${v.map((e) => '$next${_encodeJson(e, ind, colon, comma, next)}').join('$comma\n')}\n$cur]';
    }
    return _lit(v);
  }

  @override
  void afterSave() {
    final raw = File(path!).readAsBytesSync();
    load(wrap.isNotEmpty ? SaveEditor.unwrap(raw).$1 : raw);
  }
}

// -- INI

final _sectionRe = RegExp(r'^\s*\[([^\]]*)\]\s*$');
bool _isComment(String s) => s.startsWith(';') || s.startsWith('#') || s.startsWith('//');

String _storedText(Object? value, String kind, [String oldRaw = '']) {
  if (kind == 'bool') {
    final old = oldRaw.trim();
    const pairs = {'true': 'false', 'yes': 'no', 'on': 'off'};
    for (final MapEntry(key: t, value: f) in pairs.entries) {
      if (old.toLowerCase() == t || old.toLowerCase() == f) {
        final word = value == true ? t : f;
        if (old == old.toUpperCase()) return word.toUpperCase();
        if (old.isNotEmpty && old[0] == old[0].toUpperCase()) return word[0].toUpperCase() + word.substring(1);
        return word;
      }
    }
    return value == true ? 'true' : 'false';
  }
  if (kind == 'null') return '';
  if (kind == 'float' && value is double) return _pyFloat(value);
  return '$value';
}

Object? _shown(String text, String kind) {
  final s = text.trim();
  switch (kind) {
    case 'int':
      return int.parse(s);
    case 'float':
      return double.parse(s);
    case 'bool':
      return _true.contains(s.toLowerCase());
  }
  return text;
}

class IniDoc extends SedDocument {
  IniDoc(super.path, super.options);
  @override
  String get fmt => 'ini';
  late String encoding, nl;
  late List<String> lines;

  void load(List<int> data) {
    final (t, enc) = SaveEditor.decodeText(data, options.encoding);
    encoding = enc;
    nl = t.contains('\r\n') ? '\r\n' : '\n';
    lines = t.split(nl);
  }

  Iterable<(int, String, String, String, String, String)> _parse() sync* {
    var section = '';
    for (var i = 0; i < lines.length; i++) {
      final line = lines[i];
      final m = _sectionRe.firstMatch(line);
      if (m != null) {
        section = m.group(1)!.trim();
        continue;
      }
      final s = line.trim();
      if (s.isEmpty || _isComment(s)) continue;
      final pos = [line.indexOf('='), line.indexOf(':')].where((p) => p > 0).toList();
      if (pos.isEmpty) continue;
      final cut = pos.reduce((a, b) => a < b ? a : b);
      final key = line.substring(0, cut).trim();
      if (key.isEmpty) continue;
      final rest = line.substring(cut + 1);
      var value = rest.trim();
      final lead = rest.substring(0, rest.length - rest.trimLeft().length);
      final trail = rest.substring(rest.trimRight().length);
      var quote = '';
      if (value.length >= 2 && value[0] == value[value.length - 1] && (value[0] == '"' || value[0] == "'")) {
        quote = value[0];
        value = value.substring(1, value.length - 1);
      }
      yield (i, section, key, line.substring(0, cut + 1) + lead + quote, value, quote + trail);
    }
  }

  @override
  List<SedEntry> entries() => [
        for (final (i, section, key, _, value, _) in _parse())
          SedEntry(section.isNotEmpty ? '[$section] $key' : key, key, _shown(value, SaveEditor.inferKind(value)),
              SaveEditor.inferKind(value), (i, value)),
      ];

  @override
  void setValue(SedEntry entry, Object? value, String kind) {
    final (lineNo, oldRaw) = entry.ref as (int, String);
    for (final (i, _, _, before, _, after) in _parse()) {
      if (i == lineNo) {
        lines[i] = before + _storedText(value, kind, oldRaw) + after;
        return;
      }
    }
    throw SedError('line vanished');
  }

  @override
  List<int> dumps() => SaveEditor.encodeText(lines.join(nl), encoding);
}

// -- XML: tiny scanner recording spans of texts and attribute values (edits spliced in place)

class XmlNode {
  XmlNode(this.tag, this.parent);
  final String tag;
  final XmlNode? parent;
  final attrs = <String, (String, int, int)>{}; // name -> (raw value, start, end) inside quotes
  final children = <XmlNode>[];
  (int, int)? text; // first text run (start, end) when the element has text
  bool hasElements = false;
}

class XmlSplice {
  static XmlNode parse(String text) {
    final n = text.length;
    var i = 0;
    XmlNode? root;
    XmlNode? cur;
    final attrRe = RegExp(r'''([^\s=/>]+)\s*=\s*("([^"]*)"|'([^']*)')''');
    while (i < n) {
      final lt = text.indexOf('<', i);
      if (lt < 0) {
        break;
      }
      if (cur != null && lt > i && cur.text == null && text.substring(i, lt).trim().isNotEmpty) {
        cur.text = (i, lt);
      } else if (cur != null && lt > i && cur.text == null && cur.children.isEmpty && text.substring(lt).startsWith('</')) {
        cur.text = (i, lt);
      }
      if (text.startsWith('<!--', lt)) {
        final e = text.indexOf('-->', lt);
        if (e < 0) throw const FormatException('comment');
        i = e + 3;
        continue;
      }
      if (text.startsWith('<![CDATA[', lt)) {
        final e = text.indexOf(']]>', lt);
        if (e < 0) throw const FormatException('cdata');
        i = e + 3;
        continue;
      }
      if (text.startsWith('<?', lt)) {
        final e = text.indexOf('?>', lt);
        if (e < 0) throw const FormatException('pi');
        i = e + 2;
        continue;
      }
      if (text.startsWith('<!', lt)) {
        final e = text.indexOf('>', lt);
        if (e < 0) throw const FormatException('doctype');
        i = e + 1;
        continue;
      }
      final gt = _tagEnd(text, lt);
      if (gt < 0) throw const FormatException('tag');
      final inner = text.substring(lt + 1, gt);
      if (inner.startsWith('/')) {
        final name = inner.substring(1).trim();
        if (cur == null || cur.tag != name) throw FormatException('mismatched </$name>');
        if (cur.text == null && !cur.hasElements && text.substring(i, lt).isEmpty) cur.text = (lt, lt);
        cur = cur.parent;
        i = gt + 1;
        if (cur == null) break;
        continue;
      }
      final selfClose = inner.endsWith('/');
      final body = selfClose ? inner.substring(0, inner.length - 1) : inner;
      final nameEnd = body.indexOf(RegExp(r'\s'));
      final name = nameEnd < 0 ? body : body.substring(0, nameEnd);
      if (name.isEmpty) throw const FormatException('empty tag');
      final node = XmlNode(name, cur);
      for (final m in attrRe.allMatches(body)) {
        final q = m.group(2)!;
        final valStart = lt + 1 + m.start + m.group(0)!.indexOf(q) + 1;
        node.attrs[m.group(1)!] = (q.substring(1, q.length - 1), valStart, valStart + q.length - 2);
      }
      if (cur == null) {
        if (root != null) throw const FormatException('two roots');
        root = node;
      } else {
        cur.children.add(node);
        cur.hasElements = true;
      }
      i = gt + 1;
      if (!selfClose) cur = node;
      if (selfClose && cur == null) break;
    }
    if (root == null || cur != null) throw const FormatException('unclosed');
    if (text.substring(i).trim().isNotEmpty && !text.substring(i).trim().startsWith('<!--')) {
      throw const FormatException('junk after root');
    }
    return root;
  }

  static int _tagEnd(String text, int lt) {
    var q = '';
    for (var j = lt + 1; j < text.length; j++) {
      final c = text[j];
      if (q.isNotEmpty) {
        if (c == q) q = '';
      } else if (c == '"' || c == "'") {
        q = c;
      } else if (c == '>') {
        return j;
      }
    }
    return -1;
  }

  static String unescape(String s) => s
      .replaceAll('&lt;', '<')
      .replaceAll('&gt;', '>')
      .replaceAll('&quot;', '"')
      .replaceAll('&apos;', "'")
      .replaceAllMapped(RegExp(r'&#(x?)([0-9a-fA-F]+);'),
          (m) => String.fromCharCode(int.parse(m[2]!, radix: m[1]!.isEmpty ? 10 : 16)))
      .replaceAll('&amp;', '&');

  static String escape(String s, {bool attr = false}) {
    var r = s.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;');
    if (attr) r = r.replaceAll('"', '&quot;');
    return r;
  }
}

class XmlDoc extends SedDocument {
  XmlDoc(super.path, super.options);
  @override
  String get fmt => 'xml';
  late String text;
  late List<int> head; // BOM
  late XmlNode root;
  final edits = <(int, int), String>{};

  void load(List<int> data) {
    head = data.length >= 3 && data[0] == 0xEF && data[1] == 0xBB && data[2] == 0xBF ? [0xEF, 0xBB, 0xBF] : [];
    text = utf8.decode(data.sublist(head.length), allowMalformed: true);
    root = XmlSplice.parse(text);
    edits.clear();
  }

  String _label(XmlNode el, int idx, int count) {
    final name = el.attrs['name']?.$1 ?? el.attrs['key']?.$1 ?? el.attrs['id']?.$1;
    if (name != null) return '${el.tag}[$name]';
    return count > 1 ? '${el.tag}[$idx]' : el.tag;
  }

  @override
  List<SedEntry> entries() {
    final out = <SedEntry>[];
    void rec(XmlNode el, String path) {
      for (final MapEntry(key: name, value: (raw, a, b)) in el.attrs.entries) {
        final val = XmlSplice.unescape(edits[(a, b)] ?? raw);
        if (['name', 'key', 'id'].contains(name) && path.endsWith('[$val]')) continue;
        final kind = SaveEditor.inferKind(val);
        out.add(SedEntry('$path@$name', name, _shown(val, kind), kind, (a, b, true, raw)));
      }
      if (el.text != null && !el.hasElements) {
        final (a, b) = el.text!;
        final raw = edits[(a, b)] ?? text.substring(a, b);
        final val = XmlSplice.unescape(raw);
        final kind = SaveEditor.inferKind(val);
        final key = el.attrs['name']?.$1 ?? el.attrs['key']?.$1 ?? el.tag;
        out.add(SedEntry(path, key, _shown(kind == 'str' ? val : val.trim(), kind), kind, (a, b, false, val)));
      } else if (el.text != null && text.substring(el.text!.$1, el.text!.$2).trim().isNotEmpty) {
        final (a, b) = el.text!;
        final val = XmlSplice.unescape(edits[(a, b)] ?? text.substring(a, b));
        final kind = SaveEditor.inferKind(val);
        out.add(SedEntry(path, el.tag, _shown(val.trim(), kind), kind, (a, b, false, val)));
      }
      final counts = <String, int>{};
      for (final c in el.children) {
        counts[c.tag] = (counts[c.tag] ?? 0) + 1;
      }
      final seen = <String, int>{};
      for (final c in el.children) {
        final n = (seen[c.tag] ?? 0) + 1;
        seen[c.tag] = n;
        rec(c, '$path/${_label(c, n, counts[c.tag]!)}');
      }
    }

    rec(root, root.tag);
    return out;
  }

  @override
  void setValue(SedEntry entry, Object? value, String kind) {
    final (a, b, isAttr, raw) = entry.ref as (int, int, bool, String);
    final t = _storedText(value, kind, raw);
    if (isAttr) {
      edits[(a, b)] = XmlSplice.escape(t, attr: true);
    } else {
      final lead = raw.substring(0, raw.length - raw.trimLeft().length);
      final trail = raw.substring(raw.trimRight().length);
      edits[(a, b)] = lead + XmlSplice.escape(t) + trail;
    }
  }

  @override
  List<int> dumps() {
    var out = text;
    final keys = edits.keys.toList()..sort((x, y) => y.$1.compareTo(x.$1));
    for (final k in keys) {
      out = out.substring(0, k.$1) + edits[k]! + out.substring(k.$2);
    }
    return [...head, ...utf8.encode(out)];
  }

  @override
  void afterSave() => load(File(path!).readAsBytesSync());
}

// -- plist (XML) on top of the XML scanner

class PlistXml {
  /// Parse an XML plist -> entries with spans (path -> (kind, raw text, start, end)).
  static List<(List<Object>, String, String, int, int)> parse(String text) {
    final root = XmlSplice.parse(text);
    if (root.tag != 'plist' || root.children.isEmpty) throw const FormatException('no plist');
    final out = <(List<Object>, String, String, int, int)>[];
    void rec(XmlNode n, List<Object> path) {
      switch (n.tag) {
        case 'dict':
          for (var i = 0; i + 1 < n.children.length; i += 2) {
            final k = n.children[i];
            final key = k.text == null ? '' : XmlSplice.unescape(text.substring(k.text!.$1, k.text!.$2));
            rec(n.children[i + 1], [...path, key]);
          }
        case 'array':
          for (var i = 0; i < n.children.length; i++) {
            rec(n.children[i], [...path, i]);
          }
        case 'true':
        case 'false':
          out.add((path, 'bool', n.tag, -1, -1));
        default:
          final (a, b) = n.text ?? (0, 0);
          final kind = {'integer': 'int', 'real': 'float', 'data': 'bytes', 'date': 'date'}[n.tag] ?? 'str';
          out.add((path, kind, n.text == null ? '' : text.substring(a, b), a, b));
      }
    }

    rec(root.children.first, []);
    return out;
  }
}

class PlistDoc extends SedDocument {
  PlistDoc(super.path, super.options);
  @override
  String get fmt => 'plist';
  late String text;
  late List<(List<Object>, String, String, int, int)> items;
  final edits = <int, (Object?, String)>{};

  void load(List<int> data) {
    text = utf8.decode(data);
    items = PlistXml.parse(text);
    // spans of <true/>/<false/>: find them in document order
    var pos = 0;
    final rx = RegExp(r'<(true|false)\s*/>');
    for (var i = 0; i < items.length; i++) {
      if (items[i].$2 == 'bool') {
        final m = rx.allMatches(text, pos).first;
        items[i] = (items[i].$1, 'bool', m.group(1)!, m.start, m.end);
        pos = m.end;
      } else if (items[i].$4 >= 0) {
        pos = items[i].$5;
      }
    }
    edits.clear();
  }

  @override
  List<SedEntry> entries() {
    final out = <SedEntry>[];
    for (var i = 0; i < items.length; i++) {
      final (path, kind, raw, _, _) = items[i];
      final e = edits[i];
      Object? v;
      if (e != null) {
        v = e.$1;
      } else {
        final s = XmlSplice.unescape(raw).trim();
        v = switch (kind) {
          'bool' => raw == 'true',
          'int' => int.tryParse(s) ?? s,
          'float' => double.tryParse(s) ?? s,
          'bytes' => base64.decode(s.replaceAll(RegExp(r'\s'), '')),
          'date' => DateTime.tryParse(s) ?? s,
          _ => XmlSplice.unescape(raw),
        };
      }
      out.add(SedEntry(SaveEditor.joinPath(path), path.isEmpty ? '' : '${path.last}', v, kind, i));
    }
    return out;
  }

  @override
  void setValue(SedEntry entry, Object? value, String kind) {
    if (kind != entry.kind) throw SedTypeMismatch('plist keeps types');
    edits[entry.ref as int] = (value, kind);
  }

  @override
  List<int> dumps() {
    var out = text;
    final keys = edits.keys.toList()..sort((a, b) => items[b].$4.compareTo(items[a].$4));
    for (final i in keys) {
      final (_, kind, _, a, b) = items[i];
      final (v, _) = edits[i]!;
      final lit = switch (kind) {
        'bool' => v == true ? '<true/>' : '<false/>',
        'bytes' => base64.encode(v as List<int>),
        'date' => '${(v as DateTime).toIso8601String().split('.').first}Z',
        'float' => _pyFloat(v as double),
        _ => XmlSplice.escape('$v'),
      };
      out = out.substring(0, a) + lit + out.substring(b);
    }
    return utf8.encode(out);
  }

  @override
  void afterSave() => load(File(path!).readAsBytesSync());
}

// -- text / hex

class TextDoc extends SedDocument {
  TextDoc(super.path, super.options);
  @override
  String get fmt => 'text';
  late String encoding, nl;
  late List<String> lines;

  void load(List<int> data) {
    final (t, enc) = SaveEditor.decodeText(data, options.encoding);
    encoding = enc;
    nl = t.contains('\r\n') ? '\r\n' : '\n';
    lines = t.split(nl);
  }

  @override
  List<SedEntry> entries() => [for (var i = 0; i < lines.length; i++) SedEntry('#${i + 1}', '${i + 1}', lines[i], 'str', i)];

  @override
  void setValue(SedEntry entry, Object? value, String kind) => lines[entry.ref as int] = value == null ? '' : '$value';

  @override
  List<int> dumps() => SaveEditor.encodeText(lines.join(nl), encoding);
}

class HexDoc extends SedDocument {
  HexDoc(super.path, super.options);
  @override
  String get fmt => 'hex';
  late Uint8List data;

  void load(List<int> bytes) => data = Uint8List.fromList(bytes);

  @override
  List<SedEntry> entries() {
    final w = options.hexWidth;
    return [
      for (var off = 0; off < data.length; off += w)
        SedEntry(off.toRadixString(16).toUpperCase().padLeft(8, '0'), off.toRadixString(16).toUpperCase().padLeft(8, '0'),
            Uint8List.fromList(data.sublist(off, off + w > data.length ? data.length : off + w)), 'bytes', off),
    ];
  }

  @override
  void setValue(SedEntry entry, Object? value, String kind) {
    final off = entry.ref as int;
    final v = value as List<int>;
    final w = options.hexWidth;
    final len = off + w > data.length ? data.length - off : w;
    if (v.length != len) throw SedError('length');
    data.setRange(off, off + len, v);
  }

  void patch(int offset, List<int> raw) {
    if (offset < 0 || offset + raw.length > data.length) throw SedError('offset');
    final old = data.sublist(offset, offset + raw.length);
    var same = true;
    for (var i = 0; i < raw.length; i++) {
      if (old[i] != raw[i]) same = false;
    }
    if (same) return;
    data.setRange(offset, offset + raw.length, raw);
    changes.add(SedChange(offset.toRadixString(16).toUpperCase().padLeft(8, '0'), _hex(old), _hex(raw)));
  }

  static String ascii(List<int> b) => String.fromCharCodes(b.map((c) => c >= 32 && c < 127 ? c : 46));

  @override
  List<int> dumps() => data;
}

// -- SQLite

class SqliteDoc extends SedDocument {
  SqliteDoc(super.path, super.options);
  @override
  String get fmt => 'sqlite';
  final pending = <(String, int, String), Object?>{};
  var _entries = <SedEntry>[];

  void load() {
    pending.clear();
    _entries = [];
    final db = sqlite3.open(path!, mode: OpenMode.readOnly);
    try {
      final tables = db
          .select("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")
          .map((r) => r['name'] as String)
          .toList();
      for (final table in tables) {
        final q = '"${table.replaceAll('"', '""')}"';
        ResultSet rs;
        var hasRowid = true;
        try {
          rs = db.select('SELECT rowid AS "__rowid__", * FROM $q LIMIT ?', [options.sqliteRows]);
        } on SqliteException {
          hasRowid = false;
          rs = db.select('SELECT NULL AS "__rowid__", * FROM $q LIMIT ?', [options.sqliteRows]);
        }
        final cols = rs.columnNames.sublist(1);
        for (final row in rs.rows) {
          final rowid = row[0] as int?;
          for (var c = 0; c < cols.length; c++) {
            final v = row[c + 1];
            _entries.add(SedEntry('$table[${rowid ?? '?'}].${cols[c]}', cols[c], v, SaveEditor.kindOf(v), (table, rowid ?? -1, cols[c]),
                editable: hasRowid && rowid != null));
          }
        }
      }
    } finally {
      db.close();
    }
  }

  @override
  List<SedEntry> entries() => List.of(_entries);

  @override
  void setValue(SedEntry entry, Object? value, String kind) {
    var v = value;
    if (v is DateTime) v = v.toIso8601String();
    if (v is bool) v = v ? 1 : 0;
    final ref = entry.ref as (String, int, String);
    pending[ref] = v;
    for (var i = 0; i < _entries.length; i++) {
      if (_entries[i].ref == ref) {
        final e = _entries[i];
        _entries[i] = SedEntry(e.path, e.key, v, SaveEditor.kindOf(v), e.ref);
        break;
      }
    }
  }

  @override
  void write() {
    final db = sqlite3.open(path!);
    try {
      db.execute('BEGIN');
      try {
        for (final MapEntry(key: (table, rowid, col), :value) in pending.entries) {
          db.execute('UPDATE "${table.replaceAll('"', '""')}" SET "${col.replaceAll('"', '""')}" = ? WHERE rowid = ?', [value, rowid]);
        }
        db.execute('COMMIT');
      } catch (_) {
        db.execute('ROLLBACK');
        rethrow;
      }
    } finally {
      db.close();
    }
    pending.clear();
  }

  @override
  List<int> dumps() => File(path!).readAsBytesSync();
}

// -- registry

class RegValue {
  RegValue(this.key, this.name, this.type, this.data);
  static const sz = 1, expandSz = 2, binary = 3, dword = 4, multiSz = 7, qword = 11;
  final String key, name;
  final int type;
  final Object? data;
}

abstract class RegBackend {
  List<RegValue> values(String key);
  void set(RegValue v);
}

/// reg.exe based backend (Windows): `reg query KEY /s` and `reg add KEY /v NAME /t TYPE /d DATA /f`.
class RegExeBackend implements RegBackend {
  static const _types = {
    'REG_SZ': RegValue.sz,
    'REG_EXPAND_SZ': RegValue.expandSz,
    'REG_BINARY': RegValue.binary,
    'REG_DWORD': RegValue.dword,
    'REG_MULTI_SZ': RegValue.multiSz,
    'REG_QWORD': RegValue.qword,
  };

  static List<RegValue> parseQuery(String out) {
    final res = <RegValue>[];
    String? key;
    final line = RegExp(r'^    (.*?)    (REG_[A-Z_]+)    ?(.*)$');
    for (final raw in out.split(RegExp(r'\r?\n'))) {
      if (raw.startsWith('HKEY_')) {
        key = raw.trim();
        continue;
      }
      final m = line.firstMatch(raw);
      if (m == null || key == null) continue;
      final type = _types[m[2]!];
      if (type == null) continue;
      final name = m[1] == '(Default)' ? '' : m[1]!;
      final d = m[3] ?? '';
      Object? data;
      if (type == RegValue.dword || type == RegValue.qword) {
        data = int.tryParse(d.replaceFirst('0x', ''), radix: 16) ?? 0;
      } else if (type == RegValue.binary) {
        data = Uint8List.fromList([for (var i = 0; i + 1 < d.length; i += 2) int.parse(d.substring(i, i + 2), radix: 16)]);
      } else if (type == RegValue.multiSz) {
        data = d.split(r'\0').where((s) => s.isNotEmpty).toList();
      } else {
        data = d;
      }
      res.add(RegValue(key, name, type, data));
    }
    return res;
  }

  @override
  List<RegValue> values(String key) {
    final r = Process.runSync('reg', ['query', key, '/s']);
    if (r.exitCode != 0) return [];
    return parseQuery('${r.stdout}');
  }

  @override
  void set(RegValue v) {
    final type = _types.entries.firstWhere((e) => e.value == v.type).key;
    String data;
    if (v.type == RegValue.binary) {
      data = (v.data as List<int>).map((b) => b.toRadixString(16).padLeft(2, '0')).join();
    } else if (v.type == RegValue.multiSz) {
      data = (v.data as List).join(r'\0');
    } else {
      data = '${v.data}';
    }
    final args = ['add', v.key, if (v.name.isEmpty) '/ve' else ...['/v', v.name], '/t', type, '/d', data, '/f'];
    final r = Process.runSync('reg', args);
    if (r.exitCode != 0) throw SedError('reg add failed: ${r.stderr}');
  }
}

class RegistryDoc extends SedDocument {
  RegistryDoc(this.key, this.backend, SedOptions options) : super(null, options) {
    label = key;
  }
  @override
  String get fmt => 'registry';
  final String key;
  final RegBackend backend;
  var values = <RegValue>[];
  final pending = <String, RegValue>{};

  void load() => values = backend.values(key);

  static (Object?, String) decode(RegValue v) {
    if (v.type == RegValue.dword || v.type == RegValue.qword) return (v.data as int, 'int');
    if (v.type == RegValue.sz || v.type == RegValue.expandSz) return ('${v.data}', 'str');
    if (v.type == RegValue.multiSz) return ((v.data as List).join('\n'), 'str');
    if (v.type == RegValue.binary) {
      final raw = (v.data as List<int>);
      if (raw.isNotEmpty && raw.last == 0 && !raw.sublist(0, raw.length - 1).contains(0)) {
        try {
          return (utf8.decode(raw.sublist(0, raw.length - 1)), 'str');
        } catch (_) {}
      }
      return (Uint8List.fromList(raw), 'bytes');
    }
    return (v.data, SaveEditor.kindOf(v.data));
  }

  @override
  List<SedEntry> entries() {
    final base = key.replaceAll(RegExp(r'[\\/]+$'), '');
    return [
      for (final v in values)
        () {
          final cur = pending['${v.key}\u0000${v.name}'] ?? v;
          final (value, kind) = decode(cur);
          var sub = v.key.length > base.length ? v.key.substring(base.length) : '';
          sub = sub.replaceFirst(RegExp(r'^[\\/]+'), '');
          final name = v.name.isEmpty ? '(Default)' : v.name;
          return SedEntry(sub.isNotEmpty ? '$sub\\$name' : name, name, value, kind, v);
        }(),
    ];
  }

  @override
  void setValue(SedEntry entry, Object? value, String kind) {
    final v = entry.ref as RegValue;
    Object? data;
    if (v.type == RegValue.dword) {
      if (value is! int) throw SedTypeMismatch('DWORD');
      if (value < 0 && value >= -0x80000000) {
        data = value & 0xFFFFFFFF;
      } else if (value >= 0 && value <= 0xFFFFFFFF) {
        data = value;
      } else {
        throw SedTypeMismatch('DWORD');
      }
    } else if (v.type == RegValue.qword) {
      if (value is! int) throw SedTypeMismatch('QWORD');
      data = value;
    } else if (v.type == RegValue.binary) {
      data = value is List<int> ? Uint8List.fromList(value) : Uint8List.fromList([...utf8.encode('$value'), 0]);
    } else if (v.type == RegValue.multiSz) {
      data = '$value'.split('\n');
    } else {
      data = value == null ? '' : '$value';
    }
    pending['${v.key}\u0000${v.name}'] = RegValue(v.key, v.name, v.type, data);
  }

  @override
  String? save({String? backupRoot, int appid = 0, DateTime? now}) {
    String? made;
    if (options.backup && backupRoot != null) {
      made = SaveEditor.backupRegistry(key, values, backupRoot, appid: appid, keep: options.backupKeep, now: now);
    }
    for (final v in pending.values) {
      backend.set(v);
    }
    load();
    pending.clear();
    changes.clear();
    return made;
  }

  @override
  List<int> dumps() => SaveEditor.encodeText(SaveEditor.exportReg(key, values), 'utf-16');
}
