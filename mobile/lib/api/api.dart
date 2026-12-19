import 'dart:async';
import 'dart:convert';
import 'dart:io';

import 'package:steam_idle_preview/core/remote_server.dart' show kRemoteApiVersion;

import 'models.dart';
import 'pairing.dart';

/// Why a call failed, so the screen can say it in the user's words.
sealed class ApiError implements Exception {
  const ApiError();
}

class OfflineError extends ApiError {
  const OfflineError([this.cause]);
  final Object? cause;
}

class AuthError extends ApiError {
  const AuthError();
}

class LockedError extends ApiError {
  const LockedError();
}

class TooNewError extends ApiError {
  const TooNewError(this.api);
  final int api;
}

class ServerError extends ApiError {
  const ServerError(this.code, this.text);
  final int code;
  final String text;
}

/// Client for the remote API v1 of one PC (docs/REMOTE_API.md).
class Api {
  Api(this.baseUrl, this.token);
  Api.forPc(Pc pc) : this(pc.baseUrl, pc.token);
  Api.forTarget(PairTarget t) : this(Pc(id: '', host: t.host, port: t.port, token: t.token).baseUrl, t.token);

  final String baseUrl, token;

  /// The newest API version this app understands – the same constant the PC programs use.
  static const supportedApi = kRemoteApiVersion;

  Future<Ping> ping() async {
    final p = Ping.fromJson(await _call('GET', 'ping', auth: false));
    if (p.api > supportedApi) throw TooNewError(p.api);
    return p;
  }

  Future<Status> status() async => Status.fromJson(await _call('GET', 'status'));

  Future<GamePage> games(GameList list, String filter, String query, int offset, {int limit = 50}) async =>
      GamePage.fromJson(await _call('GET',
          'games?list=${list.api}&filter=${Uri.encodeQueryComponent(filter)}&q=${Uri.encodeQueryComponent(query)}&offset=$offset&limit=$limit'));

  Future<List<String>> log([int n = 150]) async {
    final j = await _call('GET', 'log?n=$n');
    return (j['lines'] is List ? j['lines'] as List : const []).map((e) => '$e').toList();
  }

  Future<EventPage> events(int since) async => EventPage.fromJson(await _call('GET', 'events?since=${since < 0 ? 0 : since}'));

  /// Runs a command. Returns the PC's (translated) message; a refusal throws [ServerError].
  Future<String> action(String action, [Map<String, Object> extra = const {}]) async {
    final j = await _call('POST', 'action', body: {'action': action, ...extra});
    return '${j['message'] ?? ''}';
  }

  Future<Map<String, dynamic>> _call(String method, String path, {Map<String, Object>? body, bool auth = true}) async {
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 6);
    try {
      final req = await client.openUrl(method, Uri.parse('$baseUrl/api/v1/$path'));
      req.headers.set(HttpHeaders.acceptHeader, 'application/json');
      if (auth) req.headers.set(HttpHeaders.authorizationHeader, 'Bearer $token');
      if (body != null) {
        // The PC reads exactly Content-Length bytes (no chunked transfer), so set it.
        final bytes = utf8.encode(jsonEncode(body));
        req.headers.contentType = ContentType.json;
        req.contentLength = bytes.length;
        req.add(bytes);
      }
      final res = await req.close().timeout(const Duration(seconds: 12));
      final text = await res.transform(utf8.decoder).join().timeout(const Duration(seconds: 12));
      Map<String, dynamic> json;
      try {
        final d = jsonDecode(text);
        json = d is Map ? d.cast<String, dynamic>() : <String, dynamic>{};
      } catch (_) {
        json = <String, dynamic>{};
      }
      final code = res.statusCode;
      if (code == 401) throw const AuthError();
      if (code == 429) throw const LockedError();
      final err = '${json['error'] ?? ''}';
      if (code >= 400) throw ServerError(code, err.isEmpty ? 'HTTP $code' : err);
      if (json['ok'] == false) throw ServerError(code, err);
      return json;
    } on ApiError {
      rethrow;
    } on Object catch (e) {
      // SocketException, TimeoutException, HandshakeException, …
      throw OfflineError(e);
    } finally {
      client.close(force: true);
    }
  }
}
