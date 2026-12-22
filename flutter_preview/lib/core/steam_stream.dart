import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;
import 'dart:typed_data';

/// Steam's own list of changes, read without an account (v4.2.7).
///
/// Same talk as the Python app's `steam_stream.py`: an anonymous sign-in over an encrypted WebSocket,
/// "what changed since number N?" and the details of packages. No name, password or cookie is involved.
/// A message is `uint32 kind | uint32 length of the header | header | body`, both in protobuf's wire format.

const String kStreamServerSuffix = '.steamserver.net'; // nothing else is ever talked to
const int kStreamProtocol = 65580;
const int kStreamAnonymous = 0x01A0000000000000; // universe 1, account type 10 (anonymous user), number 0
const int kStreamProtoBit = 0x80000000;
const int kStreamMaxMessage = 64 * 1024 * 1024;
const int kStreamBatch = 250; // packages per question

const int eMulti = 1, eHeartbeat = 703, eLogonAnswer = 751, eLoggedOff = 757;
const int eLogon = 5514, eHello = 9805;
const int eChanges = 8901, eChangesAnswer = 8902, eProducts = 8903, eProductsAnswer = 8904;

/// Steam's servers cannot be reached or answered something unexpected.
class StreamError implements Exception {
  StreamError(this.message);
  final String message;
  @override
  String toString() => message;
}

// -- protobuf wire format -------------------------------------------------------------------------
List<int> pbVarint(int n) {
  final out = <int>[];
  do {
    final low = n & 0x7F;
    n = n >>> 7;
    out.add(n == 0 ? low : low | 0x80);
  } while (n != 0);
  return out;
}

List<int> pbNumber(int tag, int value) => [...pbVarint(tag << 3), ...pbVarint(value)];

List<int> pbBlock(int tag, List<int> value) => [...pbVarint(tag << 3 | 2), ...pbVarint(value.length), ...value];

List<int> pbFixed64(int tag, int value) =>
    [...pbVarint(tag << 3 | 1), for (var i = 0; i < 8; i++) (value >>> (8 * i)) & 0xFF];

/// `{field number: [values]}`; numbers as `int`, everything with a length as bytes.
Map<int, List<Object>> pbRead(Uint8List data) {
  final out = <int, List<Object>>{};
  var pos = 0;
  int varint() {
    var value = 0, shift = 0;
    while (true) {
      if (pos >= data.length || shift > 63) throw StreamError('broken message');
      final byte = data[pos++];
      value |= (byte & 0x7F) << shift;
      shift += 7;
      if (byte < 0x80) return value;
    }
  }

  while (pos < data.length) {
    final key = varint();
    final kind = key & 7;
    Object value;
    if (kind == 0) {
      value = varint();
    } else {
      final int size;
      if (kind == 2) {
        size = varint();
      } else if (kind == 1 || kind == 5) {
        size = kind == 1 ? 8 : 4;
      } else {
        throw StreamError('broken message');
      }
      if (size < 0 || size > data.length - pos) throw StreamError('broken message');
      final raw = Uint8List.sublistView(data, pos, pos + size);
      pos += size;
      if (kind == 2) {
        value = raw;
      } else {
        var n = 0;
        for (var i = size - 1; i >= 0; i--) {
          n = (n << 8) | raw[i];
        }
        value = n;
      }
    }
    (out[key >>> 3] ??= []).add(value);
  }
  return out;
}

int _num(Map<int, List<Object>> f, int tag, [int or = 0]) {
  final v = f[tag];
  return v != null && v.first is int ? v.first as int : or;
}

Uint8List _bytes(Map<int, List<Object>> f, int tag) {
  final v = f[tag];
  return v != null && v.first is Uint8List ? v.first as Uint8List : Uint8List(0);
}

Iterable<Map<int, List<Object>>> _rows(Map<int, List<Object>> f, int tag) =>
    (f[tag] ?? const []).whereType<Uint8List>().map(pbRead);

