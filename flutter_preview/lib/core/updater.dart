import 'dart:convert';
import 'dart:ffi' show Abi;
import 'dart:io';

import 'package:crypto/crypto.dart' as crypto;

import 'config_store.dart';
import 'update_auto.dart';
import 'update_watch.dart';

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
  static const String releasesApiUrl = 'https://api.github.com/repos/$repo/releases?per_page=20';

  /// A version without its files after this time is broken, not "being built".
  static const int buildHours = 6;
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

  static int compare(String one, String other) {
    final a = parseVersion(one), b = parseVersion(other);
    for (var i = 0; i < 3; i++) {
      if (a[i] != b[i]) return a[i] - b[i];
    }
    return 0;
  }

  static bool isNewer(String latest, String current) => compare(latest, current) > 0;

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
      unfinished: data['prerelease'] == true,
      published: (data['published_at'] ?? '').toString(),
    );
  }

  /// The last releases, highest version first. Throws on network/HTTP errors.
  static Future<List<UpdateInfo>> fetchReleases({required String currentVersion, HttpClient? client}) async {
    final http = client ?? HttpClient();
    http.connectionTimeout = const Duration(seconds: 10);
    try {
      final req = await http.getUrl(Uri.parse(releasesApiUrl));
      req.headers.set(HttpHeaders.acceptHeader, 'application/vnd.github+json');
      req.headers.set(HttpHeaders.userAgentHeader, 'SteamIdleAutomation-Flutter/$currentVersion');
      final resp = await req.close().timeout(const Duration(seconds: 15));
      final text = await resp.transform(utf8.decoder).join();
      if (resp.statusCode != 200) {
        throw HttpException('GitHub HTTP ${resp.statusCode}');
      }
      return parseReleases(jsonDecode(text));
    } finally {
      if (client == null) http.close(force: true);
    }
  }

  /// The number of the newest finished version, read from where `…/releases/latest` points to.
  ///
  /// This page does not count against GitHub's limit of 60 questions an hour, so looking every
  /// minute is fine. `''` = the answer was not understood.
  static Future<String> newestNumber(String currentVersion, {HttpClient? client}) async {
    final http = client ?? HttpClient();
    http.connectionTimeout = const Duration(seconds: 10);
    try {
      final req = await http.headUrl(Uri.parse(releasesPage));
      req.followRedirects = false;
      req.headers.set(HttpHeaders.userAgentHeader, 'SteamIdleAutomation-Flutter/$currentVersion');
      final resp = await req.close().timeout(const Duration(seconds: 15));
      await resp.drain<void>();
      if (!resp.isRedirect && resp.statusCode ~/ 100 != 3) throw HttpException('GitHub HTTP ${resp.statusCode}');
      final parts = (resp.headers.value(HttpHeaders.locationHeader) ?? '').split('/tag/');
      final number = parts.length > 1 ? parseVersion(parts.last).join('.') : '0.0.0';
      return number == '0.0.0' ? '' : number;
    } finally {
      if (client == null) http.close(force: true);
    }
  }

  /// Is [number] a version the last answer [seen] did not know yet? An unknown answer counts as new.
  static bool signIsNew(String number, UpdateLook seen, String current) =>
      number.isEmpty || [current, for (final r in seen.releases) if (!r.unfinished) r.version].every((v) => isNewer(number, v));

  static List<UpdateInfo> parseReleases(Object? data) {
    if (data is! List) throw const FormatException('unexpected answer from GitHub');
    return [
      for (final d in data)
        if (d is Map<String, dynamic> && d['draft'] != true) parseRelease(d),
    ].where((r) => r.version != '0.0.0').toList()
      ..sort((a, b) => compare(b.version, a.version));
  }

  static bool _justOut(UpdateInfo release, DateTime now) {
    final out = DateTime.tryParse(release.published);
    return out == null || now.difference(out) < const Duration(hours: buildHours);
  }

  /// The newest finished version, and the one that is still being built (v4.1.4).
  ///
  /// A release is on GitHub 10 to 30 minutes before its files are. Until v4.1.3 the program only
  /// knew the newest one and could offer nothing but the download page during that time.
  /// Same rules as `choose` in `src/steam_idle/updater.py`.
  static UpdateLook choose(List<UpdateInfo> releases, String current, bool Function(UpdateInfo) hasFile,
      {String unfinished = 'previous', DateTime? now, bool Function(UpdateInfo)? ships}) {
    var newer = [for (final r in releases) if (isNewer(r.version, current)) r];
    // v4.7.0: this program ends with the last version that still has files for it. Everything from the first
    // finished one without them on is a different program: neither offered nor "still being built".
    final end = ships == null ? null : newer.where((r) => !r.unfinished && !ships(r)).lastOrNull;
    if (end != null) newer = [for (final r in newer) if (isNewer(end.version, r.version)) r];
    var offer = newer.where((r) => hasFile(r) && (!r.unfinished || unfinished == 'early')).firstOrNull;
    final building = newer.isNotEmpty && !identical(newer.first, offer) && _justOut(newer.first, now ?? DateTime.now())
        ? newer.first
        : null;
    if (unfinished == 'wait' && building != null) offer = null;
    return UpdateLook(offer: offer, building: building, releases: releases);
  }

  /// Asks GitHub and chooses (see [choose]).
  static Future<UpdateLook> look(String currentVersion, bool Function(UpdateInfo) hasFile,
          {String unfinished = 'previous', HttpClient? client}) async =>
      choose(await fetchReleases(currentVersion: currentVersion, client: client), currentVersion, hasFile, unfinished: unfinished, ships: ships);

  /// Does this release bring the Flutter program at all? The names of Setup and the Portable ZIPs do not tell.
  static bool ships(UpdateInfo info) => info.assets.keys.any((n) => n.contains('Flutter-Dart'));

  /// Is there something for this copy yet? [canSwap]: it can install the `…-Update.zip` itself.
  static bool hasFile(UpdateInfo info, {required bool canSwap, String? system}) {
    if (!ships(info)) return false;
    final os = system ?? Platform.operatingSystem;
    if (os == 'windows' && canSwap) return info.assetFor('Update') != null;
    return info.assets.keys.any((n) => n.toLowerCase().contains('-$os-'));
  }

  /// The options with a valid value each (`update_*` keys of config.json, shared with the Python app).
  static Map<String, Object> normalize(Map<String, dynamic> raw) => {
        for (final MapEntry(:key, :value) in kUpdateDefaults.entries)
          key: switch (value) {
            bool() => raw[key] is bool ? raw[key] as bool : value,
            // v4.1.4 to v4.1.9 only knew "every ... hours"
            int() => _number(raw[key] ?? (key == 'update_check_every' ? raw['update_check_hours'] : null), value, kUpdateLimits[key]!),
            _ when key == 'update_mode' => updateModeFrom(raw),
            _ when key == 'update_log_language' => _languageRe.hasMatch('${raw[key]}') ? '${raw[key]}' : value,
            _ => kUpdateChoices[key]!.contains(raw[key]) ? raw[key] as String : value,
          },
      };
  static final RegExp _languageRe = RegExp(r'^[a-z]{2}(-[A-Z]{2})?$');

  static int _number(Object? raw, int fallback, (int, int) limits) {
    final n = num.tryParse('$raw');
    return n == null || !n.isFinite ? fallback : n.toInt().clamp(limits.$1, limits.$2);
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

/// v4.1.4: what happens while a version is being built, and what the change log shows.
const Map<String, Object> kUpdateDefaults = {
  'update_unfinished': 'previous', // take the newest finished one | wait | early: as soon as our file is there
  'update_check_start': true, // v4.2.0 (update_watch.dart): look right after the start
  'update_check_plan': 'every', // every ... | push = when told (update_push.dart)
  'update_check_every': 6,
  'update_check_unit': 'hours',
  'update_push_rest_hours': 24, // v4.2.8, push: look this often anyway
  'update_push_spread_seconds': 30, // push: wait a random time up to this after the message
  'update_pending_minutes': 15,
  'update_log_language': '', // '' = language of the program
  'update_log_others': false,
  'update_log_tests': false,
  // v4.2.0 (update_auto.dart): off | load and tell | install by itself, and when that is welcome
  'update_mode': kUpdateLoad,
  'update_install_when': 'unused',
  'update_quiet_minutes': 5,
  'update_hours_on': false,
  'update_hours_from': 2,
  'update_hours_to': 7,
  'update_countdown_seconds': 30,
  'update_later_hours': 4,
  'update_min_age_hours': 0,
  'update_min_gap_hours': 0,
  'update_tell_after': true,
  // v4.6.3 (version_back.dart): going back to an older version
  'update_back_updates': 'stay', // afterwards: stay = off, but still told | quiet = off | keep = as they are
  'update_back_backup': true, // copy settings and lists first
  'update_back_keep': 5, // so many copies
};
final Map<String, List<String>> kUpdateChoices = {
  'update_unfinished': const ['previous', 'wait', 'early'],
  'update_mode': kUpdateModes,
  'update_check_plan': kUpdatePlans,
  'update_check_unit': kUpdateUnitMinutes.keys.toList(),
  'update_install_when': kUpdateWhen,
  'update_back_updates': const ['stay', 'quiet', 'keep'],
};
const Map<String, (int, int)> kUpdateLimits = {
  'update_check_every': (1, 999),
  'update_push_rest_hours': (1, 168),
  'update_push_spread_seconds': (0, 600),
  'update_pending_minutes': (5, 240),
  'update_quiet_minutes': (1, 240),
  'update_hours_from': (0, 23),
  'update_hours_to': (0, 23),
  'update_countdown_seconds': (0, 600),
  'update_later_hours': (1, 168),
  'update_min_age_hours': (0, 336),
  'update_min_gap_hours': (0, 336),
  'update_back_keep': (1, 50),
};

/// The answer of GitHub: what this copy can take now and what is still being built.
class UpdateLook {
  const UpdateLook({this.offer, this.building, this.releases = const []});
  final UpdateInfo? offer;
  final UpdateInfo? building;
  final List<UpdateInfo> releases;
}

class UpdateInfo {
  const UpdateInfo(
      {required this.version,
      required this.pageUrl,
      this.notes = '',
      this.assets = const {},
      this.digests = const {},
      this.unfinished = false,
      this.published = ''});

  /// A "pre-release" on GitHub: its files are still being built.
  final bool unfinished;

  /// 2026-12-22T04:42:05Z
  final String published;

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

