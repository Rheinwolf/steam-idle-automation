import 'dart:async';
import 'dart:convert';
import 'dart:io';

import 'community_login.dart';
import 'debug_log.dart';
import 'phone_login.dart' show plT;
import 'qr_login.dart';

class SteamLoginResult {
  const SteamLoginResult({
    required this.ok,
    this.sessionId = '',
    this.steamLoginSecure = '',
    this.message = '',
    this.communitySecure = '',
    this.remembered = true,
  });

  final bool ok;
  final String sessionId;
  final String steamLoginSecure;
  final String message;
  final String communitySecure; // v4.3.2: steamcommunity.com has a cookie of its own
  final bool remembered; // false: "Remember me" was not ticked, no quiet renewal possible
}

/// Pure-Dart Chromium/Edge Mini-Browser Steam Login using Chrome DevTools Protocol (WebSocket).
/// - Ignores stale/expired `oldSteamLoginSecure` tokens so we wait for a genuinely fresh login!
/// - Supports headless 24h background cookie renewal via saved isolated profile.
/// - Supports deleting the saved isolated login profile cleanly.
class SteamMiniBrowserLogin {
  /// Steam's sign-in page of the community: a browser that is signed in already gets that site's own
  /// cookie from it.
  static const String communityLoginUrl = 'https://steamcommunity.com/login/home/?goto=%2Fmy%2Fbadges';

  /// Somebody is signing in right now; the profile belongs to that window.
  static bool windowOpen = false;
  static Future<void> _profileFree = Future.value(); // two browsers cannot share one profile

  static String? findBrowserExecutable() {
    if (Platform.isMacOS) {
      final home = Platform.environment['HOME'] ?? '';
      return _firstExisting([
        for (final base in ['/Applications', '$home/Applications']) ...[
          '$base/Google Chrome.app/Contents/MacOS/Google Chrome',
          '$base/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',
          '$base/Brave Browser.app/Contents/MacOS/Brave Browser',
          '$base/Chromium.app/Contents/MacOS/Chromium',
        ],
      ]);
    }
    if (Platform.isLinux) {
      return _firstExisting([
        for (final dir in ['/usr/bin', '/usr/local/bin', '/snap/bin', '/var/lib/flatpak/exports/bin'])
          for (final name in ['google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser',
              'microsoft-edge', 'microsoft-edge-stable', 'brave-browser', 'brave'])
            '$dir/$name',
      ]);
    }
    if (!Platform.isWindows) return null;
    final pf = Platform.environment['ProgramFiles'] ?? r'C:\Program Files';
    final pf86 = Platform.environment['ProgramFiles(x86)'] ?? r'C:\Program Files (x86)';
    final local = Platform.environment['LOCALAPPDATA'] ?? '';

    final candidates = [
      '$pf86\\Microsoft\\Edge\\Application\\msedge.exe',
      '$pf\\Microsoft\\Edge\\Application\\msedge.exe',
      '$pf\\Google\\Chrome\\Application\\chrome.exe',
      '$pf86\\Google\\Chrome\\Application\\chrome.exe',
      '$local\\Google\\Chrome\\Application\\chrome.exe',
      '$pf\\BraveSoftware\\Brave-Browser\\Application\\brave.exe',
      '$local\\BraveSoftware\\Brave-Browser\\Application\\brave.exe',
    ];
    return _firstExisting(candidates);
  }

  static String? _firstExisting(List<String> candidates) {
    for (final p in candidates) {
      if (File(p).existsSync()) return p;
    }
    return null;
  }

  static Future<bool> clearLoginProfile(String profileDir) async {
    CommunityLogin.forget();
    final d = Directory(profileDir);
    if (!await d.exists()) return true;
    try {
      await d.delete(recursive: true);
      return true;
    } catch (_) {
      return false;
    }
  }

  static Future<SteamLoginResult> runLogin({
    required String profileDir,
    String oldSteamLoginSecure = '',
    void Function(String status)? onStatus,
    bool Function()? isCancelled,
    Duration timeout = const Duration(minutes: 5),
  }) async {
    windowOpen = true; // a silent renewal that is running gives way
    try {
      final res = await _alone(() => _captureWithCdp(
            profileDir: profileDir,
            headless: false,
            oldSteamLoginSecure: oldSteamLoginSecure,
            onStatus: onStatus,
            isCancelled: isCancelled,
            timeout: timeout,
          ));
      if (res.ok) await QrLogin.dropOther(profileDir, res.steamLoginSecure);
      return res;
    } finally {
      windowOpen = false;
    }
  }

  /// Steam's own way to a fresh cookie: whoever is still remembered there comes back signed in.
  static const refreshUrl = 'https://login.steampowered.com/jwt/refresh?redir='
      'https%3A%2F%2Fstore.steampowered.com%2Faccount%2Flicenses%2F';

  /// Does Steam's long-lived sign-in outlast the browser? Only then can it be renewed quietly.
  static bool isRemembered(List<dynamic> cookies) => cookies.any((c) =>
      c is Map &&
      '${c['name']}'.startsWith('steamRefresh') &&
      c['session'] != true &&
      '${c['domain']}'.toLowerCase().replaceFirst(RegExp(r'^\.'), '') == 'login.steampowered.com');

