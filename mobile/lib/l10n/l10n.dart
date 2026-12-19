import 'dart:ui' show PlatformDispatcher, Locale;

import 'strings.g.dart';

/// Texts in the phone's language (17 languages, English as fallback).
///
/// Placeholders are positional like on the PC: `%1$s`, `%2$d`; `%%` is a literal percent sign.
class L10n {
  static String _lang = 'en';
  static String get language => _lang;

  /// Picks the best language for [locale] (default: the phone's language).
  static void init([Locale? locale]) => _lang = pick(locale ?? PlatformDispatcher.instance.locale);

  static String pick(Locale l) {
    final lang = l.languageCode.toLowerCase();
    final country = (l.countryCode ?? '').toUpperCase();
    final script = (l.scriptCode ?? '').toLowerCase();
    if (lang == 'pt') return kLanguages.contains('pt-BR') ? 'pt-BR' : 'en';
    if (lang == 'zh') {
      final traditional = script == 'hant' || country == 'TW' || country == 'HK' || country == 'MO';
      final code = traditional ? 'zh-TW' : 'zh-CN';
      return kLanguages.contains(code) ? code : 'en';
    }
    return kLanguages.contains(lang) ? lang : 'en';
  }

  /// Fills `%1$s` / `%1$d` (and the short `%s` / `%d`) with [args].
  static String format(String text, [List<Object?> args = const []]) {
    var next = 0;
    return text.replaceAllMapped(RegExp(r'%(?:(\d+)\$)?([sd%])'), (m) {
      if (m.group(2) == '%') return '%';
      final idx = m.group(1) != null ? int.parse(m.group(1)!) - 1 : next++;
      return idx >= 0 && idx < args.length ? '${args[idx]}' : m.group(0)!;
    });
  }
}

/// `t('start')`, `t('lib_titles', [1532])`.
String t(String key, [List<Object?> args = const []]) {
  final text = kStrings[L10n.language]?[key] ?? kStrings['en']?[key] ?? key;
  return L10n.format(text, args);
}
