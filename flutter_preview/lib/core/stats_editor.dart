import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;
import 'dart:typed_data';

import 'readable_json.dart';

/// Stats editor (B): read and change a game's numeric Steam stats ("Kills: 1000").
///
/// Same rules as Python `stats_editor.py`: stat definitions come from Steam's
/// schema cache, the worker (`--list-stats` / `--set-stat` / `--reset-stats`)
/// prints `STAT_*` lines, [StatsEditor.plan] checks the wanted values against
/// the options (every safety net can be switched off, defaults = recommended)
/// and backups of the old values put everything back with one click.

const kStatInt = 'int';
const kStatFloat = 'float';
const kStatAvgRate = 'avgrate';
const kStatKinds = [kStatInt, kStatFloat, kStatAvgRate];
const kStatsConfirmModes = ['always', 'warnings', 'never'];
const kAchvFilters = ['all', 'unlocked', 'locked'];

/// Option defaults (= recommended values); keys are the config.json names.
const Map<String, Object> kStatsEditorDefaults = {
  'stats_editor_enabled': true,
  'stats_confirm': 'always',
  'stats_respect_limits': true,
  'stats_respect_increment_only': true,
  'stats_respect_max_change': true,
  'stats_edit_protected': false,
  'stats_show_protected': true,
  'stats_show_avgrate': true,
  'stats_warn_percent': 1000.0,
  'stats_warn_absolute': 1000000.0,
  'stats_backup': true,
  'stats_backup_keep': 20,
  'stats_reset_enabled': false,
  'stats_reset_achievements_too': false,
  'stats_save_wait_seconds': 5,
  'stats_float_decimals': 2,
  'achv_confirm': true,
  'achv_fetch_percent': true,
  'achv_default_filter': 'all',
  'achv_allow_protected': false,
};

const int _int32Min = -2147483648;
const int _int32Max = 2147483647;

class StatDef {
  StatDef({
    required this.name,
    required this.display,
    required this.kind,
    this.defaultValue = 0,
    this.min,
    this.max,
    this.maxChange = 0,
    this.incrementOnly = false,
    this.protectedStat = false,
  });
  final String name;
  final String display;
  final String kind;
  final double defaultValue;
  final double? min;
  final double? max;
  final double maxChange;
  final bool incrementOnly;
  final bool protectedStat;
}

class StatRow {
  StatRow({
    required this.name,
    required this.display,
    required this.kind,
    this.value,
    this.defaultValue = 0,
    this.min,
    this.max,
    this.maxChange = 0,
    this.incrementOnly = false,
    this.protectedStat = false,
  });
  final String name;
  final String display;
  final String kind;
  double? value;
  final double defaultValue;
  final double? min;
  final double? max;
  final double maxChange;
  final bool incrementOnly;
  final bool protectedStat;

  bool get editableKind => kind == kStatInt || kind == kStatFloat;

  static StatRow fromJson(Map<String, dynamic> j) {
    final kind = '${j['kind'] ?? kStatInt}';
    return StatRow(
      name: '${j['name'] ?? ''}',
      display: '${j['display'] ?? j['name'] ?? ''}',
      kind: kStatKinds.contains(kind) ? kind : kStatInt,
      value: (j['ok'] ?? true) == true ? StatsEditor.toNum(j['value']) : null,
      defaultValue: StatsEditor.toNum(j['default']) ?? 0,
      min: StatsEditor.toNum(j['min']),
      max: StatsEditor.toNum(j['max']),
      maxChange: StatsEditor.toNum(j['max_change']) ?? 0,
      incrementOnly: j['increment_only'] == true,
      protectedStat: j['protected'] == true,
    );
  }
}

class PlannedChange {
  PlannedChange(this.name, this.display, this.kind, this.oldValue, this.newValue,
      [this.verdict = 'ok', List<String>? reasons])
      : reasons = reasons ?? [];
  final String name;
  final String display;
  final String kind;
  final double? oldValue;
  final double newValue;
  String verdict; // ok | warn | block
  List<String> reasons;
}

