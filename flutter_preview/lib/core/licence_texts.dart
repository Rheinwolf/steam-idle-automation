// GENERATED from src/steam_idle/i18n_licence.py (German) – v4.1.8 games without a licence.
// The texts are the keys of the l10n tables; named placeholders ({name}) are filled by licT().
// ignore_for_file: lines_longer_than_80_chars
import 'l10n.dart';

const Map<String, String> kLicenceDe = {
  'fam_hold_no_licence': 'Keine Lizenz',
  'lic_checked': '✔ geprüft (keine Lizenz)',
  'lic_tip_weekend': 'Keine Lizenz: Das Gratis-Wochenende endete am {date}. Das Spiel kommt von selbst zurück, sobald du es besitzt.',
  'lic_tip_refused': 'Keine Lizenz: Steam hat dieses Spiel am {date} abgelehnt. Gefragt wird wieder am {next} oder sobald du es besitzt.',
  'lic_log': '{count} Spiele ohne Lizenz bleiben außen vor: {names}',
  'licence_check': 'Spiele ohne Lizenz auslassen',
  'licence_check_hint': 'Nach einem Gratis-Wochenende, einer Rückgabe oder einer Leihgabe bleibt das Spiel in der Liste, aber Steam startet es nicht mehr. Solche Spiele gelten als geprüft, statt in jedem Lauf zu scheitern, und kommen von selbst zurück, sobald du sie besitzt.',
  'licence_retry_days': 'Bei Steam erneut nachfragen nach (Tage)',
  'lic_retry': '🔁 Bei Steam für dieses Spiel erneut nachfragen',
};

String licT(String key, [Map<String, Object?> args = const {}]) {
  var s = tr(kLicenceDe[key] ?? key);
  args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
  return s;
}
