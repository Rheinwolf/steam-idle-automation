import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

import 'package:flutter/services.dart' show rootBundle;
import 'package:pointycastle/export.dart' as pc;

import 'save_editor.dart';

/// Plain-text savegame values and cheat menu (v4.0.1).
///
/// Mirrors `src/steam_idle/game_cheats.py`: same rules, same file (`assets/game_cheats.json` is an identical
/// copy of the Python app's `game_cheats.json`). No window code in here.
///
/// Only offline saves: games with online accounts or anti-cheat are in `blocked` and stay locked.
const String kCheatsAsset = 'assets/game_cheats.json';
const String kCheatsSuggestUrl = 'https://github.com/rheinwolf/steam-idle-automation/discussions';

const Map<String, Object> kCheatDefaults = {
  'cheats_prefer': true,
  'cheats_only_library': false,
  'cheats_confirm': true,
  'cheats_verify': true,
  'cheats_clamp': true,
  'cheats_check_running': true,
  'cheats_group_digits': true,
  'cheats_mod_updates': true,
  'cheats_own_file': '',
};

/// The options as they stand in config.json (`cheats_*`), missing ones with their default.
Map<String, Object> cheatOptions(Map<String, dynamic> raw) => {
      for (final MapEntry(:key, value: def) in kCheatDefaults.entries)
        key: def is String ? '${raw[key] ?? def}'.trim() : (raw.containsKey(key) ? raw[key] == true : def),
    };

typedef Json = Map<String, dynamic>;

List<Json> _maps(Object? v) => [for (final x in v as List? ?? const []) (x as Map).cast<String, dynamic>()];
List<String> _strings(Object? v) => [for (final x in v as List? ?? const []) '$x'];

// ----------------------------------------------------------------------------- definitions

class CheatDefinitions {
  CheatDefinitions(Json data)
      : games = _maps(data['games']),
        blocked = {for (final e in (data['blocked'] as Map? ?? const {}).entries) int.parse('${e.key}'): '${e.value}'},
        anticheat = [for (final x in _strings(data['anticheat_folders'])) x.toLowerCase()],
        texts = {
          for (final e in (data['texts'] as Map? ?? const {}).entries)
            '${e.key}': {for (final t in (e.value as Map).entries) '${t.key}': '${t.value}'}
        };

  List<Json> games;
  final Map<int, String> blocked;
  final List<String> anticheat;
  final Map<String, Map<String, String>> texts;
  final errors = <String>[];

  static CheatDefinitions? _cached;

  /// The built-in descriptions plus the own file.
  static Future<CheatDefinitions> load({String own = ''}) async {
    if (own.isEmpty && _cached != null) return _cached!;
    final d = CheatDefinitions(jsonDecode(utf8.decode(Uint8List.sublistView(await rootBundle.load(kCheatsAsset)))) as Json);
    if (own.isEmpty) return _cached = d;
    d.addOwn(own);
    return d;
  }

  static List<int> appids(Json g) => (g['appids'] as List).cast<int>();

  /// Adds games from an own file; broken entries are skipped and named in [errors].
  int addOwn(String path) {
    final name = path.split(RegExp(r'[\\/]')).last;
    Object? data;
    List<dynamic> own;
    try {
      var text = utf8.decode(File(path).readAsBytesSync());
      if (text.startsWith('\ufeff')) text = text.substring(1);
      data = jsonDecode(text);
      final g = data is Map ? data['games'] : data;
      if (g is! List) throw const FormatException('games is not a list');
      own = g;
    } catch (e) {
      errors.add('$name: $e');
      return 0;
    }
    var added = 0;
    for (final g in own) {
      var problem = checkGame(g);
      if (problem.isEmpty && ((g as Map)['appids'] as List).any((a) => blocked.containsKey(a))) {
        problem = 'online game (locked)';
      }
      if (problem.isNotEmpty) {
        errors.add('${g is Map ? g['name'] ?? '?' : '?'}: $problem');
        continue;
      }
      final mine = (g as Map).cast<String, dynamic>()..remove('mods'); // programs only come from the built-in list
      final ids = appids(mine).toSet();
      games = [
        for (final x in games)
          if (!appids(x).any(ids.contains)) x,
        mine
      ];
      added++;
    }
    final more = data is Map ? data['texts'] : null;
    if (more is Map) {
      for (final e in more.entries) {
        if (e.value is Map) {
          texts.putIfAbsent('${e.key}', () => {for (final t in (e.value as Map).entries) '${t.key}': '${t.value}'});
        }
      }
    }
    return added;
  }

  Json? game(int appid) {
    for (final g in games) {
      if (appids(g).contains(appid)) return g;
    }
    return null;
  }

  /// Text in [lang] (English as fallback, the key itself when nobody wrote a text).
  String text(String key, [String lang = 'en', Map<String, Object?> args = const {}]) {
    final langs = texts[key] ?? const <String, String>{};
    var s = langs[lang] ?? langs[lang.split('-').first] ?? langs['en'] ?? key;
    args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
    return s;
  }

  /// Text `item[key]` with the values from `item['args']`: `{"what": "@f_money", "x": 1000}`.
  String itemText(Json item, String key, [String lang = 'en', bool group = true]) {
    final id = item[key];
    if (id is! String || id.isEmpty) return '';
    final args = <String, Object?>{};
    for (final e in {...?(item['args'] as Map?), ...?(item['${key}_args'] as Map?)}.entries) {
      final v = e.value;
      args['${e.key}'] = switch (v) {
        String s when s.startsWith('@') => text(s.substring(1), lang),
        num n => formatNumber(n, lang, group),
        _ => v,
      };
    }
    return text(id, lang, args);
  }

