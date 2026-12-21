import 'dart:convert';
import 'dart:ffi' show Abi;
import 'dart:io';

import 'package:crypto/crypto.dart' as crypto;

import 'config_store.dart';

/// The download is not from GitHub, has an unsafe name or a wrong checksum.
class UpdateVerifyError implements Exception {
  const UpdateVerifyError(this.message);
  final String message;
  @override
  String toString() => 'UpdateVerifyError: $message';
}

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

  /// Heading of the changes both programs share (one section since v3.6.4).
  static const String sharedMarker = 'in both programs';

  static final RegExp _versionRe = RegExp(r'(\d+)\.(\d+)(?:\.(\d+))?');

  /// Downloads only come from GitHub over HTTPS (release files redirect to these hosts).
  static const List<String> trustedHosts = [
    'github.com',
    'objects.githubusercontent.com',
    'release-assets.githubusercontent.com',
  ];
  static final RegExp _safeNameRe = RegExp(r'^[A-Za-z0-9][A-Za-z0-9._-]{0,150}$');
  static final RegExp _digestRe = RegExp(r'^sha256:([0-9a-f]{64})$');
  static final RegExp _hexRe = RegExp(r'^[0-9a-f]{64}$');

  /// True for an `https://` address on GitHub (or its release download hosts).
  static bool isTrustedUrl(String url) {
    final u = Uri.tryParse(url);
    if (u == null) return false;
    return u.scheme == 'https' && trustedHosts.contains(u.host.toLowerCase());
  }

  /// A release file name that cannot leave the download folder (no `..`, no slashes).
  static String safeFileName(String name) {
    final base = name.replaceAll('\\', '/').split('/').last;
    if (!_safeNameRe.hasMatch(base) || base.contains('..')) {
      throw UpdateVerifyError('unsafe file name: $name');
    }
    return base;
  }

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

  /// `(heading, text)` of the first `## ` section whose heading contains [marker].
  static (String, String) _section(String body, String marker) {
    var heading = '';
    final out = <String>[];
    for (final line in const LineSplitter().convert(body)) {
      if (line.startsWith('## ')) {
        if (heading.isNotEmpty) break;
        if (line.toLowerCase().contains(marker.toLowerCase())) heading = line;
      } else if (heading.isNotEmpty) {
        out.add(line);
      }
    }
    return (heading, out.join('\n').trim());
  }

  /// What the update window shows (v3.9.3): the shared changes first, then this
  /// edition's own. Before, the shared section was missing and the window
  /// mostly said "No individual changes". The download hint is no news.
  static String releaseNotes(String body, {String marker = notesMarker}) {
    final (sharedHead, shared) = _section(body, sharedMarker);
    final (ownHead, ownRaw) = _section(body, marker);
    final own = ownRaw.split('\n').where((l) => !l.startsWith('**Single files**')).join('\n').trim();
    if (shared.isEmpty) return ownHead.isEmpty ? editionNotes(body, marker: marker) : own;
    return ['$sharedHead\n\n$shared', if (own.isNotEmpty) '$ownHead\n\n$own'].join('\n\n');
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
        .replaceAll(RegExp(r'\n{3,}'), '\n\n')
        .trim();
  }

  static UpdateInfo parseRelease(Map<String, dynamic> data) {
    final tag = (data['tag_name'] ?? '').toString();
    final assets = <String, String>{};
    final digests = <String, String>{};
    for (final a in (data['assets'] as List? ?? const [])) {
      if (a is Map && a['name'] != null && a['browser_download_url'] != null) {
        assets[a['name'].toString()] = a['browser_download_url'].toString();
        final m = _digestRe.firstMatch((a['digest'] ?? '').toString().trim().toLowerCase());
        if (m != null) digests[a['name'].toString()] = m.group(1)!;
      }
    }
    return UpdateInfo(
      version: parseVersion(tag).join('.'),
      pageUrl: (data['html_url'] ?? releasesPage).toString(),
      notes: releaseNotes((data['body'] ?? '').toString()),
      assets: assets,
      digests: digests,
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

  /// Downloads [url] into a new private temp folder and returns the file path.
  ///
  /// Security (v3.2.8): only HTTPS addresses on GitHub are fetched (also after
  /// redirects), the file name cannot point outside the folder, the folder is
  /// fresh (nothing can be planted there beforehand) and, when GitHub reports a
  /// SHA-256 checksum for the file ([sha256]), the download must match it or it
  /// is deleted and [UpdateVerifyError] is thrown. The file is started
  /// afterwards with admin rights, so this check matters.
  static Future<String> download(String url, String name,
      {void Function(int done, int total)? onProgress, String sha256 = '', HttpClient? client}) async {
    if (!isTrustedUrl(url)) throw UpdateVerifyError('refusing to download from $url');
    final base = safeFileName(name);
    final expected = sha256.trim().toLowerCase();
    if (expected.isNotEmpty && !_hexRe.hasMatch(expected)) throw const UpdateVerifyError('invalid checksum');
    final http = client ?? HttpClient();
    http.connectionTimeout = const Duration(seconds: 15);
    try {
      final req = await http.getUrl(Uri.parse(url));
      req.headers.set(HttpHeaders.userAgentHeader, 'SteamIdleAutomation-Flutter');
      final resp = await req.close();
      for (final r in resp.redirects) {
        if (!isTrustedUrl(r.location.toString())) {
          throw UpdateVerifyError('download was redirected to ${r.location}');
        }
      }
      if (resp.statusCode != 200) throw HttpException('HTTP ${resp.statusCode}');
      final folder = Directory.systemTemp.createTempSync('sia-update-');
      final target = File('${folder.path}${Platform.pathSeparator}$base');
      final part = File('${target.path}.part');
      final sink = part.openWrite();
      final hashOut = _DigestSink();
      final hasher = crypto.sha256.startChunkedConversion(hashOut);
      var done = 0;
      await for (final chunk in resp) {
        sink.add(chunk);
        hasher.add(chunk);
        done += chunk.length;
        onProgress?.call(done, resp.contentLength);
      }
      await sink.close();
      hasher.close();
      if (expected.isNotEmpty && !_sameText(hashOut.value.toString(), expected)) {
        try {
          part.deleteSync();
        } catch (_) {}
        throw const UpdateVerifyError('checksum mismatch: the download is damaged or was changed');
      }
      await part.rename(target.path);
      return target.path;
    } finally {
      if (client == null) http.close(force: true);
    }
  }

  static bool _sameText(String a, String b) {
    if (a.length != b.length) return false;
    var diff = 0;
    for (var i = 0; i < a.length; i++) {
      diff |= a.codeUnitAt(i) ^ b.codeUnitAt(i);
    }
    return diff == 0;
  }
}

class _DigestSink implements Sink<crypto.Digest> {
  late crypto.Digest value;
  @override
  void add(crypto.Digest data) => value = data;
  @override
  void close() {}
}

class UpdateInfo {
  const UpdateInfo(
      {required this.version, required this.pageUrl, this.notes = '', this.assets = const {}, this.digests = const {}});

  final String version;
  final String pageUrl;
  final String notes;
  final Map<String, String> assets;

  /// File name → SHA-256 (hex) as GitHub reports it for the release file.
  final Map<String, String> digests;

  /// `(name, url)` of this edition's file; [kind] is `Setup`, `Portable` or `Update`
  /// (`…-windows-x64-Update.zip`: the program folder for the built-in updater, v3.6.8).
  /// The native Windows ARM64 build (`…-windows-arm64-…`) only updates to
  /// ARM64 files, every other build never picks them (v3.6.1).
  (String, String)? assetFor(String kind, {bool? arm64}) {
    final wantArm = arm64 ?? isWindowsArm64Build;
    if (kind == 'Setup') {
      // v3.6.7: ONE Windows Setup for both programs and both architectures
      // (it picks x64/ARM64 itself and pre-selects the installed programs).
      for (final e in assets.entries) {
        if (e.key.toLowerCase().endsWith('-windows-setup.exe')) return (e.key, e.value);
      }
    }
    for (final e in assets.entries) {
      final n = e.key.toLowerCase();
      if (n.contains(AppUpdater.editionTag.toLowerCase()) && n.contains('-${kind.toLowerCase()}')) {
        if (kind == 'Setup' && !n.endsWith('.exe')) continue;
        if (kind == 'Update' && !n.endsWith('.zip')) continue;
        if (n.contains('-windows-arm64-') != wantArm) continue;
        return (e.key, e.value);
      }
    }
    return null;
  }
}

/// True when this program itself runs as native Windows ARM64 code
/// (an x64 build in Windows' emulation reports x64 here).
bool get isWindowsArm64Build => Abi.current() == Abi.windowsArm64;

