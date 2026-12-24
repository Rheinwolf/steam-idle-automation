import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:isolate';

import 'package:sqlite3/sqlite3.dart';

import 'readable_json.dart';

/// Every cache in ONE SQLite file, the same format for all – the twin of
/// `src/steam_idle/cache_store.py` (same file name, tables and rules, so both apps read
/// each other's `steam_cache.db`).
///
/// A cache is a *document* with the same JSON shape as its old file. Its big maps are
/// stored one entry per row, so a save only writes the rows that changed:
///
/// `docs(doc, part, key, value)` –
///   `part = ''`: a top-level key of the document with its JSON value,
///   `part = X`: one entry `key` of the top-level map `X` (e.g. `apps` → `"620"`).
///
/// A top-level value counts as a map (split into rows) when it is a JSON object with more
/// than [splitMin] entries. The database is `<folder of the cache file>/steam_cache.db`.
/// [setMemoryOnly] keeps everything in RAM. Old JSON caches are taken over once and deleted.
class CacheStore {
  static const String dbName = 'steam_cache.db';
  static const int schemaVersion = 1;
  static const int splitMin = 32;
  static const int busyTimeoutMs = 10000;
  static const String mapMarker = '{"__map__":true}';

  static final Map<String, Database> _conns = {};
  static final Map<String, Map<String, String>> _rows = {}; // "<folder>|<doc>" -> "part\u0000key" -> text
  /// v4.4.5: only small documents keep a copy of their rows. For the Steam catalog and the prices
  /// it was a second copy of the whole cache file in RAM; they are compared with the file instead.
  static const int keepRows = 5000;
  static bool _memoryOnly = false;

  static void _remember(String key, Map<String, String> rows) {
    if (rows.length <= keepRows) {
      _rows[key] = rows;
    } else {
      _rows.remove(key);
    }
  }

  /// How many rows are kept in RAM for the cache file [path] (tests).
  static int rememberedRows(String path) {
    final (folder, doc) = _split(path);
    return _rows['${_folderKey(folder)}|$doc']?.length ?? 0;
  }

  static String get _sep => Platform.pathSeparator;

  static String dbPath(String folder) => '$folder$_sep$dbName';

  static String _folderKey(String folder) {
    try {
      return Directory(folder).absolute.path.replaceAll('\\', '/').replaceAll(RegExp(r'/+$'), '');
    } catch (_) {
      return folder;
    }
  }

  static bool get memoryOnly => _memoryOnly;

  /// Keep the caches in RAM only (closes the open databases; the next access starts fresh).
  static void setMemoryOnly(bool on) {
    if (on == _memoryOnly) return;
    closeAll();
    _memoryOnly = on;
  }

  static void closeAll() {
    for (final db in _conns.values) {
      _checkpoint(db, 'TRUNCATE');
      try {
        db.close();
      } catch (_) {}
    }
    _conns.clear();
    _rows.clear();
  }

  // -- v4.1.0: reading and writing big caches without stopping the window ----------------

  /// Off in most tests: their fake clock never lets another isolate finish.
  static bool useIsolates = !Platform.environment.containsKey('FLUTTER_TEST');

  /// Runs [work] on the caches in an isolate of its own, so the window keeps drawing.
  /// The isolate opens (and closes) its own connection to steam_cache.db.
  ///
  /// [work] must be made in a static or top-level function: a closure that sees a widget
  /// cannot be sent. With "RAM only" the data exists in this isolate alone: runs right here.
  static Future<T> inBackground<T>(FutureOr<T> Function() work) async {
    if (_memoryOnly || !useIsolates) return work();
    return Isolate.run(_isolated(work));
  }

  static Future<T> Function() _isolated<T>(FutureOr<T> Function() work) => () async {
        try {
          return await work();
        } finally {
          _closeQuietly();
        }
      };

  /// Like [closeAll] without emptying the write-ahead log (another connection is using it).
  static void _closeQuietly() {
    for (final db in _conns.values) {
      try {
        db.close();
      } catch (_) {}
    }
    _conns.clear();
    _rows.clear();
  }

