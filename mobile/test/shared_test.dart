// What the phone app and the PC program read the same way. The cases lie in tests/fixtures/shared; the Python
// program and the iPhone app check the same ones.
import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_remote/shared/changelog.dart';
import 'package:steam_idle_remote/shared/column_filter.dart';
import 'package:steam_idle_remote/shared/pc_protocol.dart';
import 'package:steam_idle_remote/shared/relay_letter.dart';

Map<String, dynamic> _fixture(String name) =>
    jsonDecode(File('../tests/fixtures/shared/$name.json').readAsStringSync()) as Map<String, dynamic>;

Uint8List _raw(Object? hex) =>
    Uint8List.fromList([for (var i = 0; i < '$hex'.length; i += 2) int.parse('$hex'.substring(i, i + 2), radix: 16)]);

void main() {
  test('text ignores case and word order, ! hides', () {
    expect(cellMatches('portal', 'Portal 2'), isTrue);
    expect(cellMatches('life half', 'Half-Life 2'), isTrue);
    expect(cellMatches('portal 3', 'Portal 2'), isFalse);
    expect(cellMatches('portal !demo', 'Portal Demo'), isFalse);
    expect(cellMatches('!demo', 'Cool Game'), isTrue);
  });

  test('numbers, ranges and either-or', () {
    expect(cellMatches('>20', '21.5h / 26h'), isTrue);
    expect(cellMatches('>20', '19.9h / 26h'), isFalse);
    expect(cellMatches('<=45', '45 %'), isTrue);
    expect(cellMatches('=1234', '1,234'), isTrue);
    expect(cellMatches('5..10', '🏆 7/12'), isTrue);
    expect(cellMatches('10..5', '7/12'), isTrue);
    expect(cellMatches('>5', '—'), isFalse);
    expect(cellMatches('!>5', '3 h'), isTrue);
    expect(cellMatches('läuft | wartet', '⏳ Wartet'), isTrue);
    expect(cellMatches('läuft | fertig', '⏳ Wartet'), isFalse);
  });

  test('a row needs every filled-in box', () {
    final row = {'name': 'Portal 2', 'time': '3.5h / 26h'};
    expect(rowMatches({'name': 'portal', 'time': '>3'}, row), isTrue);
    expect(rowMatches({'name': 'portal', 'time': '>4'}, row), isFalse);
    expect(rowMatches({'name': '', 'time': ' '}, row), isTrue);
    expect(filtersActive({'name': ' '}), isFalse);
  });

  test('change log: versions and lines', () {
    final shared = _fixture('changelog'), files = (shared['files'] as Map).cast<String, String>();
    for (final c in (shared['build'] as List).cast<Map<String, dynamic>>()) {
      final got = ChangeLogs.build(files, c['upto'] as String,
          own: c['own'] as String, others: c['others'] as bool, tests: c['tests'] as bool);
      expect([
        for (final e in got)
          {'version': e.version, 'date': e.date, 'parts': [for (final p in e.parts) [p.$1, p.$2]]}
      ], c['entries']);
    }
    final lines = shared['lines'] as Map<String, dynamic>;
    expect([
      for (final (kind, spans) in ChangeLogs.lines(lines['text'] as String))
        [kind, [for (final s in spans) [s.$1, s.$2]]]
    ], lines['out']);
  });

  test('version numbers', () {
    expect(Versions.isNewer('v4.7.1', '4.7.0'), isTrue);
    expect(Versions.isNewer('4.7', '4.7.0'), isFalse);
    expect(Versions.isNewer('4.6.9', '4.7.0'), isFalse);
    expect(Versions.isNewer('no number', '0.0.1'), isFalse);
  });

  test('one-time codes and the ID of the PC', () {
    final data = _fixture('otp_vectors'), rfc = data['rfc6238_sha256'] as Map<String, dynamic>;
    for (final v in data['codes'] as List) {
      expect(PairSecret.otpCode(data['secret'] as String, atSeconds: v['time'] as int), v['code']);
    }
    for (final v in rfc['codes'] as List) {
      expect(PairSecret.otpCode(rfc['key'] as String, atSeconds: v['time'] as int), v['code']);
    }
    expect(PairSecret.pcId(data['secret'] as String), data['pc_id']);
    expect(PairSecret.certProof('secret', 'AB' * 32), PairSecret.certProof('secret', 'ab' * 32));
    expect(normalizeCode(' abcd-efgh '), 'ABCDEFGH');
  });

  test('the same letters as in the Python program and the phone apps', () {
    final v = jsonDecode(File('../tests/fixtures/shared/relay_vectors.json').readAsStringSync()) as Map<String, dynamic>;
    final keys = RelayKeys.of(v['key'] as String, v['pair_secret'] as String);
    expect(keys.up, _raw(v['up']));
    expect(keys.down, _raw(v['down']));
    expect(relayPhoneAccess(v['access_pc'] as String), v['access']);
    final ask = _raw(v['ask_letter']), answer = _raw(v['answer_letter']);
    expect(openLetter(keys.up, ask, relayAsk), v['ask']);
    expect(openLetter(keys.down, answer, relayReplyTo(ask)), v['answer']);
    // the other way round: our letter opens again, a changed one does not
    final ours = sealLetter(keys.up, v['ask'] as Map<String, dynamic>, relayAsk, _raw(v['ask_nonce']));
    expect(openLetter(keys.up, ours, relayAsk), v['ask']);
    expect(ours.sublist(0, 13), ask.sublist(0, 13));
    for (final (key, letter, bound) in [
      (keys.down, ask, relayAsk),
      (keys.up, Uint8List.fromList([...ask]..[20] ^= 1), relayAsk),
      (keys.down, answer, relayReplyTo(answer)),
      (keys.up, ask.sublist(0, 20), relayAsk),
    ]) {
      expect(() => openLetter(key, letter, bound), throwsA(isA<LetterError>()));
    }
  });
}
