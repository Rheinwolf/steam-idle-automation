import 'dart:convert';
import 'dart:io';

import 'updater.dart';

/// Mods that live in their own GitHub repository (v4.0.0), mirrors `src/steam_idle/game_mods.py`.
///
/// Every mod is developed, versioned and released on its own; this app only connects them. Only repositories
/// of [GameMods.owner] are accepted, the file must come from GitHub over HTTPS and match the SHA-256 checksum
/// GitHub reports, otherwise nothing is started. Own game files cannot add mods, because a mod is a program.
class ModError implements Exception {
  /// [code] is `windows` / `no_game` / `download` / `setup`.
  const ModError(this.code, [this.detail = '']);
  final String code, detail;
  @override
  String toString() => detail.isEmpty ? code : detail;
}

class ModRelease {
  const ModRelease(this.version, this.name, this.url, this.sha256, this.page);
  final String version, name, url, sha256, page;
}

typedef ModRunner = Future<(int, String)> Function(String exe, List<String> args);

class GameMods {
  GameMods._();

  static const String owner = 'rheinwolf';
  static final RegExp _repoRe = RegExp(r'^[A-Za-z0-9-]{1,39}/[A-Za-z0-9._-]{1,100}$');
  static const int maxDepth = 3;
  static const Duration timeout = Duration(seconds: 180);
  static final String _sep = Platform.pathSeparator;

  /// Empty when an entry is usable, else what is wrong with it.
  static String check(Map<String, dynamic> mod) {
    try {
      final repo = mod['repo'] as String;
      if (!_repoRe.hasMatch(repo) || repo.split('/').first.toLowerCase() != owner) return 'repo';
      if ((mod['name'] as String).isEmpty || !(mod['asset'] as String).endsWith('.exe')) return 'name/asset';
      for (final k in const ['install', 'uninstall']) {
        if (!(mod[k] as List).contains('{game}')) return 'arguments';
      }
      for (final k in const ['file', 'folder_of']) {
        final path = mod[k] as String;
        if (path.contains('..') || path.startsWith('/') || path.startsWith('\\') || path.contains(':')) return 'path';
      }
      RegExp(mod['version'] as String);
    } catch (e) {
      return 'missing $e';
    }
    return '';
  }

  static String pageUrl(Map<String, dynamic> mod) => 'https://github.com/${mod['repo']}';

  /// The folder with `folder_of`: the Steam folder itself or a few levels below it.
  static String? gameFolder(Map<String, dynamic> mod, String? installDir) {
    if (installDir == null) return null;
    var level = [installDir];
    for (var depth = 0; depth < maxDepth; depth++) {
      final below = <String>[];
      for (final folder in level) {
        if (File('$folder$_sep${mod['folder_of']}').existsSync()) return folder;
        try {
          below.addAll([for (final e in Directory(folder).listSync(followLinks: false)) if (e is Directory) e.path]..sort());
        } catch (_) {}
      }
      level = below.take(200).toList();
    }
    return null;
  }

  /// Version of the installed mod, `?` when it cannot be read, empty when it is not there.
  static String installedVersion(Map<String, dynamic> mod, String? folder) {
    if (folder == null) return '';
    final file = File('$folder$_sep${'${mod['file']}'.replaceAll('/', _sep)}');
    if (!file.existsSync()) return '';
    try {
      final f = file.openSync();
      try {
        final head = utf8.decode(f.readSync(256 * 1024), allowMalformed: true);
        return RegExp(mod['version'] as String).firstMatch(head)?.group(1) ?? '?';
      } finally {
        f.closeSync();
      }
    } catch (_) {
      return '';
    }
  }

