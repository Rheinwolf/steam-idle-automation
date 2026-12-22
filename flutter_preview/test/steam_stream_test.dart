import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/steam_stream.dart';

/// Steam's list of changes over a pretend line (v4.2.8): messages, packed answers, errors.
List<int> _u32(int n) => [for (var i = 0; i < 4; i++) (n >> (8 * i)) & 0xFF];

Uint8List _message(int kind, [List<int> body = const [], List<int> head = const []]) =>
    Uint8List.fromList([..._u32(kind | kStreamProtoBit), ..._u32(head.length), ...head, ...body]);

Uint8List _packed(List<Uint8List> messages, {bool zipped = true}) {
  final raw = [
    for (final m in messages) ...[..._u32(m.length), ...m]
  ];
  return _message(eMulti, zipped ? [...pbNumber(1, raw.length), ...pbBlock(2, gzip.encode(raw))] : pbBlock(2, raw));
}

int _at(Uint8List m, int pos) => ByteData.sublistView(m).getUint32(pos, Endian.little);
int _kind(Uint8List m) => _at(m, 0) & ~kStreamProtoBit;
Map<int, List<Object>> _head(Uint8List m) => pbRead(Uint8List.sublistView(m, 8, 8 + _at(m, 4)));
Map<int, List<Object>> _body(Uint8List m) => pbRead(Uint8List.sublistView(m, 8 + _at(m, 4)));

/// Answers every question of the kind it has answers for.
class _Line implements StreamLine {
  _Line(Map<int, List<Uint8List>> answers)
      : answers = {
          eLogon: [_message(eLogonAnswer, pbNumber(1, 1), [...pbFixed64(1, 77), ...pbNumber(2, 5)])],
          ...answers,
        };
  final Map<int, List<Uint8List>> answers;
  final List<Uint8List> sent = [], inbox = [];
  bool closed = false;

  @override
  void send(Uint8List message) {
    sent.add(message);
    inbox.addAll(answers.remove(_kind(message)) ?? const []);
  }

  @override
  Future<Uint8List> receive(Duration timeout) async =>
      inbox.isEmpty ? throw TimeoutException('timed out') : inbox.removeAt(0);

  @override
  Future<void> close() async => closed = true;
}

Future<(SteamStream, _Line)> _open([Map<int, List<Uint8List>> answers = const {}]) async {
  final line = _Line(answers);
  return (
    await SteamStream.open(connect: (_, _, _) async => line, servers: () async => [('a.steamserver.net', 443)]),
    line
  );
}

final _refused = throwsA(isA<StreamError>());

