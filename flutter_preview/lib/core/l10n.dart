import 'dart:io' show Platform;

import 'package:flutter/foundation.dart' show ValueNotifier;
import 'package:flutter/painting.dart' show TextDirection;

import 'l10n_ar.dart';
import 'l10n_en.dart';
import 'l10n_es.dart';
import 'l10n_fr.dart';
import 'l10n_hi.dart';
import 'l10n_it.dart';
import 'l10n_ja.dart';
import 'l10n_ko.dart';
import 'l10n_nl.dart';
import 'l10n_pl.dart';
import 'l10n_pt_br.dart';
import 'l10n_ru.dart';
import 'l10n_tr.dart';
import 'l10n_uk.dart';
import 'l10n_zh_cn.dart';
import 'l10n_zh_tw.dart';

/// Lightweight UI translation for the Flutter app (v3.8.6: 17 languages, like the Python app).
///
/// The German UI text is the lookup key (the app was written in German), so
/// every string reads naturally in the source. Placeholders are `{0}`, `{1}`…
/// and are filled from [args]. Every other language has its own table
/// `l10n_<code>.dart` with exactly the same keys (test/l10n_test.dart checks it).
/// A text missing from a table shows in the fallback language (Settings › Language › Advanced).
class L10n {
  L10n._();

  /// Languages offered in Settings – same codes, names and order as the Python app.
  static const Map<String, String> languageNames = {
    'en': 'English',
    'de': 'Deutsch',
    'fr': 'Français',
    'es': 'Español',
    'it': 'Italiano',
    'pt-BR': 'Português (Brasil)',
    'nl': 'Nederlands',
    'pl': 'Polski',
    'ru': 'Русский',
    'uk': 'Українська',
    'tr': 'Türkçe',
    'ja': '日本語',
    'zh-CN': '简体中文',
    'zh-TW': '繁體中文',
    'ko': '한국어',
    'ar': 'العربية',
    'hi': 'हिन्दी',
  };

  /// Translation tables (German key → text). German itself needs none.
  static const Map<String, Map<String, String>> tables = {
    'en': enTexts,
    'fr': frTexts,
    'es': esTexts,
    'it': itTexts,
    'pt-BR': ptBrTexts,
    'nl': nlTexts,
    'pl': plTexts,
    'ru': ruTexts,
    'uk': ukTexts,
    'tr': trTexts,
    'ja': jaTexts,
    'zh-CN': zhCnTexts,
    'zh-TW': zhTwTexts,
    'ko': koTexts,
    'ar': arTexts,
    'hi': hiTexts,
  };

  // -- options (config.json) ---------------------------------------------------------------
  /// `language_fallback`: language for a text a table does not have yet.
  static const fallbackChoices = ['en', 'de'];

  /// `text_direction`: auto = right-to-left only for Arabic.
  static const directionChoices = ['auto', 'ltr', 'rtl'];

  /// `number_format`: auto = like the language (1.234,5 or 1,234.5).
  static const numberChoices = ['auto', 'comma', 'point'];

  /// `store_language`: language of Steam store data (genres, tags, prices page).
  static const storeChoices = ['auto', 'english'];

  static String _lang = 'de';
  static String _fallback = 'en';
  static String _direction = 'auto';
  static String _numbers = 'auto';
  static String _store = 'auto';

  /// Bumped on every change, so the app can rebuild (e.g. the text direction).
  static final ValueNotifier<int> changes = ValueNotifier<int>(0);

  /// Tests pin the "system" locale with this so results do not depend on the machine.
  static String? debugLocaleOverride;

  /// The language currently shown ('de', 'en', 'fr', … 'zh-TW').
  static String get language => _lang;
  static String get fallback => _fallback;
  static String get direction => _direction;
  static String get numberFormat => _numbers;
  static String get storeLanguage => _store;

  // Windows reports names such as "French_France" or "Chinese (Simplified)_China";
  // POSIX reports "fr_FR". Same table as the Python app's language_from_locale().
  static const List<(List<String>, String)> _localePrefixes = [
    (
      [
        'zh_tw', 'zh_hk', 'zh_mo', 'zh_hant', 'chinese (traditional)', 'chinese_taiwan', 'chinese_hong kong',
        'chinese (simplified)_hong kong',
      ],
      'zh-TW'
    ),
    (['zh', 'chinese'], 'zh-CN'),
    (['pt', 'portuguese'], 'pt-BR'),
    (['de', 'german'], 'de'),
    (['fr', 'french'], 'fr'),
    (['es', 'spanish'], 'es'),
    (['it', 'italian'], 'it'),
    (['nl', 'dutch'], 'nl'),
    (['pl', 'polish'], 'pl'),
    (['ru', 'russian'], 'ru'),
    (['uk', 'ukrainian'], 'uk'),
    (['tr', 'turkish'], 'tr'),
    (['ja', 'japanese'], 'ja'),
    (['ko', 'korean'], 'ko'),
    (['ar', 'arabic'], 'ar'),
    (['hi', 'hindi'], 'hi'),
    (['en', 'english'], 'en'),
  ];

  /// Maps a locale name ("fr_FR", "French_France", "zh-Hant-TW" …) to a UI language; '' if none fits.
  static String fromLocale(String name) {
    final code = name.trim().toLowerCase().replaceAll('-', '_');
    if (code.isEmpty) return '';
    bool isLetter(String c) => c.toLowerCase() != c.toUpperCase();
    for (final (prefixes, lang) in _localePrefixes) {
      for (final p in prefixes) {
        if (code.startsWith(p) && (code.length == p.length || !isLetter(code[p.length]))) return lang;
      }
    }
    return '';
  }

