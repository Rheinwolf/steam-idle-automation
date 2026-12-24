import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:isolate';
import 'dart:math' as math;
import 'dart:typed_data';

import 'cache_dir.dart';
import 'config_store.dart';
import 'folder_merge.dart';
import 'handoff.dart';
import 'master_key.dart';
import 'safe_store.dart';
import 'store_pictures.dart' show PictureEngine;

/// v4.2.6: moves the folders of the program: copy every file, compare it, only then delete the original.
///
/// Same places, files and rules as `folder_move.py` in the Python app. Backups and the log move at once; what is
/// open all the time (settings, caches, store pictures) is copied while the program runs, and a journal beside
/// `location.json` lets the next start finish the move before anything opens a file.
const String kData = 'data', kCache = 'cache', kPictures = 'pictures', kSaves = 'saves', kShots = 'shots', kLogs = 'logs';
const List<String> kFolderPlaces = [kData, kCache, kPictures, kSaves, kShots, kLogs];
const Set<String> kAfterRestart = {kData, kCache, kPictures};

/// Targets besides a path; the last two only for [kData].
const String kStandard = '', kInAppData = ':appdata', kPortable = ':local';

/// config.json: the key of a place.
const Map<String, String> kFolderKey = {
  kCache: 'cache_dir',
  kPictures: 'spic_folder',
  kSaves: 'savegame_dir',
  kShots: 'shots_backup_dir',
  kLogs: 'log_dir',
};
const Map<String, String> _subfolder = {
  kCache: 'cache',
  kPictures: 'cache',
  kSaves: 'savegames',
  kShots: 'screenshots',
  kLogs: '',
};
const List<String> kMoveCompare = ['content', 'size'];
const List<String> kMoveOriginals = ['delete', 'keep'];
const String kAdopt = 'adopt', kReplace = 'replace', kMerge = 'merge';
const String _app = 'Steam Idle Automation';
const String _part = '.sia-part', _replaced = '_replaced';
const int _chunk = 4 * 1024 * 1024, _spare = 200 * 1024 * 1024;

final String _sep = Platform.pathSeparator;

/// Nothing was switched, the originals are complete. Texts: `fold_err_<code>`.
class MoveError implements Exception {
  const MoveError(this.code, [this.path = '', this.detail = '']);

  final String code, path, detail;

  List<String> toJson() => [code, path, detail];

  @override
  String toString() => '$code: $path $detail'.trim();
}

// -- which files are ours ------------------------------------------------------------------------------
const String _side = r'(?:\.(?:bak|corrupt)[\w.-]*)?';
final RegExp _dataFile = RegExp(
    '^(?:(?:config|done|achievements_done|claimed_free|free_watch|free_live|eta_stats|first_seen|event_helper|own_games|own_prices|tripwire|'
    'own_times|rank_hunter|keys_redeemed|licence|market_log|morning_report|rgb_restore|wishlist_alerts|phone_push|resume|remote_tls|window_python|window_qt|window_flutter|'
    'update_auto_python|update_auto_flutter|update_watch_python|update_watch_flutter|update_handoff_python|'
    'update_handoff_flutter|update_leftovers_python|update_leftovers_flutter|version_back_python|version_back_flutter|play_history_\\d{4})\\.json$_side'
    r'|remote_tls_(?:cert|key)\.pem|(?:lib)?steam_api(?:64)?\.(?:dll|so|dylib))$',
    caseSensitive: false);
const List<String> _dataDirs = ['accounts', 'collections_backup', 'stats_backups', 'steam_login_profile', 'version_backups'];
final RegExp _cacheFile = RegExp(
    '^(?:${[
      ...CacheDir.files,
      'workshop_details.json',
      'market_prices.json',
      'trade_stock.json',
      'ludusavi_manifest.json',
    ].map(RegExp.escape).join('|')})(?:-wal|$_side)\$',
    caseSensitive: false);
final RegExp _cover = RegExp(r'^(?:\d+\.(?:jpg|png|webp)|pictures\.json)$', caseSensitive: false);
final RegExp _pictureFile = RegExp(r'^store_pictures\.db(?:-wal)?$', caseSensitive: false);
final RegExp _shotFile = RegExp(r'^screenshots-[\w.-]+\.zip$', caseSensitive: false);
final RegExp _logFile = RegExp(r'^steam_idle\.log(?:\.\d+)?$', caseSensitive: false);
final RegExp _saveDir = RegExp(r'^(?:\d+|editor|registry)$');
final RegExp _litter = RegExp(r'^(.*)(?:\.lock|\.tmp|-shm)$', caseSensitive: false);

String _base(String path) => path.split(RegExp(r'[\\/]')).lastWhere((p) => p.isNotEmpty, orElse: () => path);

String _join(String a, String b) => a.endsWith(_sep) ? '$a$b' : '$a$_sep$b';

List<FileSystemEntity> _names(String folder) {
  try {
    return Directory(folder).listSync(followLinks: false)..sort((a, b) => a.path.compareTo(b.path));
  } on FileSystemException {
    return const [];
  }
}

Iterable<String> _plain(String folder, RegExp pattern) =>
    [for (final e in _names(folder)) if (e is File && pattern.hasMatch(_base(e.path))) _base(e.path)];

Iterable<String> _tree(String folder, String name) sync* {
  for (final e in _names(_join(folder, name))) {
    final rel = '$name$_sep${_base(e.path)}';
    if (e is Directory) yield* _tree(folder, rel);
    if (e is File && !rel.endsWith(_part)) yield rel;
  }
}

