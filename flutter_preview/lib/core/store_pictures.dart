import 'dart:async';
import 'dart:collection';
import 'dart:convert';
import 'dart:ffi';
import 'dart:io';
import 'dart:isolate';
import 'dart:math' as math;
import 'dart:typed_data';

import 'package:sqlite3/sqlite3.dart';

import 'cache_dir.dart';
import 'catalog.dart';
import 'debug_log.dart';
import 'picture_finder.dart' show PictureFinder, PictureStock;

/// v4.1.7: the pictures of the whole Steam store in one file, loaded in advance.
///
/// The twin of `src/steam_idle/store_pictures.py`: same settings, same file
/// (`store_pictures.db`), same rules, so both apps fill and read the same archive. Only one of
/// them loads at a time (`worker` in the table `meta`). Everything that touches the file or the
/// network runs in an isolate of its own ([PictureEngine]); the window only asks and shows.
const Map<String, Object> kStorePictureDefaults = {
  'spic_on': false,
  'spic_paused': false,
  'spic_scope': 'store',
  'spic_size': 'normal',
  'spic_games': true,
  'spic_dlc': true,
  'spic_demos': true,
  'spic_software': true,
  'spic_other': true,
  'spic_soon': true,
  'spic_min_reviews': 0,
  'spic_folder': '',
  'spic_cap_gb': 0,
  'spic_min_free_gb': 5,
  'spic_parallel': 6,
  'spic_per_second': 20,
  'spic_mbit': 0,
  'spic_when': 'always',
  'spic_from_hour': 22,
  'spic_to_hour': 7,
  'spic_pause_playing': true,
  'spic_refresh_days': 90,
  'pic_store_lists': true, // pictures in the Store search and Free Packages, too
  'qt_pic_memory_mb': 256, // memory for pictures, shared with the Python window
};
const Map<String, (int, int)> kStorePictureLimits = {
  'spic_min_reviews': (0, 100000),
  'spic_cap_gb': (0, 100000),
  'spic_min_free_gb': (1, 10000),
  'spic_parallel': (1, 16),
  'spic_per_second': (1, 200),
  'spic_mbit': (0, 10000),
  'spic_from_hour': (0, 23),
  'spic_to_hour': (0, 23),
  'spic_refresh_days': (0, 3650),
  'qt_pic_memory_mb': (8, 8192),
};
const kPictureScopes = ['store', 'library', 'wishlist'];
const kPictureSizes = ['small', 'normal', 'large'];
const kPictureWhen = ['always', 'idle', 'window'];
const kStorePictureKinds = ['spic_games', 'spic_dlc', 'spic_demos', 'spic_software', 'spic_other'];
const Map<String, List<String>> kStorePictureChoices = {
  'spic_scope': kPictureScopes,
  'spic_size': kPictureSizes,
  'spic_when': kPictureWhen,
};

Map<String, Object> normalizeStorePictures(Map<String, dynamic> raw) => {
      for (final MapEntry(:key, :value) in kStorePictureDefaults.entries)
        key: switch (value) {
          bool() => raw[key] is bool ? raw[key] as bool : value,
          int() => (num.tryParse('${raw[key]}')?.toInt() ?? value)
              .clamp(kStorePictureLimits[key]!.$1, kStorePictureLimits[key]!.$2),
          _ when kStorePictureChoices.containsKey(key) =>
            kStorePictureChoices[key]!.contains(raw[key]) ? raw[key] as String : value,
          _ => raw[key] is String ? (raw[key] as String).trim() : value,
        },
    };

/// States of the archive; texts: `spic_st_<state>`.
class PicState {
  static const off = 'off', paused = 'paused', running = 'running', planning = 'planning', done = 'done';
  static const catalogOff = 'catalog_off', catalog = 'catalog', busy = 'idle', hours = 'hours', playing = 'playing';
  static const steam = 'steam', offline = 'offline', disk = 'disk', cap = 'cap', other = 'other';
  static const moving = 'moving', error = 'error';
}

class PicStatus {
  const PicStatus({
    this.state = PicState.off,
    this.done = 0,
    this.total = 0,
    this.files = 0,
    this.size = 0,
    this.rate = 0,
    this.until = 0,
    this.detail = '',
  });
  final String state;
  final int done, total, files, size;
  final double rate; // pictures per second
  final int until; // next try after a break, unix seconds
  final String detail;

  double get seconds => rate > 0 ? (total - done) / rate : 0;

  PicStatus copy({String? state, int? done, int? total, int? files, int? size, double? rate, int? until, String? detail}) =>
      PicStatus(
        state: state ?? this.state,
        done: done ?? this.done,
        total: total ?? this.total,
        files: files ?? this.files,
        size: size ?? this.size,
        rate: rate ?? this.rate,
        until: until ?? this.until,
        detail: detail ?? this.detail,
      );
}

class PicEstimate {
  const PicEstimate(
      {this.count = 0, this.have = 0, this.average = 0, this.sample = 0, this.seconds = 0, this.free = -1, this.error = '', this.detail = ''});
  final int count, have, average, sample, free;
  final double seconds;
  final String error, detail; // detail: what went wrong on the way to Steam
  int get size => count * average;
}

const int kGb = 1024 * 1024 * 1024;
const String kStorePictureFile = 'store_pictures.db';

/// v4.5.7: single files of the lists from before, taken over into the database.
const String kOldPictureFolder = 'cover_cache';
const int _oldBatch = 50;
final RegExp _oldPicture = RegExp(r'^[1-9][0-9]{0,9}\.jpg$');
final RegExp _oldPart = RegExp(r'^[0-9]{1,10}\.jpg\.[0-9A-Za-z_-]{1,40}\.tmp$');
const int _batch = 100, _sample = 40, _leaseSeconds = 120, _noneDays = 14;
const Map<String, List<String>> _assets = {
  'small': ['small_capsule', 'header'],
  'normal': ['header', 'main_capsule'],
  'large': ['header_2x', 'main_capsule', 'header'],
};

/// 22 to 7 goes over midnight; the same hour twice = the whole day.
bool inPictureHours(int start, int end, int hour) =>
    start == end || (start < end ? start <= hour && hour < end : hour >= start || hour < end);

String storePictureFolder(Map<String, Object> options, [String? dataDir]) =>
    CacheDir.check(options['spic_folder']! as String, dataDir) ?? CacheDir.of(dataDir);

// -- questions to Steam ------------------------------------------------------------------------
/// Status, content and the seconds of `Retry-After` (0 = not said).
typedef PicAnswer = ({int status, Uint8List body, int after});
typedef PicFetch = Future<PicAnswer> Function(Uri uri);

/// Steam asks for a break.
class PicRefused implements Exception {
  const PicRefused(this.code, [this.after = 0]);
  final int code, after;
  @override
  String toString() => 'HTTP $code';
}

/// No (usable) answer.
class PicOffline implements Exception {
  const PicOffline(this.reason);
  final String reason;
  @override
  String toString() => reason;
}

class _Stop implements Exception {}

/// Work ends here for now; the state says why.
class _Full implements Exception {
  const _Full(this.state);
  final String state;
}

typedef PicPlace = ({Uri uri, String ver});

// -- the file ------------------------------------------------------------------------------------
class PictureArchive {
  PictureArchive(this.path, this._clock);
  final String path;
  final DateTime Function() _clock;
  Database? _db;

