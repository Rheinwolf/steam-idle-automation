import 'dart:convert';
import 'dart:io';

import 'package:flutter/widgets.dart' show Locale;
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_remote/api/models.dart';
import 'package:steam_idle_remote/api/pairing.dart';
import 'package:steam_idle_remote/app_state.dart';
import 'package:steam_idle_remote/background.dart';
import 'package:steam_idle_remote/l10n/l10n.dart';
import 'package:steam_idle_remote/l10n/strings.g.dart';
import 'package:steam_idle_remote/shared/changelog.dart';
import 'package:steam_idle_remote/version.dart';

void main() {
  group('pairing', () {
    test('reads the QR link', () {
      expect(Pairing.parse('http://192.168.1.20:8765/?t=K7QM3XRP'), const PairTarget('192.168.1.20', 8765, 'K7QM3XRP', https: false));
    });
    test('normalises dashes, spaces and lower case like the PC', () {
      expect(Pairing.parse('http://pc:9000/?x=1&t=k7qm-3xrp')!.token, 'K7QM3XRP');
      expect(Pairing.parse('http://pc:9000/?t=K7QM3XRP')!.port, 9000);
    });
    test('a bare address uses the default port and the separate code', () {
      expect(Pairing.parse('100.101.102.103', 'k7qm 3xrp'), const PairTarget('100.101.102.103', 8765, 'K7QM3XRP'));
    });
    test('rejects garbage', () {
      expect(Pairing.parse(''), isNull);
      expect(Pairing.parse('ftp://pc/?t=K7QM3XRP'), isNull);
      expect(Pairing.parse('http://pc:8765/'), isNull);
    });
    test('reads fingerprint and secret of an encrypted PC', () {
      final fp = List.generate(32, (i) => i.toRadixString(16).padLeft(2, '0')).join();
      final b64 = base64Url.encode(List.generate(32, (i) => i)).replaceAll('=', '');
      final t = Pairing.parse('https://192.168.1.20:8765/?t=K7QM3XRP&fp=$b64&s=SeCrEt_-1')!;
      expect(t.https, isTrue);
      expect(t.fp, fp);
      expect(t.secret, 'SeCrEt_-1');
      expect(Pairing.fingerprintFromB64('short'), '');
      expect(Pairing.prettyFingerprint(fp, 2), '0001 0203');
      final pc = Pc(id: 'a', host: '192.168.1.20', port: 8765, token: 'K7QM3XRP', fp: fp, secret: 's');
      expect(pc.baseUrl, 'https://192.168.1.20:8765');
      expect(Pc.fromJson(pc.toJson()), pc);
      expect(Pc(id: 'a', host: 'h', port: 1, token: 't').baseUrl, 'http://h:1');
    });
    test('plausible codes', () {
      expect(Pairing.isPlausibleCode('K7QM3XRP'), isTrue);
      expect(Pairing.isPlausibleCode('K7QM3XR0'), isFalse);
    });
  });

  group('models', () {
    test('status parses and ignores unknown fields', () {
      final s = Status.fromJson(jsonDecode('''
        {"api":1,"app":"python","version":"3.0.5","host":"GAMING-PC","time":1766000000,"future_field":{"x":1},
         "library":{"total":1532,"loading":false,"source":"Steam Web API"},
         "playtime":{"running":true,"standby":false,"slots":32,"active":32,"open":410,"done":1100,"total":1510,"progress":0.73,"eta":"3 d 4 h","eta_sub":"ETA"},
         "achievements":{"running":false,"slots":4,"active":0,"open_games":12,"unlocked":3400,"total":5100,"eta":"–"},
         "free":{"running":false,"available":true,"waiting":0,"claimed":120,"skipped":3,"total":123,"claimed_session":0,"pause_reason":"","pause_until":null},
         "active":[{"appid":440,"name":"Team Fortress 2","mode":"playtime","state":"running","hours":25.4,"target_hours":26.0,"progress":0.97,"ach_unlocked":0,"ach_total":-1}]}
      ''') as Map<String, dynamic>);
      expect(s.host, 'GAMING-PC');
      expect(s.playtime.slots, 32);
      expect(s.playtime.progress, closeTo(0.73, 1e-9));
      expect(s.achievements.progress, closeTo(3400 / 5100, 1e-9));
      expect(s.free.pauseUntil, isNull);
      expect(s.active.single.targetHours, 26.0);
    });
    test('an empty answer gives safe defaults', () {
      final s = Status.fromJson(const {});
      expect(s.playtime.total, 0);
      expect(s.achievements.progress, 0);
      expect(s.free.available, isTrue);
    });
    test('ping capabilities decide which buttons show', () {
      final p = Ping.fromJson(const {'app': 'flutter', 'api': 1, 'capabilities': ['status', 'action:playtime_start']});
      expect(p.can('playtime_start'), isTrue);
      expect(p.can('free_start'), isFalse);
      expect(const Ping().can('free_start'), isTrue, reason: 'old PCs without a list: show everything');
    });
    test('events and the stored PC', () {
      final e = EventPage.fromJson(jsonDecode('{"seq":42,"events":[{"seq":42,"time":1,"kind":"free_claimed","count":3,"total":9}]}') as Map<String, dynamic>);
      expect(e.seq, 42);
      expect(e.events.single.count, 3);
      const pc = Pc(id: 'id1', host: '192.168.1.2', port: 8765, token: 'K7QM3XRP', name: 'PC', app: 'python', lastSeq: 7);
      expect(Pc.fromJson(pc.toJson()), pc);
      expect(const Pc(id: 'x', host: 'fe80::1', port: 8765, token: 'T').baseUrl, 'http://[fe80::1]:8765');
    });
    test('beside the version: desktop app and the system of the PC', () {
      L10n.init(const Locale('de'));
      const old = Pc(id: 'x', host: 'h', port: 1, token: 'T', app: 'python');
      expect(old.programLabel, 'Desktop-App');
      final s = Status.fromJson(const {'app': 'Desktop app (Windows 11)', 'os': 'Windows 11'});
      final pc = old.copyWith(app: s.app, os: s.os);
      expect(pc.programLabel, 'Desktop-App (Windows 11)');
      expect(Pc.fromJson(pc.toJson()).programLabel, 'Desktop-App (Windows 11)');
      expect(const Pc(id: 'x', host: 'h', port: 1, token: 'T').programLabel, '');
    });
    test('titles of the change log', () {
      L10n.init(const Locale('de'));
      String title(String kind, String version) => ChangeLogs.title(kind, version, (k) => t(k));
      expect(title('shared', '4.7.9'), '✨ Desktop-App + Handy-App');
      expect(title('shared', '4.7.0'), '');
      expect([title('python', '4.7.9'), title('mobile', '4.7.9')], ['🖥️ Desktop-App', '📱 Handy-App']);
    });
  });

  group('texts', () {
    test('placeholders and fallback', () {
      L10n.init(const Locale('de'));
      expect(t('lib_titles', [1532]), '1532 Titel');
      expect(t('progress_done', [73, 1100, 1510]), '73 % · 1100 von 1510 fertig');
      L10n.init(const Locale('xx'));
      expect(L10n.language, 'en');
      expect(t('no_such_key'), 'no_such_key');
    });
    test('language picking', () {
      expect(L10n.pick(const Locale('pt', 'PT')), kLanguages.contains('pt-BR') ? 'pt-BR' : 'en');
      expect(L10n.pick(const Locale.fromSubtags(languageCode: 'zh', scriptCode: 'Hant')), kLanguages.contains('zh-TW') ? 'zh-TW' : 'en');
    });
    test('every language has every text', () {
      for (final lang in kLanguages) {
        expect(kStrings[lang]!.keys.toSet(), kStrings['en']!.keys.toSet(), reason: lang);
      }
    });
    test('notification texts', () {
      L10n.init(const Locale('en'));
      expect(Background.text(const RemoteEvent(seq: 1, kind: 'game_finished', name: 'Portal')), 'Portal reached its goal');
      expect(Background.text(const RemoteEvent(seq: 1, kind: 'achievements_finished')), 'Achievements finished – nothing left to do');
      expect(Background.text(const RemoteEvent(seq: 1, kind: 'playtime_started')), isNull);
      expect(Background.text(RemoteEvent.fromJson(const {'seq': 1, 'kind': 'notice', 'title': 'x', 'text': 'Winter Sale'})), 'Winter Sale');
      expect(Background.text(const RemoteEvent(seq: 1, kind: 'notice')), isNull);
    });
  });

  test('search rules of the PC tables switch to phone-side filtering', () {
    expect(isAdvancedQuery('portal'), isFalse);
    expect(isAdvancedQuery('>20'), isTrue);
    expect(isAdvancedQuery('portal !demo'), isTrue);
    expect(isAdvancedQuery('5..10'), isTrue);
  });

  test('version matches VERSION and pubspec.yaml', () {
    final version = File('../VERSION').readAsStringSync().trim();
    expect(kAppVersion, version);
    final pub = RegExp(r'^version:\s*(\S+)', multiLine: true).firstMatch(File('pubspec.yaml').readAsStringSync())!.group(1)!;
    final parts = version.split('.').map(int.parse).toList();
    expect(pub, '$version+${parts[0] * 10000 + parts[1] * 100 + parts[2]}');
  });
}
