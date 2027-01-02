# Fahrplan

> 🌍 [English](../../ROADMAP.md) · **Deutsch** · [Français](../fr/ROADMAP.md) · [Español](../es/ROADMAP.md) · [Italiano](../it/ROADMAP.md) · [Português (BR)](../pt-BR/ROADMAP.md) · [Nederlands](../nl/ROADMAP.md) · [Polski](../pl/ROADMAP.md) · [Русский](../ru/ROADMAP.md) · [Українська](../uk/ROADMAP.md) · [Türkçe](../tr/ROADMAP.md) · [日本語](../ja/ROADMAP.md) · [简体中文](../zh-CN/ROADMAP.md) · [繁體中文](../zh-TW/ROADMAP.md) · [한국어](../ko/ROADMAP.md) · [العربية](../ar/ROADMAP.md) · [हिन्दी](../hi/ROADMAP.md) · [Bahasa Indonesia](../id/ROADMAP.md) · [Tiếng Việt](../vi/ROADMAP.md) · [ไทย](../th/ROADMAP.md) · [বাংলা](../bn/ROADMAP.md) · [اردو](../ur/ROADMAP.md) · [Español (Latinoamérica)](../es-419/ROADMAP.md) · [Português (Portugal)](../pt-PT/ROADMAP.md) · [Bahasa Melayu](../ms/ROADMAP.md) · [Čeština](../cs/ROADMAP.md) · [Magyar](../hu/ROADMAP.md) · [Română](../ro/ROADMAP.md) · [Svenska](../sv/ROADMAP.md) · [Ελληνικά](../el/ROADMAP.md) · [Български](../bg/ROADMAP.md) · [Dansk](../da/ROADMAP.md) · [Suomi](../fi/ROADMAP.md) · [Norsk bokmål](../nb/ROADMAP.md) · [Hrvatski](../hr/ROADMAP.md) · [Slovenčina](../sk/ROADMAP.md) · [Lietuvių](../lt/ROADMAP.md) · [Slovenščina](../sl/ROADMAP.md) · [Latviešu](../lv/ROADMAP.md) · [Eesti](../et/ROADMAP.md) · [Gaeilge](../ga/ROADMAP.md)

[← Zurück zur Startseite](README.md)

Jede Version mit dem, was sie gebracht hat. Die Einzelheiten stehen im [Änderungsprotokoll](CHANGELOG.md).

