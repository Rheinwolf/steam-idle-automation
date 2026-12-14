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
/// Captures `sessionid` and `steamLoginSecure` automatically without manual F12 cookie copying.
class SteamMiniBrowserLogin {
  static String? findBrowserExecutable() {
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
    for (final p in candidates) {
      if (File(p).existsSync()) return p;
    }
    return null;
  }

  static Future<SteamLoginResult> runLogin({
    required String profileDir,
    void Function(String status)? onStatus,
    bool Function()? isCancelled,
    Duration timeout = const Duration(minutes: 5),
  }) async {
    final exe = findBrowserExecutable();
    if (exe == null) {
      return const SteamLoginResult(
        ok: false,
        message: 'Kein Edge/Chrome/Brave Browser gefunden.',
      );
    }

    // Pick a free local TCP port for CDP
    final server = await ServerSocket.bind(InternetAddress.loopbackIPv4, 0);
    final port = server.port;
    await server.close();

    final pDir = Directory(profileDir);
    if (!await pDir.exists()) {
      await pDir.create(recursive: true);
    }

    onStatus?.call('Öffne Steam Mini-Browser …');
    final proc = await Process.start(
      exe,
      [
        '--user-data-dir=${pDir.path}',
        '--remote-debugging-port=$port',
        '--app=https://store.steampowered.com/login/?redir=account/licenses/',
        '--window-size=540,720',
        '--no-first-run',
        '--no-default-browser-check',
      ],
      runInShell: false,
    );

    final deadline = DateTime.now().add(timeout);
    final httpClient = HttpClient()..connectionTimeout = const Duration(seconds: 3);

    try {
      while (DateTime.now().isBefore(deadline)) {
        if (isCancelled != null && isCancelled()) {
          return const SteamLoginResult(ok: false, message: 'Login abgebrochen.');
        }

        final wsUrl = await _discoverCdpWsUrl(httpClient, port);
        if (wsUrl != null) {
          final cookies = await _fetchCookiesOverCdp(wsUrl);
          if (cookies != null) {
            final sid = cookies['sessionid'] ?? '';
            final sls = cookies['steamLoginSecure'] ?? '';
            if (sid.isNotEmpty && sls.isNotEmpty) {
              return SteamLoginResult(
                ok: true,
                sessionId: sid,
                steamLoginSecure: sls,
                message: 'Steam-Web-Session erfolgreich erfasst!',
              );
            }
          }
        }
        await Future<void>.delayed(const Duration(milliseconds: 900));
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

  static Future<Map<String, String>?> _fetchCookiesOverCdp(String wsUrl) async {
    WebSocket? ws;
    try {
      ws = await WebSocket.connect(wsUrl).timeout(const Duration(seconds: 2));
      ws.add(jsonEncode({'id': 1, 'method': 'Network.getAllCookies'}));
      await for (final raw in ws.timeout(const Duration(seconds: 2))) {
        final msg = jsonDecode(raw.toString());
        if (msg is Map && msg['id'] == 1) {
          final result = msg['result'];
          final cookies = (result is Map && result['cookies'] is List) ? result['cookies'] as List : const [];
          String? sid;
          String? sls;
          for (final c in cookies) {
            if (c is! Map) continue;
            final domain = (c['domain'] ?? '').toString().toLowerCase();
            if (!domain.contains('steampowered.com')) continue;
            final name = (c['name'] ?? '').toString();
            final val = (c['value'] ?? '').toString();
            if (name == 'sessionid' && val.isNotEmpty) {
              if (sid == null || domain.contains('store.steampowered.com')) sid = val;
            } else if (name == 'steamLoginSecure' && val.isNotEmpty) {
              if (sls == null || domain.contains('store.steampowered.com')) sls = val;
            }
          }
          if (sid != null && sls != null) {
            return {'sessionid': sid, 'steamLoginSecure': sls};
          }
          return null;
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
