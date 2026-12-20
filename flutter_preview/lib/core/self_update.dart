import 'dart:io';

import 'package:archive/archive.dart';

/// Built-in updater: swap the program files without a Setup (v3.6.8).
///
/// Same idea as the Python edition (`src/steam_idle/self_update.py`): a
/// running `.exe`/`.dll` cannot be overwritten, but it can be renamed. Every
/// file in use (by this window or by idle workers that keep running) becomes
/// `<name>.sia-old` and the new file takes its place; the next start sweeps
/// the `.sia-old` files away once nothing uses them any more.
///
/// Kinds of copies:
/// * folder – installed with the Setup or the Portable ZIP: swapped in place.
/// * onefile – the single Portable exe (a launcher that unpacks the app into
///   a temp folder at every start): the update is unpacked into a program
///   folder next to it, which is the copy from then on.
/// * source – `flutter run` / tests: no swap.
class SelfUpdate {
  SelfUpdate._();

  static const String oldSuffix = '.sia-old';
  static const String stageDirName = '.sia-update';
  static const String folderName = 'Steam Idle Automation (Flutter)';
  static const String appExeName = 'steam_idle_preview.exe';
  static const String leftoverFileName = 'update_leftovers_flutter.json';
  static const int maxZipFiles = 20000;

  static String get _sep => Platform.pathSeparator;

  static SelfUpdateCopy detectCopy({String? resolvedExecutable, Map<String, String>? environment}) {
    final env = environment ?? Platform.environment;
    final exe = File(resolvedExecutable ?? Platform.resolvedExecutable);
    final onefile = (env['SIA_PORTABLE_EXE'] ?? '').trim();
    if (onefile.isNotEmpty) {
      final parent = File(onefile).parent.path;
      return SelfUpdateCopy(SelfUpdateCopy.kindOnefile, onefile, '$parent$_sep$folderName');
    }
    if (!exe.path.toLowerCase().endsWith(appExeName)) {
      return const SelfUpdateCopy(SelfUpdateCopy.kindSource, null, null);
    }
    return SelfUpdateCopy(SelfUpdateCopy.kindFolder, exe.path, exe.parent.path);
  }

  /// True when [dataDir] is [folder] or inside it (storage "next to the program").
  static bool dataNextTo(String dataDir, String folder) {
    String norm(String p) {
      var n = p.replaceAll('\\', '/');
      while (n.endsWith('/')) {
        n = n.substring(0, n.length - 1);
      }
      return Platform.isWindows ? n.toLowerCase() : n;
    }

    final d = norm(dataDir);
    final f = norm(folder);
    return d == f || d.startsWith('$f/');
  }

  static bool folderWritable(String folder) {
    try {
      final dir = Directory(folder);
      if (!dir.existsSync()) return false;
      final probe = File('$folder$_sep.sia-write-test-$pid');
      probe.writeAsStringSync('x');
      probe.deleteSync();
      return true;
    } catch (_) {
      return false;
    }
  }

  static List<String>? safeMember(String name) {
    final parts = name.replaceAll('\\', '/').split('/');
    if (parts.isNotEmpty && parts.last.isEmpty) parts.removeLast();
    if (parts.isEmpty || name.startsWith('/') || name.startsWith('\\')) return null;
    if (parts.any((p) => p.isEmpty || p == '..' || p == '.') || parts.first.contains(':')) return null;
    return parts;
  }

  /// Unpacks the update into [target] (emptied first) and returns the program root.
  static String unpackZip(String zipPath, String target, {String exeName = appExeName}) {
    final dir = Directory(target);
    if (dir.existsSync()) dir.deleteSync(recursive: true);
    dir.createSync(recursive: true);
    final Archive archive;
    try {
      archive = ZipDecoder().decodeBytes(File(zipPath).readAsBytesSync());
    } catch (e) {
      throw SelfUpdateError('the update file is damaged: $e');
    }
    if (archive.files.length > maxZipFiles) throw const SelfUpdateError('the update file has too many entries');
    for (final f in archive.files) {
      final parts = safeMember(f.name);
      if (parts == null) throw SelfUpdateError('unsafe name in the update file: ${f.name}');
      final path = [target, ...parts].join(_sep);
      if (!f.isFile) {
        Directory(path).createSync(recursive: true);
        continue;
      }
      final out = File(path);
      out.parent.createSync(recursive: true);
      out.writeAsBytesSync(f.content, flush: true);
    }
    var root = target;
    final entries = dir.listSync();
    if (entries.length == 1 && entries.first is Directory && !File('$target$_sep$exeName').existsSync()) {
      root = entries.first.path;
    }
    if (!File('$root$_sep$exeName').existsSync()) throw SelfUpdateError('$exeName is missing in the update file');
    return root;
  }

  static String _freeOldName(String path) {
    var candidate = '$path$oldSuffix';
    var n = 1;
    while (FileSystemEntity.typeSync(candidate) != FileSystemEntityType.notFound) {
      try {
        File(candidate).deleteSync();
        break;
      } catch (_) {
        n++;
        candidate = '$path$oldSuffix$n';
      }
    }
    return candidate;
  }