  /// Opens the database once in the background. The first start after an update checks the
  /// whole file ([_maintain]) – seconds in which the window would not react.
  static Future<void> warmUp(String folder) async {
    try {
      await _warmUp(folder);
    } catch (_) {} // the next access opens it as before
  }

  static Future<void> _warmUp(String folder) => inBackground(() => _connect(folder).userVersion);

  /// [info], [fileSize] and [legacyJsonFiles] in the background.
  static Future<(Map<String, Map<String, num>>, int, int)> overview(String folder, List<String> names) =>
      inBackground(() => (info(folder), fileSize(folder), legacyJsonFiles(folder, names).length));

  /// The entries [keys] of the big map [part] only (`apps` → `"620"`), or null without the document.
  static Map<String, dynamic>? loadEntries(String path, String part, Iterable<String> keys) {
    final (folder, doc) = _split(path);
    try {
      final db = _connect(folder);
      final top = db.select("SELECT value FROM docs WHERE doc=? AND part='' AND key=?", [doc, part]);
      if (top.isEmpty) {
        final whole = load(path); // not there, or an old JSON file to take over
        if (whole == null) return null;
        final m = whole[part];
        return {for (final k in keys) if (m is Map && m.containsKey(k)) k: m[k]};
      }
      final text = top.first['value'] as String;
      if (text != mapMarker) {
        final m = jsonDecode(text);
        return {for (final k in keys) if (m is Map && m.containsKey(k)) k: m[k]};
      }
      final out = <String, dynamic>{};
      final get = db.prepare('SELECT value FROM docs WHERE doc=? AND part=? AND key=?');
      try {
        for (final k in keys) {
          final r = get.select([doc, part, k]);
          if (r.isNotEmpty) out[k] = jsonDecode(r.first['value'] as String);
        }
      } finally {
        get.close();
      }
      return out;
    } catch (_) {
      return null;
    }
  }

  /// Writes only [entries] of the big map [part] and the small top-level values [top];
  /// everything else of the document stays. False when the document is not stored that way
  /// (missing, or still small): then [save] the whole document.
  static bool saveEntries(String path, String part, Map<String, Object?> entries, {Map<String, Object?> top = const {}}) {
    final (folder, doc) = _split(path);
    try {
      final db = _connect(folder);
      final mark = db.select("SELECT value FROM docs WHERE doc=? AND part='' AND key=?", [doc, part]);
      if (mark.isEmpty || mark.first['value'] != mapMarker) return false;
      final known = _rows['${_folderKey(folder)}|$doc'];
      final rows = <(String, String, String)>[
        for (final e in top.entries) ('', e.key, dumps(e.value)),
        for (final e in entries.entries) (part, e.key, dumps(e.value)),
      ];
      db.execute('BEGIN IMMEDIATE');
      try {
        final ins = db.prepare('INSERT OR REPLACE INTO docs (doc, part, key, value) VALUES (?, ?, ?, ?)');
        for (final (p, k, v) in rows) {
          ins.execute([doc, p, k, v]);
        }
        ins.close();
        db.execute('INSERT OR REPLACE INTO doc_info (doc, updated_at) VALUES (?, ?)',
            [doc, DateTime.now().millisecondsSinceEpoch / 1000.0]);
        db.execute('COMMIT');
      } catch (_) {
        try {
          db.execute('ROLLBACK');
        } catch (_) {}
        rethrow;
      }
      if (known != null) {
        for (final (p, k, v) in rows) {
          known['$p\u0000$k'] = v;
        }
      }
      _checkpoint(db, 'PASSIVE');
      return true;
    } on SqliteException catch (e) {
      throw FileSystemException('cache database: ${e.message}', dbPath(folder));
    }
  }