/// Every file of [place] that lies in [folder], as a relative path. Unknown files are left out.
Iterable<String> filesOf(String place, String folder) sync* {
  switch (place) {
    case kData:
      yield* _plain(folder, _dataFile);
      for (final d in _dataDirs) {
        if (FileSystemEntity.isDirectorySync(_join(folder, d)) && !FileSystemEntity.isLinkSync(_join(folder, d))) {
          yield* _tree(folder, d);
        }
      }
    case kCache:
      yield* _plain(folder, _cacheFile);
      yield* _plain(_join(folder, 'cover_cache'), _cover).map((n) => 'cover_cache$_sep$n');
    case kPictures:
      yield* _plain(folder, _pictureFile);
    case kSaves:
      for (final e in _names(folder)) {
        if (e is Directory && _saveDir.hasMatch(_base(e.path))) yield* _tree(folder, _base(e.path));
      }
    case kShots:
      yield* _plain(folder, _shotFile);
    case kLogs:
      yield* _plain(folder, _logFile);
  }
}

// -- where everything lies -----------------------------------------------------------------------------
/// What the plan needs to know about the settings.
class FolderSettings {
  FolderSettings({required this.data, required Map<String, String> values, this.compare = 'content', this.originals = 'delete', this.connect = kPreferOld})
      : values = {for (final e in values.entries) e.key: e.value.trim()};

  /// Straight from the values of config.json.
  factory FolderSettings.of(String data, Map<String, Object?> raw) => FolderSettings(
        data: data,
        values: {for (final k in [...kFolderKey.values, 'spic_place']) k: '${raw[k] ?? ''}'},
        compare: kMoveCompare.contains(raw['move_compare']) ? '${raw['move_compare']}' : kMoveCompare.first,
        originals: kMoveOriginals.contains(raw['move_originals']) ? '${raw['move_originals']}' : kMoveOriginals.first,
        connect: kConnectSettings.contains(raw['connect_settings']) ? '${raw['connect_settings']}' : kPreferOld,
      );

  final String data, compare, originals;

  /// v4.5.8: whose settings count when an old folder is connected.
  final String connect;
  final Map<String, String> values;

  String own(String place) => values[kFolderKey[place]] ?? '';

  String current(String place) {
    if (place == kData) return data;
    final mine = own(place);
    final cache = CacheDir.check(own(kCache), data) ?? defaultPlace(kCache, data);
    if (place == kCache) return cache;
    if (place == kLogs) return CacheDir.check(mine, data) ?? data;
    if (place != kPictures) return mine.isEmpty ? defaultPlace(place, data) : mine;
    final want = CacheDir.check(mine, data) ?? cache;
    final last = CacheDir.check(values['spic_place'] ?? '', data);
    bool has(String folder) => File(_join(folder, 'store_pictures.db')).existsSync();
    return last != null && !has(want) && has(last) ? last : want;
  }

  bool isDefault(String place) =>
      place == kData ? samePath(data, ConfigStore.defaultDocumentsDir()) : own(place).isEmpty;
}

/// The folder of [place] when nothing was chosen: below the data folder, pictures with the caches.
String defaultPlace(String place, String data, [String? cache]) {
  if (place == kPictures && cache != null) return cache;
  final sub = _subfolder[place] ?? '';
  return sub.isEmpty ? data : _join(data, sub);
}

String _key(String path) {
  var p = Directory(path).absolute.path;
  var rest = '';
  while (true) {
    // links are looked through as far as the folder exists
    try {
      p = Directory(p).resolveSymbolicLinksSync() + rest;
      break;
    } on FileSystemException {
      final up = Directory(p).parent.path;
      if (up == p) {
        p = p + rest;
        break;
      }
      rest = '$_sep${_base(p)}$rest';
      p = up;
    }
  }
  p = p.replaceAll('\\', '/').replaceAll(RegExp(r'/{2,}'), '/');
  if (p.length > 1) p = p.replaceAll(RegExp(r'/+$'), '');
  return Platform.isWindows ? p.toLowerCase() : p;
}

bool samePath(String a, String b) => _key(a) == _key(b);

bool _below(String inner, String outer) => _key(inner).startsWith('${_key(outer).replaceAll(RegExp(r'/+$'), '')}/');

/// The folder that is really used when [chosen] was picked: never spread files among foreign ones.
String suggestFolder(String place, String chosen) {
  if (filesOf(place, chosen).isNotEmpty || _names(chosen).isEmpty) return chosen;
  final base = _base(chosen).toLowerCase() == _app.toLowerCase() ? chosen : _join(chosen, _app);
  if (place == kData) return base;
  return place == kLogs ? _join(base, 'logs') : defaultPlace(place, base);
}

const List<String> _cloud = [
  'proton drive', 'protondrive', 'onedrive', 'dropbox', 'google drive', 'googledrive', 'my drive', 'meine ablage', //
  'icloud', 'nextcloud', 'owncloud', 'megasync', 'pcloud', 'syncthing',
];

/// A folder some program uploads all the time: bad for a database that changes every minute.
bool inCloud(String path) => path.toLowerCase().split(RegExp(r'[\\/]')).any((part) => _cloud.any(part.contains));

/// Files of one place on their way from [src] to [dst].
class MoveStep {
  MoveStep(this.place, this.src, this.dst, [this.conflict = '']);

  final String place, src, dst;

  /// [kAdopt], [kReplace], [kMerge]; '' = keep both sides.
  String conflict;

  List<String> files() => conflict == kAdopt ? const [] : filesOf(place, src).toList();

  List<String> toJson() => [place, src, dst, conflict];
}

/// Files on their way, and what the settings say afterwards.
class MovePlan {
  MovePlan(this.steps, this.changes, [this.mode = '', this.custom = '']);