class StatsWorkerResult {
  StatsWorkerResult(this.rows, this.changes, this.listed, [this.reset = '', this.error = '']);
  final List<StatRow> rows;
  final List<(String, String)> changes;
  final bool listed;
  String reset;
  String error;
}

class StatsBackup {
  StatsBackup(this.path, this.time, this.reason, this.values);
  final String path;
  final int time;
  final String reason;
  final Map<String, (String, double)> values;
}

class StatsEditor {
  StatsEditor._();

  // -- options --------------------------------------------------------------------------
  static Map<String, Object> normalizeOptions(Map<String, dynamic> raw) {
    final out = <String, Object>{};
    kStatsEditorDefaults.forEach((key, def) {
      final v = raw[key];
      if (def is bool) {
        out[key] = v is bool ? v : (v == null ? def : ['1', 'true', 'yes', 'on'].contains('$v'.toLowerCase()));
      } else if (def is int) {
        out[key] = v is num ? v.toInt() : (int.tryParse('$v') ?? double.tryParse('$v')?.toInt() ?? def);
      } else if (def is double) {
        final d = v is num ? v.toDouble() : double.tryParse('$v');
        out[key] = d != null && d.isFinite ? d : def;
      } else {
        out[key] = v == null ? def : '$v';
      }
    });
    if (!kStatsConfirmModes.contains(out['stats_confirm'])) out['stats_confirm'] = 'always';
    if (!kAchvFilters.contains(out['achv_default_filter'])) out['achv_default_filter'] = 'all';
    out['stats_warn_percent'] = math.max(0.0, out['stats_warn_percent'] as double);
    out['stats_warn_absolute'] = math.max(0.0, out['stats_warn_absolute'] as double);
    out['stats_backup_keep'] = (out['stats_backup_keep'] as int).clamp(0, 1000);
    out['stats_save_wait_seconds'] = (out['stats_save_wait_seconds'] as int).clamp(1, 120);
    out['stats_float_decimals'] = (out['stats_float_decimals'] as int).clamp(0, 6);
    return out;
  }

  // -- numbers --------------------------------------------------------------------------
  static double? toNum(Object? v) {
    double? d;
    if (v is num) {
      d = v.toDouble();
    } else if (v is String) {
      d = double.tryParse(v.trim());
    }
    return d != null && d.isFinite ? d : null;
  }

  static String formatValue(double? v, String kind, [int decimals = 2]) {
    if (v == null) return '?';
    if (kind == kStatInt) return '${v.toInt()}';
    return v.toStringAsFixed(math.max(0, decimals));
  }

  /// User input -> number (1.5, 1,5 and 1 000 work; ints must be whole). null = invalid.
  static double? parseValue(String text, String kind) {
    var c = text.trim().replaceAll('\u00a0', '').replaceAll(' ', '').replaceAll('_', '');
    if (c.isEmpty) return null;
    c = c.contains(',') && !c.contains('.') ? c.replaceAll(',', '.') : c.replaceAll(',', '');
    final v = double.tryParse(c);
    if (v == null || !v.isFinite) return null;
    if (kind == kStatInt) {
      if (v != v.truncateToDouble() || v < _int32Min || v > _int32Max) return null;
      return v.truncateToDouble();
    }
    return v;
  }

  // -- schema ---------------------------------------------------------------------------
  static String? _kind(Map<String, dynamic> sdef) {
    final raw = sdef['type'];
    const words = {'int': kStatInt, 'integer': kStatInt, 'float': kStatFloat, 'avgrate': kStatAvgRate,
      'averagerate': kStatAvgRate};
    const numbers = {1: kStatInt, 2: kStatFloat, 3: kStatAvgRate};
    if (raw is String) {
      final w = raw.trim().toLowerCase();
      if (words.containsKey(w)) return words[w];
      final n = int.tryParse(w);
      return n == null ? null : numbers[n];
    }
    for (final k in const ['type_int', 'type']) {
      final v = sdef[k];
      if (v is int) return numbers[v];
    }
    return null;
  }