/// Steam's binary key/value text of one package (four bytes with its number come first).
Map<String, Object> readPackage(Uint8List data) {
  final view = ByteData.sublistView(data);
  var pos = 4;
  String text() {
    final end = pos > data.length ? -1 : data.indexOf(0, pos);
    if (end < 0) throw StreamError('broken package');
    final out = utf8.decode(Uint8List.sublistView(data, pos, end), allowMalformed: true);
    pos = end + 1;
    return out;
  }

  Map<String, Object> level(int depth) {
    final out = <String, Object>{};
    while (true) {
      if (pos >= data.length || depth > 16) throw StreamError('broken package');
      final kind = data[pos++];
      if (kind == 8 || kind == 11) return out;
      final name = text();
      final size = switch (kind) { 0 || 1 => 0, 2 || 3 || 4 || 6 => 4, 7 || 10 => 8, _ => -1 };
      if (size < 0 || pos + size > data.length) throw StreamError('broken package');
      out[name] = switch (kind) {
        0 => level(depth + 1),
        1 => text(),
        3 => view.getFloat32(pos, Endian.little),
        7 || 10 => view.getInt64(pos, Endian.little),
        _ => view.getInt32(pos, Endian.little),
      };
      pos += size;
    }
  }

  final root = level(0);
  final body = root.isEmpty ? null : root.values.first;
  return body is Map<String, Object> ? body : {};
}

// -- the line to Steam ------------------------------------------------------------------------------
/// Sends and receives whole messages; the tests use a pretend one.
abstract class StreamLine {
  void send(Uint8List message);
  Future<Uint8List> receive(Duration timeout);
  Future<void> close();
}

class WebSocketStreamLine implements StreamLine {
  WebSocketStreamLine._(this._ws) : _in = StreamIterator<dynamic>(_ws);

  final WebSocket _ws;
  final StreamIterator<dynamic> _in;

  static Future<StreamLine> connect(String host, int port, Duration timeout) async {
    final client = HttpClient()..connectionTimeout = timeout;
    try {
      return WebSocketStreamLine._(await WebSocket.connect('wss://$host:$port/cmsocket/',
              customClient: client, compression: CompressionOptions.compressionOff)
          .timeout(timeout));
    } finally {
      client.close();
    }
  }

  @override
  void send(Uint8List message) => _ws.add(message);

  @override
  Future<Uint8List> receive(Duration timeout) async {
    if (!await _in.moveNext().timeout(timeout)) throw StreamError('connection closed');
    final data = _in.current;
    if (data is! List<int> || data.length > kStreamMaxMessage) throw StreamError('broken message');
    return data is Uint8List ? data : Uint8List.fromList(data);
  }

  @override
  Future<void> close() async {
    unawaited(_ws.close().catchError((Object _) {}));
  }
}

/// Servers near you, least busy first. Port 443 comes first: firewalls let it through.
Future<List<(String, int)>> findStreamServers({Future<String> Function(Uri uri)? fetch, int limit = 12}) async {
  final uri = Uri.https('api.steampowered.com', '/ISteamDirectory/GetCMListForConnect/v1/',
      {'cellid': '0', 'cmtype': 'websockets', 'format': 'json'});
  final found = <(int, double, String, int)>[];
  try {
    final raw = jsonDecode(await (fetch ?? _httpGet)(uri));
    for (final row in ((raw as Map)['response'] as Map)['serverlist'] as List) {
      final end = Uri.tryParse('wss://${(row as Map)['endpoint']}');
      if (end == null || row['type'] != 'websockets' || !end.host.endsWith(kStreamServerSuffix) || !end.hasPort) {
        continue;
      }
      final port = end.port;
      final load = row['wtd_load'];
      found.add((port == 443 ? 0 : 1, load is num ? load.toDouble() : 0, end.host, port));
    }
  } on StreamError {
    rethrow;
  } catch (e) {
    throw StreamError("Steam's server list: $e");
  }
  if (found.isEmpty) throw StreamError("Steam's server list is empty");
  found.sort((a, b) {
    for (final c in [a.$1.compareTo(b.$1), a.$2.compareTo(b.$2), a.$3.compareTo(b.$3)]) {
      if (c != 0) return c;
    }
    return a.$4.compareTo(b.$4);
  });
  return [for (final s in found.take(limit)) (s.$3, s.$4)];
}

