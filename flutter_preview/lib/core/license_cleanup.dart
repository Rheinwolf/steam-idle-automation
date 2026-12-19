import 'dart:convert';
import 'dart:io';

import 'config_store.dart';

/// Clean up free licenses (#14 of the comparison checklist).
///
/// Same rules as the Python app's `license_cleanup.py`: read
/// https://store.steampowered.com/account/licenses/ (every free license there has a
/// `javascript:RemoveFreeLicense( <packageid>, '<name>' )` link) and remove the ones the
/// person picks via POST `/account/removelicense` (`sessionid` + `packageid`), one at a
/// time with a pause. Removed packages stay in `claimed_free.json`, so neither the Free
/// Packages run nor the watcher claims them again.
class FreeLicense {
  FreeLicense({required this.packageId, required this.name, this.acquired = '', this.claimedByApp = false});

  final int packageId;
  final String name;
  final String acquired;
  bool claimedByApp;
}

enum RemoveResult { removed, failed, authError }

class LicenseCleanup {
  LicenseCleanup._();

  static const String licensesUrl = 'https://store.steampowered.com/account/licenses/';
  static const String removeUrl = 'https://store.steampowered.com/account/removelicense';
  static const Duration removeDelay = Duration(seconds: 2);

  static final RegExp _rowRe = RegExp(r'<tr\b[^>]*>([\s\S]*?)</tr>', caseSensitive: false);
  static final RegExp _removeRe = RegExp(r'''RemoveFreeLicense\(\s*(\d+)\s*,\s*(['"])([\s\S]*?)\2\s*\)''');
  static final RegExp _tdRe = RegExp(r'<td\b([^>]*)>([\s\S]*?)</td>', caseSensitive: false);
  static final RegExp _tagRe = RegExp(r'<[^>]+>');
  static final RegExp _removeDivRe =
      RegExp(r'<div\b[^>]*free_license_remove_link[\s\S]*?</div>', caseSensitive: false);
  static final RegExp _sessionRe = RegExp(r'g_sessionID\s*=\s*"([0-9a-fA-F]+)"');

  static String _unescape(String s) => s
      .replaceAll('&amp;', '&')
      .replaceAll('&quot;', '"')
      .replaceAll('&#39;', "'")
      .replaceAll('&apos;', "'")
      .replaceAll('&lt;', '<')
      .replaceAll('&gt;', '>')
      .replaceAll('&nbsp;', ' ');

  static String _text(String fragment) =>
      _unescape(fragment.replaceAll(_tagRe, ' ')).split(RegExp(r'\s+')).where((w) => w.isNotEmpty).join(' ');

  /// All licenses on the page that Steam lets you remove (free ones).
  static List<FreeLicense> parsePage(String page) {
    final out = <FreeLicense>[];
    final seen = <int>{};
    for (final row in _rowRe.allMatches(page)) {
      final body = row.group(1) ?? '';
      final m = _removeRe.firstMatch(body);
      if (m == null) continue;
      final id = int.parse(m.group(1)!);
      if (!seen.add(id)) continue;
      final cells = _tdRe.allMatches(body).toList();
      final date = cells.isNotEmpty ? _text(cells.first.group(2) ?? '') : '';
      var name = '';
      for (final c in cells.skip(1)) {
        final inner = c.group(2) ?? '';
        if (inner.contains('RemoveFreeLicense')) {
          name = _text(inner.replaceAll(_removeDivRe, ' '));
          break;
        }
      }
      if (name.isEmpty) name = _unescape(m.group(3)!.replaceAll(r"\'", "'")).trim();
      out.add(FreeLicense(packageId: id, name: name.isEmpty ? 'Package $id' : name, acquired: date));
    }
    return out;
  }

  static List<FreeLicense> markClaimed(List<FreeLicense> list, Set<int> claimedSubIds) {
    for (final l in list) {
      l.claimedByApp = claimedSubIds.contains(l.packageId);
    }
    return list;
  }

  static List<FreeLicense> filter(List<FreeLicense> list, {String text = '', bool onlyClaimed = false}) {
    final needle = text.trim().toLowerCase();
    return list
        .where((l) =>
            (!onlyClaimed || l.claimedByApp) &&
            (needle.isEmpty || l.name.toLowerCase().contains(needle) || needle == '${l.packageId}'))
        .toList();
  }

  static (RemoveResult, String) interpretRemove(int status, String body) {
    if (status == 401 || status == 403) return (RemoveResult.authError, 'HTTP $status');
    if (status != 200) return (RemoveResult.failed, 'HTTP $status');
    Object? data;
    try {
      data = jsonDecode(body);
    } catch (_) {
      return body.toLowerCase().contains('login')
          ? (RemoveResult.authError, 'not logged in')
          : (RemoveResult.failed, 'unexpected answer');
    }
    if (data is Map && (data['success'] == true || data['success'] == 1)) return (RemoveResult.removed, '');
    return (RemoveResult.failed, 'Steam answered success=${data is Map ? data['success'] : null}');
  }

  static String _cookies(AppConfig cfg) =>
      'sessionid=${cfg.freeSessionId}; steamLoginSecure=${cfg.freeSteamLoginSecure}';

  /// Reads the licenses page; `null` when Steam does not see a login.
  static Future<List<FreeLicense>?> fetch(AppConfig cfg,
      {Future<(int, String, String)> Function(Uri uri, String cookies)? get}) async {
    final uri = Uri.parse('$licensesUrl?l=english');
    final (status, body, finalUrl) = await (get ?? _get)(uri, _cookies(cfg));
    if (status != 200 || finalUrl.contains('/login') || !_sessionRe.hasMatch(body)) return null;
    return parsePage(body);
  }

  static Future<(RemoveResult, String)> remove(AppConfig cfg, int packageId,
      {Future<(int, String)> Function(Uri uri, String cookies, String body)? post}) async {
    if (!cfg.hasFreeSession) return (RemoveResult.authError, 'sessionid / steamLoginSecure missing');
    final body = 'sessionid=${Uri.encodeQueryComponent(cfg.freeSessionId)}&packageid=$packageId';
    try {
      final (status, text) = await (post ?? _post)(Uri.parse(removeUrl), _cookies(cfg), body);
      return interpretRemove(status, text);
    } catch (e) {
      return (RemoveResult.failed, '$e');
    }
  }

  static Future<(int, String, String)> _get(Uri uri, String cookies) async {
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
    try {
      final req = await client.getUrl(uri);
      req.headers.set(HttpHeaders.cookieHeader, cookies);
      req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0');
      final resp = await req.close().timeout(const Duration(seconds: 30));
      final text = await resp.transform(const Utf8Decoder(allowMalformed: true)).join();
      final last = resp.redirects.isNotEmpty ? resp.redirects.last.location.toString() : uri.toString();
      return (resp.statusCode, text, last);
    } finally {
      client.close(force: true);
    }
  }

  static Future<(int, String)> _post(Uri uri, String cookies, String body) async {
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
    try {
      final req = await client.postUrl(uri);
      req.followRedirects = false;
      req.headers.set(HttpHeaders.cookieHeader, cookies);
      req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0');
      req.headers.set(HttpHeaders.refererHeader, licensesUrl);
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
