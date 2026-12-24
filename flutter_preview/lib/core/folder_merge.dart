import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;

import 'package:sqlite3/sqlite3.dart';

import 'account_switch.dart';
import 'cache_dir.dart';
import 'cache_store.dart';
import 'folder_defaults.dart';
import 'folder_move.dart';
import 'limit_watch.dart' show kLimitRoomKey;
import 'play_history.dart';
import 'safe_store.dart';
import 'secret_box.dart';

/// v4.5.8: connects a folder the program used before and puts both sides together.
///
/// After Windows was installed again the old folder still lies on another drive, and the fresh program has made a few
/// files of its own. Same rules as `folder_merge.py` in the Python app, both are held to
/// `tests/fixtures/shared/folder_merge_vectors.json`: lists are united, hours never add up, a secret this PC cannot open
/// gives way to the one typed in just now, another account's lists go to that account's drawer, databases are merged row
/// by row. The old version of every changed list is kept first, and every rule gives the same answer when it runs twice.
const String kPreferOld = 'old', kPreferNew = 'new';
const List<String> kConnectSettings = [kPreferOld, kPreferNew];
const String kBeforeMerge = '_before_merge';

const String _config = 'config.json', _cacheDb = 'steam_cache.db', _picturesDb = 'store_pictures.db';
const String _login = 'steam_login_profile', _accounts = 'accounts';
const List<String> _tls = ['remote_tls_cert.pem', 'remote_tls_key.pem', 'remote_tls.json'];

/// What the program noted about itself on this PC; the same notes from another Windows mean nothing.
final RegExp _here = RegExp(
    r'^(?:resume|rgb_restore|phone_push|update_(?:auto|watch|handoff|leftovers)_(?:python|flutter)|version_back_(?:python|flutter))\.json$');
const List<String> _paths = ['cache_dir', 'spic_folder', 'spic_place', 'savegame_dir', 'shots_backup_dir', 'log_dir'];
const List<String> _thisPc = ['autostart'];
final Map<String, String> _accountFiles = {
  for (final e in kAccPartFiles.entries) for (final name in e.value) name: e.key,
};

final String _sep = Platform.pathSeparator;
String _join(String a, String b) => a.endsWith(_sep) ? '$a$b' : '$a$_sep$b';
String _os(String rel) => rel.replaceAll('/', _sep);

// -- reading -------------------------------------------------------------------------------------------
/// The JSON of a file, or of its backup when it is damaged. Null: neither can be read.
Object? readJsonFile(String path) {
  for (final name in [path, '$path${SafeStore.backupSuffix}']) {
    try {
      return jsonDecode(File(name).readAsStringSync());
    } on FileSystemException {
      continue;
    } on FormatException {
      continue;
    }
  }
  return null;
}

Map<String, Object?> _map(Object? v) => v is Map ? {for (final e in v.entries) '${e.key}': e.value} : {};
List<Object?> _list(Object? v) => v is List ? v : const [];
num _number(Object? v) => v is num ? v : 0;
num _max(Object? a, Object? b) => math.max(_number(a), _number(b));

List<int> _ids(List<Object?> lists) => ({
      for (final values in lists)
        for (final x in _list(values))
          if (RegExp(r'^\d+$').hasMatch('$x')) int.parse('$x'),
    }.toList()
      ..sort());

/// All rows of both lists once, in their order.
List<Object?> _rows(Object? a, Object? b) {
  final seen = <String>{};
  return [for (final row in [..._list(a), ..._list(b)]) if (seen.add(CacheStore.dumps(row))) row];
}

/// Dart's own sort may swap equals; the place decides then.
List<Object?> _byTime(List<Object?> rows, String key) {
  final at = [for (var i = 0; i < rows.length; i++) (i, _number(_map(rows[i])[key]))]
    ..sort((a, b) => a.$2 != b.$2 ? a.$2.compareTo(b.$2) : a.$1.compareTo(b.$1));
  return [for (final (i, _) in at) rows[i]];
}

Map<String, Object?> _each(Object? a, Object? b, Object? Function(Object? a, Object? b) both) {
  final x = _map(a), y = _map(b);
  return {
    for (final k in {...x.keys, ...y.keys})
      k: !y.containsKey(k) ? x[k] : !x.containsKey(k) ? y[k] : both(x[k], y[k]),
  };
}

// -- one JSON file: (theirs, ours, ours is the newer file) -> both -----------------------------------------
/// Maps are united level by level; what both have comes from the newer file.
Object? _deep(Object? theirs, Object? ours, bool newer) =>
    theirs is Map && ours is Map ? _each(theirs, ours, (a, b) => _deep(a, b, newer)) : (newer ? ours : theirs);

Map<String, Object?> _claimed(Map<String, Object?> a, Map<String, Object?> b, bool newer) => {
      ..._map(_deep(a, b, newer)),
      for (final k in const ['subids', 'appids']) k: _ids([a[k], b[k]]),
      'skipped': _each(a['skipped'], b['skipped'],
          (x, y) => _number(_map(y)['timestamp']) >= _number(_map(x)['timestamp']) ? y : x),
      'activations': {for (final x in [..._list(a['activations']), ..._list(b['activations'])]) _number(x).toDouble()}.toList()
        ..sort(),
      'fail_counts': _each(a['fail_counts'], b['fail_counts'], _max),
      'playtests': _each(a['playtests'], b['playtests'], (x, y) => _number(_map(y)['time']) >= _number(_map(x)['time']) ? y : x),
    };

