// v3.4.2: the action body limit is enforced before buffering (like the Python server).
import 'dart:async';
import 'dart:convert';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/remote_server.dart';

void main() {
  test('small body is read', () async {
    final body = Stream<List<int>>.fromIterable([utf8.encode('{"action":"pause"}')]);
    expect(await RemoteServer.readLimitedBody(body, RemoteServer.maxActionBody), '{"action":"pause"}');
  });

  test('oversized body is refused without reading everything', () async {
    var chunksRead = 0;
    final ctrl = StreamController<List<int>>();
    final future = RemoteServer.readLimitedBody(ctrl.stream.map((c) {
      chunksRead++;
      return c;
    }), RemoteServer.maxActionBody);
    for (var i = 0; i < 100; i++) {
      ctrl.add(List<int>.filled(1024, 65));
    }
    unawaited(ctrl.close());
    expect(await future, isNull);
    expect(chunksRead, lessThan(10));
  });

  test('declared length above the limit is refused at once', () async {
    expect(
      await RemoteServer.readLimitedBody(const Stream<List<int>>.empty(), 4096, declaredLength: 1 << 20),
      isNull,
    );
  });
}