  int get _now => _clock().millisecondsSinceEpoch ~/ 1000;
  bool get exists => File(path).existsSync();

  Database open() {
    final have = _db;
    if (have != null) return have;
    Directory(File(path).parent.path).createSync(recursive: true);
    final fresh = !exists;
    final db = sqlite3.open(path);
    try {
      db.execute('PRAGMA busy_timeout=20000');
      if (fresh) {
        db.execute('PRAGMA page_size=8192'); // both only work before the first table
        db.execute('PRAGMA auto_vacuum=INCREMENTAL');
        db.execute('CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY, value TEXT) WITHOUT ROWID');
      }
      db.execute('PRAGMA journal_mode=WAL');
      db.execute('PRAGMA synchronous=NORMAL');
      db.execute('CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY, value TEXT) WITHOUT ROWID');
      db.execute('CREATE TABLE IF NOT EXISTS pics(appid INTEGER PRIMARY KEY, state INTEGER NOT NULL, '
          'size INTEGER NOT NULL, ver TEXT NOT NULL, at INTEGER NOT NULL, q INTEGER NOT NULL)');
      db.execute('CREATE TABLE IF NOT EXISTS data(appid INTEGER PRIMARY KEY, body BLOB NOT NULL)');
      // v4.5.7: what the lists know about a game: src "sgdb" (with the author) or "none" (when, asked where)
      db.execute('CREATE TABLE IF NOT EXISTS notes(appid INTEGER PRIMARY KEY, src TEXT NOT NULL, '
          't INTEGER NOT NULL, places TEXT NOT NULL, author TEXT NOT NULL)');
    } catch (_) {
      db.close(); // not a database
      rethrow;
    }
    return _db = db;
  }

  void close() {
    final db = _db;
    _db = null;
    if (db == null) return;
    try {
      db.execute('PRAGMA wal_checkpoint(TRUNCATE)');
    } on SqliteException {
      // the other app is using it
    }
    db.close();
  }

  /// The picture, or null; a damaged file means no picture and no harm.
  Uint8List? read(int appid) {
    try {
      if (_db == null && !exists) return null;
      final rows = open().select('SELECT body FROM data WHERE appid=?', [appid]);
      return rows.isEmpty ? null : rows.first.values.first as Uint8List;
    } on SqliteException {
      return null;
    }
  }

  T _together<T>(T Function(Database db) work) {
    final db = open()..execute('BEGIN IMMEDIATE');
    try {
      final out = work(db);
      db.execute('COMMIT');
      return out;
    } catch (_) {
      db.execute('ROLLBACK');
      rethrow;
    }
  }

  static void _store(Database db, int appid, Uint8List body, String ver, int now, int step) {
    db.execute('REPLACE INTO data VALUES(?,?)', [appid, body]);
    db.execute('REPLACE INTO pics VALUES(?,1,?,?,?,?)', [appid, body.length, ver, now, step]);
    db.execute('DELETE FROM notes WHERE appid=?', [appid]); // an author or a "nobody has one" of before
  }

  /// One box: new pictures (app, picture, version), apps without one, unchanged ones.
  void put(List<(int, Uint8List, String)> fresh, Iterable<int> none, Iterable<int> same, int q) => _together((db) {
        final now = _now;
        for (final (appid, body, ver) in fresh) {
          _store(db, appid, body, ver, now, q);
        }
        for (final appid in none) {
          // a picture that Steam has taken down stays
          db.execute(
              "INSERT INTO pics VALUES(?,0,0,'',?,?) ON CONFLICT(appid) DO UPDATE SET at=excluded.at", [appid, now, q]);
        }
        for (final appid in same) {
          db.execute('UPDATE pics SET at=? WHERE appid=?', [now, appid]);
        }
      });

  // -- the counter for the lists (v4.5.7) --------------------------------------------------------
  static final int _normal = kPictureSizes.indexOf('normal'); // the size the lists fetch

  /// A picture a list has fetched. It counts as loaded: the worker does not fetch it once more.
  void keep(int appid, Uint8List body, [String? author]) => _together((db) {
        _store(db, appid, body, author == null ? '' : 'sgdb', _now, _normal);
        if (author != null) _note(db, appid, {'src': 'sgdb', 'by': author});
      });

  static void _note(Database db, int appid, Map note, [String word = 'REPLACE']) {
    final t = note['t'];
    db.execute('$word INTO notes VALUES(?,?,?,?,?)',
        [appid, '${note['src'] ?? ''}', t is num ? t.toInt() : 0, '${note['at'] ?? ''}', '${note['by'] ?? ''}']);
  }

  Map<int, Map<String, Object>> notes() {
    if (_db == null && !exists) return {};
    return {
      for (final r in open().select('SELECT appid, src, t, places, author FROM notes'))
        r['appid'] as int: r['src'] == 'sgdb'
            ? {'src': 'sgdb', 'by': r['author'] as String}
            : {'src': r['src'] as String, 't': r['t'] as int, 'at': r['places'] as String},
    };
  }

  void writeNotes(Map<int, Map> fresh) =>
      _together((db) => fresh.forEach((appid, note) => _note(db, appid, note)));

  /// Look again for games nobody had a picture for.
  void forgetMissing() {
    if (_db != null || exists) open().execute("DELETE FROM notes WHERE src='none'");
  }

  /// "Refresh": nothing is deleted. Steam is asked again which pictures are new or have changed.
  void expire() {
    if (_db == null && !exists) return;
    _together((db) {
      db.execute("DELETE FROM notes WHERE src='none'");
      // those a list fetched have no version to compare: leave them, or all would travel again
      db.execute("UPDATE pics SET at=0 WHERE state=0 OR ver<>''");
    });
  }

  /// Pictures, their bytes, when the last one came in.
  (int, int, int) overview() {
    if (_db == null && !exists) return (0, 0, 0);
    final (files, size) = totals();
    return (files, size, open().select('SELECT COALESCE(MAX(at),0) AS t FROM pics WHERE state=1').first['t'] as int);
  }

  /// Take pictures over from single files; what is here already stays. Returns those that are safely here.
  Set<int> adopt(Map<int, Uint8List> files, Map<int, Map> notes) {
    final now = _now, copied = <int>{};
    _together((db) => files.forEach((appid, body) {
          final row = db.select('SELECT body FROM data WHERE appid=?', [appid]);
          if (row.isNotEmpty && PictureFinder.isPicture(row.first['body'] as Uint8List)) return;
          final note = notes[appid], ours = note?['src'] == 'sgdb';
          _store(db, appid, body, ours ? 'sgdb' : '', now, _normal);
          copied.add(appid);
          if (ours) _note(db, appid, note!);
        }));
    open().select('PRAGMA wal_checkpoint(PASSIVE)'); // really on the disk, not only on its way there
    return {
      for (final MapEntry(key: appid, value: body) in files.entries)
        if (read(appid) case final got? when copied.contains(appid) ? _same(got, body) : PictureFinder.isPicture(got)) appid,
    };
  }

  static bool _same(Uint8List a, Uint8List b) {
    if (a.length != b.length) return false;
    for (var i = 0; i < a.length; i++) {
      if (a[i] != b[i]) return false;
    }
    return true;
  }

