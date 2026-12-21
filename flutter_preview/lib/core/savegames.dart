// Savegame manager (checklist item A), mirror of src/steam_idle/savegames.py.
//
// Steam keeps a local copy of every game's cloud saves in
// <Steam>/userdata/<account id>/<appid>/remote. This lists those folders, packs one
// into <backup dir>/<appid>/<YYYYmmdd-HHMMSS>.zip (with backup.json inside) and
// unpacks a ZIP back into place. A restore first backs up the current files
// ("before-restore"); entries with ".." or absolute paths are refused; old manual
// backups beyond `keep` are pruned, safety backups never. Same ZIP format as the
// Python app, so both apps can restore each other's backups.
//
// v3.8.2: a backup can also hold the save places of the Ludusavi manifest (ludusavi.dart):
// `files/<n>/…` per found file/folder (recorded in backup.json with its portable path) and on
// Windows the registry keys as `registry/<n>.reg` (reg export / reg import).

import 'dart:convert';
import 'dart:io';

import 'package:archive/archive.dart';

import 'ludusavi.dart';

const int kSteamId64Base = 76561197960265728;

class SaveSet {
  SaveSet(
      {required this.account,
      required this.appid,
      required this.path,
      this.files = 0,
      this.size = 0,
      this.modified = 0,
      this.name = '',
      List<LudLocation>? locations,
      List<LudRegistryKey>? registry})
      : locations = locations ?? [],
        registry = registry ?? [];
  final int account;
  final int appid;
  final String? path; // Steam's cloud folder (.../remote); null = only Ludusavi places
  int files;
  int size;
  double modified; // seconds since epoch
  String name;
  List<LudLocation> locations;
  List<LudRegistryKey> registry;

  /// "cloud", "ludusavi" or "both".
  String get source {
    final extra = locations.isNotEmpty || registry.isNotEmpty;
    return path != null && extra ? 'both' : (extra ? 'ludusavi' : 'cloud');
  }
}

class SaveBackup {
  SaveBackup(
      {required this.path,
      required this.appid,
      required this.created,
      this.files = 0,
      this.size = 0,
      this.tag = Savegames.tagManual,
      this.name = '',
      this.locations = const [],
      this.registry = const [],
      this.hasRemote = true});
  final String path;
  final int appid;
  final double created;
  final int files;
  final int size;
  final String tag;
  final String name;
  final List<Map> locations; // [{n, portable, original, kind}]
  final List<Map> registry; // [{n, key}]
  final bool hasRemote;
}

class RestoreResult {
  RestoreResult(this.ok, {this.files = 0, this.safetyBackup, this.detail = '', this.skipped = 0, this.registry = 0});
  final bool ok;
  final int files;
  final String? safetyBackup;
  final String detail;
  final int skipped;
  final int registry;
}

/// A game's saves are larger than the safety brake allows.
class SaveTooBig implements Exception {
  SaveTooBig(this.detail);
  final String detail;
  @override
  String toString() => detail;
}

class Savegames {
  static const int defaultKeep = 10;
  static const String manifest = 'backup.json';
  static const String tagManual = 'manual';
  static const String tagBeforeRestore = 'before-restore';
  static const Set<int> skipAppIds = {7, 760, 241100};
  static String get _sep => Platform.pathSeparator;

  static int normalizeKeep(Object? value) {
    final n = int.tryParse('${value ?? ''}'.trim());
    if (n == null) return defaultKeep;
    return n.clamp(0, 999);
  }

  static int accountId(String steamId) {
    final t = steamId.trim();
    if (!RegExp(r'^\d+$').hasMatch(t)) return 0;
    final n = int.parse(t);
    return n >= kSteamId64Base ? n - kSteamId64Base : n;
  }

  static Future<List<File>> _files(String root) async {
    final dir = Directory(root);
    if (!await dir.exists()) return [];
    final out = <File>[];
    try {
      await for (final e in dir.list(recursive: true, followLinks: false)) {
        if (e is File) out.add(e);
      }
    } on FileSystemException {
      return out;
    }
    out.sort((a, b) => a.path.compareTo(b.path));
    return out;
  }

  static String _rel(String root, String path) {
    var r = path.substring(root.length);
    while (r.startsWith('/') || r.startsWith('\\')) {
      r = r.substring(1);
    }
    return r.replaceAll('\\', '/');
  }