  /// `online` / `anticheat` when the saves must not be changed, else an empty text.
  String lockReason(int appid, [String? installDir]) {
    if (blocked.containsKey(appid)) return blocked[appid]!;
    if (installDir != null && anticheat.isNotEmpty) {
      try {
        for (final e in Directory(installDir).listSync(followLinks: false)) {
          final n = e.path.split(RegExp(r'[\\/]')).last.toLowerCase();
          if (anticheat.any(n.startsWith)) return 'anticheat';
        }
      } catch (_) {
        return '';
      }
    }
    return '';
  }
}

const _codecs = ['scs', 'cookie', 'geometrydash', 'godot', 'document', 'bytes'];
const _kinds = ['int', 'float', 'bits'];

/// Only plain web pages: a shared file must not be able to start anything else.
final _link = RegExp(r'^https://[A-Za-z0-9.-]+(/[A-Za-z0-9._~/?=%#-]*)?$');
const _ops = ['set', 'add', 'mul', 'max'];

/// Empty when a description is usable, else what is wrong with it.
String checkGame(Object? game) {
  try {
    final g = (game as Map).cast<String, dynamic>();
    final ids = g['appids'];
    if ('${g['name'] ?? ''}'.isEmpty || ids is! List || ids.isEmpty || !ids.every((a) => a is int)) return 'name/appids';
    final fields = _maps(g['fields']), cheats = _maps(g['cheats']);
    if (fields.isNotEmpty || cheats.isNotEmpty) {
      if (!_codecs.contains(g['codec'])) return "codec '${g['codec']}'";
      if ((g['files'] as List? ?? const []).isEmpty) return 'files';
    }
    final known = <String>{};
    for (final f in fields) {
      if (!_kinds.contains(f['kind'] ?? 'int') || f['ref'] is! Map || f['max'] is! num || f['label'] is! String) {
        return "field '${f['id']}'";
      }
      known.add(f['id'] as String);
    }
    for (final c in cheats) {
      for (final s in _maps(c['set'])) {
        if (!known.contains(s['field']) || !_ops.contains(s['op'] ?? 'set')) return "cheat '${c['id']}'";
      }
    }
    if (!(g['links'] as List? ?? const []).every((u) => u is String && _link.hasMatch(u))) return 'links';
    for (final t in _maps(g['codes'])) {
      if ('${t['code'] ?? ''}'.isEmpty || '${t['effect'] ?? ''}'.isEmpty) return 'codes';
    }
  } catch (e) {
    return 'missing $e';
  }
  return '';
}

// ----------------------------------------------------------------------------- numbers

const _groupSigns = ".,'\u2019\u00a0\u202f ";
final _grouped = RegExp('^[+-]?\\d{1,3}(?:[$_groupSigns]\\d{3})+\$');
final _withUnit = RegExp(r'^(.*?\d)\s*([a-z.]+)$');
final _plainNumber = RegExp(r'^[+-]?(\d+\.?\d*|\.\d+)(e[+-]?\d+)?$');
const _units = {'k': 1e3, 'm': 1e6, 'mio': 1e6, 'mio.': 1e6, 'mrd': 1e9, 'mrd.': 1e9, 'b': 1e9};
const _commaLangs = ['en', 'ja', 'zh-CN', 'zh-TW', 'ko', 'hi', 'ar'];

/// What a person types: `1.000.000`, `1,5 Mio`, `2e30`. Throws FormatException.
num parseNumber(String text, [String kind = 'int']) {
  var s = text.trim().toLowerCase();
  var unit = 1.0;
  final m = _withUnit.firstMatch(s);
  if (m != null && _units.containsKey(m.group(2))) {
    s = m.group(1)!;
    unit = _units[m.group(2)]!;
  }
  if (_grouped.hasMatch(s)) s = s.replaceAll(RegExp('[$_groupSigns]'), '');
  s = s.replaceAll(',', '.');
  if (!_plainNumber.hasMatch(s)) throw FormatException(text);
  if (kind != 'float' && unit == 1.0 && RegExp(r'^[+-]?\d+$').hasMatch(s)) return int.parse(s);
  final value = double.parse(s) * unit;
  if (!value.isFinite) throw FormatException(text);
  if (kind == 'float') return value;
  if (value != value.truncateToDouble() || value.abs() > 9e18) throw FormatException(text);
  return value.toInt();
}

String _thousands(String digits) => digits.replaceAllMapped(RegExp(r'(\d)(?=(\d{3})+$)'), (m) => '${m[1]},');

String formatNumber(num value, [String lang = 'en', bool group = true]) {
  if (value is double && !value.isFinite) return '$value';
  if (value is double && value.abs() >= 1e15) {
    final parts = value.toStringAsExponential(3).split('e');
    final mantissa = parts[0].replaceFirst(RegExp(r'\.?0+$'), '');
    return '${mantissa}e${parts[1].replaceFirst('+', '')}';
  }
  String s;
  if (value is double && value != value.truncateToDouble()) {
    final parts = value.toStringAsFixed(2).split('.');
    s = '${_thousands(parts[0])}.${parts[1]}';
  } else {
    s = _thousands('${value.toInt()}');
  }
  if (!group) return s.replaceAll(',', '');
  if (_commaLangs.contains(lang)) return s;
  final sep = const ['fr', 'pl', 'ru', 'uk'].contains(lang) ? '\u00a0' : '.';
  return s.replaceAll(',', '\u0000').replaceAll('.', ',').replaceAll('\u0000', sep);
}

/// A number the way JavaScript prints it.
String _jsNumber(num x) {
  if (x is int) return '$x';
  if (x == x.truncateToDouble() && x.abs() < 1e21) return '${BigInt.from(x)}';
  return '$x';
}

// ----------------------------------------------------------------------------- codecs

/// The value is not in this save (another version of the game).
class _Missing implements Exception {
  const _Missing(this.what);
  final Object? what;
  @override
  String toString() => 'missing $what';
}

/// Reads one kind of save. [get]/[set] work on the `ref` of a field, [dumps] packs it again.
abstract class CheatCodec {
  num get(Json ref);
  void set(Json ref, num value);