/// What was learned about durations. Never added up: the side that saw more counts.
Map<String, Object?> _eta(Map<String, Object?> a, Map<String, Object?> b, bool newer) {
  final out = _map(_deep(a, b, newer));
  void take(List<String> keys, String by) {
    final better = _number(b[by]) > _number(a[by]) ? b : a;
    for (final k in keys) {
      if (better.containsKey(k)) out[k] = better[k];
    }
  }

  take(const ['playtime_planned_sec', 'playtime_actual_sec'], 'playtime_planned_sec');
  take(const ['ach_games_done', 'ach_overhead_sec', 'ach_unlocked_observed', 'ach_fit'], 'ach_games_done');
  final hours = <int, Map<String, Object?>>{};
  for (final row in [..._list(a['free_buckets']), ..._list(b['free_buckets'])]) {
    final hour = _number(_map(row)['hour_ts']).toInt();
    hours[hour] = _each(hours[hour], row, _max);
  }
  out['free_buckets'] = [for (final h in hours.keys.toList()..sort()) hours[h]];
  out['activity'] = _each(a['activity'], b['activity'], _max);
  return out;
}

Map<String, Object?> _freeWatch(Map<String, Object?> a, Map<String, Object?> b, bool newer) => {
      ..._map(_deep(a, b, newer)),
      'last_check': _max(a['last_check'], b['last_check']),
      'seen': _rows(a['seen'], b['seen']),
      'history': _rows(a['history'], b['history']),
    };

/// `number` is a place in Steam's list of changes: the head comes whole from the side that is further.
Map<String, Object?> _freeLive(Map<String, Object?> a, Map<String, Object?> b, bool newer) {
  final (ahead, behind) = _number(b['number']) >= _number(a['number']) ? (b, a) : (a, b);
  final waiting = {
    for (final r in [..._list(behind['waiting']), ..._list(ahead['waiting'])]) if (r is List && r.isNotEmpty) '${r.first}': r,
  };
  final finds = {for (final r in [..._list(behind['finds']), ..._list(ahead['finds'])]) if (r is Map) '${r['subid']}': r};
  return {...behind, ...ahead, 'waiting': waiting.values.toList(), 'finds': finds.values.toList()};
}

Map<String, Object?> _licence(Map<String, Object?> a, Map<String, Object?> b, bool newer) => {
      ..._map(_deep(a, b, newer)),
      'accounts': _each(
          a['accounts'],
          b['accounts'],
          (x, y) => _each(x, y, (p, q) => _number(_map(q)['at']) > _number(_map(p)['at']) ? q : p)),
    };

Map<String, Object?> _ranks(Map<String, Object?> a, Map<String, Object?> b, bool newer) {
  final out = _map(_deep(a, b, newer));
  for (final MapEntry(key: account, value: have) in out.entries.toList()) {
    final x = _map(_map(a[account])['ladder']), y = _map(_map(b[account])['ladder']);
    if (have is! Map || (x.isEmpty && y.isEmpty)) continue;
    out[account] = {..._map(have), 'ladder': _number(y['at']) > _number(x['at']) ? y : x}; // never half of two looks
  }
  return out;
}

Map<String, Object?> _told(Map<String, Object?> a, Map<String, Object?> b, bool newer) =>
    {..._map(_deep(a, b, newer)), 'told': _each(a['told'], b['told'], _max)};

/// Both versions of the file [name] in one. [newer]: ours was written last.
Object? mergeJson(String name, Object? theirs, Object? ours, bool newer) {
  if (theirs == null || ours == null) return theirs ?? ours;
  if (theirs is List && ours is List) {
    return switch (name) {
      'done.json' || 'achievements_done.json' => _ids([theirs, ours]),
      'keys_redeemed.json' => _byTime(_rows(theirs, ours), 'time'),
      _ => newer ? ours : theirs,
    };
  }
  if (theirs is! Map || ours is! Map) return newer ? ours : theirs;
  final a = _map(theirs), b = _map(ours), va = a['version'], vb = b['version'];
  if (va is int && vb is int && va != vb) return vb > va ? ours : theirs; // another layout: do not mix the two
  if (RegExp(r'^play_history_\d{4}\.json$').hasMatch(name)) return PlayHistory.combine(theirs, ours);
  return switch (name) {
    'claimed_free.json' => _claimed(a, b, newer),
    'free_watch.json' => _freeWatch(a, b, newer),
    'free_live.json' => _freeLive(a, b, newer),
    'eta_stats.json' => _eta(a, b, newer),
    'first_seen.json' => {
        ..._map(_deep(a, b, newer)),
        'apps': _each(a['apps'], b['apps'], (x, y) => math.min(_number(x), _number(y))),
      },
    'own_games.json' => _each(a, b, _max),
    'market_log.json' => {..._map(_deep(a, b, newer)), 'sales': _byTime(_rows(a['sales'], b['sales']), 'time')},
    'licence.json' => _licence(a, b, newer),
    'rank_hunter.json' => _ranks(a, b, newer),
    'tripwire.json' => _told(a, b, newer),
    _ => _deep(a, b, newer),
  };
}