Future<String> _httpGet(Uri uri) async {
  final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
  try {
    final answer = await (await client.getUrl(uri)).close().timeout(const Duration(seconds: 15));
    if (answer.statusCode != 200) throw StreamError('HTTP ${answer.statusCode}');
    return await answer.transform(const Utf8Decoder(allowMalformed: true)).join().timeout(const Duration(seconds: 15));
  } finally {
    client.close(force: true);
  }
}

/// What happened since a number. `lost`: too long ago, Steam no longer knows.
class StreamChanges {
  const StreamChanges(this.number, this.packages, this.apps, {this.packagesLost = false, this.appsLost = false});
  final int number;
  final List<int> packages;
  final List<int> apps;
  final bool packagesLost;
  final bool appsLost;
}

/// The two questions [readNews] asks; the tests answer them from a file.
abstract class ChangeSource {
  Future<StreamChanges> changes(int since);

  /// Per question: the packages Steam tells everybody about, and how many of the ids exist at all.
  Stream<(List<Map<String, Object>>, int)> packages(Iterable<int> ids, bool Function() keepOn);
  Future<void> close();
}

/// One anonymous visit. Every method may throw a [StreamError].
class SteamStream implements ChangeSource {
  SteamStream(this.line, {this.timeout = const Duration(seconds: 25)});

  final StreamLine line;
  final Duration timeout;
  int _steamId = kStreamAnonymous, _session = 0, _job = 0;
  final List<(int, Uint8List)> _waiting = [];
  final Stopwatch _beat = Stopwatch()..start();

  static Future<SteamStream> open({
    Future<StreamLine> Function(String host, int port, Duration timeout) connect = WebSocketStreamLine.connect,
    Future<List<(String, int)>> Function() servers = findStreamServers,
    Duration timeout = const Duration(seconds: 25),
    int tries = 3,
  }) async {
    final near = (await servers()).take(6).toList()..shuffle(math.Random());
    Object? last;
    for (final (host, port) in near.take(tries)) {
      StreamLine? line;
      try {
        line = await connect(host, port, const Duration(seconds: 12));
        final stream = SteamStream(line, timeout: timeout);
        await stream.signIn();
        return stream;
      } on Exception catch (e) {
        last = e;
        await line?.close();
      }
    }
    throw _streamError(last ?? 'no server');
  }

  static StreamError _streamError(Object e) =>
      e is StreamError ? e : StreamError(e is TimeoutException ? 'no answer' : '$e');

  @override
  Future<void> close() => line.close();

  // -- messages -------------------------------------------------------------------------------------
  void _send(int kind, [List<int> body = const [], int job = 0]) {
    final head = [...pbFixed64(1, _steamId), ...pbNumber(2, _session), if (job != 0) ...pbFixed64(10, job)];
    final start = ByteData(8)
      ..setUint32(0, kind | kStreamProtoBit, Endian.little)
      ..setUint32(4, head.length, Endian.little);
    line.send(Uint8List.fromList([...start.buffer.asUint8List(), ...head, ...body]));
  }

  void _unpack(Uint8List message, [int depth = 0]) {
    if (message.length < 8) return;
    final view = ByteData.sublistView(message);
    final raw = view.getUint32(0, Endian.little), size = view.getUint32(4, Endian.little);
    if (raw & kStreamProtoBit == 0 || 8 + size > message.length) return; // old-style: nothing we asked for
    final kind = raw & ~kStreamProtoBit;
    final body = Uint8List.sublistView(message, 8 + size);
    if (kind != eMulti) {
      if (kind == eLogonAnswer) {
        final head = pbRead(Uint8List.sublistView(message, 8, 8 + size));
        _steamId = _num(head, 1, kStreamAnonymous);
        _session = _num(head, 2);
      }
      _waiting.add((kind, body));
      return;
    }
    if (depth > 3) throw StreamError('broken message');
    final fields = pbRead(body);
    var inner = _bytes(fields, 2);
    if (_num(fields, 1) != 0) inner = _gunzip(inner);
    final list = ByteData.sublistView(inner);
    var pos = 0;
    while (pos + 4 <= inner.length) {
      final len = list.getUint32(pos, Endian.little);
      if (pos + 4 + len > inner.length) return;
      _unpack(Uint8List.sublistView(inner, pos + 4, pos + 4 + len), depth + 1);
      pos += 4 + len;
    }
  }

