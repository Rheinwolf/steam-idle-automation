import 'dart:io';

import 'cache_store.dart';

/// v3.6.2: every cache lives in a folder of its own, apart from settings and progress.
/// Same rules and file names as `config.py` (`CACHE_DIR`, `move_cache_files`) in the Python app.
///
/// Default: `<data folder>\cache`. `config.json` key `cache_dir` (shared by both apps) picks
/// any other folder. Files move there once; nothing is ever overwritten.
class CacheDir {
  static const String subdir = 'cache';
  static const List<String> files = [
    'free_cache.json',
    'profile_features_cache.json',
    'steam_catalog.json',
    'appdetails_cache.json',
    'store_tags_cache.json',
    'license_kinds_cache.json',
    'prices_cache.json',
    'beat_times.json',
    'protondb_cache.json',
    'ach_extras_cache.json',
    'changelog_cache.json',
    'family.json',
    'steam_cache.db', // v3.7.4: all caches in one SQLite file (the .json names: left-overs)
  ];

  /// Folders that move along as a whole (Flutter's cover pictures).
  static const List<String> folders = ['cover_cache'];

  static String custom = '';
  static String _dataDir = '';

  static String get _sep => Platform.pathSeparator;

  /// Remembers the data folder for [of] calls without one.
  static void setDataDir(String dataDir) => _dataDir = dataDir;

  static String defaultFor(String dataDir) => '$dataDir$_sep$subdir';

  /// Places a cache folder of its own may live in (same rules as `cache_dir_roots` in Python):
  /// the user folder, the program folder, the data folder, the temp folder and other drives.
  /// System folders such as `C:\Windows` or `/etc` are never accepted.
  static List<String> roots([String? dataDir]) {
    final env = Platform.environment;
    final out = <String>[];
    void add(String? p) {
      if (p == null || p.trim().isEmpty) return;
      final n = _norm(p);
      if (n.isNotEmpty) out.add('$n/');
    }

    add(env['USERPROFILE'] ?? env['HOME']);
    try {
      add(File(Platform.resolvedExecutable).parent.path);
    } catch (_) {}
    add((dataDir == null || dataDir.isEmpty) ? _dataDir : dataDir);
    try {
      add(Directory.systemTemp.path);
    } catch (_) {}
    if (Platform.isWindows) {
      final sys = (env['SystemDrive'] ?? 'C:').toLowerCase().replaceAll('\\', '');
      for (final c in 'abcdefghijklmnopqrstuvwxyz'.split('')) {
        if ('$c:' != sys) out.add('$c:/');
      }
    } else {
      out.addAll(['/volumes/', '/media/', '/mnt/', '/run/media/']);
    }
    return out;
  }

  /// [raw] when it may hold the caches (a full path inside [roots]), otherwise null.
  static String? check(String raw, [String? dataDir]) {
    var c = raw.trim();
    if (c.isEmpty || c.contains('\u0000')) return null;
    if (c == '~' || c.startsWith('~/') || c.startsWith('~\\')) {
      final home = Platform.environment['USERPROFILE'] ?? Platform.environment['HOME'] ?? '';
      if (home.isEmpty) return null;
      c = home + c.substring(1);
    }
    final absolute = Platform.isWindows ? RegExp(r'^([a-zA-Z]:[\\/]|\\\\)').hasMatch(c) : c.startsWith('/');
    if (!absolute || c.split(RegExp(r'[\\/]')).contains('..')) return null;
    final probe = '${_norm(c)}/';
    return roots(dataDir).any(probe.startsWith) ? c : null;
  }

  /// The active cache folder for [dataDir] (or the remembered data folder).
  static String of([String? dataDir]) {
    final c = check(custom, dataDir);
    if (c != null) return c;
    final d = (dataDir == null || dataDir.isEmpty) ? _dataDir : dataDir;
    return defaultFor(d);
  }

  static String file(String dataDir, String name) => '${of(dataDir)}$_sep$name';

  static String _base(String path) {
    final parts = path.split(RegExp(r'[\\/]'));
    return parts.isEmpty ? path : parts.last;
  }

  static String _norm(String p) {
    try {
      return Directory(p).absolute.path.replaceAll('\\', '/').toLowerCase().replaceAll(RegExp(r'/+$'), '');
    } catch (_) {
      return p;
    }
  }

  /// Moves every cache file (and its `.bak`/`.lock`/… side files) from [sources] into
  /// [target] when [target] does not have it yet. Returns the names of the moved caches.
  static List<String> moveFiles(String target, List<String> sources) {
    final moved = <String>[];
    CacheStore.closeAll(); // v3.7.4: the database must be closed before it can move
    try {
      Directory(target).createSync(recursive: true);
    } catch (_) {
      return moved;
    }
    final t = _norm(target);
    for (final src in sources) {
      if (src.isEmpty || _norm(src) == t) continue;
      final dir = Directory(src);
      if (!dir.existsSync()) continue;
      List<FileSystemEntity> entries;
      try {
        entries = dir.listSync(followLinks: false);
      } catch (_) {
        continue;
      }
      for (final e in entries) {
        final name = _base(e.path);
        if (e is File) {
          final main = files.contains(name);
          final side = files.any((f) => name.startsWith('$f.') || name.startsWith('$f-'));
          if (!main && !side) continue;
          final dst = File('$target$_sep$name');
          if (dst.existsSync()) continue;
          try {
            try {
              e.renameSync(dst.path);
            } catch (_) {
              e.copySync(dst.path); // other drive
              e.deleteSync();
            }
            if (main) moved.add(name);
          } catch (_) {}
        } else if (e is Directory && folders.contains(name)) {
          final dst = Directory('$target$_sep$name');
          if (dst.existsSync()) continue;
          try {
            e.renameSync(dst.path); // another drive: stays, covers are fetched again
            moved.add(name);
          } catch (_) {}
        }
      }
    }
    return moved;
  }
}