// -- the settings ----------------------------------------------------------------------------------------
String _named(Object? row) {
  final m = _map(row);
  for (final k in const ['id', 'name']) {
    if ('${m[k] ?? ''}'.isNotEmpty) return '${m[k]}';
  }
  return CacheStore.dumps(row);
}

/// v4.6.0: settings of an older version say "tell" whether it was chosen or not. Without this the "tell" of an old
/// folder would win and count as chosen, as our side has already moved on.
Map<String, Object?> _room(Map<String, Object?> side) =>
    side.containsKey('limit_watch_action') && side[kLimitRoomKey] != true ? {...side, 'limit_watch_action': 'room'} : side;

/// (settings, secrets nobody can open here). Folders are not decided here, see [connectPlan].
(Map<String, Object?>, List<String>) mergeConfig(Map<String, Object?> theirs, Map<String, Object?> ours, String prefer,
    {Map<String, Object?> defaults = kSettingsDefaults, bool Function(Object? v)? opens}) {
  bool open(Object? v) => opens == null ? SecretBox.open(v).$2 : opens(v);
  (theirs, ours) = (_room(theirs), _room(ours));
  final (first, second) = prefer == kPreferNew ? (ours, theirs) : (theirs, ours);
  final out = <String, Object?>{};
  for (final key in {...theirs.keys, ...ours.keys}) {
    final a = first[key], b = second[key], base = defaults[key];
    if (!first.containsKey(key) || !second.containsKey(key)) {
      out[key] = first.containsKey(key) ? a : b;
    } else if (kIdSetKeys.contains(key)) {
      out[key] = _ids([a, [for (final x in _list(b)) if (!_list(base).contains(x)) x]]); // what was added on either side
    } else if (SafeStore.valuesEqual(a, base)) {
      out[key] = b; // a gap: never set on that side
    } else if (SafeStore.valuesEqual(b, base)) {
      out[key] = a;
    } else if (a is Map && b is Map) {
      out[key] = {..._map(b), ..._map(a)};
    } else if (a is List && b is List && [...a, ...b].any((x) => x is Map)) {
      final have = {for (final x in a) _named(x)}; // playlists, rules, saved searches
      out[key] = [...a, for (final x in b) if (!have.contains(_named(x))) x];
    } else {
      out[key] = a;
    }
  }
  final lost = <String>[];
  for (final key in SecretBox.keys) {
    final old = theirs[key] ?? '', fresh = ours[key] ?? '';
    if (fresh != '' && open(fresh)) {
      out[key] = fresh; // typed in on this PC just now
    } else if (old != '') {
      out[key] = old; // sealed text stays: a transfer pack may open it
      if (!open(old)) lost.add(key);
    }
  }
  for (final key in _thisPc) {
    if (ours.containsKey(key)) out[key] = ours[key];
  }
  return (out, lost);
}

/// The two SteamIDs when the folder belongs to another account, else two empty texts.
(String, String) accountsOf(Map<String, Object?> theirs, Map<String, Object?> ours) {
  final a = '${theirs['steam_id'] ?? ''}'.trim(), b = '${ours['steam_id'] ?? ''}'.trim();
  return a != b && validSteamId(a) && validSteamId(b) ? (a, b) : ('', '');
}

// -- databases -------------------------------------------------------------------------------------------
Database _attach(String dst, String src) {
  final db = sqlite3.open(dst);
  try {
    db.execute('PRAGMA busy_timeout=20000');
    db.execute('PRAGMA synchronous=NORMAL');
    db.execute('ATTACH DATABASE ? AS new', [src]);
  } on SqliteException {
    db.close();
    rethrow;
  }
  return db;
}

Set<Object?> _tables(Database db, String side) =>
    {for (final r in db.select("SELECT name FROM $side.sqlite_master WHERE type='table'")) r['name']};

void _inTransaction(Database db, void Function() work) {
  db.execute('BEGIN IMMEDIATE');
  try {
    work();
    db.execute('COMMIT');
  } on Object {
    db.execute('ROLLBACK');
    rethrow;
  }
}

/// The caches there were written by a newer program whose layout we do not know.
bool newerDatabase(String folder) {
  final path = _join(folder, _cacheDb);
  if (!File(path).existsSync()) return false;
  try {
    final db = sqlite3.open(path);
    try {
      final rows = db.select("SELECT value FROM meta WHERE key='schema'");
      return rows.isNotEmpty && (int.tryParse('${rows.first['value']}') ?? 0) > CacheStore.schemaVersion;
    } finally {
      db.close();
    }
  } on SqliteException {
    return false;
  }
}