  final List<MoveStep> steps;
  final Map<String, String> changes;
  final String mode, custom;

  bool get restart => steps.any((s) => kAfterRestart.contains(s.place));

  String? get newData => steps.where((s) => s.place == kData).firstOrNull?.dst;

  /// Places where settings or caches already lie: the person has to say what counts.
  List<String> taken() {
    const main = {kData: 'config.json', kCache: 'steam_cache.db', kPictures: 'store_pictures.db'};
    return [
      for (final s in steps)
        if (main[s.place] != null && File(_join(s.dst, main[s.place]!)).existsSync()) s.place,
    ];
  }

  /// [kAdopt]: use what lies there. [kReplace]: ours counts, the other files are set aside.
  /// [kMerge]: both, see `folder_merge.dart`.
  void answer(String conflict) {
    final there = taken();
    for (final s in steps) {
      if (there.contains(s.place) || there.contains(kData)) s.conflict = conflict;
    }
  }
}

String _checked(String folder, String data) => CacheDir.check(folder, data) ?? (throw MoveError('refused', folder));

/// [targets]: place -> new folder or [kStandard]. Nothing is touched yet. What lies below the data folder because
/// nobody chose a place for it goes along with the data folder.
MovePlan makeMovePlan(Map<String, String> targets, FolderSettings s) {
  var data = s.data;
  if (targets[kData] != null) {
    data = switch (targets[kData]!) {
      kStandard => ConfigStore.defaultDocumentsDir(),
      kInAppData => ConfigStore.appDataDir(),
      kPortable => ConfigStore.portableDir(),
      final folder => _checked(folder, s.data),
    };
  }
  final steps = <MoveStep>[], changes = <String, String>{};
  if (!samePath(data, s.data)) steps.add(MoveStep(kData, s.data, data));
  var cache = data;
  for (final place in kFolderPlaces.skip(1)) {
    final own = s.own(place), chosen = targets.containsKey(place);
    var want = targets[place] ?? own;
    final standard = defaultPlace(place, data, cache);
    if (want.isNotEmpty && !chosen && place != kSaves && place != kShots && CacheDir.check(want, s.data) == null) {
      want = ''; // the program does not use such a folder either
    }
    final goal = want.isEmpty ? standard : (chosen ? _checked(want, s.data) : want);
    final value = samePath(goal, standard) ? '' : goal;
    if (place == kCache) cache = goal;
    if (value != own && (chosen || value.isEmpty)) changes[kFolderKey[place]!] = value;
    final src = s.current(place);
    if (samePath(src, goal)) continue;
    steps.add(MoveStep(place, src, goal));
    if (place == kPictures && (s.values['spic_place'] ?? '').isNotEmpty) changes['spic_place'] = goal;
  }
  checkInside(steps);
  if (steps.isEmpty && changes.isEmpty) throw MoveError('same', data);
  if (steps.isEmpty || steps.first.place != kData) return MovePlan(steps, changes);
  final (mode, custom) = storageModeOf(data);
  return MovePlan(steps, changes, mode, custom);
}

/// What `location.json` says when [data] is the data folder.
(String, String) storageModeOf(String data) {
  for (final mode in const ['documents', 'appdata', 'local']) {
    if (samePath(data, ConfigStore.resolveDirForMode(mode))) return (mode, '');
  }
  return ('custom', data);
}

/// Nobody can carry a box into itself.
void checkInside(List<MoveStep> steps) {
  final trees = [
    for (final step in steps) ...[
      if (step.place == kData) for (final d in _dataDirs) _join(step.src, d),
      if (step.place == kCache) _join(step.src, 'cover_cache'),
      if (step.place == kSaves)
        for (final e in _names(step.src))
          if (_saveDir.hasMatch(_base(e.path))) e.path,
    ],
  ];
  for (final step in steps) {
    if (trees.any((t) => samePath(step.dst, t) || _below(step.dst, t))) throw MoveError('inside', step.dst);
  }
}

/// (files, bytes)
(int, int) measureStep(MoveStep step) {
  var files = 0, size = 0;
  for (final rel in step.files()) {
    final st = FileStat.statSync(_join(step.src, rel));
    if (st.type == FileSystemEntityType.notFound) continue;
    files++;
    size += st.size;
  }
  return (files, size);
}

/// What opening, naming and deleting one file weighs in the bar, next to its bytes.
const int kPerFile = 64 * 1024;

class MoveProgress {
  const MoveProgress({this.files = 0, this.totalFiles = 0, this.work = 0, this.totalWork = 0, this.name = '', this.deleting = false, this.merging = false});

  final int files, totalFiles;

  /// v4.5.6: what the bar shows: bytes copied, bytes compared and files.
  final int work, totalWork;
  final String name;
  final bool deleting, merging;

  double get share => totalWork == 0 ? 0 : (work / totalWork).clamp(0.0, 1.0);
}

class MoveResult {
  MoveResult({
    this.moved = const [],
    this.files = 0,
    this.size = 0,
    this.left = const [],
    this.both = const [],
    this.replaced = const [],
    this.adopted = const [],
    this.merged = const [],
    this.lost = const [],
    this.error,
  });

  /// (place, old folder, new folder)
  final List<(String, String, String)> moved;
  final int files, size;

  /// Originals that could not be deleted / another file of that name lay there / folders with what lay there before.
  final List<String> left, both, replaced, adopted;

  /// v4.5.8: places where both sides were put together / keys of secrets this PC cannot open.
  final List<String> merged, lost;
  final MoveError? error;
}

typedef FileRow = (int, String);

/// size and time of a file: the state of the original that was compared.
typedef FileSig = (int, int);