  /// Set many values at once (`{"units": […], "attrs": […], "value": 0}`) -> how many changed.
  int fill(Json spec) => throw SedError('not supported');

  /// The unpacked content (used to check that packing loses nothing).
  List<int> plain();
  List<int> dumps();

  static CheatCodec make(String name, List<int> data, [String fileName = '']) => switch (name) {
        'document' => DocumentCodec(data, fileName),
        'scs' => ScsCodec(data),
        'cookie' => CookieCodec(data),
        'geometrydash' => GeometryDashCodec(data),
        'godot' => GodotCodec(data),
        'bytes' => BytesCodec(data),
        _ => throw SedError("codec '$name'"),
      };
}

const _sizes = {'u8': 1, 'i8': 1, 'u16': 2, 'i16': 2, 'u32': 4, 'i32': 4, 'u64': 8, 'i64': 8, 'f32': 4, 'f64': 8};

num _readNumber(Uint8List buf, String type, int p, [Endian e = Endian.little]) {
  final d = ByteData.sublistView(buf);
  return switch (type) {
    'u8' => d.getUint8(p),
    'i8' => d.getInt8(p),
    'u16' => d.getUint16(p, e),
    'i16' => d.getInt16(p, e),
    'u32' => d.getUint32(p, e),
    'i32' => d.getInt32(p, e),
    'u64' => d.getUint64(p, e),
    'i64' => d.getInt64(p, e),
    'f32' => d.getFloat32(p, e),
    _ => d.getFloat64(p, e),
  };
}

const _ranges = {
  'u8': (0, 0xFF), 'i8': (-0x80, 0x7F), 'u16': (0, 0xFFFF), 'i16': (-0x8000, 0x7FFF), //
  'u32': (0, 0xFFFFFFFF), 'i32': (-0x80000000, 0x7FFFFFFF),
};

void _writeNumber(Uint8List buf, String type, int p, num value, [Endian e = Endian.little]) {
  final d = ByteData.sublistView(buf);
  if (type == 'f32') return d.setFloat32(p, value.toDouble(), e);
  if (type == 'f64') return d.setFloat64(p, value.toDouble(), e);
  final v = value.toInt();
  final range = _ranges[type];
  if (range != null && (v < range.$1 || v > range.$2)) throw SedError('$type: $v'); // never wrap around silently
  switch (type) {
    case 'u8':
      d.setUint8(p, v);
    case 'i8':
      d.setInt8(p, v);
    case 'u16':
      d.setUint16(p, v, e);
    case 'i16':
      d.setInt16(p, v, e);
    case 'u32':
      d.setUint32(p, v, e);
    case 'i32':
      d.setInt32(p, v, e);
    default:
      d.setInt64(p, v, e);
  }
}

// -- Euro Truck Simulator 2 / American Truck Simulator

final Uint8List _scsKey = Uint8List.fromList(_hex('2A5FCB1791D22FB60245B3D8369ED0B2C27371563FBF1F3C9EDF6B11825A5D0A'));
const _bsiiFixed = {
  0x03: 8, 0x05: 4, 0x07: 8, 0x09: 12, 0x11: 12, 0x17: 16, 0x25: 4, 0x27: 4, 0x29: 2, 0x2B: 2, //
  0x2F: 4, 0x31: 8, 0x33: 8, 0x35: 1, 0x37: 4,
};
const _bsiiNumber = {
  0x05: 'f32', 0x25: 'i32', 0x27: 'u32', 0x29: 'i16', 0x2B: 'u16', 0x2F: 'u32', 0x31: 'i64', 0x33: 'u64', //
};

List<int> _hex(String s) => [for (var i = 0; i + 1 < s.length; i += 2) int.parse(s.substring(i, i + 2), radix: 16)];

Uint8List _aesCbc(Uint8List data, Uint8List iv, bool encrypt) {
  final c = pc.CBCBlockCipher(pc.AESEngine())..init(encrypt, pc.ParametersWithIV(pc.KeyParameter(_scsKey), iv));
  final out = Uint8List(data.length);
  for (var p = 0; p < data.length; p += 16) {
    c.processBlock(data, p, out, p);
  }
  return out;
}

bool _starts(List<int> data, List<int> magic) {
  if (data.length < magic.length) return false;
  for (var i = 0; i < magic.length; i++) {
    if (data[i] != magic[i]) return false;
  }
  return true;
}

typedef _Spot = (String, int, int);

/// `game.sii`: encrypted (`ScsC`), binary (`BSII`) or text (`SiiNunit`); kept in the form it had.
class ScsCodec extends CheatCodec {
  ScsCodec(List<int> raw) {
    var data = Uint8List.fromList(raw);
    if (_starts(data, ascii.encode('ScsC'))) {
      if (data.length < 72 || (data.length - 56) % 16 != 0) throw SedError('damaged save');
      _head = Uint8List.fromList(data.sublist(0, 56));
      final packed = _aesCbc(Uint8List.sublistView(data, 56), Uint8List.fromList(data.sublist(36, 52)), false);
      final pad = packed.last;
      final end = pad >= 1 && pad <= 16 && packed.skip(packed.length - pad).every((b) => b == pad)
          ? packed.length - pad
          : packed.length;
      data = Uint8List.fromList(ZLibDecoder().convert(Uint8List.sublistView(packed, 0, end)));
      if (data.length != _readNumber(_head!, 'u32', 52)) throw SedError('damaged save');
    }
    _buf = data;
    binary = _starts(data, ascii.encode('BSII'));
    if (binary) {
      try {
        _parse();
      } catch (e) {
        throw SedError('unknown save layout ($e)');
      }
    } else if (!_starts(_starts(data, const [0xEF, 0xBB, 0xBF]) ? data.sublist(3) : data, ascii.encode('SiiNunit'))) {
      throw SedError('not a truck simulator save');
    }
  }

