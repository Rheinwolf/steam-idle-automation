import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/l10n.dart';
import 'package:steam_idle_preview/core/l10n_en.dart';
import 'package:steam_idle_preview/core/run_control.dart';
import 'package:steam_idle_preview/main.dart';

void main() {
  tearDown(() {
    L10n.debugLocaleOverride = 'de_DE';
    L10n.setOptions(fallback: 'en', direction: 'auto', numberFormat: 'auto', storeLanguage: 'auto');
    L10n.setLanguage('');
  });

  test('v3.8.6: system locales map to the 17 languages like the Python app', () {
    const cases = {
      'fr_FR': 'fr', 'French_France': 'fr', 'es_MX': 'es', 'it_IT': 'it', 'pt_PT': 'pt-BR', 'pt_BR': 'pt-BR',
      'nl_NL': 'nl', 'pl_PL': 'pl', 'ru_RU': 'ru', 'uk_UA': 'uk', 'tr_TR': 'tr', 'ja_JP': 'ja',
      'zh_CN': 'zh-CN', 'zh_Hans_CN': 'zh-CN', 'zh_TW': 'zh-TW', 'zh_Hant_TW': 'zh-TW', 'zh_HK': 'zh-TW',
      'Chinese (Traditional)_Taiwan': 'zh-TW', 'ko_KR': 'ko', 'ar_SA': 'ar', 'hi_IN': 'hi', 'en_GB': 'en',
      'de_CH': 'de', 'german': 'de', 'sv_SE': '', '': '',
    };
    cases.forEach((loc, want) => expect(L10n.fromLocale(loc), want, reason: loc));
    expect(L10n.normalize('pt_br'), 'pt-BR');
    expect(L10n.normalize('ZH-tw'), 'zh-TW');
    expect(L10n.normalize('xx'), '');
    expect(L10n.languageNames.length, 17);
    expect(L10n.tables.length, 16, reason: 'every language but German has a table');
  });

  test('v3.8.6: every language has every text with the same placeholders', () {
    final ph = RegExp(r'\{\d+\}');
    List<String> marks(String t) => ph.allMatches(t).map((m) => m[0]!).toList()..sort();
    for (final MapEntry(key: lang, value: table) in L10n.tables.entries) {
      final missing = [for (final k in enTexts.keys) if (!table.containsKey(k)) k];
      final extra = [for (final k in table.keys) if (!enTexts.containsKey(k)) k];
      expect(missing, isEmpty, reason: '$lang lacks ${missing.length} texts, e.g. ${missing.take(3)}');
      expect(extra, isEmpty, reason: '$lang has texts enTexts does not know: ${extra.take(3)}');
      for (final e in table.entries) {
        expect(marks(e.value), marks(e.key), reason: '$lang: ${e.key}');
        expect(e.value.trim(), isNotEmpty, reason: '$lang: ${e.key}');
      }
    }
  });

  test('v3.8.6: tr() in other languages, fallback, numbers, direction, store language', () {
    L10n.setLanguage('fr');
    expect(tr('Steam-Seite öffnen'), isNot('Open Steam page'));
    expect(tr('Steam-Seite öffnen'), isNot('Steam-Seite öffnen'));
    expect(tr('Völlig neuer Text'), 'Völlig neuer Text');
    expect(L10n.decimalComma, isTrue);
    expect(L10n.rtl, isFalse);
    expect(L10n.steamLanguage, 'french');
    L10n.setLanguage('ja');
    expect(L10n.decimalComma, isFalse);
    expect(L10n.steamLanguage, 'japanese');
    L10n.setLanguage('hi');
    expect(L10n.steamLanguage, 'english', reason: 'Steam has no Hindi');
    L10n.setLanguage('ar');
    expect(L10n.rtl, isTrue);
    expect(L10n.textDirection, TextDirection.rtl);
    L10n.setOptions(direction: 'ltr');
    expect(L10n.rtl, isFalse);
    L10n.setOptions(direction: 'rtl', numberFormat: 'comma', storeLanguage: 'english');
    L10n.setLanguage('en');
    expect(L10n.rtl, isTrue);
    expect(L10n.decimalComma, isTrue);
    expect(L10n.steamLanguage, 'english');
    L10n.setOptions(direction: 'nonsense', numberFormat: 'point');
    expect(L10n.direction, 'auto');
    expect(L10n.decimalSeparator, '.');
    // Fallback for a text a table does not have yet.
    expect(L10n.lookup('Steam-Seite öffnen', 'xx'), 'Open Steam page');
    L10n.setOptions(fallback: 'de');
    expect(L10n.lookup('Steam-Seite öffnen', 'xx'), 'Steam-Seite öffnen');
    // Stored German details are shown in the chosen language.
    L10n.setOptions(fallback: 'en');
    L10n.setLanguage('es');
    expect(trDyn('Manuell übersprungen'), L10n.tables['es']!['Manuell übersprungen']);
  });

  // Every language, not just a sample: long words (de, ru, fr) and other scripts (ar, hi, ja) must fit.
  for (final lang in L10n.tables.keys) {
    testWidgets('v3.8.6: the whole app works in $lang, all tabs without overflow', (tester) async {
      L10n.setLanguage(lang);
      tester.view.physicalSize = const Size(1600, 960);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.resetPhysicalSize);
      addTearDown(tester.view.resetDevicePixelRatio);
      await tester.pumpWidget(const SteamIdlePreviewApp(autoLoadRealLibrary: false));
      await tester.pump(const Duration(milliseconds: 100));
      final settings = tr('Themes & Settings');
      expect(find.text(settings), findsWidgets);
      // v3.9.2: the Store search with both fold-outs open (filters + display options)
      await tester.tap(find.byIcon(Icons.travel_explore_rounded).first);
      await tester.pump(const Duration(milliseconds: 300));
      await tester.tap(find.byKey(const ValueKey('ss_advanced')));
      await tester.pump(const Duration(milliseconds: 100));
      await tester.tap(find.byKey(const ValueKey('ss_options')));
      await tester.pump(const Duration(milliseconds: 100));
      expect(find.byKey(const ValueKey('ss_sort')), findsOneWidget);
      // v4.5.5: the packs with their options
      await tester.tap(find.byKey(const ValueKey('store_packs')));
      await tester.pump(const Duration(milliseconds: 100));
      await tester.tap(find.byKey(const ValueKey('bd_options')));
      await tester.pump(const Duration(milliseconds: 100));
      expect(find.byKey(const ValueKey('bd_results')), findsOneWidget);
      // v4.3.6: the inventory without a login
      await tester.tap(find.byIcon(Icons.inventory_2_rounded).first);
      await tester.pump(const Duration(milliseconds: 400));
      await tester.tap(find.text(tr('Spielzeit')).first);
      await tester.pump(const Duration(milliseconds: 300));
      for (final tab in ['Achievements', 'Free Packages', 'Statistik', 'Themes & Settings', 'Spielzeit']) {
        await tester.tap(find.text(tr(tab)).first);
        await tester.pump(const Duration(milliseconds: 300));
        // v3.9.5: "playing on another device" with its fold-out open
        if (tab != 'Themes & Settings') continue;
        final advanced = find.byKey(const ValueKey('other_device_advanced'));
        await tester.ensureVisible(advanced);
        await tester.pump();
        await tester.tap(advanced);
        await tester.pump(const Duration(milliseconds: 100));
        expect(find.byKey(const ValueKey('other_device_skip_devices')), findsOneWidget);
        // v4.0.2: "Steam accounts" as well
        final accounts = find.byKey(const ValueKey('account_advanced'));
        await tester.ensureVisible(accounts);
        await tester.pump();
        await tester.tap(accounts);
        await tester.pump(const Duration(milliseconds: 100));
        expect(find.byKey(const ValueKey('account_backup_keep')), findsOneWidget);
      }
      expect(find.text(tr('🌐 Sprache:')), findsOneWidget);
      if (lang == 'ar') {
        expect(Directionality.of(tester.element(find.text(tr('🌐 Sprache:')))), TextDirection.rtl);
      }
      await tester.pump(const Duration(seconds: 5));
      await tester.pumpWidget(const SizedBox());
      await tester.pump(const Duration(minutes: 5)); // the pack list waits this long at most before it asks again
    });
  }

  test('automatic language follows the system like the Python app', () {
    L10n.setLanguage('', localeName: 'de_DE');
    expect(L10n.language, 'de');
    L10n.setLanguage('', localeName: 'en_US');
    expect(L10n.language, 'en');
    L10n.setLanguage('', localeName: 'fr_FR');
    expect(L10n.language, 'fr');
    L10n.setLanguage('', localeName: 'sv_SE');
    expect(L10n.language, 'en');
    L10n.setLanguage('de', localeName: 'en_US');
    expect(L10n.language, 'de');
    L10n.setLanguage('xx', localeName: 'de_AT');
    expect(L10n.language, 'de');
  });

  test('tr() translates and fills placeholders', () {
    L10n.setLanguage('de');
    expect(tr('↻ {0} wieder in der Warteschlange.', ['Portal']), '↻ Portal wieder in der Warteschlange.');
    L10n.setLanguage('en');
    expect(tr('↻ {0} wieder in der Warteschlange.', ['Portal']), '↻ Portal is back in the queue.');
    expect(tr('Steam-Seite öffnen'), 'Open Steam page');
    // Unknown text falls back to the original instead of disappearing.
    expect(tr('Völlig neuer Text'), 'Völlig neuer Text');
  });

  test('every English text keeps the placeholders of its German key', () {
    final ph = RegExp(r'\{\d+\}');
    for (final e in enTexts.entries) {
      final a = ph.allMatches(e.key).map((m) => m[0]).toList()..sort();
      final b = ph.allMatches(e.value).map((m) => m[0]).toList()..sort();
      expect(b, a, reason: e.key);
    }
  });

  test('the most specific template wins over a general one', () {
    L10n.setLanguage('en');
    expect(trDyn('Lokale Steam-Bibliothek (300 Spiele)'), 'Local Steam library (300 games)');
    expect(trDyn('Steam Web API + Lokal (7 Spiele)'), 'Steam Web API + local (7 games)');
    L10n.setLanguage('de');
  });

  test('stored German package details are shown translated', () {
    L10n.setLanguage('en');
    expect(trDyn('Manuell übersprungen'), 'Skipped manually');
    expect(trDyn('3× von Steam abgelehnt (Auto-Skip)'), '3× rejected by Steam (auto-skip)');
    expect(trDyn('12 Achievements • Steam Store'), '12 achievements • Steam Store');
    expect(trDyn('SubID 4711 hinzugefügt • ⚡ Echtzeit-Sync'), 'SubID 4711 added • ⚡ Real-time sync');
    expect(trDyn('⏸ Scan pausiert: Steam-Rate-Limit (HTTP 429) – weiter in 30s (Versuch 2)…'),
        '⏸ Scan paused: Steam rate limit (HTTP 429) – continuing in 30s (attempt 2)…');
    expect(trDyn('Etwas Unbekanntes'), 'Etwas Unbekanntes');
    L10n.setLanguage('de');
    expect(trDyn('Manuell übersprungen'), 'Manuell übersprungen');
  });

  test('explanation texts from run_control follow the language', () {
    L10n.setLanguage('en');
    expect(RunControl.playtimeModeText(2, 0), contains('Target playtime only'));
    expect(RunControl.apiModeText(''), contains('Local Steam client only'));
    expect(RunControl.compareModesText, contains('Important for BOTH modes'));
    expect(RunControl.formatDuration(3 * 3600 + 60), '3 h 1 min');
  });

  testWidgets('the whole app switches to English, all tabs without overflow', (tester) async {
    L10n.debugLocaleOverride = 'en_US';
    L10n.setLanguage('en');
    tester.view.physicalSize = const Size(1600, 960);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.resetPhysicalSize);
    addTearDown(tester.view.resetDevicePixelRatio);
    await tester.pumpWidget(const SteamIdlePreviewApp(autoLoadRealLibrary: false));
    await tester.pump(const Duration(milliseconds: 100));
    expect(find.text('Themes & Settings'), findsOneWidget);
    expect(find.text('Show list'), findsWidgets);
    expect(find.text('Liste anzeigen'), findsNothing);
    for (final tab in ['Achievements', 'Free Packages', 'Statistics', 'Themes & Settings', 'Playtime']) {
      await tester.tap(find.text(tab).first);
      await tester.pump(const Duration(milliseconds: 300));
    }
    // Switch back to German right in the settings – the UI follows immediately.
    await tester.tap(find.text('Themes & Settings').first);
    await tester.pump(const Duration(milliseconds: 300));
    expect(find.text('🌐 Language:'), findsOneWidget);
    // Since v3.4.9 the settings cards sit in columns; the language card may be further down.
    await tester.ensureVisible(find.byKey(const ValueKey('lang_de')));
    await tester.pump(const Duration(milliseconds: 100));
    await tester.tap(find.byKey(const ValueKey('lang_de')));
    await tester.pump(const Duration(milliseconds: 300));
    expect(L10n.language, 'de');
    expect(find.text('🌐 Sprache:'), findsOneWidget);
    await tester.pump(const Duration(seconds: 5));
  });
}