/// Copies the files of some steps, compares them and deletes the originals afterwards. Everything here blocks: it runs
/// in an isolate, or for a moment while nothing else may write.
class Mover {
  Mover(this.steps, {this.compare = 'content', this.originals = 'delete', this.free = const {}, String? stamp})
      : stamp = stamp ?? DateTime.now().toIso8601String().substring(0, 19).replaceAll('T', '_').replaceAll(':', '-');

  final List<MoveStep> steps;
  final String compare, originals, stamp;

  /// Room on the drive of a step in bytes, asked before (see [spaceFor]); unknown = no entry.
  final Map<int, int> free;

  final Map<FileRow, FileSig> done = {};
  final Set<FileRow> wrote = {}, both = {}, aside = {};

  /// Merging: both sides have it / written by the merger / browser profiles only we have / stands for "nothing there".
  Set<FileRow> merge = {};
  final Set<FileRow> made = {}, logins = {}, blank = {};
  String prefer = kPreferOld;
  List<String> lost = [];
  bool _merging = false;
  void Function(MoveProgress p)? report;

  /// A file that says "stop": the only thing an isolate that never waits can look at.
  String cancelFile = '';

  int _files = 0, _total = 0, _work = 0, _totalWork = 0, _goal = 0;
  String _name = '';

  static Future<Map<int, int>> spaceFor(List<MoveStep> steps) async => {
        for (var i = 0; i < steps.length; i++)
          if (await PictureEngine.freeBytes(steps[i].dst) case final n when n >= 0) i: n,
      };

  Map<String, Object?> toJson() => {
        'steps': [for (final s in steps) s.toJson()],
        'compare': compare,
        'originals': originals,
        'stamp': stamp,
        'prefer': prefer,
        'done': [for (final e in done.entries) [e.key.$1, e.key.$2, e.value.$1, e.value.$2]],
        'wrote': [for (final f in wrote) [f.$1, f.$2]],
        'both': [for (final f in both) [f.$1, f.$2]],
        'replaced': [for (final f in aside) [f.$1, f.$2]],
      };

  factory Mover.fromJson(Map<String, Object?> j, {Map<int, int> free = const {}}) {
    List<List<Object?>> rows(String key) => [for (final r in (j[key] as List? ?? const [])) (r as List).cast<Object?>()];
    final m = Mover(
      [for (final s in rows('steps')) MoveStep('${s[0]}', '${s[1]}', '${s[2]}', '${s[3]}')],
      compare: '${j['compare']}',
      originals: '${j['originals']}',
      stamp: '${j['stamp']}'.replaceAll(RegExp(r'[^\d_-]'), ''),
      free: free,
    )..prefer = j['prefer'] == kPreferNew ? kPreferNew : kPreferOld;
    for (final d in rows('done')) {
      m.done[(d[0]! as int, d[1]! as String)] = (d[2]! as int, d[3]! as int);
    }
    for (final (key, set) in [('wrote', m.wrote), ('both', m.both), ('replaced', m.aside)]) {
      set.addAll([for (final f in rows(key)) (f[0]! as int, f[1]! as String)]);
    }
    for (final (i, rel) in [...m.done.keys, ...m.wrote, ...m.both, ...m.aside]) {
      if (i < 0 || i >= m.steps.length || rel.isEmpty || rel.split(RegExp(r'[\\/]')).contains('..') ||
          rel.startsWith(RegExp(r'[\\/]|[A-Za-z]:'))) {
        throw const FormatException('a path outside of the folder');
      }
    }
    return m;
  }

  String _src(FileRow f) => _join(steps[f.$1].src, f.$2);
  String _dst(FileRow f) => _join(steps[f.$1].dst, f.$2);
  String _asideName(int i) => '${steps[i].conflict == kMerge ? kBeforeMerge : _replaced} $stamp';
  String _away(FileRow f) => _join(_join(steps[f.$1].dst, _asideName(f.$1)), f.$2);

  static FileSig? _signature(String path) {
    final st = FileStat.statSync(path);
    return st.type != FileSystemEntityType.file ? null : (st.size, st.modified.millisecondsSinceEpoch);
  }

  static bool _exists(String path) => FileSystemEntity.typeSync(path, followLinks: false) != FileSystemEntityType.notFound;

  void _watch([int more = 0]) {
    _work = math.min(_work + more, _goal);
    report?.call(MoveProgress(files: _files, totalFiles: _total, work: _work, totalWork: _totalWork, name: _name, merging: _merging));
    if (cancelFile.isNotEmpty && File(cancelFile).existsSync()) throw const MoveError('cancel');
  }

  /// Byte by byte.
  bool _equal(String a, String b) {
    final fa = File(a).openSync();
    try {
      final fb = File(b).openSync();
      try {
        if (fa.lengthSync() != fb.lengthSync()) return false;
        final ba = Uint8List(_chunk), bb = Uint8List(_chunk);
        while (true) {
          final n = _fill(fa, ba);
          if (n != _fill(fb, bb)) return false;
          if (n == 0) return true;
          final words = n >> 2, wa = Uint32List.view(ba.buffer, 0, words), wb = Uint32List.view(bb.buffer, 0, words);
          for (var i = 0; i < words; i++) {
            if (wa[i] != wb[i]) return false;
          }
          for (var i = words << 2; i < n; i++) {
            if (ba[i] != bb[i]) return false;
          }
          _watch(n);
        }
      } finally {
        fb.closeSync();
      }
    } finally {
      fa.closeSync();
    }
  }

  static int _fill(RandomAccessFile f, Uint8List into) {
    var n = 0;
    while (n < into.length) {
      final got = f.readIntoSync(into, n);
      if (got <= 0) break;
      n += got;
    }
    return n;
  }