void main() {
  test('numbers and blocks', () {
    for (final value in [0, 1, 127, 128, 300, 1 << 62]) {
      expect(pbRead(Uint8List.fromList(pbNumber(3, value))), {3: [value]});
    }
    expect(pbRead(Uint8List.fromList([...pbBlock(2, [97, 98]), ...pbFixed64(1, 9)])), {
      2: [
        [97, 98]
      ],
      1: [9]
    });
  });

  test('broken messages and packages are refused', () {
    for (final data in [
      [8],
      [0x12, 5, 97, 98],
      [0x0b],
      [8, for (var i = 0; i < 12; i++) 0xff],
    ]) {
      expect(() => pbRead(Uint8List.fromList(data)), _refused);
    }
    for (final data in [
      <int>[],
      [0, 0, 0, 0, 0],
      [0, 0, 0, 0, 0, 97, 0, 2, 98, 0, 1],
      [0, 0, 0, 0, 0, 97, 0, 0x63, 98, 0],
      [0, 0, 0, 0, for (var i = 0; i < 40; i++) ...[0, 97, 0]],
    ]) {
      expect(() => readPackage(Uint8List.fromList(data)), _refused);
    }
  });

  test('signs in without an account', () async {
    final (_, line) = await _open();
    expect(line.sent.map(_kind), [eHello, eLogon]);
    expect(_body(line.sent[1]).keys.toSet(), {1, 6, 7}); // protocol, language, system: no name, no password
    expect(_head(line.sent[1])[1], [kStreamAnonymous]);
  });

  test('changes from a packed answer', () async {
    final answer = [
      ...pbNumber(1, 900), ...pbBlock(4, pbNumber(1, 12)), ...pbBlock(4, pbNumber(1, 11)), //
      ...pbBlock(5, pbNumber(1, 7)),
    ];
    final (s, line) = await _open({
      eChanges: [
        _packed([_message(1234), _message(eChangesAnswer, answer)])
      ]
    });
    final got = await s.changes(800);
    expect((got.number, got.packagesLost, got.appsLost), (900, false, false));
    expect(got.packages, [11, 12]);
    expect(got.apps, [7]);
    expect(_body(line.sent.last)[1], [800]);
  });

  test('too long ago', () async {
    for (final (tag, lost) in [(3, (true, true)), (6, (false, true)), (7, (true, false))]) {
      final (s, _) = await _open({
        eChanges: [
          _message(eChangesAnswer, [...pbNumber(1, 9), ...pbNumber(tag, 1)])
        ]
      });
      final got = await s.changes(1);
      expect((got.packagesLost, got.appsLost), lost);
    }
  });

  test('packages in two parts with an odd one', () async {
    final good = [
      0, 0, 0, 0, 0, ...utf8.encode('10'), 0, 2, ...utf8.encode('packageid'), 0, 10, 0, 0, 0, 8, 8, //
    ];
    final first = [
      ...pbBlock(3, [...pbNumber(1, 10), ...pbBlock(5, good)]),
      ...pbBlock(3, [...pbNumber(1, 11), ...pbBlock(5, [0, 0, 0, 0, 1])]),
      ...pbNumber(6, 1),
    ];
    final (s, _) = await _open({
      eProducts: [
        _packed([_message(eProductsAnswer, first)], zipped: false),
        _message(eProductsAnswer, pbNumber(4, 12)),
      ]
    });
    final (found, exist) = (await s.packages([10, 11, 12], () => true).toList()).single;
    expect(found, [
      {'packageid': 10}
    ]);
    expect(exist, 2);
  });

  test('questions stop when asked to', () async {
    final (s, line) = await _open();
    expect(await s.packages(Iterable.generate(600, (i) => i + 1), () => false).toList(), isEmpty);
    expect(line.sent, hasLength(2));
  });

  test('errors become one kind', () async {
    final (s, line) = await _open();
    await expectLater(s.changes(1), _refused); // no answer
    line.inbox.add(_message(eLoggedOff));
    await expectLater(s.changes(1), throwsA(predicate((e) => '$e'.contains('signed out'))));
    line.inbox.add(_message(eMulti, [...pbNumber(1, 5), ...pbBlock(2, utf8.encode('no gzip'))]));
    await expectLater(s.changes(1), _refused);
  });

  test('takes the next server when one refuses', () async {
    final lines = [
      _Line({
        eLogon: [_message(eLogonAnswer, pbNumber(1, 20))]
      }),
      _Line({}),
    ];
    var used = 0;
    await SteamStream.open(
        connect: (_, _, _) async => lines[used++],
        servers: () async => [('a.steamserver.net', 443), ('b.steamserver.net', 443)]);
    expect((used, lines[0].closed, lines[1].closed), (2, true, false));
  });

  test('only Steam servers, port 443 first', () async {
    Future<List<(String, int)>> ask(Object? rows) =>
        findStreamServers(fetch: (_) async => jsonEncode({'response': {'serverlist': rows}}));
    Map row(String end, num load, [String type = 'websockets']) => {'endpoint': end, 'type': type, 'wtd_load': load};
    expect(
        await ask([
          row('a.steamserver.net:27018', 1),
          row('evil.example.com:443', 0),
          row('evil.example.com:1@x.net:443', 0),
          row('c.steamserver.net:443', 9),
          row('b.steamserver.net:443', 3),
          row('d.steamserver.net:443', 0, 'netfilter'),
        ]),
        [('b.steamserver.net', 443), ('c.steamserver.net', 443), ('a.steamserver.net', 27018)]);
    for (final odd in [
      [],
      [5],
      null
    ]) {
      await expectLater(ask(odd), _refused);
    }
  });
}
