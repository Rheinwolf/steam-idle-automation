import 'dart:convert';
import 'dart:io';

import 'config_store.dart';

/// Update check for the Flutter/Dart edition.
///
/// Both editions (Python/Tkinter and Flutter/Dart) ship in the same GitHub
/// release but update independently: this one only looks at its own files
/// (`…-Flutter-Dart-Setup.exe` / `…-Flutter-Dart-Portable.zip`) and at its own
/// `## 🎯 Flutter/Dart` section of the release notes.
class AppUpdater {
  AppUpdater._();

  static const String repo = 'Rheinwolf/steam-idle-automation';
  static const String latestApiUrl = 'https://api.github.com/repos/$repo/releases/latest';
  static const String releasesPage = 'https://github.com/$repo/releases/latest';
  static const String edition = 'Flutter/Dart';
  static const String editionTag = 'Flutter-Dart';
  static const String notesMarker = 'flutter';

  static final RegExp _versionRe = RegExp(r'(\d+)\.(\d+)(?:\.(\d+))?');

  /// `"v2.8.0"` → `[2, 8, 0]`; unknown text → `[0, 0, 0]`.
  static List<int> parseVersion(String text) {
    final m = _versionRe.firstMatch(text);
    if (m == null) return const [0, 0, 0];
    return [int.parse(m.group(1)!), int.parse(m.group(2)!), int.parse(m.group(3) ?? '0')];
  }

  static bool isNewer(String latest, String current) {
    final a = parseVersion(latest), b = parseVersion(current);
    for (var i = 0; i < 3; i++) {
      if (a[i] != b[i]) return a[i] > b[i];
    }
    return false;
  }

  /// Cuts this edition's `## …Flutter…` section out of the release notes.
  /// Without such a heading the whole text is returned (older releases).
  static String editionNotes(String body, {String marker = notesMarker}) {
    final out = <String>[];
    var inside = false, found = false;
    for (final line in const LineSplitter().convert(body)) {
      if (line.startsWith('## ')) {
        if (inside) break;
        if (line.toLowerCase().contains(marker.toLowerCase())) {
          inside = found = true;
          continue;
        }
      } else if (inside) {
        out.add(line);
      }
    }
    return found ? out.join('\n').trim() : body.trim();
  }

  /// Release notes without Markdown marks, for plain text in a dialog.
  static String plainText(String markdown) {
    return const LineSplitter()
        .convert(markdown)
        .map((l) => l
            .replaceAll(RegExp(r'\*\*|__|`'), '')
            .replaceAllMapped(RegExp(r'\[([^\]]+)\]\([^)]+\)'), (m) => m.group(1)!)
            .replaceFirstMapped(RegExp(r'^(\s*)[-*] '), (m) => '${m.group(1)}• ')
            .replaceFirst(RegExp(r'^#+\s*'), ''))
        .join('\n')
        .trim();
  }

  static UpdateInfo parseRelease(Map<String, dynamic> data) {
    final tag = (data['tag_name'] ?? '').toString();
    final assets = <String, String>{};
    for (final a in (data['assets'] as List? ?? const [])) {
      if (a is Map && a['name'] != null && a['browser_download_url'] != null) {
        assets[a['name'].toString()] = a['browser_download_url'].toString();
      }
    }
    return UpdateInfo(
      version: parseVersion(tag).join('.'),
      pageUrl: (data['html_url'] ?? releasesPage).toString(),
      notes: editionNotes((data['body'] ?? '').toString()),
      assets: assets,
    );
  }

  /// Asks GitHub for the newest release. Throws on network/HTTP errors.
  static Future<UpdateInfo> fetchLatest({required String currentVersion, HttpClient? client}) async {
    final http = client ?? HttpClient();
    http.connectionTimeout = const Duration(seconds: 10);
    try {
      final req = await http.getUrl(Uri.parse(latestApiUrl));
      req.headers.set(HttpHeaders.acceptHeader, 'application/vnd.github+json');
      req.headers.set(HttpHeaders.userAgentHeader, 'SteamIdleAutomation-Flutter/$currentVersion');
      final resp = await req.close().timeout(const Duration(seconds: 15));
      final text = await resp.transform(utf8.decoder).join();
      if (resp.statusCode != 200) {
        throw HttpException('GitHub HTTP ${resp.statusCode}');
      }
      final data = jsonDecode(text);
      if (data is! Map<String, dynamic>) throw const FormatException('unexpected answer from GitHub');
      return parseRelease(data);
    } finally {
      if (client == null) http.close(force: true);
    }
  }

  /// The newer release, or `null` when this edition is up to date.
  static Future<UpdateInfo?> checkForUpdate(String currentVersion, {HttpClient? client}) async {
    final info = await fetchLatest(currentVersion: currentVersion, client: client);
    return isNewer(info.version, currentVersion) ? info : null;
  }

  /// True when this copy was installed with the Setup (the Inno uninstaller
  /// sits next to the exe); false for the Portable ZIP or a debug run.
  static bool isInstalledCopy([String? exeDir]) {
    final dir = exeDir ?? ConfigStore.programDir();
    return File('$dir${Platform.pathSeparator}unins000.exe').existsSync();
  }

  /// Downloads [url] into the temp folder and returns the file path.
  static Future<String> download(String url, String name, {void Function(int done, int total)? onProgress}) async {
    final http = HttpClient()..connectionTimeout = const Duration(seconds: 15);
    try {
      final req = await http.getUrl(Uri.parse(url));
      req.headers.set(HttpHeaders.userAgentHeader, 'SteamIdleAutomation-Flutter');
      final resp = await req.close();
      if (resp.statusCode != 200) throw HttpException('HTTP ${resp.statusCode}');
      final target = File('${Directory.systemTemp.path}${Platform.pathSeparator}$name');
      final part = File('${target.path}.part');
      final sink = part.openWrite();
      var done = 0;
      await for (final chunk in resp) {
        sink.add(chunk);
        done += chunk.length;
        onProgress?.call(done, resp.contentLength);
      }
      await sink.close();
      if (target.existsSync()) target.deleteSync();
      await part.rename(target.path);
      return target.path;
    } finally {
      http.close(force: true);
    }
  }
}

class UpdateInfo {
  const UpdateInfo({required this.version, required this.pageUrl, this.notes = '', this.assets = const {}});

  final String version;
  final String pageUrl;
  final String notes;
  final Map<String, String> assets;

  /// `(name, url)` of this edition's file; [kind] is `Setup` or `Portable`.
  (String, String)? assetFor(String kind) {
    for (final e in assets.entries) {
      final n = e.key.toLowerCase();
      if (n.contains(AppUpdater.editionTag.toLowerCase()) && n.contains('-${kind.toLowerCase()}')) {
        if (kind == 'Setup' && !n.endsWith('.exe')) continue;
        return (e.key, e.value);
      }
    }
    return null;
  }
}
