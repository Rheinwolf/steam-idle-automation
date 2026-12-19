// Savegame manager (checklist item A), mirror of src/steam_idle/savegames.py.
//
// Steam keeps a local copy of every game's cloud saves in
// <Steam>/userdata/<account id>/<appid>/remote. This lists those folders, packs one
// into <backup dir>/<appid>/<YYYYmmdd-HHMMSS>.zip (with backup.json inside) and
// unpacks a ZIP back into place. A restore first backs up the current files
// ("before-restore"); entries with ".." or absolute paths are refused; old manual
// backups beyond `keep` are pruned, safety backups never. Same ZIP format as the
// Python app, so both apps can restore each other's backups.

import 'dart:convert';
import 'dart:io';

import 'package:archive/archive.dart';

const int kSteamId64Base = 76561197960265728;

class SaveSet {
  SaveSet({required this.account, required this.appid, required this.path, this.files = 0, this.size = 0, this.modified = 0, this.name = ''});
  final int account;
  final int appid;
  final String path;
  final int files;
  final int size;
  final double modified; // seconds since epoch
  final String name;
}

class SaveBackup {
  SaveBackup({required this.path, required this.appid, required this.created, this.files = 0, this.size = 0, this.tag = Savegames.tagManual, this.name = ''});
  final String path;
  final int appid;
  final double created;
  final int files;
  final int size;
  final String tag;
  final String name;
}

class RestoreResult {
  RestoreResult(this.ok, {this.files = 0, this.safetyBackup, this.detail = ''});
  final bool ok;
  final int files;
  final String? safetyBackup;
  final String detail;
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

  /// Packs `save.path` into `destRoot/<appid>/<stamp>.zip`.
  static Future<SaveBackup> backup(SaveSet save, String destRoot, {String tag = tagManual, int keep = defaultKeep, double? now}) async {
    final t = now ?? DateTime.now().millisecondsSinceEpoch / 1000;
    final folder = Directory('$destRoot$_sep${save.appid}');
    await folder.create(recursive: true);
    final suffix = tag == tagManual ? '' : '-$tag';
    final target = _unique('${folder.path}$_sep${stamp(t)}$suffix.zip');
    final archive = Archive();
    var count = 0;
    var size = 0;
    for (final f in await _files(save.path)) {
      final bytes = await f.readAsBytes();
      final entry = ArchiveFile.bytes('remote/${_rel(save.path, f.path)}', bytes);
      try {
        entry.lastModTime = (await f.lastModified()).millisecondsSinceEpoch ~/ 1000;
      } on FileSystemException {
        // keep default time
      }
      archive.addFile(entry);
      count++;
      size += bytes.length;
    }
    final meta = const JsonEncoder.withIndent(' ').convert({
      'appid': save.appid, 'name': save.name, 'account': save.account, 'created': t,
      'files': count, 'size': size, 'tag': tag, 'tool': 'Steam Idle Automation'});
    archive.addFile(ArchiveFile.string(manifest, meta));
    final data = ZipEncoder().encode(archive);
    final tmp = File('$target.part');
    await tmp.writeAsBytes(data, flush: true);
    await tmp.rename(target);
    if (keep > 0) await prune(destRoot, save.appid, keep);
    return SaveBackup(path: target, appid: save.appid, created: t, files: count, size: size, tag: tag, name: save.name);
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

  /// `remote/<relative path>` of a ZIP entry, or null when it must not be written.
  static List<String>? safeMember(String name) {
    if (!name.startsWith('remote/') || name.endsWith('/')) return null;
    final parts = name.substring(7).split('/').where((p) => p.isNotEmpty).toList();
    if (parts.isEmpty || parts.contains('..') || parts.first.contains(':') || name.substring(7).startsWith('/')) return null;
    return parts;
  }

  /// Unpacks `item` into `target` (a .../remote folder) after a safety backup.
  static Future<RestoreResult> restore(SaveBackup item, String target, String destRoot, {int account = 0, double? now}) async {
    String? safety;
    if ((await _files(target)).isNotEmpty) {
      try {
        safety = (await backup(SaveSet(account: account, appid: item.appid, path: target, name: item.name), destRoot,
                tag: tagBeforeRestore, keep: 0, now: now))
            .path;
      } on FileSystemException catch (e) {
        return RestoreResult(false, detail: 'safety backup failed: ${e.message}');
      }
    }
    var written = 0;
    try {
      final archive = ZipDecoder().decodeBytes(await File(item.path).readAsBytes());
      for (final f in archive.files) {
        if (f.isFile && f.name.startsWith('remote/') && safeMember(f.name) == null) {
          return RestoreResult(false, safetyBackup: safety, detail: 'unsafe path in backup');
        }
      }
      for (final f in archive.files) {
        final parts = f.isFile ? safeMember(f.name) : null;
        if (parts == null) continue;
        final out = File([target, ...parts].join(_sep));
        await out.parent.create(recursive: true);
        await out.writeAsBytes(f.content, flush: true);
        if (f.lastModTime > 0) {
          try {
            await out.setLastModified(DateTime.fromMillisecondsSinceEpoch(f.lastModTime * 1000));
          } on FileSystemException {
            // not important
          }
        }
        written++;
      }
    } catch (e) {
      return RestoreResult(false, files: written, safetyBackup: safety, detail: '$e');
    }
    return RestoreResult(true, files: written, safetyBackup: safety);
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
