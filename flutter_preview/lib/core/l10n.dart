import 'dart:io' show Platform;

import 'l10n_en.dart';

/// Lightweight UI translation for the Flutter app.
///
/// The German UI text is the lookup key (the app was written in German), so
/// every string reads naturally in the source. Placeholders are `{0}`, `{1}`…
/// and are filled from [args]. Missing translations fall back to German.
class L10n {
  L10n._();

  /// Languages offered in Settings, same as the Python app.
  static const Map<String, String> languageNames = {'en': 'English', 'de': 'Deutsch'};

  static String _lang = 'de';

  /// Tests pin the "system" locale with this so results do not depend on the machine.
  static String? debugLocaleOverride;

  /// The language currently shown ('de' or 'en').
  static String get language => _lang;

  /// Same rule as the Python app's `detect_language()`: German system → German, otherwise English.
  static String detect([String? localeName]) {
    String code;
    try {
      code = (localeName ?? debugLocaleOverride ?? Platform.localeName).toLowerCase();
    } catch (_) {
      code = '';
    }
    return code.startsWith('de') || code.startsWith('german') ? 'de' : 'en';
  }

  /// Applies the configured language. An empty or unknown code means "automatic".
  static void setLanguage(String configured, {String? localeName}) {
    final c = configured.trim().toLowerCase();
    _lang = languageNames.containsKey(c) ? c : detect(localeName);
  }

  static final List<(RegExp, String)> _patterns = [
    for (final e in enTexts.entries)
      if (e.key.contains('{0}')) (_toRegExp(e.key), e.key),
  ];

  static RegExp _toRegExp(String template) {
    final parts = template.split(RegExp(r'\{\d+\}'));
    return RegExp('^${parts.map(RegExp.escape).join('(.*?)')}\$', dotAll: true);
  }

  /// Translates text that was built (and possibly stored) in German at runtime,
  /// e.g. a package's status detail. Unknown text is returned unchanged.
  static String dynamic(String text) {
    if (_lang == 'de' || text.isEmpty) return text;
    final exact = enTexts[text];
    if (exact != null) return exact;
    for (final (re, key) in _patterns) {
      final m = re.firstMatch(text);
      if (m == null) continue;
      // Captured pieces can be German text themselves (e.g. a pause reason) – translate them too.
      final args = [for (var i = 1; i <= m.groupCount; i++) dynamic(m.group(i) ?? '')];
      return _fill(enTexts[key]!, args);
    }
    // Compound details such as "<detail> • ⚡ Echtzeit-Sync".
    if (text.contains(' • ')) {
      return text.split(' • ').map(dynamic).join(' • ');
    }
    return text;
  }

  static String _fill(String text, List<Object?> args) {
    var s = text;
    for (var i = 0; i < args.length; i++) {
      s = s.replaceAll('{$i}', '${args[i]}');
    }
    return s;
  }
}

/// Translates a German UI text into the active language.
String tr(String de, [List<Object?> args = const []]) {
  final text = L10n.language == 'de' ? de : (enTexts[de] ?? de);
  return args.isEmpty ? text : L10n._fill(text, args);
}

/// Translates a runtime-built German text (see [L10n.dynamic]).
String trDyn(String text) => L10n.dynamic(text);