  static bool _flag(Object? v) {
    if (v is String) return ['1', 'true', 'yes'].contains(v.trim().toLowerCase());
    if (v is num) return v != 0;
    return false;
  }

  static String _localized(Object? node, String language, String fallback) {
    if (node is String) return node.isEmpty ? fallback : node;
    if (node is Map) {
      for (final k in [language.toLowerCase(), 'english']) {
        final v = node[k];
        if (v is String && v.isNotEmpty) return v;
      }
      for (final v in node.values) {
        if (v is String && v.isNotEmpty) return v;
      }
    }
    return fallback;
  }

  /// Every numeric stat (int, float, average rate) of a `UserGameStatsSchema` blob.
  static List<StatDef> parseSchema(Uint8List bytes, int appid, [String language = 'english']) {
    final Map<String, dynamic> kv;
    try {
      kv = _parse(bytes, ByteData.sublistView(bytes), 0).$1;
    } catch (_) {
      return const [];
    }
    final rootAny = kv['$appid'] ?? (kv.isNotEmpty ? kv.values.first : null);
    final root = rootAny is Map<String, dynamic> ? rootAny : const <String, dynamic>{};
    final block = root['stats'];
    final out = <StatDef>[];
    if (block is! Map<String, dynamic>) return out;
    for (final sdef in block.values) {
      if (sdef is! Map<String, dynamic>) continue;
      final kind = _kind(sdef);
      final name = '${sdef['name'] ?? ''}'.trim();
      if (kind == null || name.isEmpty) continue;
      final display = sdef['display'];
      final perm = (toNum(sdef['permission']) ?? 0).toInt();
      out.add(StatDef(
        name: name,
        display: _localized(display is Map ? display['name'] : null, language, name),
        kind: kind,
        defaultValue: toNum(sdef['default']) ?? 0,
        min: toNum(sdef['min']),
        max: toNum(sdef['max']),
        maxChange: (toNum(sdef['maxchange']) ?? 0).abs(),
        incrementOnly: _flag(sdef['incrementonly']),
        protectedStat: perm & 2 != 0,
      ));
    }
    return out;
  }

  static List<StatDef> readSchemaSync(Directory steamDir, int appid, [String language = 'english']) {
    try {
      final sep = Platform.pathSeparator;
      final f = File('${steamDir.path}${sep}appcache${sep}stats${sep}UserGameStatsSchema_$appid.bin');
      if (!f.existsSync()) return const [];
      return parseSchema(f.readAsBytesSync(), appid, language);
    } catch (_) {
      return const [];
    }
  }

  // Binary-KV reader that keeps strings, ints and floats (keys lower-cased).
  static (Map<String, dynamic>, int) _parse(Uint8List b, ByteData bd, int pos) {
    final out = <String, dynamic>{};
    while (pos < b.length) {
      final type = b[pos++];
      if (type == 0x08 || type == 0x0B) return (out, pos);
      final k = _cstr(b, pos);
      final key = k.$1.toLowerCase();
      pos = k.$2;
      switch (type) {
        case 0x00:
          final c = _parse(b, bd, pos);
          out[key] = c.$1;
          pos = c.$2;
        case 0x01:
          final s = _cstr(b, pos);
          out[key] = s.$1;
          pos = s.$2;
        case 0x02:
          out[key] = bd.getInt32(pos, Endian.little);
          pos += 4;
        case 0x03:
          out[key] = bd.getFloat32(pos, Endian.little);
          pos += 4;
        case 0x04:
        case 0x06:
          out[key] = bd.getUint32(pos, Endian.little);
          pos += 4;
        case 0x05:
          while (pos + 1 < b.length && !(b[pos] == 0 && b[pos + 1] == 0)) {
            pos += 2;
          }
          pos += 2;
        case 0x07:
        case 0x0A:
          pos += 8;
        default:
          throw const FormatException('unsupported binary VDF field');
      }
    }
    return (out, pos);
  }