  /// v4.6.2: writes and removes single entries of big maps without ever reading the document
  /// (Python: `write_rows`). The document and its maps come into being with the first row.
  static void writeRows(String path, Map<String, Map<String, Object?>> parts,
      {Map<String, Iterable<String>> gone = const {}, Map<String, Object?> head = const {}}) {
    final (folder, doc) = _split(path);
    try {
      final db = _connect(folder);
      final before = <(String, String, String)>[], after = <(String, String, String)>[];
      for (final part in parts.keys) {
        final mark = db.select("SELECT value FROM docs WHERE doc=? AND part='' AND key=?", [doc, part]);
        if (mark.isNotEmpty && mark.first['value'] == mapMarker) continue;
        final small = mark.isEmpty ? null : jsonDecode(mark.first['value'] as String);
        if (small is Map) before.addAll([for (final e in small.entries) (part, '${e.key}', dumps(e.value))]);
        after.add(('', part, mapMarker));
      }
      db.execute('BEGIN IMMEDIATE');
      try {
        final del = db.prepare('DELETE FROM docs WHERE doc=? AND part=? AND key=?');
        for (final MapEntry(key: part, value: keys) in gone.entries) {
          for (final k in keys) {
            del.execute([doc, part, k]);
          }
        }
        del.close();
        final ins = db.prepare('INSERT OR REPLACE INTO docs (doc, part, key, value) VALUES (?, ?, ?, ?)');
        for (final (p, k, v) in [
          ...before,
          for (final e in parts.entries)
            for (final x in e.value.entries) (e.key, x.key, dumps(x.value)),
          for (final e in head.entries) ('', e.key, dumps(e.value)),
          ...after,
        ]) {
          ins.execute([doc, p, k, v]);
        }
        ins.close();
        db.execute('INSERT OR REPLACE INTO doc_info (doc, updated_at) VALUES (?, ?)',
            [doc, DateTime.now().millisecondsSinceEpoch / 1000.0]);
        db.execute('COMMIT');
      } catch (_) {
        try {
          db.execute('ROLLBACK');
        } catch (_) {}
        rethrow;
      }
      _rows.remove('${_folderKey(folder)}|$doc');
      _checkpoint(db, 'PASSIVE');
    } on SqliteException catch (e) {
      throw FileSystemException('cache database: ${e.message}', dbPath(folder));
    }
  }

  /// v4.6.2: the plain top-level values of a document, without its maps.
  static Map<String, Object?> loadHead(String path) {
    final (folder, doc) = _split(path);
    return {
      for (final r in _connect(folder).select("SELECT key, value FROM docs WHERE doc=? AND part=''", [doc]))
        if (r['value'] != mapMarker) r['key'] as String: jsonDecode(r['value'] as String),
    };
  }

  /// v4.6.2: `(key, JSON text)` of a big map, never more than a page of it in memory.
  /// Without [values] only the keys.
  static Iterable<(String, String)> rowsOf(String path, String part, {bool values = true}) sync* {
    final (folder, doc) = _split(path);
    const page = 1000;
    var last = '';
    while (true) {
      final rows = _connect(folder).select(
          "SELECT key, ${values ? 'value' : "'' AS value"} FROM docs WHERE doc=? AND part=? AND key>? ORDER BY key LIMIT $page",
          [doc, part, last]);
      for (final r in rows) {
        yield (r['key'] as String, r['value'] as String);
      }
      if (rows.length < page) return;
      last = rows.last['key'] as String;
    }
  }

  static int countRows(String path, String part) {
    final (folder, doc) = _split(path);
    return _connect(folder).select('SELECT COUNT(*) AS n FROM docs WHERE doc=? AND part=?', [doc, part]).first['n'] as int;
  }

  static Database _open(String folder, bool memory) {
    final Database db;
    if (memory) {
      db = sqlite3.openInMemory();
    } else {
      Directory(folder).createSync(recursive: true);
      db = sqlite3.open(dbPath(folder));
      db.execute('PRAGMA journal_mode=WAL');
      db.execute('PRAGMA synchronous=NORMAL');
    }
    _prepare(db);
    if (!memory) _maintain(db);
    return db;
  }

  /// The SQLite library in use (v3.7.6: compiled from third_party/sqlite, always the newest).
  static String get sqliteVersion => sqlite3.version.libVersion;

