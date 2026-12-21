import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/free_packages.dart';
import 'package:steam_idle_preview/core/run_control.dart';
import 'package:steam_idle_preview/core/l10n.dart';
import 'package:steam_idle_preview/core/cache_store.dart';

void main() {
  // The UI is tested in German (source language); see l10n_test.dart for English.
  L10n.debugLocaleOverride = 'de_DE';
  L10n.setLanguage('');
  group('Skipped dialog categories (v2.5.0)', () {
    test('reason text maps to the Python categories', () {
      expect(FreePackagesService.skipCategory('Manuell übersprungen'), 'manual');
      expect(FreePackagesService.skipCategory('3× von Steam abgelehnt (Auto-Skip)'), 'rejected');
      expect(FreePackagesService.skipCategory('Kein kostenloser SubID auf Store-Seite'), 'no_free_sub');
      expect(FreePackagesService.skipCategory('Bereits in Bibliothek'), 'owned');
      expect(FreePackagesService.skipCategory('Basisspiel fehlt'), 'base_game');
      expect(FreePackagesService.skipCategory('irgendwas'), 'skipped');
      for (final c in ['manual', 'rejected', 'base_game', 'no_free_sub', 'owned', 'skipped']) {
        expect(FreePackagesService.skipCategoryLabels.containsKey(c), isTrue);
      }
    });
  });

  group('Explanation texts (v2.5.0)', () {
    test('playtime mode covers all four cases', () {
      expect(RunControl.playtimeModeText(100, 12), contains('max. 12 Std.'));
      expect(RunControl.playtimeModeText(100, 0), contains('Nur Ziel-Spielzeit'));
      expect(RunControl.playtimeModeText(0, 2), contains('wechselt dann'));
      expect(RunControl.playtimeModeText(0, 0), contains('Endlos-Modus'));
    });

    test('pacing preview', () {
      expect(RunControl.pacingPreview(4, 0, 0), 'Vorschau: 4 gleichzeitig · alle offenen Erfolge pro Spiel sofort.');
      expect(RunControl.pacingPreview(1, 5, 2.5), contains('stoppt nach 5 pro Spiel · 1 alle 2.5 Sek.'));
    });

    test('API mode text', () {
      expect(RunControl.apiModeText(''), contains('lokaler Steam-Client'));
      expect(RunControl.apiModeText('A' * 32), contains('Web API'));
      expect(RunControl.apiModeText('short'), contains('32 Zeichen'));
      expect(RunControl.compareModesText, contains('NIEMALS'));
    });
  });

  group('Store scan order (v2.5.0)', () {
    test('explicit store order wins, relevance sends no sort_by', () {
      expect(const FreeScanOptions(storeSortBy: 'Reviews_DESC').toStoreQueryParams()['sort_by'], 'Reviews_DESC');
      expect(const FreeScanOptions(sortBy: 'name_asc').toStoreQueryParams().containsKey('sort_by'), isFalse);
      expect(
        const FreeScanOptions(sortBy: 'appid_desc', storeSortBy: 'Reviews_DESC').toStoreQueryParams()['sort_by'],
        'Reviews_DESC',
      );
    });
  });

  group('Custom data folder (v2.5.0)', () {
    late Directory tmp;
    setUp(() async {
      tmp = await Directory.systemTemp.createTemp('sia_store_');
      ConfigStore.pointerFileOverride = '${tmp.path}/ptr/location.json';
    });
    tearDown(() async {
      ConfigStore.pointerFileOverride = null;
      CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
      await tmp.delete(recursive: true);
    });

    test('pointer file round trip decides the active folder', () async {
      expect(ConfigStore.loadStorageChoice(), ('documents', ''));
      final custom = '${tmp.path}/daten';
      await ConfigStore.saveStorageChoice('custom', custom);
      expect(ConfigStore.loadStorageChoice(), ('custom', custom));
      expect(ConfigStore.activeDataDir(), custom);
    });

    test('migration copies data files without overwriting', () async {
      final src = Directory('${tmp.path}/alt')..createSync();
      final dst = Directory('${tmp.path}/neu')..createSync();
      File('${src.path}/config.json').writeAsStringSync('{"a":1}');
      File('${src.path}/done.json').writeAsStringSync('[1]');
      File('${dst.path}/done.json').writeAsStringSync('[2]');
      final copied = await ConfigStore.migrateDataFiles(dst.path, src.path);
      expect(copied, ['config.json']);
      expect(File('${dst.path}/done.json').readAsStringSync(), '[2]');
      expect(File('${src.path}/config.json').existsSync(), isTrue);
    });
  });
}
