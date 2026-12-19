import 'dart:convert';
import 'dart:io';

import 'config_store.dart';
import 'purchase_result.dart';

/// Redeem many Steam keys in one go (checklist item G). Same rules as the
/// Python app's `key_redeem.py`: find every key in pasted text, POST each to
/// `/account/ajaxregisterkey/` (`product_key` + `sessionid`) a few seconds
/// apart, stop on Steam's limit (code 53) or a lost login and leave the rest
/// "waiting". History is saved with masked keys only.
enum KeyState { redeemed, owned, invalid, used, baseGame, region, rateLimit, auth, failed, waiting }

class KeyResult {
  KeyResult(this.key, this.state, {this.code, this.packages = const [], this.detail = ''});

  final String key;
  final KeyState state;
  final int? code;
  final List<(int, String)> packages;
  final String detail;

  String get title => packages.map((p) => p.$2).join(', ');
}

class KeyRedeem {
  KeyRedeem._();

  static const String registerUrl = 'https://store.steampowered.com/account/ajaxregisterkey/';
  static const String referer = 'https://store.steampowered.com/account/registerkey';
  static const Duration delay = Duration(seconds: 3);
  static const String historyFile = 'keys_redeemed.json';
  static const int historyLimit = 500;

  static final RegExp _keyRe = RegExp(r'(?<![A-Z0-9-])([A-Z0-9]{5}(?:-[A-Z0-9]{5}){2,4})(?![A-Z0-9-])');
  static const Map<int, KeyState> _codeStates = {
    9: KeyState.owned,
    14: KeyState.invalid,
    15: KeyState.used,
    24: KeyState.baseGame,
    13: KeyState.region,
    53: KeyState.rateLimit,
  };

  /// Every Steam key in [text], upper-cased, first occurrence wins.
  static List<String> extractKeys(String text) {
    final out = <String>[];
    for (final m in _keyRe.allMatches(text.toUpperCase())) {
      final k = m.group(1)!;
      if (!out.contains(k)) out.add(k);
    }
    return out;
  }

  /// `ABCDE-FGHIJ-KLMNO` -> `ABCDE-*****-*****`.
  static String mask(String key) {
    final parts = key.split('-');
    return [parts.first, ...List.filled(parts.length - 1, '*****')].join('-');
  }

  static KeyResult interpret(String key, int status, String body) {
    if (status == 401 || status == 403) return KeyResult(key, KeyState.auth, detail: 'HTTP $status');
    if (status != 200) return KeyResult(key, KeyState.failed, detail: 'HTTP $status');
    Object? data;
    try {
      data = jsonDecode(body);
    } catch (_) {
      final login = body.toLowerCase().contains('login');
      return KeyResult(key, login ? KeyState.auth : KeyState.failed,
          detail: login ? 'not logged in' : 'unexpected answer');
    }
    if (data is! Map) return KeyResult(key, KeyState.failed, detail: 'unexpected answer');
    final packages = <(int, String)>[];
    final info = data['purchase_receipt_info'];
    if (info is Map && info['line_items'] is List) {
      for (final item in info['line_items'] as List) {
        if (item is Map) {
          packages.add((int.tryParse('${item['packageid'] ?? 0}') ?? 0, '${item['line_item_description'] ?? ''}'));
        }
      }
    }
    if (data['success'] == 1 || data['success'] == true) {
      return KeyResult(key, KeyState.redeemed, code: 0, packages: packages);
    }
    final code = int.tryParse('${data['purchase_result_details']}');
    return KeyResult(key, code == null ? KeyState.failed : (_codeStates[code] ?? KeyState.failed),
        code: code, packages: packages, detail: code == null ? '' : describePurchaseResult(code));
  }

