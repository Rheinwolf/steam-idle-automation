import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/claim_window.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/debug_log.dart';
import 'package:steam_idle_preview/core/free_packages.dart';
import 'package:steam_idle_preview/core/l10n.dart';
import 'package:steam_idle_preview/core/purchase_result.dart';
import 'package:steam_idle_preview/core/cache_store.dart';

void main() {
  tearDown(() {
    L10n.debugLocaleOverride = 'de_DE';
    L10n.setLanguage('');
  });

  test('all 84 Steam result codes have a group and EN + DE text', () {
    expect(kPurchaseResults.keys.toList()..sort(), List<int>.generate(84, (i) => i));
    for (final r in kPurchaseResults.values) {
      expect(r.en.isNotEmpty && r.de.isNotEmpty, isTrue);
    }
  });

  test('messages follow the app language and keep the code', () {
    L10n.setLanguage('de');
    expect(describePurchaseResult(24), contains('Basisspiel'));
    expect(steamLanguageParam(), 'german');
    expect(codeFromDetail(describePurchaseResult(24)), 24);
    L10n.setLanguage('en');
    expect(describePurchaseResult(24), contains('base game'));
    expect(steamLanguageParam(), 'english');
  });

  test('numeric codes are read before any text', () {
    ClaimOutcome i(String body, [int code = 200]) => FreePackagesService.interpretClaimResponse(code, body);
    expect(i('[{"purchaseresultdetail": 24}]').status, 'skipped');
    expect(i('{"purchaseresultdetail": 53}').status, 'rate_limited');
    expect(i('[{"purchaseresultdetail": 9}]').status, 'owned');
    expect(i('[{"purchaseresultdetail": 13}]').status, 'skipped');
    expect(i('[]').status, 'ok');
    expect(i('{"purchaseresultdetail": 5}', 403).status, 'skipped');
    expect(i('', 403).status, 'auth_error');
    expect(i('', 403).detail.startsWith('HTTP 403'), isTrue);
  });

  test("Steam's own error sentence lands in the note", () {
    final out = FreePackagesService.interpretClaimResponse(
        200, '<div id="error_box">Dieses Produkt erfordert das Basisspiel.</div>');
    expect(out.status, 'skipped');
    expect(out.detail, contains('Dieses Produkt erfordert das Basisspiel.'));
    expect(FreePackagesService.skipCategory(out.detail), 'base_game');
    expect(FreePackagesService.skipCategory(describePurchaseResult(19)), 'rejected');
    expect(FreePackagesService.skipCategory(FreePackagesService.forbiddenDetail()), 'rejected');
  });

  test('activation window counts, resumes and fills like the Python app', () {
    const now = 1000000.0;
    final acts = [for (var i = 0; i < 30; i++) now - 3600 + i * 60.0];
    expect(ClaimWindow.count(acts, 90, now: now), 30);
    expect(ClaimWindow.resumeAt(acts, 30, 90, now: now), closeTo(now - 3600 + 90 * 60, 1));
    expect(ClaimWindow.resumeAt(acts, 31, 90, now: now), now);
    expect(ClaimWindow.count(ClaimWindow.fill(<double>[], 30, 90, now: now), 90, now: now), 30);
  });

  test('new install 30/90, existing config keeps 50/60', () async {
    final tmp = await Directory.systemTemp.createTemp('sia_cfg');
    try {
      expect(const AppConfig().freeWindowLimit, 30);
      expect(const AppConfig().freeWindowMinutes, 90);
      await File('${tmp.path}${Platform.pathSeparator}config.json')
          .writeAsString(jsonEncode({'free_cooldown_minutes': 61}));
      final st = await ConfigStore.loadReadOnly(overrideDir: tmp.path);
      expect(st.config.freeWindowLimit, 50);
      expect(st.config.freeWindowMinutes, 60);
      await File('${tmp.path}${Platform.pathSeparator}config.json')
          .writeAsString(jsonEncode({'free_window_limit': 12, 'free_window_minutes': 45}));
      final st2 = await ConfigStore.loadReadOnly(overrideDir: tmp.path);
      expect(st2.config.freeWindowLimit, 12);
      expect(st2.config.freeWindowMinutes, 45);
    } finally {
      CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
      await tmp.delete(recursive: true);
    }
  });

  test('activations are shared through claimed_free.json', () async {
    final tmp = await Directory.systemTemp.createTemp('sia_act');
    try {
      final now = ClaimWindow.nowSeconds();
      await FreePackagesService.saveActivations(tmp.path, [now - 10, now - 5]);
      expect((await FreePackagesService.loadActivations(tmp.path)).length, 2);
    } finally {
      CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
      await tmp.delete(recursive: true);
    }
  });

  test('big log file is rotated', () async {
    final tmp = await Directory.systemTemp.createTemp('sia_log');
    final old = DebugLogger.rotateBytes;
    try {
      final path = '${tmp.path}${Platform.pathSeparator}steam_idle.log';
      await File(path).writeAsString('x' * 2048);
      DebugLogger.rotateBytes = 1024;
      await DebugLogger.instance.configure(level: 'all', logFilePath: path, appVersion: 'test');
      DebugLogger.instance.info('test', 'hello');
      expect(File('$path.1').existsSync(), isTrue);
      expect(File(path).lengthSync() < 2048, isTrue);
    } finally {
      DebugLogger.rotateBytes = old;
      await DebugLogger.instance.configure(level: 'off', logFilePath: '', appVersion: 'test');
      CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
      await tmp.delete(recursive: true);
    }
  });

  test('log keeps only the chosen number of old parts, 0 keeps all, mb 0 never splits', () async {
    final tmp = await Directory.systemTemp.createTemp('sia_log2');
    final path = '${tmp.path}${Platform.pathSeparator}steam_idle.log';
    Future<void> fill(int rounds) async {
      for (var i = 0; i < rounds; i++) {
        File(path).writeAsStringSync('x' * 2048);
        DebugLogger.instance.setRotation(1, DebugLogger.rotateKeep);
        DebugLogger.rotateBytes = 1024;
        DebugLogger.instance.rotateIfNeeded();
      }
    }
    try {
      await DebugLogger.instance.configure(level: 'off', logFilePath: path, appVersion: 'test');
      DebugLogger.instance.setRotation(1, 2);
      await fill(5);
      expect(DebugLogger.instance.partFiles().length, 2);
      DebugLogger.instance.setRotation(1, 0);
      await fill(3);
      expect(DebugLogger.instance.partFiles().length, 5);
      await DebugLogger.instance.clearFile();
      expect(DebugLogger.instance.partFiles(), isEmpty);
      DebugLogger.instance.setRotation(0, 3);
      File(path).writeAsStringSync('x' * 4096);
      DebugLogger.instance.rotateIfNeeded();
      expect(DebugLogger.instance.partFiles(), isEmpty);
    } finally {
      DebugLogger.instance.setRotation(10, 3);
      await DebugLogger.instance.configure(level: 'off', logFilePath: '', appVersion: 'test');
      CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
      await tmp.delete(recursive: true);
    }
  });
}