/// One cached document; where the names are fixed, `$side` is only ever "main" or "new".
void _mergeDoc(Database db, String doc, String account) {
  final oursAt = _number(db.select('SELECT updated_at AS t FROM new.doc_info WHERE doc=?', [doc]).first['t']);
  final row = db.select('SELECT updated_at AS t FROM main.doc_info WHERE doc=?', [doc]);
  Map<String, String> head(String side) => {
        for (final r in db.select("SELECT key, value FROM $side.docs WHERE doc=? AND part=''", [doc]))
          '${r['key']}': '${r['value']}',
      };
  void whole() {
    db.execute('DELETE FROM main.docs WHERE doc=?', [doc]);
    db.execute('INSERT INTO main.docs SELECT doc, part, key, value FROM new.docs WHERE doc=?', [doc]);
    db.execute('REPLACE INTO main.doc_info(doc, updated_at) VALUES(?,?)', [doc, oursAt]);
  }

  if (row.isEmpty) return whole();
  final newer = oursAt >= _number(row.first['t']), theirs = head('main'), ours = head('new');
  if (theirs.containsKey('steam_id') || ours.containsKey('steam_id')) {
    bool fits(Map<String, String> side) => '${jsonDecode(side['steam_id'] ?? '""')}' == account; // never mixed
    if (fits(ours) && (newer || !fits(theirs))) whole();
    return;
  }
  const mark = CacheStore.mapMarker;
  final marks = {for (final side in [theirs, ours]) for (final e in side.entries) if (e.value == mark) e.key};
  var oursLeads = newer;
  if (marks.isNotEmpty) {
    int count(String side) => db.select('SELECT COUNT(*) AS n FROM $side.docs WHERE doc=?', [doc]).first['n'] as int;
    oursLeads = count('new') > count('main'); // progress notes ("resume at") only fit the fuller list
  }
  final how = newer ? 'REPLACE' : 'INSERT OR IGNORE';
  for (final key in marks) {
    // one side is still small enough for a single row
    for (final (side, fresh) in [(theirs, false), (ours, true)]) {
      final text = side[key] ?? mark;
      if (text != mark) {
        for (final e in _map(jsonDecode(text)).entries) {
          db.execute('${fresh ? how : 'REPLACE'} INTO main.docs(doc, part, key, value) VALUES(?,?,?,?)',
              [doc, key, e.key, CacheStore.dumps(e.value)]);
        }
      } else if (fresh) {
        db.execute('$how INTO main.docs SELECT doc, part, key, value FROM new.docs WHERE doc=? AND part=?', [doc, key]);
      }
    }
  }
  for (final MapEntry(:key, value: text) in ours.entries) {
    final have = theirs[key];
    var value = text;
    if (marks.contains(key)) {
      value = mark;
    } else if (have != null && text.startsWith('{') && have.startsWith('{')) {
      value = CacheStore.dumps(_deep(jsonDecode(have), jsonDecode(text), newer));
    } else if (have != null && !oursLeads) {
      continue;
    }
    db.execute("REPLACE INTO main.docs(doc, part, key, value) VALUES(?,'',?,?)", [doc, key, value]);
  }
  db.execute('UPDATE main.doc_info SET updated_at=MAX(updated_at, ?) WHERE doc=?', [oursAt, doc]);
}

const Set<String> _docTables = {'docs', 'doc_info'}, _pictureTables = {'pics', 'data'};

/// All cached answers of [src] into [dst]; the newer answer counts, nothing disappears.
void mergeCache(String dst, String src, String account, void Function() tick) {
  final db = _attach(dst, src);
  try {
    if (!_tables(db, 'new').containsAll(_docTables)) return;
    if (!_tables(db, 'main').containsAll(_docTables)) throw const FormatException('not a cache database');
    for (final r in db.select('SELECT doc FROM new.doc_info ORDER BY doc').toList()) {
      tick();
      _inTransaction(db, () => _mergeDoc(db, '${r['doc']}', account));
    }
    db.execute('PRAGMA main.wal_checkpoint(TRUNCATE)');
  } finally {
    db.close();
  }
}

/// The larger picture counts, among equals the newer one.
void mergePictures(String dst, String src, void Function() tick) {
  final db = _attach(dst, src);
  try {
    if (!_tables(db, 'new').containsAll(_pictureTables)) return;
    if (!_tables(db, 'main').containsAll(_pictureTables)) throw const FormatException('not a picture database');
    final better = [
      for (final r in db.select('SELECT n.appid AS a FROM new.pics n LEFT JOIN main.pics m ON m.appid=n.appid '
          'WHERE m.appid IS NULL OR (n.state=1 AND (m.state<>1 OR n.q>m.q OR (n.q=m.q AND n.at>m.at)))'))
        r['a'] as int,
    ];
    for (var i = 0; i < better.length; i += 200) {
      tick();
      final some = better.sublist(i, math.min(i + 200, better.length)).join(','); // numbers only
      _inTransaction(db, () {
        db.execute('REPLACE INTO main.data(appid, body) SELECT appid, body FROM new.data WHERE appid IN ($some)');
        db.execute('REPLACE INTO main.pics(appid, state, size, ver, at, q) SELECT appid, state, size, ver, at, q '
            'FROM new.pics WHERE appid IN ($some)');
      });
    }
    if (_tables(db, 'new').contains('notes')) {
      // v4.5.7: where a picture came from
      db.execute('CREATE TABLE IF NOT EXISTS main.notes(appid INTEGER PRIMARY KEY, src TEXT NOT NULL, t INTEGER NOT NULL, '
          'places TEXT NOT NULL, author TEXT NOT NULL)');
      db.execute('REPLACE INTO main.notes(appid, src, t, places, author) SELECT n.appid, n.src, n.t, n.places, n.author '
          'FROM new.notes n LEFT JOIN main.notes m ON m.appid=n.appid WHERE m.appid IS NULL OR n.t>m.t');
    }
    db.execute('PRAGMA main.wal_checkpoint(TRUNCATE)');
  } finally {
    db.close();
  }
}

