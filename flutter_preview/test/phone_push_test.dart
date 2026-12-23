import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/l10n_en.dart';
import 'package:steam_idle_preview/core/phone_push.dart';
import 'package:steam_idle_preview/core/phone_push_texts.dart';
import 'package:steam_idle_preview/core/secret_box.dart';
import 'package:steam_idle_preview/models.dart';
import 'package:steam_idle_preview/phone_push_card.dart';
import 'package:steam_idle_preview/theme.dart';

/// Push messages to the phone (v4.3.1). Same cases as `tests/test_phone_push.py`.
String _en(String key, [Map<String, Object?> args = const {}]) {
  var s = enTexts[kPpDe[key]] ?? key;
  args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
  return s;
}

class _Rig {
  _Rig([Map<String, dynamic> options = const {}]) {
    push = make();
    push.setOptions({'push_enabled': true, 'push_topic': 'sia-test', 'push_collect_minutes': 0, ...options});
  }

  DateTime now = DateTime(2026, 12, 23, 12);
  final Directory dir = Directory.systemTemp.createTempSync('sia_push');
  final List<(String, String, Map, Map<String, String>)> calls = [];
  final List<Object> fail = [];
  final List<String> log = [];
  final Map<String, dynamic> saved = {};
  Map<String, dynamic> status = {
    'playtime': {'running': false, 'open': 3},
    'active': [],
  };
  late PhonePush push;

  PhonePush make() => PhonePush(
        status: () => jsonDecode(jsonEncode(status)) as Map<String, dynamic>,
        save: saved.addAll,
        log: log.add,
        folder: () => dir.path,
        t: _en,
        clock: () => now,
        opener: (method, url, headers, body, _) async {
          if (fail.isNotEmpty) {
            final f = fail.removeAt(0);
            if (f is int) return (f, '');
            throw f;
          }
          calls.add((method, '$url', body == null ? {} : jsonDecode(body) as Map, headers));
          return (200, '{"id":"abc"}');
        },
      );

  Future<void> step([Duration by = const Duration(seconds: 11)]) async {
    now = now.add(by);
    push.tick();
    await push.settled;
  }

  void running(bool on, {int open = 3}) => status['playtime'] = {'running': on, 'open': open};
  void active(List<String> names) =>
      status['active'] = [for (final n in names) {'mode': 'playtime', 'appid': n, 'name': n, 'progress': 1}];

  List<String> get texts => [for (final (m, _, b, _) in calls) if (m == 'POST' && b['delay'] == null) b['message'] as String];
  List<Map> get alarms => [for (final (_, _, b, _) in calls) if (b['delay'] != null) b];
  List<String> get deleted => [for (final (m, u, _, _) in calls) if (m == 'DELETE') u];
}