  /// Something lies there already. False: nothing to copy (the same file, or both are kept).
  bool _makeRoom(FileRow f, FileSig sig) {
    final dst = _dst(f);
    if (wrote.contains(f) || !_exists(dst)) return true;
    if (FileSystemEntity.typeSync(dst, followLinks: false) == FileSystemEntityType.file && _equal(_src(f), dst)) {
      done[f] = sig;
      return false;
    }
    if (steps[f.$1].conflict != kReplace) {
      both.add(f);
      return false;
    }
    _setAside(f);
    return true;
  }

  void _setAside(FileRow f) {
    final away = File(_away(f));
    away.parent.createSync(recursive: true);
    if (steps[f.$1].conflict == kMerge && away.existsSync()) {
      File(_dst(f)).deleteSync(); // a second try after a crash: the first one counts
    } else {
      File(_dst(f)).renameSync(away.path);
    }
    aside.add(f);
  }

  /// [kReplace]: settings or caches of both sides must not mix, so everything of theirs goes aside. And a write-ahead
  /// log without its database would be played into ours by SQLite.
  void _clear() {
    for (var i = 0; i < steps.length; i++) {
      final step = steps[i];
      if (step.conflict == kAdopt || !kAfterRestart.contains(step.place)) continue;
      bool has(String name) => File(_join(step.dst, name)).existsSync();
      for (final rel in filesOf(step.place, step.dst).toList()) {
        final f = (i, rel);
        if (!wrote.contains(f) && !done.containsKey(f) && (step.conflict == kReplace || rel.endsWith('.db-wal') && !has(rel.substring(0, rel.length - 4)))) {
          _setAside(f);
        }
      }
      if (step.place == kData) continue;
      for (final name in const ['steam_cache.db-shm', 'store_pictures.db-shm']) {
        if (!has(name.substring(0, name.length - 4))) _drop(_join(step.dst, name));
      }
    }
  }

  static void _drop(String path) {
    try {
      File(path).deleteSync();
    } on FileSystemException {
      // not there, or somebody has it open
    }
  }

  void _copy(FileRow f, bool last) {
    final src = _src(f), dst = _dst(f);
    _name = f.$2;
    for (var attempt = 0; attempt < (last ? 4 : 1); attempt++) {
      final before = _signature(src);
      if (before == null || done[f] == before) return; // gone meanwhile (rotated log, old backup)
      if (!_makeRoom(f, before)) return;
      final part = File('$dst$_part');
      try {
        part.parent.createSync(recursive: true);
        final from = File(src).openSync(), to = part.openSync(mode: FileMode.writeOnly);
        var size = 0;
        try {
          final buffer = Uint8List(_chunk);
          for (var n = _fill(from, buffer); n > 0; n = _fill(from, buffer)) {
            to.writeFromSync(buffer, 0, n);
            size += n;
            _watch(attempt == 0 ? n : 0);
          }
          to.flushSync();
        } finally {
          from.closeSync();
          to.closeSync();
        }
        if (_signature(src) != before || size != before.$1) continue; // it was written to while we read it
        final same = compare == 'size' ? part.lengthSync() == size : _equal(src, part.path);
        if (_signature(src) != before) continue;
        if (!same) throw MoveError('different', dst);
        part.setLastModifiedSync(DateTime.fromMillisecondsSinceEpoch(before.$2));
        part.renameSync(dst);
      } finally {
        if (part.existsSync()) _drop(part.path);
      }
      wrote.add(f);
      // The clock of a file is coarse: one that was written a moment ago is looked at again by the last round.
      if (last || DateTime.now().millisecondsSinceEpoch - before.$2 > 3000) done[f] = before;
      return;
    }
    throw MoveError('busy', src);
  }

  /// Brings every file over. [last] false: the program still runs, a busy file is left for later.
  /// [MoveError] = not everything is over there; call [undo].
  void copy({bool last = true, int rounds = 4}) {
    for (var i = 0; i < steps.length; i++) {
      final step = steps[i];
      if (step.conflict != kAdopt && !Directory(step.src).existsSync() && done.keys.any((f) => f.$1 == i)) {
        throw MoveError('read', step.src); // the drive was unplugged
      }
      if (!_writable(step.dst)) throw MoveError('write', step.dst);
    }
    for (final f in wrote.toList()) {
      // a file that we copied and that the program deleted meanwhile must not come back to life
      if (_exists(_src(f))) continue;
      _drop(_dst(f));
      wrote.remove(f);
      done.remove(f);
    }
    try {
      _clear();
    } on FileSystemException catch (e) {
      throw MoveError('write', e.path ?? steps.first.dst, e.message); // another program has it open
    }
    logins.addAll({for (final f in wrote) if (loginFolderOf(f.$2) case final l when l.isNotEmpty) (f.$1, l)});
    merge = {
      for (var i = 0; i < steps.length; i++)
        if (steps[i].conflict == kMerge)
          for (final rel in steps[i].files()) if (mergeClaims(this, (i, rel))) (i, rel),
    };
    final open = <(FileRow, int)>[], room = <int, int>{};
    for (var i = 0; i < steps.length; i++) {
      for (final rel in steps[i].files()) {
        final sig = _signature(_join(steps[i].src, rel));
        if (sig == null || done[(i, rel)] == sig) continue;
        if (!merge.contains((i, rel))) open.add(((i, rel), sig.$1));
        room[i] = (room[i] ?? 0) + sig.$1;
      }
    }
    _files = 0;
    _work = 0;
    _goal = 0;
    _total = open.length;
    final passes = compare == 'size' ? 1 : 2; // every byte is written, then read again
    _totalWork = open.fold(0, (a, o) => a + o.$2) * passes + _total * kPerFile;
    if (!last) _space(room);
    for (final (f, bytes) in open) {
      _goal += bytes * passes + kPerFile;
      try {
        _copy(f, last);
      } on MoveError catch (e) {
        if (last || e.code != 'busy') rethrow;
      } on FileSystemException catch (e) {
        final code = e.osError?.errorCode ?? 0;
        if (Platform.isWindows ? code == 112 || code == 39 : code == 28 || code == 122) {
          throw MoveError('space', steps[f.$1].dst, '$_spare');
        }
        if (last || !Directory(steps[f.$1].dst).existsSync()) throw MoveError('read', _src(f), e.message);
      }
      _files++;
      _work = _goal; // also when there was nothing to copy
      _watch();
    }
    if (!last) return;
    for (var i = 0; i < steps.length; i++) {
      for (final rel in steps[i].files()) {
        final sig = both.contains((i, rel)) || merge.contains((i, rel)) ? null : _signature(_join(steps[i].src, rel));
        if (sig == null || done[(i, rel)] == sig) continue;
        if (rounds <= 0) throw MoveError('busy', _join(steps[i].src, rel));
        return copy(rounds: rounds - 1); // written to while we were busy with the others
      }
    }
  }