  /// Moves every file of [newRoot] into [folder]; on any failure every step is undone.
  static int swapTree(String newRoot, String folder,
      {Set<String> keep = const {'installed.flag', 'unins000.exe', 'unins000.dat'},
      void Function(String from, String to)? rename}) {
    final mv = rename ?? (String a, String b) => File(a).renameSync(b);
    final files = Directory(newRoot)
        .listSync(recursive: true)
        .whereType<File>()
        .map((f) => f.path)
        .toList()
      ..sort();
    final journal = <(String, String?, bool)>[];
    try {
      for (final src in files) {
        final rel = src.substring(newRoot.length + 1);
        if (keep.contains(rel.replaceAll('\\', '/'))) continue;
        final dest = '$folder$_sep$rel';
        File(dest).parent.createSync(recursive: true);
        String? backup;
        if (File(dest).existsSync()) {
          backup = _freeOldName(dest);
          mv(dest, backup);
          journal.add((dest, backup, false)); // the old file is aside, the new one not in yet
        }
        mv(src, dest);
        if (backup != null) journal.removeLast();
        journal.add((dest, backup, true));
      }
    } on FileSystemException catch (e) {
      for (final (dest, backup, moved) in journal.reversed) {
        try {
          if (moved && backup == null) {
            File(dest).deleteSync();
          } else if (backup != null) {
            if (moved && File(dest).existsSync()) File(dest).deleteSync();
            mv(backup, dest);
          }
        } catch (_) {}
      }
      throw SelfUpdateError('could not replace the program files: ${e.message}');
    }
    return journal.length;
  }

  static String stageDir(String folder) => '$folder$_sep$stageDirName';

  static int sweepLeftovers(String folder) {
    var removed = 0;
    final dir = Directory(folder);
    if (!dir.existsSync()) return 0;
    try {
      final stage = Directory(stageDir(folder));
      if (stage.existsSync()) stage.deleteSync(recursive: true);
    } catch (_) {}
    try {
      for (final f in dir.listSync(recursive: true).whereType<File>()) {
        final name = f.uri.pathSegments.isEmpty ? f.path : f.uri.pathSegments.last;
        if (!name.contains(oldSuffix)) continue;
        try {
          f.deleteSync();
          removed++;
        } catch (_) {}
      }
    } catch (_) {}
    return removed;
  }

  /// Puts the new version in place and returns the program file to start.
  static String install(String zipPath, SelfUpdateCopy copy, {String exeName = appExeName}) {
    final folder = copy.folder;
    if (!copy.canSwap || folder == null) throw const SelfUpdateError('this copy cannot update itself');
    Directory(folder).createSync(recursive: true);
    if (!folderWritable(folder)) throw SelfUpdateError('no write access to $folder');
    final root = unpackZip(zipPath, stageDir(folder), exeName: exeName);
    try {
      swapTree(root, folder);
    } finally {
      try {
        Directory(stageDir(folder)).deleteSync(recursive: true);
      } catch (_) {}
    }
    return '$folder$_sep$exeName';
  }

  static List<String> restartArgs(int oldPid, {String? replacedOnefile}) =>
      ['--after-update', '$oldPid', if (replacedOnefile != null) ...['--replaced-onefile', replacedOnefile]];

  /// `(old pid, old one-file path)` from `--after-update <pid> [--replaced-onefile <path>]`.
  static (int?, String?) parseAfterUpdate(List<String> args) {
    int? oldPid;
    String? replaced;
    for (var i = 0; i < args.length; i++) {
      if (args[i] == '--after-update' && i + 1 < args.length) oldPid = int.tryParse(args[i + 1]) ?? 0;
      if (args[i] == '--replaced-onefile' && i + 1 < args.length) replaced = args[i + 1];
    }
    return (oldPid, replaced);
  }

  /// Only an old Portable exe of this program may be deleted after the update.
  static bool isOldOnefile(String path) {
    final name = path.replaceAll('\\', '/').split('/').last.toLowerCase();
    return name.endsWith('.exe') && name.startsWith('steamidleautomation') && name.contains('portable');
  }

  static Future<void> launch(String exe, List<String> args) async {
    final env = Map<String, String>.from(Platform.environment)
      ..remove('SIA_PORTABLE_EXE')
      ..remove('SIA_PORTABLE_DIR');
    await Process.start(exe, args,
        workingDirectory: File(exe).parent.path,
        environment: env,
        includeParentEnvironment: false,
        mode: ProcessStartMode.detached);
  }
}

class SelfUpdateCopy {
  const SelfUpdateCopy(this.kind, this.exe, this.folder);

  static const String kindFolder = 'folder';
  static const String kindOnefile = 'onefile';
  static const String kindSource = 'source';

  final String kind;
  final String? exe;
  final String? folder;

  bool get canSwap => (kind == kindFolder || kind == kindOnefile) && folder != null;
}

class SelfUpdateError implements Exception {
  const SelfUpdateError(this.message);
  final String message;
  @override
  String toString() => message;
}
