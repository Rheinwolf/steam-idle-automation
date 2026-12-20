import 'dart:async';
import 'dart:convert';
import 'dart:io';

class SteamLoginResult {
  const SteamLoginResult({
    required this.ok,
    this.sessionId = '',
    this.steamLoginSecure = '',
    this.message = '',
  });

  final bool ok;
  final String sessionId;
  final String steamLoginSecure;
  final String message;
}

/// Pure-Dart Chromium/Edge Mini-Browser Steam Login using Chrome DevTools Protocol (WebSocket).
/// - Ignores stale/expired `oldSteamLoginSecure` tokens so we wait for a genuinely fresh login!
/// - Supports headless 24h background cookie renewal via saved isolated profile.
/// - Supports deleting the saved isolated login profile cleanly.
class SteamMiniBrowserLogin {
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
    return _captureWithCdp(
      profileDir: profileDir,
      headless: false,
      oldSteamLoginSecure: oldSteamLoginSecure,
      onStatus: onStatus,
      isCancelled: isCancelled,
      timeout: timeout,
    );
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
    return _captureWithCdp(
      profileDir: profileDir,
      headless: true,
      oldSteamLoginSecure: oldSteamLoginSecure,
      timeout: const Duration(seconds: 18),
    );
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
        'https://store.steampowered.com/account/licenses/',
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

    try {
      while (DateTime.now().isBefore(deadline)) {
        if (isCancelled != null && isCancelled()) {
          return const SteamLoginResult(ok: false, message: 'Login abgebrochen.');
        }

        final wsUrl = await _discoverCdpWsUrl(httpClient, port);
        if (wsUrl != null) {
          seenCdpOnce = true;
          missingCdpStreak = 0;
          final cookies = await _fetchCookiesOverCdp(wsUrl);
          if (cookies != null) {
            final sid = cookies['sessionid'] ?? '';
            final sls = cookies['steamLoginSecure'] ?? '';
            final isFresh = oldSteamLoginSecure.isEmpty || sls != oldSteamLoginSecure;
            if (sid.isNotEmpty && sls.isNotEmpty && isFresh) {
              return SteamLoginResult(
                ok: true,
                sessionId: sid,
                steamLoginSecure: sls,
                message: 'Frische Steam-Web-Session erfolgreich erfasst!',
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

  static Future<Map<String, String>?> _fetchCookiesOverCdp(String wsUrl) async {
    WebSocket? ws;
    try {
      ws = await WebSocket.connect(wsUrl).timeout(const Duration(seconds: 2));
      ws.add(jsonEncode({'id': 1, 'method': 'Network.getAllCookies'}));
      await for (final raw in ws.timeout(const Duration(seconds: 2))) {
        final msg = jsonDecode(raw.toString());
        if (msg is Map && msg['id'] == 1) {
          final result = msg['result'];
          final cookies =
              (result is Map && result['cookies'] is List) ? result['cookies'] as List : const [];
          return extractStoreCookies(cookies);
        }
      }
    } catch (_) {} finally {
      try {
        await ws?.close();
      } catch (_) {}
    }
    return null;
  }
}