  Uint8List? _head;
  late Uint8List _buf;
  late final bool binary;
  int _version = 0;
  String? _text; // text saves: the bytes as Latin-1, so positions stay byte positions
  final _unitList = <(String, Map<String, _Spot>)>[]; // the type is kept as text in the first part

  int _u32(int p) => _readNumber(_buf, 'u32', p) as int;

  (String, int) _name(int p) {
    final n = _u32(p);
    return (utf8.decode(Uint8List.sublistView(_buf, p + 4, p + 4 + n)), p + 4 + n);
  }

  int _id(int p) => p + 1 + (_buf[p] == 255 ? 8 : 8 * _buf[p]);

  int _skip(int p, int t) {
    final place = _version >= 2 ? 32 : 28;
    if (t == 0x01) return p + 4 + _u32(p);
    if (t == 0x39 || t == 0x3B || t == 0x3D) return _id(p);
    if (t == 0x19) return p + place;
    if (_bsiiFixed.containsKey(t)) return p + _bsiiFixed[t]!;
    final n = _u32(p);
    p += 4;
    if (t == 0x02) {
      for (var i = 0; i < n; i++) {
        p += 4 + _u32(p);
      }
      return p;
    }
    if (t == 0x3A || t == 0x3C || t == 0x3E) {
      for (var i = 0; i < n; i++) {
        p = _id(p);
      }
      return p;
    }
    if (t == 0x1A) return p + n * place;
    final size = _bsiiFixed[t - 1];
    if (size == null) throw _Missing('type $t'); // a type this reader does not know
    return p + n * size;
  }

  void _parse() {
    _version = _u32(4);
    var p = 8;
    final defs = <int, (String, List<(int, String)>)>{};
    while (p < _buf.length) {
      final block = _u32(p);
      p += 4;
      if (block == 0) {
        if (_buf[p++] == 0) break;
        final sid = _u32(p);
        final (name, next) = _name(p + 4);
        p = next;
        final fields = <(int, String)>[];
        while (true) {
          final t = _u32(p);
          p += 4;
          if (t == 0) break;
          final (fname, q) = _name(p);
          p = q;
          if (t == 0x37) {
            // enum: value + name list
            final n = _u32(p);
            p += 4;
            for (var i = 0; i < n; i++) {
              p += 8 + _u32(p + 4);
            }
          }
          fields.add((t, fname));
        }
        defs[sid] = (name, fields);
      } else {
        final def = defs[block];
        if (def == null) throw _Missing('block $block');
        p = _id(p);
        final attrs = <String, _Spot>{};
        for (final (t, fname) in def.$2) {
          final end = _skip(p, t);
          attrs[fname] = ('$t', p, end);
          p = end;
        }
        _unitList.add((def.$1, attrs));
      }
    }
    if (p > _buf.length) throw const _Missing('past the end');
  }

  static const _value = r'\s*:\s*)(&[0-9a-fA-F]{8}|[-+0-9.eE]+)[ \t]*(?=\r?$)';

  /// (type, start, end) of every number `unit.attr` (arrays: every element).
  List<_Spot> _numbers(String unit, String attr) {
    final out = <_Spot>[];
    if (binary) {
      for (final (name, attrs) in _unitList) {
        final spot = attrs[attr];
        if (name != unit || spot == null) continue;
        final t = int.parse(spot.$1);
        final (_, a, b) = spot;
        if (_bsiiNumber[t] case final type?) {
          out.add((type, a, b));
        } else if (_bsiiNumber[t - 1] case final type?) {
          final size = _bsiiFixed[t - 1]!;
          for (var q = a + 4; q < b; q += size) {
            out.add((type, q, q + size));
          }
        }
      }
      return out;
    }
    final text = _text ??= latin1.decode(_buf);
    final units = RegExp('^\\s*${RegExp.escape(unit)}\\s*:\\s*[^\\s{]+\\s*\\{([^}]*)\\}', multiLine: true);
    for (final m in units.allMatches(text)) {
      final body = m.group(1)!, a = m.end - 1 - body.length;
      var hits = RegExp('^(\\s*${RegExp.escape(attr)}\\[\\d+\\]$_value', multiLine: true).allMatches(body);
      if (hits.isEmpty) hits = RegExp('^(\\s*${RegExp.escape(attr)}$_value', multiLine: true).allMatches(body);
      for (final h in hits) {
        final s = a + h.start + h.group(1)!.length;
        out.add(('text', s, s + h.group(2)!.length));
      }
    }
    return out;
  }

  num _read(_Spot s) {
    if (s.$1 != 'text') return _readNumber(_buf, s.$1, s.$2);
    final raw = latin1.decode(Uint8List.sublistView(_buf, s.$2, s.$3));
    if (raw.startsWith('&')) return _readNumber(Uint8List.fromList(_hex(raw.substring(1))), 'f32', 0, Endian.big);
    return RegExp(r'[.eE]').hasMatch(raw) ? double.parse(raw) : int.parse(raw);
  }

  void _write(Iterable<_Spot> spots, num value) {
    if (binary) {
      for (final (type, a, _) in spots) {
        _writeNumber(_buf, type, a, value);
      }
      return;
    }
    final out = BytesBuilder(copy: false);
    var from = 0;
    for (final (_, a, b) in spots.toList()..sort((x, y) => x.$2.compareTo(y.$2))) {
      String text;
      if (_buf[a] == 0x26) {
        final raw = Uint8List(4);
        _writeNumber(raw, 'f32', 0, value, Endian.big);
        text = '&${[for (final x in raw) x.toRadixString(16).padLeft(2, '0')].join()}';
      } else {
        text = value == value.truncate() ? '${value.toInt()}' : '${value.toDouble()}';
      }
      out
        ..add(_buf.sublist(from, a))
        ..add(latin1.encode(text));
      from = b;
    }
    out.add(_buf.sublist(from));
    _buf = out.takeBytes();
    _text = null;
  }