| Version | Inhalt | Status |
|---|---|---|
| 0.0.1 | Erster Commit: das Repository mit seiner README | ✅ |
| 0.0.2 | Projektgerüst, Lizenz, Dokumentation, Übersetzungen | ✅ |
| 0.0.3 | Fix: Release-Workflow für das SHA-256-Repository | ✅ |
| 0.0.4 | Hintergrund-Worker (`steam_api64.dll` per `ctypes`, mehrere SDK-Versionen, optionale Achievements) | ✅ |
| 0.0.5 | Tkinter-Oberfläche, Bibliothek laden, Filter, Warteschlange, Fortschrittsdatei, `start.bat` | ✅ |
| 0.0.6 | Modernes dunkles Design mit Live-Übersicht: laufende Spiele, Restzeit, Fortschrittsbalken | ✅ |
| 0.0.7 | Ziel-Spielzeit: jedes Spiel läuft nur bis knapp über das Ziel, die kürzesten zuerst | ✅ |
| 0.0.8 | Modus „Nur Achievements“: Achievements freischalten ohne Spielzeit zu sammeln | ✅ |
| 0.0.9 | Ganze Bibliothek: kostenlose Lizenzen, installierte Apps/Werkzeuge, eigene AppIDs, Filter, Fortschritt über die ganze Bibliothek | ✅ |
| 0.1.0 | Vollständige lokale Steam-Bibliothek (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), automatische `steam_api64.dll`-Suche, Portable- & Installer-`.exe` | ✅ |
| 0.1.1 | Fix: Windows-Release-Kurztest in GitHub Actions | ✅ |
| 0.1.2 | Fix: Achievements mit Steam-SDK-1.35–1.49-DLLs (über ISteamClient) | ✅ |
| 0.1.3 | Achievement-Tempo (Max. pro Spiel & Abstand in Sek.) und auswählbarer gemeinsamer Speicherort (`Dokumente\Steam Idle Automation`) | ✅ |
| 0.1.4 | Vollständige Achievements-Übersicht (`freigeschaltet / gesamt`, Fortschrittsbalken, offene & fertige Spiele, Live-Updates) | ✅ |
| 0.1.5 | Start-Knopf kennt den aktuellen Modus, Vorschau des Achievement-Tempos | ✅ |
| 0.1.6 | Eigenes `Spiele gleichzeitig` für Achievements (Standard 1), unabhängig von Spielzeit | ✅ |
| 0.1.7 | Optionaler API-Key (sofortiger Lokal-Modus + Vor-/Nachteile-Vergleich, Hybrid-Modus bleibt bei Key aktiv) | ✅ |
| 0.1.8 | Automatisches Aufräumen von Steam-Resten (leerer Shader-Cache & Registry bei nicht installierten Spielen), UI-Hinweis & Steam-Neustart per Klick | ✅ |
| 0.1.9 | **🎁 Free Packages & Automatik-Pipeline:** Detaillierte Suche & Filter (ALLE / ohne Demos / Achievements / SteamDB-Import) → Hinzufügen (50/Std.-Hintergrund-Loop) → Reload → Achievements → Spielzeit | ✅ |
| 0.2.0 | **🎁 Free-Packages-Live-Übersicht & Sortierung nach meisten Achievements:** 6-Spalten-Live-Tabelle mit Grund/Detail, `🏆 Meiste Achievements zuerst`, CookieJar-Fix, Session-Test & zuverlässige Cooldown-Erkennung | ✅ |
| 0.2.1 | **🎁 Free Packages unter Übersicht, aufgeräumte Einstellungen & Cooldown-Auto-Test:** Kompakte Übersicht & Filter als 3. Reiter unter Übersicht (`⏱` / `🏆` / `🎁`), Web-Session & Pipeline in den Einstellungen, einstellbarer 60-Sek.-Cooldown-Test & Neustart von vorne | ✅ |
| 0.2.2 | **Gemeinsamer 32-Slot-Pool, getrenntes Start/Stop, `0 = aus` / Endlos-Modus & Live-Stream für ALLE Free Packages + Cache:** Unabhängige Runner für Spielzeit, Achievements & Free Packages inkl. `32/32`-Warnung, Extras-Checkbox entfernt, Echtzeit-Stream & `free_cache.json` ohne `x/50`-Grenze | ✅ |
| 0.2.3 | **Lernende ETA in allen 3 Modi (`eta_stats.json`):** Restdauer & Fertig-Zeitpunkt für Spielzeit, Achievements & Free Packages (mit grober Startschätzung & mehrtägiger Rhythmus-Kalibrierung, die immer genauer wird) + Live-Scan-ETA | ✅ |
| 0.2.4 | **Virtualisierte Komplett-Listen (`VirtualTable`, 60 FPS für 66.000+ Einträge):** Altes 450-Zeilen-Limit entfernt – alle geladenen Free Packages inkl. `#`-Rangspalte & Live-Zeilenbereich scrollbar + virtualisierte Spielzeit-/Achievement-Tabelle & `packageinfo.vdf`-Cache | ✅ |
| 0.2.5 | **Auto-Aktualisierung (Start & im Lauf) + Standby-Modus:** Lädt beim Start immer frisch, aktualisiert im Lauf regelmäßig (Standard 3 Min.) sowie direkt nach Free-Packages-Claims und wartet nach Abschluss in **⏸ Standby** auf neue Spiele bis zum manuellen Stop | ✅ |
| 0.2.6 | **Ausfallsicherer 100-%-Free-Packages-Scanner:** Automatisches `HTTP 429`-Abwarten mit Live-Countdown & adaptivem Tempo sowie Auto-Retry bei `5xx` / Timeouts / `IncompleteRead` & leeren Zwischenseiten, damit Scans über 10.000–66.000+ Pakete ohne Abbruch bis 100 % durchlaufen | ✅ |
| 0.2.7 | **Zeilenmarkierung + Doppelklick auf Steam-Seite, Worker-UTF-8-Fix & 100-%-Scan:** Klick markiert ganze Zeile, Doppelklick (`Enter`) öffnet Steam-Store-Seite; `cp1252`-Crash im Worker behoben; deterministischer `Released_DESC`-Scan ohne ~30-%-Relevanz-Duplikate + nicht-blockierende Session-Warnung | ✅ |
| 0.2.8 | **Integrierter Steam-Mini-Browser-Login & automatische 24-Std.-Erneuerung (`steam_login.py`):** Ein-Klick-Button `🌐 Steam-Login` (Edge/Chrome/Brave) liest & prüft `sessionid` + `steamLoginSecure` automatisch ohne F12-DevTools + stille 24-Std.-Erneuerung im Hintergrund | ✅ |
| 0.2.9 | **Mini-Browser Windows-11-Edge-Fix:** Behebt vorzeitigen Abbruch durch Edges Compat-Layer-Relaunch (`--edge-skip-compat-layer-relaunch`), überwacht Fenster direkt per CDP, schließt sauber über `Browser.close` ohne Altprozesse und leitet auf Steam-Store-Startseite um | ✅ |
| 0.3.0 | **Einstellbares fortlaufendes Debug-Protokoll (`debug_log.py`):** 3 wählbare Stufen (**Aus** / **Nur Wichtiges** / **Komplett ALLES** inkl. `worker --debug`, HTTP/CDP/Pool/Crash-Hooks) in einer fortlaufenden `steam_idle.log` mit Leerzeilen-Trenner bei jedem Neustart, automatischer Geheimnis-Schwärzung & schneller **📜 Protokoll**-Toolbar | ✅ |
| 0.3.1 | **Cooldown-sicheres 3×-Auto-Überspringen & klickbare „Übersprungen“-Detail-Liste:** Überspringt einzelne nicht einlösbare / regional gesperrte Free Packages automatisch nach 3 bestätigten Einzel-Ablehnungen (mit rotierenden Cooldown-Probes), speichert alle Gründe in `claimed_free.json` und macht **`X übersprungen ↗`** unter **Hinzugefügt** anklickbar (Filter, Suche, Steam-Link & **↻ Erneut versuchen**) | ✅ |
| 0.3.2 | **Dauerhaft sichtbare, größere & kontrastreiche Scrollbalken:** 10-%-Mindesthöhe (`virtual_table.py`) auch bei 25.000–100.000+ Zeilen (nie wieder 1-px-Strich), breiter (~19 px) stahlblauer Steam-Stil mit Griff-Linien, vorrangige Rechts-Verankerung und dauerhafter Scrollbalken im **📜 Protokoll**-Tab | ✅ |
| 0.3.3 | **Rechtsklick-Kontextmenü zum manuellen Überspringen:** Rechtsklick auf jedes Paket in **🎁 Free Packages** bietet **⏭ Paket überspringen** (bzw. rückgängig), Steam-Link & ID-Kopie – wirkt sofort auch im laufenden Cooldown und steht als **👤 Manuell übersprungen** in **`X übersprungen ↗`** | ✅ |
| 0.3.4 | **Zufälliger Gesamtlisten-Kontrolltest gegen 3+ gesperrte Pakete in Folge:** Prüft vor einem Cooldown bei 3× `HTTP 500` bis zu 2 frische Zufallspakete aus dem gesamten Katalog (auch bei 10+ gesperrten Spielen ganz oben kein Hängenbleiben; Cooldown-Probes ebenfalls zufällig) | ✅ |
| 0.3.5 | Fehlgeschlagene Zufallstests springen an ihren alten Platz zurück (keine hängenden grünen Zeilen), klarere Tabellenfarben | ✅ |
| 0.3.6 | Wählbare Achievements-Reihenfolge (7 Modi + Live-Neumischen) | ✅ |
| 0.3.7 | Achievements-Tabelle entspricht 1:1 der Start-Warteschlange, Rechtsklick „erneut prüfen“ | ✅ |
| 0.3.8 | Plattformübergreifende stabile Version: Windows x64, macOS Apple Silicon, Linux x86_64 und ARM64 | ✅ |
| 0.3.9 | Dunkle Windows-Titelleiste, saubere Auswahllisten, Rechtsklick-Start/-Hinzufügen einzelner Einträge | ✅ |
| 0.4.0 | Free Packages schieben neue Spiele live in Spielzeit und Achievements | ✅ |
| 0.4.1 | Fix: Schließen eines maximierten Fensters klickt nicht mehr ins Fenster dahinter | ✅ |
| 0.4.2 | Neue Ausgabe: native Flutter/Dart-Desktop-App | ✅ |
| 0.4.3 | Flutter-Ausgabe: alle Funktionen der Python-App, dazu Regressionstests | ✅ |
| 0.4.4 | Flutter-Ausgabe: alle Einstellungen, Cover-Cache, vollständiges Debug-Protokoll und Windows-Installer | ✅ |
| 0.4.5 | Free Packages: Live-Statistik, Scan-Einstellungen direkt vor Ort, 8 Sortierungen | ✅ |
| 0.4.6 | Free-Packages-Liste repariert: Achievements, Sortierung, Pausengründe, Namen, AppID und Auswahl | ✅ |
| 0.4.7 | Flutter: Einstellungen, die nur gespeichert wurden, wirken jetzt wirklich, Sicherheitsfragen, „Liste zeigen“ und „Sitzung testen“ | ✅ |
| 0.4.8 | Flutter: Rechtsklick-Menüs, komplette Übersprungen-Liste, Erklärtexte, eigener Datenordner, Store-Scan-Reihenfolge | ✅ |
| 0.4.9 | Flutter-App auf Englisch und Deutsch mit Sprachumschalter | ✅ |
| 0.5.0 | Python-App: Reihenfolge der Free-Packages-Liste, Status-Reiter und klickbare Kacheln | ✅ |
| 0.5.1 | Spiele, die Steam ablehnt, werden im Achievements-Lauf übersprungen | ✅ |
| 0.5.2 | Getrennte Installer für Python und Flutter, richtige Versionsangaben | ✅ |
| 0.5.3 | Python/Tkinter und Flutter/Dart werden zwei eigenständige Programme | ✅ |
| 0.5.4 | Die ganze Bibliothek wird wieder gefunden (Steams neuer aufgeteilter appinfo-Cache) | ✅ |
| 0.5.5 | Spielzeit-Reihenfolge (wenigste Restzeit zuerst) und zuverlässiger Stopp am Ziel | ✅ |
| 0.5.6 | Eine Liste in Startreihenfolge, Achievements-Reiter, Flutter Portable als eine EXE | ✅ |
| 0.5.7 | 📱 Handy-Fernbedienung für beide Programme | ✅ |
| 0.5.8 | Kombi-Setup für beide Programme; jedes Setup ist auch der Updater | ✅ |
| 0.5.9 | Ein Suchfeld in jeder Tabellenspalte | ✅ |
| 0.6.0 | Steams echtes Limit für Gratis-Lizenzen, HTTP-403-Fix, alle 84 Ergebniscodes | ✅ |
| 0.6.1 | Portable-Versionen für Linux (AppImage) und macOS (ZIP) | ✅ |
| 0.6.2 | Eigene Spiele aus dem Steam-Konto, Vorabprüfung vor dem Hinzufügen, Ignorieren-/Wunschlisten-Filter | ✅ |
| 0.6.3 | Geschützte Achievements werden übersprungen, Rückerstattungsschutz | ✅ |
| 0.6.4 | Steam-Login-Cookies in der Windows-Anmeldeinformationsverwaltung | ✅ |
| 0.6.5 | 📱 Handy-App für Android und iPhone | ✅ |
| 0.6.6 | Free Packages: nur Gratis-Aktionen, Demos wirklich aus | ✅ |
| 0.6.7 | Achievement-Ansicht pro Spiel: einzelne Achievements freischalten oder sperren | ✅ |
| 0.6.8 | Natürliches Freischalten: häufigste zuerst, zufällige Pausen | ✅ |
| 0.6.9 | Wächter-Modus: holt zeitlich begrenzte Gratis-Aktionen automatisch | ✅ |
| 0.7.0 | Gratis-Lizenzen aufräumen | ✅ |
| 0.7.1 | Sammelkarten farmen | ✅ |
| 0.7.2 | Idlen pausiert, während du selbst spielst | ✅ |
| 0.7.3 | Nutzt Steams eigene steamclient64.dll | ✅ |
| 0.7.4 | Viele Steam-Keys auf einmal einlösen | ✅ |
| 0.7.5 | Wunschliste und Angebots-Alarm | ✅ |
| 0.7.6 | Speicherplatz und Installationen | ✅ |
| 0.7.7 | Verschlüsselte Handy-Fernbedienung (TLS mit Zertifikats-Pinning) | ✅ |
| 0.7.8 | Spielstand-Verwaltung | ✅ |
| 0.7.9 | Laufende Spiele zeigen den aktuellen Lauf nicht mehr doppelt | ✅ |
| 0.8.0 | Optionales Aufräumen der Bibliothek, klügeres Aufräumen der Gratis-Lizenzen | ✅ |
| 0.8.1 | Klügere mehrstufige Restzeit-Schätzung, die deinen Rhythmus lernt | ✅ |
| 0.8.2 | Zertifikate aus bewährten Bibliotheken (keine eigene Kryptografie) | ✅ |
| 0.8.3 | Idle-Ziel „Preis pro Stunde“ | ✅ |
| 0.8.4 | Geprüfte Updates, sicherere Handy-Fernbedienung, Code-Scan geprüft | ✅ |
| 0.8.5 | Statistik-Dashboard mit Kontowert | ✅ |
| 0.8.6 | Community-Standards, Vorlagen und ein Wiki in 17 Sprachen | ✅ |
| 0.8.7 | Vollständiges Wiki: 12 Seiten in 17 Sprachen | ✅ |
| 0.8.8 | Wiki vorerst zurückgenommen | ✅ |
| 0.8.9 | Free Packages laufen nach einem Internetausfall weiter | ✅ |
| 0.9.0 | Vollständiges Wiki: 12 Seiten in 17 Sprachen | ✅ |
| 0.9.1 | Autostart mit dem PC, Fortsetzen nach Neustart, Offline-Alarm am Handy | ✅ |
| 0.9.2 | DLC und Mods ohne ihr Basisspiel werden erkannt | ✅ |
| 0.9.3 | Kostenlose Basisspiele zuerst, kostenpflichtige übersprungen, „Übersprungene erneut versuchen“ repariert | ✅ |
| 0.9.4 | Geschützte Achievements erneut versuchen, Neu-laden-Dialog für Free Packages | ✅ |
| 0.9.5 | Free-Packages-Cache lesbar gespeichert (ein Eintrag pro Zeile) | ✅ |
| 0.9.6 | Geschützte Achievements erneut versuchen per Menü im eigenen Reiter | ✅ |
| 0.9.7 | Ehrliche Zähler beim Suchen, Dialoge öffnen sich über dem App-Fenster | ✅ |
| 0.9.8 | Ein klarer Grund für jede Store-Seite ohne Gratis-Lizenz | ✅ |
| 0.9.9 | Setup schließt das laufende Programm zuerst, behält die Desktop-Verknüpfung, Design-Alpha-Look | ✅ |
| 1.0.0 | Early Access wird erkannt, Steam entscheidet über das Aktivierungslimit | ✅ |
| 1.0.1 | Design-Alpha-Setup zeigt eine Live-Liste der kopierten Dateien | ✅ |
| 1.0.2 | Absturzsicheres Speichern in beiden Apps, Release-Sperre | ✅ |
| 1.0.3 | Pakete werden in der Reihenfolge der Liste hinzugefügt | ✅ |
| 1.0.4 | Jedes Release baut genau den Commit, der es gestartet hat | ✅ |
| 1.0.5 | Kein falsches „Sitzung abgelaufen“ an Steams Limit | ✅ |
| 1.0.6 | Einstellungsseite in bis zu drei Spalten auf breiten Bildschirmen | ✅ |
| 1.0.7 | Gesamt-Restzeit für alle drei Modi | ✅ |
| 1.0.8 | Kombiniertes Ziel, Ziel während des Laufs live ändern | ✅ |
| 1.0.9 | Achievement-Zählung wie im Steam-Profil (abschaltbar) | ✅ |
| 1.1.0 | 🤖 KI-Assistenten (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … können das Programm lesen und (optional) steuern | ✅ |
| 1.1.1 | „Claude Desktop verbinden“ findet den neuen Claude-Datenordner | ✅ |
| 1.1.2 | Läuft neben der Uhr weiter (Tray-Symbol mit Übersicht), merkt sich das Fenster | ✅ |
| 1.1.3 | Steam-Profil-Prüfung in den Einstellungen erklärt und neu startbar; Profil-Zahl korrigiert | ✅ |
| 1.1.4 | Fahrplan wieder vollständig, jedes Release wird ein GitHub-Deployment | ✅ |
| 1.1.5 | Windows-.exe mit eigenem Bootloader und Datei-Infos (Hersteller Rheinwolf), weniger Defender-Fehlalarme | ✅ |
| 1.1.6 | Jedes Release bekommt auch sein Package; alte Releases als Deployments nachgetragen | ✅ |
| 1.1.7 | Jede JSON-Datei lesbar und sortiert A–Z / 0–∞, neue Einträge an ihrem Platz | ✅ |
| 1.1.8 | Native Windows-ARM64-Downloads für beide Programme (Steam-Worker bleibt x64) | ✅ |
| 1.1.9 | Ganzen Steam-Katalog cachen (aktualisieren / neu erstellen) und eigener Cache-Ordner | ✅ |
| 1.2.0 | Katalog erfasst jede App (Demos, DLC, Mods …) mit Store-Angaben und Statistik-Fenster | ✅ |
| 1.2.1 | Ein gemeinsames Änderungsprotokoll: gemeinsame Änderungen nur einmal | ✅ |
| 1.2.2 | Handy-Kopplung mit Windows verschlüsselt, Einmal-Codes, PC wird wiedergefunden, eigenes TOTP-Passwort, App-Startbildschirm | ✅ |
| 1.2.3 | Flutter-Fix: Verschlüsseln alter Einstellungen blockiert config.json nicht mehr | ✅ |
| 1.2.4 | Ein animiertes Windows-Setup für beide Programme (x64/ARM64), Einzeldateien in einer ZIP | ✅ |
| 1.2.5 | Update in Sekunden ohne Installer: Download im Hintergrund, ein Klick, laufende Spiele laufen weiter | ✅ |
| 1.2.6 | Flutter-Programm auf Linux und macOS, je ein Setup für Linux (.run) und macOS (.dmg) | ✅ |
| 1.2.7 | Steam-Anmeldung übersteht Updates, Login-Fenster schließen klemmt den Knopf nicht mehr | ✅ |
| 1.2.8 | Steam-Profil-Prüfung umfasst wieder den ganzen Katalog (Zahlen zuerst, 429 bremst) | ✅ |
| 1.2.9 | Steams eigene steamclient64.dll ist überall Standard (Spiel-DLL = Debug-Option) | ✅ |
| 1.3.0 | Jedes Deployment nennt seine Version, keine Lücken mehr | ✅ |
| 1.3.1 | Alle Caches in einer SQLite-Datei (steam_cache.db), Cache-Verwaltung in den Einstellungen | ✅ |
| 1.3.2 | Vollständiges Windows-Release von 1.3.1 (Flutter-Tests auch unter Windows) | ✅ |
| 1.3.3 | Immer die neueste SQLite in beiden Programmen, Version in der Cache-Verwaltung | ✅ |
| 1.3.4 | Cache-Verwaltung live und korrekt, Free-Packages-Cache mit allen Arten | ✅ |
| 1.3.5 | Vorab-Windows-Setup für jeden Pull Request (vor dem Release testen) | ✅ |
| 1.3.6 | AES-256-Verschlüsselung aller Geheimnisse auf jedem System + Umzugspaket (Argon2id) | ✅ |
| 1.3.7 | Statistik- & Achievement-Editor (Werte ändern wie SAM/SGI, Sicherungen, 20 Optionen) | ✅ |
| 1.3.8 | Idle-Zeitpläne: wann jede Funktion laufen darf (Regeln, pro Funktion, Zeitraum) | ✅ |
| 1.3.9 | Spielstände außerhalb der Steam Cloud aus der Ludusavi-Datenbank | ✅ |
| 1.4.0 | Python-Oberfläche in 17 Sprachen, folgt der Systemsprache | ✅ |
| 1.4.1 | Savegame-Editor (JSON/INI/XML/plist/SQLite/Registry/Hex, Sicherung vor jeder Änderung, 22 Optionen) | ✅ |
| 1.4.2 | Native iPhone-App mit Liquid Glass (iOS 26), neue App-Symbole, 26 Design-Optionen | ✅ |
| 1.4.3 | Flutter-Oberfläche in 17 Sprachen, folgt der Systemsprache | ✅ |
| 1.4.4 | Fix: Python-Fenster fror bei „Update suchen“ ein | ✅ |
| 1.4.5 | Fix: Free Packages zeigt keine unveröffentlichten („Demnächst“) Spiele mehr | ✅ |
| 1.4.6 | Cache & Steam-Katalog an einem Platz, Profil-Prüfung fängt nicht mehr bei der Bibliothek neu an | ✅ |
| 1.4.7 | Eigener Reiter Spielstände: ganze Bibliothek durchsuchen, Spielstände mit einem Klick bearbeiten, sichern oder öffnen; Rechtsklick → Spielstand bearbeiten | ✅ |
| 1.4.8 | Fix: Mausrad scrollte das Fenster hinter einem Dialog mit | ✅ |
| 1.4.9 | Reiter Store-Suche: ganzer Steam-Katalog, Filter, Vorlagen, Bibliotheksspiele ausblenden | ✅ |
| 1.5.0 | Update-Fenster zeigt gemeinsame Änderungen; Ein-Klick-Update auch bei Installation für alle Benutzer | ✅ |
| 1.5.1 | Free Packages: Feinfilter nach Bewertung, Tags und Sprache, Playtests, Pause beim Spielen | ✅ |
| 1.5.2 | Idlen pausiert, während du auf einem anderen Gerät spielst (z. B. Steam Deck) | ✅ |
| 1.5.3 | Sammlungen füllen sich nach Regeln von selbst (Demos, 100 %, Genre, Tags, Bewertung …), mit Vorschau und Backup | ✅ |
| 1.5.4 | Freischalt-Tempo wie durchgespielt: Reihenfolge und Pausen aus weltweiten Quoten oder dem öffentlichen Profil eines Freundes | ✅ |
| 1.5.5 | Kommandozeile und Server-Modus ohne Fenster, dazu ein Docker-Image mit Steam | ✅ |
| 1.5.6 | KI-Assistenten auch im Flutter-Programm; echtes Claude-Plugin in jedem Release; Verbinden-Fenster mit Lampen | ✅ |
| 1.5.7 | Spielstände im Klartext, Cheat-Menü für 20 Spiele, Mods aus dem eigenen GitHub-Repository (nur Offline-Spiele) | ✅ |
| 1.5.8 | Neues Python-Fenster (Qt) mit Designs, Farbumlauf und flüssigem Scrollen; das klassische Fenster bleibt erreichbar | ✅ |
| 1.5.9 | Zwischen eigenen Steam-Konten ohne Passwort wechseln; jedes Konto mit eigenen Listen und Einstellungen | ✅ |
| 1.6.0 | Ein animiertes Setup für Linux: beide Programme, x86_64 und ARM64 in einer Datei | ✅ |
| 1.6.1 | Sammelkarten, Inventar und Community-Markt in einem Fenster: Preise, Edelstein-Werte, fehlende Karten, Verkaufen nur nach deinem Ja | ✅ |
| 1.6.2 | Helfer für Steam-Events: was der Sale gratis gibt, was noch offen ist, Termine und Erinnerungen; Entdeckungsliste auf Wunsch | ✅ |
| 1.6.3 | Screenshots verwalten (sichern, zurückholen, exportieren, hinzufügen) und Workshop-Dateien samt Resten deinstallierter Spiele | ✅ |
| 1.6.4 | Idle-Ziel „so lange, wie man zum Durchspielen braucht“ (IGDB oder eigene Zeiten) mit Spalte in der Bibliothek | ✅ |
| 1.6.5 | Schnellste 100 % in der Bibliothek, Anleitungssuche für jedes Achievement, Diagramm deiner Freischaltungen | ✅ |
| 1.6.6 | Freie Achievement-Plätze für Spielzeit nutzen | ✅ |
| 1.6.7 | Flutter-Programm: nach einem Update sofort bedienbar, laufende Spiele bleiben sichtbar, Fenster öffnet auf dem richtigen Monitor | ✅ |
| 1.6.8 | Fehlende Spielbilder von Steam und SteamGridDB, Bilder in der Python-Bibliotheksliste | ✅ |
| 1.6.9 | Steam-Familie: geliehene Spiele mit Besitzer und vorsichtige Regeln fürs Idlen | ✅ |
| 1.7.0 | Alle neuen Funktionen gemeinsam getestet: geteilte Plätze, kleine Fenster und deutsche Reste behoben | ✅ |
| 1.7.1 | Update-Fenster mit dem ganzen Änderungsprotokoll in deiner Sprache; unfertige Releases werden übersprungen | ✅ |
| 1.7.2 | Neues Fenster: flüssiges Scrollen, Filter ohne Wartezeit, Bilder vorab geladen; Spiele laufen beim Fensterwechsel weiter | ✅ |
| 1.7.3 | Das Setup aktualisiert, während Spiele laufen | ✅ |
| 1.7.4 | Auf Wunsch die Bilder des ganzen Steam-Stores im Voraus: Größe vorher gemessen, anhalten und weitermachen | ✅ |
| 1.7.5 | Spiele ohne Lizenz gelten als geprüft, statt ewig offen zu bleiben | ✅ |
| 1.7.6 | Zeilennummern ganz links in jeder Spieleliste, nur als Orientierung beim Scrollen | ✅ |
| 1.7.7 | Automatische Updates: aus, nur laden oder von selbst installieren, mit eigenen Suchzeiten und ohne Windows-Abfrage | ✅ |
| 1.7.8 | Store-Bilder laden wieder, nachdem Steam seinen Bild-Server umgezogen hat, und Fehler nennen den wahren Grund | ✅ |
| 1.7.9 | Das neue Fenster ist sortiert und kompakt: eigene Menüeinträge, zentrierte Einstellungen, Zoom für Listen und Fenster | ✅ |
| 1.8.0 | Automatische Updates warten nicht mehr auf Free Packages, das danach dort weitermacht, wo es war | ✅ |
| 1.8.1 | Free Packages läuft nach einem Update auch dann weiter, wenn die Steam-Anmeldung nicht gespeichert ist | ✅ |
| 1.8.2 | Spielzeit wird nur einmal gezählt: richtige Stunden nach Update, Stopp und Pause | ✅ |
| 1.8.3 | Alle Ordner in einer Übersicht: jeden an einen eigenen Ort verschieben, sicher kopiert und verglichen | ✅ |
| 1.8.4 | Neue Gratis-Pakete kommen live aus Steams Änderungsliste und stehen ganz vorn in der Schlange | ✅ |
| 1.8.5 | Updates können sich per Push melden, statt gesucht zu werden; die feste Such-Uhrzeit ist weg | ✅ |
| 1.8.6 | Nach einem Update kommt das Fenster maximiert und auf seinem Monitor zurück, auch wenn es minimiert war | ✅ |
| 1.8.7 | Das Symbol neben der Uhr ist da, solange das Programm läuft | ✅ |
| 1.8.8 | Push-Meldungen aufs Handy, auch bei geschlossener Handy-App, dazu ein Alarm, wenn der PC verstummt | ✅ |
| 1.8.9 | Karten-Markt: höchstes Kaufgebot, neue Preise für eigene Angebote, Booster-Packs herstellen und öffnen, Community-Anmeldung repariert | ✅ |
| 1.9.0 | Durchspielzeit, Steam Deck und ProtonDB in der Store-Suche und den Sammlungs-Regeln, Vorlagen „Gemeistert“ und „Abgebrochen“ | ✅ |
| 1.9.1 | Abzeichen zeigen, welche fehlenden Karten der Bot von SteamCardExchange auf Lager hat, mit Link (es werden keine Tauschangebote verschickt) | ✅ |
| 1.9.2 | Steam Deck: Ein Decky-Plugin zeigt den Idle-Status im Spielmodus und startet oder stoppt den PC | ✅ |
| 1.9.3 | Inventar als großer Reiter: filtern, schützen und alles verkaufen, was du nie nutzt | ✅ |
| 1.9.4 | Stolperdraht: Die App merkt selbst, wenn Steam keine Spielzeit zählt oder andere Stunden zeigt | ✅ |
| 1.9.5 | Ranglisten-Jäger auf der Statistikseite: Gesamtspielzeit, laufender Countdown zum nächsten Ziel, eigener Rang-Titel | ✅ |
| 1.9.6 | Jeden Morgen ein Bericht aufs Handy: Stunden, neue Gratis-Spiele, Achievements und Fehler seit gestern | ✅ |
| 1.9.7 | Ein Knopf stoppt alles, ein zweiter beendet zusätzlich das Programm richtig | ✅ |
| 1.9.8 | Jahresrückblick: die Personalakte deines PCs mit Stunden, Schichten und Arbeitszeugnis, nur aus aufgezeichneten Daten | ✅ |
| 1.9.9 | Meldung, wenn du selbst ein 33. Spiel startest; ein Idle-Spiel kann Platz machen | ✅ |
| 2.0.0 | Steam-Anmeldung erneuert sich rechtzeitig selbst; läuft sie doch ab, wartet nur Free Packages | ✅ |
| 2.0.1 | Ranglisten-Jäger auch im klassischen Fenster, überall dieselbe Gesamtspielzeit, das Steam-Limit in deiner Sprache erklärt | ✅ |
| 2.0.2 | Viel weniger Arbeitsspeicher: Der Steam-Katalog liegt nur noch einmal im RAM, auf Wunsch nur sein aktiver Teil | ✅ |
| 2.0.3 | Bei Steam übers Handy anmelden: Ein Tipp öffnet die Steam-App, Free Packages macht weiter | ✅ |
| 2.0.4 | Schnellerer Start des Python-Programms: erst Fenster, Übersicht und laufende Spiele, der Rest nacheinander | ✅ |
| 2.0.5 | iPhone-App: Jede Karte und jedes Spiel öffnet eine Seite, iOS-27-Design, Live-Aktivität, Widgets, Siri; dieselben Seiten auf Android | ✅ |
| 2.0.6 | iPhone-App heißt jetzt *Idle Remote*, Demo ohne PC, vorbereitet für TestFlight und AltStore PAL | ✅ |
| 2.0.7 | Flüssiges neues Fenster des Python-Programms: Designs, Seiten und Listen reagieren sofort, laufende Spiele sind grün | ✅ |
| 2.0.8 | Playlists mit bis zu 32 Lieblingsspielen, die laufen, bis du sie stoppst, und ein Modus nur für bezahlte Spiele | ✅ |
| 2.0.9 | PC-Beleuchtung (RGB): Tastatur, Maus und Lüfter zeigen den farbigen Umlauf des Fensters | ✅ |
| 2.1.0 | Spielzeit-Liste mit den Reitern Alle, Offen, Fertig und Übersprungen, immer live | ✅ |
| 2.1.1 | Store-Suche nach günstigen Spielepaketen mit Preis pro neuem Spiel, markierte Spiele kommen zusammen in den Steam-Warenkorb | ✅ |
| 2.1.2 | Steam Ladder im Ranglisten-Jäger: dein Platz in Welt, Region und Land und wen du als Nächstes überholst | ✅ |
| 2.1.3 | Ordner-Umzug: Balken läuft durchgehend; Pop-ups öffnen sich dort, wo das Programm ist; ganzes Änderungsprotokoll offline | ✅ |
| 2.1.4 | Ein Bilder-Bestand für alle Fenster; Spieleliste, Wunschliste, Inventar und Preise sind nach dem Start sofort da; alle Caches in einer Tabelle | ✅ |
| 2.1.5 | Alten Datenordner nach neuem Windows verbinden: wird erkannt und zusammengeführt, nichts wird überschrieben | ✅ |
| 2.1.6 | Handy-Fernbedienung unterwegs ohne VPN: über ein Postfach im eigenen kostenlosen Cloudflare-Konto; Tailscale bleibt als Option mit Schritt-für-Schritt-Hilfe | ✅ |
| 2.1.7 | Idle-Spiele machen von selbst Platz, wenn du ein Spiel startest, es bleibt bei 32; keine 33 Spiele nach einem Update | ✅ |
| 2.1.8 | Achievements werden während eines Laufs nur einmal gezählt; Spielzeit und Statuszeile passen zur offenen Ansicht; das klassische Fenster zeichnet ohne Ruckeln | ✅ |
| 2.1.9 | Paket-Katalog: jedes Paket auf Steam in der Cache-Datenbank, frisch gehalten durch Steams Änderungsliste | ✅ |
| 2.2.0 | Änderungsprotokoll: unfertige Versionen sind markiert, und jede ältere Version lässt sich zurückholen | ✅ |
| 2.2.1 | Tabelle im Achievements-Reiter: Bibliothek, Free Packages und alle Spiele auf Steam, jeweils mit dem, was das Steam-Profil zählt | ✅ |
| 2.2.2 | Handy-Fernbedienung: Die Adressliste sagt, was mit Cloudflare ist und ob es eingerichtet ist | ✅ |
| 2.2.3 | Handy-Fernbedienung: eine Karte für zu Hause und unterwegs, feste Adresse und Anzeige des aktuellen Wegs | ✅ |
| 2.2.4 | Handy-App: startet direkt beim Haupt-PC, die Übersicht ist abschaltbar, der Verbindungsweg wird angezeigt | ✅ |
| 2.2.5 | Neue README: Abzeichen, App-Symbol und Bilder | ✅ |
| 2.2.6 | Handy-App: Ping-Knopf mit den Millisekunden zum PC und zurück, Änderungsliste per Tipp auf die App-Version | ✅ |
| 2.2.7 | Geteilte Plätze: Das am weitesten vom Ziel entfernte Spiel pausiert, ein fast fertiges wartet nach einem Neustart nicht mehr | ✅ |
| 2.2.8 | Ein Fenster für das PC-Programm, das mit Qt; klassisches Fenster und Flutter-Programm für den PC bekommen ein Abschieds-Release | ✅ |
| 2.2.9 | Ein Programm für den PC, Teil 1: Das Flutter-Programm wird nicht mehr gebaut | ✅ |
| 2.3.0 | Ein Programm für den PC, Teil 2: Quellcode entfernt | ✅ |
| 2.3.1 | Ein Programm für den PC, Teil 3: Der Rest ist entfernt | ✅ |
| 2.3.2 | Ein Programm für den PC: Das Flutter-Programm ist nicht mehr dabei, die Handy-Apps bleiben | ✅ |
| 2.3.3 | Ping-Verlauf: Jede Messung wird auf dem PC gespeichert, in beiden Richtungen, und in der Handy-App angezeigt | ✅ |
| 2.3.4 | Neue Bilder in der README: Ein Programm für den PC | ✅ |
| 2.3.5 | Updates gut sichtbar: Knöpfe in der Titelleiste, Windows-Benachrichtigung mit Countdown und eine Karte, solange das Fenster weg ist | ✅ |
| 2.3.6 | Fehler aus dem Alltag: Dateien in Benutzung, von Steam abgelehnte Spiele und die Anmeldung am Markt | ✅ |
| 2.3.7 | Benachrichtigungen direkt aus der Handy-App, ohne ntfy: auf Android sofort, fürs iPhone vorbereitet | ✅ |
| 2.3.8 | Inventar dauerhaft gemerkt: Inhalt, Preise, Preisverlauf und auf Wunsch der ganze Steam-Markt | ✅ |
| 2.3.9 | Das Fenster friert beim Öffnen des Changelogs nicht mehr ein | ✅ |
| 2.4.0 | Verlauf je Gegenstand im Inventar: wie viele du hattest, was er gekostet hat und wann | ✅ |
| 2.4.1 | Es gibt nur noch zwei Namen: Desktop-App und Handy-App | ✅ |
| 2.4.2 | Das Fenster friert beim Laden des Inventars nicht mehr ein; der Steam-Markt sagt, worauf er wartet | ✅ |
| 2.4.3 | Alle Cache-Einstellungen der ganzen App stehen sortiert an einer Stelle in den Einstellungen | ✅ |
| 2.4.4 | Auf Wunsch der Preisverlauf aller Gegenstände auf dem Steam-Markt, und getrennte Abstände zum Aktualisieren für eigene Gegenstände und ganzen Markt | ✅ |
| 2.4.5 | Achievements eines fehlenden DLCs halten den Lauf nicht mehr auf, und das Programm zeigt, in welchem DLC der Rest steckt und was es kostet | ✅ |
| 2.4.6 | Free Packages sucht zu jedem Spiel die Gratis-DLCs und löst sie direkt danach ein | ✅ |
| 2.4.7 | Free Packages zählt wieder richtig: keine „noch nicht geladenen“ Pakete mehr, die längst in der Liste stehen | ✅ |
| 2.4.8 | Handy-App: das Protokoll als Mini-Terminal | ✅ |
| 2.4.9 | Ranglisten-Jäger: nur bezahlte Spiele vergleichen, Stunden live auf dem iPhone | ✅ |
| 2.5.0 | Android-App: von Grund auf neu im Pixel-Look | ✅ |
| 2.5.1 | Internet-Ausfall: Die Spiele laufen weiter, danach vergleicht die App mit Steam, und eine Info-Tafel auf dem Handy zeigt das Ergebnis | ✅ |
| 2.5.2 | Die Android-App aktualisiert sich selbst, direkt neben dem Changelog; die iPhone-App sagt, wenn es eine neue Version gibt | ✅ |
| 2.5.3 | Weniger Hänger: Free Packages, Inventar und Statistik halten das Fenster nicht mehr auf | ✅ |
| 2.5.4 | Freischalt-Tempo nach echten Profilen: mehrere Profile, Vorschau je Spiel, eigenes Profil je Spiel, ruhige Nächte | ✅ |
| 2.5.5 | Spielstände von Spielen, die nicht von Steam sind, und sicherere Sicherungen von Spielständen in der Windows-Registry | ✅ |
| 2.5.6 | Blitzstart: Das Fenster geht auf, sobald die Übersicht steht, die anderen Seiten folgen in einem ruhigen Moment | ✅ |
| 2.5.7 | Handys verwalten: Liste aller gekoppelten Handys, Rechte für jedes (nur lesen, steuern, Admin), einzeln abmelden | ✅ |
| 2.5.8 | Messenger zwischen PC und Handys: Einzel- und Gruppenchats, Ende-zu-Ende verschlüsselt | ✅ |
| 2.5.9 | Achievement-Sets mit Balken und eigenem Ziel; das Freischalten von Hand lässt Unerreichbares aus | ✅ |
| 2.6.0 | Meldungen an Discord, Telegram, Home Assistant oder eine eigene Adresse, je mit eigener Meldungsauswahl und Testknopf | ✅ |
| 2.6.1 | Eine Merkliste für Gegenstände auf dem Steam-Markt mit Preisalarm auf PC und Handy | ✅ |
| 2.6.2 | Kein seltener Absturz mehr, während das Fenster auf- oder zugeht | ✅ |
| 2.6.3 | iPhone-App: Der Messenger geht in der Demo und sagt Bescheid, wenn der Schlüsselbund zu ist | ✅ |
| 2.6.4 | Zeigt und meldet Gratis-Spiele bei Epic, GOG und Prime Gaming, mit Ablaufdatum und Link zur Laden-Seite | ✅ |
| 2.6.5 | Doppelte Sammelkarten eins zu eins mit Freunden tauschen | ✅ |
| 2.6.6 | Selbstzerstörungsmodus: die ganze Bibliothek gleichzeitig | ✅ |
| 2.6.7 | Behoben: Falsche Überschriften in den Einstellungen | ✅ |
| 2.6.8 | Jahresrückblick mit Seite „Steam Replay“: Steams eigene Zahlen neben denen der App | ✅ |
| 2.6.9 | Behoben: Selbstzerstörungsmodus auf dem Mac | ✅ |
| 2.7.0 | Behoben: Ein Eintrag in Taskleiste und Startmenü von Windows | ✅ |
| 2.7.1 | Behoben: Das Setup gibt nicht mehr wegen eines Programms auf, das längst beendet ist | ✅ |
| 2.7.2 | Handy von überall koppeln, über mobile Daten und mit VPN | ✅ |
| 2.7.3 | Das iPhone zeigt seinen eigenen Namen, und die gewählten Nachkommastellen gelten überall | ✅ |
| 2.7.4 | Das Protokoll am Handy ist live und so lang, wie du willst | ✅ |
| 2.7.5 | Android-App: zurück zu einer älteren Version, und ein neuer Name | ✅ |
| 2.7.6 | Gesamtspielzeit mit bis zu 20 Nachkommastellen, aufgeteilt bis zur Attosekunde | ✅ |
| 2.7.7 | Den Jahresrückblick gibt es jetzt auch am Handy | ✅ |
| 2.7.8 | Eine Browser-Erweiterung zeigt auf den Steam-Seiten, wie weit ein Spiel hier ist | ✅ |
| 2.7.9 | Der PC bleibt beim Idlen wach und kann schlafen gehen, wenn alles fertig ist | ✅ |
| 2.8.0 | Ein Würfel sucht aus deiner eigenen Bibliothek aus, was du heute spielst | ✅ |
| 2.8.1 | Ein Erscheinungskalender zeigt, wann die Spiele deiner Wunschliste herauskommen | ✅ |
| 2.8.2 | Handy-App: Android 7.0 erreicht GitHub wieder | ✅ |
| 2.8.3 | Handy-App: Das Protokoll bricht beim Laden nicht mehr ab | ✅ |
| 2.8.4 | Ranglisten-Jäger: schlichte Countdowns, ein zweites Ziel und die Gesamtzeit in Tagen | ✅ |
| 2.8.5 | Internet-Ausfälle abhaken, später nachsehen und alle IP-Adressen sehen | ✅ |
| 2.8.6 | Stolperdraht: wie viel fehlt, warum, und was hilft | ✅ |
| 2.8.7 | Handy-App: Android-Handys zeigen ihr Modell | ✅ |
| 2.8.8 | Ein Handy kann ein weiteres Handy koppeln | ✅ |
| 2.8.9 | Handy-Fernbedienung: alles auf einer übersichtlichen Seite, mit einem QR-Code | ✅ |
| 2.9.0 | Android-App: Demo ohne PC, bereit für Google Play | ✅ |
| 2.9.1 | Einrichtungsassistent: Schritt für Schritt durch die wichtigsten Einstellungen | ✅ |
| 2.9.2 | Ranglisten-Jäger: jeder nächste Platz, auch weit unter den Top 100 | ✅ |
| 2.9.3 | Handy-App: Lange Werte zerquetschen den Text nicht mehr | ✅ |
| 2.9.4 | Handy-Liste: Wie alt ist das Android-Sicherheitsupdate? | ✅ |
| 2.9.5 | Messenger: gleiche Einstellungen auf allen Geräten | ✅ |
| 2.9.6 | Benachrichtigungen: eine Meldung statt 29, und aufgeräumte Einstellungen | ✅ |
| 2.9.7 | Gleiche Einstellungen auf allen Geräten, nicht nur im Messenger | ✅ |
| 2.9.8 | Die Einstellungen des Programms auf dem Handy | ✅ |
| 2.9.9 | Handy-App: Die Demo mischt sich nicht mehr mit deinem echten PC | ✅ |
| 3.0.0 | Steam Ladder mit einem Tipp neu abfragen, am Handy und am PC | ✅ |
| 3.0.1 | Ranglisten-Jäger: Plätze und Stunden in einer Liste, Zahlenkarten ganz oben | ✅ |
| 3.0.2 | Selbstzerstörungsmodus: installierte Spiele in echt, und kein Handy darf ihn starten | ✅ |
| 3.0.3 | Gratis- und Kaufspiele nacheinander idlen, und du wählst die erste Liste | ✅ |
| 3.0.4 | Alle offenen Sammelkarten in einem Rutsch holen, mit Meldung, sobald eine Karte da ist | ✅ |
| 3.0.5 | Listen in jedem Modus gleich groß, und nur noch ganze Zeilen | ✅ |
| 3.0.6 | Eine Nummer für jede Änderung und eine Seite für Hilfe und Kontakt | ✅ |
| 3.0.7 | Kleine Feier, wenn deine Gesamtspielzeit ein Ziel erreicht, am PC und am Handy | ✅ |
| 3.0.8 | Aufholrechner für die Spielzeit-Rangliste eines Spiels | ✅ |
| 3.0.9 | Was das Idlen an Strom kostet | ✅ |
| 3.1.0 | Android: Widget für den Startbildschirm | ✅ |
| 3.1.1 | Sag deinem PC, was er tun soll: Sprachbefehle in der Handy-App | ✅ |
| 3.1.2 | Deine Spielzeit mit der deiner Steam-Freunde vergleichen | ✅ |
| 3.1.3 | iPhone: Das Widget zieht mit Android gleich | ✅ |
| 3.1.4 | Android- und iPhone-App auf demselben Stand | ✅ |
| 3.1.5 | Handy-Einstellungen neu geordnet, ab Werk überall gleich | ✅ |
| 3.1.6 | Ein Speichern-Knopf, statt alles sofort zu ändern | ✅ |
| 3.1.7 | Spielzeit aus Bausteinen, auf ihrer eigenen Seite | ✅ |
| 3.1.8 | Sicherheitsmeldungen geprüft und Lücken geschlossen | ✅ |
| 3.1.9 | Korrekturen für Spielzeit-Pläne und Handy-Apps | ✅ |
| 3.2.0 | Verlorene 100 %: fertige Spiele, die neue Achievements bekommen haben | ✅ |
| 3.2.1 | Spielzeit auch am Handy mit Freunden vergleichen | ✅ |
| 3.2.2 | Einzelne Spiele in allen Listen ausblenden | ✅ |
| 3.2.3 | Browser-Erweiterung: Preis und Tiefstpreis auf Shop-Seiten | ✅ |
| 3.2.4 | Neuigkeiten und Patchnotes deiner eigenen Spiele | ✅ |
| 3.2.5 | Das ganze Inventar im eigenen Tempo verkaufen | ✅ |
| 3.2.6 | Deine Achievements mit denen deiner Steam-Freunde vergleichen | ✅ |
| 3.2.7 | Fehlende Sammelkarten als Paket kaufen | ✅ |
| 3.2.8 | Korrekturen für Verkaufen, Freunde, Neuigkeiten und ausgeblendete Spiele | ✅ |
| 3.2.9 | Für Freunde unsichtbar | ✅ |
| 3.3.0 | Bezahlte Preise | ✅ |
| 3.3.1 | Kartenwächter | ✅ |
| 3.3.2 | Korrekturen für Kartenwächter, Stoppen und Kontowechsel | ✅ |
| 3.3.3 | Wunschpreise für deine Wunschliste | ✅ |
| 3.3.4 | Spielstände sichern sich von selbst | ✅ |
| 3.3.5 | Dein Steam-Level und der billigste Weg nach oben | ✅ |
| 3.3.6 | Sicherere Spielstände, Korrekturen für Wunschpreise und Steam-Level | ✅ |
| 3.3.7 | Der Steam-Check merkt, wenn Steam etwas umbaut | ✅ |
| 3.3.8 | Screenshots landen von selbst in deinem eigenen Ordner | ✅ |
| 3.3.9 | Sicherere Screenshot-Kopien und ein rücksichtsvollerer Steam-Check | ✅ |
| 3.4.0 | Welche Spiele weg können, wenn ein Laufwerk voll ist | ✅ |
| 3.4.1 | Ein Tagebuch, was du wirklich gespielt hast | ✅ |
| 3.4.2 | „Platz schaffen“ und „Spieltagebuch“ sagen dasselbe, und nichts geht ohne Nachfrage | ✅ |
| 3.4.3 | Ein Trophäenschrank mit deinen seltensten Achievements | ✅ |
| 3.4.4 | Den Stapel der Schande abarbeiten | ✅ |
| 3.4.5 | „Trophäenschrank“ füllt sich ohne Achievements-Modus, und „Stapel der Schande“ kennt dein echtes Tempo | ✅ |
| 3.4.6 | Steams Downloads im Blick | ✅ |
| 3.4.7 | Sehen, welche deiner Spiele es nicht mehr zu kaufen gibt | ✅ |
| 3.4.8 | Das Idlen kommt nach einem Download immer zurück, und „Alles stoppen“ erreicht jede Frage an Steam | ✅ |
| 3.4.9 | Sehen, welche DLCs deinen Spielen fehlen und was sie kosten | ✅ |
| 3.5.0 | Startoptionen aller Spiele sehen, ändern und zurückholen | ✅ |
| 3.5.1 | Startoptionen bleiben heil, Passwörter verborgen, und kein DLC fehlt mehr | ✅ |
| 3.5.2 | Wie viele Menschen deine Spiele gerade spielen | ✅ |
| 3.5.3 | Spielstände in der Steam-Cloud ansehen und auf den PC sichern | ✅ |
| 3.5.4 | Die Steam-Cloud wird wirklich kopiert, und die Spielerzahlen wissen, was üblich ist | ✅ |
| 3.5.5 | Eigene Notizen, Noten und Stand für jedes Spiel | ✅ |
| 3.5.6 | Deine Spiele aus anderen Läden, verglichen mit Steam | ✅ |
| 3.5.7 | Notizen werden nie überschrieben, und kein Launcher verliert seine Spiele | ✅ |
| 3.5.8 | Programme, die mit deinen Spielen starten und enden | ✅ |
| 3.5.9 | Workshop-Mods beobachten und sichern | ✅ |
| 3.6.0 | Jede Sprache ist eine eigene Datei | ✅ |
| 3.6.1 | Schrift nach Wahl: 60 dabei, über 1.800 weitere auf Klick | ✅ |
| 3.6.2 | Sprachen bleiben, abgesteckte Mods gelten nicht als weg, Programme starten zuverlässig | ✅ |
| 3.6.3 | Fünf neue Sprachen: Indonesisch, Vietnamesisch, Thai, Bengalisch und Urdu | ✅ |
| 3.6.4 | Browser-Erweiterung: Marktwerte auf den Seiten von Steam | ✅ |
| 3.6.5 | Sprachen und Schriften hängen nur noch an ihren Ordnern | ✅ |
| 3.6.6 | Der Schriften-Würfel: alle paar Minuten, Stunden, Tage, Wochen oder Monate eine andere Schrift | ✅ |
| 3.6.7 | Ein Spieleabend mit deinen Steam-Freunden | ✅ |
| 3.6.8 | Stille Updates behalten das Desktop-Symbol, ein gescheitertes Setup sagt es auch | ✅ |
| 3.6.9 | Drei Dialekte: Boarisch, Plattdüütsch und Schwyzerdütsch | ✅ |
| 3.7.0 | Der Spieleabend kennt neue Freunde, der Browser fragt gelassen, Dialekt-Systeme bekommen Deutsch | ✅ |
| 3.7.1 | Die ganze Handy-App in Echtzeit | ✅ |
| 3.7.2 | Beide Zeiten am Handy: für die jetzigen Spiele und mit allen Gratis-Paketen | ✅ |
| 3.7.3 | Steam-Anmeldung übers Handy geht wieder, mit Vorwarnung vor dem Ablaufen | ✅ |
| 3.7.4 | Eine neue Startseite auf GitHub, auf einen Blick lesbar | ✅ |
| 3.7.5 | Steam-Level und Sammelkarten finden deine Abzeichen wieder | ✅ |
| 3.7.6 | Jede Liste füllt das Fenster, egal wie groß es ist | ✅ |
| 3.7.7 | Vollbild mit sichtbarem Ausgang, und ein zweiter Start öffnet kein zweites Programm | ✅ |
| 3.7.8 | Ein neues Banner: ein Endlosknoten aus Stahldraht | ✅ |
| 3.7.9 | Die Badges auf der Startseite sind wieder geordnet | ✅ |
| 3.8.0 | Das Banner bewegt sich jetzt | ✅ |
| 3.8.1 | Dialekte ziehen von der Startseite ins Wiki um | ✅ |
| 3.8.2 | Neue Sprache: Spanisch (Lateinamerika) | ✅ |
| 3.8.3 | Ein abgelehntes Paket hält nicht mehr alle anderen Gratis-Pakete auf | ✅ |
| 3.8.4 | Du stellst ein, wie viele zufällige Pakete nach einer Ablehnung geprüft werden | ✅ |
| 3.8.5 | Zwölf Kleinigkeiten aus dem alten Fenster sind zurück | ✅ |
| 3.8.6 | Neue Sprache: Portugiesisch (Portugal) | ✅ |
| 3.8.7 | Neue Sprache: Malaiisch | ✅ |
| 3.8.8 | Neue Sprache: Tschechisch | ✅ |
| 3.8.9 | Neue Sprache: Ungarisch | ✅ |
| 3.9.0 | Neue Sprache: Rumänisch | ✅ |
| 3.9.1 | Neue Sprache: Schwedisch | ✅ |
| 3.9.2 | Neue Sprache: Griechisch | ✅ |
| 3.9.3 | Neue Sprache: Bulgarisch | ✅ |
| 3.9.4 | Das Fenster bleibt erreichbar, wenn Monitore aus- und angehen | ✅ |
| 3.9.5 | Neue Sprache: Dänisch | ✅ |
| 3.9.6 | Neue Sprache: Finnisch | ✅ |
| 3.9.7 | Neue Sprache: Norwegisch (Bokmål) | ✅ |
| 3.9.8 | Fehlende Karten kaufen: Der PC liest die Preise aller Sets ein | ✅ |
| 3.9.9 | Nur noch eine Live-Aktivität je PC auf dem iPhone | ✅ |
| 4.0.0 | Ein lebendiger Knoten auf der Übersicht und ein neues App-Symbol | ✅ |
| 4.0.1 | Fehlende Karten kaufen: angefangene Sets fertig machen und sehen, was das fürs Steam-Level bringt | ✅ |
| 4.0.2 | Die Handy-App meldet neue Versionen | ✅ |
| 4.0.3 | Beim Drehen des Handys geht nichts mehr verloren | ✅ |
| 4.0.4 | 404: Neuerungen nicht gefunden | ✅ |
| 4.0.5 | Das Programm friert nicht mehr ein | ✅ |
| 4.0.6 | Demos bleiben draußen und haben einen eigenen Haken | ✅ |
| 4.0.7 | Steam Ladder: ein Schalter für Patreons und die ganze Rangliste | ✅ |
| 4.0.8 | Neue Sprache: Kroatisch | ✅ |
| 4.0.9 | Neue Sprache: Slowakisch | ✅ |
| 4.1.0 | Neue Sprache: Litauisch | ✅ |
| 4.1.1 | Neue Sprache: Slowenisch | ✅ |
| 4.1.2 | Neue Sprache: Lettisch | ✅ |
| 4.1.3 | Neue Sprache: Estnisch | ✅ |
| 4.1.4 | Neue Sprache: Irisch | ✅ |