  static Future<T> _alone<T>(Future<T> Function() work) {
    final mine = _profileFree.then((_) => work());
    _profileFree = mine.then((_) {}, onError: (_) {});
    return mine;
  }

  /// Attempts silent headless session refresh using the saved Mini-Browser profile
  /// (useful when Steam's 24h web cookie expires during overnight Free Packages runs).
  static Future<SteamLoginResult> refreshCookiesHeadless({
    required String profileDir,
    String oldSteamLoginSecure = '',
  }) async {
    if (!await Directory(profileDir).exists()) {
      return const SteamLoginResult(ok: false, message: 'Kein gespeichertes Login-Profil vorhanden.');
    }
    // v4.4.6: a sign-in approved on the phone renews itself without any browser
    final kept = await QrLogin.renew(profileDir, oldSteamLoginSecure);
    if (kept != null) {
      if (kept.community.isNotEmpty) CommunityLogin.remember(kept.community);
      if (kept.ok) {
        return SteamLoginResult(
            ok: true, sessionId: kept.sessionId, steamLoginSecure: kept.store, communitySecure: kept.community);
      }
      final browserUsed = [for (final name in const ['Local State', 'Default'])
        FileSystemEntity.typeSync('$profileDir${Platform.pathSeparator}$name') != FileSystemEntityType.notFound];
      if (!browserUsed.contains(true)) return SteamLoginResult(ok: false, message: plT('pl_err_network'));
    }
    return _alone(() => _captureWithCdp(
          profileDir: profileDir,
          headless: true,
          oldSteamLoginSecure: oldSteamLoginSecure,
          isCancelled: () => windowOpen,
          timeout: const Duration(seconds: 18),
        ));
  }

  static Future<SteamLoginResult> _captureWithCdp({
    required String profileDir,
    required bool headless,
    String oldSteamLoginSecure = '',
    void Function(String status)? onStatus,
    bool Function()? isCancelled,
    required Duration timeout,
  }) async {
    final exe = findBrowserExecutable();
    if (exe == null) {
      return const SteamLoginResult(
        ok: false,
        message: 'Kein Edge/Chrome/Brave Browser gefunden.',
      );
    }

    final server = await ServerSocket.bind(InternetAddress.loopbackIPv4, 0);
    final port = server.port;
    await server.close();

    final pDir = Directory(profileDir);
    if (!await pDir.exists()) {
      await pDir.create(recursive: true);
    }

    final args = <String>[
      '--user-data-dir=${pDir.path}',
      '--remote-debugging-port=$port',
      '--no-first-run',
      '--no-default-browser-check',
      if (headless) ...[
        '--headless=new',
        '--disable-gpu',
        refreshUrl,
      ] else ...[
        '--app=https://store.steampowered.com/login/?redir=account/licenses/',
        '--window-size=540,720',
      ],
    ];

    onStatus?.call(headless ? 'Erneuere Steam-Session im Hintergrund …' : 'Öffne Steam Mini-Browser …');
    final proc = await Process.start(exe, args, runInShell: false);

    final deadline = DateTime.now().add(timeout);
    final httpClient = HttpClient()..connectionTimeout = const Duration(seconds: 3);
    var seenCdpOnce = false;
    var missingCdpStreak = 0;
    String? lastWsUrl;

    try {
      while (DateTime.now().isBefore(deadline)) {
        if (isCancelled != null && isCancelled()) {
          return const SteamLoginResult(ok: false, message: 'Login abgebrochen.');
        }

        final wsUrl = await _discoverCdpWsUrl(httpClient, port);
        if (wsUrl != null) {
          seenCdpOnce = true;
          missingCdpStreak = 0;
          lastWsUrl = wsUrl;
          final raw = await cookiesOverCdp(wsUrl);
          final cookies = raw == null ? null : extractStoreCookies(raw);
          if (cookies != null) {
            final sid = cookies['sessionid'] ?? '';
            final sls = cookies['steamLoginSecure'] ?? '';
            final isFresh = oldSteamLoginSecure.isEmpty || sls != oldSteamLoginSecure;
            if (sid.isNotEmpty && sls.isNotEmpty && isFresh) {
              final community = await communityCookie(wsUrl, sls, isCancelled: isCancelled);
              return SteamLoginResult(
                ok: true,
                sessionId: sid,
                steamLoginSecure: sls,
                message: 'Frische Steam-Web-Session erfolgreich erfasst!',
                communitySecure: community,
                remembered: isRemembered(await cookiesOverCdp(wsUrl) ?? raw!),
              );
            }
          }
        } else if (seenCdpOnce) {
          missingCdpStreak++;
          if (missingCdpStreak >= 3) {
            return const SteamLoginResult(ok: false, message: 'Mini-Browser wurde geschlossen.');
          }
        }
        await Future<void>.delayed(const Duration(milliseconds: 850));
      }
      return const SteamLoginResult(ok: false, message: 'Login-Zeitlimit erreicht.');
    } catch (e) {
      return SteamLoginResult(ok: false, message: 'Mini-Browser Fehler: $e');
    } finally {
      httpClient.close(force: true);
      // a clean end lets the browser write the login into its profile
      if (lastWsUrl != null) {
        await _cdp(lastWsUrl, 'Browser.close');
        await proc.exitCode.timeout(const Duration(seconds: 10), onTimeout: () => -1);
      }
      try {
        proc.kill();
      } catch (_) {}
    }
  }