  void adoptMissing(Map<int, Map> notes) => _together((db) => notes.forEach((appid, note) {
        if (note['src'] == 'none' && db.select('SELECT 1 FROM data WHERE appid=?', [appid]).isEmpty) {
          _note(db, appid, note, 'INSERT OR IGNORE');
        }
      }));

  Map<int, (String, int)> known(List<int> appids) => {
        for (final r in open().select(
            'SELECT appid, ver, q FROM pics WHERE state=1 AND appid IN (${List.filled(appids.length, '?').join(',')})',
            appids))
          r['appid'] as int: (r['ver'] as String, r['q'] as int),
      };

  /// Apps nothing has to be done for.
  Set<int> fresh(int q, int refreshDays) {
    final now = _now;
    return {
      for (final r in open().select(
          'SELECT appid FROM pics WHERE (state=1 AND q>=? AND at>=?) OR (state=0 AND at>=?)',
          [q, refreshDays == 0 ? 0 : now - refreshDays * 86400, now - _noneDays * 86400]))
        r['appid'] as int,
    };
  }

  (int, int) totals() {
    final r = open().select('SELECT COUNT(*) AS n, COALESCE(SUM(size),0) AS s FROM pics WHERE state=1').first;
    return (r['n'] as int, r['s'] as int);
  }

  /// Take or keep the job; false while the other app has it.
  bool lease(String token) => _together((db) {
        final now = _now;
        final rows = db.select("SELECT value FROM meta WHERE key='worker'");
        final [who, ...rest] = (rows.isEmpty ? '' : '${rows.first['value']}').split('|');
        final age = now - (num.tryParse(rest.isEmpty ? '' : rest.first) ?? 0);
        final mine = who.isEmpty || who == token || age < 0 || age >= _leaseSeconds;
        if (mine) db.execute("REPLACE INTO meta VALUES('worker',?)", ['$token|$now']);
        return mine;
      });

  void release(String token) {
    try {
      _db?.execute("DELETE FROM meta WHERE key='worker' AND value LIKE ?", ['$token|%']);
    } on SqliteException {
      // it runs out by itself
    }
  }

  /// Everything goes. While the other app has the file open it is emptied instead.
  void delete() {
    close();
    try {
      for (final tail in const ['', '-wal', '-shm']) {
        final f = File('$path$tail');
        if (f.existsSync()) f.deleteSync();
      }
      return;
    } on FileSystemException {
      // in use
    }
    final db = open();
    db.execute('DROP TABLE data');
    db.execute('DELETE FROM pics');
    db.execute('DELETE FROM notes');
    db.execute('CREATE TABLE data(appid INTEGER PRIMARY KEY, body BLOB NOT NULL)');
    db.select('PRAGMA incremental_vacuum');
    close();
  }
}

// -- the single files from before v4.5.7 -------------------------------------------------------
/// Names of the pictures (`620.jpg`) and unfinished downloads in the old folder; nothing else is touched.
(List<String>, List<String>) _oldFiles(String folder) {
  final names = <String>[];
  try {
    for (final e in Directory(folder).listSync(followLinks: false)) {
      if (e is File) names.add(e.uri.pathSegments.last);
    }
  } on FileSystemException {
    return (const [], const []);
  }
  return ([for (final n in names) if (_oldPicture.hasMatch(n)) n], [for (final n in names) if (_oldPart.hasMatch(n)) n]);
}

String _inOld(String folder, String name) => '$folder${Platform.pathSeparator}$name';

Map<int, Map> _oldNotes(String folder) {
  try {
    final raw = jsonDecode(File(_inOld(folder, PictureFinder.notesFile)).readAsStringSync());
    return {
      if (raw is Map)
        for (final e in raw.entries)
          if (int.tryParse('${e.key}') case final appid? when e.value is Map) appid: e.value as Map,
    };
  } catch (_) {
    return const {}; // none, or damaged: then the games are simply asked again
  }
}

void _drop(String path) {
  try {
    File(path).deleteSync();
  } on FileSystemException {
    // in use or read-only: next start
  }
}

/// Delete the app's own files in the old folder, and the folder when nothing else is in it.
void clearOldPictures(String folder, {bool pictures = true}) {
  final (names, parts) = _oldFiles(folder);
  for (final name in [
    if (pictures) ...names,
    ...parts,
    if (pictures || names.isEmpty) PictureFinder.notesFile,
  ]) {
    _drop(_inOld(folder, name));
  }
  try {
    Directory(folder).deleteSync(); // only when it is empty
  } on FileSystemException {
    // something of the user is in it
  }
}

// -- the worker --------------------------------------------------------------------------------------
/// Everything that touches the file or the network. Lives in an isolate of its own.
class PictureEngine {
  PictureEngine(
    String path, {
    required this.onStatus,
    PicFetch? fetch,
    DateTime Function()? clock,
    Future<int> Function(String folder)? free,
    this.firstWait = const Duration(minutes: 1),
  })  : _clock = clock ?? DateTime.now,
        _freeBytes = free ?? freeBytes {
    archive = PictureArchive(path, _clock);
    _fetch = fetch ?? _download;
  }

  final void Function(PicStatus status) onStatus;
  final DateTime Function() _clock;
  final Future<int> Function(String folder) _freeBytes;
  final Duration firstWait;
  late PictureArchive archive;
  late final PicFetch _fetch;
  HttpClient? _http;
  PicStatus _status = const PicStatus();
  final Stopwatch _watch = Stopwatch()..start();

  static const _waitMax = Duration(minutes: 30);

  Future<PicAnswer> _download(Uri uri) async {
    final client = _http ??= HttpClient()
      ..connectionTimeout = const Duration(seconds: 12)
      ..maxConnectionsPerHost = 16;
    final req = await client.getUrl(uri);
    req.headers.set(HttpHeaders.userAgentHeader, 'SteamIdleAutomation (game pictures)');
    final resp = await req.close().timeout(const Duration(seconds: 12));
    final body = BytesBuilder(copy: false);
    await for (final chunk in resp.timeout(const Duration(seconds: 12))) {
      body.add(chunk);
      if (body.length > PictureFinder.maxBytes) throw const FormatException('too large');
    }
    return (
      status: resp.statusCode,
      body: body.takeBytes(),
      after: int.tryParse(resp.headers.value(HttpHeaders.retryAfterHeader) ?? '') ?? 0,
    );
  }

  /// The answer, or null when there is nothing at this address.
  Future<Uint8List?> _get(Uri uri) async {
    final PicAnswer a;
    try {
      a = await _fetch(uri);
    } catch (e) {
      throw PicOffline('${e.runtimeType}');
    }
    if (a.status == 200) return a.body;
    if (const {400, 404, 410}.contains(a.status)) return null;
    if (const {403, 429, 503}.contains(a.status)) throw PicRefused(a.status, a.after);
    throw PicOffline('HTTP ${a.status}');
  }

