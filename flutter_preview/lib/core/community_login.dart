import 'dart:convert';

import 'debug_log.dart';
import 'steam_login.dart';

/// The login of steamcommunity.com (v4.3.2), twin of Python's `community_login.py`.
///
/// Steam hands out one `steamLoginSecure` per website: the one of the store does not open the badges,
/// the inventory or the own listings. The Mini-Browser gets both when somebody signs in, and the profile
/// it keeps can ask for a new one. The community's cookie is remembered **in memory only** and fetched
/// from that profile when it is missing or has run out. Nothing here is written or logged.
class CommunityLogin {
  static const Duration spare = Duration(minutes: 2); // a cookie that ends this soon is not used any more
  static const Duration retry = Duration(minutes: 15); // after a try without success

  static final Map<int, String> _held = {};
  static final Map<int, DateTime> _failedAt = {};
  static Future<void> _queue = Future.value();

  /// Where the Mini-Browser keeps its login; set by the window, `null` in tests.
  static String Function()? profileDir;

  /// SteamID64 (`null` = not a login) and token of a `steamLoginSecure` cookie.
  static (int?, String) split(String value) {
    String raw;
    try {
      raw = Uri.decodeComponent(value.trim());
    } on ArgumentError {
      raw = value.trim();
    }
    final cut = raw.indexOf('||');
    final head = cut < 0 ? raw : raw.substring(0, cut);
    return (RegExp(r'^7656\d{13}$').hasMatch(head) ? int.parse(head) : null, cut < 0 ? '' : raw.substring(cut + 2));
  }

  /// What the token says about itself; empty when it is not one of Steam's web tokens.
  static Map<dynamic, dynamic> claims(String token) {
    final parts = token.split('.');
    if (parts.length != 3) return const {};
    try {
      final data = jsonDecode(utf8.decode(base64Url.decode(base64Url.normalize(parts[1]))));
      return data is Map ? data : const {};
    } on FormatException {
      return const {};
    }
  }

  /// False for a cookie that only counts in the store. Unknown shapes get the benefit of the doubt.
  static bool opensCommunity(String value) {
    final said = claims(split(value).$2);
    if (said.isEmpty) return true;
    final aud = said['aud'];
    final audience = {for (final a in aud is List ? aud : [aud]) '$a'};
    return audience.intersection(const {'web:community', 'mobile', 'client'}).isNotEmpty;
  }

  /// A cookie of this account that has not run out.
  static bool usable(String value, int? steamId, {DateTime? now}) {
    final (owner, token) = split(value);
    if (steamId == null || owner != steamId || token.isEmpty) return false;
    final ends = claims(token)['exp'];
    return ends is! num || ends * 1000 > (now ?? DateTime.now()).add(spare).millisecondsSinceEpoch;
  }

  static void remember(String value) {
    final (steamId, token) = split(value);
    if (steamId == null || token.isEmpty) return;
    _held[steamId] = value.trim();
    _failedAt.remove(steamId);
  }

  static void forget() {
    _held.clear();
    _failedAt.clear();
  }

  static Future<String> _fromProfile() async {
    final dir = profileDir?.call() ?? '';
    // a second browser would close the sign-in window
    if (dir.isEmpty || SteamMiniBrowserLogin.windowOpen) return '';
    return (await SteamMiniBrowserLogin.refreshCookiesHeadless(profileDir: dir)).communitySecure;
  }

  /// The cookie to send to steamcommunity.com for this login. Can take some seconds the first time.
  static Future<String> secureFor(String storeSecure, {Future<String> Function()? fetch}) {
    final steamId = split(storeSecure).$1;
    if (steamId == null) return Future.value(storeSecure);
    final answer = _queue.then((_) async {
      final held = _held[steamId] ?? '';
      if (usable(held, steamId)) return held;
      if (opensCommunity(storeSecure)) return storeSecure;
      final failed = _failedAt[steamId];
      if (failed != null && DateTime.now().difference(failed) < retry) return storeSecure;
      var fresh = '';
      try {
        fresh = await (fetch ?? _fromProfile)();
      } catch (e) {
        DebugLogger.instance.warn('login', 'community login: ${e.runtimeType}');
      }
      if (usable(fresh, steamId)) {
        remember(fresh);
        return fresh;
      }
      _failedAt[steamId] = DateTime.now();
      return storeSecure;
    });
    _queue = answer.then((_) {});
    return answer;
  }
}
