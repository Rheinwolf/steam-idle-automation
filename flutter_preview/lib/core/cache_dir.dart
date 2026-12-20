import 'dart:io';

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
  ];

  /// Folders that move along as a whole (Flutter's cover pictures).
  static const List<String> folders = ['cover_cache'];

  static String custom = '';
  static String _dataDir = '';

  static String get _sep => Platform.pathSeparator;

  /// Remembers the data folder for [of] calls without one.
  static void setDataDir(String dataDir) => _dataDir = dataDir;

  static String defaultFor(String dataDir) => '$dataDir$_sep$subdir';

  /// The active cache folder for [dataDir] (or the remembered data folder).
  static String of([String? dataDir]) {
    final c = custom.trim();
    if (c.isNotEmpty) return c;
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
          final side = files.any((f) => name.startsWith('$f.'));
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