  /// v3.7.6: once per SQLite version (an app update brings a newer one): check the file
  /// (`quick_check`), let SQLite tune it (`optimize`) and remember the version. The file
  /// format itself never needs converting. Same as the Python edition.
  static void _maintain(Database db) {
    try {
      final row = db.select("SELECT value FROM meta WHERE key='sqlite_version'");
      if (row.isNotEmpty && row.first['value'] == sqliteVersion) return;
      final check = '${db.select('PRAGMA quick_check').first.values.first}';
      db.execute('PRAGMA optimize');
      db.execute("INSERT OR REPLACE INTO meta (key, value) VALUES ('sqlite_version', ?)", [sqliteVersion]);
      db.execute("INSERT OR REPLACE INTO meta (key, value) VALUES ('sqlite_check', ?)", [check]);
    } catch (_) {}
  }

  static void _prepare(Database db) {
    db.execute('PRAGMA busy_timeout=$busyTimeoutMs');
    db.execute('CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT NOT NULL)');
    db.execute('CREATE TABLE IF NOT EXISTS docs (doc TEXT NOT NULL, part TEXT NOT NULL, '
        'key TEXT NOT NULL, value TEXT NOT NULL, PRIMARY KEY (doc, part, key)) WITHOUT ROWID');
    db.execute('CREATE TABLE IF NOT EXISTS doc_info (doc TEXT PRIMARY KEY, updated_at REAL NOT NULL)');
    db.execute("INSERT OR IGNORE INTO meta (key, value) VALUES ('schema', ?)", ['$schemaVersion']);
  }

  static Database _connect(String folder) {
    final key = _folderKey(folder);
    return _conns[key] ??= _open(folder, _memoryOnly);
  }

  /// JSON text like Python's `json.dumps(sort_keys=True, separators=(",", ":"))`.
  static String dumps(Object? value) => jsonEncode(_canon(value));

  static Object? _canon(Object? value) {
    if (value is Map) {
      final keys = value.keys.map((k) => k.toString()).toList()..sort();
      return {for (final k in keys) k: _canon(value[k])};
    }
    if (value is List) return [for (final v in value) _canon(v)];
    return value;
  }

  static Map<String, String> docRows(Map payload) {
    final rows = <String, String>{};
    payload.forEach((top, value) {
      if (value is Map && value.length > splitMin) {
        rows['\u0000$top'] = mapMarker;
        value.forEach((k, v) => rows['$top\u0000$k'] = dumps(v));
      } else {
        rows['\u0000$top'] = dumps(value);
      }
    });
    return rows;
  }

  static Object? _natural(Object? value) {
    if (value is Map) {
      final keys = value.keys.map((k) => k.toString()).toList()..sort(naturalCompare);
      return {for (final k in keys) k: _natural(value[k])};
    }
    return value;
  }

  static Map<String, dynamic> _rowsToDoc(Iterable<(String, String, String)> rows) {
    final doc = <String, dynamic>{};
    final maps = <String, Map<String, dynamic>>{};
    for (final (part, key, text) in rows) {
      if (part.isEmpty) {
        if (text == mapMarker) {
          maps.putIfAbsent(key, () => <String, dynamic>{});
          doc[key] = maps[key];
        } else {
          doc[key] = _natural(jsonDecode(text));
        }
      } else {
        maps.putIfAbsent(part, () => <String, dynamic>{})[key] = jsonDecode(text);
        doc.putIfAbsent(part, () => maps[part]);
      }
    }
    for (final e in maps.entries) {
      final keys = e.value.keys.toList()..sort(naturalCompare);
      doc[e.key] = {for (final k in keys) k: e.value[k]};
    }
    return doc;
  }

  static (String, String) _split(String path) {
    final i = path.lastIndexOf(RegExp(r'[\\/]'));
    final folder = i < 0 ? '.' : path.substring(0, i);
    var name = i < 0 ? path : path.substring(i + 1);
    if (name.endsWith('.json')) name = name.substring(0, name.length - 5);
    return (folder, name);
  }

  static bool exists(String path) {
    final (folder, doc) = _split(path);
    return _connect(folder).select('SELECT 1 FROM doc_info WHERE doc=?', [doc]).isNotEmpty;
  }

