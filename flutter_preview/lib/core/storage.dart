import 'dart:io';

/// Installation and disk space (checklist item H). Same rules as the Python app's
/// `storage.py`: library folders with free space, installed apps by size
/// (`SizeOnDisk` from `appmanifest_*.acf`), and leftovers of apps that are no
/// longer installed (shader cache, workshop files) or abandoned downloads.
/// Only leftovers can be removed, and only into the recycle bin.
enum LeftoverKind { shadercache, workshop, downloading, temp }

class InstalledApp {
  InstalledApp(this.appid, this.name, this.library,
      {this.installdir = '', this.size = 0, this.lastPlayed = 0, this.lastUpdated = 0, this.stateFlags = 0});

  final int appid;
  final String name;
  final String library;
  final String installdir;
  final int size;
  final int lastPlayed;
  final int lastUpdated;
  final int stateFlags;

  String get path => [library, 'steamapps', 'common', installdir].join(Platform.pathSeparator);
  bool get updating => stateFlags & (2 | 256 | 512 | 1024) != 0;
}

class Leftover {
  Leftover(this.kind, this.appid, this.path, this.size, this.library);
  final LeftoverKind kind;
  final int appid;
  final String path;
  final int size;
  final String library;
}

class LibraryFolder {
  LibraryFolder(this.path);
  final String path;
  int total = 0;
  int free = 0;
  final List<InstalledApp> apps = [];
  int get appsSize => apps.fold(0, (a, b) => a + b.size);
}

class StorageReport {
  final List<LibraryFolder> folders = [];
  final List<Leftover> leftovers = [];
  List<InstalledApp> get apps => [for (final f in folders) ...f.apps]..sort((a, b) => b.size.compareTo(a.size));
  int get leftoverSize => leftovers.fold(0, (a, b) => a + b.size);
}

typedef DiskUsage = Future<(int total, int free)> Function(String path);
typedef TrashRunner = Future<ProcessResult> Function(String exe, List<String> args);

class StorageScan {
  StorageScan._();

  static final RegExp _pair = RegExp(r'"([^"]+)"\s+"((?:[^"\\]|\\.)*)"');
  static String get _sep => Platform.pathSeparator;