  _Spot _first(Json ref) {
    final spots = _numbers(ref['unit'] as String, ref['attr'] as String);
    if (spots.isEmpty) throw _Missing(ref['attr']);
    return spots.first;
  }

  @override
  num get(Json ref) => _read(_first(ref));

  @override
  void set(Json ref, num value) => _write([_first(ref)], value);

  @override
  int fill(Json spec) {
    final value = spec['value'] as num;
    final spots = {
      for (final u in _strings(spec['units']))
        for (final a in _strings(spec['attrs'])) ..._numbers(u, a)
    }.where((s) => _read(s) != value).toList();
    if (spots.isNotEmpty) _write(spots, value);
    return spots.length;
  }

  @override
  List<int> plain() => _buf;

  @override
  List<int> dumps() {
    final head = _head;
    if (head == null) return _buf;
    final packed = ZLibCodec().encode(_buf);
    final pad = 16 - packed.length % 16;
    final body = Uint8List(packed.length + pad)
      ..setAll(0, packed)
      ..fillRange(packed.length, packed.length + pad, pad);
    final top = Uint8List.fromList(head);
    _writeNumber(top, 'u32', 52, _buf.length);
    return Uint8List(56 + body.length)
      ..setAll(0, top)
      ..setAll(56, _aesCbc(body, Uint8List.fromList(top.sublist(36, 52)), true));
  }
}

// -- Cookie Clicker

/// `save.txt`: base64 with `!END!`, sections split by `|`, values by `;`.
class CookieCodec extends CheatCodec {
  CookieCodec(List<int> data) {
    final raw = ascii.decode(data).trim();
    _escaped = raw.contains('%');
    final text = _escaped ? Uri.decodeComponent(raw) : raw;
    if (!text.endsWith(_end)) throw SedError('not a Cookie Clicker save');
    _sections = utf8.decode(base64.decode(text.substring(0, text.length - _end.length))).split('|');
    if (_sections.length < 6 || _sections[4].split(';').length < 44) throw SedError('unknown Cookie Clicker version');
    double.parse(_sections[4].split(';').first);
  }

  static const _end = '!END!';
  late final bool _escaped;
  late final List<String> _sections;

  @override
  num get(Json ref) {
    final v = _sections[ref['section'] as int].split(';')[ref['index'] as int];
    return v.isEmpty ? 0.0 : double.parse(v);
  }

  @override
  void set(Json ref, num value) {
    final parts = _sections[ref['section'] as int].split(';');
    parts[ref['index'] as int] = _jsNumber(value);
    _sections[ref['section'] as int] = parts.join(';');
  }

  @override
  List<int> plain() => utf8.encode(_sections.join('|'));

  @override
  List<int> dumps() {
    final text = base64.encode(plain()) + _end;
    return ascii.encode(_escaped ? text.replaceAll('=', '%3D').replaceAll('!', '%21') : text);
  }
}

// -- Geometry Dash

/// `CCGameManager.dat`: every byte XOR 11, URL-safe base64, gzip, then a small XML dialect.
class GeometryDashCodec extends CheatCodec {
  GeometryDashCodec(List<int> data) {
    try {
      final text = latin1.decode([for (final b in data) b ^ 11]).replaceFirst(RegExp('\u0000+\$'), '');
      _pad = text.endsWith('=');
      _xml = latin1.decode(gzip.decode(base64Url.decode(base64Url.normalize(text)))); // Latin-1 keeps every byte
    } catch (_) {
      throw SedError('not a Geometry Dash save (Windows format)');
    }
    if (!_xml.contains('<k>GS_value</k>')) throw SedError('no player values in this save');
  }

  late final bool _pad;
  late String _xml;

  /// (start, end) of the value or null, and where the dictionary begins.
  ((int, int)?, int) _find(Json ref) {
    final m = RegExp('<k>${RegExp.escape('${ref['dict']}')}</k>\\s*<d>').firstMatch(_xml);
    if (m == null) throw _Missing(ref['dict']);
    final end = _xml.indexOf('</d>', m.end);
    if (end < 0) throw _Missing(ref['dict']);
    final hit =
        RegExp('(<k>${RegExp.escape('${ref['key']}')}</k>\\s*<([a-z])>)([^<]*)</\\2>').firstMatch(_xml.substring(m.end, end));
    if (hit == null) return (null, m.end);
    final a = m.end + hit.start + hit.group(1)!.length;
    return ((a, a + hit.group(3)!.length), m.end);
  }

  @override
  num get(Json ref) {
    final (hit, _) = _find(ref);
    return hit == null ? 0 : int.parse(_xml.substring(hit.$1, hit.$2));
  }

  @override
  void set(Json ref, num value) {
    final (hit, start) = _find(ref);
    _xml = hit != null
        ? _xml.replaceRange(hit.$1, hit.$2, '${value.toInt()}')
        : _xml.replaceRange(start, start, '<k>${ref['key']}</k><s>${value.toInt()}</s>');
  }

  @override
  List<int> plain() => latin1.encode(_xml);

  @override
  List<int> dumps() {
    var text = base64Url.encode(gzip.encode(plain()));
    if (!_pad) text = text.replaceAll('=', '');
    return Uint8List.fromList([for (final b in ascii.encode(text)) b ^ 11]);
  }
}

// -- Godot: FileAccess.store_var of a dictionary

/// A stored Godot dictionary; numbers are changed in place, so everything else stays byte for byte.
class GodotCodec extends CheatCodec {
  GodotCodec(List<int> data) : _buf = Uint8List.fromList(data) {
    try {
      if (_u32(0) + 4 != _buf.length || _buf[4] != 0x1B) throw SedError('not a Godot save');
      final n = _u32(8) & 0x7FFFFFFF;
      var p = 12;
      for (var i = 0; i < n; i++) {
        final (key, start) = _value(p);
        p = _value(start).$2;
        final t = _u32(start);
        final type = switch ((t & 0xFF, t >> 16 & 1)) {
          (2, 0) => 'i32',
          (2, 1) => 'i64',
          (3, 0) => 'f32',
          (3, 1) => 'f64',
          _ => '',
        };
        if (type.isNotEmpty && key is String) _spots[key] = (type, start + 4);
      }
    } on SedError {
      rethrow;
    } catch (e) {
      throw SedError('unknown save layout ($e)');
    }
  }