  /// Sends one key to Steam.
  static Future<KeyResult> redeem(AppConfig cfg, String key,
      {Future<(int, String)> Function(Uri uri, String cookies, String body)? post}) async {
    if (!cfg.hasFreeSession) return KeyResult(key, KeyState.auth, detail: 'sessionid / steamLoginSecure missing');
    final body = 'product_key=${Uri.encodeQueryComponent(key)}&sessionid=${Uri.encodeQueryComponent(cfg.freeSessionId)}';
    final cookies = 'sessionid=${cfg.freeSessionId}; steamLoginSecure=${cfg.freeSteamLoginSecure}';
    try {
      final (status, text) = await (post ?? _post)(Uri.parse(registerUrl), cookies, body);
      return interpret(key, status, text);
    } catch (e) {
      return KeyResult(key, KeyState.failed, detail: '$e');
    }
  }

  /// One key after another; stops on Steam's limit or a lost login, the rest come back `waiting`.
  static Future<List<KeyResult>> redeemAll(
    List<String> keys,
    Future<KeyResult> Function(String key) send, {
    void Function(KeyResult r)? onResult,
    bool Function()? shouldStop,
    Duration pause = delay,
    Future<void> Function(Duration d)? wait,
  }) async {
    final results = <KeyResult>[];
    var stop = false;
    for (final key in keys) {
      KeyResult r;
      if (stop || (shouldStop?.call() ?? false)) {
        r = KeyResult(key, KeyState.waiting);
      } else {
        if (results.isNotEmpty && pause > Duration.zero) await (wait ?? Future<void>.delayed)(pause);
        if (shouldStop?.call() ?? false) {
          r = KeyResult(key, KeyState.waiting);
        } else {
          r = await send(key);
          if (r.state == KeyState.rateLimit || r.state == KeyState.auth) stop = true;
        }
      }
      results.add(r);
      onResult?.call(r);
    }
    return results;
  }

  static Map<KeyState, int> summary(Iterable<KeyResult> results) {
    final out = <KeyState, int>{};
    for (final r in results) {
      out[r.state] = (out[r.state] ?? 0) + 1;
    }
    return out;
  }

  static String stateName(KeyState s) => switch (s) {
        KeyState.baseGame => 'base_game',
        KeyState.rateLimit => 'rate_limit',
        _ => s.name,
      };

  /// Appends to `keys_redeemed.json` (same file and format as the Python app; masked keys).
  static Future<void> appendHistory(String dataDir, Iterable<KeyResult> results, {DateTime? now}) async {
    if (dataDir.isEmpty) return;
    final file = File('$dataDir${Platform.pathSeparator}$historyFile');
    var rows = <dynamic>[];
    try {
      final old = jsonDecode(await file.readAsString());
      if (old is List) rows = old;
    } catch (_) {}
    final stamp = (now ?? DateTime.now()).millisecondsSinceEpoch ~/ 1000;
    for (final r in results) {
      if (r.state == KeyState.waiting) continue;
      rows.add({
        'key': mask(r.key),
        'state': stateName(r.state),
        'code': r.code,
        'packages': [for (final p in r.packages) [p.$1, p.$2]],
        'time': stamp,
      });
    }
    if (rows.length > historyLimit) rows = rows.sublist(rows.length - historyLimit);
    await file.parent.create(recursive: true);
    await file.writeAsString(const JsonEncoder.withIndent(' ').convert(rows));
  }

  static Future<(int, String)> _post(Uri uri, String cookies, String body) async {
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
    try {
      final req = await client.postUrl(uri);
      req.followRedirects = false;
      req.headers.set(HttpHeaders.cookieHeader, cookies);
      req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0');
      req.headers.set(HttpHeaders.refererHeader, referer);
      req.headers.set('Origin', 'https://store.steampowered.com');
      req.headers.set('X-Requested-With', 'XMLHttpRequest');
      req.headers.contentType = ContentType('application', 'x-www-form-urlencoded', charset: 'utf-8');
      req.write(body);
      final resp = await req.close().timeout(const Duration(seconds: 20));
      return (resp.statusCode, await resp.transform(const Utf8Decoder(allowMalformed: true)).join());
    } finally {
      client.close(force: true);
    }
  }
}
