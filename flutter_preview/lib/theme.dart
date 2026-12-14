import 'package:flutter/material.dart';

enum AppStylePreset {
  steamNeon,
  arcadeTrophy,
  minimalStudio,
}

extension AppStylePresetMeta on AppStylePreset {
  String get label => switch (this) {
        AppStylePreset.steamNeon => 'Steam Neon',
        AppStylePreset.arcadeTrophy => 'Arcade Trophy',
        AppStylePreset.minimalStudio => 'Minimal Studio',
      };

  String get subtitle => switch (this) {
        AppStylePreset.steamNeon => 'Gaming • Glow & Glas',
        AppStylePreset.arcadeTrophy => 'Verspielt • XP & Badges',
        AppStylePreset.minimalStudio => 'Clean • Ruhig & Modern',
      };

  IconData get icon => switch (this) {
        AppStylePreset.steamNeon => Icons.sports_esports_rounded,
        AppStylePreset.arcadeTrophy => Icons.emoji_events_rounded,
        AppStylePreset.minimalStudio => Icons.auto_awesome_mosaic_rounded,
      };
}

class AppPalette {
  const AppPalette({
    required this.preset,
    required this.bg,
    required this.bgGradientEnd,
    required this.surface,
    required this.card,
    required this.cardBorder,
    required this.accent,
    required this.accentSecondary,
    required this.success,
    required this.warning,
    required this.danger,
    required this.text,
    required this.muted,
    required this.cardRadius,
    required this.glowStrength,
    required this.playfulBadges,
  });

  final AppStylePreset preset;
  final Color bg;
  final Color bgGradientEnd;
  final Color surface;
  final Color card;
  final Color cardBorder;
  final Color accent;
  final Color accentSecondary;
  final Color success;
  final Color warning;
  final Color danger;
  final Color text;
  final Color muted;
  final double cardRadius;
  final double glowStrength;
  final bool playfulBadges;

  static AppPalette of(AppStylePreset preset) => switch (preset) {
        AppStylePreset.steamNeon => const AppPalette(
            preset: AppStylePreset.steamNeon,
            bg: Color(0xFF0E141D),
            bgGradientEnd: Color(0xFF172437),
            surface: Color(0xFF152030),
            card: Color(0xCC1E2F45),
            cardBorder: Color(0x5566C0F4),
            accent: Color(0xFF66C0F4),
            accentSecondary: Color(0xFF38E8C6),
            success: Color(0xFFA4D007),
            warning: Color(0xFFF0B429),
            danger: Color(0xFFE05A56),
            text: Color(0xFFECF3FA),
            muted: Color(0xFF8FA3BA),
            cardRadius: 16,
            glowStrength: 0.28,
            playfulBadges: false,
          ),
        AppStylePreset.arcadeTrophy => const AppPalette(
            preset: AppStylePreset.arcadeTrophy,
            bg: Color(0xFF140F26),
            bgGradientEnd: Color(0xFF27143D),
            surface: Color(0xFF1F1638),
            card: Color(0xE02A1E4D),
            cardBorder: Color(0x77FF6EC7),
            accent: Color(0xFFFF6EC7),
            accentSecondary: Color(0xFFFFD166),
            success: Color(0xFF4CE0B3),
            warning: Color(0xFFFFB703),
            danger: Color(0xFFFF5D73),
            text: Color(0xFFFBF7FF),
            muted: Color(0xFFB8A9D4),
            cardRadius: 22,
            glowStrength: 0.42,
            playfulBadges: true,
          ),
        AppStylePreset.minimalStudio => const AppPalette(
            preset: AppStylePreset.minimalStudio,
            bg: Color(0xFF111317),
            bgGradientEnd: Color(0xFF14171D),
            surface: Color(0xFF181B22),
            card: Color(0xFF1D212A),
            cardBorder: Color(0xFF2D3340),
            accent: Color(0xFF8AB4F8),
            accentSecondary: Color(0xFFA78BFA),
            success: Color(0xFF6EE7B7),
            warning: Color(0xFFFBBF24),
            danger: Color(0xFFF87171),
            text: Color(0xFFF3F4F6),
            muted: Color(0xFF9CA3AF),
            cardRadius: 12,
            glowStrength: 0.0,
            playfulBadges: false,
          ),
      };

  ThemeData toThemeData() {
    return ThemeData(
      useMaterial3: true,
      brightness: Brightness.dark,
      scaffoldBackgroundColor: bg,
      colorScheme: ColorScheme.dark(
        primary: accent,
        secondary: accentSecondary,
        surface: surface,
        error: danger,
      ),
      fontFamily: 'Segoe UI',
      cardTheme: CardThemeData(
        color: card,
        elevation: 0,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(cardRadius),
          side: BorderSide(color: cardBorder, width: 1),
        ),
      ),
      inputDecorationTheme: InputDecorationTheme(
        filled: true,
        fillColor: surface,
        border: OutlineInputBorder(
          borderRadius: BorderRadius.circular(cardRadius * 0.7),
          borderSide: BorderSide(color: cardBorder),
        ),
        enabledBorder: OutlineInputBorder(
          borderRadius: BorderRadius.circular(cardRadius * 0.7),
          borderSide: BorderSide(color: cardBorder),
        ),
        focusedBorder: OutlineInputBorder(
          borderRadius: BorderRadius.circular(cardRadius * 0.7),
          borderSide: BorderSide(color: accent, width: 1.5),
        ),
      ),
    );
  }
}