  static Uint8List _gunzip(Uint8List data) {
    final sink = _LimitedSink();
    try {
      gzip.decoder.startChunkedConversion(sink)
        ..add(data)
        ..close();
    } on StreamError {
      rethrow;
    } catch (_) {
      throw StreamError('broken message');
    }
    return sink.out.takeBytes();
  }

  Future<Map<int, List<Object>>> _wait(int wanted) async {
    final since = Stopwatch()..start();
    while (true) {
      while (_waiting.isNotEmpty) {
        final (kind, body) = _waiting.removeAt(0);
        if (kind == wanted) return pbRead(body);
        if (kind == eLoggedOff) throw StreamError('signed out by Steam');
      }
      final left = timeout - since.elapsed;
      if (left <= Duration.zero) throw StreamError('no answer');
      try {
        _unpack(await line.receive(left));
      } on Exception catch (e) {
        throw _streamError(e);
      }
    }
  }

  Future<Map<int, List<Object>>> _ask(int kind, List<int> body, int answer) {
    if (_beat.elapsed >= const Duration(seconds: 8)) {
      _send(eHeartbeat); // Steam wants a sign of life every nine seconds
      _beat.reset();
    }
    _send(kind, body, ++_job);
    return _wait(answer);
  }

  // -- questions ------------------------------------------------------------------------------------
  Future<void> signIn() async {
    _send(eHello, pbNumber(1, kStreamProtocol));
    _send(eLogon, [...pbNumber(1, kStreamProtocol), ...pbBlock(6, utf8.encode('english')), ...pbNumber(7, 16)]);
    final result = _num(await _wait(eLogonAnswer), 1, 2);
    if (result != 1) throw StreamError('Steam refuses the anonymous sign-in (code $result)');
  }

  @override
  Future<StreamChanges> changes(int since) async {
    final a = await _ask(
        eChanges, [...pbNumber(1, math.max(1, since)), ...pbNumber(2, 1), ...pbNumber(3, 1)], eChangesAnswer);
    List<int> ids(int tag) => ({for (final row in _rows(a, tag)) _num(row, 1)}..remove(0)).toList()..sort();
    final everything = _num(a, 3) != 0;
    return StreamChanges(_num(a, 1), ids(4), ids(5),
        packagesLost: everything || _num(a, 7) != 0, appsLost: everything || _num(a, 6) != 0);
  }

  @override
  Stream<(List<Map<String, Object>>, int)> packages(Iterable<int> ids, bool Function() keepOn) async* {
    final todo = ids.toList();
    for (var start = 0; start < todo.length; start += kStreamBatch) {
      if (!keepOn()) return;
      final part = todo.sublist(start, math.min(start + kStreamBatch, todo.length));
      var a = await _ask(
          eProducts, [for (final i in part) ...pbBlock(1, pbNumber(1, i)), ...pbNumber(3, 0)], eProductsAnswer);
      final found = <Map<String, Object>>[];
      var unknown = 0;
      while (true) {
        unknown += a[4]?.length ?? 0;
        for (final row in _rows(a, 3)) {
          final raw = _bytes(row, 5);
          if (raw.isEmpty) continue;
          try {
            found.add(readPackage(raw));
          } on StreamError {
            continue; // one odd package must not hide the others
          }
        }
        if (_num(a, 6) == 0) break;
        a = await _wait(eProductsAnswer);
      }
      yield (found, part.length - unknown);
    }
  }
}

class _LimitedSink extends ByteConversionSink {
  final BytesBuilder out = BytesBuilder(copy: false);

  @override
  void add(List<int> chunk) {
    if (out.length + chunk.length > kStreamMaxMessage) throw StreamError('message too long');
    out.add(chunk);
  }

  @override
  void close() {}
}