  static Future<List<int>> accounts(String steam) async {
    final base = Directory('$steam${_sep}userdata');
    if (!await base.exists()) return [];
    final out = <int>[];
    await for (final e in base.list()) {
      final name = e.uri.pathSegments.where((s) => s.isNotEmpty).last;
      final n = int.tryParse(name);
      if (e is Directory && n != null && n > 0) out.add(n);
    }
    out.sort();
    return out;
  }

  /// All cloud-save folders with at least one file; account 0 = every account.
  static Future<List<SaveSet>> scan(String steam, {int account = 0, String Function(int appid)? names}) async {
    final result = <SaveSet>[];
    for (final acc in account != 0 ? [account] : await accounts(steam)) {
      final base = Directory('$steam${_sep}userdata$_sep$acc');
      if (!await base.exists()) continue;
      await for (final e in base.list()) {
        if (e is! Directory) continue;
        final name = e.uri.pathSegments.where((s) => s.isNotEmpty).last;
        final appid = int.tryParse(name);
        if (appid == null || skipAppIds.contains(appid)) continue;
        final remote = '${e.path}${_sep}remote';
        final files = await _files(remote);
        if (files.isEmpty) continue;
        var size = 0;
        var newest = 0.0;
        for (final f in files) {
          try {
            final st = await f.stat();
            size += st.size;
            final m = st.modified.millisecondsSinceEpoch / 1000;
            if (m > newest) newest = m;
          } on FileSystemException {
            continue;
          }
        }
        result.add(SaveSet(
            account: acc, appid: appid, path: remote, files: files.length, size: size, modified: newest,
            name: names != null ? names(appid) : 'App $appid'));
      }
    }
    result.sort((a, b) {
      final c = a.name.toLowerCase().compareTo(b.name.toLowerCase());
      return c != 0 ? c : a.account.compareTo(b.account);
    });
    return result;
  }

  static String _two(int n) => n.toString().padLeft(2, '0');

  static String stamp(double seconds) {
    final d = DateTime.fromMillisecondsSinceEpoch((seconds * 1000).round());
    return '${d.year}${_two(d.month)}${_two(d.day)}-${_two(d.hour)}${_two(d.minute)}${_two(d.second)}';
  }

  static String _unique(String path) {
    if (!File(path).existsSync()) return path;
    final dot = path.lastIndexOf('.');
    for (var i = 2; i < 1000; i++) {
      final cand = '${path.substring(0, dot)}-$i${path.substring(dot)}';
      if (!File(cand).existsSync()) return cand;
    }
    return path;
  }

  /// Adds the Ludusavi finds to the cloud folders, one row per game.
  /// Index of the save set of [appid] in [saves] (the one with the most files when
  /// there are several, e.g. one per Steam account), or null.
  static int? findIndex(List<SaveSet> saves, int appid) {
    int? best;
    for (var i = 0; i < saves.length; i++) {
      if (saves[i].appid != appid) continue;
      if (best == null || saves[i].files > saves[best].files) best = i;
    }
    return best;
  }

  static List<SaveSet> merge(List<SaveSet> saves, Iterable<LudFound> found, {int account = 0}) {
    final out = [...saves];
    final byApp = <int, SaveSet>{};
    for (final s in out) {
      byApp.putIfAbsent(s.appid, () => s);
    }
    for (final f in found) {
      var s = byApp[f.appid];
      if (s == null) {
        s = SaveSet(account: account, appid: f.appid, path: null, name: f.name);
        byApp[f.appid] = s;
        out.add(s);
      }
      s.locations = [...f.locations];
      s.registry = [...f.registry];
      s.files += f.files;
      s.size += f.size;
      for (final l in f.locations) {
        final m = _newest(l.path);
        if (m > s.modified) s.modified = m;
      }
      if ((s.name.isEmpty || s.name.startsWith('App ')) && f.name.isNotEmpty) s.name = f.name;
    }
    out.sort((a, b) {
      final c = a.name.toLowerCase().compareTo(b.name.toLowerCase());
      return c != 0 ? c : a.account.compareTo(b.account);
    });
    return out;
  }