  static (String, int) _cstr(Uint8List b, int start) {
    var end = start;
    while (end < b.length && b[end] != 0) {
      end++;
    }
    return (utf8.decode(b.sublist(start, end), allowMalformed: true), end < b.length ? end + 1 : end);
  }

  // -- view -----------------------------------------------------------------------------
  static List<StatRow> visibleRows(List<StatRow> rows, Map<String, Object> opts,
      {String needle = '', String show = 'all', Map<String, double> pending = const {}}) {
    final n = needle.trim().toLowerCase();
    return [
      for (final r in rows)
        if (!(r.protectedStat && opts['stats_show_protected'] == false) &&
            !(r.kind == kStatAvgRate && opts['stats_show_avgrate'] == false) &&
            !(show == 'changed' && !pending.containsKey(r.name)) &&
            !(show == 'nondefault' && (r.value == null || r.value == r.defaultValue)) &&
            (n.isEmpty || '${r.display} ${r.name}'.toLowerCase().contains(n)))
          r
    ];
  }

  /// Why a row cannot be edited ('' = editable): avgrate or protected (unless allowed).
  static String readonlyReason(StatRow r, Map<String, Object> opts) {
    if (r.kind == kStatAvgRate) return 'avgrate';
    if (r.protectedStat && opts['stats_edit_protected'] != true) return 'protected';
    return '';
  }

  // -- planning -------------------------------------------------------------------------
  static List<PlannedChange> plan(List<StatRow> rows, Map<String, double> pending, Map<String, Object> opts) {
    final byName = {for (final r in rows) r.name: r};
    final out = <PlannedChange>[];
    pending.forEach((name, value) {
      final row = byName[name];
      if (row == null) {
        out.add(PlannedChange(name, name, kStatInt, null, value, 'block', ['unknown']));
        return;
      }
      final block = <String>[];
      final warn = <String>[];
      if (row.kind == kStatAvgRate) block.add('avgrate');
      if (row.protectedStat) (opts['stats_edit_protected'] == true ? warn : block).add('protected');
      if (opts['stats_respect_limits'] != false) {
        if (row.min != null && value < row.min!) block.add('below_min');
        if (row.max != null && value > row.max!) block.add('above_max');
      }
      if (row.kind == kStatInt && (value < _int32Min || value > _int32Max)) {
        block.add(value > 0 ? 'above_max' : 'below_min');
      }
      final old = row.value;
      if (old != null) {
        if (old == value) block.add('unchanged');
        if (row.incrementOnly && value < old) {
          (opts['stats_respect_increment_only'] != false ? block : warn).add('increment_only');
        }
        final diff = (value - old).abs();
        if (row.maxChange > 0 && diff > row.maxChange && opts['stats_respect_max_change'] != false) {
          warn.add('max_change');
        }
        final pct = (opts['stats_warn_percent'] as num?)?.toDouble() ?? 0;
        if (pct > 0 && diff > 0 && (old == 0 || diff / old.abs() * 100.0 > pct)) warn.add('big_percent');
        final abs = (opts['stats_warn_absolute'] as num?)?.toDouble() ?? 0;
        if (abs > 0 && diff > abs) warn.add('big_absolute');
      }
      final change = PlannedChange(name, row.display, row.kind, old, value);
      if (block.isNotEmpty) {
        change
          ..verdict = 'block'
          ..reasons = [...block, ...warn];
      } else if (warn.isNotEmpty) {
        change
          ..verdict = 'warn'
          ..reasons = warn;
      }
      out.add(change);
    });
    return out;
  }

  static List<PlannedChange> sendable(List<PlannedChange> plan) => [for (final p in plan) if (p.verdict != 'block') p];

