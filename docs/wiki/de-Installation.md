# Installation

## 1. Die richtige Datei wählen

Öffne [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) und lade die Datei für dein System (`X.Y.Z` ist die Version):

| System | Datei | Was es ist |
|---|---|---|
| Windows – beide Programme | `SteamIdleAutomation-vX.Y.Z-Windows-Setup.exe` | ein animierter Installer für beide Programme und beide Architekturen (x64/ARM64), anhaken, was du willst |
| Linux – beide Programme | `…-Linux-Setup.run` | ein Setup für beide Programme: `sh <Datei>`, Python, Flutter oder beide wählen; zeigt Neuinstallation oder Update; animiert, wählt x86_64 oder ARM64 selbst |
| macOS – beide Programme | `…-macOS-Setup.dmg` | beide Apps in einem Disk-Image: die gewünschte(n) nach *Programme* ziehen |
| Windows – Flutter | `…-Flutter-Dart-Setup.exe` / `…-Flutter-Dart-Portable.exe` | Installer / eine Datei, ohne Installation |
| Windows – Python | `…-Python-Tkinter-Setup.exe` / `…-Python-Tkinter-Portable.exe` | Installer / eine Datei, ohne Installation |
| Windows ARM64 (z. B. Snapdragon) | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` | Fenster nativ ARM64; der Steam-Teil läuft in Windows' x64-Emulation |
| macOS (Apple Silicon) | `…-Python-Tkinter-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` | nach *Programme* ziehen / entpacken und starten |
| Linux x86_64 / Steam Deck | `…-linux-amd64.deb`, `…-linux-x86_64.tar.gz`, `…-linux-x86_64-Portable.AppImage` | Paket / Archiv mit `install.sh` / eine Datei |
| Linux arm64 | dasselbe mit `arm64` | |
| Android | `…-Android.apk` | Handy-App, siehe [Handy-Fernbedienung](de-Phone-Remote) |
| iPhone | `…-iOS-unsigned.ipa` | mit Sideloadly installieren |
| Quellcode | `steam-idle-automation-….zip` | starten mit `start.bat` / `./start.sh` |
| Steam Deck | `…-Steam-Deck.zip` | Plugin für Decky Loader, nicht entpacken, siehe [Steam Deck](de-Phone-Remote#steam-deck-435) |

**Setup oder Portable?** Setup = wie jedes Programm installiert, mit Startmenü-Eintrag und Deinstallation. Portable = eine Datei, die du überall hinlegen kannst (auch USB-Stick); löschen und weg.

## 2. Installieren

- **Windows-Setup:** doppelklicken, die Windows-Frage (UAC) bestätigen, *Weiter* bis *Fertigstellen*. Ein neueres Setup später aktualisiert einfach: Lizenz- und Ordnerseite werden übersprungen, es zeigt nur *Desktop-Symbol behalten* (gesetzt, wenn das Symbol gerade auf dem Desktop liegt – Haken weg löscht das Symbol). Läuft das Programm, fragt das Setup zuerst und beendet es (sanft, nach 6 Sekunden hart).
- **Windows-Setup (animiert):** `…-Windows-Setup.exe` zeigt für jedes Programm, ob neu installiert oder aktualisiert wird, schließt ein laufendes Programm zuerst und kopiert mit einer Live-Dateiliste. Kann die Animation nicht starten (oder mit `/VERYSILENT`), läuft der klassische Assistent. Alle anderen Dateien der Tabelle – einzelne Setups, Portables, macOS, Linux – liegen in `…-All-Files.zip` auf der Release-Seite.
- **Aufgeräumte Release-Seite (3.9.4):** jede Plattform hat eine Zeile mit einem Kasten für Setup und einem für Portable. Neu ist je Plattform eine `…-Portable.zip` mit beiden Programmen. Mac- und iPhone-Dateien folgen nach dem Release.
- **Linux-Setup (.run):** `sh SteamIdleAutomation-vX.Y.Z-Linux-Setup.run`. Seit 4.0.3 eine Datei für x86_64 und ARM64 mit demselben animierten Fenster wie unter Windows. Ohne Desktop, oder wenn das Fenster nicht aufgeht, fragt ein einfaches Menü (`--classic` nimmt es immer). Es zeigt für jedes Programm Neuinstallation oder Update, fragt, welche(s) du willst (Fenster oder Textmenü), schließt ein laufendes Programm vorher und installiert in deinen Benutzerordner (kein `sudo`). Ohne Fragen: `--yes --all` (oder `--python` / `--flutter`).
- **Windows-Portable:** die `.exe` doppelklicken. SmartScreen warnt evtl. („unbekannter Herausgeber“) – *Weitere Informationen → Trotzdem ausführen*.
- **macOS:** `.dmg` öffnen, App nach *Programme* ziehen. Erster Start: Rechtsklick → **Öffnen** (die App ist nicht von Apple signiert). Oder im Terminal: `xattr -cr /Applications/SteamIdleAutomation.app`.
- **Linux .deb:** `sudo apt install ./SteamIdleAutomation-….deb`
- **Linux .tar.gz:** entpacken, dann `./install.sh` (kein `sudo` nötig).
- **Linux AppImage:** Datei per `chmod +x` ausführbar machen (oder *Eigenschaften → Ausführen erlauben*), dann doppelklicken.

## 3. Was du außerdem brauchst

- Den **Steam-Client**, gestartet und angemeldet (für Spielzeit und Achievements).
- Optional: einen **Steam-Web-API-Key** für exakte Cloud-Spielzeiten – siehe [Erste Schritte](de-Getting-Started).
- Das Programm nutzt **automatisch** Steams eigene `steamclient64.dll` (`steamclient.so` / `steamclient.dylib`) – es muss kein Spiel installiert sein. Die `steam_api64.dll` eines Spiels ist nur noch eine Debug-Option in den Einstellungen.

## Updates

Jedes Programm sucht beim Start nach einem neueren Release (abschaltbar: `check_updates`). Es zeigt zuerst die gemeinsamen Änderungen beider Programme, dann die eigenen, und lädt nur seine eigenen Dateien.

**Seit 3.6.8 – Update in Sekunden, ohne Installer:** Ein gefundenes Update wird im Hintergrund geladen (`…-Update.zip`, Einstellung `update_mode`). Dann erscheint **⟳ Jetzt aktualisieren**; ein Klick tauscht die Programmdateien aus und startet die App in wenigen Sekunden neu. Laufende Spielzeit- und Achievement-Spiele laufen weiter und werden von der neuen Version übernommen. Eine Portable-Kopie zieht beim ersten Update in einen Ordner `Steam Idle Automation (Python)` / `(Flutter)` daneben.

**Seit 3.9.3 – auch bei Installation für alle Benutzer (Programme):** Windows fragt einmal, ob das Programm Änderungen vornehmen darf; nach *Ja* läuft das Update genauso, ohne Setup und mit weiterlaufenden Spielen. Eine Kopie mit den Daten direkt neben dem Programm und eine Kopie aus dem Quellcode nutzen weiter das Setup bzw. die Download-Seite.

**4.2.0 – Automatische Updates wie auf dem Handy:** **Drei Stufen:** aus, nur laden und Bescheid sagen (wie bisher) oder von selbst installieren. Laufende Spiele laufen weiter; das Fenster ist ein paar Sekunden weg und kommt dort wieder, wo es war, oder bleibt versteckt, wenn es versteckt war. **Ein guter Moment:** Das Installieren von selbst wartet, bis du das Programm eine Weile nicht benutzt hast. Du kannst auch wählen: niemand am PC, kein Spiel läuft, nur direkt nach dem Start oder sofort, und nur zu bestimmten Uhrzeiten. Vorher kommt ein Hinweis mit *Später*, und eine Version, die nicht geklappt hat, wird nie von selbst noch einmal versucht. **Wann und wie oft gesucht wird:** von jeder Minute bis alle paar Monate, oder zu einer festen Uhrzeit an einem festen Tag. Bei kurzen Abständen wird nur die Nummer der neuesten Version gelesen, damit die Grenze von GitHub nicht erreicht wird. **Keine Windows-Abfrage mehr:** Ist das Programm für alle Benutzer installiert, kannst du Updates in den Einstellungen einmal erlauben. Eine Aufgabe der Windows-Aufgabenplanung macht dann nur eins: die neueste fertige Version dieses Programms von GitHub laden, prüfen und einsetzen. Du kannst die Erlaubnis jederzeit zurücknehmen, und das Programm selbst läuft weiter ohne Administratorrechte. **Ein letzter Klick:** Der Schritt auf 4.2.0 braucht dich noch. Alle Optionen stehen in `config.json` (`update_mode`, `update_check_*`, `update_install_when` und mehr).

**4.2.3 – Automatische Updates und Free Packages:** **Free Packages hält Updates nicht mehr auf:** Ein laufendes Free Packages galt auch dann als beschäftigt, wenn es nur auf das Ende der Steam-Pause wartete, und das dauert oft Stunden. Ein automatisches Update kam deshalb nie an die Reihe. Jetzt wird es in dieser Pause installiert; werden gerade Pakete geholt, wartet es höchstens zehn Minuten. **Es macht dort weiter, wo es war:** Nach dem Update läuft Free Packages von selbst weiter, mit dem Rest der Pause und der Zahl der schon geholten Pakete.

**4.2.4 – Free Packages nach einem Update:** **Geht auch ohne gespeicherte Anmeldung weiter:** War „Steam-Anmeldung merken“ aus, konnte Free Packages nach einem Update ausgeschaltet bleiben, weil zwei Teile des Programms die Anmeldung im selben Moment aus dem Mini-Browser lasen und sich dabei in die Quere kamen. Jetzt wartet einer auf den anderen. **Ein langsamer Start schadet nicht:** Die Flutter-App wartet, bis Bibliothek und Anmeldung da sind, statt Free Packages stillschweigend auszulassen.

**4.2.5 – Spielzeit wird nur einmal gezählt:** **Nach einem Update:** Spiele, die während eines Updates weiterlaufen, zeigen wieder die richtigen Stunden. Vorher konnte die schon gespielte Zeit doppelt zählen, sodass ein Spiel 29,5 Stunden anzeigte, obwohl es erst 22 hatte. Beendet wurden die Spiele immer zur richtigen Zeit, nur die Anzeige war falsch. In der Flutter-App betraf das nur Spiele, die bei 0 Stunden gestartet waren. **Nach Stopp oder Pause:** Ein Lauf wird nicht mehr auf Stunden aufgeschlagen, die Steam schon aktualisiert hat. Vorher galten solche Spiele als fertig und fehlten beim nächsten Start, bis das Programm neu gestartet wurde.

**4.2.6 – Eine zentrale Stelle für alle Ordner:** **Jeder Ordner an seinem eigenen Ort:** Einstellungen und Fortschritt, Caches, Store-Bilder, Spielstand-Sicherungen, Screenshots und Protokolle stehen in einer Übersicht. Jede Kategorie kann ihren eigenen Ort haben, oder alles kommt in einen Ordner. *Standard* holt jede einzelne jederzeit zurück. **Kopieren, vergleichen, erst dann löschen:** Neue Orte wählen und bestätigen. Das Programm kopiert jede Datei, vergleicht die Kopie mit dem Original und löscht das Original erst danach. Geht etwas schief, bleibt alles, wo es war. Für Einstellungen und Caches startet das Programm einmal neu; laufende Spiele laufen weiter. **Bereit für eine Neuinstallation:** Liegen im gewählten Ordner schon Einstellungen oder Caches des Programms, fragt es, ob es sie übernehmen oder beiseitelegen soll. So lassen sich Caches auf einem anderen Laufwerk nach einer Neuinstallation von Windows weiter nutzen.

**4.1.6 – Das Setup aktualisiert, während Spiele laufen:** **Spiele laufen weiter:** Du kannst ein neues Windows- oder Linux-Setup starten, während Spiele idlen. Das Programm gibt seine Spiele ab und schließt nur sein Fenster, das Setup tauscht die Dateien, und das Programm kommt von selbst in der neuen Version zurück und übernimmt die Spiele wieder. **Sicherer Rückweg:** Antwortet das Programm nicht oder sind zwei Fenster offen, fragt das Setup und beendet das Programm zuerst, wie bisher. Wird das Setup abgebrochen oder stürzt es ab, kommt das Programm trotzdem zurück. **Ab dem nächsten Update:** Das laufende Programm muss dafür 4.1.6 oder neuer sein. Der Schritt auf 4.1.6 per Setup beendet es ein letztes Mal.

**4.1.4 – Update-Fenster mit dem ganzen Änderungsprotokoll:** Kein leeres Update mehr: Ein neues Release steht 10 bis 30 Minuten früher auf GitHub als seine Windows-Dateien. In dieser Zeit konnte das Programm nur die Download-Seite anbieten. Jetzt nimmt es die neueste fertige Version, sagt, dass eine noch neuere gebaut wird, und schaut von selbst wieder nach. Großes Fenster mit allen Versionen: Zuerst stehen alle Versionen seit deiner, darunter die älteren, mit Suche. Es geht auch ohne Update auf (Einstellungen, „Änderungsprotokoll“). In deiner Sprache: Der Text kommt aus den übersetzten Änderungsprotokollen auf GitHub, auf Englisch, wo eine Übersetzung fehlt. Er liegt danach im Cache-Ordner und bleibt offline lesbar.

**4.2.8 – Updates melden sich (Push):** **Bescheid bekommen statt nachfragen:** neue Auswahl unter *Einstellungen → Updates → Während es läuft*: „Sobald eine Version erscheint (Push)“. Das Programm hält eine Leitung zum kostenlosen Dienst ntfy.sh offen und bekommt Bescheid, sobald eine Version fertig ist. Nachgesehen, geladen und geprüft wird weiter bei GitHub, und einmal am Tag schaut es selbst nach, falls eine Nachricht verloren ging. Aus, bis du es wählst, denn ntfy.sh sieht deine IP-Adresse. **Alle 5 Minuten heißt alle 5 Minuten:** die feste Uhrzeit mit Tag, Stunde und Minute ist weg. Wer sie gewählt hatte, bekommt jetzt den Abstand, der daneben eingestellt ist. **Nur was zählt:** das klassische Fenster blendet Update-Optionen aus, die bei deiner Auswahl nichts bewirken.

**4.2.9 – Das Fenster kommt so zurück, wie es war:** **Nach einem Update im minimierten Zustand:** War das Fenster minimiert, als sich ein Update installierte, kam es klein statt maximiert zurück. Das Programm merkt sich jetzt, wie das Fenster vor dem Minimieren aussah. **Verschoben oder versteckt:** Ein maximiertes Fenster, das mit Win + Umschalt + Pfeiltaste auf einen anderen Monitor verschoben wurde, öffnet sich beim nächsten Mal dort. Ein neben der Uhr verstecktes Fenster behält seinen letzten Platz.

**4.3.1 – Push-Meldungen aufs Handy:** **Kommt auch bei geschlossener Handy-App an:** Ein Spiel hat sein Ziel erreicht, alles ist fertig, etwas wurde gestoppt, neue Gratis-Pakete sind da. Die Meldung erreicht dich jetzt auch unterwegs, ohne dass die Handy-App läuft. **So geht es:** Apple erlaubt für Apps, die mit Sideloadly installiert wurden, keinen Push. Deshalb empfängt die kostenlose App *ntfy* (iPhone und Android) die Meldungen. Einschalten, den privaten Kanal einmal in ntfy eintragen, Test schicken. **Alarm, wenn der PC verstummt:** Hängt sich der PC auf oder verliert er Strom oder Internet, klingelt das Handy nach 30 Minuten (einstellbar). Der Alarm liegt auf dem Server bereit, und der PC schiebt ihn immer wieder nach hinten, solange er lebt. **Auch vom Handy aus:** Die Handy-Apps haben einen neuen Abschnitt, der Push einschaltet, den Kanal zeigt und kopiert und einen Test schickt. **Du entscheidest:** Standardmäßig aus, weil die Meldungen über den ntfy-Server laufen. Einstellbar sind unter anderem, was gemeldet wird, Ruhezeiten, Sammeln, Wichtigkeit, ein Tageslimit und ein eigener Server, auch im Server-Modus ohne Fenster.

**4.3.5 – Idle-Status auf dem Steam Deck:** **Direkt im Spielmodus:** Ein Plugin für Decky Loader zeigt im Schnellmenü (Taste …), was dein PC gerade macht: Spielzeit, Achievements, Gratis-Pakete, Restzeit und die laufenden Spiele. Es kann sie starten und stoppen und meldet sich, wenn etwas fertig ist. **Verschlüsselt wie die Handy-App:** dieselbe Prüfung des PC-Zertifikats und dieselben Einmal-Codes. Du vergleichst einmal den Fingerabdruck und tippst den 8-stelligen Code ein. **So wie du willst:** Was angezeigt wird, welche Meldungen kommen, wie oft nachgesehen wird und die Sprache sind einstellbar, mit empfohlenen Werten. **Noch nicht auf einem echten Steam Deck ausprobiert:** Getestet wurde gegen den echten Teil des PC-Programms und eine nachgestellte Steam-Oberfläche. Bitte melde, was auf deinem Deck nicht stimmt.

## Deinstallieren

Windows: *Einstellungen → Apps → Steam Idle Automation (…) → Deinstallieren*. Einstellungen und Fortschritt in `Dokumente/Steam Idle Automation` bleiben; lösche den Ordner von Hand, wenn alles weg soll.