/// `quick_check` also plays the write-ahead log in, so one file holds everything afterwards.
bool _healthy(String path) {
  try {
    final db = sqlite3.open(path);
    try {
      final good = '${db.select('PRAGMA quick_check').first.values.first}' == 'ok';
      db.execute('PRAGMA wal_checkpoint(TRUNCATE)');
      return good;
    } finally {
      db.close();
    }
  } on SqliteException {
    return false;
  }
}

// -- finding the old folder --------------------------------------------------------------------------------
/// A `config.json` alone says little; ours has several settings we know.
bool isOurs(String folder) =>
    _map(readJsonFile(_join(folder, _config))).keys.where(kSettingsDefaults.containsKey).length >= 3;

String _name(String path) => path.split(RegExp(r'[\\/]')).lastWhere((p) => p.isNotEmpty, orElse: () => path);

/// The data folder the person meant: the picked one, one above it or one below it.
String? findDataFolder(String chosen, String data) {
  final here = CacheDir.check(chosen, data);
  if (here == null) return null;
  final tries = [here, _join(here, 'Steam Idle Automation')];
  if (const {'cache', 'savegames', 'screenshots', 'accounts'}.contains(_name(here).toLowerCase())) {
    tries.add(Directory(here).parent.path);
  }
  try {
    final below = [for (final e in Directory(here).listSync(followLinks: false)) if (e is Directory) e.path]..sort();
    tries.addAll(below.take(200));
  } on FileSystemException {
    // not there: the first look says so
  }
  for (final text in tries) {
    final folder = CacheDir.check(text, data);
    if (folder != null && isOurs(folder)) return folder;
  }
  return null;
}

/// A folder the old settings name. An external drive often has another letter now.
String? _findPlace(String text, String place, String root) {
  if (Directory(text).existsSync()) return CacheDir.check(text) ?? text;
  final drive = RegExp(r'^[A-Za-z]:');
  final parts = text.split(RegExp(r'[\\/]')).where((p) => p.isNotEmpty && !drive.hasMatch(p)).toList();
  final tries = [
    if (drive.hasMatch(root) && drive.hasMatch(text)) '${root.substring(0, 2)}${text.substring(2)}',
    for (final base in [root, Directory(root).parent.path, Directory(root).parent.parent.path])
      for (final n in const [3, 2, 1])
        if (parts.length >= n) _join(base, parts.sublist(parts.length - n).join(_sep)),
  ];
  for (final folder in tries) {
    final checked = CacheDir.check(folder);
    if (checked != null && Directory(checked).existsSync() && filesOf(place, checked).isNotEmpty) return checked;
  }
  return null;
}

/// What lies in the folder, for the question before anything happens.
class FoundFolder {
  FoundFolder(this.root, this.places,
      {this.account = '', this.games = 0, this.used, this.lost = const [], List<String>? missing})
      : missing = missing ?? [];

  final String root;
  final List<String> places;

  /// SteamID of the folder when it is not ours; finished games in it; when its settings were written last.
  final String account;
  final int games;
  final DateTime? used;

  /// Secrets that cannot be opened on this PC / folders its settings name that are not there.
  final List<String> lost, missing;
}

/// What [makeMovePlan] is for moving. The connected folder keeps its own layout.
Future<(MovePlan, FoundFolder)> connectPlan(String chosen, FolderSettings s) async {
  final root = findDataFolder(chosen, s.data);
  if (root == null) return _cachesOnly(chosen, s);
  if (samePath(root, s.data)) throw MoveError('same', root);
  await ProfileStore(root).recover(); // a crash in the middle of an account switch
  final theirs = _map(readJsonFile(_join(root, _config))), ours = _map(readJsonFile(_join(s.data, _config)));
  final config = File(_join(root, _config));
  final found = FoundFolder(root, [kData],
      account: accountsOf(theirs, ours).$1,
      games: _ids([readJsonFile(_join(root, 'done.json'))]).length,
      used: config.existsSync() ? config.lastModifiedSync() : null,
      lost: mergeConfig(theirs, ours, kPreferOld).$2);
  final steps = [MoveStep(kData, s.data, root, kMerge)], changes = <String, String>{};
  var cache = root;
  for (final place in kFolderPlaces.skip(1)) {
    final own = '${theirs[kFolderKey[place]] ?? ''}'.trim(), standard = defaultPlace(place, root, cache);
    final there = own.isEmpty ? null : _findPlace(own, place, root);
    if (own.isNotEmpty && there == null) found.missing.add(own);
    final goal = there ?? standard;
    if (place == kCache) cache = goal;
    changes[kFolderKey[place]!] = samePath(goal, standard) ? '' : goal;
    if (filesOf(place, goal).isNotEmpty) found.places.add(place);
    final src = s.current(place);
    if (!samePath(src, goal)) steps.add(MoveStep(place, src, goal, kMerge));
  }
  changes['spic_place'] = steps.where((x) => x.place == kPictures).firstOrNull?.dst ?? s.current(kPictures);
  _check(steps);
  final (mode, custom) = storageModeOf(root);
  return (MovePlan(steps, changes, mode, custom), found);
}