  static bool _writable(String folder) {
    try {
      Directory(folder).createSync(recursive: true);
      final probe = File(_join(folder, '.sia-write-test-$pid'))..writeAsStringSync('');
      probe.deleteSync();
      return true;
    } on FileSystemException {
      return false;
    }
  }

  void _space(Map<int, int> room) {
    // steps on the same drive have the same room: a sum that is too careful would refuse a move that fits
    final drives = <int, (int, int)>{};
    room.forEach((i, size) {
      final n = free[i];
      if (n == null) return;
      final (first, sum) = drives[n] ?? (i, 0);
      drives[n] = (first, sum + size);
    });
    drives.forEach((n, d) {
      if (n < d.$2 + _spare) throw MoveError('space', steps[d.$1].dst, '${d.$2 + _spare - n}');
    });
  }

  // -- for the merger (folder_merge.dart) --
  String src(FileRow f) => _src(f);
  String dst(FileRow f) => _dst(f);

  /// Where the version from before the merge lies.
  String away(FileRow f) => _away(f);
  String get nameNow => _name;
  void setAside(FileRow f) => _setAside(f);
  void copyOne(FileRow f) => _copy(f, true);
  bool same(FileRow f) => _equal(_src(f), _dst(f));
  void tick() => _watch();

  /// The bar starts again: now the files both sides have.
  void startMerge(List<FileRow> todo) {
    _merging = true;
    _files = _work = _goal = 0;
    _total = todo.length;
    _totalWork = todo.fold(0, (a, f) => a + (_signature(_src(f))?.$1 ?? 0) + kPerFile);
  }

  void nextMerge(FileRow f, void Function() work) {
    _name = f.$2;
    _goal += (_signature(_src(f))?.$1 ?? 0) + kPerFile;
    work();
    _files++;
    _work = _goal;
    _watch();
  }

  /// Everything in our file is over there: it may go like any other original.
  void finished(FileRow f) {
    if (_signature(_src(f)) case final sig?) done[f] = sig;
  }

  /// Takes back what we made at the new place; what lay there before comes back.
  void undo() {
    for (final f in wrote) {
      if (_exists(_src(f))) _drop(_dst(f)); // never delete the only copy
    }
    for (final f in made) {
      // merged files: the version from before counts again
      final away = File(_away(f)), empty = blank.contains(f);
      if (empty) aside.remove(f);
      try {
        if (empty && away.existsSync()) away.deleteSync();
        aside.contains(f) ? away.renameSync(_dst(f)) : File(_dst(f)).deleteSync();
      } on FileSystemException {
        // stays in the folder "_before_merge …"
      }
    }
    for (final f in aside) {
      try {
        if (!_exists(_dst(f))) File(_away(f)).renameSync(_dst(f));
      } on FileSystemException {
        // stays in the folder "_replaced …"
      }
    }
    for (var i = 0; i < steps.length; i++) {
      _prune([for (final f in [...wrote, ...made, ...aside]) if (f.$1 == i) _dst(f)], steps[i].dst);
      _prune([for (final f in [...aside, ...blank]) if (f.$1 == i) _away(f)], steps[i].dst);
    }
    wrote.clear();
    made.clear();
    blank.clear();
    aside.clear();
    done.clear();
  }

  /// The program uses the new place now: delete the originals. Returns what had to stay.
  List<String> clean() {
    final left = <String>[];
    if (originals == 'keep') return left;
    var gone = 0;
    done.forEach((f, sig) {
      gone++;
      report?.call(MoveProgress(
          files: gone, totalFiles: done.length, work: gone, totalWork: done.length, name: f.$2, deleting: true));
      final src = _src(f);
      if (!_exists(src)) return;
      if (_signature(src) != sig || !merge.contains(f) && !File(_dst(f)).existsSync()) {
        left.add(src); // changed since it was compared: keep it
        return;
      }
      try {
        File(src).deleteSync();
      } on FileSystemException {
        left.add(src);
      }
    });
    for (var i = 0; i < steps.length; i++) {
      _prune([for (final f in done.keys) if (f.$1 == i) _src(f)], steps[i].src);
      if (steps[i].conflict != kAdopt && !samePath(steps[i].src, steps[i].dst)) _dropEmptyTrees(steps[i]);
    }
    for (var i = 0; i < steps.length; i++) {
      // litter of the old program, then the empty folder
      final step = steps[i], ours = {for (final f in done.keys) if (f.$1 == i) _base(f.$2)};
      for (final e in _names(step.src)) {
        final of = _litter.firstMatch(_base(e.path))?.group(1);
        if (e is File && of != null && ours.any((o) => of == o || of.startsWith('$o.'))) _drop(e.path);
      }
      if (samePath(step.src, step.dst) || _below(step.dst, step.src)) continue;
      try {
        Directory(step.src).deleteSync(); // only when empty
      } on FileSystemException {
        // something else lives there
      }
    }
    return left;
  }

