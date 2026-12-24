// Texts of the Setup window (German and English, like the Inno Setups).
//
// The language follows the system (or `--lang de|en` from the Setup shell).

class S {
  S(this.de);

  /// True for German, false for English.
  final bool de;

  String _(String en, String german) => de ? german : en;

  String get title => 'Steam Idle Automation';
  String get setupWord => _('Setup', 'Einrichtung');
  String get welcomeHeadline => _('Ready when you are.', 'Bereit, wenn du es bist.');
  String get welcomeText => _(
    'This Setup installs or updates Steam Idle Automation. You choose which program you want: the main one (Python), the Flutter one, or both side by side.',
    'Dieses Setup installiert oder aktualisiert Steam Idle Automation. Du wählst, welches Programm du willst: das Hauptprogramm (Python), das mit Flutter oder beide nebeneinander.',
  );
  String get detected => _('Detected automatically', 'Automatisch erkannt');
  String get system => _('System', 'System');
  String get architecture => _('Architecture', 'Architektur');
  String get version => _('Version', 'Version');
  String get letsGo => _('Let\'s go', 'Los geht\'s');
  String get next => _('Next', 'Weiter');
  String get back => _('Back', 'Zurück');
  String get cancel => _('Cancel', 'Abbrechen');
  String get close => _('Close', 'Schließen');
  String get finish => _('Finish', 'Fertig');
  String get install => _('Install', 'Installieren');
  String get installNow => _('Install now', 'Jetzt installieren');
  String get updateNow => _('Update now', 'Jetzt aktualisieren');
  String get scanning => _('Looking at your PC …', 'Ich schaue mir deinen PC an …');

  String get chooseHeadline => _('Which programs?', 'Welche Programme?');
  String get chooseText => _(
    'Click a card to select or deselect it. Each program gets its own folder, shortcut, uninstaller and update check.',
    'Klicke eine Karte an, um sie an- oder abzuwählen. Jedes Programm bekommt eigenen Ordner, eigene Verknüpfung, eigenen Deinstaller und eigene Update-Prüfung.',
  );
  String get pythonName => 'Python / Tkinter';
  String get flutterName => 'Flutter / Dart';
  String get pythonTag => _('The main program', 'Das Hauptprogramm');
  String get flutterTag => _('Last version for the PC', 'Letzte Version für den PC');
  String get pythonBlurb => _(
    'Smooth window (Qt) with light and dark designs. All new features arrive here.',
    'Flüssiges Fenster (Qt) mit hellen und dunklen Designs. Alle Neuerungen landen hier.',
  );
  String get flutterBlurb => _(
    'The new program: modern design, themes, smooth animations.',
    'Das neue Programm: modernes Design, Themes, flüssige Animationen.',
  );
  String get stateNew => _('New installation', 'Neu installieren');
  String stateUpdate(String from, String to) => _('Update $from → $to', 'Update $from → $to');
  String stateSame(String v) => _('Reinstall $v', '$v neu installieren');
  String stateNewer(String v) => _('Installed: $v (newer)', 'Installiert: $v (neuer)');
  String get running => _('Running – will be closed briefly', 'Läuft – wird kurz beendet');
  String get runningLive => _('Running – games keep going', 'Läuft – Spiele laufen weiter');
  String get keepGames => _('Games keep running', 'Spiele laufen weiter');
  String get keepGamesOn => _('only the window restarts', 'nur das Fenster startet neu');
  String get keepGamesOff => _('they are stopped for the update', 'sie werden fürs Update gestoppt');
  String get notSelected => _('Will not be touched', 'Bleibt unverändert');
  String get desktopIcon => _('Shortcut on the desktop', 'Verknüpfung auf dem Desktop');
  String desktopIconFor(String app) => _('Desktop shortcut $app', 'Desktop-Verknüpfung $app');
  String get desktopShort => _('Desktop', 'Desktop');
  String get desktopKept => _('there – stays', 'vorhanden – bleibt erhalten');
  String get desktopRemoved => _('there – will be removed', 'vorhanden – wird entfernt');
  String get desktopCreated => _('will be created', 'wird angelegt');
  String get desktopNone => _('none', 'keine');
  String get language => _('Language', 'Sprache');
  String get nothingSelected => _('Select at least one program.', 'Wähle mindestens ein Programm.');

