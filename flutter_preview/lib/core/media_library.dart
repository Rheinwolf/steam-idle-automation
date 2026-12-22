// Screenshots and Workshop files of this PC (v4.0.6): the twin of `src/steam_idle/media_library.py`.
//
// Same rules as there: Steam's list of screenshots is only changed while Steam is closed, pictures are only
// deleted after a ZIP with them was written and read back, and nothing here uploads or publishes. Both apps
// read each other's backups.

import 'dart:convert';
import 'dart:io';
import 'dart:isolate';
import 'dart:math' as math;

import 'package:archive/archive_io.dart';
import 'package:image/image.dart' as img;

import 'safe_store.dart';
import 'savegames.dart';
import 'storage.dart';

const List<String> kShotSuffixes = ['.jpg', '.jpeg', '.png'];
const List<String> kPictureSuffixes = [...kShotSuffixes, '.bmp', '.webp'];
const String kMediaManifest = 'media.json';
const String kNotUploaded = '18446744073709551615';
const int kSteamMaxSide = 16000;
const int kSteamMaxPixels = 26210175;
const int kThumbWidth = 200;

const Map<String, Object> kMediaDefaults = {
  'shots_show': 'all', 'shots_sort': 'newest', 'shots_double': 'open', 'shots_thumb_size': 160, //
  'shots_autoscan': true, 'shots_all_accounts': false, 'shots_export_kind': 'zip', 'shots_export_readable': true,
  'shots_export_folders': true, 'shots_add_date': 'file', 'shots_add_quality': 90, 'shots_add_max_side': 0,
  'shots_backup_dir': '', 'shots_backup_keep': 20, 'workshop_show': 'all', 'workshop_double': 'web',
  'workshop_titles': true,
};
const Map<String, List<String>> kMediaChoices = {
  'shots_show': ['all', 'local', 'uploaded', 'unlisted'],
  'shots_sort': ['newest', 'oldest', 'largest', 'smallest'],
  'shots_double': ['open', 'folder', 'steam'],
  'shots_export_kind': ['zip', 'folder'],
  'shots_add_date': ['file', 'now'],
  'workshop_show': ['all', 'outdated', 'problems', 'orphan'],
  'workshop_double': ['web', 'steam', 'folder'],
};
const Map<String, (int, int)> kMediaLimits = {
  'shots_thumb_size': (80, 400),
  'shots_add_quality': (50, 100),
  'shots_add_max_side': (0, kSteamMaxSide),
  'shots_backup_keep': (0, 999),
};

/// The options of the window; whatever makes no sense becomes the default.
class MediaOptions {
  MediaOptions._(this._v);

  factory MediaOptions.fromConfig(Map<String, dynamic> raw) => MediaOptions._({
        for (final MapEntry(:key, value: def) in kMediaDefaults.entries) key: _clean(key, def, raw[key]),
      });

  static Object _clean(String key, Object def, Object? value) {
    if (kMediaChoices[key] case final choices?) return choices.contains(value) ? value! : def;
    if (kMediaLimits[key] case (final low, final high)) {
      final n = value is num ? value : num.tryParse('$value'.trim());
      return n == null || !n.isFinite ? def : n.toInt().clamp(low, high);
    }
    if (def is bool) return value is bool ? value : def;
    return value == null ? def : '$value'.trim();
  }

  static final MediaOptions defaults = MediaOptions.fromConfig(const {});
  final Map<String, Object> _v;

  Map<String, dynamic> toConfig() => Map.of(_v);
  MediaOptions patched(Map<String, dynamic> patch) => MediaOptions.fromConfig({..._v, ...patch});
  bool on(String key) => _v[key] == true;
  int number(String key) => _v[key]! as int;
  String text(String key) => _v[key]! as String;
}

/// [key] is the text for the person, [values] its placeholders.
class MediaException implements Exception {
  const MediaException(this.key, [this.values = const {}]);
  final String key;
  final Map<String, Object?> values;
  @override
  String toString() => values.isEmpty ? key : '$key: ${values.values.join(' ')}';
}

// -- Valve's text format ------------------------------------------------------------------------------
/// Name and value (text or another [Vdf]) in their order; double names survive.
typedef Vdf = List<MapEntry<String, Object>>;

