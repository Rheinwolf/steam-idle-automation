import 'package:material_ui/material_ui.dart';

/// Colours of the Setup (Steam night blue with cyan and violet light).
class Sia {
  static const bg = Color(0xFF0B111B);
  static const panel = Color(0xFF111A2A);
  static const cyan = Color(0xFF66C0F4);
  static const blue = Color(0xFF2A6FDB);
  static const violet = Color(0xFF8B5CF6);
  static const green = Color(0xFF4ADE80);
  static const amber = Color(0xFFFBBF24);
  static const red = Color(0xFFF87171);
  static const text = Color(0xFFE8F1FA);
  static const muted = Color(0xFF8FA3BA);

  static const accent = LinearGradient(colors: [cyan, violet]);

  static ThemeData theme() => ThemeData(
    brightness: Brightness.dark,
    scaffoldBackgroundColor: bg,
    colorScheme: const ColorScheme.dark(primary: cyan, secondary: violet, surface: panel),
    fontFamily: 'Segoe UI',
    useMaterial3: true,
  );
}