  static double _newest(String path) {
    var best = 0.0;
    try {
      final type = FileSystemEntity.typeSync(path);
      final items = type == FileSystemEntityType.directory
          ? Directory(path).listSync(recursive: true, followLinks: false).whereType<File>()
          : [File(path)];
      for (final f in items) {
        final m = f.statSync().modified.millisecondsSinceEpoch / 1000;
        if (m > best) best = m;
      }
    } catch (_) {}
    return best;
  }

  static Future<bool> _regExport(String key, String out) async {
    if (!Platform.isWindows) return false;
    try {
      final r = await Process.run('reg', ['export', key.replaceAll('/', r'\'), out, '/y']);
      return r.exitCode == 0 && File(out).existsSync();
    } catch (_) {
      return false;
    }
  }

  static Future<bool> _regImport(String path) async {
    if (!Platform.isWindows) return false;
    try {
      return (await Process.run('reg', ['import', path])).exitCode == 0;
    } catch (_) {
      return false;
    }
  }

  static Future<ArchiveFile> _entry(File f, String name) async {
    final bytes = await f.readAsBytes();
    final entry = ArchiveFile.bytes(name, bytes);
    try {
      entry.lastModTime = (await f.lastModified()).millisecondsSinceEpoch ~/ 1000;
    } on FileSystemException {
      // keep default time
    }
    return entry;
  }

  /// Packs `save.path` (+ its Ludusavi places) into `destRoot/<appid>/<stamp>.zip`.
  static Future<SaveBackup> backup(SaveSet save, String destRoot,
      {String tag = tagManual, int keep = defaultKeep, double? now, int maxFiles = 0, int maxBytes = 0,
      bool registry = true}) async {
    final t = now ?? DateTime.now().millisecondsSinceEpoch / 1000;
    if (maxFiles > 0 && save.files > maxFiles) throw SaveTooBig('${save.files} files > $maxFiles');
    if (maxBytes > 0 && save.size > maxBytes) throw SaveTooBig('${save.size} bytes > $maxBytes');
    final folder = Directory('$destRoot$_sep${save.appid}');
    await folder.create(recursive: true);
    final suffix = tag == tagManual ? '' : '-$tag';
    final target = _unique('${folder.path}$_sep${stamp(t)}$suffix.zip');
    final archive = Archive();
    var count = 0;
    var size = 0;
    final remote = save.path;
    if (remote != null) {
      for (final f in await _files(remote)) {
        final e = await _entry(f, 'remote/${_rel(remote, f.path)}');
        archive.addFile(e);
        count++;
        size += e.size;
      }
    }
    final locations = <Map<String, Object>>[];
    for (var n = 0; n < save.locations.length; n++) {
      final loc = save.locations[n];
      var c = 0;
      if (loc.kind == 'file') {
        final f = File(loc.path);
        if (await f.exists()) {
          final e = await _entry(f, 'files/$n/${loc.path.split(RegExp(r'[\\/]')).last}');
          archive.addFile(e);
          c++;
          size += e.size;
        }
      } else {
        for (final f in await _files(loc.path)) {
          final e = await _entry(f, 'files/$n/${_rel(loc.path, f.path)}');
          archive.addFile(e);
          c++;
          size += e.size;
        }
      }
      count += c;
      locations.add({'n': n, 'portable': loc.portable, 'original': loc.path, 'kind': loc.kind, 'files': c});
    }
    final regMeta = <Map<String, Object>>[];
    if (registry && save.registry.isNotEmpty) {
      final td = await Directory.systemTemp.createTemp('sia_reg');
      try {
        for (var n = 0; n < save.registry.length; n++) {
          final out = '${td.path}$_sep$n.reg';
          if (await _regExport(save.registry[n].key, out)) {
            archive.addFile(await _entry(File(out), 'registry/$n.reg'));
            regMeta.add({'n': n, 'key': save.registry[n].key});
          }
        }
      } finally {
        await td.delete(recursive: true);
      }
    }
    final metaMap = <String, Object>{
      'account': save.account, 'appid': save.appid, 'created': t, 'files': count, 'name': save.name,
      'remote': remote != null, 'size': size, 'tag': tag, 'tool': 'Steam Idle Automation',
      if (locations.isNotEmpty) 'locations': locations,
      if (regMeta.isNotEmpty) 'registry': regMeta,
    };
    final meta = const JsonEncoder.withIndent(' ').convert(metaMap);
    archive.addFile(ArchiveFile.string(manifest, meta));
    final data = ZipEncoder().encode(archive);
    final tmp = File('$target.part');
    await tmp.writeAsBytes(data, flush: true);
    await tmp.rename(target);
    if (keep > 0) await prune(destRoot, save.appid, keep);
    return SaveBackup(
        path: target, appid: save.appid, created: t, files: count, size: size, tag: tag, name: save.name,
        locations: locations, registry: regMeta, hasRemote: remote != null);
  }

  static Future<SaveBackup?> readBackup(String path) async {
    try {
      final archive = ZipDecoder().decodeBytes(await File(path).readAsBytes());
      final m = archive.findFile(manifest);
      if (m == null) return null;
      final meta = jsonDecode(utf8.decode(m.content));
      if (meta is! Map) return null;
      return SaveBackup(
        path: path,
        appid: int.tryParse('${meta['appid'] ?? 0}') ?? 0,
        created: double.tryParse('${meta['created'] ?? 0}') ?? 0,
        files: int.tryParse('${meta['files'] ?? 0}') ?? 0,
        size: int.tryParse('${meta['size'] ?? 0}') ?? 0,
        tag: '${meta['tag'] ?? tagManual}',
        name: '${meta['name'] ?? ''}',
        locations: [for (final x in (meta['locations'] is List ? meta['locations'] as List : const [])) if (x is Map) x],
        registry: [for (final x in (meta['registry'] is List ? meta['registry'] as List : const [])) if (x is Map) x],
        hasRemote: meta['remote'] != false,
      );
    } catch (_) {
      return null;
    }
  }

  /// Backups newest first; appid 0 = all games.
  static Future<List<SaveBackup>> listBackups(String destRoot, {int appid = 0}) async {
    final root = Directory(destRoot);
    final found = <SaveBackup>[];
    if (!await root.exists()) return found;
    final folders = <Directory>[];
    if (appid != 0) {
      folders.add(Directory('$destRoot$_sep$appid'));
    } else {
      await for (final e in root.list()) {
        if (e is Directory) folders.add(e);
      }
    }
    for (final d in folders) {
      if (!await d.exists()) continue;
      await for (final e in d.list()) {
        if (e is File && e.path.toLowerCase().endsWith('.zip')) {
          final b = await readBackup(e.path);
          if (b != null) found.add(b);
        }
      }
    }
    found.sort((a, b) => b.created.compareTo(a.created));
    return found;
  }

  /// Deletes manual backups of one game beyond the newest `keep`.
  static Future<List<String>> prune(String destRoot, int appid, int keep) async {
    final removed = <String>[];
    final manual = (await listBackups(destRoot, appid: appid)).where((b) => b.tag == tagManual).toList();
    for (final old in manual.skip(keep)) {
      try {
        await File(old.path).delete();
        removed.add(old.path);
      } on FileSystemException {
        continue;
      }
    }
    return removed;
  }

  /// `<prefix><relative path>` of a ZIP entry, or null when it must not be written.
  static List<String>? safeRel(String name, String prefix) {
    if (!name.startsWith(prefix) || name.endsWith('/')) return null;
    final rest = name.substring(prefix.length);
    final parts = rest.split('/').where((p) => p.isNotEmpty).toList();
    if (parts.isEmpty || parts.contains('..') || parts.first.contains(':') || rest.startsWith('/') || name.contains(r'\')) {
      return null;
    }
    return parts;
  }

  /// `remote/<relative path>` of a ZIP entry, or null when it must not be written.
  static List<String>? safeMember(String name) => safeRel(name, 'remote/');

  static int _locN(Map loc) => int.tryParse('${loc['n'] ?? -1}') ?? -1;

  static Future<void> _write(ArchiveFile f, String path) async {
    final out = File(path);
    await out.parent.create(recursive: true);
    await out.writeAsBytes(f.content, flush: true);
    if (f.lastModTime > 0) {
      try {
        await out.setLastModified(DateTime.fromMillisecondsSinceEpoch(f.lastModTime * 1000));
      } on FileSystemException {
        // not important
      }
    }
  }

  /// Unpacks `item` after a safety backup of everything it will overwrite. `target` is the
  /// .../remote folder; `resolve` places a recorded Ludusavi location on this PC (null = skip).
  static Future<RestoreResult> restore(SaveBackup item, String? target, String destRoot,
      {int account = 0, double? now, String? Function(Map loc)? resolve, bool registry = true}) async {
    final places = <int, String?>{};
    for (final loc in item.locations) {
      final n = _locN(loc);
      if (n < 0) continue;
      String? place = resolve?.call(loc);
      if (place == null && resolve == null) {
        final orig = '${loc['original'] ?? ''}';
        place = orig.isNotEmpty ? orig : null;
      }
      places[n] = place;
    }
    String? safety;
    final current = SaveSet(
        account: account, appid: item.appid, path: target != null && (await _files(target)).isNotEmpty ? target : null,
        name: item.name);
    for (final loc in item.locations) {
      final place = places[_locN(loc)];
      if (place == null) continue;
      final type = FileSystemEntity.typeSync(place);
      if (type == FileSystemEntityType.notFound) continue;
      current.locations.add(LudLocation(place, '${loc['portable'] ?? ''}', type == FileSystemEntityType.directory ? 'dir' : 'file'));
    }
    if (current.path != null || current.locations.isNotEmpty) {
      try {
        safety = (await backup(current, destRoot, tag: tagBeforeRestore, keep: 0, now: now, registry: false)).path;
      } on FileSystemException catch (e) {
        return RestoreResult(false, detail: 'safety backup failed: ${e.message}');
      }
    }
    var written = 0, skipped = 0, imported = 0;
    try {
      final archive = ZipDecoder().decodeBytes(await File(item.path).readAsBytes());
      for (final f in archive.files) {
        if (!f.isFile || f.name == manifest) continue;
        for (final prefix in const ['remote/', 'files/', 'registry/']) {
          if (f.name.startsWith(prefix) && safeRel(f.name, prefix) == null) {
            return RestoreResult(false, safetyBackup: safety, detail: 'unsafe path in backup');
          }
        }
      }
      for (final f in archive.files) {
        if (!f.isFile) continue;
        if (f.name.startsWith('remote/')) {
          if (target == null) {
            skipped++;
            continue;
          }
          await _write(f, [target, ...safeRel(f.name, 'remote/')!].join(_sep));
          written++;
        } else if (f.name.startsWith('files/')) {
          final parts = safeRel(f.name, 'files/')!;
          final n = int.tryParse(parts.first);
          if (parts.length < 2 || n == null) continue;
          final place = places[n];
          if (place == null) {
            skipped++;
            continue;
          }
          final kind = '${item.locations.firstWhere((l) => _locN(l) == n, orElse: () => const {'kind': 'dir'})['kind']}';
          await _write(f, kind == 'file' ? place : [place, ...parts.skip(1)].join(_sep));
          written++;
        } else if (f.name.startsWith('registry/') && f.name.endsWith('.reg') && registry) {
          final td = await Directory.systemTemp.createTemp('sia_reg');
          try {
            final tmp = File('${td.path}${_sep}import.reg');
            await tmp.writeAsBytes(f.content);
            if (await _regImport(tmp.path)) imported++;
          } finally {
            await td.delete(recursive: true);
          }
        }
      }
    } catch (e) {
      return RestoreResult(false, files: written, safetyBackup: safety, detail: '$e', skipped: skipped, registry: imported);
    }
    return RestoreResult(true, files: written, safetyBackup: safety, skipped: skipped, registry: imported);
  }

  /// True when the Steam client runs (restoring while it runs can be overwritten by the cloud copy).
  static Future<bool> steamRunning() async {
    try {
      if (Platform.isWindows) {
        final r = await Process.run('tasklist', ['/FI', 'IMAGENAME eq steam.exe', '/NH']);
        return r.stdout.toString().toLowerCase().contains('steam.exe');
      }
      final r = await Process.run('pgrep', ['-x', Platform.isMacOS ? 'steam_osx' : 'steam']);
      return r.exitCode == 0;
    } catch (_) {
      return false;
    }
  }

  static String targetFor(String steam, int account, int appid) =>
      ['$steam${_sep}userdata', '$account', '$appid', 'remote'].join(_sep);
}
