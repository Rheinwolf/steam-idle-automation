import 'dart:async';
import 'dart:io';
import 'dart:math' as math;

import '../models.dart';
import 'debug_log.dart';
import 'licence_texts.dart';
import 'safe_store.dart';

/// `config.json` keys, same names and defaults as `licence.py`.
const Map<String, Object> kLicenceDefaults = {'licence_check': true, 'licence_retry_days': 7};
const kLicenceDaysMin = 1, kLicenceDaysMax = 365;

Map<String, Object> normalizeLicence(Map<dynamic, dynamic> raw) {
  final check = raw['licence_check'];
  final days = num.tryParse('${raw['licence_retry_days'] ?? ''}'.trim().replaceAll(',', '.'));
  return {
    'licence_check': check is bool ? check : true,
    'licence_retry_days': (days != null && days.isFinite ? days.toInt() : kLicenceDefaults['licence_retry_days']! as int)
        .clamp(kLicenceDaysMin, kLicenceDaysMax),
  };
}

typedef Refusal = ({double at, bool licensed});

/// [weekend]: only a free weekend covered the game; otherwise Steam refused it at [since].
typedef LicenceHold = ({bool weekend, double since, double until});

/// Games Steam does not start for this account, because it holds no licence for them (v4.1.8).
///
/// Same rules and the same file (`licence.json`) as Python's `licence.py`, which explains them; both are tested
/// against `tests/fixtures/shared/licence.json`. Nothing is unlocked or bypassed: these games are left alone and
/// come back by themselves once a licence shows up or the waiting time is over.
class Licence {
  static const fileName = 'licence.json';
  static const fileVersion = 1;
  static const noLicence = 'no_licence'; // ptHold / achHold and the worker's status word
  static const soonSeconds = 3600.0; // refused although a package covers the game: ask again soon

  static String _dir = '';
  static String _account = '';
  static Set<int> _licensed = {};
  static Map<int, double> _weekends = {};
  static Map<int, Refusal> _refused = {};
  static final Set<int> _allowed = {}; // tried again on request; until Steam refuses again
  static Map<String, Object> _options = Map.of(kLicenceDefaults);
  static Future<void> _saving = Future.value();

  static Map<String, Object> get options => Map.of(_options);
  static double _clock() => DateTime.now().millisecondsSinceEpoch / 1000;
  static String get _path => '$_dir${Platform.pathSeparator}$fileName';

  /// When the free weekend of a package ends; `null` = an ordinary package.
  static double? weekendEnd(Object? package) {
    final ext = package is Map ? package['extended'] : null;
    if (ext is! Map) return null;
    final end = int.tryParse('${ext['expirytime']}') ?? 0;
    return int.tryParse('${ext['freeweekend']}') == 1 && end > 0 ? end.toDouble() : null;
  }

  static Map<String, Map<int, Refusal>> _decode(Object? raw) {
    final out = <String, Map<int, Refusal>>{};
    final accounts = raw is Map && raw['version'] == fileVersion ? raw['accounts'] : null;
    if (accounts is! Map) return out;
    accounts.forEach((account, rows) {
      if (rows is! Map) return;
      rows.forEach((key, row) {
        final id = int.tryParse('$key');
        final at = row is Map ? row['at'] : null;
        if (id != null && at is num) {
          (out['$account'] ??= {})[id] = (at: at.toDouble(), licensed: (row as Map)['licensed'] == true);
        }
      });
    });
    return out;
  }

  static Future<Map<String, Map<int, Refusal>>> _read() async =>
      _decode(await SafeStore.readJson(_path, expect: (v) => v is Map));

  /// Applies [edit] to what the file says right now: the Python app may have written it meanwhile.
  static Future<void> _change(void Function(Map<int, Refusal> rows) edit) {
    edit(_refused); // counts at once
    if (_dir.isEmpty) return Future.value();
    final path = _path, account = _account;
    return _saving = _saving.then((_) async {
      try {
        await SafeStore.withLock(path, () async {
          final data = _decode(await SafeStore.readJson(path, expect: (v) => v is Map));
          edit(data[account] ??= {});
          await SafeStore.atomicWriteJson(path, {
            'version': fileVersion,
            'accounts': {
              for (final a in data.entries)
                if (a.value.isNotEmpty)
                  a.key: {
                    for (final r in a.value.entries) '${r.key}': {'at': r.value.at, 'licensed': r.value.licensed},
                  },
            },
          }, keepBackup: false);
        });
      } catch (e) {
        DebugLogger.instance.warn('lib', '$fileName not saved: ${e.runtimeType}');
      }
    });
  }

