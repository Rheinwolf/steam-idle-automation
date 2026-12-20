import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/l10n.dart';
import 'package:steam_idle_preview/core/l10n_en.dart';
import 'package:steam_idle_preview/core/run_control.dart';
import 'package:steam_idle_preview/main.dart';

void main() {
  tearDown(() {
    L10n.debugLocaleOverride = 'de_DE';
    L10n.setLanguage('');
  });

  test('automatic language follows the system like the Python app', () {
    L10n.setLanguage('', localeName: 'de_DE');
    expect(L10n.language, 'de');
    L10n.setLanguage('', localeName: 'en_US');
    expect(L10n.language, 'en');
    L10n.setLanguage('', localeName: 'fr_FR');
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
