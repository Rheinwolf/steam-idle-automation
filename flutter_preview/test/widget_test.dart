import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:steam_idle_preview/main.dart';
import 'package:steam_idle_preview/core/l10n.dart';

void main() {
  // The UI is tested in German (source language); see l10n_test.dart for English.
  L10n.debugLocaleOverride = 'de_DE';
  L10n.setLanguage('');
  testWidgets('Dense table renders with 3 live themes and view switching', (WidgetTester tester) async {
    tester.view.physicalSize = const Size(1440, 900);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.resetPhysicalSize);
    addTearDown(tester.view.resetDevicePixelRatio);

    await tester.pumpWidget(const SteamIdlePreviewApp(autoLoadRealLibrary: false));
    await tester.pump(const Duration(milliseconds: 100));

    expect(find.text('Steam Idle'), findsOneWidget);
    expect(find.text('Steam Neon'), findsOneWidget);
    expect(find.text('Arcade Trophy'), findsOneWidget);
    expect(find.text('Minimal Studio'), findsOneWidget);
    expect(find.text('Spielzeit / Ziel'), findsOneWidget);

    // Switch live theme to Arcade Trophy
    await tester.tap(find.text('Arcade Trophy'));
    await tester.pump(const Duration(milliseconds: 150));

    // Switch to Free Packages tab
    await tester.tap(find.text('Free Packages'));
    await tester.pump(const Duration(milliseconds: 150));
    expect(find.text('Paket / Spiel'), findsOneWidget);
  });
}