/// No settings there, but perhaps caches or store pictures somebody kept on another drive.
(MovePlan, FoundFolder) _cachesOnly(String chosen, FolderSettings s) {
  final here = CacheDir.check(chosen, s.data);
  const main = {kCache: _cacheDb, kPictures: _picturesDb};
  for (final folder in [if (here != null) ...[here, _join(here, 'cache')]]) {
    final places = [for (final e in main.entries) if (File(_join(folder, e.value)).existsSync()) e.key];
    if (places.isEmpty) continue;
    final plan = makeMovePlan({for (final p in places) p: folder}, s)..answer(kMerge);
    _check(plan.steps);
    return (plan, FoundFolder(folder, places));
  }
  throw MoveError('nothing', chosen);
}

/// The chosen new place of a move already holds data: merge instead of choosing one side.
Future<(MovePlan, FoundFolder)> mergePlan(MovePlan plan, FolderSettings s) async {
  final taken = plan.taken();
  if (taken.contains(kData)) return connectPlan(plan.newData!, s);
  plan.answer(kMerge);
  _check(plan.steps);
  return (plan, FoundFolder(plan.steps.firstWhere((x) => taken.contains(x.place)).dst, taken));
}

void _check(List<MoveStep> steps) {
  checkInside(steps);
  for (final s in steps) {
    if (s.place == kCache && newerDatabase(s.dst)) throw MoveError('newer', s.dst);
  }
}

// -- the files that exist on both sides ----------------------------------------------------------------------
List<String> _parts(String rel) => rel.split(RegExp(r'[\\/]'));

/// `done.json` for `done.json.bak` and `steam_cache.db` for `steam_cache.db-wal`.
String _base(String name) => name.replaceFirst(RegExp(r'-wal$|\.bak$', caseSensitive: false), '');

/// The browser profile a file belongs to (`accounts/<SteamID>/steam_login_profile`), or ''.
String loginFolderOf(String rel) {
  final parts = _parts(rel), at = parts.indexWhere((p) => p.startsWith(_login));
  return at < 0 || at == parts.length - 1 ? '' : parts.sublist(0, at + 1).join(_sep);
}

bool _exists(String path) => FileSystemEntity.typeSync(path, followLinks: false) != FileSystemEntityType.notFound;

/// Caches from before v3.7.4, one JSON file each.
List<String> _oldCaches(String folder) => [
      for (final n in CacheDir.files)
        if (n.endsWith('.json') && File(_join(folder, n)).existsSync()) _join(folder, n),
    ];

/// Does this file of ours need a rule instead of a plain copy?
bool mergeClaims(Mover m, FileRow f) {
  final (i, rel) = f;
  final step = m.steps[i], parts = _parts(rel);
  if (m.wrote.contains(f) || step.place == kSaves || step.place == kShots) return false;
  if (step.place == kData) {
    final login = loginFolderOf(rel);
    if (login.isNotEmpty) {
      // as a whole, never file by file
      if (m.logins.contains((i, login))) return false;
      if (Directory(_join(step.dst, login)).existsSync()) return true;
      m.logins.add((i, login));
      return false;
    }
    if (rel == _config || _tls.contains(rel) || parts.length == 1 && _here.hasMatch(_base(rel))) return true;
    if (parts.length == 1 && _accountFiles.containsKey(_base(rel)) &&
        accountsOf(_map(readJsonFile(_join(step.dst, _config))), _map(readJsonFile(_join(step.src, _config)))).$1.isNotEmpty) {
      return true;
    }
  }
  if (step.place == kCache && _base(rel) == _cacheDb && _oldCaches(step.dst).isNotEmpty) return true;
  return _exists(_join(step.dst, rel)) || _base(rel) != rel && _exists(_join(step.dst, _base(rel)));
}

/// One run over everything [mergeClaims] picked.
class FolderMerger {
  FolderMerger(this.m, this.changes, this.dataFolder);

  final Mover m;
  final Map<String, String> changes;

  /// The data folder after the move.
  final String dataFolder;
  (String, String) _acc = ('', '');
  Set<String> _apart = {}; // the lists of another account's folder
  bool _keepTls = true;
  String _account = '';

  // -- writing --
  /// The version from before, once: after a crash the file may already be the merged one.
  void _keep(FileRow f) {
    final dst = m.dst(f), away = m.away(f);
    if (!File(dst).existsSync()) return;
    if (!File(away).existsSync()) {
      Directory(File(away).parent.path).createSync(recursive: true);
      File(dst).copySync('$away.sia-part').renameSync(away);
    }
    m.aside.add(f);
  }