  static bool needsConfirm(List<PlannedChange> plan, Map<String, Object> opts) {
    final good = sendable(plan);
    final mode = opts['stats_confirm'];
    if (good.isEmpty || mode == 'never') return false;
    if (mode == 'warnings') return good.any((p) => p.verdict == 'warn');
    return true;
  }

  static List<String> setStatArgs(List<PlannedChange> plan) => [
        for (final p in sendable(plan)) ...[
          '--set-stat',
          p.kind == kStatInt ? '${p.name}=i:${p.newValue.toInt()}' : '${p.name}=f:${p.newValue}',
        ]
      ];

  static final _setRe = RegExp(r'^([^=\s]+)=([if]):(.+)$');

  /// `NAME=i:123` -> (NAME, int, 123); null when malformed.
  static (String, String, double)? parseSetStat(String text) {
    final m = _setRe.firstMatch(text.trim());
    if (m == null) return null;
    final kind = m.group(2) == 'i' ? kStatInt : kStatFloat;
    final v = parseValue(m.group(3)!, kind);
    return v == null ? null : (m.group(1)!, kind, v);
  }

  // -- worker ---------------------------------------------------------------------------
  static String _payload(String line) {
    final l = line.trim();
    if (l.startsWith('[') && l.contains('] ')) return l.substring(l.indexOf('] ') + 2);
    return l;
  }

  static StatsWorkerResult parseWorkerOutput(Iterable<String> lines) {
    final rows = <StatRow>[];
    final changes = <(String, String)>[];
    var listed = false;
    var reset = '';
    var error = '';
    for (final raw in lines) {
      final line = _payload(raw);
      if (line.startsWith('STAT_ITEM ')) {
        try {
          final data = jsonDecode(line.substring(10));
          if (data is Map<String, dynamic> && '${data['name'] ?? ''}'.isNotEmpty) rows.add(StatRow.fromJson(data));
        } catch (_) {}
      } else if (line.startsWith('STAT_LIST_DONE')) {
        listed = true;
      } else if (line.startsWith('STAT_SET ') && !line.startsWith('STAT_SET_DONE')) {
        final parts = line.split(' ');
        if (parts.length >= 3) changes.add((parts.sublist(2).join(' '), parts[1]));
      } else if (line.startsWith('STAT_RESET ')) {
        reset = line.substring(11).trim();
      } else if (line.startsWith('STATUS error')) {
        error = line.substring(12).trim();
      } else if (line.startsWith('ERROR ')) {
        error = line.substring(6).trim();
      }
    }
    return StatsWorkerResult(rows, changes, listed, reset, error);
  }

  static List<String> workerArgs({
    required int appid,
    required String dllPath,
    bool listAll = false,
    List<PlannedChange> plan = const [],
    bool reset = false,
    bool resetAchievements = false,
    int saveWait = 5,
    String steamPath = '',
  }) {
    final changes = setStatArgs(plan);
    return [
      '--appid',
      '$appid',
      '--dll',
      dllPath,
      if (listAll) '--list-stats',
      ...changes,
      if (reset) '--reset-stats',
      if (reset && resetAchievements) '--reset-achievements-too',
      if (reset || changes.isNotEmpty) ...['--save-wait', '$saveWait'],
      if (steamPath.trim().isNotEmpty) ...['--steam-path', steamPath.trim()],
    ];
  }