  final Uint8List _buf;
  final _spots = <String, (String, int)>{};

  int _u32(int p) => _readNumber(_buf, 'u32', p) as int;

  (Object?, int) _value(int p) {
    final t = _u32(p), kind = t & 0xFF, wide = t >> 16 & 1;
    p += 4;
    if (kind == 0) return (null, p);
    if (kind == 1) return (_buf[p] != 0, p + 4);
    if (kind == 2 || kind == 3) return (0, p + (wide == 1 ? 8 : 4));
    if (kind == 4 || kind == 21) {
      final n = _u32(p);
      return (utf8.decode(Uint8List.sublistView(_buf, p + 4, p + 4 + n)), p + 4 + ((n + 3) & ~3));
    }
    if (kind == 0x1B || kind == 0x1C) {
      final n = _u32(p) & 0x7FFFFFFF;
      p += 4;
      for (var i = 0; i < n * (kind == 0x1B ? 2 : 1); i++) {
        p = _value(p).$2;
      }
      return (null, p);
    }
    throw SedError('unknown value type $kind');
  }

  (String, int) _spot(Json ref) => _spots[ref['key']] ?? (throw _Missing(ref['key']));

  @override
  num get(Json ref) => _readNumber(_buf, _spot(ref).$1, _spot(ref).$2);

  @override
  void set(Json ref, num value) => _writeNumber(_buf, _spot(ref).$1, _spot(ref).$2, value);

  @override
  List<int> plain() => _buf;

  @override
  List<int> dumps() => _buf;
}

// -- everything the expert editor can already open (JSON, XML, INI, …)

/// Values by path in a JSON/XML/INI/… file: `{"path": "player.money"}` or `{"end": "/money"}`.
class DocumentCodec extends CheatCodec {
  DocumentCodec(List<int> data, [String name = '']) {
    final fmt = SaveEditor.detectFormat(name.isEmpty ? null : name, data);
    final o = SedOptions();
    doc = switch (fmt) {
      'json' => JsonDoc(null, o)..load(data),
      'xml' => XmlDoc(null, o)..load(data),
      'ini' => IniDoc(null, o)..load(data),
      'plist' => PlistDoc(null, o)..load(data),
      _ => throw SedError('unexpected format $fmt'),
    };
  }

  late final SedDocument doc;

  SedEntry _entry(Json ref) {
    final hits = [
      for (final e in doc.entries())
        if (ref.containsKey('path') ? e.path == ref['path'] : e.path.endsWith('${ref['end']}')) e
    ];
    if (hits.length != 1) throw _Missing(ref['path'] ?? ref['end']);
    return hits.first;
  }

  @override
  num get(Json ref) {
    final v = _entry(ref).value;
    if (v is! num) throw const _Missing('no number');
    return v;
  }

  @override
  void set(Json ref, num value) {
    final e = _entry(ref);
    doc.set(e, e.kind == 'int' ? '${value.toInt()}' : '${value.toDouble()}');
  }

  @override
  List<int> plain() => doc.dumps();

  @override
  List<int> dumps() => doc.dumps();
}

// -- fixed places in a binary file

/// `{"at": 64, "type": "u32"}` or `{"after": "ceeb2087", "skip": 0, "type": "u32"}` (pattern must be unique).
class BytesCodec extends CheatCodec {
  BytesCodec(List<int> data) : _buf = Uint8List.fromList(data);
  final Uint8List _buf;

  (String, int, Endian) _spot(Json ref) {
    final type = '${ref['type'] ?? 'u32'}', size = _sizes[type];
    if (size == null) throw _Missing(type);
    int p;
    if (ref['at'] case final int at) {
      p = at;
    } else {
      final pat = _hex('${ref['after']}');
      final hits = SaveEditor.findBytes(_buf, pat, 2);
      if (hits.length != 1) throw _Missing(ref['after']);
      p = hits.first + pat.length + (ref['skip'] as int? ?? 0);
    }
    if (p < 0 || p + size > _buf.length) throw _Missing(p);
    return (type, p, ref['big'] == true ? Endian.big : Endian.little);
  }

  @override
  num get(Json ref) {
    final (type, p, e) = _spot(ref);
    return _readNumber(_buf, type, p, e);
  }

  @override
  void set(Json ref, num value) {
    final (type, p, e) = _spot(ref);
    _writeNumber(_buf, type, p, value, e);
  }

  @override
  List<int> plain() => _buf;

  @override
  List<int> dumps() => _buf;
}

// ----------------------------------------------------------------------------- one opened save

bool _sameBytes(List<int> a, List<int> b) {
  if (a.length != b.length) return false;
  for (var i = 0; i < a.length; i++) {
    if (a[i] != b[i]) return false;
  }
  return true;
}

/// A save shown in plain words. Backup, changed-on-disk check and safe writing come from the save editor.
class PlainDoc extends SedDocument {
  PlainDoc(String super.path, this.game, super.options, this.opts);

  final Json game;
  Map<String, Object> opts;
  final fields = <String, Json>{};

  /// (field or `cheat:<id>`, before, after); a cheat without fields has the number of repaired places in `after`.
  final edits = <(String, num, num)>[];
  late CheatCodec codec;

  @override
  String get fmt => 'plain';
  @override
  bool get dirty => edits.isNotEmpty;

  String get _name => path!.split(RegExp(r'[\\/]')).last;