  /// The setup file of a release (throws FormatException when it has none or no checksum).
  static ModRelease parseRelease(Map<String, dynamic> mod, Map<String, dynamic> data) {
    final info = AppUpdater.parseRelease(data);
    final glob = RegExp(
        '^${'${mod['asset']}'.toLowerCase().split('*').map(RegExp.escape).join('.*')}\$');
    for (final e in info.assets.entries) {
      if (!glob.hasMatch(e.key.toLowerCase())) continue;
      final digest = info.digests[e.key] ?? '';
      if (digest.isEmpty) throw const FormatException('no checksum');
      return ModRelease(info.version, e.key, e.value, digest, '${data['html_url'] ?? pageUrl(mod)}');
    }
    throw const FormatException('no setup file in the newest release');
  }

  /// The newest release of a mod. Throws on network/HTTP errors.
  static Future<ModRelease> fetchLatest(Map<String, dynamic> mod, {HttpClient? client}) async {
    final problem = check(mod);
    if (problem.isNotEmpty) throw FormatException(problem);
    final http = client ?? HttpClient();
    http.connectionTimeout = const Duration(seconds: 10);
    try {
      final req = await http.getUrl(Uri.parse('https://api.github.com/repos/${mod['repo']}/releases/latest'));
      req.headers.set(HttpHeaders.acceptHeader, 'application/vnd.github+json');
      req.headers.set(HttpHeaders.userAgentHeader, 'SteamIdleAutomation-Flutter');
      final resp = await req.close().timeout(const Duration(seconds: 15));
      final text = await resp.transform(utf8.decoder).join();
      if (resp.statusCode != 200) throw HttpException('GitHub HTTP ${resp.statusCode}');
      final data = jsonDecode(text);
      if (data is! Map<String, dynamic>) throw const FormatException('unexpected answer from GitHub');
      return parseRelease(mod, data);
    } finally {
      if (client == null) http.close(force: true);
    }
  }

  static bool hasUpdate(String installed, String latest) => installed.isNotEmpty && AppUpdater.isNewer(latest, installed);

  static Future<(int, String)> _run(String exe, List<String> args) async {
    final p = await Process.start(exe, args, workingDirectory: File(exe).parent.path);
    final out = StringBuffer();
    final done = Future.wait([
      p.stdout.transform(const Utf8Decoder(allowMalformed: true)).forEach(out.write),
      p.stderr.transform(const Utf8Decoder(allowMalformed: true)).forEach(out.write),
    ]);
    await p.stdin.close();
    final code = await p.exitCode.timeout(timeout, onTimeout: () {
      p.kill();
      throw const ModError('setup', 'timeout');
    });
    await done;
    return (code, '$out');
  }

  /// Downloads the mod's own setup, checks it and runs it without a window -> the version now installed.
  static Future<String> runSetup(Map<String, dynamic> mod, ModRelease release, String? folder,
      {bool remove = false,
      bool? windows,
      ModRunner? runner,
      Future<String> Function(String url, String name, {String sha256})? downloader}) async {
    final problem = check(mod);
    if (problem.isNotEmpty) throw ModError('setup', problem);
    if (!(windows ?? Platform.isWindows)) throw const ModError('windows');
    if (folder == null || !File('$folder$_sep${mod['folder_of']}').existsSync()) throw const ModError('no_game');
    String exe;
    try {
      exe = await (downloader ?? AppUpdater.download)(release.url, release.name, sha256: release.sha256);
    } catch (e) {
      throw ModError('download', '$e');
    }
    try {
      final args = [for (final a in mod[remove ? 'uninstall' : 'install'] as List) '$a'.replaceAll('{game}', folder)];
      final (code, out) = await (runner ?? _run)(exe, args);
      if (code != 0) {
        final lines = [for (final x in const LineSplitter().convert(out)) if (x.trim().isNotEmpty) x.trim()];
        throw ModError('setup', lines.isEmpty ? 'exit code $code' : lines.last);
      }
    } on ModError {
      rethrow;
    } catch (e) {
      throw ModError('setup', '$e');
    } finally {
      try {
        File(exe).parent.deleteSync(recursive: true);
      } catch (_) {}
    }
    final now = installedVersion(mod, folder);
    if (remove == now.isNotEmpty) throw ModError('setup', '${mod['file']}'); // the setup said yes, the folder says no
    return now;
  }
}