  static Future<StatsWorkerResult> runWorker({
    required String workerExe,
    required int appid,
    required String dllPath,
    bool listAll = false,
    List<PlannedChange> plan = const [],
    bool reset = false,
    bool resetAchievements = false,
    int saveWait = 5,
    String steamPath = '',
    Duration timeout = const Duration(seconds: 180),
  }) async {
    final env = Map<String, String>.from(Platform.environment);
    env['SteamAppId'] = '$appid';
    env.remove('SteamOverlayGameId');
    try {
      final res = await Process.run(
        workerExe,
        workerArgs(
            appid: appid,
            dllPath: dllPath,
            listAll: listAll,
            plan: plan,
            reset: reset,
            resetAchievements: resetAchievements,
            saveWait: saveWait,
            steamPath: steamPath),
        environment: env,
        stdoutEncoding: const Utf8Codec(allowMalformed: true),
      ).timeout(timeout);
      final parsed = parseWorkerOutput(const LineSplitter().convert('${res.stdout}'));
      if (parsed.error.isEmpty && res.exitCode != 0) parsed.error = 'exit=${res.exitCode}';
      return parsed;
    } catch (e) {
      return StatsWorkerResult(const [], const [], false, '', '$e');
    }
  }

  // -- backups --------------------------------------------------------------------------
  static Directory backupDir(String dataDir, int appid) {
    final sep = Platform.pathSeparator;
    return Directory('$dataDir${sep}stats_backups$sep$appid');
  }

  static String _two(int v) => v.toString().padLeft(2, '0');

  static Future<String?> saveBackup(String dataDir, int appid, String game, List<StatRow> rows,
      {int keep = 20, String reason = 'edit', DateTime? now}) async {
    final values = <String, Object>{
      for (final r in rows)
        if (r.value != null) r.name: {'kind': r.kind, 'value': r.value}
    };
    if (values.isEmpty) return null;
    final when = now ?? DateTime.now();
    final dir = backupDir(dataDir, appid);
    await dir.create(recursive: true);
    final stem = '${when.year}${_two(when.month)}${_two(when.day)}-'
        '${_two(when.hour)}${_two(when.minute)}${_two(when.second)}';
    final sep = Platform.pathSeparator;
    var path = '${dir.path}$sep$stem.json';
    var n = 1;
    while (File(path).existsSync()) {
      n++;
      path = '${dir.path}$sep$stem-$n.json';
    }
    // plain Dart on purpose (the worker builds this file without Flutter): write a temp file, then rename
    final tmp = File('$path.tmp');
    await tmp.writeAsString(readableJson({
      'appid': appid,
      'game': game,
      'reason': reason,
      'stats': values,
      'time': when.millisecondsSinceEpoch ~/ 1000,
    }), flush: true);
    await tmp.rename(path);
    if (keep > 0) {
      final all = await listBackups(dataDir, appid);
      for (final old in all.skip(keep)) {
        try {
          await File(old.path).delete();
        } catch (_) {}
      }
    }
    return path;
  }

  /// Backups of one game, newest first.
  static Future<List<StatsBackup>> listBackups(String dataDir, int appid) async {
    final dir = backupDir(dataDir, appid);
    final out = <StatsBackup>[];
    if (!await dir.exists()) return out;
    await for (final ent in dir.list(followLinks: false)) {
      if (ent is! File || !ent.path.endsWith('.json')) continue;
      try {
        final data = jsonDecode(await ent.readAsString());
        if (data is! Map || data['stats'] is! Map) continue;
        final values = <String, (String, double)>{};
        (data['stats'] as Map).forEach((name, item) {
          if (item is! Map) return;
          final v = toNum(item['value']);
          final kind = '${item['kind'] ?? kStatInt}';
          if (v != null && (kind == kStatInt || kind == kStatFloat)) values['$name'] = (kind, v);
        });
        out.add(StatsBackup(ent.path, (toNum(data['time']) ?? 0).toInt(), '${data['reason'] ?? ''}', values));
      } catch (_) {}
    }
    out.sort((a, b) {
      final c = b.time.compareTo(a.time);
      return c != 0 ? c : b.path.compareTo(a.path);
    });
    return out;
  }

  static Map<String, double> pendingFromBackup(List<StatRow> rows, StatsBackup b) => {
        for (final r in rows)
          if (r.editableKind && b.values.containsKey(r.name) && r.value != b.values[r.name]!.$2)
            r.name: b.values[r.name]!.$2
      };
}