  void load(List<int> data) {
    final kind = game['codec'] as String;
    codec = CheatCodec.make(kind, data, _name);
    // packing the untouched save again must give the same content, else we do not understand it
    if (!_sameBytes(CheatCodec.make(kind, codec.dumps(), _name).plain(), codec.plain())) throw SedError('self-check failed');
    fields.clear();
    for (final f in _maps(game['fields'])) {
      num value;
      try {
        value = codec.get((f['ref'] as Map).cast<String, dynamic>());
      } catch (_) {
        continue; // not in this version of the game
      }
      if (value < 0 && f['hide_negative'] == true) continue;
      fields[f['id'] as String] = f;
    }
    if (fields.isEmpty) throw SedError('no known values in this save');
    edits.clear();
  }

  /// One opened save of [game]. Throws SedError when it is not understood completely.
  static PlainDoc open(String path, Json game, {SedOptions? options, Map<String, Object>? opts}) {
    options ??= SedOptions();
    final file = File(path);
    if (file.lengthSync() > options.maxMb * 1024 * 1024) throw SedError('> ${options.maxMb} MB');
    final doc = PlainDoc(path, game, options, opts ?? Map.of(kCheatDefaults));
    List<int> data = file.readAsBytesSync();
    var wrap = '';
    if (const ['document', 'bytes'].contains(game['codec'])) (data, wrap) = SaveEditor.unwrap(data);
    try {
      doc.load(data);
    } on SedError {
      rethrow;
    } catch (e) {
      throw SedError('$e');
    }
    doc
      ..wrap = wrap
      ..stamp = SaveEditor.fileStamp(path);
    return doc;
  }

  Json _ref(String id) => (fields[id]!['ref'] as Map).cast<String, dynamic>();
  String kindOf(String id) => '${fields[id]!['kind'] ?? 'int'}';

  num value(String id) {
    final v = codec.get(_ref(id));
    if (kindOf(id) == 'bits') {
      var n = 0;
      for (var x = v.toInt(); x != 0; x &= x - 1) {
        n++;
      }
      return n;
    }
    return kindOf(id) == 'float' ? v.toDouble() : v;
  }

  (num, num) limits(String id) {
    final f = fields[id]!;
    final max = f['max'] as num;
    return (f['min'] as num? ?? 0, opts['cheats_clamp'] != false ? max : f['hard_max'] as num? ?? max);
  }

  /// Sets one value (throws SedError outside the range). Linked totals move along.
  num setPlain(String id, num want) {
    if (readonly) throw SedError('read-only');
    final (low, high) = limits(id);
    if (!(want >= low && want <= high)) throw SedError('$low–$high');
    final old = value(id);
    if (want == old) return old;
    codec.set(_ref(id), kindOf(id) == 'bits' ? (1 << want.toInt()) - 1 : want);
    if (want > old) {
      for (final ref in _maps(fields[id]!['raise_with'])) {
        codec.set(ref, codec.get(ref) + (want - old)); // e.g. „cookies ever baked“ next to „cookies“
      }
    }
    final now = value(id);
    final at = edits.indexWhere((c) => c.$1 == id);
    final first = at < 0 ? old : edits.removeAt(at).$2;
    if (first != now) edits.add((id, first, now));
    return now;
  }

  /// A quick button: `add`, `mul`, `set` or `max`; the result stays inside the range.
  num change(String id, String op, [num amount = 0]) {
    final (low, high) = limits(id);
    final cur = value(id);
    num want = switch (op) {
      'add' => cur + amount,
      'mul' => cur * amount,
      'max' => fields[id]!['max'] as num,
      _ => amount,
    };
    if (want > high) want = high;
    if (want < low) want = low;
    if (kindOf(id) != 'float') want = want.toInt();
    if (op != 'set' && want < cur) return cur; // already above the range: never take something away
    return setPlain(id, want);
  }

  /// The ready-made cheats that work with this save.
  List<Json> cheats() => [
        for (final c in _maps(game['cheats']))
          if ((_maps(c['set']).isNotEmpty || _maps(c['fill']).isNotEmpty) && _maps(c['set']).every((s) => fields.containsKey(s['field'])))
            c
      ];

  /// Runs a ready-made cheat -> number of changed values.
  int apply(Json cheat) {
    if (readonly) throw SedError('read-only');
    var n = 0;
    for (final s in _maps(cheat['set'])) {
      final id = s['field'] as String, before = value(id);
      if (change(id, '${s['op'] ?? 'set'}', s['value'] as num? ?? 0) != before) n++;
    }
    for (final spec in _maps(cheat['fill'])) {
      final hit = codec.fill(spec);
      n += hit;
      final key = 'cheat:${cheat['id']}';
      if (hit > 0 && !edits.any((c) => c.$1 == key)) edits.add((key, 0, hit));
    }
    return n;
  }

  @override
  List<SedEntry> entries() => [
        for (final id in fields.keys) SedEntry(id, id, value(id), kindOf(id) == 'float' ? 'float' : 'int', id),
      ];

  @override
  void setValue(SedEntry entry, Object? value, String kind) => setPlain(entry.ref as String, value as num);

  @override
  List<int> dumps() => codec.dumps();

  @override
  void afterSave() => edits.clear();

  @override
  String? save({String? backupRoot, int appid = 0, DateTime? now}) {
    final p = path!;
    final original = File(p).readAsBytesSync();
    final want = List.of(codec.plain());
    final made = super.save(backupRoot: backupRoot, appid: appid, now: now);
    if (opts['cheats_verify'] != false) {
      var ok = false;
      try {
        List<int> data = File(p).readAsBytesSync();
        if (wrap.isNotEmpty) data = SaveEditor.unwrap(data).$1;
        ok = _sameBytes(CheatCodec.make(game['codec'] as String, data, _name).plain(), want);
      } catch (_) {}
      if (!ok) {
        SaveEditor.atomicWriteBytes(p, original);
        stamp = SaveEditor.fileStamp(p);
        throw SedError('verify');
      }
    }
    return made;
  }
}

// ----------------------------------------------------------------------------- files of a game