  /// Where Steam keeps the pictures of these apps; apps without one are left out.
  Future<Map<int, PicPlace>> places(List<int> appids, String size) async {
    final ask = jsonEncode({
      'ids': [for (final a in appids) {'appid': a}],
      'context': {'language': 'english', 'country_code': 'US'},
      'data_request': {'include_assets': true},
    });
    final raw = await _get(Uri.https('api.steampowered.com', '/IStoreBrowseService/GetItems/v1/', {'input_json': ask}));
    final List<dynamic> items;
    try {
      final response = (jsonDecode(utf8.decode(raw!)) as Map)['response'] as Map;
      items = response['store_items'] as List? ?? const [];
    } catch (_) {
      throw const PicOffline('unreadable answer'); // never read as "none of them has a picture"
    }
    final out = <int, PicPlace>{};
    for (final item in items) {
      if (item is! Map || item['assets'] is! Map) continue;
      final assets = item['assets'] as Map;
      final appid = item['appid'] ?? item['id'], pattern = assets['asset_url_format'];
      String? name;
      for (final k in _assets[size]!) {
        final v = assets[k];
        if (v is String && v.isNotEmpty) {
          name = v;
          break;
        }
      }
      if (appid is! int || name == null || pattern is! String || !pattern.contains(r'${FILENAME}')) continue;
      final uri = Uri.tryParse(
          'https://shared.steamstatic.com/store_item_assets/${pattern.replaceAll(r'${FILENAME}', name).replaceFirst(RegExp('^/+'), '')}');
      if (uri == null) continue;
      // new pictures have a fingerprint as folder name; old ones only a time stamp behind the "?"
      final cut = pattern.indexOf('?');
      final stamp = name.contains('/') || cut < 0 ? '' : pattern.substring(cut + 1);
      out[appid] = (uri: uri, ver: stamp.isEmpty ? name : '$name?$stamp');
    }
    return out;
  }

  // -- loading ---------------------------------------------------------------------------------------
  Object? _job; // the current run; another object or null = the old one ends
  Future<void>? _running;
  double _slot = 0; // when the next picture may start (seconds of _watch)
  Completer<void> _wake = Completer<void>();

  double get _t => _watch.elapsedMicroseconds / 1e6;

  void _show(PicStatus s) {
    _status = s;
    onStatus(s);
  }

  void stop() {
    _job = null;
    if (!_wake.isCompleted) _wake.complete();
  }

  Future<void> halt() async {
    stop();
    await _running;
  }

  void _check(Object job) {
    if (!identical(job, _job)) throw _Stop();
  }

  Future<void> _sleep(Object job, double seconds) async {
    if (seconds > 0) {
      final done = Completer<void>();
      final timer = Timer(Duration(microseconds: (seconds * 1e6).round()), done.complete);
      await Future.any([done.future, _wake.future]);
      timer.cancel();
    }
    _check(job);
  }

  /// Loads [ids] until everything is there or [stop]. Returns how it ended (a state, '' = stopped)
  /// and, when done, whether some pictures did not arrive.
  Future<(String, String, bool)> run(List<int> ids, Map<String, Object> o) async {
    await halt();
    final job = _job = Object();
    _wake = Completer<void>();
    final finished = Completer<void>();
    _running = finished.future;
    final token = List.generate(8, (_) => math.Random.secure().nextInt(256).toRadixString(16).padLeft(2, '0')).join();
    try {
      if (!archive.lease(token)) return (PicState.other, '', false);
      return (PicState.done, '', await _load(job, token, ids, o));
    } on _Stop {
      return ('', '', false);
    } on _Full catch (e) {
      return (e.state, '', false);
    } on SqliteException catch (e) {
      return (e.resultCode == 13 ? PicState.disk : PicState.error, e.message, false); // 13 = SQLITE_FULL
    } catch (e) {
      return (PicState.error, '${e.runtimeType}: $e', false); // pictures never break the program
    } finally {
      archive.release(token);
      finished.complete();
    }
  }

  Future<bool> _load(Object job, String token, List<int> ids, Map<String, Object> o) async {
    final q = kPictureSizes.indexOf(o['spic_size']! as String);
    final most = o['spic_parallel']! as int;
    final done = archive.fresh(q, o['spic_refresh_days']! as int);
    var todo = [for (final a in ids) if (!done.contains(a)) a];
    final total = ids.length;
    var (files, size) = archive.totals();
    _show(_status.copy(
        state: PicState.running, done: total - todo.length, total: total, files: files, size: size, rate: 0, until: 0, detail: ''));
    var again = <int>[]; // single pictures that did not arrive: once more at the end
    var at = 0, second = false, parallel = most, wait = 0.0, round = 0;
    final recent = ListQueue<(double, int)>();
    while (at < todo.length || again.isNotEmpty) {
      if (at >= todo.length) {
        if (second) return true; // next plan
        (todo, at, again, second) = (again, 0, [], true);
      }
      _check(job);
      await _room(size, o);
      if (!archive.lease(token)) throw const _Full(PicState.other);
      final batch = todo.sublist(at, math.min(todo.length, at + _batch));
      final began = _t;
      final Map<int, PicPlace> found;
      final Map<int, Object?> got;
      final Map<int, (String, int)> known;
      final List<int> same;
      try {
        found = await places(batch, o['spic_size']! as String);
        _check(job);
        known = archive.known(batch);
        // the ledger knows the version: only what is new or bigger travels
        same = [
          for (final e in found.entries)
            if (known[e.key] case (final ver, final step) when ver == e.value.ver && step >= q) e.key,
        ];
        final keep = same.toSet();
        got = await _pictures(job, {for (final e in found.entries) if (!keep.contains(e.key)) e.key: e.value}, parallel, o);
      } on PicRefused catch (e) {
        wait = await _break(job, token, e, wait, total - (todo.length - at) - again.length);
        parallel = math.max(1, parallel ~/ 2);
        continue;
      } on PicOffline catch (e) {
        wait = await _break(job, token, e, wait, total - (todo.length - at) - again.length);
        continue;
      }
      final fresh = [
        for (final e in got.entries)
          if (e.value case final Uint8List body) (e.key, body, found[e.key]!.ver),
      ];
      archive.put(
          fresh,
          [
            for (final a in batch) if (!found.containsKey(a)) a,
            for (final e in got.entries) if (e.value == null) e.key,
          ],
          same,
          q);
      again.addAll([for (final e in got.entries) if (e.value == false) e.key]);
      if (round++ % 50 == 0) {
        (files, size) = archive.totals();
      } else {
        files += fresh.where((f) => !known.containsKey(f.$1)).length;
        size += fresh.fold(0, (n, f) => n + f.$2.length);
      }
      at += batch.length;
      wait = 0;
      parallel = math.min(most, parallel + 1);
      recent.add((_t - began, batch.length));
      if (recent.length > 20) recent.removeFirst();
      final spent = recent.fold(0.0, (n, r) => n + r.$1);
      _show(_status.copy(
          state: PicState.running,
          done: total - (todo.length - at) - again.length,
          files: files,
          size: size,
          rate: spent > 0 ? recent.fold(0, (n, r) => n + r.$2) / spent : 0));
      if (got.isEmpty) await _sleep(job, 1); // only questions, no pictures: they are limited, too
    }
    return false;
  }

  Future<void> _room(int size, Map<String, Object> o) async {
    final cap = o['spic_cap_gb']! as int;
    if (cap > 0 && size >= cap * kGb) throw const _Full(PicState.cap);
    final free = await _freeBytes(File(archive.path).parent.path);
    if (free >= 0 && free < (o['spic_min_free_gb']! as int) * kGb) throw const _Full(PicState.disk);
  }

