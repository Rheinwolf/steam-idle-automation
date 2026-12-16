# Änderungsprotokoll

> 🌍 [English](../../../CHANGELOG.md) · Deutsch

Alle wichtigen Änderungen an diesem Projekt werden in dieser Datei dokumentiert. Das Format folgt [Keep a Changelog](https://keepachangelog.com/de/1.1.0/), und das Projekt verwendet [Semantic Versioning](https://semver.org/lang/de/).

## [2.7.2] – 2026-12-16

### Behoben – saubere Windows-Pakete, echte Trophäen-Zahlen und die richtige Versionsnummer
- **Python und Flutter überschreiben sich nicht mehr:** Beide Windows-Installer nutzten dieselbe AppId, denselben Ordner und denselben Verknüpfungsnamen. Wer den einen installierte, ersetzte den anderen, und die Verknüpfung konnte die falsche App starten. Die Python-Ausgabe hat jetzt eine eigene AppId, einen eigenen Ordner und die Verknüpfung *Steam Idle Automation (Python)*; die Flutter-Ausgabe installiert sich als *Steam Idle Automation (Flutter)* und räumt alte Python-Reste aus ihrem Ordner.
- **Klare Dateinamen:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` und `…-Python-Portable.exe`.
- **Trophäen-Zahlen laden für die ganze Bibliothek:** Die Flutter-App fragte Steam für jedes Spiel einzeln (rund 1.800 Anfragen gleichzeitig); Steam bremste die meisten aus, und diese Spiele blieben auf *offen (?)*. Jetzt fragt sie wie die Python-App 100 Spiele pro Anfrage ab, wiederholt gebremste Anfragen mit Pause, und Spiele ohne Achievements (Dedicated Server, Tools) werden als solche erkannt.
- **Richtige Version überall:** Fenstertitel und Seitenleiste zeigten fest *v2.2* / *v2.3*; die Version kommt jetzt aus einer einzigen Stelle.
- **Tests:** 2 neue Flutter-Tests (`ach_counts_test.dart`), insgesamt 43.

## [2.7.1] – 2026-12-16

### Behoben – Achievements-Durchlauf blieb an einem Spiel hängen, das Steam ablehnt
- Lehnt Steam den Start eines Spiels für Achievements ab (z. B. *SteamAPI_InitFlat failed (code=1)*), versucht die Flutter-App dieses Spiel nicht mehr endlos erneut. Es wird für den Rest des Durchlaufs übersprungen, die Warteschlange geht zum nächsten Spiel weiter, und eine verständliche Meldung nennt die üblichen Gründe (Spiel gerade geöffnet, nur über Family Sharing geliehen oder Lizenz nicht vorhanden).

## [2.7.0] – 2026-12-15

### Neu – Python-App: Listen-Sortierung, Status-Reiter und klickbare Kacheln bei Free Packages
- **Listen-Sortierung** mit denselben 8 Möglichkeiten wie in der Flutter-App: Achievements (meiste/wenigste zuerst), Name A–Z / Z–A, AppID (neueste/älteste zuerst), Status und Zufall. Sie sortiert nur das schon Geladene um – kein neuer Store-Scan.
- **Status-Reiter** über der Free-Packages-Tabelle: *Alle*, *Offen*, *Hinzugefügt* und *Übersprungen*, jeweils mit Anzahl.
- **Klickbare Kacheln:** *Treffer* zeigt alle, *Hinzugefügt* springt zu den hinzugefügten, *Restzeit* zu den offenen.
- **Eigene Store-Scan-Reihenfolge** (Relevanz, Neueste, Beste Bewertungen), gespeichert als `free_store_sort_by`. Alte Einstellungen werden automatisch übernommen, damit beide Apps `free_sort_by` gleich verstehen (Listen-Sortierung).
- **Speichern behält Einstellungen der anderen App:** Die Python-App wirft beim Speichern der `config.json` keine Schlüssel mehr weg, die nur die Flutter-App kennt.
- **Tests:** 8 neue Tests (`test_free_view.py`), insgesamt 154 Python-Tests.

## [2.6.0] – 2026-12-15

### Neu – Flutter-App auf Englisch und Deutsch mit Sprachwahl
- **Sprachwahl** unter Einstellungen › Themes: *Automatisch (System)*, *Deutsch* oder *English*. Die Umstellung wirkt sofort ohne Neustart und wird als `language` in der `config.json` gespeichert (gleicher Schlüssel wie in der Python-App).
- **Automatisch** richtet sich wie in der Python-App nach der Systemsprache: deutsches System → Deutsch, jede andere Sprache → Englisch.
- **Alles übersetzt:** rund 430 Texte – Menüs, Knöpfe, Tabellen, Dialoge, Meldungen, Statuszeilen, Erklärtexte und das Fenster Vorteile & Nachteile. Auch auf Deutsch gespeicherte Paket-Status und die Live-Meldungen des Store-Scans erscheinen in der gewählten Sprache.
- **Tests:** 6 neue Tests (`l10n_test.dart`), darunter die ganze App auf Englisch über alle Tabs ohne Layout-Überläufe und das Zurückschalten auf Deutsch in den Einstellungen.

## [2.5.0] – 2026-12-15

### Neu – Flutter: Rechtsklick-Menüs, vollständige Übersprungen-Liste, Erklärtexte, eigener Datenordner & Store-Reihenfolge
- **Rechtsklick-Menüs** in den Tabellen Spielzeit, Achievements und Free Packages: jetzt idlen / stoppen, Achievements jetzt freischalten (mit Sicherheitsabfrage), wieder einreihen, jetzt hinzufügen, überspringen / nicht mehr überspringen, Steam-Seite öffnen, AppID/SubID kopieren.
- **Übersprungen-Liste wie in der Python-App:** Kategorien (manuell, abgelehnt, Basisspiel fehlt, keine freie SubID, bereits vorhanden), Suche nach Name/AppID/SubID, Steam-Seite öffnen, entsperren und **Alle Abgelehnten erneut versuchen**.
- **Erklärtexte:** aktiver Bibliotheks-Modus (API-Key oder lokal), Fenster **Vorteile & Nachteile** beider Modi, Live-Text zum Spielzeit-Modus (Ziel / pro Durchgang / endlos) und Tempo-Vorschau für Achievements.
- **Eigener Datenordner:** die Wahl des Speicherorts (Dokumente, AppData, Portable, **eigener Ordner**) wirkt jetzt wirklich und wird mit der Python-App geteilt (`location.json`). Beim Wechsel werden Konfiguration, Fortschritt, Free-Packages-Verlauf und Cache in den neuen Ordner kopiert; die Originale bleiben.
- **Store-Scan:** eigene Reihenfolge (Relevanz, Neueste, Beste Bewertungen) und optionaler Store-Suchbegriff (`free_search_term`, gleicher Schlüssel wie in der Python-App).
- **Tests:** 8 neue Tests (`stage2_test.dart`) plus Oberflächen-Prüfungen für Rechtsklick-Menü, Übersprungen-Liste und Vorteile-&-Nachteile-Fenster.

## [2.4.0] – 2026-12-15

### Behoben – Flutter: Einstellungen, die nur gespeichert wurden, wirken jetzt wirklich (Pipeline, Batch, Pausen, Standby, Auto-Refresh, Bereinigung) + Sicherheitsabfragen, „Liste anzeigen“ & „Session prüfen“
- **Spielzeit-Warteschlange läuft weiter:** Sind Spiele fertig, starten automatisch die nächsten aus der Warteschlange, bis alles erledigt ist (vorher konnte der Lauf nach der ersten Runde stehen bleiben). Spiele, die das Ziel schon erreicht haben, werden als fertig markiert statt endlos zu laufen.
- **„Standby / Auf neue Spiele warten“** wird jetzt beachtet: an = wartet auf neue Spiele, aus = der Lauf endet, wenn alles fertig ist.
- **Auto-Refresh (Min.)** lädt während eines Laufs die Steam-Bibliothek im Hintergrund neu; neue Spiele kommen in die Warteschlange, laufende Spiele werden nie unterbrochen (auch nicht beim Speichern der Einstellungen während eines Laufs).
- **Steam-Reste automatisch bereinigen** läuft jetzt nach dem Ende eines Spielzeit- oder Achievement-Laufs.
- **Free-Packages-Pipeline:** Claimen → Neu laden → Achievements → Spielzeit → Endlos-Schleife folgt jetzt den 5 Pipeline-Schaltern; **Batch-Größe** (0 = ohne Pause), **Pause zwischen Anfragen** und **Cooldown (Min.)** werden statt fester Werte benutzt; die Infozeile zeigt Grund und Countdown zwischen den Runden.
- **Sicherheitsabfragen** vor dem Freischalten von Achievements, dem Zurücksetzen des Fortschritts, dem Steam-Neustart und dem Schließen der App, während Spiele laufen.
- **„Liste anzeigen“** (Reiter Spielzeit und Achievements) zeigt alle offenen Spiele mit Spielzeit/Laufzeit bzw. offenen Achievements und der geschätzten Gesamtdauer.
- **„Session prüfen“** in den Free-Packages-Einstellungen testet, ob die Steam-Login-Cookies noch gültig sind.
- **Tests:** 10 neue Tests (`run_control_test.dart`) plus Oberflächen-Prüfungen für Listenfenster und Sicherheitsabfrage.

## [2.3.1] – 2026-12-15

### Behoben – Free-Packages-Liste: Achievements, Sortierung, Pausengrund, Namen, AppID & Markierung
- **Achievement-Zahlen statt Striche (`free_packages.dart`, `main.dart`):** Unbekannte Zahlen werden automatisch im Hintergrund nachgeladen – mit API-Key über die schnelle Sammelabfrage, ohne Key über Steams öffentliche Einzelabfrage. Spiele, zu denen Steam nicht antwortet, werden erneut geprüft statt als falsche `0` gespeichert. `…` = lädt noch, `—` = wirklich keine Achievements.
- **Sortierung funktioniert strikt:** Alle 8 Sortierungen sortieren jetzt genau wie gewählt (kein verstecktes „Offene zuerst“); Namen ohne Groß-/Kleinschreibung und ohne führende Anführungszeichen/Symbole; unbekannte Zahlen immer ans Ende.
- **Pausengrund:** Die Infozeile über der Liste erklärt jetzt, warum der Store-Scan (Rate-Limit HTTP 429, Server- oder Netzwerkfehler) oder Auto-Claim (Steams Limit von ca. 50 neuen Gratis-Lizenzen pro Stunde, abgelaufener Login) pausiert – mit Live-Countdown.
- **Saubere Spielnamen:** HTML-Kürzel wie `&amp;`, `&quot;` und `&#39;` werden umgewandelt und einmalig in `free_cache.json` repariert.
- **AppID-Spalte & Markierung:** Neue Spalte AppID (SubID als Tooltip); ein Klick markiert eine Zeile sofort, Doppelklick öffnet die Steam-Store-Seite, ein Klick auf Seitenleiste, obere Leiste oder Einstellungen hebt die Markierung auf.
- **CI:** Flutter-Tests laufen jetzt auch bei jedem Pull Request (Zeilenenden der Flutter-Quellen wieder auf LF).

## [2.3.0] – 2026-12-15

### Neu – Free Packages Live-Statistik, Scan-Filter direkt über der Liste & 8 Sortieroptionen
- **Scan-Einstellungen & Presets direkt über der Free-Packages-Liste (`main.dart`, `free_packages.dart`):** Alle 4 Presets (**Alle (ALLE)**, **Ohne Demos**, **Ohne Demos + Ach.**, **Nur Spiele + Ach.**), alle 6 Typ-Filter (**Spiele**, **Demos**, **DLCs**, **Software**, **Soundtracks**, **Mods**) und die 3 Feature-Filter (**Nur Achievements**, **Nur Sammelkarten**, **Besessene ausblenden**) sitzen jetzt einklappbar direkt über der Liste, werden live gespeichert und direkt als Steam-Store-Scan-Parameter (`category1`/`category2`/`sort_by`/`term`) genutzt.
- **Live-Statistik & Gesamtübersicht:** Klickbare KPI-Karten für **Geladen** (inkl. sichtbar & Live-Scan-Seite), **Offen**, **Hinzugefügt** (Gesamt + Session ⚡), **Übersprungen** (öffnet Details + Unskip) und adaptive **ETA** – ergänzt durch einen kompakten Übersichts-Fortschrittsbalken (`%` + aktive Phase) sowie Status-Filter-Tabs (`Alle`, `Offen`, `Hinzugefügt`, `Überspr.`).
- **8 Sortieroptionen & Zeilenmarkierung:** Live-Sortierung direkt über der Liste (**Meiste Achievements**, **Wenigste Achievements**, **Name A–Z**, **Name Z–A**, **Neueste AppID ↓**, **Älteste AppID ↑**, **Status (Offen zuerst)**, **Zufällig** + 🔀 Shuffle), gespeichert in `free_sort_by` und live auf Tabelle & Auto-Claim angewendet.

## [2.2.0] – 2026-12-15

### Neu – Bilder-Cache in Dokumente, kompletter Debug-Log, ALLE Einstellungen & Flutter-Windows-Installer
- **Dauerhafter Bilder-Cache in `Documents/Steam Idle Automation/cover_cache/` (`cover_cache.dart`):** 3 wählbare Modi (**Aus (nur RAM)** · **Nur eigene Spiele** · **Komplett für alle inkl. Free Packages**), Live-Statistik (Dateien & MB), **🔄 Bilder-Cache erneuern** (lädt hängende/fehlgeschlagene Cover sofort neu), **Bilder-Cache leeren** & **Paket-Cache leeren**.
- **Kompletter 3-Stufen-Debug-Log (`debug_log.dart`):** Globale Flutter/Dart-Crash-Hooks mit automatischer Geheimnis-Schwärzung, sichere Settings-Zusammenfassung im Session-Header bei **Alles (Debug)**, Live-Checkbox **DEBUG im Fenster**, **📂 Ordner öffnen**, **📋 Kopieren** & durchgängige Debug-Traces in allen Modulen.
- **100 % aller Einstellungen der alten App übernommen:** Steam-Pfad, Test-AppID + **🧪 Test starten**, Speicherort, Bibliotheks-Typfilter, Extra-AppIDs, Namensfilter, Excluded, Auto-Refresh, alle 9 Free-Packages-Filter, Batch/Cooldown/Probe/Delay/Auto-Skip, Cookies & alle 5 Pipeline-Stufen – plus offizielles App-Icon, **Flutter Windows-Installer (`flutter-setup.exe`)** & automatischer CI-Release-Build.

## [2.1.0] – 2026-12-15

### 100 % Feature-Parität & vollständige Regression-Testsuite für Flutter + Dart
- **Unabhängiges Start/Stop + ⏸ Standby + 32-Slot-Pool-Warnung (`scheduler.dart`, `main.dart`):** Behoben, dass Stoppen von Achievements laufende Spielzeit-Worker beenden konnte (`stopOwner('idle' | 'achievements')`), inkl. automatischem **⏸ Standby** mit 2,5-s-Lizenz-Aufwachen bei Echtzeit-Übergabe und 32/32-Pool-Warnung.
- **Voller lokaler Steam-VDF-Support ohne API-Key (`vdf_reader.dart`):** Binärer `appinfo.vdf`-Parser (v27/v28/v29 inkl. String-Table) für echte Spielnamen & Typfilter, `loginusers.vdf` Auto-SteamID64 und `localconfig.vdf` lokale Spielzeiten.
- **Alle 7 Achievement-Sortierungen + `✔ geprüft` + Pacing & Persistenz:** Inkl. **🔀 Neu mischen**, echtem `_achSlots`-Parallelbetrieb, **↻ Erneut prüfen**, einstellbarem `achievements_max`, `achievements_delay_seconds`, `excluded`-Liste sowie `done.json`/`achievements_done.json`-Speicherung + Reset.
- **Komplette Free-Packages-Engine + ETAs + 3-Stufen-Debug-Log + Steam-Cleanup/Neustart + Immer-dunkle Win11-Titelleiste:** Vollständiger Store-Scan mit 429-Backoff, **SteamDB SubID-Import**, zufälliger Deep-Sanity-Probe (3× Auto-Skip ohne Cooldown-Deadlock + sofortiger Reset fehlgeschlagener Random-Probes), **Entsperren** im Übersprungen-Dialog, automatische 24h-Headless-Session-Erneuerung, adaptive ETAs (`eta.dart`, inkl. `∞ (Endlos)`), 3-Stufen-Dauerlog mit Geheimnis-Schwärzung (`debug_log.dart`), HKCU-Registry-Cleanup + **🔄 Steam neu starten**, immer-dunkle Windows-11-Titelleiste (`DWMWA_CAPTION_COLOR`) + 50 ms verzögertes `WM_CLOSE` und 12 automatisierte Dart/Flutter-Regressionstests.

## [2.0.0] – 2026-12-15

### Neu – 100 % Flutter + Dart Native Desktop Edition (`flutter_preview/`)
- **Moderne GPU-beschleunigte Flutter-Oberfläche mit 3 live umschaltbaren Themes:** **🎮 Steam Neon** (Steam-Blau + Neon-Glow), **🕹️ Arcade Trophy** (verspielt mit Lila/Gold & XP-/Level-Badges) und **✨ Minimal Studio** (ruhiges Graphit) – nahtlos umschaltbar ohne Scroll-Verlust.
- **Kompakte 38-px-Überblickstabellen als Standard** in allen 3 Modi (20–30+ Spiele gleichzeitig auf 4K) mit Umschalter (*Kompakt-Tabelle* · *Mittel-Karten* · *Große Cover*), lokalem gedrosseltem **Disk-Cover-Cache** (`cover_cache.dart`), **📊 MSI Afterburner / RTSS OSD-Safe-Zone** (1-Klick-Button + Abstands-Slider) und **Ambient-Animationen** (pausieren automatisch auf 0 % GPU im Hintergrund).
- **100 % reine Dart-Steam-Engine (`steam_worker.exe` + `lib/core/`):** Kompilierter `dart:ffi`-Steamworks-Worker für Spielzeit & `ISteamUserStats`-Achievements im gemeinsamen 32-Slot-Pool, echte Steam-Web-API- + `packageinfo.vdf`-Bibliothek & echte Achievement-Zahlen, Free Packages mit Live-Store-Scan, 3× Auto-Skip, manuellem Skip, 1-Min-Cooldown-Probe, 0-ms-Echtzeit-Übergabe, integriertem CDP-Mini-Browser-Login, Steam-Cleanup, Live-Log-Tab und voller Kompatibilität zu `Documents/Steam Idle Automation`.

## [1.2.1] – 2026-12-14

### Behoben
- **Durchklicken auf maximiertes Fenster dahinter beim Schließen (X) unter Windows 10/11 HiDPI & Multi-Monitor (`src/steam_idle/app.py`):**
  - Natives Windows **Per-Monitor V2 DPI Awareness** (`SetProcessDpiAwarenessContext(DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2)`) vor `tk.Tk()` aktiviert und Fenstergröße sowie Tabellen-Zeilenhöhen sauber per `get_ui_scale()` skaliert. Dadurch wird der bekannte Windows-10/11-Hit-Test-Fehler bei gemischter Skalierung (z. B. 125 % + 100 %) behoben, bei dem ein Klick auf das **X** oben rechts das maximierte Fenster dahinter (z. B. den Browser) schließen konnte – zusätzlich wird die Oberfläche auf 4K/HiDPI-Displays gestochen scharf.
  - Re-Entry-Schutz (`_closing`) und um 50 ms verzögertes `root.destroy()` in `on_close()`, damit Windows den `WM_NCLBUTTONUP`-/Schließen-Zyklus sicher auf unserem Fenster abschließt, bevor das Fenster verschwindet.

## [1.2.0] – 2026-12-14

### Neu & verbessert
- **Echtzeit-Übergabe von Free Packages direkt an Spielzeit & Achievements (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Jedes erfolgreich hinzugefügte Paket aus dem **🎁 Free Packages**-Thread (Endlos-Pipeline, Cooldown-Frühprüfung oder Einzel-Hinzufügen per Rechtsklick) wird jetzt **sofort in Echtzeit (0 ms)** direkt in `self.games` sowie in beide Übersichtslisten (**⏱ Spielzeit** und **🏆 Achievements**), KPI-Zähler und ETAs übernommen – auch wenn beide Modi pausiert/idle sind, ohne auf manuelles Neuladen oder den Steam-Web-API-Cache zu warten.
  - Laufende **⏱ Spielzeit**- und **🏆 Achievements**-Scheduler erhalten das neue Spiel direkt in ihre Live-Warteschlange (inklusive aktiver Achievement-Sortierung); Scheduler im **⏸ Standby** wachen nach einer kurzen 2,5-Sekunden-Lizenz-Wartezeit automatisch auf, damit der lokale Steam-Client die neue Lizenz vor `SteamAPI_Init` empfangen hat.
  - `_merge_live_library()` schützt frisch in Echtzeit übergebene Spiele gegen verzögerte Steam-Web-API-Antworten, sodass kein neu hinzugefügtes Spiel wieder verschwindet; reine SubID-Importe planen automatisch eine Hintergrund-Aktualisierung ein.

## [1.1.0] – 2026-12-14

### Hinzugefügt & Verbessert
- **Dunkle Windows-10/11-Titelleiste (auch bei Fokusverlust) (`src/steam_idle/app.py`):** Native Windows-DWM-Attribute (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`, Text- & Rahmenfarbe) für Hauptfenster und alle Dialoge – der obere Fensterrand wird beim Wegklicken nicht mehr weiß.
- **Saubere Dropdown-Auswahl ohne hängende Markierung (`src/steam_idle/app.py`):** `TCombobox`-Auswahlfarben ans dunkle Theme angepasst und Textmarkierung nach Auswahl automatisch entfernt.
- **Einzelnes Spiel / Paket direkt starten & hinzufügen in allen 3 Modi (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):** Rechtsklick unter **⏱ Spielzeit** (*▶ Dieses Spiel jetzt idlen*), **🏆 Achievements** (*🏆 Achievements für dieses Spiel jetzt freischalten* – startet sofort oder drängelt sich ganz nach vorne) und **🎁 Free Packages** (*➕ Paket jetzt einzeln hinzufügen*).

## [1.0.0] – 2026-12-14

### Hinzugefügt – Erstes stabiles Cross-Platform-Release (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 & ARM64)
- **Volle Unterstützung für macOS Apple Silicon (ARM64) & Linux (x86_64 + ARM64):**
  - **Plattformübergreifende Steamworks-Suche (`src/steam_idle/steamworks.py`):** Findet und validiert automatisch die passende Steamworks-Bibliothek – **Windows** PE64 `steam_api64.dll`, **macOS** Mach-O `arm64` / Universal2 `libsteam_api.dylib` (inkl. `.app`- & Unity-`.bundle`-Strukturen) sowie **Linux** ELF64 (`x86_64` & `aarch64`) `libsteam_api.so`.
  - **Steam-Ordner, Speicherorte, Cleanup & Login (`library.py`, `config.py`, `cleanup.py`, `steam_login.py`):** Erkennt Steam automatisch unter **macOS** (`~/Library/Application Support/Steam`) und **Linux** (nativ, **Flatpak** & **Snap**), nutzt native OS-Konfigurationspfade, unterstützt **Steam neu starten** auch unter macOS/Linux und bereinigt isolierte Mini-Browser-Prozesse plattformübergreifend.
  - **macOS- & Linux-UI-Feinschliff (`virtual_table.py`, `app.py`, `start.sh`):** Nativer macOS-Rechtsklick (`<Button-2>` / `Ctrl+Klick`), flüssiges macOS-Trackpad- & Linux-X11-Scrollen, passende Systemschriften, PNG-Fenstericon sowie `start.sh`.
- **Automatisiertes Multi-Plattform-Packaging & 4-OS-CI (`packaging/make_icon.py`, `packaging/build.py`, `.github/workflows/`):**
  - Generiert `icon.ico`, `icon.png` und Apple `icon.icns` (reines stdlib) und veröffentlicht bei jedem Release **8 Assets** über 4 native GitHub-Actions-Runner: Windows (`.exe` Portable & Setup), macOS ARM64 (`.dmg` mit ad-hoc signierter `.app`), Linux x86_64 & ARM64 (`.tar.gz` inkl. `install.sh` + `.deb`), Source-ZIP und GHCR-Package.

## [0.27.1] – 2026-12-14

### Behoben
- **Achievements-Tabelle & Start-Warteschlange stimmen jetzt 1:1 überein (kein Umspringen beim Starten) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Bisher wurden Spiele, die bereits in `achievements_done.json` standen, aber noch servergeschützte oder DLC-Erfolge übrig hatten (z. B. `244 / 1001`), vor dem Start weiter als **`○ offen`** ganz oben angezeigt – beim Starten übersprang der Scheduler sie dann, wodurch die Liste plötzlich auf andere Spiele sprang und bei Stopp wieder zurücksprang.
  - Diese bereits geprüften Titel erhalten nun den eigenen Status **`✔ geprüft (geschützt)`** (`ROW_CHECKED`) unterhalb der echt offenen Spiele, sodass Übersicht, KPI-Zähler und Start-Reihenfolge exakt übereinstimmen.
- **Rechtsklick-Kontextmenü in der Bibliotheks-Übersicht (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Per Rechtsklick auf ein geprüftes/fertiges Spiel unter **🏆 Achievements** lässt sich **↻ Erneut für Achievements prüfen** auswählen (entfernt es aus `achievements_done.json` und reiht es bei laufendem Scheduler sofort live wieder ein), zusätzlich zu **🌐 Steam-Store-Seite öffnen** und **📋 AppID kopieren**.

## [0.27.0] – 2026-12-14

### Hinzugefügt
- **Einstellbare Reihenfolge für Achievements-Übersicht & Freischaltung (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Neues **Reihenfolge**-Dropdown direkt über der **🏆 Achievements**-Tabelle (und synchronisiert in **Einstellungen → Extras**), dauerhaft als `achievements_order` in `config.json` gespeichert, mit **7 Sortiermodi**:
    - **📈 Fortschritt (fast fertig zuerst)** *(Standard)*
    - **🏆 Meiste Erfolge zuerst (meiste → wenigste)** – meiste Trophäen pro Spiel absteigend
    - **🏆 Wenigste Erfolge zuerst (wenigste → meiste)**
    - **🎯 Meiste offene Erfolge zuerst**
    - **🔤 Name (A → Z)** und **🔤 Name (Z → A)**
    - **🎲 Zufällig** – stabil ohne Flackern beim Aktualisieren, inkl. eigenem **🔀 Neu mischen**-Button
  - **Live-Umsortierung & exakte Synchronisation:** Eine Änderung (oder Klick auf **🔀 Neu mischen**) aktualisiert sofort Übersichtstabelle, Warteschlangen-Vorschau und eine **bereits laufende** Achievements-Warteschlange (`Scheduler.reorder_pending`), ohne laufende Spiele zu unterbrechen; neu erkannte Spiele sortieren sich automatisch an der passenden Stelle ein.

## [0.26.2] – 2026-12-14

### Behoben
- **Fehlgeschlagene Zufalls- & Cooldown-Probes kehren sofort auf ihren Originalplatz zurück (keine hängenden grünen Zeilen mehr) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Bisher setzten fehlgeschlagene Zufalls-Kontrolltests in `run_deep_sanity_probe()` den Status auf `CLAIM_CLAIMING` (grün oben angepinnt) und räumten ihn bei Fehlschlag nicht wieder auf, sodass sich abgelehnte Zufalls-Probes dauerhaft oben in der Liste stapelten.
  - Fehlgeschlagene Zufalls-Kontrolltests (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) sowie fehlgeschlagene Hintergrund-Cooldown-Probes setzen ihren Status jetzt sofort auf `waiting` zurück und springen wieder exakt an ihren ursprünglichen sortierten Platz (`○ Wartet`).
  - Eine Race-Condition zwischen Worker- und UI-Thread in `_upsert_free_row(..., update_state=False)` wurde behoben, und beim Neustart nach Cooldown oder Stoppen werden alle übrigen `CLAIM_CHECKING`-/ `CLAIM_CLAIMING`-Reste automatisch bereinigt.
- **Klarere Statusfarben in der Free-Packages-Tabelle (`src/steam_idle/app.py`):**
  - **Bernstein/Gelb (`#f0b429`)** markiert laufende Anfragen (`⏳ Prüfe…` / `▶ Füge hinzu…`), während **Grün (`#a4d007`)** ausschließlich für **tatsächlich hinzugefügte Pakete** (`✔ Hinzugefügt`) verwendet wird.

## [0.26.1] – 2026-12-14

### Verbessert
- **Zufälliger Gesamtlisten-Kontrolltest gegen Blöcke aus 3+ gesperrten Paketen (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Bevor nach 3 aufeinanderfolgenden Ablehnungen (`HTTP 500`) ein 50/Std.-Cooldown ausgerufen wird, testet der Claimer jetzt bis zu **2 frische Zufallspakete aus der gesamten offenen Liste** (bei jedem Versuch ein neues, noch nie getestetes Paket).
  - Klappt ein Zufallspaket (`CLAIM_OK`), ist 100 % bewiesen, dass **kein** Cooldown aktiv ist: Alle 3 blockierenden Pakete zählen sofort hoch (`1/3 → 2/3 → 3/3` = automatisch übersprungen) und der Lauf geht ohne falsche Cooldown-Pause weiter – selbst wenn 10+ regional/altersgesperrte Spiele direkt hintereinander ganz oben stehen (und sogar wenn Zufallstest #1 aus Pech ebenfalls ein gesperrtes Paket erwischt!).
  - Auch die Cooldown-Probes wählen ihre Testpakete jetzt zufällig aus dem gesamten offenen Katalog.
- **Saubere `debug_log.py`-Settings-Ausgabe:** Redaction-Regex verfeinert, sodass Platzhalter wie `free_sessionid=<set len=24>` nicht mehr doppelt ersetzt werden.

## [0.26.0] – 2026-12-14

### Hinzugefügt
- **Rechtsklick-Kontextmenü zum manuellen Überspringen bei Free Packages (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`, `src/steam_idle/freepackages.py`):**
  - Ein Rechtsklick auf eine beliebige Zeile in **🎁 Free Packages** markiert das Paket sofort und öffnet ein dunkles Steam-Kontextmenü mit **⏭ Paket überspringen** (bzw. **↻ Überspringen rückgängig machen**), **🌐 Steam-Store-Seite öffnen** und **📋 AppID / SubID kopieren**.
  - **Wirkt live – sogar während eines laufenden Cooldowns:** Ein Thread-sicheres Live-Overlay synchronisiert manuell übersprungene Pakete sofort in die aktive Pipeline und die Cooldown-Probes, ohne stoppen oder neu starten zu müssen.
  - **Eigene Kategorie „👤 Manuell übersprungen“ (`SKIP_CAT_MANUAL`):** Dauerhaft in `claimed_free.json` gespeichert, in der Haupttabelle klar als *Übersprungen – Manuell übersprungen* angezeigt und im klickbaren **`X übersprungen ↗`**-Fenster mit eigenem Filter & **↻ Erneut versuchen** sichtbar.

## [0.25.1] – 2026-12-14

### Verbessert
- **Dauerhaft sichtbare, größere & kontrastreiche Scrollbalken auch bei riesigen Listen (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - **Mindesthöhe von 10 % (`MIN_THUMB_FRACTION = 0.10`):** Selbst bei 25.000–100.000+ Einträgen in **🎁 Free Packages** bleibt der Anfasser immer ca. 35–45 px hoch und leicht greifbar statt auf 1–2 px zu schrumpfen – bei exakt linearer Navigation von Zeile 1 bis zum Ende.
  - **Breiter (~19 px), kontrastreicher Steam-Stil:** Stahlblauer Griff (`#5a84ab` mit 3 Griff-Linien, beim Darüberfahren/Ziehen helles `#7cc7f4` / `#66c0f4`) auf dunkler Schiene (`#12161d`), der niemals automatisch verschwindet oder im Hintergrund untergeht.
  - **Überall gegen Abschneiden geschützt:** Scrollbalken werden in allen Tabellen, Einstellungen und Dialogen vorrangig rechts verankert; im **📜 Protokoll**-Tab ersetzt dieselbe dauerhafte `ttk.Scrollbar` den automatisch ausblendenden Windows-Scrollbalken.

## [0.25.0] – 2026-12-14

### Hinzugefügt
- **Automatisches Überspringen nicht einlösbarer / regional gesperrter Free Packages nach 3 bestätigten Ablehnungen (`src/steam_idle/freepackages.py`):**
  - Wird ein einzelnes kostenloses Paket **3×** (einstellbar unter **Einstellungen → Free Packages → Auto-Überspringen ab Fehlern**, `0 = aus`) einzeln von Steam abgelehnt (z. B. `HTTP 500` wegen Regions- oder Altersbeschränkung), wird es automatisch übersprungen und in `claimed_free.json` vermerkt, damit es die Warteschlange nicht mehr blockiert.
  - **100 % Cooldown-sicher:** Fehlversuche werden **nur** gezählt, wenn danach im selben Lauf ein anderer Claim erfolgreich ist (`CLAIM_OK`), also garantiert kein 50/Std.-Cooldown aktiv ist – gültige Spiele während eines echten Cooldowns werden niemals fälschlich übersprungen. Zusätzlich rotieren die Cooldown-Probes an bereits fehlgeschlagenen Paketen vorbei.
- **Klickbares „X übersprungen ↗“ mit Detail-Dialog direkt unter „Hinzugefügt“ (`src/steam_idle/app.py`):**
  - Ein Klick auf **`X übersprungen ↗`** öffnet eine durchsuchbare Übersicht mit Kategorie-Filter (**✖ Abgelehnt (3×)**, **🔒 Basisspiel fehlt**, **– Keine freie SubID**, **● Bereits vorhanden**), genauem Grund/Detail und Zeitpunkt.
  - Enthält **Doppelklick / `Enter`** zum direkten Öffnen der Steam-Store-Seite sowie die Buttons **↻ Ausgewähltes erneut versuchen** und **↻ Alle abgelehnten erneut versuchen**.

## [0.24.0] – 2026-12-14

### Hinzugefügt
- **Einstellbares fortlaufendes Debug-Protokoll (`src/steam_idle/debug_log.py`):**
  - **Drei Log-Stufen** wählbar unter **Einstellungen → Extras** sowie direkt in der Schnell-Toolbar im **📜 Protokoll**-Tab (wirkt sofort und wird in `config.json` gespeichert):
    - **Aus (`off`):** Schreibt überhaupt nichts auf die Festplatte (es wird keine Log-Datei angelegt).
    - **Nur Wichtiges (`important`, Standard):** Protokolliert Sitzungsstart/-ende, Einstellungs- & Speicherort-Änderungen, Bibliotheks-Ladevorgänge, Start/Stop/Standby/Zusammenfassungen, Warnungen, Fehler sowie unbehandelte Abstürze.
    - **Komplett ALLES (`all`):** Vollständiges Diagnose-Log über alle Subsysteme (`app`, `config`, `ui`, `lib`, `sched`, `pool`, `worker --debug`, `login`-CDP, `free`-Store-HTTP/Retries/429/SubID/Claim/Cooldown-Tests, `cleanup`, `crash`/`tk`-Exception-Hooks).
  - **Eine fortlaufende Datei mit Leerzeilen bei jedem Neustart:** Alle Einträge werden fortlaufend an `steam_idle.log` angehängt (niemals überschrieben); jeder Neustart fügt **3 Leerzeilen** und ein klares Sitzungs-Banner (Version, PID, OS, Python, Log-Stufe, Datenordner) ein.
  - **Automatische Schwärzung von Geheimnissen:** Steam-Web-API-Keys, `sessionid`, `steamLoginSecure` und rohe Steam-Tokens werden vor dem Schreiben und Anzeigen immer automatisch durch `<REDACTED>` ersetzt.
  - **Erweiterter 📜 Protokoll-Tab:** Live-Level-Auswahl, optionale Checkbox **Debug-Details hier anzeigen**, Live-Dateipfad & Dateigröße sowie Ein-Klick-Buttons **📄 Log-Datei öffnen**, **📂 Ordner öffnen**, **🧹 Fenster leeren** und **🗑 Datei leeren**.

## [0.23.1] – 2026-12-14

### Behoben
- **Mini-Browser-Login Cookie-Übernahme mit Microsoft Edge unter Windows 11 (`src/steam_idle/steam_login.py`):**
  - Unter Windows 11 startete Edge per Compat-Layer einen Kindprozess (`--edge-skip-compat-layer-relaunch`) und beendete die Start-PID nach ~0,3 Sek., sodass der Login-Watcher fälschlich „abgebrochen“ meldete und die Cookies nach dem Login nicht mehr auslas.
  - Übergibt jetzt `--edge-skip-compat-layer-relaunch`, `--disable-background-mode` und `--no-service-autorun`, prüft das offene Fenster direkt über CDP (`/json/list` & WebSocket), beendet die isolierte Instanz sauber per CDP `Browser.close` (ohne verwaiste Prozesse), bereinigt vor dem Start eventuell blockierende Altprozesse auf `steam_login_profile` und leitet statt auf `/account/licenses/` auf die normale Steam-Store-Startseite um, bevor sich das Fenster automatisch schließt.

## [0.23.0] – 2026-12-14

### Hinzugefügt
- **Integrierter Steam-Mini-Browser-Login & automatische 24-Std.-Session-Erneuerung (`src/steam_idle/steam_login.py`):**
  - **Ein-Klick-Button `🌐 Steam-Login`** direkt in **🎁 Free Packages** und unter **Einstellungen → Free Packages** – kein mühsames Fischen von `sessionid` und `steamLoginSecure` mehr über die Browser-DevTools (F12)!
  - Öffnet ein schlankes, rahmenloses Mini-Browser-Fenster (über Windows’ vorinstallierten Edge oder Chrome/Brave) direkt auf der offiziellen `store.steampowered.com/login/`-Seite mit eigenem isoliertem Profil (`Dokumente\Steam Idle Automation\steam_login_profile`). Unterstützt Passwort, Steam Guard und Steam-Mobile-QR-Code, liest & prüft beide Cookies lokal über CDP und schließt das Fenster automatisch nach dem Login.
  - **Automatische nächtliche 24-Std.-Cookie-Erneuerung:** Wenn du im Mini-Browser einmal „Angemeldet bleiben“ anhakst, erneuert die Free-Packages-Pipeline abgelaufene 24-Std.-Cookies nachts unsichtbar im Hintergrund (`--headless=new`) und läuft ohne Unterbrechung weiter. In den Einstellungen gibt es zudem **✖ Login-Profil löschen** zum sauberen Abmelden.

## [0.22.0] – 2026-12-14

### Hinzugefügt
- **Zeilenmarkierung per Klick & Doppelklick auf die Steam-Seite in allen Übersichten (`VirtualTable`):**
  - Ein Klick auf ein Paket/Spiel in **🎁 Free Packages**, **⏱ Spielzeit** oder **🏆 Achievements** markiert die gesamte Zeile durchgehend von links nach rechts (`#2e5c8a`) – die Markierung bleibt auch beim Scrollen und Live-Neusortieren fest an diesem Spiel.
  - Ein Doppelklick (oder `Enter`) öffnet direkt die passende Steam-Store-Seite im Browser (`store.steampowered.com/app/<AppID>/` bzw. `/sub/<SubID>/`).

### Behoben
- **Worker-Crash `UnicodeEncodeError: 'charmap'` in der gepackten `.exe` (`entry.py` & `worker.py`):** Erzwingt UTF-8 (`errors="replace"`) für `stdout`/`stderr`, ergänzt einen UTF-8-Buffer-Fallback in `say()` und fängt Worker-Fehler ab, sodass Unicode-/Emoji-Achievement-Namen nie wieder ein PyInstaller-Fehlerfenster auslösen.
- **Volle 100-%-Abdeckung beim Free-Packages-Scan (`29.082 / 29.082` statt `20.704 / 29.082`):** Nutzt für Relevanz-/Meiste-Achievements-Scans die deterministische Steam-Sortierung `Released_DESC` (beseitigt die ~15–35 % Seiten-Duplikate der Relevanz-Suche) und ergänzt alte unvollständige Cache-Einträge automatisch unter Erhalt aller gecachten Achievement-Zahlen.
- **Nicht-blockierende Session-Ablauf-Warnung über Nacht & automatischer `sessionid`-Refresh:** Prüft bei `CLAIM_AUTH_ERROR` einmalig `verify_session()`, um rotierte `sessionid`-Cookies automatisch aufzufrischen; läuft der ~24-Std.-Cookie über Nacht wirklich ab, erscheint eine klare Inline-Warnung statt eines blockierenden Popups, während Spielzeit & Achievements ungestört weiterlaufen.

## [0.21.0] – 2026-12-14

### Behoben
- **Free-Packages-Scan bricht nach ein paar Tausend Einträgen nicht mehr ab (`src/steam_idle/freepackages.py`):**
  - **Automatisches `HTTP 429`-Weiterlaufen mit Live-Countdown:** Steams Store-Suche drosselt nach ~20–30 Seiten für 1–3 Minuten (zuvor brach der Scan nach 30 Sek. Backoff ab). Der Scanner speichert den Cache sofort, drosselt sein Seitentempo adaptiv (`0,4 Sek.` Basis), wartet das Rate-Limit automatisch ab (`15 s → 30 s → 60 s …`) inkl. Live-Countdown in der Statuszeile und läuft nahtlos bis 100 % durch.
  - **Wiederherstellung bei `5xx`, `IncompleteRead` & leeren Zwischenseiten:** Fängt jetzt `http.client.HTTPException` ab, wiederholt transiente Netzwerk-/JSON-Fehler sowie leere Seiten mitten im Katalog automatisch (statt den Scan verfrüht als „komplett“ zu beenden) und verhindert lautlose Abbrüche im UI-Thread.

## [0.20.0] – 2026-12-14

### Hinzugefügt
- **Auto-Aktualisierung (Start & im Lauf) + Standby-/Pause-Modus für neue Spiele:**
  - **Immer aktuell beim Start:** Ein Klick auf **▶ Start** in **⏱ Spielzeit** oder **🏆 Achievements** lädt die Steam-Bibliothek ab sofort immer frisch neu (bei Achievements inkl. aktuellem Achievement-Stand), damit neu hinzugekommene Spiele sofort dabei sind.
  - **Live-Auto-Aktualisierung (`auto_refresh_minutes`, Standard `3 Min.`, `0 = aus`):** Während Spielzeit oder Achievements läuft bzw. im Standby wartet, aktualisiert sich die Bibliothek automatisch im Hintergrund (mit sauberem Delta-Merge ohne Doppelzählung) und reiht neu gefundene Spiele sofort ein.
  - **Sofort-Wecker durch Free Packages:** Sobald **🎁 Free Packages** neue Spiele hinzufügt, stößt ein gedrosselter Hintergrund-Refresh automatisch **🏆 Achievements** und **⏱ Spielzeit** an, damit neue Titel nahtlos entsperrt und geidlet werden.
  - **Standby-/Pause-Modus (`watch_for_new_games`, standardmäßig aktiv):** Sind alle offenen Spiele erledigt (oder beim Start aktuell keine offen), gehen Spielzeit und Achievements automatisch in **⏸ Standby** (amberfarbenes Badge + Live-Countdown bis zum nächsten Check) und warten auf neue Spiele, bis sie manuell per **■ Stop** beendet werden. Auch **Neu laden** funktioniert jetzt live während des Laufs.

## [0.19.0] – 2026-12-14

### Hinzugefügt
- **Virtualisierte Komplett-Tabellen (`src/steam_idle/virtual_table.py`) – ALLE Pakete flüssig mit 60 FPS scrollbar:**
  - **🎁 Free Packages:** Das alte 450-Zeilen-Anzeigelimit wurde vollständig entfernt. Jedes einzelne geladene und importierte Paket (10.000–66.000+ Einträge) liegt jetzt komplett in der scrollbaren Liste – sortiert nach Aktiv → alle Offenen/Wartenden → alle Hinzugefügten/Übersprungenen → alle Vorhandenen – inkl. neuer Rang-Spalte **`#`** und Live-Anzeige des sichtbaren Zeilenbereichs (`Zeilen 1–18 von 66,122`).
  - **⏱ Spielzeit & 🏆 Achievements:** Auch die Bibliotheks-Übersicht nutzt jetzt `VirtualTable`, sodass selbst Bibliotheken mit über 10.000 Spielen ohne Ruckler bleiben.
  - **Gecachter Besitz-Abgleich:** Lokale `packageinfo.vdf`-Besitzabfragen werden 30 Sek. zwischengespeichert (bei Bibliotheks-Reload zurückgesetzt), damit der Echtzeit-Stream von 66.000+ Paketen die Oberfläche nie ausbremst.

## [0.18.0] – 2026-12-14

### Hinzugefügt
- **Lernende ETA in allen 3 Modi (`src/steam_idle/eta.py` + persistente `eta_stats.json`):**
  - **⏱ Spielzeit:** Zeigt Restdauer und voraussichtlichen Fertig-Zeitpunkt (`Heute HH:MM`, `Morgen HH:MM`, Wochentag oder Datum) schon vor dem Start und live während des Laufs – inkl. gemeinsamem 32-Slot-Pool & Kalibrierung (oder `∞` im Endlos-Modus).
  - **🏆 Achievements:** Berechnet die ETA aus den offenen Achievements pro Spiel, dem eingestellten Abstand und dem gelernten Steam-Overhead pro Spiel – inkl. Tempo (`/Std.`) und Genauigkeitsstufe (`grob` → `lernend` → `präzise`).
  - **🎁 Free Packages:** Eigene **ETA (alle offen)**-Karte mit grober Startschätzung, Burst-Schutz für die ersten 90 Sekunden (50/Std.-Limit) und mehrtägiger Rhythmus-Kalibrierung in `Dokumente\Steam Idle Automation\eta_stats.json` (nach z. B. 2 Tagen Laufzeit extrem genau, bleibt auch nach Neustarts erhalten) + Live-**Scan-ETA** bei `⚡ ALLE laden`.

## [0.17.0] – 2026-12-13

### Hinzugefügt
- **Gemeinsamer 32-Slot-Steam-Pool (`SteamSlotPool`) & getrenntes Starten / Stoppen:**
  - **⏱ Spielzeit**, **🏆 Achievements** und **🎁 Free Packages** lassen sich jetzt völlig unabhängig voneinander starten und stoppen (inkl. gleichzeitigem Betrieb von Spielzeit + Achievements ohne doppelte AppIDs).
  - Live-Warnung in den Einstellungen und oben im Status-Badge bei `32 / 32` belegten Slots (z. B. `31 Spielzeit + 1 Achievements`), dass weitere echte Spiele auf Steam keine Spielzeit mehr speichern.
- **Max. Stunden pro Spiel auf `0 = aus` & Endlos-Modus:**
  - Bei `Max. Stunden pro Spiel = 0` greift nur noch die **Ziel-Spielzeit** (jedes Spiel läuft am Stück bis zum Ziel + 6 Min.).
  - Stehen beide Werte auf `0`, läuft der **Endlos-Modus (`∞`)** bis zum manuellen Stop – mit deutlichem Hinweis, dass dann nicht mehr automatisch gewechselt wird.
- **ALLE Free Packages in Echtzeit laden, live sortieren & lokal cachen (`Dokumente\Steam Idle Automation\free_cache.json`):**
  - Kein 250er-Limit und kein `Durchgang x/50` mehr: streamt **alle** passenden Pakete in 100er-Seiten live in die Übersicht, sortiert höhere Achievement-Treffer in Echtzeit an die Spitze, speichert alles im lokalen Cache (`⚡ ALLE laden` / `🔄 Neu laden`) und zeigt den Gesamtfortschritt über alle Pakete.

### Geändert
- **Alte Checkbox „Achievements freischalten“ aus Einstellungen → Extras entfernt:** Spielzeit-Idlen und Achievements sind jetzt 100 % sauber über ihre eigenen Reiter getrennt.

## [0.16.0] – 2026-12-13

### Hinzugefügt
- **Einstellbarer Cooldown-Auto-Test (`free_cooldown_probe_enabled`, Standard: alle 60 Sek.):**
  - Unter **Einstellungen → 🎁 Free Packages – Automatik-Pipeline & Cooldown** konfigurierbar: testet während des 50/Std.-Cooldowns regelmäßig mit dem ersten abgelehnten Spiel, ob Steams gleitendes Zeitfenster schon wieder frei ist (z. B. nach vorherigen Browser-/SteamDB-Hinzufügungen), statt unnötig 61 Minuten zu warten.
- **Verlustfreier Neustart von vorne nach Cooldown (`probe_cooldown_ready` & `rejected_items`):**
  - Jedes wegen Cooldown (oder aufeinanderfolgender HTTP-500-Ablehnungen) abgelehnte Spiel bleibt erhalten und wird nach Ende des Cooldowns wieder ganz von vorne in absteigender Achievement-Reihenfolge abgearbeitet – kein Titel bleibt draußen.

### Geändert
- **🎁 Free Packages als 3. Reiter unter Übersicht (`⏱ Spielzeit` | `🏆 Achievements` | `🎁 Free Packages`):**
  - Aufgeräumte Haupt-Tabs (`Übersicht`, `Einstellungen`, `Protokoll`) sowie kompaktere Gesamtübersicht und Suchfilter, damit maximaler Platz für die 6-Spalten-Live-Tabelle bleibt.
- **Web-Session & Automatik-Pipeline in die Einstellungen verschoben:**
  - `sessionid` / `steamLoginSecure`, `✔ Session prüfen`, Cookie-Speicherung, Batch-/Cooldown-/Auto-Test-Optionen und Pipeline-Stufen liegen jetzt gesammelt unter **Einstellungen** (mit Ein-Klick-Sprungbutton **⚙ Session & Pipeline**).

## [0.15.0] – 2026-12-13

### Hinzugefügt
- **Detaillierte Live-Übersicht im Tab 🎁 Free Packages:**
  - Farbcodierte 6-Spalten-Tabelle (`Spiel / Paket`, `App / SubID`, `🏆 Achievements`, `Quelle`, `Status`, `Grund / Detail`) mit Live-Updates direkt in der Zeile (`○ Wartet` → `⏳ Prüfe…` → `▶ Füge hinzu…` → `✔ Hinzugefügt` / `● Vorhanden` / `⏸ Cooldown` / `– Übersprungen` / `✖ Fehler`), Fortschrittsbalken und deutlichem Cooldown-Banner.
- **Sortierung `🏆 Meiste Achievements zuerst` (Standard bei Achievement-Presets):**
  - Lädt in ~2 Sek. die exakte Achievement-Anzahl auch für noch nicht besessene Gratis-Spiele (`GetTopAchievementsForGames` per Batch bzw. öffentliche Global-API ohne Key) und sortiert strikt absteigend.
- **Button ✔ Session prüfen & automatische Vorab-Prüfung:** Prüft `sessionid` + `steamLoginSecure` gegen `store.steampowered.com/account/licenses/`, zeigt den eingeloggten Accountnamen an und übernimmt automatisch eine aktuelle `g_sessionID`.

### Behoben
- **Echtes `CookieJar` statt statischem Cookie-Header (behebt 302-Weiterleitungsschleife):** Steam-Store-Seiten liefern jetzt zuverlässig `200 OK` und jede eingeloggte F2P-Seite löst ihre echte `AddFreeLicense(subid)` auf.
- **Zuverlässige Cooldown-Erkennung (50/Std.-Limit):** Erkennt HTTP 429, `success == 84`, `purchaseresultdetail` / `purchase_result_detail == 53`, deutsche & englische Limit-Meldungen sowie 3 aufeinanderfolgende Ablehnungen (z. B. HTTP 500) als Cooldown – ohne abgelehnte Titel dauerhaft in `claimed_free.json` zu sperren.

## [0.14.0] – 2026-12-13

### Hinzugefügt
- **Tab 🎁 Free Packages & Automatik-Pipeline (läuft im Hintergrund durch – pausiert nie wie ein Browser-Tab):**
  - **Detaillierte Steam-Store-Suche & Filter:** Schnell-Presets (**📦 ALLE Pakete**, **🎮 Alle ohne Demos**, **🏆 Ohne Demos + Achievements**, **🎯 Nur Spiele + Achievements**), einzelne Typ-Häkchen (`Spiele`, `Demos`, `DLCs`, `Software / Tools`, `Soundtracks`, `Mods`), Optionen (`Nur mit Achievements`, `Nur mit Sammelkarten`, `Bereits besessene überspringen`), Suchbegriff, Sortierung und Live-Vorschau.
  - **SteamDB- / SubID-Import:** Script oder SubID-Liste von `https://steamdb.info/freepackages/` einfach einfügen – bereits besessene Pakete werden direkt über `appcache/packageinfo.vdf` (<10 ms) übersprungen.
  - **Automatik-Pipeline mit 50/Std.-Cooldown:** Verkettet **1. Free Packages hinzufügen → 2. Bibliothek aktualisieren → 3. Achievements freischalten → 4. Spielzeit idlen** inkl. optionaler **Dauerlauf-Schleife**; Web-Cookies bleiben standardmäßig nur im RAM (optional speicherbar, niemals im Log).

## [0.13.0] – 2026-12-13

### Hinzugefügt
- **Automatisches Aufräumen von Steam-Resten (`cleanup_steam_leftovers`, standardmäßig aktiv):**
  - Entfernt nach jedem beendeten **nicht installierten** Spiel (kein `appmanifest_<appid>.acf`) automatisch den leeren `steamapps/shadercache/<appid>`-Ordner (0 Dateien) und den verwaisten Registry-Key `HKCU\Software\Valve\Steam\Apps\<appid>` – echt installierte Spiele und nicht-leere Caches bleiben unberührt.
- **Ein-Klick-Wartung in den Einstellungen:**
  - **🧹 Steam-Reste jetzt aufräumen** bereinigt auch alle bereits vorhandenen leeren Shader-Cache-Ordner und verwaisten Registry-Einträge.
  - **🔄 Steam neu starten** startet Steam sauber neu (`steam.exe -shutdown` → Neustart ohne Ausloggen), um Steams RAM-Anzeige („installiert“) sofort zurückzusetzen.
- Klarer Hinweis auf der Übersicht, in den Einstellungen und im Log, dass nicht installierte Spiele 0 Bytes belegen und nach einem Steam-Neustart wieder normal auf „Installieren“ stehen.

### Geändert
- Worker setzen `SteamOverlayGameId` nicht mehr, sodass das Steam-Overlay den Hintergrundprozess nicht unnötig einhakt.

## [0.12.0] – 2026-12-13

### Hinzugefügt
- **Optionaler API-Key & SteamID64 (sofort startklar auch ohne Einrichtung):**
  - Bleibt der Steam-Web-API-Key leer, erkennt die App den aktiven Steam-Account automatisch aus `config/loginusers.vdf` (mit `userdata/`-Fallback), lädt die gesamte Bibliothek direkt aus dem lokalen Steam-Client-Cache und liest lokal gecachte Achievement-Stände per schnellem Skip-Parser aus `appcache/stats/*.bin` (<1 Sek.).
  - Ist ein API-Key eingetragen, bleibt er im **Hybrid-Modus** (Steam Web API + lokaler Cache) aktiv – für echte Cloud-Spielzeiten über alle Geräte und vollständige Achievement-Zahlen vorab.
- Live-Anzeige **Aktiver Modus** und ausführlicher Dialog **ℹ️ Vorteile & Nachteile** unter **Einstellungen → Steam-Konto (optional)** sowie eine Vergleichstabelle in `README.md`.

### Geändert
- Beim ersten Start wird ohne API-Key nicht mehr zwangsweise auf den Reiter „Einstellungen“ gesprungen – die Bibliothek lädt sofort lokal aus Steam.

## [0.11.0] – 2026-12-13

### Hinzugefügt
- Eigene Einstellung **Spiele gleichzeitig (1–32)** speziell für den Achievements-Modus (`achievements_max_parallel`, Standard: **1**), komplett unabhängig vom Parallel-Limit der Spielzeit.
- Live-Vorschau, Bestätigungsdialog und die Kachel **Läuft gerade** (`0 / 1` in der Achievements-Ansicht vs. `0 / 30` bei Spielzeit) zeigen jetzt das eigene Achievements-Limit an.

## [0.10.1] – 2026-12-13

### Behoben
- Ein Klick auf **Start** in der **🏆 Achievements**-Übersicht startet jetzt direkt den Achievements-Modus (statt auf Spielzeit zurückzuspringen), und der Knopf passt seine Beschriftung automatisch an (**▶ Start (Spielzeit)** / **▶ Start (Achievements)**).
- Live-Vorschau unter **Einstellungen → Achievement-Tempo** ergänzt, sodass sofort klar ist, was `Max. pro Spiel (0 = alle)` und `Abstand (Sek.)` bewirken.
- Im Spielzeit-Modus mit aktivierten Achievements werden Spiele ohne offene Achievements jetzt übersprungen, und servergeschützte Erfolge blockieren `achievements_done.json` nicht mehr dauerhaft.

## [0.10.0] – 2026-12-13

### Hinzugefügt
- Vollständige **Achievements-Gesamtübersicht** analog zur Stunden-Übersicht, direkt umschaltbar in der Übersicht (**⏱ Spielzeit** | **🏆 Achievements**):
  - Zeigt alle Spiele deiner Bibliothek – laufende oben, dann Spiele mit offenen Achievements (fast fertige zuerst), bereits fertige (100 %), Spiele ohne Achievements, ausgeschlossene und ausgefilterte Titel – jeweils mit `freigeschaltet / gesamt`, eigenem Fortschrittsbalken und Status.
  - Gesamtfortschrittsbalken für Achievements über die ganze Bibliothek (inkl. erledigter Spiele und Summe `freigeschaltet / gesamt`), automatisches Hintergrund-Laden per Steam-Batch-API (`GetTopAchievementsForGames`) und Live-Updates bei jedem freigeschalteten Achievement.
- **Liste anzeigen** passt sich jetzt dem aktiven Modus an (zeigt entweder die Spielzeit-Warteschlange oder alle Spiele mit offenen Achievements inkl. Restanzahl).

### Geändert
- **🏆 Nur Achievements** überspringt bereits zu 100 % fertige Spiele (sowie Titel mit 0 Achievements) jetzt automatisch ohne unnötige Worker-Starts, startet fast fertige Spiele zuerst und schaltet die Übersicht automatisch auf **🏆 Achievements**.

## [0.9.0] – 2026-12-13

### Hinzugefügt
- Einstellbares Achievement-Tempo (sowohl für **Nur Achievements** als auch beim Spielzeit-Idlen):
  - **Max. pro Spiel** (`--achievements-max`, `0 = alle`): begrenzt, wie viele Achievements pro Spiel in einem Durchgang freigeschaltet werden. Spiele mit noch offenen Achievements landen erst in `achievements_done.json`, wenn wirklich alle erledigt sind.
  - **Abstand (Sek.)** (`--achievements-delay`, `0 = sofort`): wartet eine einstellbare Anzahl Sekunden zwischen jedem einzelnen Achievement und ruft nach jedem einzelnen `StoreStats()` auf, sodass Steam getrennte Zeitstempel speichert – Stop reagiert trotzdem sofort.
- Auswählbarer gemeinsamer **Speicherort** in den Einstellungen (Standard: `Dokumente\Steam Idle Automation` – gemeinsam für Installer, Portable-`.exe` und Start aus dem Quellcode), umschaltbar zwischen **Dokumente (für alle Versionen)**, **Neben dem Programm (Portable)**, **AppData** und **Eigener Ordner…** inkl. **Wählen…** und **Öffnen**. Vorhandene `config.json` / `done.json` / `achievements_done.json` werden beim ersten Start automatisch übernommen, ohne die Originale zu löschen.

### Geändert
- Der Reiter „Einstellungen“ ist jetzt scrollbar, damit Speichern und Zurücksetzen auch bei kleineren Fenstern oder hoher Windows-Skalierung (DPI) immer erreichbar bleiben.

## [0.8.2] – 2026-12-13

### Behoben
- Achievements funktionieren jetzt auch mit `steam_api64.dll`-Kopien aus SDK 1.35–1.49, die weder `SteamAPI_SteamUserStats_v011` noch `SteamUserStats()` exportieren: Der Wrapper holt `ISteamUserStats` nun über `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` mit der exakt aus den DLL-Exporten erkannten ABI-Version (ohne Vtable-Fehlanpassung).
- `load_stats()` wartet jetzt, bis der tatsächliche Achievement-Status des Nutzers von Steam eingetroffen ist (nicht nur die Anzahl), wiederholt `StoreStats()` bei Bedarf einmal nach kurzem Callback-Pump und überspringt bei der automatischen DLL-Suche uralte Pre-1.24-DLLs ohne Flat-API.

## [0.8.1] – 2026-12-13

### Behoben
- Der Windows-Release-Workflow führt den Smoke-Test für die fertigen `.exe`-Dateien jetzt über `python packaging/build.py --smoke-test` (`subprocess.run`) statt über PowerShell aus, sodass Portable-`.exe` und Setup-`.exe` zuverlässig an GitHub Releases angehängt werden.

## [0.8.0] – 2026-12-13

### Hinzugefügt
- Lokaler Reader für den Steam-Client-Cache (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` und `userdata/<id>/config/localconfig.vdf`): findet kostenlose Lizenzen, ungespielte oder kaum gespielte Titel sowie besessene Apps/Werkzeuge, die die Steam Web API weglässt – inklusive echter lokaler Spielzeit und Achievement-Infos.
- Fertige Windows-Programme (`.exe`) – keine Python-Installation mehr nötig:
  - **Portable** (`SteamIdleAutomation-v0.8.0-portable.exe`): einzelne eigenständige `.exe`, speichert Einstellungen, Fortschritt und Protokoll direkt neben sich.
  - **Installer** (`SteamIdleAutomation-v0.8.0-setup.exe`): Inno-Setup-Installer mit Startmenü-Eintrag, optionaler Desktop-Verknüpfung, Deinstaller und sauberer Ablage der Nutzerdaten in `%APPDATA%\Steam Idle Automation`.
- Automatische Suche nach `steam_api64.dll` in deinen installierten Steam-Spielen (bevorzugt eine moderne 64-Bit-DLL mit Achievement-Unterstützung; eine manuell neben dem Programm abgelegte DLL hat weiterhin Vorrang).
- App-Icon (`assets/icon.ico`), lokales Build-Skript (`packaging/build.py`) und automatische Windows-Builds in GitHub Actions.

### Geändert
- Gepackte `.exe`-Dateien starten Hintergrund-Worker per `--worker` statt `python -m steam_idle.worker`.
- Die Bibliotheks-Zusammenfassung im Protokoll zählt jetzt alle lokal gefundenen Apps und Werkzeuge, nicht nur die installierten.

## [0.7.0] – 2026-12-13

### Hinzugefügt
- Mehr Quellen: kostenlose Lizenzen (`include_free_sub`), noch nicht von Valve geprüfte Titel, alle in einem Steam-Bibliotheksordner installierten Apps/Werkzeuge/Programme und eigene AppIDs.
- Filter in der Übersicht: Spiele, Kostenlos, Apps & Werkzeuge, Eigene AppIDs, dazu eine Namenssuche. Geidlet wird nur, was durch die Filter kommt.
- Knopf 🔄 Neu laden; die Bibliothek lädt beim Öffnen des Fensters automatisch.

### Geändert
- Die Übersicht zeigt immer die ganze Bibliothek: Typ, Stunden (gespielt / Ziel), Fortschritt in Prozent und Status (läuft, wartet, offen, fertig, ausgeschlossen, ausgefiltert) für jeden Titel. Laufende Titel stehen oben.
- Der Gesamtfortschrittsbalken gilt jetzt für die ganze Bibliothek (ausgeschlossene und ausgefilterte Titel zählen nicht mit).

### Behoben
- Eine Fehlermeldung beim Laden der Bibliothek konnte das Fenster abstürzen lassen, statt angezeigt zu werden.

## [0.6.0] – 2026-12-13

### Hinzugefügt
- Knopf „🏆 Nur Achievements“: schaltet alle Achievements aller Spiele frei, die welche haben, ohne Spielzeit zu sammeln. Jedes Spiel ist nur wenige Sekunden offen, bis zur eingestellten Anzahl gleichzeitig. Die Ausschlussliste gilt weiter; Spiele ohne Achievements werden übersprungen.
- Eigene Fortschrittsdatei `achievements_done.json`; die Fertig-Liste zeigt die freigeschalteten Achievements pro Spiel, das Protokoll die Summe des Durchgangs.
- Worker-Option `--achievements-only`.

## [0.5.0] – 2026-12-13

### Geändert
- „Überspringen ab“ ist jetzt die **Ziel-Spielzeit**: Jedes Spiel läuft nur, bis es knapp über dem Ziel liegt (+6 Minuten Puffer), z. B. 12,5 Std. gespielt und Ziel 13 Std. → läuft 0,6 Std. „Stunden pro Spiel“ ist jetzt die Obergrenze für einen Durchgang.
- Die Warteschlange beginnt mit den Spielen, die dem Ziel am nächsten sind. Die Listenansicht zeigt, wie lange jedes Spiel läuft, und die Restzeit-Schätzung nutzt die Laufzeit jedes einzelnen Spiels.
- Ein Spiel, das von der Obergrenze abgeschnitten wird, gilt nicht als erledigt und wird beim nächsten Durchgang fortgesetzt.

## [0.4.0] – 2026-12-13

### Hinzugefügt
- Live-Übersicht: Tabelle der laufenden Spiele mit Status, Laufzeit, Restzeit und Fortschrittsbalken; Kacheln für laufend, wartend, fertig und Gesamt-Restzeit; Gesamtfortschrittsbalken; Listen „Als Nächstes“ und „In diesem Durchgang fertig“.
- Modernes dunkles Design mit Reitern (Übersicht, Einstellungen, Protokoll).

### Geändert
- Einstellungen sind gruppiert und erklärt; das Test-AppID-Feld ist klar als „nur für den Test-Knopf“ markiert, und die Übersicht sagt, dass Start die ganze Bibliothek automatisch lädt.

## [0.3.0] – 2026-12-13

### Hinzugefügt
- Grafische Oberfläche (`start.bat`): Felder für API-Key (versteckt), SteamID64, Stunden pro Spiel, Spiele gleichzeitig, Spielzeitgrenze, Ausschlussliste, Achievements und Sprache; Knöpfe Test, Liste anzeigen, Start, Stop und Erledigt-Liste zurücksetzen; Live-Log und Statuszeile.
- Laden der Bibliothek über `IPlayerService/GetOwnedGames` inklusive gespielter Free-to-play-Spiele, mit klaren Meldungen bei falschem Key oder privatem Profil.
- Warteschlange mit bis zu 32 Spielen gleichzeitig, überspringt erledigte, ausgeschlossene und lange gespielte Spiele; Fortschritt in `done.json`, Einstellungen in `config.json`.
- Geschätzte Gesamtdauer in der Listenansicht.
- Sauberes Beenden aller Spiele bei Stop und beim Schließen des Fensters.
- Logdateien `steam_idle.log` (Oberfläche) und `test_worker.log` (Testskript).

## [0.2.0] – 2026-12-13

### Hinzugefügt
- Hintergrund-Worker `steam_idle.worker`: meldet sich über `steam_api64.dll` (ctypes) mit der AppID eines Spiels bei Steam an, läuft eine festgelegte Zeit und beendet sich sauber.
- Unterstützung verschiedener SDK-Versionen (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 und der alte Zugriff; optionales `RequestCurrentStats`).
- Optionales Freischalten aller Achievements (`--achievements`, standardmäßig aus).
- Beenden per Stopp-Datei, Überwachung des Elternprozesses oder Strg+C.
- `test_worker.bat`: Doppelklick-Test mit AppID 480 (Spacewar) für 2 Minuten.
- Automatische Tests mit nachgebauten Steam-Bibliotheken und ein Test-Workflow.

## [0.1.1] – 2026-12-13

### Behoben
- Der Release-Workflow lädt den Code jetzt mit reinem git, weil `actions/checkout` keine SHA-256-Repositories unterstützt.

## [0.1.0] – 2026-12-13

### Hinzugefügt
- Projektgerüst: README, MIT-Lizenz, `.gitignore`, Änderungsprotokoll.
- Automatischer Release- und Paket-Workflow (GitHub Actions).
- Installationsanleitung und Fahrplan.
- Übersetzungen von README und Änderungsprotokoll in 16 Sprachen (`docs/i18n/`).