  static InstalledApp? parseManifest(String text, String library) {
    final v = <String, String>{};
    for (final m in _pair.allMatches(text)) {
      v.putIfAbsent(m.group(1)!.toLowerCase(), () => m.group(2)!.replaceAll(r'\\', r'\'));
    }
    final appid = int.tryParse(v['appid'] ?? '') ?? 0;
    if (appid <= 0) return null;
    int n(String k) => int.tryParse(v[k] ?? '') ?? 0;
    return InstalledApp(appid, (v['name'] ?? '').isEmpty ? 'App $appid' : v['name']!, library,
        installdir: v['installdir'] ?? '',
        size: n('sizeondisk'),
        lastPlayed: n('lastplayed'),
        lastUpdated: n('lastupdated'),
        stateFlags: n('stateflags'));
  }

  static Future<List<String>> libraryFolders(String steam) async {
    final out = <String>[steam];
    try {
      final text = await File([steam, 'steamapps', 'libraryfolders.vdf'].join(_sep)).readAsString();
      for (final m in RegExp(r'"path"\s+"([^"]+)"', caseSensitive: false).allMatches(text)) {
        final p = m.group(1)!.replaceAll(r'\\', r'\');
        if (!out.contains(p) && await Directory([p, 'steamapps'].join(_sep)).exists()) out.add(p);
      }
    } catch (_) {}
    return out;
  }

  static Future<int> folderSize(String path) async {
    var total = 0;
    try {
      await for (final e in Directory(path).list(recursive: true, followLinks: false)) {
        if (e is File) {
          try {
            total += await e.length();
          } catch (_) {}
        }
      }
    } catch (_) {}
    return total;
  }

  static Future<List<(int, String)>> _numberedDirs(String base) async {
    final out = <(int, String)>[];
    try {
      await for (final e in Directory(base).list(followLinks: false)) {
        final name = e.path.split(RegExp(r'[\\/]')).last;
        if (e is Directory && RegExp(r'^\d+$').hasMatch(name)) out.add((int.parse(name), e.path));
      }
    } catch (_) {}
    return out;
  }

  static Future<(int, int)> diskUsage(String path) async {
    try {
      if (Platform.isWindows) {
        final q = path.replaceAll("'", "''");
        final r = await Process.run('powershell', [
          '-NoProfile',
          '-NonInteractive',
          '-Command',
          "\$d=[System.IO.DriveInfo]::new([System.IO.Path]::GetPathRoot('$q')); \"\$(\$d.TotalSize) \$(\$d.AvailableFreeSpace)\""
        ]);
        final parts = '${r.stdout}'.trim().split(RegExp(r'\s+'));
        if (parts.length >= 2) return (int.tryParse(parts[0]) ?? 0, int.tryParse(parts[1]) ?? 0);
      } else {
        final r = await Process.run('df', ['-Pk', path]);
        final lines = '${r.stdout}'.trim().split('\n');
        if (lines.length >= 2) {
          final c = lines.last.trim().split(RegExp(r'\s+'));
          if (c.length >= 4) return ((int.tryParse(c[1]) ?? 0) * 1024, (int.tryParse(c[3]) ?? 0) * 1024);
        }
      }
    } catch (_) {}
    return (0, 0);
  }

  static Future<(LibraryFolder, List<Leftover>)> scanLibrary(String library,
      {DiskUsage? disk, Future<int> Function(String path)? sizeOf}) async {
    final folder = LibraryFolder(library);
    final (total, free) = await (disk ?? diskUsage)(library);
    folder.total = total;
    folder.free = free;
    final sa = [library, 'steamapps'].join(_sep);
    final manifests = <File>[];
    try {
      await for (final e in Directory(sa).list(followLinks: false)) {
        final name = e.path.split(RegExp(r'[\\/]')).last;
        if (e is File && name.startsWith('appmanifest_') && name.endsWith('.acf')) manifests.add(e);
      }
    } catch (_) {}
    manifests.sort((a, b) => a.path.compareTo(b.path));
    for (final f in manifests) {
      try {
        final app = parseManifest(await f.readAsString(), library);
        if (app != null) folder.apps.add(app);
      } catch (_) {}
    }
    final installed = {for (final a in folder.apps) a.appid};
    final busy = {for (final a in folder.apps) if (a.updating) a.appid};
    final leftovers = <Leftover>[];
    for (final (kind, base, keep) in [
      (LeftoverKind.shadercache, [sa, 'shadercache'].join(_sep), installed),
      (LeftoverKind.workshop, [sa, 'workshop', 'content'].join(_sep), installed),
      (LeftoverKind.downloading, [sa, 'downloading'].join(_sep), busy),
      (LeftoverKind.temp, [sa, 'temp'].join(_sep), busy),
    ]) {
      for (final (appid, path) in await _numberedDirs(base)) {
        if (keep.contains(appid)) continue;
        final size = await (sizeOf ?? folderSize)(path);
        if (size > 0 || kind == LeftoverKind.downloading || kind == LeftoverKind.temp) {
          leftovers.add(Leftover(kind, appid, path, size, library));
        }
      }
    }
    return (folder, leftovers);
  }

  static Future<StorageReport> scan(String steam, {DiskUsage? disk, Future<int> Function(String path)? sizeOf}) async {
    final report = StorageReport();
    for (final lib in await libraryFolders(steam)) {
      final (folder, left) = await scanLibrary(lib, disk: disk, sizeOf: sizeOf);
      report.folders.add(folder);
      report.leftovers.addAll(left);
    }
    report.leftovers.sort((a, b) => b.size.compareTo(a.size));
    return report;
  }

  static String humanSize(int n) {
    var v = n < 0 ? 0.0 : n.toDouble();
    for (final unit in ['B', 'KB', 'MB', 'GB']) {
      if (v < 1024 || unit == 'GB') {
        return unit == 'B' || unit == 'KB' ? '${v.toStringAsFixed(0)} $unit' : '${v.toStringAsFixed(1)} $unit';
      }
      v /= 1024;
    }
    return '${v.toStringAsFixed(1)} TB';
  }

  static String formatTime(int stamp) {
    if (stamp <= 0) return '';
    final d = DateTime.fromMillisecondsSinceEpoch(stamp * 1000);
    String two(int x) => x.toString().padLeft(2, '0');
    return '${d.year}-${two(d.month)}-${two(d.day)}';
  }

  /// Only `steamapps/{shadercache,workshop/content,downloading,temp}/<appid>`.
  static bool isSafeLeftover(String path, String library) {
    String norm(String p) => p.replaceAll('\\', '/').replaceAll(RegExp(r'/+$'), '');
    final base = '${norm(library)}/steamapps/';
    final p = norm(path);
    if (!p.startsWith(base) || p.contains('/../')) return false;
    final rel = p.substring(base.length).split('/');
    if (rel.isEmpty || !RegExp(r'^\d+$').hasMatch(rel.last)) return false;
    final head = rel.sublist(0, rel.length - 1).join('/');
    return const {'shadercache', 'workshop/content', 'downloading', 'temp'}.contains(head);
  }

  static Future<(bool, String)> moveToTrash(String path, {String? platform, TrashRunner? run}) async {
    final plat = platform ?? Platform.operatingSystem;
    if (!await Directory(path).exists()) return (true, 'already gone');
    try {
      if (plat == 'windows') {
        final q = path.replaceAll("'", "''");
        final script = 'Add-Type -AssemblyName Microsoft.VisualBasic; '
            "[Microsoft.VisualBasic.FileIO.FileSystem]::DeleteDirectory('$q', 'OnlyErrorDialogs', 'SendToRecycleBin')";
        final r = await (run ?? Process.run)('powershell', ['-NoProfile', '-NonInteractive', '-Command', script]);
        if (r.exitCode != 0) return (false, '${r.stderr}${r.stdout}'.trim());
        return (true, 'recycle bin');
      }
      final home = Platform.environment['HOME'] ?? '';
      final name = path.split(RegExp(r'[\\/]')).where((s) => s.isNotEmpty).last;
      if (plat == 'macos') {
        final target = await _unique('$home/.Trash/$name');
        await Directory('$home/.Trash').create(recursive: true);
        await _move(path, target);
        return (true, target);
      }
      final xdg = Platform.environment['XDG_DATA_HOME'];
      final base = '${(xdg == null || xdg.isEmpty) ? '$home/.local/share' : xdg}/Trash';
      await Directory('$base/files').create(recursive: true);
      await Directory('$base/info').create(recursive: true);
      final target = await _unique('$base/files/$name');
      final tname = target.split('/').last;
      final now = DateTime.now().toIso8601String().split('.').first;
      await File('$base/info/$tname.trashinfo')
          .writeAsString('[Trash Info]\nPath=${Uri.encodeFull(Directory(path).absolute.path)}\nDeletionDate=$now\n');
      await _move(path, target);
      return (true, target);
    } catch (e) {
      return (false, '$e');
    }
  }

  static Future<String> _unique(String target) async {
    if (!await FileSystemEntity.isDirectory(target) && !await File(target).exists()) return target;
    for (var i = 2; i < 10000; i++) {
      final c = '$target $i';
      if (!await FileSystemEntity.isDirectory(c) && !await File(c).exists()) return c;
    }
    return '$target ${DateTime.now().millisecondsSinceEpoch}';
  }

  static Future<void> _move(String from, String to) async {
    try {
      await Directory(from).rename(to);
    } on FileSystemException {
      // Other drive: copy, then delete the original.
      await _copyDir(Directory(from), Directory(to));
      await Directory(from).delete(recursive: true);
    }
  }

  static Future<void> _copyDir(Directory src, Directory dst) async {
    await dst.create(recursive: true);
    await for (final e in src.list(followLinks: false)) {
      final name = e.path.split(RegExp(r'[\\/]')).last;
      if (e is Directory) {
        await _copyDir(e, Directory('${dst.path}/$name'));
      } else if (e is File) {
        await e.copy('${dst.path}/$name');
      }
    }
  }
}
