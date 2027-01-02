// Texts of the Setup window, in every language of the program (v3.6.3; before that German and English only).
//
// The texts themselves are in languages/<code>.json (area "setup"); packaging/languages.py writes them
// into texts.dart. The language follows the system, or `--lang <code>` from the Setup shell.

import 'package:flutter/widgets.dart' show Locale;

import 'texts.dart';

/// The language of ours that a name such as `pt_BR.UTF-8`, `zh-Hant-HK` or `de` means; English when there is none.
/// The same rule as in the program (src/steam_idle/i18n.py, language_from_locale).
String knownLanguage(String? name) {
  final wish = (name ?? '').trim().toLowerCase().replaceAll('-', '_');
  for (final (start, code) in setupLocales) {
    if (wish.startsWith(start) && !wish.substring(start.length).startsWith(RegExp('[a-z]'))) return code;
  }
  return 'en';
}

final _connected = RegExp('[\u0590-\u109f]');

/// Room between the letters of [text]. Arabic, Indic and Thai letters belong together and fall apart with it.
double letterRoom(String text, double wanted) => _connected.hasMatch(text) ? 0 : wanted;

class S {
  S(this.code);

  /// Code of the language, one of `languages.dart`.
  final String code;

  bool get rightToLeft => setupRightToLeft.contains(code);

  Locale get locale {
    final parts = code.split('-');
    return Locale(parts.first, parts.length > 1 ? parts.last : null);
  }

  /// CAPITAL letters; a Turkish i keeps its dot.
  String upper(String text) => (code == 'tr' ? text.replaceAll('i', 'İ') : text).toUpperCase();

  String _(String key, [Map<String, String> values = const {}]) {
    final text = setupTexts[code]?[key] ?? setupTexts['en']![key]!;
    return text.replaceAllMapped(RegExp(r'\{(\w+)\}'), (m) => values[m[1]] ?? m[0]!);
  }

  String get title => 'Steam Idle Automation';
  String get setupWord => _('setup_word');
  String get welcomeHeadline => _('welcome_headline');
  String get welcomeText => _('welcome_text');
  String get detected => _('detected');
  String get system => _('system');
  String get architecture => _('architecture');
  String get version => _('version');
  String get letsGo => _('lets_go');
  String get next => _('next');
  String get back => _('back');
  String get cancel => _('cancel');
  String get close => _('close');
  String get finish => _('finish');
  String get install => _('install');
  String get installNow => _('install_now');
  String get updateNow => _('update_now');
  String get scanning => _('scanning');

  String get chooseHeadline => _('choose_headline');
  String get chooseText => _('choose_text');
  String get programTag => _('program_tag');
  String get programBlurb => _('program_blurb');
  String get stateNew => _('state_new');
  String stateUpdate(String from, String to) => _('state_update', {'from': from, 'to': to});
  String stateSame(String v) => _('state_same', {'v': v});
  String stateNewer(String v) => _('state_newer', {'v': v});
  String get running => _('running');
  String get runningLive => _('running_live');
  String get keepGames => _('keep_games');
  String get keepGamesOn => _('keep_games_on');
  String get keepGamesOff => _('keep_games_off');
  String get desktopIcon => _('desktop_icon');
  String get desktopShort => _('desktop_short');
  String get desktopKept => _('desktop_kept');
  String get desktopRemoved => _('desktop_removed');
  String get desktopCreated => _('desktop_created');
  String get desktopNone => _('desktop_none');
  String get language => _('language');

  String get programLanguages => _('program_languages');
  String get programLanguagesHint => _('program_languages_hint');
  String languageCount(int n, int all) => _('language_count', {'n': '$n', 'all': '$all'});
  String get allLanguages => _('all_languages');
  String get noExtraLanguages => _('no_extra_languages');

  String get summaryHeadline => _('summary_headline');
  String get summaryText => _('summary_text');
  String get action => _('action');
  String get folder => _('folder');
  String get folderNew => _('folder_new');
  String get forWhom => _('for_whom');
  String get forMe => _('for_me');
  String get forAll => _('for_all');
  String get size => _('size');
  String get archLabel => _('arch_label');
  String archChange(String from, String to) => _('arch_change', {'from': from, 'to': to});
  String get settingsKept => _('settings_kept');

  String get installingHeadline => _('installing_headline');
  String get updatingHeadline => _('updating_headline');
  String get phaseWaiting => _('phase_waiting');
  String get phasePrepare => _('phase_prepare');
  String get phaseClose => _('phase_close');
  String get phaseHandover => _('phase_handover');
  String get phaseCopy => _('phase_copy');
  String get phaseRegister => _('phase_register');
  String get phaseDone => _('phase_done');
  String get phaseFailed => _('phase_failed');
  String filesCopied(int n) => _('files_copied', {'n': '$n'});
  String get adminPrompt => _('admin_prompt');

  String get doneHeadline => _('done_headline');
  String get doneText => _('done_text');
  String get doneRunning => _('done_running');
  String get failedHeadline => _('failed_headline');
  String failedText(String log, [String? reason]) {
    final file = _('failed_log', {'log': log});
    if (reason == null) return '$file\n\n${_('failed_again')}';
    return '$reason\n${_('failed_unchanged')}\n\n$file';
  }
  String get start => _('start');
  String get started => _('started');
  String get backAgain => _('back_again');
  String get installedOk => _('installed_ok');
  String get updatedOk => _('updated_ok');
  String get confirmCancel => _('confirm_cancel');
  String get yes => _('yes');
  String get no => _('no');
  String get riskTitle => _('risk_title');
  String get riskText => _('risk_text');
  String get riskNotValve => _('risk_not_valve');
  String get riskOk => _('risk_ok');
  String get stepWelcome => _('step_welcome');
  String get stepChoose => _('step_choose');
  String get stepSummary => _('step_summary');
  String get stepInstall => _('step_install');
  String get stepDone => _('step_done');
}
