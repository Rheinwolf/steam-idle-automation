# Faarplan

> 🌍 [English](../../ROADMAP.md) · [Deutsch](../de/ROADMAP.md) · [Français](../fr/ROADMAP.md) · [Español](../es/ROADMAP.md) · [Italiano](../it/ROADMAP.md) · [Português (BR)](../pt-BR/ROADMAP.md) · [Nederlands](../nl/ROADMAP.md) · [Polski](../pl/ROADMAP.md) · [Русский](../ru/ROADMAP.md) · [Українська](../uk/ROADMAP.md) · [Türkçe](../tr/ROADMAP.md) · [日本語](../ja/ROADMAP.md) · [简体中文](../zh-CN/ROADMAP.md) · [繁體中文](../zh-TW/ROADMAP.md) · [한국어](../ko/ROADMAP.md) · [العربية](../ar/ROADMAP.md) · [हिन्दी](../hi/ROADMAP.md) · [Bahasa Indonesia](../id/ROADMAP.md) · [Tiếng Việt](../vi/ROADMAP.md) · [ไทย](../th/ROADMAP.md) · [বাংলা](../bn/ROADMAP.md) · [اردو](../ur/ROADMAP.md) · [Boarisch](../bar/ROADMAP.md) · [Plattdüütsch](../nds/ROADMAP.md) · **Schwyzerdütsch**

[← Zrugg zur Startsiite](README.md)

Jedi Version mit dem, was si bracht hät. D Einzelheite stönd im [Änderigsprotokoll](../de/CHANGELOG.md).