  /// Steam or the network needs a break: 1, 2, 4 ... up to 30 minutes, or as long as Steam says.
  Future<double> _break(Object job, String token, Exception why, double last, int done) async {
    final most = _waitMax.inSeconds.toDouble();
    var wait = math.min(most, last > 0 ? last * 2 : firstWait.inMicroseconds / 1e6);
    if (why is PicRefused) wait = math.max(wait, math.min(why.after.toDouble(), most));
    _show(_status.copy(
        state: why is PicRefused ? PicState.steam : PicState.offline,
        done: math.max(0, done),
        rate: 0,
        until: _clock().millisecondsSinceEpoch ~/ 1000 + wait.ceil(),
        detail: '$why'));
    final end = _t + wait;
    for (var left = wait; left > 0; left = end - _t) {
      await _sleep(job, math.min(left, 30));
      if (!archive.lease(token)) throw const _Full(PicState.other);
    }
    _show(_status.copy(state: PicState.running, until: 0, detail: ''));
    return wait;
  }

  /// Picture, null (there is none) or false (did not arrive) for every app.
  Future<Map<int, Object?>> _pictures(Object job, Map<int, PicPlace> found, int parallel, Map<String, Object> o) async {
    final out = <int, Object?>{};
    final refused = <PicRefused>[], lost = <PicOffline>[];
    final rest = found.entries.iterator;
    final mbit = o['spic_mbit']! as int, step = 1 / (o['spic_per_second']! as int);

    Future<void> line() async {
      while (rest.moveNext()) {
        final MapEntry(key: appid, value: place) = rest.current;
        if (!identical(job, _job) || refused.any((r) => r.code != 403) || lost.length >= 5) {
          out[appid] = false;
          continue;
        }
        final now = _t;
        final at = _slot = math.max(now, _slot + step); // evenly spread
        if (at > now) await Future<void>.delayed(Duration(microseconds: ((at - now) * 1e6).round()));
        try {
          final data = await _get(place.uri);
          out[appid] = data != null && PictureFinder.isPicture(data) ? data : null;
          if (mbit > 0) _slot = math.max(_slot, _t) + (data?.length ?? 0) * 8 / (mbit * 1e6);
        } on PicRefused catch (e) {
          refused.add(e);
          out[appid] = e.code == 403 ? null : false;
        } on PicOffline catch (e) {
          lost.add(e);
          out[appid] = false;
        }
      }
    }

    await Future.wait([for (var i = 0; i < parallel; i++) line()]);
    _check(job);
    final arrived = out.values.any((v) => v is Uint8List);
    final hard = [for (final r in refused) if (r.code != 403) r];
    if (refused.isNotEmpty && !arrived) {
      // a single "forbidden" among good ones means: no such picture
      throw (hard.isEmpty ? refused : hard).reduce((a, b) => b.after > a.after ? b : a);
    }
    if (hard.isNotEmpty) {
      final after = hard.fold(0, (n, r) => math.max(n, r.after));
      await _sleep(job, math.min(_waitMax.inSeconds.toDouble(), math.max(firstWait.inMicroseconds / 1e6, after.toDouble())));
    }
    if (lost.isNotEmpty && !arrived) throw lost.first;
    return out;
  }

  // -- the single files from before v4.5.7 -----------------------------------------------------------
  Object? _take;
  Future<void>? _taking;

  /// Bring the pictures and notes of `cover_cache` into the database: copy, read back, compare, and only
  /// then delete the file. May be interrupted at any time and goes on with what is left. Both apps may do
  /// it at once. Returns the number of pictures, and whether it is through.
  Future<(int, bool)> takeOver(String folder) async {
    await endTakeOver();
    final job = _take = Object(), finished = Completer<void>();
    _taking = finished.future;
    var count = 0;
    try {
      final (names, _) = _oldFiles(folder);
      final notes = _oldNotes(folder);
      for (var at = 0; at < names.length; at += _oldBatch) {
        await Future<void>.delayed(Duration.zero); // the lists want their pictures meanwhile
        if (!identical(job, _take)) return (count, false);
        final files = <int, Uint8List>{};
        for (final name in names.sublist(at, math.min(names.length, at + _oldBatch))) {
          final file = File(_inOld(folder, name));
          try {
            if (file.lengthSync() <= PictureFinder.maxBytes) {
              final body = file.readAsBytesSync();
              if (PictureFinder.isPicture(body)) {
                files[int.parse(name.substring(0, name.length - 4))] = body;
                continue;
              }
            }
          } on FileSystemException {
            continue;
          }
          _drop(file.path); // a torn download: it is fetched again when it is needed
        }
        final safe = files.isEmpty ? const <int>{} : archive.adopt(files, notes);
        for (final appid in safe) {
          _drop(_inOld(folder, '$appid.jpg'));
        }
        count += safe.length;
      }
      if (notes.isNotEmpty) archive.adoptMissing(notes);
      clearOldPictures(folder, pictures: false);
      return (count, true);
    } finally {
      finished.complete();
    }
  }

  Future<void> endTakeOver() async {
    _take = null;
    await _taking;
  }

  // -- orders ----------------------------------------------------------------------------------------
  /// [old]: the folder with single files that are not taken over yet.
  Uint8List? read(int appid, [String old = '']) {
    final body = archive.read(appid);
    if (body != null || old.isEmpty) return body;
    try {
      final file = File(_inOld(old, '$appid.jpg'));
      final single = file.existsSync() ? file.readAsBytesSync() : null;
      return single != null && PictureFinder.isPicture(single) ? single : null;
    } on FileSystemException {
      return null;
    }
  }

  (int, int) count() {
    try {
      return archive.exists ? archive.totals() : (0, 0);
    } on SqliteException {
      return (0, 0);
    }
  }

  /// How many, how big, how long: measured with a few real pictures.
  Future<PicEstimate> estimate(List<int> ids, Map<String, Object> o, String folder) async {
    final size = o['spic_size']! as String;
    final done = archive.exists
        ? archive.fresh(kPictureSizes.indexOf(size), o['spic_refresh_days']! as int)
        : const <int>{};
    final todo = [for (final a in ids) if (!done.contains(a)) a];
    final free = await _freeBytes(folder), have = ids.length - todo.length;
    if (todo.isEmpty) return PicEstimate(have: have, free: free);
    final random = math.Random();
    final some = <int>{};
    while (some.length < math.min(_sample, todo.length)) {
      some.add(todo[random.nextInt(todo.length)]);
    }
    final sizes = <int>[];
    final failed = <Exception>[]; // one lost picture of forty does not spoil the measuring
    final double asked, spent;
    try {
      var began = _t;
      final found = await places(some.toList(), size);
      asked = _t - began;
      began = _t;
      final rest = found.values.iterator;
      Future<void> line() async {
        while (failed.length < 5 && rest.moveNext()) {
          final uri = rest.current.uri;
          try {
            final data = await _get(uri);
            if (data != null && PictureFinder.isPicture(data)) sizes.add(data.length);
          } on PicRefused catch (e) {
            failed.add(e);
          } on PicOffline catch (e) {
            failed.add(e);
          }
        }
      }

      await Future.wait([for (var i = 0; i < (o['spic_parallel']! as int); i++) line()]);
      spent = math.max(0.001, _t - began);
      if (failed.isNotEmpty && sizes.isEmpty) throw failed.first;
    } on PicRefused catch (e) {
      return PicEstimate(count: todo.length, have: have, free: free, error: PicState.steam, detail: '$e');
    } on PicOffline catch (e) {
      return PicEstimate(count: todo.length, have: have, free: free, error: PicState.offline, detail: '$e');
    }
    final average = sizes.isEmpty ? 0 : sizes.reduce((a, b) => a + b) ~/ sizes.length;
    var rate = math.min(math.max(1, sizes.length) / spent, (o['spic_per_second']! as int).toDouble());
    final mbit = o['spic_mbit']! as int;
    if (mbit > 0 && average > 0) rate = math.min(rate, mbit * 1e6 / 8 / average);
    return PicEstimate(
        count: todo.length,
        have: have,
        average: average,
        sample: sizes.length,
        seconds: todo.length / rate + todo.length / _batch * asked,
        free: free);
  }