final RegExp _token = RegExp(r'\s*(?://[^\n]*\n\s*)*(?:"((?:[^"\\]|\\[\s\S])*)"|([{}])|([^\s"{}]+))');
const Map<String, String> _unescape = {'n': '\n', 't': '\t', r'\': r'\', '"': '"'};

Vdf parseVdf(String text) {
  if (text.startsWith('\ufeff')) text = text.substring(1);
  final Vdf root = [];
  final stack = [root];
  String? key;
  var pos = 0;
  final end = text.trimRight().length;
  while (pos < end) {
    final m = _token.matchAsPrefix(text, pos);
    if (m == null) throw FormatException('unexpected text at $pos');
    pos = m.end;
    if (m[2] == '{') {
      if (key == null) throw const FormatException('block without a name');
      final Vdf block = [];
      stack.last.add(MapEntry(key, block));
      stack.add(block);
      key = null;
    } else if (m[2] == '}') {
      if (key != null || stack.length == 1) throw const FormatException('block closed too early');
      stack.removeLast();
    } else {
      final word = m[1]?.replaceAllMapped(RegExp(r'\\([\s\S])'), (e) => _unescape[e[1]] ?? e[0]!) ?? m[3]!;
      if (key == null) {
        key = word;
      } else {
        stack.last.add(MapEntry(key, word));
        key = null;
      }
    }
  }
  if (key != null || stack.length != 1) throw const FormatException('the file ends too early');
  return root;
}

String dumpVdf(Vdf pairs, [int depth = 0]) {
  String quoted(String s) =>
      '"${s.replaceAll(r'\', r'\\').replaceAll('"', r'\"').replaceAll('\n', r'\n').replaceAll('\t', r'\t')}"';
  final tab = '\t' * depth;
  final out = StringBuffer();
  for (final MapEntry(:key, :value) in pairs) {
    out.write(value is Vdf
        ? '$tab${quoted(key)}\n$tab{\n${dumpVdf(value, depth + 1)}$tab}\n'
        : '$tab${quoted(key)}\t\t${quoted('$value')}\n');
  }
  return '$out';
}

/// First value of a name; upper and lower case do not matter to Steam either.
Object? vdfGet(Object? pairs, String name) {
  if (pairs is! Vdf) return null;
  for (final e in pairs) {
    if (e.key.toLowerCase() == name.toLowerCase()) return e.value;
  }
  return null;
}

String _str(Object? v) => v is String ? v : '';
int _int(Object? v) => v is num ? v.toInt() : int.tryParse('$v') ?? 0;
bool _digits(String s) => RegExp(r'^\d+$').hasMatch(s);
String _base(String path) => path.split(RegExp(r'[\\/]')).last;
String _suffix(String name) => name.contains('.') ? name.substring(name.lastIndexOf('.')).toLowerCase() : '';
String get _sep => Platform.pathSeparator;
String _join(List<String> parts) => parts.join(_sep);
String _two(int n) => '$n'.padLeft(2, '0');
DateTime _time(num seconds) => DateTime.fromMillisecondsSinceEpoch((seconds * 1000).round());
double _now() => DateTime.now().millisecondsSinceEpoch / 1000;

String _digitsOf(DateTime t) => '${'${t.year}'.padLeft(4, '0')}${_two(t.month)}${_two(t.day)}${_two(t.hour)}${_two(t.minute)}${_two(t.second)}';

String _stamp(num seconds) {
  final d = _digitsOf(_time(seconds));
  return '${d.substring(0, 8)}-${d.substring(8)}';
}

/// `20261221234510_1.jpg` -> time stamp, 0 if the name says nothing.
double _nameTime(String name) {
  final m = RegExp(r'^(\d{4})(\d\d)(\d\d)(\d\d)(\d\d)(\d\d)_\d+\.').firstMatch(name);
  if (m == null) return 0;
  final n = [for (var i = 1; i <= 6; i++) int.parse(m[i]!)];
  final t = DateTime(n[0], n[1], n[2], n[3], n[4], n[5]);
  return _digitsOf(t) == name.substring(0, 14) ? t.millisecondsSinceEpoch / 1000 : 0;
}

// -- screenshots ----------------------------------------------------------------------------------------
class Shot {
  const Shot(this.account, this.game, this.path, this.size, this.taken,
      {this.thumb, this.width = 0, this.height = 0, this.caption = '', this.listed = false, this.uploaded = false});
  final int account;
  final String game; // folder name: an AppID, or the long number of a shortcut
  final String path;
  final int size;
  final double taken;
  final String? thumb;
  final int width, height;
  final String caption;
  final bool listed, uploaded;

  String get name => _base(path);
  String get rel => '$game/screenshots/$name';
}

class GameShots {
  GameShots(this.game, this.name);
  final String game, name;
  final List<Shot> shots = [];
  int get size => shots.fold(0, (a, s) => a + s.size);
  double get newest => shots.fold(0.0, (a, s) => math.max(a, s.taken));
}

class ShotReport {
  final List<Shot> shots = [];
  final Map<String, String> shortcuts = {}; // names of games that are not from Steam
  final List<String> problems = [];
}

class MediaBackup {
  const MediaBackup(this.path, this.created, this.files, this.size, this.games);
  final String path;
  final double created;
  final int files, size;
  final List<String> games;
}

class MediaOutcome {
  int done = 0, size = 0, skipped = 0;
  String? backup;
  final List<String> problems = [];
}

class WorkshopItem {
  WorkshopItem(this.appid, this.item, this.library, {this.size = 0, this.updated = 0, this.state = 'ok'});
  final int appid;
  final String item, library;
  int size;
  final int updated;
  String state; // ok, outdated, gone, missing, unlisted, orphan
  String title = '';
  int latest = 0, subscribers = 0;

  String get appFolder => _join([library, 'steamapps', 'workshop', 'content', '$appid']);
  String get folder => _join([appFolder, item]);
  String get url => 'https://steamcommunity.com/sharedfiles/filedetails/?id=$item';
  String get steamUrl => 'steam://url/CommunityFilePage/$item';
}

typedef SteamRunning = Future<bool> Function();

/// (picture, JPG, small JPG, quality, longest side, most pixels) -> (width, height)
typedef PictureEncoder = Future<(int, int)> Function(String, String, String, int, int, int);

class MediaLibrary {
  MediaLibrary._();

  static const String steamShotsUrl = 'steam://open/screenshots';
  static const String detailsUrl = 'https://api.steampowered.com/ISteamRemoteStorage/GetPublishedFileDetails/v1/';
  static const int detailsBatch = 100;

  static String subscriptionsUrl(int appid) =>
      'https://steamcommunity.com/my/myworkshopfiles/?appid=$appid&browsefilter=mysubscriptions';
  static const String ownItemsUrl = 'https://steamcommunity.com/my/myworkshopfiles/';

  static String indexPath(String steam, int account) => _join([steam, 'userdata', '$account', '760', 'screenshots.vdf']);
  static String remotePath(String steam, int account) => _join([steam, 'userdata', '$account', '760', 'remote']);

  static Future<Vdf> readIndex(String path) async {
    final file = File(path);
    if (!await file.exists()) return [MapEntry('screenshots', <MapEntry<String, Object>>[])];
    final pairs = parseVdf(await file.readAsString());
    if (pairs.length != 1 || pairs.first.value is! Vdf) throw const FormatException('not a list of screenshots');
    return pairs;
  }

  static Iterable<(String, Vdf)> _entries(Vdf index) sync* {
    for (final game in index.first.value as Vdf) {
      if (game.value case final Vdf block when _digits(game.key)) {
        for (final e in block) {
          if (e.value case final Vdf entry) yield (game.key, entry);
        }
      }
    }
  }

  static String _fileOf(Vdf entry) => _str(vdfGet(entry, 'filename')).replaceAll(r'\', '/').toLowerCase();

  /// Every screenshot on the disk; [account] 0 = all accounts of this PC.
  static Future<ShotReport> scanShots(String steam, {int account = 0}) async {
    final report = ShotReport();
    for (final acc in account > 0 ? [account] : await Savegames.accounts(steam)) {
      final known = <String, Vdf>{};
      final path = indexPath(steam, acc);
      try {
        final index = await readIndex(path);
        for (final (_, e) in _entries(index)) {
          known[_fileOf(e)] = e;
        }
        if (vdfGet(index.first.value, 'shortcutnames') case final Vdf names) {
          for (final n in names) {
            if (_str(n.value).isNotEmpty) report.shortcuts[n.key] = _str(n.value);
          }
        }
      } on Exception catch (e) {
        report.problems.add('$path: $e');
      }
      for (final game in await _list(remotePath(steam, acc))) {
        final number = _base(game.path);
        if (!_digits(number)) continue;
        final folder = _join([game.path, 'screenshots']);
        for (final file in await _list(folder)) {
          final name = _base(file.path);
          if (!kShotSuffixes.contains(_suffix(name))) continue;
          final st = await file.stat();
          if (st.type != FileSystemEntityType.file) continue;
          final entry = known['$number/screenshots/$name'.toLowerCase()];
          final thumb = _join([folder, 'thumbnails', name]);
          var taken = _int(vdfGet(entry, 'creation')).toDouble();
          if (taken <= 0) taken = _nameTime(name);
          report.shots.add(Shot(acc, number, file.path, st.size, taken > 0 ? taken : st.modified.millisecondsSinceEpoch / 1000,
              thumb: await File(thumb).exists() ? thumb : null,
              width: _int(vdfGet(entry, 'width')),
              height: _int(vdfGet(entry, 'height')),
              caption: _str(vdfGet(entry, 'caption')),
              listed: entry != null,
              uploaded: !const {'', '0'}.contains(_str(vdfGet(entry, 'publishedfileid')))));
        }
      }
    }
    return report;
  }

  static Future<List<FileSystemEntity>> _list(String folder) async {
    try {
      return await Directory(folder).list(followLinks: false).toList();
    } on FileSystemException {
      return const [];
    }
  }

  static List<Shot> pick(Iterable<Shot> shots, {String show = 'all', String sort = 'newest'}) {
    final out = [
      for (final s in shots)
        if (switch (show) { 'local' => !s.uploaded, 'uploaded' => s.uploaded, 'unlisted' => !s.listed, _ => true }) s,
    ];
    num key(Shot s) => sort == 'largest' || sort == 'smallest' ? s.size : s.taken;
    final up = sort == 'oldest' || sort == 'smallest';
    out.sort((a, b) => up ? key(a).compareTo(key(b)) : key(b).compareTo(key(a)));
    return out;
  }

  static List<GameShots> byGame(Iterable<Shot> shots, String Function(String game) name) {
    final rows = <String, GameShots>{};
    for (final s in shots) {
      rows.putIfAbsent(s.game, () => GameShots(s.game, name(s.game))).shots.add(s);
    }
    return rows.values.toList()
      ..sort((a, b) => a.newest != b.newest ? b.newest.compareTo(a.newest) : a.name.toLowerCase().compareTo(b.name.toLowerCase()));
  }

  /// Only pictures directly in `userdata/<n>/760/remote/<n>/screenshots` may be changed.
  static Future<bool> isShot(String path, String steam) async {
    try {
      final base = await Directory(_join([steam, 'userdata'])).resolveSymbolicLinks();
      final real = await File(path).resolveSymbolicLinks();
      if (!real.startsWith('$base$_sep')) return false;
      final p = real.substring(base.length + 1).split(_sep);
      return p.length == 6 && _digits(p[0]) && p[1] == '760' && p[2] == 'remote' && _digits(p[3]) &&
          p[4] == 'screenshots' && kShotSuffixes.contains(_suffix(p[5]));
    } on FileSystemException {
      return false;
    }
  }

  // -- changing the list ------------------------------------------------------------------------------------
  static Future<Vdf> _load(String path) async {
    try {
      return await readIndex(path);
    } on Exception catch (e) {
      throw MediaException('med_err_index', {'detail': '$path: $e'});
    }
  }

  static Future<void> _write(String path, Vdf index, int account, String safety) async {
    final text = dumpVdf(index);
    if (dumpVdf(parseVdf(text)) != text) throw MediaException('med_err_index', {'detail': path});
    if (await File(path).exists()) {
      await Directory(safety).create(recursive: true);
      await File(path).copy(await _unique(_join([safety, 'screenshots-$account-${_stamp(_now())}.vdf'])));
      final old = [
        for (final f in await _list(safety))
          if (RegExp('^screenshots-$account-.*\\.vdf\$').hasMatch(_base(f.path))) f.path,
      ]..sort();
      for (final f in old.take(math.max(0, old.length - 20))) {
        await _unlink(f);
      }
    }
    await SafeStore.atomicWriteText(path, text, validateJson: false, keepBackup: false);
  }

  static void _put(Vdf index, String game, Vdf entry) {
    final root = index.first.value as Vdf;
    var block = vdfGet(root, game);
    if (block is! Vdf) {
      block = <MapEntry<String, Object>>[];
      final at = root.indexWhere((e) => e.key.toLowerCase() == 'shortcutnames');
      root.insert(at < 0 ? root.length : at, MapEntry(game, block));
    }
    block.add(MapEntry('${block.fold(-1, (a, e) => math.max(a, _int(e.key))) + 1}', entry));
  }

  /// Take the entries with these file names out; the rest of each game is numbered again from 0.
  static List<(String, Vdf)> _drop(Vdf index, Set<String> names) {
    final taken = <(String, Vdf)>[];
    for (final game in index.first.value as Vdf) {
      final block = game.value;
      if (block is! Vdf || !_digits(game.key)) continue;
      final rest = <Object>[];
      for (final e in block) {
        if (e.value case final Vdf entry when names.contains(_fileOf(entry))) {
          taken.add((game.key, entry));
        } else {
          rest.add(e.value);
        }
      }
      if (rest.length != block.length) {
        block
          ..clear()
          ..addAll([for (final (i, e) in rest.indexed) MapEntry('$i', e)]);
      }
    }
    return taken;
  }

  static Future<String> _unique(String path) async {
    final dot = path.lastIndexOf('.');
    var out = path;
    for (var i = 2; await File(out).exists(); i++) {
      out = '${path.substring(0, dot)}-$i${path.substring(dot)}';
    }
    return out;
  }

  static Future<void> _unlink(String path) async {
    final f = File(path);
    if (await f.exists()) await f.delete();
  }

  static Future<void> _needClosed(SteamRunning running) async {
    if (await running()) throw const MediaException('med_err_steam_runs');
  }

  // -- delete and put back --------------------------------------------------------------------------------------
  /// Move screenshots into a ZIP in [folder]. Uploaded copies on the Steam profile stay.
  static Future<MediaOutcome> delete(Iterable<Shot> wanted, String steam, String folder,
      {SteamRunning running = Savegames.steamRunning, int keep = 20, double? now}) async {
    final shots = [for (final s in wanted) if (await File(s.path).exists()) s];
    final out = MediaOutcome();
    if (shots.isEmpty) return out;
    for (final s in shots) {
      if (!await isShot(s.path, steam)) throw MediaException('med_err_place', {'path': s.path});
    }
    await _needClosed(running);
    now ??= _now();
    final names = <int, Set<String>>{};
    for (final s in shots) {
      names.putIfAbsent(s.account, () => {}).add(s.rel.toLowerCase());
    }
    final indexes = <int, Vdf>{};
    final entries = <Map<String, Object>>[];
    for (final MapEntry(key: acc, value: files) in names.entries) {
      if (!await File(indexPath(steam, acc)).exists()) continue;
      final index = indexes[acc] = await _load(indexPath(steam, acc));
      entries.addAll([for (final (g, e) in _drop(index, files)) {'account': acc, 'game': g, 'entry': _toJson(e)}]);
    }
    await Directory(folder).create(recursive: true);
    final backup = out.backup = await _unique(_join([folder, 'screenshots-${_stamp(now)}.zip']));
    final files = <String, String>{};
    for (final s in shots) {
      final base = '${s.account}/${s.game}/screenshots';
      files['$base/${s.name}'] = s.path;
      if (s.thumb != null && await File(s.thumb!).exists()) files['$base/thumbnails/${s.name}'] = s.thumb!;
    }
    final info = const JsonEncoder.withIndent(' ').convert({
      'created': now, 'files': shots.length, 'size': shots.fold<int>(0, (a, s) => a + s.size), //
      'games': ({for (final s in shots) s.game}.toList()..sort()), 'entries': entries,
    });
    try {
      final zip = ZipFileEncoder()..create(backup);
      try {
        zip.addArchiveFile(ArchiveFile.bytes(kMediaManifest, utf8.encode(info)));
        for (final MapEntry(key: name, value: path) in files.entries) {
          await zip.addFile(File(path), name, ZipFileEncoder.store); // JPG does not get smaller
        }
      } finally {
        await zip.close();
      }
      await _readBack(backup, files);
    } on Exception catch (e) {
      await _unlink(backup);
      throw MediaException('med_err_backup', {'detail': e});
    }
    await _needClosed(running); // a large backup takes a while
    for (final MapEntry(key: acc, value: index) in indexes.entries) {
      await _write(indexPath(steam, acc), index, acc, _join([folder, 'index']));
    }
    for (final s in shots) {
      try {
        await File(s.path).delete();
        if (s.thumb != null) await _unlink(s.thumb!);
        out
          ..done += 1
          ..size += s.size;
      } on FileSystemException catch (e) {
        out.problems.add('${s.name}: $e');
      }
    }
    await prune(folder, keep, spare: backup);
    return out;
  }

  static Future<void> _readBack(String backup, Map<String, String> files) async {
    final input = InputFileStream(backup);
    try {
      final zip = ZipDecoder().decodeStream(input);
      for (final MapEntry(key: name, value: path) in files.entries) {
        final got = zip.findFile(name)?.readBytes();
        final want = await File(path).readAsBytes();
        if (got == null || got.length != want.length || getCrc32(got) != getCrc32(want)) {
          throw FileSystemException('the backup could not be read back', name);
        }
      }
    } finally {
      await input.close();
    }
  }

  static Future<List<MediaBackup>> listBackups(String folder) async {
    final out = <MediaBackup>[];
    for (final f in await _list(folder)) {
      if (!RegExp(r'^screenshots-.*\.zip$').hasMatch(_base(f.path))) continue;
      final input = InputFileStream(f.path);
      try {
        final info = jsonDecode(utf8.decode(ZipDecoder().decodeStream(input).findFile(kMediaManifest)!.readBytes()!)) as Map;
        out.add(MediaBackup(f.path, (info['created'] as num).toDouble(), info['files'] as int, info['size'] as int,
            [for (final g in info['games'] as List) '$g']));
      } catch (_) {
        // not one of ours
      } finally {
        await input.close();
      }
    }
    return out..sort((a, b) => b.created.compareTo(a.created));
  }

  /// Drop the oldest backups beyond [keep]; 0 keeps all of them.
  static Future<void> prune(String folder, int keep, {String? spare}) async {
    if (keep <= 0) return;
    for (final b in (await listBackups(folder)).skip(keep)) {
      if (b.path != spare) await _unlink(b.path);
    }
  }

  /// `7/220/screenshots/[thumbnails/]x.jpg` -> (account, game, small copy?, file name); null = not ours.
  static (int, String, bool, String)? member(String name) {
    final p = name.split('/');
    final small = p.length == 5 && p[3] == 'thumbnails';
    if (p.length != 4 && !small || !_digits(p[0]) || !_digits(p[1]) || p[2] != 'screenshots') return null;
    if (name.contains(r'\') || name.contains(':') || !kShotSuffixes.contains(_suffix(p.last))) return null;
    return (int.parse(p[0]), p[1], small, p.last);
  }

  /// Put a backup back. Pictures that exist again meanwhile are left alone.
  static Future<MediaOutcome> restore(String backup, String steam, String folder,
      {SteamRunning running = Savegames.steamRunning}) async {
    await _needClosed(running);
    final out = MediaOutcome()..backup = backup;
    final saved = <int, List<(String, Vdf)>>{};
    final indexes = <int, Vdf>{};
    final input = InputFileStream(backup);
    try {
      final zip = ZipDecoder().decodeStream(input);
      final info = jsonDecode(utf8.decode(zip.findFile(kMediaManifest)!.readBytes()!)) as Map;
      for (final e in info['entries'] as List) {
        saved.putIfAbsent(_int((e as Map)['account']), () => []).add(('${e['game']}', _fromJson(e['entry'] as List)));
      }
      for (final acc in saved.keys) {
        indexes[acc] = await _load(indexPath(steam, acc));
      }
      for (final f in zip.files) {
        final place = f.isFile ? member(f.name) : null;
        if (place == null) continue;
        final (acc, game, small, name) = place;
        final target = File(_join([remotePath(steam, acc), game, 'screenshots', if (small) 'thumbnails', name]));
        if (await target.exists()) {
          if (!small) out.skipped++;
          continue;
        }
        await target.parent.create(recursive: true);
        final bytes = f.readBytes()!;
        await target.writeAsBytes(bytes, flush: true);
        final stamp = _nameTime(name);
        await target.setLastModified(_time(stamp > 0 ? stamp : info['created'] as num));
        if (!small) {
          out
            ..done += 1
            ..size += bytes.length;
        }
      }
    } on MediaException {
      rethrow;
    } catch (e) {
      throw MediaException('med_err_restore', {'detail': e});
    } finally {
      await input.close();
    }
    for (final MapEntry(key: acc, value: rows) in saved.entries) {
      final index = indexes[acc]!;
      final have = {for (final (_, e) in _entries(index)) _fileOf(e)};
      final fresh = [for (final r in rows) if (_digits(r.$1) && !have.contains(_fileOf(r.$2))) r];
      for (final (game, entry) in fresh) {
        _put(index, game, entry);
      }
      if (fresh.isNotEmpty) await _write(indexPath(steam, acc), index, acc, _join([folder, 'index']));
    }
    return out;
  }

  static List<Object> _toJson(Vdf v) => [for (final e in v) [e.key, e.value is Vdf ? _toJson(e.value as Vdf) : e.value]];
  static Vdf _fromJson(List rows) => [
        for (final r in rows)
          MapEntry('${(r as List)[0]}', r[1] is List ? _fromJson(r[1] as List) : '${r[1]}'),
      ];

  // -- own pictures into Steam -------------------------------------------------------------------------------------
  /// Any picture -> JPG as Steam wants it, plus the small copy.
  static Future<(int, int)> encodePicture(
          String source, String target, String small, int quality, int maxSide, int maxPixels) =>
      Isolate.run(() {
        var image = img.decodeImage(File(source).readAsBytesSync());
        if (image == null) throw const FormatException('not a picture');
        image = img.bakeOrientation(image);
        final factor = [
          1.0, maxSide / math.max(image.width, image.height), math.sqrt(maxPixels / (image.width * image.height)), //
        ].reduce(math.min);
        if (factor < 1) {
          image = img.copyResize(image,
              width: math.max(1, (image.width * factor).floor()),
              height: math.max(1, (image.height * factor).floor()),
              interpolation: img.Interpolation.average);
        }
        if (image.hasAlpha) {
          // JPG knows no transparency; without this it turns black
          final flat = img.Image(width: image.width, height: image.height)..clear(img.ColorRgb8(255, 255, 255));
          image = img.compositeImage(flat, image);
        }
        File(target).writeAsBytesSync(img.encodeJpg(image, quality: quality), flush: true);
        final thumb = img.copyResize(image, width: math.min(kThumbWidth, image.width), interpolation: img.Interpolation.average);
        File(small).writeAsBytesSync(img.encodeJpg(thumb, quality: 90), flush: true);
        return (image.width, image.height);
      });

  /// The pictures behind what was typed: files or folders, one per line or separated by ";".
  static Future<List<String>> picturesOf(String text) async {
    final out = <String>[];
    for (var part in text.split(RegExp(r'[;\n]'))) {
      part = part.trim().replaceAll(RegExp(r'^"|"$'), '');
      if (part.isEmpty) continue;
      if (await Directory(part).exists()) {
        out.addAll([
          for (final f in await _list(part))
            if (f is File && kPictureSuffixes.contains(_suffix(_base(f.path)))) f.path,
        ]..sort());
      } else if (await File(part).exists() && kPictureSuffixes.contains(_suffix(_base(part)))) {
        out.add(part);
      }
    }
    return out;
  }

  /// Copy pictures as JPG into a game's screenshots, so that Steam's own manager offers them for upload.
  static Future<MediaOutcome> addPictures(List<String> pictures, String steam, int account, String game, String folder,
      {SteamRunning running = Savegames.steamRunning,
      PictureEncoder encode = encodePicture,
      int quality = 90,
      int maxSide = 0,
      String date = 'file',
      String shortcut = '',
      double? now}) async {
    if (!_digits(game) || account <= 0) throw const MediaException('med_err_target');
    await _needClosed(running);
    final path = indexPath(steam, account);
    final index = await _load(path);
    final out = MediaOutcome();
    final target = _join([remotePath(steam, account), game, 'screenshots']);
    await Directory(_join([target, 'thumbnails'])).create(recursive: true);
    final made = <String>[];
    final entries = <Vdf>[];
    for (final picture in pictures) {
      var files = const <String>[];
      try {
        final taken = date == 'file' ? await File(picture).lastModified() : _time(now ?? _now());
        var i = 1;
        String name() => '${_digitsOf(taken)}_$i.jpg';
        while (await File(_join([target, name()])).exists()) {
          i++;
        }
        files = [_join([target, name()]), _join([target, 'thumbnails', name()])];
        final (width, height) = await encode(picture, files[0], files[1], quality,
            maxSide > 0 ? math.min(maxSide, kSteamMaxSide) : kSteamMaxSide, kSteamMaxPixels);
        await File(files[0]).setLastModified(taken);
        entries.add([
          for (final (k, v) in [
            ('type', '1'), ('filename', '$game/screenshots/${name()}'), //
            ('thumbnail', '$game/screenshots/thumbnails/${name()}'), ('vrfilename', ''), ('imported', '0'),
            ('width', '$width'), ('height', '$height'), ('gameid', game),
            ('creation', '${taken.millisecondsSinceEpoch ~/ 1000}'), ('caption', ''), ('Permissions', '2'),
            ('hscreenshot', kNotUploaded),
          ])
            MapEntry(k, v),
        ]);
        made.addAll(files);
        out
          ..done += 1
          ..size += await File(files[0]).length();
      } on Exception catch (e) {
        for (final f in files) {
          await _unlink(f); // only what this picture left behind
        }
        out.problems.add('${_base(picture)}: $e');
      }
    }
    if (entries.isEmpty) return out;
    try {
      await _needClosed(running);
      for (final e in entries) {
        _put(index, game, e);
      }
      if (shortcut.isNotEmpty) {
        final root = index.first.value as Vdf;
        var names = vdfGet(root, 'shortcutnames');
        if (names is! Vdf) {
          names = <MapEntry<String, Object>>[];
          root.add(MapEntry('shortcutnames', names));
        }
        if (vdfGet(names, game) == null) names.add(MapEntry(game, shortcut));
      }
      await _write(path, index, account, _join([folder, 'index']));
    } on Exception {
      for (final f in made) {
        await _unlink(f);
      }
      rethrow;
    }
    return out;
  }

  // -- export ---------------------------------------------------------------------------------------------------------
  static String safeName(String text, [String fallback = 'Steam']) {
    String trim(String s) => s.replaceAll(RegExp(r'^[ .]+|[ .]+$'), '');
    var t = trim(text.replaceAll(RegExp(r'[<>:"/\\|?*\x00-\x1f]+'), ' ').replaceAll(RegExp(r'\s+'), ' '));
    if (t.length > 80) t = trim(t.substring(0, 80));
    if (RegExp(r'^(con|prn|aux|nul|com\d|lpt\d)$', caseSensitive: false).hasMatch(t)) t += '_';
    return t.isEmpty ? fallback : t;
  }

  /// Where every picture goes, with "/" between folders. No name appears twice.
  static List<(Shot, String)> exportNames(Iterable<Shot> shots, String Function(String game) name,
      {bool readable = true, bool folders = true}) {
    final used = <String>{};
    final plan = <(Shot, String)>[];
    for (final s in shots) {
      final title = safeName(name(s.game), s.game);
      final t = _time(s.taken);
      final end = _suffix(s.name);
      final stem = readable
          ? '$title ${t.year}-${_two(t.month)}-${_two(t.day)} ${_two(t.hour)}-${_two(t.minute)}-${_two(t.second)}'
          : s.name.substring(0, s.name.length - end.length);
      final base = folders ? '$title/$stem' : stem;
      var full = '$base$end';
      for (var i = 2; !used.add(full.toLowerCase()); i++) {
        full = '$base ($i)$end';
      }
      plan.add((s, full));
    }
    return plan;
  }

  /// Copy pictures into a ZIP file or a folder. Files that are already there are never overwritten.
  static Future<MediaOutcome> export(Iterable<Shot> shots, String target, String Function(String game) name,
      {String kind = 'zip', bool readable = true, bool folders = true, void Function(int done, int total)? onProgress}) async {
    final plan = exportNames(shots, name, readable: readable, folders: folders);
    final out = MediaOutcome();
    if (plan.isEmpty) return out;
    Future<void> run(Future<void> Function(Shot, String) put) async {
      for (final (shot, rel) in plan) {
        if (!await File(shot.path).exists()) {
          out.problems.add(shot.name);
          continue;
        }
        await put(shot, rel);
        out
          ..done += 1
          ..size += shot.size;
        onProgress?.call(out.done, plan.length);
      }
    }

    if (kind != 'zip') {
      await run((shot, rel) async {
        final file = File(await _unique(_join([target, ...rel.split('/')])));
        await file.parent.create(recursive: true);
        await File(shot.path).copy(file.path);
      });
      return out;
    }
    await File(target).parent.create(recursive: true);
    final part = await _unique('$target.part');
    try {
      final zip = ZipFileEncoder()..create(part);
      try {
        await run((shot, rel) => zip.addFile(File(shot.path), rel, ZipFileEncoder.store));
      } finally {
        await zip.close();
      }
      await File(part).rename(await _unique(target));
    } finally {
      await _unlink(part);
    }
    return out;
  }

  // -- Workshop ----------------------------------------------------------------------------------------------------------
  /// Every Workshop item on the disk or in Steam's lists.
  static Future<List<WorkshopItem>> scanWorkshop(String steam, {List<String>? libraries}) async {
    libraries ??= await StorageScan.libraryFolders(steam);
    Iterable<(int, String)> numbered(List<FileSystemEntity> files, RegExp name) sync* {
      for (final f in files) {
        final m = name.firstMatch(_base(f.path));
        if (m != null) yield (int.parse(m[1]!), f.path);
      }
    }

    final manifest = RegExp(r'^appmanifest_(\d+)\.acf$'), list = RegExp(r'^appworkshop_(\d+)\.acf$'), number = RegExp(r'^(\d+)$');
    final installed = <int>{
      for (final lib in libraries)
        for (final (id, _) in numbered(await _list(_join([lib, 'steamapps'])), manifest)) id,
    };
    final items = <WorkshopItem>[];
    for (final lib in libraries) {
      final workshop = _join([lib, 'steamapps', 'workshop']);
      final listed = <int, Map<String, Vdf>>{};
      for (final (id, path) in numbered(await _list(workshop), list)) {
        try {
          final root = parseVdf(utf8.decode(await File(path).readAsBytes(), allowMalformed: true));
          listed[id] = {
            if (vdfGet(vdfGet(root, 'AppWorkshop'), 'WorkshopItemsInstalled') case final Vdf block)
              for (final e in block)
                if (e.value case final Vdf v when _digits(e.key)) e.key: v,
          };
        } on Exception {
          continue;
        }
      }
      final onDisk = <int, Set<String>>{};
      for (final (id, path) in numbered((await _list(_join([workshop, 'content']))).whereType<Directory>().toList(), number)) {
        onDisk[id] = {
          for (final (n, _) in numbered((await _list(path)).whereType<Directory>().toList(), number)) '$n',
        };
      }
      for (final id in {...listed.keys, ...onDisk.keys}.toList()..sort()) {
        final known = listed[id] ?? const {}, there = onDisk[id] ?? const {};
        for (final n in {...known.keys, ...there}.toList()..sort((a, b) => int.parse(a).compareTo(int.parse(b)))) {
          final item = WorkshopItem(id, n, lib,
              size: _int(vdfGet(known[n], 'size')),
              updated: _int(vdfGet(known[n], 'timeupdated')),
              state: !there.contains(n)
                  ? 'missing'
                  : !installed.contains(id)
                      ? 'orphan'
                      : known.containsKey(n)
                          ? 'ok'
                          : 'unlisted');
          if (item.state == 'missing') {
            item.size = 0;
          } else if (item.size == 0) {
            item.size = await StorageScan.folderSize(item.folder);
          }
          items.add(item);
        }
      }
    }
    return items;
  }

  /// Answer of Steam's public item service: id -> title, newest version, subscribers, withdrawn?
  static Map<String, Map<String, Object>> parseDetails(Object? payload) {
    final response = payload is Map ? payload['response'] : null;
    final rows = response is Map ? response['publishedfiledetails'] : null;
    return {
      for (final r in rows is List ? rows : const [])
        if (r is Map && _digits('${r['publishedfileid']}'))
          if (_int(r['result']) == 1)
            '${r['publishedfileid']}': {
              'title': '${r['title'] ?? ''}', 'latest': _int(r['time_updated']), //
              'subs': _int(r['subscriptions']), 'gone': r['banned'] == true || _int(r['banned']) != 0,
            }
          else if (_int(r['result']) == 9) // k_EResultFileNotFound: deleted or hidden
            '${r['publishedfileid']}': {'title': '', 'latest': 0, 'subs': 0, 'gone': true},
    };
  }

  static Future<Object?> postForm(String url, Map<String, String> form) async {
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 15);
    try {
      final request = await client.postUrl(Uri.parse(url));
      request.headers.contentType = ContentType('application', 'x-www-form-urlencoded');
      request.write(Uri(queryParameters: form).query);
      final answer = await request.close().timeout(const Duration(seconds: 20));
      final text = await answer.transform(utf8.decoder).join().timeout(const Duration(seconds: 30));
      if (answer.statusCode != 200) throw HttpException('HTTP ${answer.statusCode}');
      return jsonDecode(text);
    } finally {
      client.close(force: true);
    }
  }

  /// Ask for items the cache does not know or that are older than [days]. Returns how many were asked.
  static Future<int> fetchDetails(Iterable<String> ids, Map<String, dynamic> cache,
      {double days = 7, double? now, Future<Object?> Function(String, Map<String, String>) post = postForm}) async {
    now ??= _now();
    final due = [
      for (final i in ids.toSet())
        if (cache[i] is! Map || now - ((cache[i] as Map)['at'] as num? ?? 0) >= days * 86400) i,
    ];
    for (var at = 0; at < due.length; at += detailsBatch) {
      final part = due.skip(at).take(detailsBatch).toList();
      final facts = parseDetails(await post(detailsUrl, {
        'itemcount': '${part.length}',
        for (final (n, i) in part.indexed) 'publishedfileids[$n]': i,
      }));
      facts.forEach((id, f) {
        final old = cache[id];
        if (f['gone'] == true && f['title'] == '' && old is Map) f['title'] = '${old['title'] ?? ''}';
        cache[id] = {...f, 'at': now!.floor()};
      });
    }
    return due.length;
  }

  static void applyDetails(Iterable<WorkshopItem> items, Map<String, dynamic> cache) {
    for (final item in items) {
      final f = cache[item.item];
      if (f is! Map) continue;
      item
        ..title = '${f['title'] ?? ''}'
        ..latest = _int(f['latest'])
        ..subscribers = _int(f['subs']);
      if (const {'ok', 'outdated', 'gone'}.contains(item.state)) {
        item.state = f['gone'] == true ? 'gone' : (item.updated > 0 && item.latest > item.updated ? 'outdated' : 'ok');
      }
    }
  }

  static List<WorkshopItem> pickItems(Iterable<WorkshopItem> items, String show) => [
        for (final i in items)
          if (switch (show) {
            'outdated' => i.state == 'outdated',
            'problems' => !const {'ok', 'outdated'}.contains(i.state),
            'orphan' => i.state == 'orphan',
            _ => true,
          })
            i,
      ];

  /// Files of games that are not installed go to the recycle bin, one folder per game.
  static Future<MediaOutcome> clean(Iterable<WorkshopItem> items, String steam,
      {List<String>? libraries, Future<(bool, String)> Function(String path) trash = StorageScan.moveToTrash}) async {
    final out = MediaOutcome();
    libraries ??= await StorageScan.libraryFolders(steam);
    final folders = <String, List<WorkshopItem>>{};
    for (final i in items) {
      if (i.state == 'orphan') folders.putIfAbsent(i.appFolder, () => []).add(i);
    }
    for (final MapEntry(key: folder, value: rows) in folders.entries) {
      var there = false; // installed since the list was made?
      for (final lib in libraries) {
        there = there || await File(_join([lib, 'steamapps', 'appmanifest_${rows.first.appid}.acf'])).exists();
      }
      if (there) continue;
      if (!StorageScan.isSafeLeftover(folder, rows.first.library)) {
        out.problems.add(folder);
        continue;
      }
      final (ok, detail) = await trash(folder);
      if (ok) {
        out
          ..done += 1
          ..size += rows.fold(0, (a, i) => a + i.size);
      } else {
        out.problems.add('$folder: $detail');
      }
    }
    return out;
  }
}