| Version | Inhalt | Status |
|---|---|---|
| 0.0.1 | Erschte Commit: s Repository mit sinere README | ✅ |
| 0.0.2 | Projektgrüscht, Lizänz, Dokumentation, Übersetzige | ✅ |
| 0.0.3 | Fix: Release-Workflow für s SHA-256-Repository | ✅ |
| 0.0.4 | Hindergrund-Worker (`steam_api64.dll` per `ctypes`, mehreri SDK-Versione, optionali Achievements) | ✅ |
| 0.0.5 | Tkinter-Oberflächi, Bibliothek lade, Filter, Warteschlange, Fortschrittsdatei, `start.bat` | ✅ |
| 0.0.6 | Moderns dunkels Design mit Live-Übersicht: laufendi Spiel, Reschtziit, Fortschrittsbalke | ✅ |
| 0.0.7 | Ziil-Spielziit: jedes Spiel lauft nume bis knapp über s Ziil, di chürzischte zerscht | ✅ |
| 0.0.8 | Modus „Nume Achievements“: Achievements freischalte, ohni Spielziit z sammle | ✅ |
| 0.0.9 | Ganzi Bibliothek: gratis Lizänze, installierti Apps/Wärchzüüg, eigeni AppIDs, Filter, Fortschritt über di ganz Bibliothek | ✅ |
| 0.1.0 | Vollständigi lokali Steam-Bibliothek (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), automatischi `steam_api64.dll`-Suechi, Portable- & Installer-`.exe` | ✅ |
| 0.1.1 | Fix: Windows-Release-Churztescht i GitHub Actions | ✅ |
| 0.1.2 | Fix: Achievements au mit Steam-SDK-1.35–1.49-DLLs (über ISteamClient) | ✅ |
| 0.1.3 | Achievement-Tämpo (Max. pro Spiel & Abstand i Sek.) und wählbare gmeinsame Speicherort (`Dokumente\Steam Idle Automation`) | ✅ |
| 0.1.4 | Vollständigi Achievements-Übersicht (`freigeschaltet / gesamt`, Fortschrittsbalke, offeni & fertigi Spiel, Live-Updates) | ✅ |
| 0.1.5 | Start-Chnopf kännt de aktuell Modus, Vorschau vom Achievement-Tämpo | ✅ |
| 0.1.6 | Eigets `Spiele gleichzeitig` für Achievements (Standard 1), unabhängig vo de Spielziit | ✅ |
| 0.1.7 | Optionale API-Key (sofortige Lokal-Modus + Vergliich vo Vor- und Naateil, Hybrid-Modus bliibt mit Key aktiv) | ✅ |
| 0.1.8 | Automatischs Ufruume vo Steam-Reschte (lääre Shader-Cache & Registry bi nöd installierte Spiel), UI-Hiiwiis & Steam-Neustart per Klick | ✅ |
| 0.1.9 | **🎁 Free Packages & Automatik-Pipeline:** Detaillierti Suechi & Filter (ALLI / ohni Demos / Achievements / SteamDB-Import) → Dezuetue (50/Std.-Hindergrund-Loop) → Reload → Achievements → Spielziit | ✅ |
| 0.2.0 | **🎁 Free-Packages-Live-Übersicht & Sortierig nach de meischte Achievements:** 6-Spalte-Live-Tabälle mit Grund/Detail, `🏆 Meiste Achievements zuerst`, CookieJar-Fix, Session-Tescht & zueverlässigi Cooldown-Erkännig | ✅ |
| 0.2.1 | **🎁 Free Packages under Übersicht, ufgruumti Iistellige & Cooldown-Auto-Tescht:** Kompakti Übersicht & Filter als 3. Register under Übersicht (`⏱` / `🏆` / `🎁`), Web-Session & Pipeline i de Iistellige, iistellbare 60-Sek.-Cooldown-Tescht & Neustart vo vorne | ✅ |
| 0.2.2 | **Gmeinsame 32-Slot-Pool, tränntes Start/Stop, `0 = aus` / Ändlos-Modus & Live-Stream für ALLI Free Packages + Cache:** Unabhängigi Runner für Spielziit, Achievements & Free Packages mitsamt `32/32`-Warnig, Extras-Checkbox entfernt, Ächtziit-Stream & `free_cache.json` ohni `x/50`-Gränze | ✅ |
| 0.2.3 | **Lernendi ETA i allne 3 Modi (`eta_stats.json`):** Reschtduur & Fertig-Ziitpunkt für Spielziit, Achievements & Free Packages (mit grober Startschätzig & mehrtägiger Rhythmus-Kalibrierig, wo immer gnauer wird) + Live-Scan-ETA | ✅ |
| 0.2.4 | **Virtualisierti Komplett-Lischte (`VirtualTable`, 60 FPS für 66.000+ Iiträg):** Alts 450-Ziile-Limit entfernt – alli gladene Free Packages mitsamt `#`-Rangspalte & Live-Ziileberiich scrollbar + virtualisierti Spielziit-/Achievement-Tabälle & `packageinfo.vdf`-Cache | ✅ |
| 0.2.5 | **Auto-Aktualisierig (Start & im Lauf) + Standby-Modus:** Ladt bim Start immer frisch, aktualisiert im Lauf regelmässig (Standard 3 Min.) und diräkt nach Free-Packages-Claims und wartet nach em Abschluss i **⏸ Standby** uf neui Spiel, bis me s vo Hand stoppt | ✅ |
| 0.2.6 | **Usfallsichere 100-%-Free-Packages-Scanner:** Wartet `HTTP 429` automatisch ab, mit Live-Countdown & adaptivem Tämpo, und probiert s bi `5xx` / Timeouts / `IncompleteRead` & lääre Zwüschesiite vo sälber namal, demit Scans über 10.000–66.000+ Pakete ohni Abbruch bis 100 % durelaufed | ✅ |
| 0.2.7 | **Ziilemarkierig + Doppelklick uf Steam-Siite, Worker-UTF-8-Fix & 100-%-Scan:** Klick markiert di ganz Ziile, Doppelklick (`Enter`) macht d Steam-Store-Siite uf; `cp1252`-Crash im Worker behobe; deterministische `Released_DESC`-Scan ohni ~30-%-Relevanz-Duplikat + nöd-blockierendi Session-Warnig | ✅ |
| 0.2.8 | **Iibaute Steam-Mini-Browser-Login & automatischi 24-Std.-Erneuerig (`steam_login.py`):** Ein-Klick-Chnopf `🌐 Steam-Login` (Edge/Chrome/Brave) list & prüeft `sessionid` + `steamLoginSecure` automatisch ohni F12-DevTools + stilli 24-Std.-Erneuerig im Hindergrund | ✅ |
| 0.2.9 | **Mini-Browser Windows-11-Edge-Fix:** Behebt de vorziitig Abbruch dur de Compat-Layer-Relaunch vo Edge (`--edge-skip-compat-layer-relaunch`), überwacht Fänschter diräkt per CDP, macht suuber über `Browser.close` zue ohni alti Prozäss und leitet uf d Steam-Store-Startsiite um | ✅ |
| 0.3.0 | **Iistellbars fortlaufends Debug-Protokoll (`debug_log.py`):** 3 wählbari Stufe (**Us** / **Nume Wichtigs** / **Komplett ALLES** mitsamt `worker --debug`, HTTP/CDP/Pool/Crash-Hooks) i enere fortlaufende `steam_idle.log` mit Läärziile bi jedem Neustart, automatischer Schwärzig vo Gheimniss & schneller **📜 Protokoll**-Toolbar | ✅ |
| 0.3.1 | **Cooldown-sichers 3×-Auto-Überspringe & klickbari „Übersprunge“-Detail-Lischte:** Überspringt einzelni Free Packages, wo sich nöd iilöse laand oder regional gsperrt sind, automatisch nach 3 bestätigte Einzel-Ablehnige (mit rotierende Cooldown-Probes), speicheret alli Gründ i `claimed_free.json` und macht **`X übersprungen ↗`** under **Dezuetaa** aaklickbar (Filter, Suechi, Steam-Link & **↻ Namal probiere**) | ✅ |
| 0.3.2 | **Immer sichtbari, grösseri & kontraschtriichi Scrollbalke:** 10-%-Mindeschthööchi (`virtual_table.py`) au bi 25.000–100.000+ Ziile (nie wider 1-px-Strich), breite (~19 px) stahlblaue Steam-Stil mit Griff-Linie, vorrangigi Rächts-Verankerig und duurhafte Scrollbalke im Register **📜 Protokoll** | ✅ |
| 0.3.3 | **Rächtsklick-Kontextmenü zum Überspringe vo Hand:** Rächtsklick uf jedes Paket i **🎁 Free Packages** büütet **⏭ Paket überspringe** (bzw. rückgängig), Steam-Link & ID-Kopie – würkt sofort au im laufende Cooldown und staat als **👤 Vo Hand übersprunge** i **`X übersprungen ↗`** | ✅ |
| 0.3.4 | **Zuefällige Kontrolltescht us de Gsamtlischte gäge 3+ gsperrti Pakete hinderenand:** Prüeft vor eme Cooldown bi 3× `HTTP 500` bis zu 2 frischi Zuefallspakete us em ganze Katalog (au bi 10+ gsperrte Spiel ganz obe kei Hangebliibe; Cooldown-Probes ebefalls zuefällig) | ✅ |
| 0.3.5 | Fehlgschlageni Zuefallstescht gumped a iren alte Platz zrugg (kei hangede grüene Ziile), klareri Tabällefarbe | ✅ |
| 0.3.6 | Wählbari Achievements-Reihefolg (7 Modi + Live-Neumischle) | ✅ |
| 0.3.7 | Achievements-Tabälle entspricht 1:1 de Start-Warteschlange, Rächtsklick „namal prüefe“ | ✅ |
| 0.3.8 | Stabili Version für alli Plattforme: Windows x64, macOS Apple Silicon, Linux x86_64 und ARM64 | ✅ |
| 0.3.9 | Dunkli Windows-Titelleischte, suuberi Uswahllischte, einzelni Iiträg per Rächtsklick starte und dezuetue | ✅ |
| 0.4.0 | Free Packages schiebed neui Spiel live i Spielziit und Achievements | ✅ |
| 0.4.1 | Fix: S Zuemache vo eme maximierte Fänschter klickt nüme is Fänschter dehinder | ✅ |
| 0.4.2 | Neui Usgab: nativi Flutter/Dart-Desktop-App | ✅ |
| 0.4.3 | Flutter-Usgab: alli Funktione vo de Python-App, dezue Regressionstescht | ✅ |
| 0.4.4 | Flutter-Usgab: alli Iistellige, Cover-Cache, vollständigs Debug-Protokoll und Windows-Installer | ✅ |
| 0.4.5 | Free Packages: Live-Statistik, Scan-Iistellige diräkt vor Ort, 8 Sortierige | ✅ |
| 0.4.6 | Free-Packages-Lischte gflickt: Achievements, Sortierig, Pausegründ, Näme, AppID und Uswahl | ✅ |
| 0.4.7 | Flutter: Iistellige, wo nume gspeicheret worde sind, würked jetzt würkli, Sicherheitsfrage, „Lischte zeige“ und „Sitzig teschte“ | ✅ |
| 0.4.8 | Flutter: Rächtsklick-Menüs, kompletti Übersprunge-Lischte, Erchlärtext, eigene Dateordner, Store-Scan-Reihefolg | ✅ |
| 0.4.9 | Flutter-App uf Änglisch und Tüütsch mit Spraachumschalter | ✅ |
| 0.5.0 | Python-App: Reihefolg vo de Free-Packages-Lischte, Status-Register und klickbari Chachle | ✅ |
| 0.5.1 | Spiel, wo Steam ablehnt, werded im Achievements-Lauf übersprunge | ✅ |
| 0.5.2 | Trännti Installer für Python und Flutter, richtigi Versionsaagabe | ✅ |
| 0.5.3 | Python/Tkinter und Flutter/Dart werded zwei eigeständigi Programm | ✅ |
| 0.5.4 | Di ganz Bibliothek wird wider gfunde (de neu, ufteilt appinfo-Cache vo Steam) | ✅ |
| 0.5.5 | Spielziit-Reihefolg (wenigschti Reschtziit zerscht) und zueverlässige Stopp am Ziil | ✅ |
| 0.5.6 | Ei Lischte i de Startreihefolg, Achievements-Register, Flutter Portable als ei EXE | ✅ |
| 0.5.7 | 📱 Handy-Färnbedienig für beidi Programm | ✅ |
| 0.5.8 | Kombi-Setup für beidi Programm; jedes Setup isch au de Updater | ✅ |
| 0.5.9 | Es Suechfäld i jedere Tabällespalte | ✅ |
| 0.6.0 | S ächt Limit vo Steam für Gratis-Lizänze, HTTP-403-Fix, alli 84 Ergebniscodes | ✅ |
| 0.6.1 | Portable-Versione für Linux (AppImage) und macOS (ZIP) | ✅ |
| 0.6.2 | Eigeni Spiel us em Steam-Konto, Prüefig vor em Dezuetue, Filter für Ignoriere und Wunschlischte | ✅ |
| 0.6.3 | Gschützti Achievements werded übersprunge, Rückerstattigsschutz | ✅ |
| 0.6.4 | Steam-Login-Cookies i de Windows-Aamäldeinformationsverwaltig | ✅ |
| 0.6.5 | 📱 Handy-App für s Android und s iPhone | ✅ |
| 0.6.6 | Free Packages: nume Gratis-Aktione, Demos würkli us | ✅ |
| 0.6.7 | Achievement-Aasicht pro Spiel: einzelni Achievements freischalte oder sperre | ✅ |
| 0.6.8 | Natürlichs Freischalte: hüüfigschti zerscht, zuefälligi Pause | ✅ |
| 0.6.9 | Wächter-Modus: holt ziitlich begränzti Gratis-Aktione automatisch | ✅ |
| 0.7.0 | Gratis-Lizänze ufruume | ✅ |
| 0.7.1 | Sammelcharte farme | ✅ |
| 0.7.2 | Idlen pausiert, während du sälber spilsch | ✅ |
| 0.7.3 | Nutzt d steamclient64.dll vo Steam sälber | ✅ |
| 0.7.4 | Vil Steam-Keys uf eimal iilöse | ✅ |
| 0.7.5 | Wunschlischte und Aagebots-Alarm | ✅ |
| 0.7.6 | Speicherplatz und Installatione | ✅ |
| 0.7.7 | Verschlüssleti Handy-Färnbedienig (TLS mit Zertifikats-Pinning) | ✅ |
| 0.7.8 | Spielstand-Verwaltig | ✅ |
| 0.7.9 | Laufendi Spiel zeiged de aktuell Lauf nüme doppelt | ✅ |
| 0.8.0 | Optionals Ufruume vo de Bibliothek, gschiiders Ufruume vo de Gratis-Lizänze | ✅ |
| 0.8.1 | Gschiideri mehrstufigi Reschtziit-Schätzig, wo din Rhythmus lernt | ✅ |
| 0.8.2 | Zertifikat us bewährte Bibliotheke (kei eigeni Kryptografie) | ✅ |
| 0.8.3 | Idle-Ziil „Priis pro Stund“ | ✅ |
| 0.8.4 | Prüefti Updates, sichereri Handy-Färnbedienig, Code-Scan prüeft | ✅ |
| 0.8.5 | Statistik-Dashboard mit Kontowärt | ✅ |
| 0.8.6 | Community-Standards, Vorlaage und es Wiki i 17 Spraache | ✅ |
| 0.8.7 | Vollständigs Wiki: 12 Siite i 17 Spraache | ✅ |
| 0.8.8 | Wiki vorläufig zruggnaa | ✅ |
| 0.8.9 | Free Packages laufed nach eme Internetusfall wiiter | ✅ |
| 0.9.0 | Vollständigs Wiki: 12 Siite i 17 Spraache | ✅ |
| 0.9.1 | Autostart mit em PC, nach eme Neustart wiitermache, Offline-Alarm am Handy | ✅ |
| 0.9.2 | DLC und Mods ohni ires Basisspiel werded erkännt | ✅ |
| 0.9.3 | Gratis Basisspiel zerscht, die zum Zale übersprunge, „Übersprungeni namal probiere“ gflickt | ✅ |
| 0.9.4 | Gschützti Achievements namal probiere, Neu-lade-Dialog für Free Packages | ✅ |
| 0.9.5 | Free-Packages-Cache läsbar gspeicheret (ein Iitrag pro Ziile) | ✅ |
| 0.9.6 | Gschützti Achievements per Menü im eigene Register namal probiere | ✅ |
| 0.9.7 | Ehrlichi Zeller bim Sueche, Dialog gönd über em App-Fänschter uf | ✅ |
| 0.9.8 | En klare Grund für jedi Store-Siite ohni Gratis-Lizänz | ✅ |
| 0.9.9 | S Setup macht zerscht s laufend Programm zue, bhaltet d Desktop-Verchnüpfig, Design-Alpha-Look | ✅ |
| 1.0.0 | Early Access wird erkännt, Steam entscheidet über s Aktivierigslimit | ✅ |
| 1.0.1 | S Design-Alpha-Setup zeigt e Live-Lischte vo de kopierte Dateie | ✅ |
| 1.0.2 | Absturzsichers Speichere i beidne Apps, Release-Sperri | ✅ |
| 1.0.3 | Pakete werded i de Reihefolg vo de Lischte dezuetaa | ✅ |
| 1.0.4 | Jedes Release baut gnau de Commit, wo s gstartet hät | ✅ |
| 1.0.5 | Kei falschs „Sitzig abgloffe“ am Limit vo Steam | ✅ |
| 1.0.6 | Iistelligssiite i bis zu drüü Spalte uf breite Bildschirm | ✅ |
| 1.0.7 | Gsamt-Reschtziit für alli drüü Modi | ✅ |
| 1.0.8 | Kombinierts Ziil, s Ziil während em Lauf live ändere | ✅ |
| 1.0.9 | Achievement-Zellig wie im Steam-Profil (abschaltbar) | ✅ |
| 1.1.0 | 🤖 KI-Assistänte (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … chönd s Programm läse und (optional) stüüre | ✅ |
| 1.1.1 | „Claude Desktop verbinde“ findt de neu Claude-Dateordner | ✅ |
| 1.1.2 | Lauft näbed de Uhr wiiter (Tray-Symbol mit Übersicht), merkt sich s Fänschter | ✅ |
| 1.1.3 | Steam-Profil-Prüefig i de Iistellige erchlärt und neu startbar; Profil-Zahl korrigiert | ✅ |
| 1.1.4 | Faarplan wider vollständig, jedes Release wird es GitHub-Deployment | ✅ |
| 1.1.5 | Windows-.exe mit eigenem Bootloader und Datei-Infos (Härsteller Rheinwolf), weniger Fehlalarm vom Defender | ✅ |
| 1.1.6 | Jedes Release überchunnt au sis Package; alti Releases als Deployments naatreit | ✅ |
| 1.1.7 | Jedi JSON-Datei läsbar und sortiert A–Z / 0–∞, neui Iiträg a irem Platz | ✅ |
| 1.1.8 | Nativi Windows-ARM64-Downloads für beidi Programm (Steam-Worker bliibt x64) | ✅ |
| 1.1.9 | Ganze Steam-Katalog cache (aktualisiere / neu mache) und eigene Cache-Ordner | ✅ |
| 1.2.0 | Katalog erfasst jedi App (Demos, DLC, Mods …) mit Store-Aagabe und Statistik-Fänschter | ✅ |
| 1.2.1 | Es gmeinsams Änderigsprotokoll: gmeinsami Änderige nume eimal | ✅ |
| 1.2.2 | Handy-Kopplig mit Windows verschlüsslet, Eimal-Codes, PC wird widergfunde, eigets TOTP-Passwort, App-Startbildschirm | ✅ |
| 1.2.3 | Flutter-Fix: S Verschlüssle vo alte Iistellige blockiert config.json nüme | ✅ |
| 1.2.4 | Es animierts Windows-Setup für beidi Programm (x64/ARM64), Einzeldateie i enere ZIP | ✅ |
| 1.2.5 | Update i Sekunde ohni Installer: Download im Hindergrund, ein Klick, laufendi Spiel laufed wiiter | ✅ |
| 1.2.6 | Flutter-Programm uf Linux und macOS, je eis Setup für Linux (.run) und macOS (.dmg) | ✅ |
| 1.2.7 | Steam-Aamäldig überstaat Updates, s Zuemache vom Login-Fänschter klemmt de Chnopf nüme | ✅ |
| 1.2.8 | Steam-Profil-Prüefig umfasst wider de ganz Katalog (Zaale zerscht, 429 bremst) | ✅ |
| 1.2.9 | D steamclient64.dll vo Steam sälber isch überall Standard (Spiel-DLL = Debug-Option) | ✅ |
| 1.3.0 | Jedes Deployment nännt sini Version, kei Lucke meh | ✅ |
| 1.3.1 | Alli Caches i einere SQLite-Datei (steam_cache.db), Cache-Verwaltig i de Iistellige | ✅ |
| 1.3.2 | Vollständigs Windows-Release vo 1.3.1 (Flutter-Tescht au under Windows) | ✅ |
| 1.3.3 | Immer di neuscht SQLite i beidne Programm, Version i de Cache-Verwaltig | ✅ |
| 1.3.4 | Cache-Verwaltig live und korrekt, Free-Packages-Cache mit allne Arte | ✅ |
| 1.3.5 | Vorab-Windows-Setup für jede Pull Request (vor em Release teschte) | ✅ |
| 1.3.6 | AES-256-Verschlüsslig vo allne Gheimniss uf jedem System + Umzugspaket (Argon2id) | ✅ |
| 1.3.7 | Statistik- & Achievement-Editor (Wärt ändere wie SAM/SGI, Sicherige, 20 Optione) | ✅ |
| 1.3.8 | Idle-Ziitplän: wänn jedi Funktion dörf laufe (Regle, pro Funktion, Ziitruum) | ✅ |
| 1.3.9 | Spielständ usserhalb vo de Steam Cloud us de Ludusavi-Datebank | ✅ |
| 1.4.0 | Python-Oberflächi i 17 Spraache, folgt de Systemspraach | ✅ |
| 1.4.1 | Savegame-Editor (JSON/INI/XML/plist/SQLite/Registry/Hex, Sicherig vor jedere Änderig, 22 Optione) | ✅ |
| 1.4.2 | Nativi iPhone-App mit Liquid Glass (iOS 26), neui App-Symbol, 26 Design-Optione | ✅ |
| 1.4.3 | Flutter-Oberflächi i 17 Spraache, folgt de Systemspraach | ✅ |
| 1.4.4 | Fix: S Python-Fänschter isch bi „Update sueche“ iigfrore | ✅ |
| 1.4.5 | Fix: Free Packages zeigt kei unveröffentlichti („Demnächscht“) Spiel meh | ✅ |
| 1.4.6 | Cache & Steam-Katalog a eim Platz, Profil-Prüefig fangt nüme bi de Bibliothek neu aa | ✅ |
| 1.4.7 | Eigets Register Spielständ: ganzi Bibliothek duresueche, Spielständ mit eim Klick bearbeite, sichere oder ufmache; Rächtsklick → Spielstand bearbeite | ✅ |
| 1.4.8 | Fix: S Muusrad hät s Fänschter hinder eme Dialog mitgscrollt | ✅ |
| 1.4.9 | Register Store-Suechi: ganze Steam-Katalog, Filter, Vorlaage, Bibliotheksspiel usblände | ✅ |
| 1.5.0 | Update-Fänschter zeigt gmeinsami Änderige; Ein-Klick-Update au bi Installation für alli Benutzer | ✅ |
| 1.5.1 | Free Packages: Fiinfilter nach Bewärtig, Tags und Spraach, Playtests, Pause bim Spile | ✅ |
| 1.5.2 | Idlen pausiert, während du uf eme andere Grät spilsch (z. B. Steam Deck) | ✅ |
| 1.5.3 | Sammlige fülled sich nach Regle vo sälber (Demos, 100 %, Genre, Tags, Bewärtig …), mit Vorschau und Backup | ✅ |
| 1.5.4 | Freischalt-Tämpo wie duregspilt: Reihefolg und Pause us wältwiite Quote oder em öffentliche Profil vo eme Fründ | ✅ |
| 1.5.5 | Kommandoziile und Server-Modus ohni Fänschter, dezue es Docker-Image mit Steam | ✅ |
| 1.5.6 | KI-Assistänte au im Flutter-Programm; ächts Claude-Plugin i jedem Release; Verbinde-Fänschter mit Lämpli | ✅ |
| 1.5.7 | Spielständ im Klartext, Cheat-Menü für 20 Spiel, Mods us em eigene GitHub-Repository (nume Offline-Spiel) | ✅ |
| 1.5.8 | Neus Python-Fänschter (Qt) mit Designs, Farbumlauf und flüssigem Scrolle; s klassisch Fänschter bliibt erreichbar | ✅ |
| 1.5.9 | Zwüsched eigene Steam-Konte ohni Passwort wächsle; jedes Konto mit eigene Lischte und Iistellige | ✅ |
| 1.6.0 | Es animierts Setup für Linux: beidi Programm, x86_64 und ARM64 i einere Datei | ✅ |
| 1.6.1 | Sammelcharte, Inventar und Community-Märt i eim Fänschter: Priis, Edelstei-Wärt, fählendi Charte, Verchaufe nume nach dim Ja | ✅ |
| 1.6.2 | Hälfer für Steam-Events: was de Sale gratis git, was no offe isch, Termin und Erinnerige; Entdeckigslischte uf Wunsch | ✅ |
| 1.6.3 | Screenshots verwalte (sichere, zrugghole, exportiere, dezuetue) und Workshop-Dateie mitsamt Reschte vo deinstallierte Spiel | ✅ |
| 1.6.4 | Idle-Ziil „so lang, wie me zum Durespile bruucht“ (IGDB oder eigeni Ziite) mit Spalte i de Bibliothek | ✅ |
| 1.6.5 | Schnällschti 100 % i de Bibliothek, Aaleitigssuechi für jedes Achievement, Diagramm vo dine Freischaltige | ✅ |
| 1.6.6 | Freii Achievement-Plätz für Spielziit bruuche | ✅ |
| 1.6.7 | Flutter-Programm: nach eme Update sofort bedienbar, laufendi Spiel bliibed sichtbar, s Fänschter gaat uf em richtige Monitor uf | ✅ |
| 1.6.8 | Fählendi Spielbilder vo Steam und SteamGridDB, Bilder i de Python-Bibliothekslischte | ✅ |
| 1.6.9 | Steam-Familie: usgleenti Spiel mit Bsitzer und vorsichtigi Regle für s Idlen | ✅ |
| 1.7.0 | Alli neue Funktione zäme teschtet: teilti Plätz, chliini Fänschter und tüütschi Reschte behobe | ✅ |
| 1.7.1 | Update-Fänschter mit em ganze Änderigsprotokoll i dinere Spraach; unfertigi Releases werded übersprunge | ✅ |
| 1.7.2 | Neus Fänschter: flüssigs Scrolle, Filter ohni Warteziit, Bilder vorab glade; Spiel laufed bim Fänschterwächsel wiiter | ✅ |
| 1.7.3 | S Setup aktualisiert, während Spiel laufed | ✅ |
| 1.7.4 | Uf Wunsch d Bilder vom ganze Steam-Store im Voruus: Grössi vorher gmässe, aahalte und wiitermache | ✅ |
| 1.7.5 | Spiel ohni Lizänz gälted als prüeft, statt ewig offe z bliibe | ✅ |
| 1.7.6 | Ziilenummere ganz links i jedere Spiellischte, nume als Orientierig bim Scrolle | ✅ |
| 1.7.7 | Automatischi Updates: us, nume lade oder vo sälber installiere, mit eigene Suechziite und ohni Windows-Aafrag | ✅ |
| 1.7.8 | Store-Bilder laded wider, nachdem Steam mit sim Bild-Server züglet isch, und Fähler nänned de waar Grund | ✅ |
| 1.7.9 | S neu Fänschter isch sortiert und kompakt: eigeni Menüiiträg, zentrierti Iistellige, Zoom für Lischte und Fänschter | ✅ |
| 1.8.0 | Automatischi Updates warted nüme uf Free Packages, wo nachher det wiitermacht, wo s gsi isch | ✅ |
| 1.8.1 | Free Packages lauft nach eme Update au dänn wiiter, wänn d Steam-Aamäldig nöd gspeicheret isch | ✅ |
| 1.8.2 | Spielziit wird nume eimal zellt: richtigi Stunde nach Update, Stopp und Pause | ✅ |
| 1.8.3 | Alli Ordner i einere Übersicht: jede a en eigene Ort verschiebe, sicher kopiert und vergliche | ✅ |
| 1.8.4 | Neui Gratis-Pakete chömed live us de Änderigslischte vo Steam und stönd ganz vorne i de Schlange | ✅ |
| 1.8.5 | Updates chönd sich per Push mälde, statt dass me si suecht; di fescht Suech-Uhrziit isch wägg | ✅ |
| 1.8.6 | Nach eme Update chunnt s Fänschter maximiert und uf sim Monitor zrugg, au wänn s minimiert gsi isch | ✅ |
| 1.8.7 | S Symbol näbed de Uhr isch da, solang s Programm lauft | ✅ |
| 1.8.8 | Push-Mäldige ufs Handy, au wänn d Handy-App zue isch, dezue en Alarm, wänn de PC verstummt | ✅ |
| 1.8.9 | Charte-Märt: höchschts Chaufaagebot, neui Priis für eigeni Aagebot, Booster-Packs härstelle und ufmache, Community-Aamäldig gflickt | ✅ |
| 1.9.0 | Durespilziit, Steam Deck und ProtonDB i de Store-Suechi und de Sammligs-Regle, Vorlaage „Gmeischteret“ und „Abbroche“ | ✅ |
| 1.9.1 | Abzeiche zeiged, welli fählende Charte de Bot vo SteamCardExchange a Lager hät, mit Link (es werded kei Tuuschaagebot verschickt) | ✅ |
| 1.9.2 | Steam Deck: Es Decky-Plugin zeigt de Idle-Status im Spielmodus und startet oder stoppt de PC | ✅ |
| 1.9.3 | Inventar als grosses Register: filtere, schütze und alles verchaufe, was du nie bruuchsch | ✅ |
| 1.9.4 | Stolperdraat: D App merkt sälber, wänn Steam kei Spielziit zellt oder anderi Stunde zeigt | ✅ |
| 1.9.5 | Ranglischte-Jäger uf de Statistiksiite: Gsamtspielziit, laufende Countdown zum nächschte Ziil, eigene Rang-Titel | ✅ |
| 1.9.6 | Jede Morge en Bricht ufs Handy: Stunde, neui Gratis-Spiel, Achievements und Fähler sit geschter | ✅ |
| 1.9.7 | Ein Chnopf stoppt alles, en zweite beändet zuesätzlich s Programm richtig | ✅ |
| 1.9.8 | Jaaresrückblick: d Personalakte vo dim PC mit Stunde, Schichte und Arbetszügnis, nume us ufzeichnete Date | ✅ |
| 1.9.9 | Mäldig, wänn du sälber es 33. Spiel startisch; es Idle-Spiel chan Platz mache | ✅ |
| 2.0.0 | Steam-Aamäldig erneueret sich rächtziitig sälber; lauft si doch ab, wartet nume Free Packages | ✅ |
| 2.0.1 | Ranglischte-Jäger au im klassische Fänschter, überall di gliich Gsamtspielziit, s Steam-Limit i dinere Spraach erchlärt | ✅ |
| 2.0.2 | Vil weniger Arbetsspeicher: De Steam-Katalog liit nume no eimal im RAM, uf Wunsch nume sin aktive Teil | ✅ |
| 2.0.3 | Bi Steam über s Handy aamälde: Ein Tipp macht d Steam-App uf, Free Packages macht wiiter | ✅ |
| 2.0.4 | Schnällere Start vom Python-Programm: zerscht Fänschter, Übersicht und laufendi Spiel, de Rescht nachenand | ✅ |
| 2.0.5 | iPhone-App: Jedi Charte und jedes Spiel macht e Siite uf, iOS-27-Design, Live-Aktivität, Widgets, Siri; di gliiche Siite uf Android | ✅ |
| 2.0.6 | iPhone-App heisst jetzt *Idle Remote*, Demo ohni PC, vorbereitet für TestFlight und AltStore PAL | ✅ |
| 2.0.7 | Flüssigs neus Fänschter vom Python-Programm: Designs, Siite und Lischte reagiered sofort, laufendi Spiel sind grüen | ✅ |
| 2.0.8 | Playlists mit bis zu 32 Lieblingsspiel, wo laufed, bis du si stoppsch, und en Modus nume für zalti Spiel | ✅ |
| 2.0.9 | PC-Belüüchtig (RGB): Tastatur, Muus und Lüfter zeiged de farbig Umlauf vom Fänschter | ✅ |
| 2.1.0 | Spielziit-Lischte mit de Register Alli, Offe, Fertig und Übersprunge, immer live | ✅ |
| 2.1.1 | Store-Suechi nach günschtige Spielpaket mit Priis pro neuem Spiel, markierti Spiel chömed zäme i de Steam-Warechorb | ✅ |
| 2.1.2 | Steam Ladder im Ranglischte-Jäger: din Platz i Wält, Region und Land und wen du als Nächschts überholsch | ✅ |
| 2.1.3 | Ordner-Umzug: Balke lauft durchgehend; Pop-ups gönd det uf, wo s Programm isch; ganzes Änderigsprotokoll offline | ✅ |
| 2.1.4 | Ein Bilder-Bestand für alli Fänschter; Spiellischte, Wunschlischte, Inventar und Priis sind nach em Start sofort da; alli Caches i einere Tabälle | ✅ |
| 2.1.5 | Alte Dateordner nach neuem Windows verbinde: s Programm erkännt en und füert en zäme, überschribe wird nüt | ✅ |
| 2.1.6 | Handy-Färnbedienig underwägs ohni VPN: über es Poschtfach im eigene gratis Cloudflare-Konto; Tailscale bliibt als Option mit Schritt-für-Schritt-Hilf | ✅ |
| 2.1.7 | Idle-Spiel mached vo sälber Platz, wänn du es Spiel startisch, es bliibt bi 32; kei 33 Spiel nach eme Update | ✅ |
| 2.1.8 | Achievements werded während eme Lauf nume eimal zellt; Spielziit und Statusziile passed zur offene Aasicht; s klassisch Fänschter zeichnet ohni Ruckle | ✅ |
| 2.1.9 | Paket-Katalog: jedes Paket uf Steam i de Cache-Datebank, frisch ghalte dur d Änderigslischte vo Steam | ✅ |
| 2.2.0 | Änderigsprotokoll: unfertigi Versione sind markiert, und jedi älteri Version laat sich zrugghole | ✅ |
| 2.2.1 | Tabälle im Achievements-Register: Bibliothek, Free Packages und alli Spiel uf Steam, jewiils mit dem, was s Steam-Profil zellt | ✅ |
| 2.2.2 | Handy-Färnbedienig: D Adrässlischte seit, was mit Cloudflare isch und öb s iigrichtet isch | ✅ |
| 2.2.3 | Handy-Färnbedienig: ei Charte für dihei und underwägs, feschti Adrässe und Aazeig vom aktuelle Wäg | ✅ |
| 2.2.4 | Handy-App: startet diräkt bim Haupt-PC, d Übersicht isch abschaltbar, de Verbindigswäg wird aazeigt | ✅ |
| 2.2.5 | Neui README: Abzeiche, App-Symbol und Bilder | ✅ |
| 2.2.6 | Handy-App: Ping-Chnopf mit de Millisekunde zum PC und zrugg, Änderigslischte per Tipp uf d App-Version | ✅ |
| 2.2.7 | Teilti Plätz: S Spiel, wo am wiitischte vom Ziil wägg isch, macht Pause, es fascht fertigs wartet nach eme Neustart nüme | ✅ |
| 2.2.8 | Eis Fänschter für s PC-Programm, das mit Qt; klassischs Fänschter und Flutter-Programm für de PC überchömed es Abschids-Release | ✅ |
| 2.2.9 | Eis Programm für de PC, Teil 1: S Flutter-Programm wird nüme baut | ✅ |
| 2.3.0 | Eis Programm für de PC, Teil 2: Quellcode entfernt | ✅ |
| 2.3.1 | Eis Programm für de PC, Teil 3: De Rescht isch entfernt | ✅ |
| 2.3.2 | Eis Programm für de PC: S Flutter-Programm isch nüme debii, d Handy-Apps bliibed | ✅ |
| 2.3.3 | Ping-Verlauf: Jedi Mässig wird uf em PC gspeicheret, i beidne Richtige, und i de Handy-App aazeigt | ✅ |
| 2.3.4 | Neui Bilder i de README: Eis Programm für de PC | ✅ |
| 2.3.5 | Updates guet sichtbar: Chnöpf i de Titelleischte, Windows-Mäldig mit Countdown und e Charte, solang s Fänschter wägg isch | ✅ |
| 2.3.6 | Fähler us em Alltag: Dateie, wo grad bruucht werded, vo Steam abglehnti Spiel und d Aamäldig am Märt | ✅ |
| 2.3.7 | Mäldige diräkt us de Handy-App, ohni ntfy: uf Android sofort, für s iPhone vorbereitet | ✅ |
| 2.3.8 | Inventar duurhaft gmerkt: Inhalt, Priis, Priisverlauf und uf Wunsch de ganz Steam-Märt | ✅ |
| 2.3.9 | S Fänschter früürt bim Uftue vom Changelog nüme ii | ✅ |
| 2.4.0 | Verlauf pro Gägestand im Inventar: wie vil du ghaa häsch, was er gchoschtet hät und wänn | ✅ |
| 2.4.1 | Es git nume no zwei Näme: Desktop-App und Handy-App | ✅ |
| 2.4.2 | S Fänschter früürt bim Lade vom Inventar nüme ii; de Steam-Märt seit, uf was er wartet | ✅ |
| 2.4.3 | Alli Cache-Iistellige vo de ganze App stönd sortiert a einere Stell i de Iistellige | ✅ |
| 2.4.4 | Uf Wunsch de Priisverlauf vo allne Gägeständ uf em Steam-Märt, und trännti Abständ zum Aktualisiere für eigeni Gägeständ und de ganz Märt | ✅ |
| 2.4.5 | Achievements vo eme fählende DLC halted de Lauf nüme uf, und s Programm zeigt, i wellem DLC de Rescht steckt und was es choschtet | ✅ |
| 2.4.6 | Free Packages suecht zu jedem Spiel di gratis DLCs und löst si diräkt nachher ii | ✅ |
| 2.4.7 | Free Packages zellt wider richtig: kei „no nöd gladeni“ Pakete meh, wo scho lang i de Lischte stönd | ✅ |
| 2.4.8 | Handy-App: s Protokoll als Mini-Terminal | ✅ |
| 2.4.9 | Ranglischte-Jäger: nume zalti Spiel vergliiche, Stunde live uf em iPhone | ✅ |
| 2.5.0 | Android-App: vo Grund uf neu im Pixel-Look | ✅ |
| 2.5.1 | Internet-Usfall: D Spiel laufed wiiter, nachher vergliicht d App mit Steam, und en Info-Tafele uf em Handy zeigt s Ergebnis | ✅ |
| 2.5.2 | D Android-App aktualisiert sich sälber, diräkt näbed em Changelog; d iPhone-App seit, wänn s e neui Version git | ✅ |
| 2.5.3 | Weniger Hänger: Free Packages, Inventar und Statistik halted s Fänschter nüme uf | ✅ |
| 2.5.4 | Freischalt-Tämpo nach ächte Profil: mehreri Profil, Vorschau pro Spiel, eigets Profil pro Spiel, rueigi Nächt | ✅ |
| 2.5.5 | Spielständ vo Spiel, wo nöd vo Steam sind, und sichereri Sicherige vo Spielständ i de Windows-Registry | ✅ |
| 2.5.6 | Blitzstart: S Fänschter gaat uf, sobald d Übersicht staat, di andere Siite folged i eme rueige Momänt | ✅ |
| 2.5.7 | Handys verwalte: Lischte vo allne kopplete Handys, Rächt für jedes (nume läse, stüüre, Admin), einzeln abmälde | ✅ |
| 2.5.8 | Messenger zwüsched PC und Handys: Einzel- und Gruppechats, Ände-zu-Ände verschlüsslet | ✅ |
| 2.5.9 | Achievement-Sets mit Balke und eigenem Ziil; s Freischalte vo Hand laat Unerreichbars us | ✅ |
| 2.6.0 | Mäldige a Discord, Telegram, Home Assistant oder en eigeni Adrässe, je mit eigener Mäldigsuswahl und Teschtchnopf | ✅ |
| 2.6.1 | E Merklischte für Gägeständ uf em Steam-Märt mit Priisalarm uf PC und Handy | ✅ |
| 2.6.2 | Kein sältene Absturz meh, während s Fänschter uf- oder zuegaat | ✅ |
| 2.6.3 | iPhone-App: De Messenger gaat i de Demo und seit Bscheid, wänn de Schlüsselbund zue isch | ✅ |
| 2.6.4 | Zeigt und mäldet Gratis-Spiel bi Epic, GOG und Prime Gaming, mit Ablaufdatum und Link zur Lade-Siite | ✅ |
| 2.6.5 | Doppelti Sammelcharte eis zu eis mit Fründe tuusche | ✅ |
| 2.6.6 | Sälbschtzerstörigsmodus: di ganz Bibliothek gliichziitig | ✅ |
| 2.6.7 | Behobe: Falschi Überschrifte i de Iistellige | ✅ |
| 2.6.8 | Jaaresrückblick mit Siite „Steam Replay“: d Zaale vo Steam sälber näbed dene vo de App | ✅ |
| 2.6.9 | Behobe: Sälbschtzerstörigsmodus uf em Mac | ✅ |
| 2.7.0 | Behobe: Ein Iitrag i Taskleischte und Startmenü vo Windows | ✅ |
| 2.7.1 | Behobe: S Setup git nüme uf wäge eme Programm, wo scho lang beändet isch | ✅ |
| 2.7.2 | Handy vo überall kopple, über mobili Date und mit VPN | ✅ |
| 2.7.3 | S iPhone zeigt sin eigene Name, und di gwählte Nachkommastelle gälted überall | ✅ |
| 2.7.4 | S Protokoll am Handy isch live und so lang, wie du wotsch | ✅ |
| 2.7.5 | Android-App: zrugg zu enere ältere Version, und en neue Name | ✅ |
| 2.7.6 | Gsamtspielziit mit bis zu 20 Nachkommastelle, ufteilt bis zur Attosekunde | ✅ |
| 2.7.7 | De Jaaresrückblick git s jetzt au am Handy | ✅ |
| 2.7.8 | E Browser-Erwiiterig zeigt uf de Steam-Siite, wie wiit es Spiel da isch | ✅ |
| 2.7.9 | De PC bliibt bim Idlen wach und chan go schlafe, wänn alles fertig isch | ✅ |
| 2.8.0 | En Würfel suecht us dinere eigene Bibliothek us, was du hüt spilsch | ✅ |
| 2.8.1 | En Erschiinigskaländer zeigt, wänn d Spiel vo dinere Wunschlischte usechömed | ✅ |
| 2.8.2 | Handy-App: Android 7.0 erreicht GitHub wider | ✅ |
| 2.8.3 | Handy-App: S Protokoll bricht bim Lade nüme ab | ✅ |
| 2.8.4 | Ranglischte-Jäger: schlichti Countdowns, es zweits Ziil und di gsamt Ziit i Täg | ✅ |
| 2.8.5 | Internet-Usfäll abhöögge, spöter naaluege und alli IP-Adrässe gsee | ✅ |
| 2.8.6 | Stolperdraat: wie vil fählt, werum, und was hilft | ✅ |
| 2.8.7 | Handy-App: Android-Handys zeiged ires Modäll | ✅ |
| 2.8.8 | Es Handy chan es wiiters Handy kopple | ✅ |
| 2.8.9 | Handy-Färnbedienig: alles uf einere übersichtliche Siite, mit eim QR-Code | ✅ |
| 2.9.0 | Android-App: Demo ohni PC, parat für Google Play | ✅ |
| 2.9.1 | Iirichtigsassistänt: Schritt für Schritt dur di wichtigschte Iistellige | ✅ |
| 2.9.2 | Ranglischte-Jäger: jede nächscht Platz, au wiit under de Top 100 | ✅ |
| 2.9.3 | Handy-App: Langi Wärt verquetsched de Text nüme | ✅ |
| 2.9.4 | Handy-Lischte: Wie alt isch s Android-Sicherheitsupdate? | ✅ |
| 2.9.5 | Messenger: gliichi Iistellige uf allne Grät | ✅ |
| 2.9.6 | Mäldige: ei Mäldig statt 29, und ufgruumti Iistellige | ✅ |
| 2.9.7 | Gliichi Iistellige uf allne Grät, nöd nume im Messenger | ✅ |
| 2.9.8 | D Iistellige vom Programm uf em Handy | ✅ |
| 2.9.9 | Handy-App: D Demo mischlet sich nüme mit dim ächte PC | ✅ |
| 3.0.0 | Steam Ladder mit eim Tipp neu abfröge, am Handy und am PC | ✅ |
| 3.0.1 | Ranglischte-Jäger: Plätz und Stunde i einere Lischte, Zaalecharte ganz obe | ✅ |
| 3.0.2 | Sälbschtzerstörigsmodus: installierti Spiel i ächt, und keis Handy dörf en starte | ✅ |
| 3.0.3 | Gratis- und Chaufspiel nachenand idle, und du wählsch di erscht Lischte | ✅ |
| 3.0.4 | Alli offene Sammelcharte i eim Rutsch hole, mit Mäldig, sobald e Charte da isch | ✅ |
| 3.0.5 | Lischte i jedem Modus gliich gross, und nume no ganzi Ziile | ✅ |
| 3.0.6 | Ei Nummere für jedi Änderig und e Siite für Hilf und Kontakt | ✅ |
| 3.0.7 | Chliini Fiir, wänn dini Gsamtspielziit es Ziil erreicht, am PC und am Handy | ✅ |
| 3.0.8 | Ufholrächner für d Spielziit-Ranglischte vo eme Spiel | ✅ |
| 3.0.9 | Was s Idlen a Strom choschtet | ✅ |
| 3.1.0 | Android: Widget für de Startbildschirm | ✅ |
| 3.1.1 | Säg dim PC, was er mache söll: Spraachbefähl i de Handy-App | ✅ |
| 3.1.2 | Dini Spielziit mit dere vo dine Steam-Fründe vergliiche | ✅ |
| 3.1.3 | iPhone: S Widget zieht mit Android gliich | ✅ |
| 3.1.4 | Android- und iPhone-App uf em gliiche Stand | ✅ |
| 3.1.5 | Handy-Iistellige neu gordnet, ab Wärch überall gliich | ✅ |
| 3.1.6 | En Speichere-Chnopf, statt alles sofort z ändere | ✅ |
| 3.1.7 | Spielziit us Baustei, uf irer eigene Siite | ✅ |
| 3.1.8 | Sicherheitsmäldige prüeft und Lucke gschlosse | ✅ |
| 3.1.9 | Korrekture für Spielziit-Plän und Handy-Apps | ✅ |
| 3.2.0 | Verloreni 100 %: fertigi Spiel, wo neui Achievements überchoo händ | ✅ |
| 3.2.1 | Spielziit au am Handy mit Fründe vergliiche | ✅ |
| 3.2.2 | Einzelni Spiel i allne Lischte usblände | ✅ |
| 3.2.3 | Browser-Erwiiterig: Priis und Tüüfschtpriis uf Shop-Siite | ✅ |
| 3.2.4 | Neuigkeite und Patchnotes vo dine eigene Spiel | ✅ |
| 3.2.5 | S ganz Inventar im eigene Tämpo verchaufe | ✅ |
| 3.2.6 | Dini Achievements mit dene vo dine Steam-Fründe vergliiche | ✅ |
| 3.2.7 | Fählendi Sammelcharte als Paket chaufe | ✅ |
| 3.2.8 | Korrekture für Verchaufe, Fründe, Neuigkeite und usbländeti Spiel | ✅ |
| 3.2.9 | Für Fründe unsichtbar | ✅ |
| 3.3.0 | Zalti Priis | ✅ |
| 3.3.1 | Chartewächter | ✅ |
| 3.3.2 | Korrekture für Chartewächter, Stoppe und Kontowächsel | ✅ |
| 3.3.3 | Wunschpriis für dini Wunschlischte | ✅ |
| 3.3.4 | Spielständ sichered sich vo sälber | ✅ |
| 3.3.5 | Dis Steam-Level und de billigscht Wäg ufe | ✅ |
| 3.3.6 | Sichereri Spielständ, Korrekture für Wunschpriis und Steam-Level | ✅ |
| 3.3.7 | De Steam-Check merkt, wänn Steam öppis umbaut | ✅ |
| 3.3.8 | Screenshots landed vo sälber i dim eigene Ordner | ✅ |
| 3.3.9 | Sichereri Screenshot-Kopie und en rücksichtsvollere Steam-Check | ✅ |
| 3.4.0 | Welli Spiel wägg chönd, wänn es Laufwärch voll isch | ✅ |
| 3.4.1 | Es Tagebuech, was du würkli gspilt häsch | ✅ |
| 3.4.2 | „Platz schaffe“ und „Spieltagebuech“ säged s Gliiche, und nüt gaat ohni Naafrag | ✅ |
| 3.4.3 | En Trophäeschrank mit dine sältenschte Achievements | ✅ |
| 3.4.4 | De Stapel vo de Schand abbaue | ✅ |
| 3.4.5 | „Trophäeschrank“ füllt sich ohni Achievements-Modus, und „Stapel vo de Schand“ kännt dis ächte Tämpo | ✅ |
| 3.4.6 | D Downloads vo Steam im Blick | ✅ |
| 3.4.7 | Gsee, welli vo dine Spiel s nüme z chaufe git | ✅ |
| 3.4.8 | S Idlen chunnt nach eme Download immer zrugg, und „Alles stoppe“ erreicht jedi Frag a Steam | ✅ |
| 3.4.9 | Gsee, welli DLCs dine Spiel fähled und was si choschted | ✅ |
| 3.5.0 | Startoptione vo allne Spiel gsee, ändere und zrugghole | ✅ |
| 3.5.1 | Startoptione bliibed ganz, Passwörter versteckt, und kein DLC fählt meh | ✅ |
| 3.5.2 | Wie vil Mänsche dini Spiel grad spiled | ✅ |
| 3.5.3 | Spielständ i de Steam-Cloud aaluege und uf de PC sichere | ✅ |
| 3.5.4 | D Steam-Cloud wird würkli kopiert, und d Spilerzaale wüssed, was üeblich isch | ✅ |
| 3.5.5 | Eigeni Notize, Note und Stand für jedes Spiel | ✅ |
| 3.5.6 | Dini Spiel us andere Läde, vergliche mit Steam | ✅ |
| 3.5.7 | Notize werded nie überschribe, und kein Launcher verlüürt sini Spiel | ✅ |
| 3.5.8 | Programm, wo mit dine Spiel started und ufhöred | ✅ |
| 3.5.9 | Workshop-Mods beobachte und sichere | ✅ |
| 3.6.0 | Jedi Spraach isch en eigeni Datei | ✅ |
| 3.6.1 | Schrift nach Wahl: 60 debii, über 1.800 wiiteri uf Klick | ✅ |
| 3.6.2 | Spraache bliibed, abghänkti Mods gälted nöd als wägg, Programm started zueverlässig | ✅ |
| 3.6.3 | Föif neui Spraache: Indonesisch, Vietnamesisch, Thai, Bengalisch und Urdu | ✅ |
| 3.6.4 | Browser-Erwiiterig: Märtwärt uf de Siite vo Steam | ✅ |
| 3.6.5 | Spraache und Schrifte hanged nume no a irne Ordner | ✅ |
| 3.6.6 | De Schrifte-Würfel: all paar Minute, Stunde, Täg, Wuche oder Mönet en anderi Schrift | ✅ |
| 3.6.7 | En Spieläbig mit dine Steam-Fründe | ✅ |
| 3.6.8 | Stilli Updates bhalted s Desktop-Symbol, es gschiiterets Setup seit s au | ✅ |
| 3.6.9 | Drü Dialäkt: Boarisch, Plattdüütsch und Schwyzerdütsch | ✅ |
| 3.7.0 | De Spielabig kennt neui Fründe, de Browser fragt gmüetlich, Dialäkt-Syschtem überchömed Dütsch | ✅ |
| 3.7.1 | Di ganzi Handy-App i Echtzyt | ✅ |
| 3.7.2 | Beidi Zyte uf em Handy: für di jetzige Spiel und mit allne Gratis-Pakete | ✅ |
| 3.7.3 | Steam-Aamäldig übers Handy gaht wieder, mit Vorwarnig vor em Ablaufe | ✅ |
| 3.7.4 | E neui Startsiite uf GitHub, uf ein Blick läsbar | ✅ |
| 3.7.5 | Steam-Level und Sammelcharte finded dini Abzeiche wider | ✅ |
| 3.7.6 | Jedi Liste füllt s Fänschter, egal wie gross es isch | ✅ |
| 3.7.7 | Vollbild mit emene Usgang, wo mer gseht, und en zweite Start macht keis zweits Programm uf | ✅ |
| 3.7.8 | Es neus Banner: en ändlose Chnopf us Stahldraht | ✅ |
| 3.7.9 | D Badges uf de Startsiite sind wider gordnet | ✅ |
| 3.8.0 | S Banner bewegt sich jetzt | ✅ |