  Future<void> delete([String old = '']) async {
    await endTakeOver();
    await halt();
    archive.delete();
    if (old.isNotEmpty) clearOldPictures(old);
    _status = const PicStatus();
  }

  /// Another file from now on; an existing one goes along. Returns '' or what went wrong.
  Future<String> moveTo(String path) async {
    await endTakeOver();
    await halt();
    archive.close();
    final error = await _bring(File(archive.path), File(path));
    if (error.isEmpty) archive = PictureArchive(path, _clock);
    return error;
  }

  Future<String> _bring(File old, File next) async {
    if (!old.existsSync() || next.existsSync()) return ''; // never overwritten
    try {
      next.parent.createSync(recursive: true);
      try {
        // Windows refuses this while the other app has the file open
        old.renameSync('${old.path}.test').renameSync(old.path);
      } on FileSystemException {
        return 'in use';
      }
      try {
        old.renameSync(next.path); // same drive: done at once
      } on FileSystemException {
        final free = await _freeBytes(next.parent.path);
        if (free >= 0 && free < old.lengthSync() + kGb) return 'not enough space';
        final part = File('${next.path}.part');
        await old.copy(part.path);
        part.renameSync(next.path);
        old.deleteSync();
      }
      return '';
    } on FileSystemException catch (e) {
      return e.message;
    }
  }

  /// Nothing touches the file until the next order.
  Future<void> rest() async {
    await endTakeOver();
    await halt();
    archive.close();
  }

  Future<void> close() async {
    await endTakeOver();
    await halt();
    archive.close();
    _http?.close(force: true);
    _http = null;
  }

  /// One order of [StorePictures], by name: the same way with and without an isolate.
  Future<Object?> order(String name, List<Object?> a) async {
    switch (name) {
      case 'stop':
        stop();
        return null;
      case 'keep':
        archive.keep(a[0]! as int, a[1]! as Uint8List, a[2] as String?);
        return null;
      case 'write_notes':
        archive.writeNotes((a[0]! as Map).cast<int, Map>());
        return null;
      case 'forget_missing':
        archive.forgetMissing();
        return null;
      case 'expire':
        archive.expire();
        return null;
    }
    return switch (name) {
        'read' => read(a[0]! as int, a[1]! as String),
        'notes' => archive.notes(),
        'overview' => archive.overview(),
        'take_over' => await takeOver(a[0]! as String),
        'rest' => await rest().then<Object?>((_) => null),
        'count' => count(),
        'run' => await run((a[0]! as List).cast<int>(), (a[1]! as Map).cast<String, Object>()),
        'estimate' =>
          await estimate((a[0]! as List).cast<int>(), (a[1]! as Map).cast<String, Object>(), a[2]! as String),
        'delete' => await delete(a[0]! as String).then<Object?>((_) => null),
        'move' => await moveTo(a[0]! as String),
        'close' => await close().then<Object?>((_) => null),
        _ => throw ArgumentError(name),
      };
  }

  // -- room on the drive -----------------------------------------------------------------------------
  /// -1 = unknown. The folder need not exist yet.
  static Future<int> freeBytes(String folder) async {
    var dir = Directory(folder).absolute;
    while (!dir.existsSync()) {
      if (dir.parent.path == dir.path) return -1;
      dir = dir.parent;
    }
    try {
      if (Platform.isWindows) return _DiskWin.free(dir.path);
      final r = await Process.run('df', ['-Pk', dir.path]);
      final cells = '${r.stdout}'.trim().split('\n').last.trim().split(RegExp(r'\s+'));
      final kb = int.tryParse(cells.length > 3 ? cells[3] : '');
      return r.exitCode == 0 && kb != null ? kb * 1024 : -1;
    } catch (_) {
      return -1;
    }
  }
}

/// `GetDiskFreeSpaceExW` (Windows only).
class _DiskWin {
  static int free(String folder) {
    final k32 = DynamicLibrary.open('kernel32.dll');
    final heap = k32.lookupFunction<Pointer<Void> Function(), Pointer<Void> Function()>('GetProcessHeap')();
    final alloc = k32.lookupFunction<Pointer<Uint16> Function(Pointer<Void>, Uint32, IntPtr),
        Pointer<Uint16> Function(Pointer<Void>, int, int)>('HeapAlloc');
    final release = k32.lookupFunction<Int32 Function(Pointer<Void>, Uint32, Pointer<Uint16>),
        int Function(Pointer<Void>, int, Pointer<Uint16>)>('HeapFree');
    final ask = k32.lookupFunction<
        Int32 Function(Pointer<Uint16>, Pointer<Uint64>, Pointer<Uint64>, Pointer<Uint64>),
        int Function(Pointer<Uint16>, Pointer<Uint64>, Pointer<Uint64>, Pointer<Uint64>)>('GetDiskFreeSpaceExW');
    final units = folder.codeUnits;
    final mem = alloc(heap, 0x08, 8 + 2 * (units.length + 1)); // zeroed: the text ends by itself
    if (mem == nullptr) return -1;
    try {
      final out = mem.cast<Uint64>(), name = mem + 4;
      for (var i = 0; i < units.length; i++) {
        name[i] = units[i];
      }
      return ask(name, out, nullptr, nullptr) == 0 ? -1 : out.value;
    } finally {
      release(heap, 0, mem);
    }
  }
}

// -- the isolate -----------------------------------------------------------------------------------------
Future<void> _isolateMain((SendPort, String) start) async {
  final (out, path) = start;
  final inbox = ReceivePort();
  final engine = PictureEngine(path, onStatus: out.send);
  out.send(inbox.sendPort);
  await for (final m in inbox) {
    final (int id, String name, List<Object?> args) = m as (int, String, List<Object?>);
    unawaited(() async {
      try {
        out.send((id, await engine.order(name, args), null));
      } catch (e) {
        out.send((id, null, '$e'));
      }
      if (name == 'close') inbox.close();
    }());
  }
}

/// What the archive wants to know from the app around it.
class PictureSources {
  const PictureSources({
    required this.options,
    required this.catalogOn,
    required this.catalog,
    required this.library,
    required this.wishes,
    required this.needCatalog,
    required this.busy,
    required this.playing,
    required this.place,
    required this.savePlace,
    required this.changed,
  });
  final Map<String, Object> Function() options;
  final bool Function() catalogOn;
  final SteamCatalog? Function() catalog; // null while it is not in memory
  final Iterable<int> Function() library;
  final Future<List<int>> Function() wishes; // may ask Steam
  final void Function() needCatalog;
  final bool Function() busy;
  final Future<bool> Function() playing;
  final String Function() place; // `spic_place`: the folder used last
  final void Function(String folder) savePlace;
  final void Function() changed;
}