  MoveResult result({List<String> left = const [], MoveError? error}) => MoveResult(
        moved: [for (final s in steps) (s.place, s.src, s.dst)],
        files: done.length,
        size: done.values.fold(0, (a, s) => a + s.$1),
        left: left,
        both: [for (final f in both) _src(f)],
        replaced: {for (final f in aside) _join(steps[f.$1].dst, _asideName(f.$1))}.toList(),
        adopted: [for (final s in steps) if (s.conflict == kAdopt) s.place],
        merged: [for (final s in steps) if (s.conflict == kMerge) s.place],
        lost: lost,
        error: error,
      );
}

/// Removes folders that became empty, up to (not including) [top].
/// v4.5.6: a browser profile has folders that never held a file; they stayed behind as an empty skeleton.
void _dropEmptyTrees(MoveStep step) {
  final tops = [
    if (step.place == kData) for (final d in _dataDirs) _join(step.src, d),
    if (step.place == kSaves)
      for (final e in _names(step.src))
        if (e is Directory && _saveDir.hasMatch(_base(e.path))) e.path,
  ];
  for (final top in tops) {
    if (FileSystemEntity.typeSync(top, followLinks: false) != FileSystemEntityType.directory) continue;
    final folders = [top];
    try {
      for (final e in Directory(top).listSync(recursive: true, followLinks: false)) {
        if (e is Directory) folders.add(e.path);
      }
    } on FileSystemException {
      continue;
    }
    for (final folder in folders..sort((a, b) => b.length.compareTo(a.length))) {
      try {
        Directory(folder).deleteSync(); // only works when nothing is in it
      } on FileSystemException {
        // something is
      }
    }
  }
}

void _prune(Iterable<String> files, String top) {
  final folders = <String>{};
  for (final file in files) {
    for (var here = File(file).parent; _below(here.path, top) && folders.add(here.path); here = here.parent) {}
  }
  for (final folder in folders.toList()..sort((a, b) => b.length.compareTo(a.length))) {
    try {
      Directory(folder).deleteSync();
    } on FileSystemException {
      // not empty
    }
  }
}

// -- the switch ----------------------------------------------------------------------------------------
class FolderMove {
  static const String journalName = 'folder_move_flutter.json';

  /// What the start of the program finished; the window says so once.
  static MoveResult? finished;

  static File get _journal => File(_join(File(ConfigStore.locationPointerFile()).parent.path, journalName));

  static bool get pending => _journal.existsSync();

  static void dropJournal() {
    if (pending) Mover._drop(_journal.path);
  }

  /// The first round, beside the running program.
  static Future<Mover> copyBeside(MovePlan plan, FolderSettings s,
      {void Function(MoveProgress p)? report, String cancelFile = ''}) async {
    if (plan.steps.any((x) => x.conflict.isEmpty && plan.taken().contains(x.place))) {
      throw StateError('MovePlan.answer() first: settings or caches already lie there');
    }
    final free = await Mover.spaceFor(plan.steps);
    final start = (Mover(plan.steps, compare: s.compare, originals: s.originals)..prefer = s.connect).toJson();
    final done = await _inIsolate(_copyBeside, [start, free, cancelFile], report);
    return Mover.fromJson((done as Map).cast<String, Object?>());
  }

  static Object? _copyBeside(List<Object?> a, void Function(MoveProgress) report) {
    final m = Mover.fromJson((a[0]! as Map).cast<String, Object?>(), free: (a[1]! as Map).cast<int, int>())
      ..report = report
      ..cancelFile = a[2]! as String;
    try {
      m.copy(last: false);
    } on MoveError {
      m.undo();
      rethrow;
    } on FileSystemException catch (e) {
      m.undo();
      throw MoveError('read', e.path ?? '', e.message);
    }
    return m.toJson();
  }

  /// Backups and logs: copy the rest, switch, delete the originals. The program goes on running; nothing here waits
  /// before [switchOver], so nobody writes in between.
  static Future<MoveResult> finishNow(MovePlan plan, Mover mover, Future<void> Function(Map<String, String>) switchOver) async {
    if (plan.restart) throw StateError('this move needs a restart');
    try {
      mover.copy();
      await switchOver(plan.changes);
    } on MoveError {
      mover.undo();
      rethrow;
    } on Exception catch (e) {
      mover.undo();
      throw MoveError('write', plan.steps.isEmpty ? '' : plan.steps.first.dst, '$e');
    }
    return mover.result(left: mover.clean());
  }

  /// Everything the next start of the program needs to finish the move.
  static void saveJournal(MovePlan plan, Mover mover, FolderSettings s) {
    _journal.parent.createSync(recursive: true);
    SafeStore.atomicWriteTextSync(
        _journal.path,
        SafeStore.encode({
          'version': 1,
          'mode': plan.mode,
          'custom_dir': plan.custom,
          'changes': plan.changes,
          'before': {
            'data': s.data,
            'settings': {for (final k in plan.changes.keys) k: s.values[k] ?? ''},
          },
          ...mover.toJson(),
        }));
  }