  /// Everything asked for so far is in the file.
  static Future<void> flush() => _saving;

  /// The packages of this account; called with every library load. [licensed]: AppIDs with an ordinary package,
  /// [weekends]: AppID -> end, covered by free weekends only.
  static Future<void> setLibrary(String dir, String account, Set<int> licensed, Map<int, double> weekends) async {
    await _saving;
    if (account != _account) _allowed.clear();
    _dir = dir;
    _account = account;
    _licensed = licensed;
    _weekends = weekends;
    _refused = dir.isEmpty ? {} : (await _read())[account] ?? {};
    final bought = {
      for (final e in _refused.entries)
        if (!e.value.licensed && licensed.contains(e.key)) e.key,
    };
    if (bought.isNotEmpty) await _change((rows) => rows.removeWhere((id, _) => bought.contains(id)));
  }

  static void configure(Map<String, Object> options) => _options = normalizeLicence(options);

  static LicenceHold? _of(int appid) {
    if (_options['licence_check'] != true || _allowed.contains(appid)) return null;
    final end = _weekends[appid];
    if (end != null) return (weekend: true, since: end, until: double.infinity);
    final r = _refused[appid];
    if (r == null) return null;
    final wait = r.licensed ? soonSeconds : (_options['licence_retry_days']! as int) * 86400.0;
    return (weekend: false, since: r.at, until: r.at + wait);
  }

  /// Why this game is left out at the moment. Games borrowed from the family have their own rules.
  static LicenceHold? hold(PreviewGame g, {double? now}) {
    final found = g.isFamily ? null : _of(g.appid);
    final stamp = now ?? _clock();
    return found != null && found.since <= stamp && stamp < found.until ? found : null;
  }

  static String held(PreviewGame g, {double? now}) => hold(g, now: now) == null ? '' : noLicence;

  /// Steam turned this game away; `true` = it is left out from now on.
  static bool noteRefused(PreviewGame g, {double? now}) {
    if (g.isFamily || _options['licence_check'] != true) return false;
    final Refusal row = (at: now ?? _clock(), licensed: _licensed.contains(g.appid));
    _allowed.remove(g.appid);
    unawaited(_change((rows) => rows[g.appid] = row));
    g.ptHold = g.achHold = noLicence;
    DebugLogger.instance
        .info('lib', '[${g.appid}] ${g.name}: Steam refuses it (package known: ${row.licensed}), left out');
    return true;
  }

  /// Asked for by hand: forget the refusal and let these games run once more.
  static void retry(Iterable<PreviewGame> games) {
    final ids = <int>{};
    for (final g in games) {
      ids.add(g.appid);
      if (g.ptHold == noLicence) g.ptHold = '';
      if (g.achHold == noLicence) g.achHold = '';
    }
    _allowed.addAll(ids);
    if (ids.any(_refused.containsKey)) unawaited(_change((rows) => rows.removeWhere((id, _) => ids.contains(id))));
  }

  /// Forgets everything in memory (another account, tests).
  static void reset() {
    _dir = _account = '';
    _licensed = {};
    _weekends = {};
    _refused = {};
    _allowed.clear();
    _options = Map.of(kLicenceDefaults);
  }

  // -- texts ---------------------------------------------------------------------------------
  static String _day(double stamp) =>
      DateTime.fromMillisecondsSinceEpoch((stamp * 1000).round()).toString().substring(0, 10);

  static String tip(PreviewGame g, {double? now}) {
    final found = hold(g, now: now);
    if (found == null) return '';
    return found.weekend
        ? licT('lic_tip_weekend', {'date': _day(found.since)})
        : licT('lic_tip_refused', {'date': _day(found.since), 'next': _day(found.until)});
  }

  /// One line for the log after loading; "" when nothing is left out.
  static String statusLine(Iterable<PreviewGame> games, {int names = 5}) {
    final out = [for (final g in games) if (held(g).isNotEmpty) g.name]
      ..sort((a, b) => a.toLowerCase().compareTo(b.toLowerCase()));
    if (out.isEmpty) return '';
    return licT('lic_log', {
      'count': out.length,
      'names': out.sublist(0, math.min(names, out.length)).join(', ') + (out.length > names ? ' …' : ''),
    });
  }
}