/// The archive as the window sees it.
class StorePictures implements PictureStock {
  StorePictures(this.src, {bool? isolate, PictureEngine Function(String path, void Function(PicStatus) onStatus)? engine})
      : _isolate = isolate ?? !Platform.environment.containsKey('FLUTTER_TEST'),
        _make = engine;

  final PictureSources src;
  final bool _isolate;
  final PictureEngine Function(String path, void Function(PicStatus) onStatus)? _make;

  PicStatus status = const PicStatus();
  String _path = '';
  PictureEngine? _here;
  SendPort? _port;
  Future<void>? _starting;
  int _id = 0;
  final Map<int, Completer<Object?>> _open = {};
  Object? _run;
  Map<String, Object> _used = const {};
  DateTime _next = DateTime(0), _moveNext = DateTime(0), _playNext = DateTime(0), _lookNext = DateTime(0), _wishAt = DateTime(0);
  String _why = '';
  bool _moving = false, _held = false, _closed = false, _plays = false, _there = false;
  List<int> _wishes = const [];

  static String _in(String folder) => '$folder${Platform.pathSeparator}$kStorePictureFile';

  String get folder => storePictureFolder(src.options());
  String get path => _path.isEmpty ? _path = _firstPlace() : _path;

  /// The folder used last, as long as its file has not moved to the chosen one.
  String _firstPlace() {
    final want = _in(folder), last = src.place();
    final old = last.isEmpty ? null : CacheDir.check(last);
    if (old != null && _in(old) != want && File(_in(old)).existsSync() && !File(want).existsSync()) return _in(old);
    return want;
  }

  // -- orders to the engine --------------------------------------------------------------------------
  Future<void> _wakeUp() async {
    if (!_isolate) {
      _here ??= _make?.call(path, _onStatus) ?? PictureEngine(path, onStatus: _onStatus);
      return;
    }
    final ready = Completer<void>();
    final inbox = ReceivePort();
    inbox.listen((m) {
      switch (m) {
        case SendPort():
          _port = m;
          ready.complete();
        case PicStatus():
          _onStatus(m);
        case (final int id, final Object? value, final String? error):
          final wish = _open.remove(id);
          error == null ? wish?.complete(value) : wish?.completeError(StateError(error));
          if (_closed && _open.isEmpty) inbox.close();
      }
    });
    await Isolate.spawn(_isolateMain, (inbox.sendPort, path), debugName: 'store-pictures');
    await ready.future;
  }

  Future<T> _order<T>(String name, [List<Object?> args = const []]) async {
    await (_starting ??= _wakeUp());
    final here = _here;
    if (here != null) return await here.order(name, args) as T;
    final wish = Completer<Object?>();
    _open[++_id] = wish;
    _port!.send((_id, name, args));
    return await wish.future as T;
  }

  void _onStatus(PicStatus s) {
    if (_run != null) _show(s);
  }

  void _show(PicStatus s) {
    status = s;
    if (!_closed) src.changed();
  }

  // -- the plan ----------------------------------------------------------------------------------------
  /// All apps of the chosen scope: your own first, then your wishes, then what most people know.
  /// Goes through the catalog in small steps: 300,000 apps at once would stop the window.
  Future<List<int>> wanted(Map<String, Object> o) async {
    bool ok(int a) => a > 0 && a < 1 << 32;
    final scope = o['spic_scope'];
    final first = {...src.library().where(ok)};
    if (scope == 'library') return first.toList();
    if (_wishAt.isBefore(DateTime.now().subtract(const Duration(hours: 1)))) {
      _wishAt = DateTime.now();
      _wishes = await src.wishes();
    }
    final second = {..._wishes.where(ok)};
    if (scope == 'wishlist') return second.toList();
    final out = <int>{...first, ...second};
    final apps = src.catalog()?.apps ?? const <int, CatalogApp>{};
    final piles = List.generate(66, (_) => <int>[]); // by number of reviews (powers of two): no big sort
    final ids = apps.keys.toList();
    final fewest = o['spic_min_reviews']! as int;
    final watch = Stopwatch()..start();
    for (var i = 0; i < ids.length; i++) {
      if (i % 1000 == 999 && watch.elapsedMilliseconds > 3) {
        await Future<void>.delayed(const Duration(milliseconds: 1));
        watch.reset();
      }
      final appid = ids[i], app = apps[appid], kind = app?.kind;
      if (app == null || kind == null || kind < 0 || !ok(appid) || out.contains(appid)) continue;
      final key = switch (kind) { 0 => 'spic_games', 1 => 'spic_demos', 4 => 'spic_dlc', 6 => 'spic_software', _ => 'spic_other' };
      if (o[key] != true || app.comingSoon == true && o['spic_soon'] != true || kind == 0 && app.rvCount < fewest) continue;
      piles[math.min(32, app.rvCount.bitLength) + (kind == 0 ? 33 : 0)].add(appid);
    }
    return [...out, for (final pile in piles.reversed) ...pile];
  }

  Future<String> _gate(Map<String, Object> o) async {
    if (o['spic_on'] != true) return PicState.off;
    if (o['spic_paused'] == true || held) return PicState.paused;
    if (_moving || _held) return PicState.moving;
    if (o['spic_scope'] == 'store' && src.catalog() == null) {
      if (!src.catalogOn()) return PicState.catalogOff;
      src.needCatalog();
      return PicState.catalog;
    }
    final now = DateTime.now();
    if (o['spic_when'] == 'window' && !inPictureHours(o['spic_from_hour']! as int, o['spic_to_hour']! as int, now.hour)) {
      return PicState.hours;
    }
    if (o['spic_when'] == 'idle' && src.busy()) return PicState.busy;
    if (o['spic_pause_playing'] == true) {
      if (!now.isBefore(_playNext)) {
        _playNext = now.add(const Duration(seconds: 10));
        _plays = await src.playing();
      }
      if (_plays) return PicState.playing;
    }
    return '';
  }

  /// v4.2.6: the file is being copied to another folder; load nothing meanwhile.
  Future<void> hold(bool on) async {
    _held = on;
    if (!on) return;
    await _end();
    if (_starting != null) await _order<void>('rest');
  }

  bool _ticking = false;
  bool held = false; // v4.4.0: "Stop everything" was pressed
  bool get running => _run != null;

  /// Once a second or so: start, stop or leave alone.
  Future<void> tick() async {
    if (_closed || _ticking) return;
    _ticking = true;
    try {
      final o = src.options();
      if (!_moving && !_held && !DateTime.now().isBefore(_moveNext)) await _follow();
      _takeOver();
      final why = await _gate(o);
      if (_closed) return;
      if (why.isNotEmpty) {
        await _end();
        _next = DateTime(0);
        _why = '';
        if (status.state != why) _show(status.copy(state: why, rate: 0, until: 0, detail: ''));
        return;
      }
      if (_used.isNotEmpty && o.entries.any((e) => e.key.startsWith('spic_') && _used[e.key] != e.value)) {
        _next = DateTime(0); // other options: look again at once
        await _end();
      }
      if (_run == null && !DateTime.now().isBefore(_next)) {
        _used = Map.of(o);
        unawaited(_work(_run = Object(), _used));
      }
    } finally {
      _ticking = false;
    }
  }