  static Map<String, Object?> _json(String path) {
    try {
      return (jsonDecode(File(path).readAsStringSync()) as Map).cast<String, Object?>();
    } on Object {
      return {};
    }
  }

  static (MovePlan, Mover)? _readJournal(String data, Map<int, int> free) {
    try {
      final j = _json(_journal.path), before = j['before']! as Map;
      final changes = {for (final e in (j['changes']! as Map).entries) '${e.key}': '${e.value ?? ''}'};
      final config = _json(_join(data, 'config.json'));
      if (!samePath('${before['data']}', data) ||
          changes.keys.any((k) => k != 'spic_place' && !kFolderKey.containsValue(k)) ||
          (before['settings']! as Map).entries.any((e) => '${config[e.key] ?? ''}'.trim() != '${e.value ?? ''}')) {
        return null; // the folders were changed another way by now
      }
      final mover = Mover.fromJson(j, free: free), standard = ConfigStore.defaultDocumentsDir();
      for (final s in mover.steps) {
        final usual = [standard, ConfigStore.appDataDir(), ConfigStore.portableDir()];
        final known = usual.any((u) => samePath(s.dst, u) || _below(s.dst, u));
        if (!kFolderPlaces.contains(s.place) || (!known && CacheDir.check(s.dst, data) == null)) return null;
      }
      final mode = '${j['mode'] ?? ''}';
      if (mode.isNotEmpty && !const ['documents', 'appdata', 'local', 'custom'].contains(mode)) return null;
      return (MovePlan(mover.steps, changes, mode, '${j['custom_dir'] ?? ''}'), mover);
    } on Object {
      return null;
    }
  }

  /// The language of the person, before the settings are loaded for good.
  static String language() => '${_json(_join(ConfigStore.activeDataDir(), 'config.json'))['language'] ?? ''}';

  static void _changeSettings(String data, Map<String, String> changes) {
    if (changes.isEmpty) return;
    final path = _join(data, 'config.json');
    final config = _json(path);
    if (config.isEmpty && File(path).existsSync() && File(path).lengthSync() > 4) {
      throw MoveError('read', path, 'config.json');
    }
    SafeStore.atomicWriteTextSync(path, SafeStore.encode({...config, ...changes}));
  }

  /// Finishes a move at the start of the program, before any of its files is opened. Null: nothing to do.
  static MoveResult? resume({void Function(MoveProgress p)? report}) {
    if (!pending) return null;
    final old = ConfigStore.activeDataDir();
    final found = _readJournal(old, const {});
    if (found == null) {
      dropJournal();
      return null;
    }
    final (plan, mover) = found;
    mover.report = report;
    final data = plan.newData ?? old;
    try {
      mover.copy();
      if (mover.merge.isNotEmpty) mergeFolders(mover, plan.changes, data);
      _changeSettings(data, plan.changes); // in the copy when the data folder moves
      if (plan.mode.isNotEmpty) {
        final baton = File(Handoff.appFile(old));
        if (plan.steps.first.conflict == kAdopt && baton.existsSync()) {
          baton.copySync(Handoff.appFile(data)); // the running games belong to the program, not to a folder
          baton.deleteSync();
        }
        final pointer = File(ConfigStore.locationPointerFile());
        pointer.parent.createSync(recursive: true); // from here on the new folder counts
        SafeStore.atomicWriteTextSync(
            pointer.path, SafeStore.encode({'mode': plan.mode, 'custom_dir': plan.custom}));
      }
    } on Object catch (e) {
      mover.undo();
      dropJournal();
      return mover.result(error: e is MoveError ? e : MoveError('write', data, '$e'));
    }
    dropJournal();
    return mover.result(left: mover.clean());
  }

  /// [resume] beside the window that shows the progress.
  static Future<MoveResult?> resumeBeside(void Function(MoveProgress p) report) async {
    try {
      final r = await _inIsolate(_resumeBeside, [ConfigStore.pointerFileOverride, MasterKey.keyDir()], report);
      return r as MoveResult?;
    } on Object {
      return null; // a start must never fail because of this
    }
  }

  static Object? _resumeBeside(List<Object?> a, void Function(MoveProgress) report) {
    ConfigStore.pointerFileOverride = a[0] as String?;
    MasterKey.setKeyDir(a[1]! as String); // merging has to know which secrets open here
    return resume(report: report);
  }

  static Future<Object?> _inIsolate(Object? Function(List<Object?>, void Function(MoveProgress)) work, List<Object?> args,
      void Function(MoveProgress)? report) async {
    final port = ReceivePort();
    final answer = Completer<Object?>();
    port.listen((m) {
      if (m is MoveProgress) {
        report?.call(m);
        return;
      }
      port.close();
      if (answer.isCompleted) return;
      switch (m) {
        case (final MoveError e, null):
          answer.completeError(e);
        case (null, final Object? value):
          answer.complete(value);
        default:
          answer.completeError(MoveError('read', '', '$m')); // it crashed or ended by itself
      }
    });
    await Isolate.spawn(_work, (port.sendPort, work, args),
        onError: port.sendPort, onExit: port.sendPort, debugName: 'folder-move');
    return answer.future;
  }

  static void _work((SendPort, Object? Function(List<Object?>, void Function(MoveProgress)), List<Object?>) job) {
    final (port, work, args) = job;
    var next = 0;
    void report(MoveProgress p) {
      final now = DateTime.now().millisecondsSinceEpoch;
      if (now < next) return;
      next = now + 100;
      port.send(p);
    }

    try {
      port.send((null, work(args, report)));
    } on MoveError catch (e) {
      port.send((e, null));
    }
  }
}