  /// Same rule as the Python app's `detect_language()`: the system language if the app has it, else English.
  static String detect([String? localeName]) {
    String code;
    try {
      code = localeName ?? debugLocaleOverride ?? Platform.localeName;
    } catch (_) {
      code = '';
    }
    final hit = fromLocale(code);
    return hit.isEmpty ? 'en' : hit;
  }

  /// Turns a stored code into a known one ('pt-br', 'zh_CN' → 'pt-BR', 'zh-CN'); '' if unknown.
  static String normalize(String code) {
    final c = code.trim().replaceAll('_', '-').toLowerCase();
    for (final k in languageNames.keys) {
      if (k.toLowerCase() == c) return k;
    }
    return '';
  }

  /// Applies the configured language. An empty or unknown code means "automatic".
  static void setLanguage(String configured, {String? localeName}) {
    final c = normalize(configured);
    _lang = c.isNotEmpty ? c : detect(localeName);
    changes.value++;
  }

  /// Applies the advanced options; unknown values fall back to the recommended default.
  static void setOptions({String? fallback, String? direction, String? numberFormat, String? storeLanguage}) {
    if (fallback != null) _fallback = fallbackChoices.contains(fallback) ? fallback : 'en';
    if (direction != null) _direction = directionChoices.contains(direction) ? direction : 'auto';
    if (numberFormat != null) _numbers = numberChoices.contains(numberFormat) ? numberFormat : 'auto';
    if (storeLanguage != null) _store = storeChoices.contains(storeLanguage) ? storeLanguage : 'auto';
    changes.value++;
  }

  /// Right-to-left for Arabic (option "Text direction").
  static bool get rtl => _direction == 'rtl' || (_direction == 'auto' && _lang == 'ar');
  static TextDirection get textDirection => rtl ? TextDirection.rtl : TextDirection.ltr;

  // Languages that write 1,5 instead of 1.5 (and 1.000 instead of 1,000) – same set as Python.
  static const Set<String> _decimalCommaLangs = {'de', 'fr', 'es', 'it', 'pt-BR', 'nl', 'pl', 'ru', 'uk', 'tr'};

  /// True when numbers are written as 1.234,5 (option "Number format").
  static bool get decimalComma =>
      _numbers == 'comma' || (_numbers == 'auto' && _decimalCommaLangs.contains(_lang));
  static String get decimalSeparator => decimalComma ? ',' : '.';
  static String get thousandsSeparator => decimalComma ? '.' : ',';

  // Steam's own language names for ?l= / store requests. Steam has no Hindi.
  static const Map<String, String> _steamLanguage = {
    'en': 'english', 'de': 'german', 'fr': 'french', 'es': 'spanish', 'it': 'italian',
    'pt-BR': 'brazilian', 'nl': 'dutch', 'pl': 'polish', 'ru': 'russian', 'uk': 'ukrainian',
    'tr': 'turkish', 'ja': 'japanese', 'zh-CN': 'schinese', 'zh-TW': 'tchinese',
    'ko': 'koreana', 'ar': 'arabic', 'hi': 'english',
  };

  /// Steam language for store data such as genre names (option "Steam store data"):
  /// auto = like the app (Hindi → English, Steam has no Hindi), english = always English.
  static String get steamLanguage => _store == 'english' ? 'english' : (_steamLanguage[_lang] ?? 'english');

  /// Text for [de] in [lang] (or the current language), with the fallback rule.
  static String lookup(String de, [String? lang]) {
    final l = lang ?? _lang;
    if (l == 'de') return de;
    final hit = tables[l]?[de];
    if (hit != null) return hit;
    if (_fallback == 'de') return de;
    return enTexts[de] ?? de;
  }

  // The template with the most fixed text goes first, so that
  // "Lokale Bibliothek ({0} Spiele)" wins over the general "{0} ({1} Spiele)".
  static final List<(RegExp, String)> _patterns = [
    for (final k in enTexts.keys.where((k) => k.contains('{0}')).toList()
      ..sort((a, b) => _fixedLength(b).compareTo(_fixedLength(a))))
      (_toRegExp(k), k),
  ];

  static int _fixedLength(String template) => template.replaceAll(RegExp(r'\{\d+\}'), '').length;

  static RegExp _toRegExp(String template) {
    final parts = template.split(RegExp(r'\{\d+\}'));
    return RegExp('^${parts.map(RegExp.escape).join('(.*?)')}\$', dotAll: true);
  }

  /// Translates text that was built (and possibly stored) in German at runtime,
  /// e.g. a package's status detail. Unknown text is returned unchanged.
  static String dynamic(String text) {
    if (_lang == 'de' || text.isEmpty) return text;
    if (enTexts.containsKey(text)) return lookup(text);
    for (final (re, key) in _patterns) {
      final m = re.firstMatch(text);
      if (m == null) continue;
      // Captured pieces can be German text themselves (e.g. a pause reason) – translate them too.
      final args = [for (var i = 1; i <= m.groupCount; i++) dynamic(m.group(i) ?? '')];
      return _fill(lookup(key), args);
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
  final text = L10n.lookup(de);
  return args.isEmpty ? text : L10n._fill(text, args);
}

/// Translates a runtime-built German text (see [L10n.dynamic]).
String trDyn(String text) => L10n.dynamic(text);