  // -- the single files from before v4.5.7 -----------------------------------------------------------
  String get _old => _under(CacheDir.of(), kOldPictureFolder);
  static String _under(String folder, String name) => '$folder${Platform.pathSeparator}$name';
  String _taken = ''; // this folder is through
  bool _taking = false;
  DateTime _takeNext = DateTime(0);

  /// Once per start and folder: what still lies in `cover_cache` moves into the database.
  void _takeOver() {
    final folder = _old;
    if (_taking || _moving || _held || _taken == folder || DateTime.now().isBefore(_takeNext)) return;
    if (!Directory(folder).existsSync()) {
      _taken = folder;
      return;
    }
    _taking = true;
    unawaited(() async {
      try {
        final (count, through) = await _order<(int, bool)>('take_over', [folder]);
        if (through) _taken = folder;
        if (count > 0) {
          DebugLogger.instance.info('cover', '$count single files are now in $kStorePictureFile');
          notesVersion++;
          await this.count();
        }
      } catch (e) {
        _takeNext = DateTime.now().add(const Duration(minutes: 10));
        DebugLogger.instance.warn('cover', 'pictures not taken over: $e');
      } finally {
        _taking = false;
        if (!_closed) src.changed();
      }
    }());
  }

  Future<void> _end() async {
    if (_run == null) return;
    _run = null;
    await _order<void>('stop');
  }

  Future<void> _work(Object run, Map<String, Object> o) async {
    String state, detail = '';
    var left = false;
    try {
      _show(status.copy(state: PicState.planning, rate: 0, until: 0, detail: ''));
      final ids = await wanted(o);
      if (!identical(run, _run)) return;
      _there = true;
      (state, detail, left) = await _order<(String, String, bool)>('run', [ids, o]);
    } catch (e) {
      (state, detail) = (PicState.error, '$e');
    }
    if (!identical(run, _run)) return;
    _run = null;
    _why = state;
    final settled = !left && (o['spic_scope'] != 'store' || (src.catalog()?.complete ?? false));
    _next = DateTime.now().add(switch (state) {
      PicState.done => settled ? const Duration(hours: 6) : const Duration(minutes: 10),
      PicState.other => const Duration(seconds: 30),
      PicState.cap || PicState.disk => const Duration(minutes: 1),
      '' => Duration.zero,
      _ => const Duration(minutes: 10),
    });
    if (state.isNotEmpty) {
      _show(status.copy(
          state: state, done: state == PicState.done ? status.total : null, rate: 0, until: 0, detail: detail));
    }
  }

  /// Something new to load (library read, catalog updated): do not wait for the next plan.
  void refresh() {
    if (_why == PicState.done) _next = DateTime(0);
  }

  /// Another folder was chosen, for the pictures or for all caches: the file goes along.
  Future<void> _follow() async {
    final want = _in(folder);
    if (want == path) {
      if (src.place() != folder && File(path).existsSync()) src.savePlace(folder);
      return;
    }
    await _end();
    if (!File(path).existsSync() && _starting == null) {
      _path = want;
      return;
    }
    _moving = true;
    _show(status.copy(state: PicState.moving, rate: 0, detail: ''));
    unawaited(() async {
      var error = '';
      try {
        error = await _order<String>('move', [want]);
      } catch (e) {
        error = '$e';
      }
      if (error.isEmpty) {
        _path = want;
        _next = DateTime(0);
      } else {
        _moveNext = _next = DateTime.now().add(const Duration(minutes: 10)); // stays where it is, tried again later
        _show(status.copy(state: PicState.error, detail: error));
      }
      _moving = false;
      if (!_closed) src.changed();
    }());
  }

  // -- for the window -----------------------------------------------------------------------------------
  /// The picture, or null. Costs next to nothing while there is no archive.
  @override
  Future<Uint8List?> read(int appid) async {
    if (_closed || _moving) return null;
    if (!_there) {
      final now = DateTime.now();
      if (now.isBefore(_lookNext)) return null;
      _lookNext = now.add(const Duration(seconds: 5));
      if (!(_there = await File(path).exists() || await Directory(_old).exists())) return null;
    }
    try {
      return await _order<Uint8List?>('read', [appid, _taken == _old ? '' : _old]);
    } catch (_) {
      return null;
    }
  }

  bool get _away => _closed || _moving || _held; // on its way to another folder

  @override
  Future<void> keep(int appid, Uint8List body, [String? author]) async {
    if (_away) return;
    await _order<void>('keep', [appid, body, author]);
    _there = true;
  }

  void Function()? onEmptied; // the lists forget what they show

  /// Counts up when the notes changed without the finder.
  @override
  int notesVersion = 0;

  @override
  Future<Map<int, Map<String, Object>>> notes() async =>
      _away || !File(path).existsSync() ? {} : await _order<Map<int, Map<String, Object>>>('notes');

  @override
  Future<void> writeNotes(Map<int, Map<String, Object>> fresh) async {
    if (!_away) await _order<void>('write_notes', [fresh]);
  }

  @override
  Future<void> forgetMissing() async {
    if (!_away && File(path).existsSync()) await _order<void>('forget_missing');
  }

  /// "Refresh": nothing is deleted; ask again what is missing or has changed.
  Future<void> lookAgain() async {
    if (_away) return;
    if (File(path).existsSync()) await _order<void>('expire');
    notesVersion++;
    _next = DateTime(0);
  }

  /// For the table of all caches: the same keys as one row of `CacheStore.overview`; empty without pictures.
  Future<Map<String, num>> overview() async {
    if (_away || !File(path).existsSync()) return const {};
    final (files, size, at) = await _order<(int, int, int)>('overview');
    return files == 0 ? const {} : {'rows': files, 'bytes': size, 'updated_at': at};
  }

  Future<void> count() async {
    if (!File(path).existsSync()) return;
    final (files, size) = await _order<(int, int)>('count');
    if (_run == null) _show(status.copy(files: files, size: size));
  }

  Future<PicEstimate> estimate() async {
    final o = src.options();
    if (o['spic_scope'] == 'store' && src.catalog() == null) {
      if (!src.catalogOn()) return const PicEstimate(error: PicState.catalogOff);
      src.needCatalog();
      for (var i = 0; i < 120 && src.catalog() == null; i++) {
        await Future<void>.delayed(const Duration(milliseconds: 500)); // on its way into memory
      }
      if (src.catalog() == null) return const PicEstimate(error: PicState.catalog);
    }
    return _order<PicEstimate>('estimate', [await wanted(o), o, folder]);
  }

  /// All pictures of the archive; the caller has asked before.
  Future<void> delete() async {
    await _end();
    await _order<void>('delete', [_old]);
    _there = false;
    notesVersion++;
    onEmptied?.call();
    _next = DateTime(0);
    _why = '';
    _show(PicStatus(state: status.state));
  }

  Future<void> close() async {
    if (_closed) return;
    _closed = true;
    _run = null;
    if (_starting == null) return;
    try {
      await _order<void>('close').timeout(const Duration(seconds: 3));
    } catch (_) {
      // the file is safe without a proper goodbye, too
    }
  }
}