void main() {
  final rigs = <_Rig>[];
  _Rig rig([Map<String, dynamic> options = const {}]) {
    final r = _Rig(options);
    rigs.add(r);
    return r;
  }

  tearDown(() {
    for (final r in rigs) {
      r.dir.deleteSync(recursive: true);
    }
    rigs.clear();
  });

  group('options', () {
    test('nonsense becomes the default', () {
      final o = pushOptions({
        'push_enabled': 'yes', 'push_offline_minutes': 1, 'push_priority': 99, 'push_tell': 'all', //
        'push_server': 'ftp://x', 'push_topic': 'a b', 'push_token': 'ä',
      });
      expect([o['push_enabled'], o['push_offline_minutes'], o['push_priority']], [false, 20, 5]);
      expect(o['push_tell'], kPushDefaultTell);
      expect([o['push_server'], o['push_topic'], o['push_token']], [kPushServer, '', '']);
    });

    test('the same defaults, limits and kinds as in Python', () {
      final source = File('../src/steam_idle/phone_push.py').readAsStringSync();
      for (final e in kPushSwitches.entries) {
        expect(source, contains('"${e.key}": ${e.value ? 'True' : 'False'}'));
      }
      for (final e in kPushLimits.entries) {
        expect(source, contains('"${e.key}": (${e.value.$1}, ${e.value.$2}, ${e.value.$3})'));
      }
      expect(source, contains('TELL = (${kPushTell.map((k) => '"$k"').join(', ')})'));
      expect(kPushDefaultTell, kPushTell.sublist(0, kPushTell.length - 1));
    });

    test('server names', () {
      expect(cleanPushServer('ntfy.example.org/'), 'https://ntfy.example.org');
      expect(cleanPushServer('http://10.0.0.5:8080/push'), 'http://10.0.0.5:8080/push');
      for (final bad in ['', 'https://', 'https://u:p@x.org', 'https://x.org?a=1', 'https://x.org:99999', 'https://x y']) {
        expect(cleanPushServer(bad), '', reason: bad);
      }
    });

    test('channels are random, valid and secret', () {
      final topics = {for (var i = 0; i < 200; i++) newPushTopic()};
      expect(topics.length, 200);
      expect(topics.every(RegExp(r'^sia(-[a-z2-9]{4}){4}$').hasMatch), isTrue);
      expect(SecretBox.keys, containsAll(['push_topic', 'push_token']));
      expect(pushSubscribeUrl('https://ntfy.sh', 'sia-a'), 'ntfy://ntfy.sh/sia-a');
      expect(pushSubscribeUrl('http://pc:81', 'sia-a'), 'ntfy://pc:81/sia-a?secure=false');
    });

    test('quiet hours over midnight', () {
      final o = pushOptions({'push_quiet': true, 'push_priority': 4});
      final night = DateTime(2026, 12, 23, 23, 30), noon = DateTime(2026, 12, 23, 12);
      expect([for (final h in [21, 22, 3, 7, 8]) pushQuietAt(o, h)], [false, true, true, true, false]);
      expect([pushPriority('game', o, night), pushPriority('game', o, noon), pushPriority('offline', o, night)], [2, 4, 2]);
      expect(pushPriority('offline', {...o, 'push_alarm_loud': true, 'push_priority': 1}, night), 4);
    });

    test('long texts are cut between letters', () {
      for (final letter in ['ä', '🎁', 'a']) {
        final text = cutPushText(letter * 4000);
        expect(utf8.encode(text).length, lessThanOrEqualTo(3510));
        expect(text, endsWith('$letter …'));
      }
    });

    test('the state file moves along with the folders', () {
      expect(File('lib/core/folder_move.dart').readAsStringSync(), contains('|phone_push|'));
    });
  });

  test('off means silence', () async {
    final r = rig({'push_enabled': false, 'push_topic': ''});
    await r.step();
    r.running(true);
    await r.step();
    expect(r.push.send('notice', 'a', 'b'), isFalse);
    expect(r.calls, isEmpty);
    expect(r.saved, isEmpty);
    expect(r.push.line(), 'off');
  });

  test('switching on makes a channel and saves only what changed', () async {
    final r = rig({'push_enabled': false, 'push_topic': ''});
    r.push.patch({'push_enabled': true});
    expect(validPushTopic(r.saved['push_topic']), isTrue);
    expect(r.saved.keys.toSet(), {'push_enabled', 'push_topic'});
  });

  test('messages of a run', () async {
    final r = rig({'push_tell': ['game', 'finished', 'started'], 'push_token': 'tk_1'});
    await r.step();
    r.running(true);
    r.active(['Portal']);
    await r.step();
    r.active([]);
    r.running(false, open: 0);
    await r.step();
    expect(r.texts, ['Playtime: started', 'Portal reached its goal', 'Playtime: finished, nothing left to do']);
    final (method, url, body, headers) = r.calls.first;
    expect([method, url, body['topic'], body['click']], ['POST', 'https://ntfy.sh/', 'sia-test', kPushClick]);
    expect(headers['Authorization'], 'Bearer tk_1');
    expect(r.push.sentToday, 3);
  });

  test('finished games are collected', () async {
    final r = rig({'push_collect_minutes': 5, 'push_tell': ['game', 'free']});
    for (final left in [['A', 'B', 'C'], ['B', 'C'], ['C'], <String>[]]) {
      r.active(left);
      r.status['free'] = {'claimed_session': 3 - left.length};
      await r.step();
    }
    expect(r.texts, isEmpty);
    await r.step(const Duration(minutes: 5));
    expect(r.texts, ['3 games reached their goal: A, B, C', 'New free packages: 3']);
  });

  test('names can stay out', () async {
    final r = rig({'push_names': false, 'push_tell': ['game'], 'push_click': false});
    r.active(['Secret Game']);
    await r.step();
    r.active([]);
    await r.step();
    expect(r.texts, ['Games that reached their goal: 1']);
    expect(r.calls.first.$3.containsKey('click'), isFalse);
  });

  test('the alarm is pushed back and taken away', () async {
    final r = rig({'push_tell': ['offline']});
    r.running(true);
    await r.step();
    expect([for (final k in ['delay', 'sequence_id', 'priority']) r.alarms.first[k]], ['30m', kPushAlarmId, 4]);
    await r.step(const Duration(minutes: 1));
    expect(r.alarms.length, 1);
    await r.step(const Duration(minutes: 15));
    expect(r.alarms.length, 2);
    r.running(false);
    await r.step();
    expect(r.deleted, ['https://ntfy.sh/sia-test/sia-offline']);
    expect(r.push.alarmAt, isNull);
  });

  test('after the alarm rang the phone hears that all is well', () async {
    final r = rig({'push_tell': ['offline']});
    r.running(true);
    await r.step();
    await r.step(const Duration(hours: 1));
    expect(r.texts, ['The PC is reachable again']);
  });

  test('closing takes the alarm away, an update leaves it', () async {
    final r = rig({'push_tell': ['offline']});
    r.running(true);
    await r.step();
    await r.push.close(update: true);
    expect(r.deleted, isEmpty);
    final old = r.push.options;
    r.push = r.make()..setOptions(old); // the next version, its runs are not back yet
    r.running(false);
    await r.step();
    expect(r.deleted, isEmpty);
    await r.push.close();
    expect(r.deleted.length, 1);
    expect((jsonDecode(File('${r.dir.path}/$kPushStateFile').readAsStringSync()) as Map)['alarm_at'], 0);
  });

  test('an old alarm goes when no run comes back', () async {
    final r = rig({'push_tell': ['offline']});
    r.running(true);
    await r.step();
    await r.push.close(update: true);
    final old = r.push.options;
    r.push = r.make()..setOptions(old);
    r.running(false);
    await r.step();
    await r.step(kPushGrace + const Duration(seconds: 1));
    expect(r.deleted.length, 1);
  });

  test('a new channel takes the alarm along, switching off takes it away', () async {
    final r = rig({'push_tell': ['offline']});
    r.running(true);
    await r.step();
    r.push.patch({'push_topic': 'sia-new'});
    await r.push.settled;
    await r.step();
    expect(r.deleted, ['https://ntfy.sh/sia-test/sia-offline']);
    expect(r.alarms.last['topic'], 'sia-new');
    r.push.action('push_off');
    await r.push.settled;
    await r.step();
    expect(r.deleted.last, 'https://ntfy.sh/sia-new/sia-offline');
    expect(r.alarms.length, 2);
  });

  test('no network is tried again', () async {
    final r = rig({'push_tell': ['notice']});
    await r.step();
    r.fail.addAll([const SocketException('refused'), 502]);
    final done = <bool>[];
    expect(r.push.send('notice', 'Sale', 'It begins', done: done.add), isTrue);
    await r.push.settled;
    expect(r.push.error, 'net');
    await r.step(const Duration(seconds: 16));
    await r.step(const Duration(seconds: 61));
    expect(r.texts, ['It begins']);
    expect(done, [true]);
    expect(r.calls.first.$3['title'], 'Steam Idle: Sale');
    expect(r.log.length, 1);
  });

  test('late, old and refused messages', () async {
    final r = rig({'push_tell': ['notice']});
    final done = <bool>[];
    r.fail.add(429);
    r.push.send('notice', '', 'x');
    await r.push.settled;
    expect(r.push.error, 'quota');
    await r.step(const Duration(minutes: 61));
    expect(r.texts, ['x (12:00)']);
    r.fail.add(400);
    r.push.send('notice', '', 'bad', done: done.add);
    await r.push.settled;
    expect(done, [false]);
    await r.step(const Duration(hours: 1));
    r.fail.add(403);
    r.push.send('notice', '', 'old', done: done.add);
    await r.push.settled;
    await r.step(kPushMaxAge + const Duration(seconds: 1));
    expect(done, [false, false]);
    expect(r.texts.length, 1);
  });

  test('daily limit', () async {
    final r = rig({'push_day_max': 2, 'push_tell': ['notice']});
    for (var i = 0; i < 4; i++) {
      r.push.send('notice', '', '$i');
      await r.step();
    }
    expect(r.texts, ['0', '1']);
    expect(r.push.line(), contains('midnight'));
    r.now = r.now.add(const Duration(days: 1));
    r.push.send('notice', '', 'next day');
    await r.step();
    expect(r.texts.last, 'next day');
  });

  test('a test goes out even when switched off', () async {
    final r = rig({'push_enabled': false, 'push_topic': ''});
    r.push.test();
    expect(r.push.sending, isTrue);
    await r.push.settled;
    expect(r.texts, ['It works! Messages from the PC now arrive here.']);
    expect(r.saved['push_topic'], isNotEmpty);
    r.fail.add(const SocketException('x'));
    r.push.test();
    await r.push.settled;
    expect([r.push.sending, r.push.error], [false, 'net']);
  });

  test('a real server: redirects and other web pages are no success', () async {
    final server = await HttpServer.bind(InternetAddress.loopbackIPv4, 0);
    addTearDown(() => server.close(force: true));
    final seen = <String>[];
    server.listen((req) async {
      final body = await utf8.decodeStream(req);
      seen.add('${req.method} ${req.uri.path} ${req.headers.value('user-agent')} $body');
      if (req.uri.path.startsWith('/moved')) {
        req.response
          ..statusCode = 302
          ..headers.set('location', '/elsewhere');
      } else {
        req.response.write(req.uri.path.startsWith('/web') ? '<html>' : '{"id":"1"}');
      }
      await req.response.close();
    });
    Map<String, dynamic> at(String path) => pushOptions({'push_server': 'http://127.0.0.1:${server.port}$path'});
    await HttpOverrides.runWithHttpOverrides(() async {
      await pushCall(at(''), 'POST', body: {'message': 'ä'});
      for (final path in ['/web', '/moved']) {
        await expectLater(pushCall(at(path), 'POST', body: const {}), throwsA(isA<PushError>().having((e) => e.code, 'code', 'http')));
      }
    }, _RealHttp());
    expect(seen.first, 'POST / SteamIdleAutomation {"message":"ä"}');
    expect(seen.length, 3); // nobody followed the redirect
  });

  test('the phone only learns the channel over an encrypted line', () {
    final r = rig();
    expect(jsonEncode(r.push.answer(false)), isNot(contains('sia-test')));
    expect(r.push.answer(true)['subscribe'], 'ntfy://ntfy.sh/sia-test');
    expect(r.push.action('playtime_start'), isNull);
  });

  testWidgets('the settings card', (tester) async {
    final r = rig({'push_enabled': false, 'push_topic': ''});
    final copied = <String>[];
    await tester.binding.setSurfaceSize(const Size(700, 1700));
    addTearDown(() => tester.binding.setSurfaceSize(null));
    await tester.pumpWidget(MaterialApp(
      home: Scaffold(
        body: SingleChildScrollView(
          child: PhonePushCard(
            palette: AppPalette.of(AppStylePreset.steamNeon),
            push: r.push,
            copy: copied.add,
            confirm: (_) async => true,
            openUrl: (_) {},
          ),
        ),
      ),
    ));
    Finder at(String key) => find.byKey(ValueKey(key));
    expect(tester.widget<Checkbox>(at('push_tell_game')).onChanged, isNull);
    await tester.tap(at('push_enabled'));
    await tester.pump();
    final topic = r.push.text('push_topic');
    expect(validPushTopic(topic), isTrue);
    await tester.tap(at('push_copy'));
    expect(copied, [topic]);
    await tester.tap(at('push_tell_started'));
    expect(r.saved['push_tell'], contains('started'));
    await tester.tap(at('push_advanced'));
    await tester.pump();
    await tester.enterText(at('push_offline_minutes'), '5');
    await tester.testTextInput.receiveAction(TextInputAction.done);
    await tester.pump();
    expect(r.saved['push_offline_minutes'], 20); // the lowest there is
    expect(tester.widget<TextField>(at('push_offline_minutes')).controller!.text, '20');
    await tester.enterText(at('push_server'), 'ftp://x');
    await tester.testTextInput.receiveAction(TextInputAction.done);
    await tester.pump();
    expect(r.push.text('push_server'), kPushServer);
    expect(r.saved.containsKey('push_server'), isFalse);
    await tester.tap(at('push_new'));
    await tester.pump();
    expect(r.push.text('push_topic'), isNot(topic));
    expect(tester.widget<TextField>(at('push_topic')).controller!.text, r.push.text('push_topic'));
    expect(tester.takeException(), isNull);
  });
}

class _RealHttp extends HttpOverrides {}