class CheatSlot {
  const CheatSlot(this.path, this.label, this.modified);
  final String path, label;
  final DateTime modified;
}

RegExp _glob(String pattern) =>
    RegExp('^${[for (final c in pattern.split('')) c == '*' ? '.*' : (c == '?' ? '.' : RegExp.escape(c))].join()}\$', dotAll: true);

bool cheatFileMatches(String path, Iterable<String> patterns) {
  final p = '/${path.replaceAll('\\', '/').toLowerCase()}';
  return patterns.any((g) => _glob('*/${g.toLowerCase()}').hasMatch(p));
}

/// Readable name of a save: `Tobias · autosave` instead of `546F62696173/save/autosave/game.sii`.
String cheatSlotLabel(Json game, String path) {
  final parts = path.split(RegExp(r'[\\/]')).where((x) => x.isNotEmpty).toList();
  if (game['codec'] == 'scs' && parts.length >= 4) {
    final profile = parts[parts.length - 4];
    var name = profile;
    if (profile.length.isEven && RegExp(r'^[0-9a-fA-F]+$').hasMatch(profile)) {
      try {
        name = utf8.decode(_hex(profile));
      } catch (_) {}
    }
    return '$name · ${parts[parts.length - 2]}';
  }
  final star = _strings(game['files']).join().contains('*');
  return star && parts.length > 1 ? parts.sublist(parts.length - 2).join('/') : parts.last;
}

/// The save files of [game] among [files] (see [SaveEditor.listFiles] with `listAll`), newest first.
List<CheatSlot> cheatSlots(List<SedFile> files, Json game, {String key = 'files'}) {
  final patterns = _strings(game[key]);
  if (patterns.isEmpty) return const [];
  return [
    for (final f in files)
      if (cheatFileMatches(f.path, patterns)) CheatSlot(f.path, cheatSlotLabel(game, f.path), f.modified)
  ]..sort((a, b) {
      final t = b.modified.compareTo(a.modified);
      return t != 0 ? t : a.label.compareTo(b.label);
    });
}

/// Puts a finished save (e.g. a 100 % save) in place of [target]; the old one is copied first.
String? cheatImportFile(String source, String target, {String? backupRoot, int appid = 0, int keep = 20, DateTime? now}) {
  final data = File(source).readAsBytesSync();
  if (data.isEmpty) throw SedError('empty file');
  if (File(source).resolveSymbolicLinksSync() == (File(target).existsSync() ? File(target).resolveSymbolicLinksSync() : target)) {
    throw SedError('same file');
  }
  if (_starts(data, const [0x50, 0x4B]) || _starts(data, ascii.encode('Rar!')) || _starts(data, const [0x37, 0x7A, 0xBC, 0xAF])) {
    throw SedError('archive');
  }
  String? made;
  if (backupRoot != null && File(target).existsSync()) {
    made = SaveEditor.backupFile(target, backupRoot, appid: appid, keep: keep, now: now);
  }
  SaveEditor.atomicWriteBytes(target, data);
  return made;
}

// ----------------------------------------------------------------------------- list for the window

class CheatRow {
  const CheatRow(this.game, this.appid, {this.inLibrary = false, this.hasSave = false, this.locked = ''});
  final Json game;
  final int appid;
  final bool inLibrary, hasSave;
  final String locked;

  /// `locked` | `values` | `cheats`
  String get offers => locked.isNotEmpty ? 'locked' : (_maps(game['fields']).isNotEmpty ? 'values' : 'cheats');
}

/// Every described game, own ones with a save first.
List<CheatRow> cheatRows(CheatDefinitions defs,
    {Set<int> library = const {}, Set<int> saves = const {}, String query = '', bool onlyLibrary = false}) {
  final words = query.toLowerCase().split(RegExp(r'\s+')).where((w) => w.isNotEmpty);
  final rows = <CheatRow>[];
  for (final g in defs.games) {
    final ids = CheatDefinitions.appids(g);
    final appid = ids.where(saves.contains).firstOrNull ?? ids.where(library.contains).firstOrNull ?? ids.first;
    final mine = ids.any((a) => library.contains(a) || saves.contains(a));
    if (onlyLibrary && !mine) continue;
    final hay = '${'${g['name']}'.toLowerCase()} ${ids.join(' ')}';
    if (!words.every(hay.contains)) continue;
    rows.add(CheatRow(g, appid, inLibrary: mine, hasSave: saves.contains(appid), locked: defs.lockReason(appid)));
  }
  int rank(CheatRow r) => (r.locked.isEmpty ? 0 : 4) + (r.hasSave ? 0 : 2) + (r.inLibrary ? 0 : 1);
  return rows
    ..sort((a, b) {
      final c = rank(a).compareTo(rank(b));
      return c != 0 ? c : '${a.game['name']}'.toLowerCase().compareTo('${b.game['name']}'.toLowerCase());
    });
}

/// Label of a quick button: `+1.000.000`, `×10`, `Max`.
String cheatQuickLabel(Json q, CheatDefinitions defs, [String lang = 'en', bool group = true]) {
  if (q['op'] == 'max') return defs.text('max', lang);
  return {'add': '+', 'mul': '×', 'set': '= '}[q['op']]! + formatNumber(q['value'] as num, lang, group);
}

/// The list shown before saving: `Money: 12.500 → 1.012.500`.
String describeCheatChanges(PlainDoc doc, CheatDefinitions defs, [String lang = 'en', bool group = true]) => [
      for (final (key, old, now) in doc.edits)
        if (key.startsWith('cheat:'))
          '• ${defs.itemText(_maps(doc.game['cheats']).firstWhere((c) => c['id'] == key.substring(6)), 'label', lang, group)} ($now)'
        else
          '• ${defs.text('${doc.fields[key]!['label']}', lang)}: '
              '${formatNumber(old, lang, group)} → ${formatNumber(now, lang, group)}'
    ].join('\n');