  /// The document for the cache file [path] (`…/steam_catalog.json`), or null.
  /// A JSON file left from before is taken over once and then deleted.
  static Map<String, dynamic>? load(String path) {
    final (folder, doc) = _split(path);
    try {
      final db = _connect(folder);
      var known = db.select('SELECT 1 FROM doc_info WHERE doc=?', [doc]).isNotEmpty;
      if (!known) {
        final legacy = File('$folder$_sep$doc.json');
        if (legacy.existsSync() && _importLegacy(db, folder, doc, legacy)) known = true;
      }
      if (!known) return null;
      final rs = db.select('SELECT part, key, value FROM docs WHERE doc=? ORDER BY part, key', [doc]);
      final rows = [for (final r in rs) (r['part'] as String, r['key'] as String, r['value'] as String)];
      final key = '${_folderKey(folder)}|$doc';
      if (rows.length <= keepRows) {
        _rows[key] = {for (final (p, k, v) in rows) '$p\u0000$k': v};
      } else {
        _rows.remove(key);
      }
      return _rowsToDoc(rows);
    } catch (_) {
      return null;
    }
  }

  static bool _importLegacy(Database db, String folder, String doc, File legacy) {
    Object? raw;
    try {
      raw = jsonDecode(legacy.readAsStringSync());
    } catch (_) {
      return false;
    }
    if (raw is! Map) return false;
    _write(db, folder, doc, raw);
    if (_memoryOnly) return true; // RAM only: never touch the files on disk
    _deleteLegacy(folder, doc);
    return true;
  }

  static bool _deleteLegacy(String folder, String doc) {
    var removed = false;
    final dir = Directory(folder);
    if (!dir.existsSync()) return false;
    for (final e in dir.listSync(followLinks: false)) {
      final name = e.path.split(RegExp(r'[\\/]')).last;
      if (e is File && (name == '$doc.json' || name.startsWith('$doc.json.'))) {
        try {
          e.deleteSync();
          removed = true;
        } catch (_) {}
      }
    }
    return removed;
  }

  static int _write(Database db, String folder, String doc, Map payload) {
    final key = '${_folderKey(folder)}|$doc';
    final fresh = docRows(payload);
    var old = _rows[key];
    if (old == null) {
      old = <String, String>{};
      for (final r in db.select('SELECT part, key, value FROM docs WHERE doc=?', [doc])) {
        old['${r['part']}\u0000${r['key']}'] = r['value'] as String;
      }
    }
    final gone = [for (final k in old.keys) if (!fresh.containsKey(k)) k];
    final changed = [for (final e in fresh.entries) if (old[e.key] != e.value) e];
    db.execute('BEGIN IMMEDIATE');
    try {
      if (gone.isNotEmpty) {
        final del = db.prepare('DELETE FROM docs WHERE doc=? AND part=? AND key=?');
        for (final k in gone) {
          final i = k.indexOf('\u0000');
          del.execute([doc, k.substring(0, i), k.substring(i + 1)]);
        }
        del.close();
      }
      if (changed.isNotEmpty) {
        final ins = db.prepare('INSERT OR REPLACE INTO docs (doc, part, key, value) VALUES (?, ?, ?, ?)');
        for (final e in changed) {
          final i = e.key.indexOf('\u0000');
          ins.execute([doc, e.key.substring(0, i), e.key.substring(i + 1), e.value]);
        }
        ins.close();
      }
      db.execute('INSERT OR REPLACE INTO doc_info (doc, updated_at) VALUES (?, ?)',
          [doc, DateTime.now().millisecondsSinceEpoch / 1000.0]);
      db.execute('COMMIT');
    } catch (_) {
      try {
        db.execute('ROLLBACK');
      } catch (_) {}
      _rows.remove(key);
      rethrow;
    }
    _remember(key, fresh);
    _checkpoint(db, 'PASSIVE');
    return gone.length + changed.length;
  }

  /// v3.7.7: move the write-ahead log into steam_cache.db right away, so other programs
  /// (DB Browser for SQLite …) see the data in the file itself, not only in steam_cache.db-wal.
  static void _checkpoint(Database db, String mode) {
    if (_memoryOnly) return;
    try {
      db.execute('PRAGMA wal_checkpoint($mode)');
    } catch (_) {
      // busy (a reader): the next save or the close does it
    }
  }