  static Future<String?> _discoverCdpWsUrl(HttpClient client, int port) async {
    try {
      final req = await client.getUrl(Uri.parse('http://127.0.0.1:$port/json/list'));
      final resp = await req.close().timeout(const Duration(seconds: 2));
      if (resp.statusCode != 200) return null;
      final body = await resp.transform(utf8.decoder).join();
      final list = jsonDecode(body);
      if (list is List) {
        for (final item in list) {
          if (item is Map && item['webSocketDebuggerUrl'] is String) {
            return item['webSocketDebuggerUrl'] as String;
          }
        }
      }
    } catch (_) {}
    return null;
  }

  /// Extracts `sessionid` & `steamLoginSecure` from raw CDP cookie list,
  /// preferring `store.steampowered.com` over generic `steampowered.com`.
  static Map<String, String>? extractStoreCookies(List<dynamic> cookies) {
    String? sid;
    String? sls;
    var sidFromStore = false;
    var slsFromStore = false;
    for (final c in cookies) {
      if (c is! Map) continue;
      final domain = (c['domain'] ?? '').toString().toLowerCase();
      if (!domain.contains('steampowered.com')) continue;
      final isStore = domain.contains('store.steampowered.com');
      final name = (c['name'] ?? '').toString();
      final val = (c['value'] ?? '').toString();
      if (name == 'sessionid' && val.isNotEmpty) {
        if (sid == null || (isStore && !sidFromStore)) {
          sid = val;
          sidFromStore = isStore;
        }
      } else if (name == 'steamLoginSecure' && val.isNotEmpty) {
        if (sls == null || (isStore && !slsFromStore)) {
          sls = val;
          slsFromStore = isStore;
        }
      }
    }
    if (sid != null && sls != null) {
      return {'sessionid': sid, 'steamLoginSecure': sls};
    }
    return null;
  }

  /// The `steamLoginSecure` of `steamcommunity.com`, '' when there is none.
  static String extractCommunityCookie(List<dynamic> cookies) {
    for (final c in cookies) {
      if (c is! Map || c['name'] != 'steamLoginSecure') continue;
      final domain = '${c['domain'] ?? ''}'.toLowerCase();
      if (domain == 'steamcommunity.com' || domain == '.steamcommunity.com') return '${c['value'] ?? ''}'.trim();
    }
    return '';
  }

  /// Waits for the community's own cookie; after a moment its sign-in page is asked for it.
  /// Without one the login still counts: the store works, only the community pages do not.
  static Future<String> communityCookie(String wsUrl, String storeSecure,
      {bool Function()? isCancelled, Duration wait = const Duration(seconds: 9)}) async {
    final steamId = CommunityLogin.split(storeSecure).$1;
    if (steamId == null) return '';
    final watch = Stopwatch()..start();
    var asked = false;
    while (watch.elapsed < wait && !(isCancelled?.call() ?? false)) {
      final cookies = await cookiesOverCdp(wsUrl);
      if (cookies == null) break;
      final value = extractCommunityCookie(cookies);
      if (CommunityLogin.usable(value, steamId)) {
        CommunityLogin.remember(value);
        DebugLogger.instance.info('login', 'steamcommunity.com login captured too');
        return value;
      }
      if (!asked && watch.elapsedMilliseconds >= 1500) {
        asked = true;
        await _cdp(wsUrl, 'Page.navigate', {'url': communityLoginUrl});
      }
      await Future<void>.delayed(const Duration(milliseconds: 300));
    }
    DebugLogger.instance.info('login', 'no steamcommunity.com login in the Mini-Browser');
    return '';
  }

  /// Every cookie of the Mini-Browser, `null` when it does not answer.
  static Future<List<dynamic>?> cookiesOverCdp(String wsUrl) async {
    final result = await _cdp(wsUrl, 'Network.getAllCookies');
    if (result == null) return null;
    return result['cookies'] is List ? result['cookies'] as List : const [];
  }

  static Future<Map<dynamic, dynamic>?> _cdp(String wsUrl, String method,
      [Map<String, Object> params = const {}]) async {
    WebSocket? ws;
    try {
      ws = await WebSocket.connect(wsUrl).timeout(const Duration(seconds: 2));
      ws.add(jsonEncode({'id': 1, 'method': method, 'params': params}));
      await for (final raw in ws.timeout(const Duration(seconds: 2))) {
        final msg = jsonDecode(raw.toString());
        if (msg is Map && msg['id'] == 1) return msg['result'] is Map ? msg['result'] as Map : const {};
      }
    } catch (_) {
    } finally {
      try {
        await ws?.close().timeout(const Duration(seconds: 1));
      } catch (_) {}
    }
    return null;
  }
}