  void _write(FileRow f, Object? data) {
    final dst = m.dst(f);
    if (File(dst).existsSync() && SafeStore.valuesEqual(readJsonFile(dst), data)) return;
    _keep(f);
    File(dst).parent.createSync(recursive: true);
    m.made.add(f);
    SafeStore.atomicWriteTextSync(dst, SafeStore.encode(data));
    final bak = (f.$1, '${f.$2}${SafeStore.backupSuffix}');
    if (File(m.dst(bak)).existsSync()) m.setAside(bak); // it is older than both sides
  }

  // -- all of them --
  void run() {
    final todo = m.merge.toList()..sort((a, b) => a.$1 != b.$1 ? a.$1.compareTo(b.$1) : a.$2.compareTo(b.$2));
    m.startMerge(todo);
    final data = m.steps.indexWhere((s) => s.place == kData && s.conflict == kMerge);
    var settings = <String, Object?>{};
    if (data >= 0) {
      settings = _settings(data);
      _foreignNotes(data);
      for (final rel in _apart.toList()..sort()) {
        _accountList(data, rel); // also the lists that only their account has
      }
    }
    _account = '${data >= 0 ? settings['steam_id'] ?? '' : _map(readJsonFile(_join(dataFolder, _config)))['steam_id'] ?? ''}';
    for (final f in todo) {
      m.nextMerge(f, () {
        if (f != (data, _config)) _one(f);
      });
    }
    if (data < 0) return;
    // last: until it is written, a crash finds the old folder's account
    _owner(data, '${settings['steam_id'] ?? ''}');
    _write((data, _config), settings);
    m.finished((data, _config));
  }

  void _one(FileRow f) {
    final (i, rel) = f;
    final step = m.steps[i], parts = _parts(rel), name = parts.last, data = step.place == kData;
    final there = _exists(m.dst(f));
    if (step.place == kLogs) {
      _log(f);
    } else if (data && (loginFolderOf(rel).isNotEmpty || _tls.contains(rel) && !_keepTls)) {
      if (!there) m.copyOne(f);
    } else if (data && _tls.contains(rel) || _base(name) != name) {
      // theirs counts, or part of another file
    } else if (data && parts.length == 1 && _here.hasMatch(name)) {
      if (!there) m.copyOne(f);
    } else if (name.endsWith('.db')) {
      if (!_database(f)) {
        m.both.add(f);
        return;
      }
    } else if (name.endsWith('.json')) {
      _json(f, step);
    } else if (step.place == kCache || RegExp(r'^(?:lib)?steam_api(?:64)?\.\w+$', caseSensitive: false).hasMatch(name)) {
      // the same picture or library is there
    } else if (!m.same(f)) {
      m.both.add(f);
      return;
    }
    m.finished(f);
  }

  /// What the other Windows noted about its running programs, and a sign-in that only opens there.
  void _foreignNotes(int i) {
    final step = m.steps[i], ours = {for (final f in m.merge) if (f.$1 == i) f.$2};
    final logins = {for (final rel in ours) if (loginFolderOf(rel).isNotEmpty) loginFolderOf(rel), if (_acc.$1.isNotEmpty) _login};
    _keepTls = _tls.take(2).every((n) => File(_join(step.dst, n)).existsSync()) || !ours.any(_tls.contains);
    for (final rel in filesOf(kData, step.dst).toList()) {
      final here = _parts(rel).length == 1 && _here.hasMatch(_base(rel)), f = (i, rel);
      if (!here && !logins.contains(loginFolderOf(rel)) && !(_tls.contains(rel) && !_keepTls)) continue;
      if (m.wrote.contains(f) || m.logins.contains((i, loginFolderOf(rel)))) continue;
      if (!(File(m.src(f)).existsSync() && m.same(f))) m.setAside(f);
    }
  }

  void _json(FileRow f, MoveStep step) {
    if (step.place == kData && _apart.contains(f.$2)) return;
    final src = m.src(f), dst = m.dst(f), name = _parts(f.$2).last;
    final newer = !File(dst).existsSync() || !File(src).lastModifiedSync().isBefore(File(dst).lastModifiedSync());
    final theirs = readJsonFile(dst), ours = readJsonFile(src);
    final Object? merged;
    if (step.place == kCache && name != 'pictures.json' && ours != null && theirs != null) {
      merged = newer ? ours : theirs; // an answer of Steam: the newer one, whole
    } else if (step.place == kData && name == 'settings.json' && theirs is Map && ours is Map) {
      merged = {
        ..._map(theirs), ..._map(ours), // the drawer of an account
        'settings': mergeConfig(_map(theirs['settings']), _map(ours['settings']), m.prefer).$1,
      };
    } else {
      merged = mergeJson(name, theirs, ours, newer);
    }
    _write(f, merged);
  }