  /// Stores [payload] as the document of the cache file [path]. Returns how many rows changed.
  static int save(String path, Map payload) {
    final (folder, doc) = _split(path);
    try {
      return _write(_connect(folder), folder, doc, payload);
    } on SqliteException catch (e) {
      throw FileSystemException('cache database: ${e.message}', dbPath(folder));
    }
  }

  // v3.7.7: "refresh" keeps a cache and only makes every entry old, so its next use asks Steam
  // again entry by entry (Tobias: refresh goes over what is there, only "delete" empties).
  static const stampKeys = {'t', 'checked_at', 'fetched', 'fetched_at', 'details_at', 'names_time', 'time', 'orders_time'};

  static Object? _expired(Object? node) {
    if (node is Map) {
      return {
        for (final e in node.entries)
          e.key: (stampKeys.contains(e.key) && e.value is num) ? 0 : _expired(e.value),
      };
    }
    if (node is List && node.length == 2 && node[1] is num && (node[1] as num) > 1e9) {
      return [_expired(node[0]), 0]; // [value, unix time] pairs (store tags)
    }
    if (node is List) return [for (final v in node) _expired(v)];
    return node;
  }

  /// Keeps every entry of a self-filling cache but marks it old. True when there was one.
  static bool expire(String path) {
    final payload = load(path);
    if (payload == null || payload.isEmpty) return false;
    save(path, _expired(payload) as Map);
    _wipe(path);
    return true;
  }

  static final Map<String, int> _wiped = {}; // how often a document was marked old or deleted in this run

  static String _wipeKey(String path) {
    final (folder, doc) = _split(path);
    return '${_folderKey(folder)}|$doc';
  }

  static void _wipe(String path) => _wiped[_wipeKey(path)] = generation(path) + 1;

  /// v4.5.7: changes when the cache was refreshed or deleted by hand. An object that keeps the document in
  /// memory reads it again then, instead of writing its old state back.
  static int generation(String path) => _wiped[_wipeKey(path)] ?? 0;

  /// Forget one cache (the old JSON file counts too).
  static bool delete(String path) {
    _wipe(path);
    final (folder, doc) = _split(path);
    final db = _connect(folder);
    db.execute('DELETE FROM docs WHERE doc=?', [doc]);
    var removed = db.updatedRows > 0;
    db.execute('DELETE FROM doc_info WHERE doc=?', [doc]);
    removed = removed || db.updatedRows > 0;
    _rows.remove('${_folderKey(folder)}|$doc');
    if (!_memoryOnly && _deleteLegacy(folder, doc)) removed = true;
    return removed;
  }

  /// Forget every cache in [folder] and shrink the file. Returns how many there were.
  static int deleteAll(String folder) {
    final db = _connect(folder);
    final docs = [for (final r in db.select('SELECT doc FROM doc_info')) r['doc'] as String];
    db.execute('DELETE FROM docs');
    db.execute('DELETE FROM doc_info');
    for (final d in docs) {
      _rows.remove('${_folderKey(folder)}|$d');
      _wipe('$folder$_sep$d.json');
    }
    vacuum(folder);
    return docs.length;
  }

  static void vacuum(String folder) {
    final db = _connect(folder);
    if (_memoryOnly) return;
    try {
      db.execute('PRAGMA wal_checkpoint(TRUNCATE)');
      db.execute('VACUUM');
    } catch (_) {}
  }

  /// Writes one cache as a readable JSON file.
  static bool exportJson(String path, String target) {
    final data = load(path);
    if (data == null) return false;
    final f = File(target);
    f.parent.createSync(recursive: true);
    f.writeAsStringSync(readableJson(data));
    return true;
  }

