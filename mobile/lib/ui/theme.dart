import 'package:material_ui/material_ui.dart';

/// The same dark Steam look as the PC programs and the web remote.
class Sia {
  static const bg = Color(0xFF0E141B);
  static const bg2 = Color(0xFF16202D);
  static const card = Color(0xFF1B2838);
  static const card2 = Color(0xFF22344A);
  static const border = Color(0xFF2A3F5A);
  static const text = Color(0xFFE6EDF3);
  static const muted = Color(0xFF8FA3B8);
  static const accent = Color(0xFF66C0F4);
  static const accent2 = Color(0xFFA77CFF);
  static const ok = Color(0xFF5CCF7A);
  static const warn = Color(0xFFF2B84B);
  static const bad = Color(0xFFFF6B6B);

  static ThemeData theme() {
    final scheme = const ColorScheme.dark(
      primary: accent, onPrimary: Color(0xFF071019), secondary: accent2, surface: card, onSurface: text,
      surfaceContainer: bg2, surfaceContainerHigh: card, surfaceContainerHighest: card2,
      onSurfaceVariant: muted, outline: border, error: bad,
    );
    return ThemeData(
      colorScheme: scheme,
      scaffoldBackgroundColor: bg,
      useMaterial3: true,
      appBarTheme: const AppBarTheme(backgroundColor: bg, surfaceTintColor: Colors.transparent),
      cardTheme: CardThemeData(color: card, elevation: 0, shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(14))),
      navigationBarTheme: const NavigationBarThemeData(backgroundColor: bg2),
      snackBarTheme: const SnackBarThemeData(behavior: SnackBarBehavior.floating),
    );
  }
}