  String get summaryHeadline => _('Here is the plan', 'Das ist der Plan');
  String get summaryText => _(
    'Nothing has been changed yet. Check the details and start.',
    'Bisher wurde nichts verändert. Prüfe die Details und leg los.',
  );
  String get action => _('Action', 'Aktion');
  String get folder => _('Folder', 'Ordner');
  String get folderNew => _(
    'Chosen automatically (your user programs folder)',
    'Wird automatisch gewählt (Programme-Ordner deines Benutzers)',
  );
  String get forWhom => _('For', 'Für');
  String get forMe => _('Only me (no admin rights needed)', 'Nur mich (keine Admin-Rechte nötig)');
  String get forAll =>
      _('All users (Windows asks for admin rights)', 'Alle Benutzer (Windows fragt nach Admin-Rechten)');
  String get size => _('Setup size', 'Setup-Größe');
  String get archLabel => _('Build', 'Ausführung');
  String archChange(String from, String to) =>
      _('$from → $to (switches to the native build)', '$from → $to (wechselt auf die native Ausführung)');
  String get settingsKept => _(
    'Your settings, lists and progress are kept.',
    'Deine Einstellungen, Listen und dein Fortschritt bleiben erhalten.',
  );

  String get installingHeadline => _('Installing …', 'Installiere …');
  String get updatingHeadline => _('Updating …', 'Aktualisiere …');
  String get phaseWaiting => _('Waiting', 'Wartet');
  String get phasePrepare => _('Preparing', 'Vorbereiten');
  String get phaseClose => _('Closing the running program', 'Laufendes Programm wird beendet');
  String get phaseHandover => _('Games keep running, the window steps aside', 'Spiele laufen weiter, das Fenster macht Platz');
  String get phaseCopy => _('Copying files', 'Dateien werden kopiert');
  String get phaseRegister => _('Shortcuts & uninstaller', 'Verknüpfungen & Deinstaller');
  String get phaseDone => _('Done', 'Fertig');
  String get phaseFailed => _('Failed', 'Fehlgeschlagen');
  String filesCopied(int n) => de ? '$n Dateien kopiert' : '$n files copied';
  String get adminPrompt =>
      _('Windows may ask for admin rights now.', 'Windows fragt jetzt eventuell nach Admin-Rechten.');

  String get doneHeadline => _('All set!', 'Alles erledigt!');
  String get doneText =>
      _('Have fun idling. Start a program right away:', 'Viel Spaß beim Idlen. Starte ein Programm direkt:');
  String get failedHeadline => _('Not everything worked', 'Nicht alles hat geklappt');
  String failedText(String log) => _(
    'The details are in the log file:\n$log\n\nYou can simply start the Setup again.',
    'Die Details stehen in der Log-Datei:\n$log\n\nDu kannst das Setup einfach noch einmal starten.',
  );
  String get start => _('Start', 'Starten');
  String get started => _('Started', 'Gestartet');
  String get backAgain => _('Running again', 'Läuft wieder');
  String get installedOk => _('installed', 'installiert');
  String get updatedOk => _('updated', 'aktualisiert');
  String get confirmCancel => _('Really cancel the Setup?', 'Setup wirklich abbrechen?');
  String get yes => _('Yes', 'Ja');
  String get no => _('No', 'Nein');
  String get stepWelcome => _('Welcome', 'Willkommen');
  String get stepChoose => _('Programs', 'Programme');
  String get stepSummary => _('Check', 'Prüfen');
  String get stepInstall => _('Install', 'Installieren');
  String get stepDone => _('Done', 'Fertig');
}