  /// `{doc: {"rows": n, "bytes": size, "updated_at": t}}` for the settings.
  static Map<String, Map<String, num>> info(String folder) {
    final db = _connect(folder);
    final out = <String, Map<String, num>>{};
    for (final r in db.select('SELECT doc, updated_at FROM doc_info')) {
      out[r['doc'] as String] = {'rows': 0, 'bytes': 0, 'updated_at': (r['updated_at'] as num).toDouble()};
    }
    // v3.7.7: size = every row of the document; entries = the rows of its main list
    // ("items" where there is one, e.g. the Free Packages: not their achievement counts).
    for (final r in db.select(
        "SELECT doc, part, COUNT(*) AS n, SUM(LENGTH(value)) AS b FROM docs GROUP BY doc, part")) {
      final m = out[r['doc'] as String];
      if (m == null) continue;
      final part = r['part'] as String;
      final n = r['n'] as int;
      m['bytes'] = (m['bytes'] ?? 0) + ((r['b'] as int?) ?? 0);
      if (part.isEmpty) continue;
      if (part == 'items') {
        m['rows'] = n;
        m['main'] = 1;
      } else if (m['main'] != 1) {
        m['rows'] = (m['rows'] ?? 0) + n;
      }
    }
    for (final m in out.values) {
      m.remove('main');
    }
    // v4.5.7: a list that is still small lies in one row; its entries count all the same
    for (final e in out.entries) {
      if (e.value['rows'] != 0) continue;
      e.value['rows'] = _smallEntries([
        for (final r in db.select("SELECT value FROM docs WHERE doc=? AND part=''", [e.key])) r['value'] as String,
      ]);
    }
    return out;
  }

  /// The entries of the longest map or list among the top-level values. A map of whole lists
  /// (`{"badges": {"rows": [...]}, ...}`, the inventory) counts what is in them.
  static int _smallEntries(Iterable<String> values) {
    var longest = 0;
    for (final text in values) {
      if (!text.startsWith('{') && !text.startsWith('[')) continue;
      final Object? value;
      try {
        value = jsonDecode(text);
      } on FormatException {
        continue;
      }
      var n = value is Map ? value.length : (value as List).length;
      if (value is Map) {
        final lists = [for (final v in value.values) if (v is Map && v['rows'] is List) (v['rows'] as List).length];
        if (lists.isNotEmpty) n = lists.fold(0, (a, b) => a + b);
      }
      if (n > longest) longest = n;
    }
    return longest;
  }

  /// Bytes the database takes on disk (with its write-ahead log); 0 in RAM-only mode.
  static int fileSize(String folder) {
    if (_memoryOnly) return 0;
    var total = 0;
    for (final s in ['', '-wal', '-shm']) {
      try {
        total += File('${dbPath(folder)}$s').lengthSync();
      } catch (_) {}
    }
    return total;
  }

  static List<String> legacyJsonFiles(String folder, Iterable<String> names) =>
      [for (final n in names) if (File('$folder$_sep$n').existsSync()) n];

  static String getMeta(String folder, String key, [String fallback = '']) {
    final rs = _connect(folder).select('SELECT value FROM meta WHERE key=?', [key]);
    return rs.isEmpty ? fallback : rs.first['value'] as String;
  }

  static void setMeta(String folder, String key, String value) =>
      _connect(folder).execute('INSERT OR REPLACE INTO meta (key, value) VALUES (?, ?)', [key, value]);

  /// Moves the caches of [folder] between the file and RAM without losing them.
  static void switchStorage(String folder, bool memory, {bool deleteFile = false}) {
    if (memory == _memoryOnly) return;
    final src = _connect(folder);
    final Database dst;
    if (memory) {
      dst = sqlite3.copyIntoMemory(src);
      _prepare(dst);
    } else {
      Directory(folder).createSync(recursive: true);
      for (final s in ['', '-wal', '-shm']) {
        try {
          File('${dbPath(folder)}$s').deleteSync();
        } catch (_) {}
      }
      src.execute('VACUUM INTO ?', [dbPath(folder)]);
      dst = _open(folder, false);
    }
    closeAll();
    _memoryOnly = memory;
    _conns[_folderKey(folder)] = dst;
    if (memory && deleteFile) {
      for (final s in ['', '-wal', '-shm']) {
        try {
          File('${dbPath(folder)}$s').deleteSync();
        } catch (_) {}
      }
    }
  }
}