  /// Their list goes to their account's drawer, ours joins what our drawer over there held.
  void _accountList(int i, String rel) {
    final f = (i, rel), dst = m.dst(f), away = m.away(f);
    final Object empty = kAccPartFiles[kAccLists]!.contains(rel) ? const <Object?>[] : const <String, Object?>{};
    if (!File(dst).existsSync() && !File(away).existsSync()) {
      SafeStore.atomicWriteTextSync(dst, SafeStore.encode(empty));
      m.made.add(f);
      m.blank.add(f);
    }
    _keep(f);
    final theirs = readJsonFile(away);
    _write((i, _os('$_accounts/${_acc.$1}/$rel')), theirs ?? empty);
    final mine = readJsonFile(m.dst((i, _os('$_accounts/${_acc.$2}/$rel'))));
    _write(f, mergeJson(rel, mine, readJsonFile(m.src(f)), true) ?? empty);
  }

  // -- the settings --
  Map<String, Object?> _settings(int i) {
    final step = m.steps[i], away = m.away((i, _config));
    final theirs = _map(readJsonFile(File(away).existsSync() ? away : _join(step.dst, _config)));
    final ours = _map(readJsonFile(_join(step.src, _config)));
    _acc = accountsOf(theirs, ours);
    final (merged, lost) = mergeConfig(theirs, ours, m.prefer);
    m.lost = lost;
    if (_acc.$1.isNotEmpty) {
      final parts = AccOptions.fromConfig(merged).parts;
      _apart = {for (final e in _accountFiles.entries) if (parts.contains(e.value)) e.key};
      final keys = ProfileStore.keysOf(parts);
      _write((i, _os('$_accounts/${_acc.$1}/settings.json')), {
        'modes': const <Object?>[],
        'settings': {for (final k in keys) if (theirs.containsKey(k)) k: theirs[k]},
      });
      for (final k in keys) {
        if (kAccLoginKeys.contains(k) || ours.containsKey(k)) merged[k] = ours[k] ?? '';
      }
      merged['steam_id'] = _acc.$2;
      m.lost = [for (final k in lost) if (!kAccLoginKeys.contains(k)) k];
    }
    for (final k in _paths) {
      merged[k] = changes[k] ?? '';
    }
    if (!Directory('${merged['steam_path'] ?? ''}').existsSync()) merged['steam_path'] = ours['steam_path'] ?? '';
    return merged;
  }

  /// The note whose lists lie in the folder now.
  void _owner(int i, String steamId) {
    final f = (i, _os('$_accounts/index.json'));
    if (validSteamId(steamId) && (_acc.$1.isNotEmpty || File(m.dst(f)).existsSync())) _write(f, {'active': steamId});
    if (_acc.$1.isNotEmpty) _write((i, _os('$_accounts/login_profile.json')), {'owner': steamId});
  }

  // -- the rest --
  /// False: ours is damaged and stays where it is.
  bool _database(FileRow f) {
    final src = m.src(f), dst = m.dst(f), cache = _name(dst) == _cacheDb;
    try {
      if (cache) {
        for (final path in _oldCaches(File(dst).parent.path)) {
          CacheStore.load(path); // before v3.7.4 every cache was a file
        }
        CacheStore.closeAll();
        mergeCache(dst, src, _account, m.tick);
      } else {
        mergePictures(dst, src, m.tick);
      }
      return true;
    } on FormatException {
      // theirs is a database, but not one of ours
    } on SqliteException catch (e) {
      if (e.resultCode != 11 && e.resultCode != 26) rethrow; // locked, disk full: nothing is broken
    }
    CacheStore.closeAll();
    if (!_healthy(src) || _healthy(dst)) return false;
    for (final side in const ['', '-wal']) {
      if (File('$dst$side').existsSync()) m.setAside((f.$1, '${f.$2}$side'));
    }
    if (File('$dst-shm').existsSync()) File('$dst-shm').deleteSync();
    m.copyOne(f);
    return true;
  }

  /// The old log first, then ours: the play history reads both.
  void _log(FileRow f) {
    final ours = File(m.src(f)).readAsBytesSync(), have = File(m.dst(f)).readAsBytesSync();
    final start = have.length - ours.length;
    if (start >= 0) {
      var i = 0;
      while (i < ours.length && have[start + i] == ours[i]) {
        i++;
      }
      if (i == ours.length) return;
    }
    _keep(f);
    final part = File('${m.dst(f)}.sia-part')
      ..writeAsBytesSync([...have, if (have.isNotEmpty && have.last != 10) 10, ...ours], flush: true);
    m.made.add(f);
    part.renameSync(m.dst(f));
  }
}

/// Merges what the mover left for us; the secrets that have to be typed in again are in [Mover.lost].
void mergeFolders(Mover m, Map<String, String> changes, String dataFolder) {
  try {
    FolderMerger(m, changes, dataFolder).run();
  } on SqliteException catch (e) {
    throw MoveError('write', m.nameNow, e.message);
  } on FileSystemException catch (e) {
    throw MoveError('read', e.path ?? m.nameNow, e.message);
  } on FormatException catch (e) {
    throw MoveError('read', m.nameNow, e.message);
  } on TypeError catch (e) {
    throw MoveError('read', m.nameNow, '$e');
  }
}
