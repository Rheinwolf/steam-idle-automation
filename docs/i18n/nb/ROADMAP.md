# Veikart

> 🌍 [English](../../ROADMAP.md) · [Deutsch](../de/ROADMAP.md) · [Français](../fr/ROADMAP.md) · [Español](../es/ROADMAP.md) · [Italiano](../it/ROADMAP.md) · [Português (BR)](../pt-BR/ROADMAP.md) · [Nederlands](../nl/ROADMAP.md) · [Polski](../pl/ROADMAP.md) · [Русский](../ru/ROADMAP.md) · [Українська](../uk/ROADMAP.md) · [Türkçe](../tr/ROADMAP.md) · [日本語](../ja/ROADMAP.md) · [简体中文](../zh-CN/ROADMAP.md) · [繁體中文](../zh-TW/ROADMAP.md) · [한국어](../ko/ROADMAP.md) · [العربية](../ar/ROADMAP.md) · [हिन्दी](../hi/ROADMAP.md) · [Bahasa Indonesia](../id/ROADMAP.md) · [Tiếng Việt](../vi/ROADMAP.md) · [ไทย](../th/ROADMAP.md) · [বাংলা](../bn/ROADMAP.md) · [اردو](../ur/ROADMAP.md) · [Español (Latinoamérica)](../es-419/ROADMAP.md) · [Português (Portugal)](../pt-PT/ROADMAP.md) · [Bahasa Melayu](../ms/ROADMAP.md) · [Čeština](../cs/ROADMAP.md) · [Magyar](../hu/ROADMAP.md) · [Română](../ro/ROADMAP.md) · [Svenska](../sv/ROADMAP.md) · [Ελληνικά](../el/ROADMAP.md) · [Български](../bg/ROADMAP.md) · [Dansk](../da/ROADMAP.md) · [Suomi](../fi/ROADMAP.md) · **Norsk bokmål** · [Hrvatski](../hr/ROADMAP.md) · [Slovenčina](../sk/ROADMAP.md) · [Lietuvių](../lt/ROADMAP.md) · [Slovenščina](../sl/ROADMAP.md) · [Latviešu](../lv/ROADMAP.md) · [Eesti](../et/ROADMAP.md) · [Gaeilge](../ga/ROADMAP.md)

[← Tilbake til forsiden](README.md)

Hver versjon med det den brakte. Detaljene står i [endringsloggen](CHANGELOG.md).

| Versjon | Innhold | Status |
|---|---|---|
| 0.0.1 | Første innsending: repositoriet med sin README | ✅ |
| 0.0.2 | Prosjektskjelett, lisens, dokumentasjon, oversettelser | ✅ |
| 0.0.3 | Rettelse: utgivelsesflyten for SHA-256-repositoriet | ✅ |
| 0.0.4 | Bakgrunnsarbeider (`steam_api64.dll` via `ctypes`, flere SDK-versjoner, valgfrie prestasjoner) | ✅ |
| 0.0.5 | Tkinter-grensesnitt, innlasting av bibliotek, filtre, kø, fremdriftsfil, `start.bat` | ✅ |
| 0.0.6 | Moderne mørkt grensesnitt med direkte oversikt: spill som kjører, tid igjen, fremdriftslinjer | ✅ |
| 0.0.7 | Spilletidsmål: hvert spill kjører bare til rett over målet, de korteste først | ✅ |
| 0.0.8 | Modusen «Bare prestasjoner»: lås opp prestasjoner uten å idle spilletid | ✅ |
| 0.0.9 | Hele biblioteket: gratislisenser, installerte apper/verktøy, egne AppID-er, filtre, fremdrift for hele biblioteket | ✅ |
| 0.1.0 | Komplett lokalt Steam-bibliotek (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), automatisk `steam_api64.dll`, flyttbar utgave og installasjonsprogram som `.exe` | ✅ |
| 0.1.1 | Rettelse: røyktesten av Windows-utgivelsen i GitHub Actions | ✅ |
| 0.1.2 | Rettelse: prestasjoner med DLL-er fra Steam SDK 1.35–1.49 (via ISteamClient) | ✅ |
| 0.1.3 | Prestasjonstempo (høyst per spill + ventetid i sekunder) og valgbar felles datamappe (`Documents\Steam Idle Automation`) | ✅ |
| 0.1.4 | Komplett prestasjonsoversikt (`låst opp / til sammen`, fremdriftslinjer, åpne og ferdige spill, direkte oppdatering) | ✅ |
| 0.1.5 | Startknapp som kjenner den gjeldende modusen, forhåndsvisning av prestasjonstempoet | ✅ |
| 0.1.6 | Eget antall for prestasjoner (`Spill samtidig`, standard 1), uavhengig av idling av spilletid | ✅ |
| 0.1.7 | Valgfri API-nøkkel (umiddelbar lokal Steam-klientmodus + sammenligning av fordeler og ulemper, den hybride API-modusen beholdt) | ✅ |
| 0.1.8 | Automatisk opprydding i Steam-rester (tom shaderbuffer og foreldreløse registeroppføringer for avinstallerte spill), tips i grensesnittet og omstart av Steam med ett klikk | ✅ |
| 0.1.9 | **🎁 Gratispakker og automatisk kjede:** detaljert pakkesøk og filtre (ALLE / Ingen demoer / Prestasjoner / SteamDB-import) → Løs inn (bakgrunnssløyfe med 50/t) → Last inn på nytt → Prestasjoner → Spilletid | ✅ |
| 0.2.0 | **🎁 Direkte oversikt over gratispakker og sortering med flest prestasjoner først:** direkte tabell med 6 kolonner i farger, rangeringen `🏆 Flest prestasjoner først`, rettet CookieJar-økt, `✔ Test økten` og pålitelig gjenkjenning av ventetiden ved 50/t | ✅ |
| 0.2.1 | **🎁 Gratispakker under Oversikt, opprydding i innstillingene og automatisk prøve i ventetiden:** kompakt visning av gratispakker i Oversikt (`⏱` / `🏆` / `🎁`), økt- og kjedeinnstillinger flyttet til Innstillinger, justerbar automatisk test hvert 60. s i ventetiden og omstart forfra uten tap | ✅ |
| 0.2.2 | **Felles pott med 32 plasser, uavhengig start/stopp, `0 = av` / endeløs modus og direkte strøm av ALLE gratispakker + hurtigbuffer:** uavhengige kjøringer for spilletid / prestasjoner / gratispakker med advarsel ved `32/32`, den gamle avkrysningsboksen for prestasjoner under Ekstra fjernet, strømming i sanntid og diskbufferen `free_cache.json` for ALLE gratispakker uten porsjonsgrensen `x/50` | ✅ |
| 0.2.3 | **Selvlærende beregning av ferdigtid i alle 3 moduser (`eta_stats.json`):** varighet og dato/klokkeslett for spilletid, prestasjoner og gratispakker (med rytmelæring over flere dager, sikret mot rykk, som blir mer nøyaktig over tid) + beregnet tid for skanningen | ✅ |
| 0.2.4 | **Virtualiserte tabeller for hele katalogen (`VirtualTable`, 60 FPS for 66 000+ rader):** visningsgrensen på 450 rader fjernet, så hver eneste innlastede gratispakke kan rulles frem, med rangkolonnen `#` og direkte områdevisning (`Rader 1–18 av 66 122`), pluss virtualiserte tabeller for spilletid/prestasjoner og hurtigbufret oppslag i `packageinfo.vdf` | ✅ |
| 0.2.5 | **Automatisk oppdatering (ved start og direkte) + beredskap / vaktmodus:** oppdaterer alltid biblioteket ved Start, jevnlig underveis (justerbart, standard 3 min) og automatisk når Gratispakker løser inn nye spill – ferdige kjøringer for spilletid/prestasjoner blir i **⏸ Beredskap** og venter på nye spill til du selv stopper | ✅ |
| 0.2.6 | **Hardfør 100 %-skanner for gratispakker:** tålmodig fortsettelse av seg selv ved `HTTP 429` med direkte nedtelling og tilpasset tempo, nye forsøk av seg selv ved `5xx` / tidsavbrudd / `IncompleteRead` og tomme sider midt i katalogen, så skanninger av 10 000–66 000+ oppføringer går helt til 100 % uten å stoppe for tidlig | ✅ |
| 0.2.7 | **Radutheving + Steam-lenker ved dobbeltklikk, UTF-8-rettelse i arbeideren og forutsigbar 100 %-skanning:** klikk på en rad for å utheve den over alle kolonner, og dobbeltklikk (`Enter`) for å åpne Steam-butikksiden; rettet `cp1252`-krasj i arbeideren ved Unicode-navn på prestasjoner; forutsigbar katalogskanning med `Released_DESC` (uten ~30 % duplikater fra relevans) + advarsel om utløpende økt om natten som ikke blokkerer | ✅ |
| 0.2.8 | **Innebygd innlogging i mininettleser og automatisk fornyelse av økten hver 24. time (`steam_login.py`):** `🌐 Steam-innlogging` med ett klikk i et vindu uten rammer (Edge/Chrome/Brave) fanger og kontrollerer `sessionid` + `steamLoginSecure` av seg selv uten F12 DevTools, pluss stille fornyelse av informasjonskapslene i bakgrunnen hver 24. time når «Husk meg» er slått på | ✅ |
| 0.2.9 | **Rettelse for omstart av Edge på Windows 11 i mininettleseren:** retter for tidlige avbrudd forårsaket av omstarteren i Edges kompatibilitetslag (`--edge-skip-compat-layer-relaunch`), følger med på om nettleseren lever via CDP, lukker ryddig via `Browser.close` uten foreldreløse prosesser, og sender videre til forsiden av Steam-butikken i stedet for `/account/licenses/` | ✅ |
| 0.3.0 | **Justerbar, sammenhengende feilsøkingslogg (`debug_log.py`):** 3 loggnivåer å velge mellom (**Av** / **Bare viktig** / **Alt** med full sporing inkl. `worker --debug`, HTTP/CDP/pott/krasjkroker), føyd til én sammenhengende `steam_idle.log` med blanke linjer ved omstart, hemmeligheter sladdet av seg selv og rask verktøylinje i fanen **📜 Logg** | ✅ |
| 0.3.1 | **Hopp over etter 3 forsøk, trygt for ventetiden, og klikkbart vindu med detaljer:** hopper av seg selv over enkelte gratispakker som ikke kan løses inn / er regionssperret etter 3 bekreftede avslag uten ventetid (roterende ventetidsprøver så ingenting stopper opp), lagrer de nøyaktige grunnene i `claimed_free.json`, og gjør **`X hoppet over ↗`** under **Lagt til** klikkbart med kategorifilter, søk, lenke til Steam-butikken og **↻ Prøv igjen** | ✅ |
| 0.3.2 | **Større rullefelt med høy kontrast som alltid er synlige:** håndhever en minste høyde på 10 % for håndtaket (`virtual_table.py`), så lister med 25 000–100 000+ rader aldri krymper det til 1 px, oppgraderer alle rullefelt til en fast, ~19 px bred stålblå Steam-stil med riller, legger dem ut først så de aldri klippes, og erstatter det innebygde rullefeltet i Logg-fanen som skjulte seg selv | ✅ |
| 0.3.3 | **Høyreklikkmeny for å hoppe over gratispakker for hånd:** høyreklikk på en pakkerad for å hoppe over den (eller angre det), åpne Steam-siden eller kopiere AppID/SubID – virker direkte selv under en aktiv ventetid og vises under **👤 Hoppet over for hånd** i det klikkbare vinduet **`X hoppet over ↗`** | ✅ |
| 0.3.4 | **Tilfeldig kontrollprøve over hele katalogen mot klynger på 3+ sperrede:** før ventetid erklæres etter 3 `HTTP 500` på rad, prøves opptil 2 nye tilfeldige pakker fra hele katalogen – det løser opp fastlåste situasjoner ryddig selv med 10+ regionssperrede spill på rad øverst (og gjør også ventetidsprøvene tilfeldige) | ✅ |
| 0.3.5 | **Opprydding etter mislykkede prøver og tydeligere tabellfarger:** mislykkede tilfeldige kontroll- og ventetidsprøver settes straks tilbake til `"waiting"` på sin opprinnelige plass (ingen grønne rader som henger igjen) med oppdatering av grensesnittet uten kappløp; varm ravgul for forespørsler underveis, grønt bare for pakker som er lagt til | ✅ |
| 0.3.6 | **Justerbar rekkefølge for opplåsing og oversikt over prestasjoner (7 moduser + direkte omstokking):** valgbar rekkefølge i **🏆 Prestasjoner** og innstillingene (`Fremdrift`, `Flest prestasjoner først`, `Færrest først`, `Flest åpne først`, `Navn A→Z`, `Navn Z→A`, `Tilfeldig + omstokking`) med direkte omsortering av køen | ✅ |
| 0.3.7 | **1:1-samsvar mellom prestasjonstabell og kø og ny plass i køen ved høyreklikk:** allerede kontrollerte titler med serverbeskyttede prestasjoner vises ryddig under `✔ kontrollert (beskyttet)` nedenfor virkelig åpne spill (ingen hopping ved Start/Stopp), med høyreklikket **↻ Se etter prestasjoner på nytt** | ✅ |
| 0.3.8 | **Stabil utgave på tvers av plattformer (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 og ARM64):** komplett Steamworks for macOS/Linux (`libsteam_api.dylib` Universal2/ARM64 og `libsteam_api.so` ELF64), Steam-mapper (inkl. Flatpak/Snap), finpuss av grensesnittet på macOS/Linux, pakking som `.dmg` / `.tar.gz` / `.deb` og CI/utgivelsesflyt for 4 systemer | ✅ |
| 0.3.9 | **Mørk tittellinje i Windows uten fokus, rene nedtrekkslister og start/innløsning av enkeltoppføringer ved høyreklikk:** innebygd mørk DWM-tittellinje i Windows 10/11 som forblir mørk uten fokus, ingen blå tekstmarkering som henger igjen i nedtrekkslister, og start og innløsning av enkeltspill/-pakker ved høyreklikk i alle 3 moduser (**⏱ Spilletid**, **🏆 Prestasjoner**, **🎁 Gratispakker**) | ✅ |
| 0.4.0 | Gratispakker sender nye spill direkte til Spilletid og Prestasjoner | ✅ |
| 0.4.1 | Rettelse: å lukke et maksimert vindu klikker ikke lenger gjennom til vinduet bak | ✅ |
| 0.4.2 | Ny utgave: et eget dataprogram i Flutter/Dart | ✅ |
| 0.4.3 | Flutter-utgaven: alle funksjonene fra Python-programmet, pluss regresjonstester | ✅ |
| 0.4.4 | Flutter-utgaven: alle innstillinger, hurtigbuffer for omslag, komplett feilsøkingslogg og et installasjonsprogram for Windows | ✅ |
| 0.4.5 | Gratispakker: direkte statistikk, skanneinnstillinger på stedet, 8 sorteringer | ✅ |
| 0.4.6 | Listen over gratispakker rettet: prestasjoner, sortering, pausegrunner, navn, AppID og utvalg | ✅ |
| 0.4.7 | Flutter: innstillinger som bare ble lagret, virker nå virkelig, sikkerhetsspørsmål, «Vis listen» og «Test økten» | ✅ |
| 0.4.8 | Flutter: høyreklikkmenyer, full liste over hoppede, forklaringer, egen datamappe, rekkefølge for butikkskanningen | ✅ |
| 0.4.9 | Flutter-programmet på engelsk og tysk med språkbryter | ✅ |
| 0.5.0 | Python-programmet: rekkefølge i listen over gratispakker, statusfaner og klikkbare fliser | ✅ |
| 0.5.1 | Spill Steam avviser, hoppes over under prestasjonskjøringen | ✅ |
| 0.5.2 | Egne installasjonsprogrammer for Python og Flutter, riktige versjonsmerker | ✅ |
| 0.5.3 | Python/Tkinter og Flutter/Dart blir to separate programmer | ✅ |
| 0.5.4 | Hele biblioteket blir funnet igjen (Steams nye delte appinfo-buffer) | ✅ |
| 0.5.5 | Rekkefølge for spilletid (minst tid igjen først) og en pålitelig stopp ved målet | ✅ |
| 0.5.6 | Én liste i startrekkefølge, faner for prestasjoner, flyttbar Flutter som én enkelt EXE | ✅ |
| 0.5.7 | 📱 Telefonfjernkontroll for begge programmene | ✅ |
| 0.5.8 | Felles installasjonsprogram for begge programmene; hvert installasjonsprogram oppdaterer også | ✅ |
| 0.5.9 | Et søkefelt i hver tabellkolonne | ✅ |
| 0.6.0 | Steams virkelige grense for gratislisenser, rettelse for HTTP 403, alle 84 resultatkodene | ✅ |
| 0.6.1 | Flyttbare versjoner for Linux (AppImage) og macOS (ZIP) | ✅ |
| 0.6.2 | Eide spill fra Steam-kontoen, kontroll før innløsning, filtre for ignorerte/ønskelisten | ✅ |
| 0.6.3 | Beskyttede prestasjoner hoppes over, refusjonsvern | ✅ |
| 0.6.4 | Informasjonskapslene fra Steam-innloggingen ligger i Windows Legitimasjonsbehandling | ✅ |
| 0.6.5 | 📱 Telefonapp for Android og iPhone | ✅ |
| 0.6.6 | Gratispakker: bare gaver, demoer virkelig av | ✅ |
| 0.6.7 | Prestasjonsvisning for hvert spill: lås opp eller lås enkelte prestasjoner | ✅ |
| 0.6.8 | Naturlig opplåsing av prestasjoner: de vanligste først, tilfeldige pauser | ✅ |
| 0.6.9 | Vaktmodus: løser inn tidsbegrensede gaver av seg selv | ✅ |
| 0.7.0 | Rydd i gratislisenser | ✅ |
| 0.7.1 | Samle inn samlekort | ✅ |
| 0.7.2 | Idlingen tar pause mens du selv spiller | ✅ |
| 0.7.3 | Bruker Steams egen steamclient64.dll | ✅ |
| 0.7.4 | Løs inn mange Steam-nøkler på én gang | ✅ |
| 0.7.5 | Ønskeliste og tilbudsalarm | ✅ |
| 0.7.6 | Diskplass og installasjoner | ✅ |
| 0.7.7 | Kryptert telefonfjernkontroll (TLS med sertifikatlåsing) | ✅ |
| 0.7.8 | Behandling av spillagringer | ✅ |
| 0.7.9 | Spill som kjører, viser ikke lenger den gjeldende kjøringen to ganger | ✅ |
| 0.8.0 | Valgfri bibliotekrydding, smartere opprydding i gratislisenser | ✅ |
| 0.8.1 | Smartere beregning av tid igjen i flere trinn som lærer rytmen din | ✅ |
| 0.8.2 | Sertifikater fra velprøvde biblioteker (ingen egen kryptografi) | ✅ |
| 0.8.3 | Idlemålet «pris per time» | ✅ |
| 0.8.4 | Kontrollerte oppdateringer, tryggere telefonfjernkontroll, kodeskanning gjennomgått | ✅ |
| 0.8.5 | Statistikkoversikt med kontoens verdi | ✅ |
| 0.8.6 | Fellesskapsstandarder, maler og en wiki på 17 språk | ✅ |
| 0.8.7 | Komplett wiki: 12 sider på 17 språk | ✅ |
| 0.8.8 | Wikien er trukket tilbake inntil videre | ✅ |
| 0.8.9 | Gratispakker fortsetter etter et internettbrudd | ✅ |
| 0.9.0 | Komplett wiki: 12 sider på 17 språk | ✅ |
| 0.9.1 | Automatisk start med PC-en, fortsettelse etter omstart, alarm på telefonen når PC-en er frakoblet | ✅ |
| 0.9.2 | DLC og modder uten hovedspillet gjenkjennes | ✅ |
| 0.9.3 | Gratis hovedspill først, betalte spill hoppes over, «Prøv dem igjen» rettet | ✅ |
| 0.9.4 | Prøv beskyttede prestasjoner igjen, vindu for å laste inn Gratispakker på nytt | ✅ |
| 0.9.5 | Hurtigbufferen for gratispakker lagres lesbart (én oppføring per linje) | ✅ |
| 0.9.6 | Prøv beskyttede prestasjoner igjen fra en meny på sin egen fane | ✅ |
| 0.9.7 | Ærlige tellere under søket, dialoger åpnes over programvinduet | ✅ |
| 0.9.8 | En tydelig grunn for hver butikkside uten gratislisens | ✅ |
| 0.9.9 | Installasjonsprogrammet lukker programmet som kjører først, beholder snarveien på skrivebordet, utseendet Design Alpha | ✅ |
| 1.0.0 | Tidlig tilgang gjenkjennes, Steam avgjør aktiveringsgrensen | ✅ |
| 1.0.1 | Design Alpha-installasjonen viser en direkte liste over kopierte filer | ✅ |
| 1.0.2 | Krasjsikker lagring i begge programmene, sperre før utgivelse | ✅ |
| 1.0.3 | Pakker løses inn i den rekkefølgen listen viser | ✅ |
| 1.0.4 | Hver utgivelse bygger nøyaktig den innsendingen som startet den | ✅ |
| 1.0.5 | Ingen falsk «økten er utløpt» ved Steams grense | ✅ |
| 1.0.6 | Innstillingssiden i opptil tre kolonner på brede skjermer | ✅ |
| 1.0.7 | Samlet tid igjen for alle tre modusene | ✅ |
| 1.0.8 | Kombinert mål, endre målet direkte under en kjøring | ✅ |
| 1.0.9 | Antall prestasjoner som i Steam-profilen (kan slås av og på) | ✅ |
| 1.1.0 | 🤖 KI-assistenter (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … kan lese og (valgfritt) styre programmet | ✅ |
| 1.1.1 | «Koble til Claude Desktop» finner den nye datamappen til Claude | ✅ |
| 1.1.2 | Kjører videre ved siden av klokken (ikon med oversikt), husker vinduet | ✅ |
| 1.1.3 | Steam-profilkontrollen forklares i innstillingene og kan begynne på nytt; profiltallet rettet | ✅ |
| 1.1.4 | Komplett veikart igjen, hver utgivelse blir en GitHub-distribusjon | ✅ |
| 1.1.5 | Windows-.exe med egen oppstartslaster og fildetaljer (utgiver Rheinwolf), færre falske alarmer fra Defender | ✅ |
| 1.1.6 | Hver utgivelse får også pakken sin; gamle utgivelser registrert som distribusjoner | ✅ |
| 1.1.7 | Hver JSON-fil er lesbar og sortert A–Z / 0–∞, nye oppføringer legges på rett plass | ✅ |
| 1.1.8 | Egne nedlastinger for Windows ARM64 til begge programmene (Steam-arbeideren forblir x64) | ✅ |
| 1.1.9 | Hurtigbufre hele Steam-katalogen (oppdater / bygg på nytt) og en egen mappe til hurtigbufferen | ✅ |
| 1.2.0 | Katalogen registrerer hver app (demoer, DLC, modder …) med butikkdetaljer og et statistikkvindu | ✅ |
| 1.2.1 | Én felles endringslogg: felles endringer skrives én gang | ✅ |
| 1.2.2 | Telefonsammenkobling kryptert med Windows, engangskoder, PC-en blir funnet igjen, eget TOTP-passord, startskjerm i appen | ✅ |
| 1.2.3 | Flutter-rettelse: kryptering av gamle innstillinger sperrer ikke lenger config.json | ✅ |
| 1.2.4 | Ett animert Windows-installasjonsprogram for begge programmene (x64/ARM64), enkeltfiler i én ZIP | ✅ |
| 1.2.5 | Oppdatering på sekunder uten installasjonsprogram: nedlasting i bakgrunnen, ett klikk, spill som kjører, fortsetter | ✅ |
| 1.2.6 | Flutter-programmet på Linux og macOS, ett installasjonsprogram hver for Linux (.run) og macOS (.dmg) | ✅ |
| 1.2.7 | Steam-innloggingen overlever oppdateringer, å lukke innloggingsvinduet låser ikke lenger knappen | ✅ |
| 1.2.8 | Steam-profilkontrollen dekker hele katalogen igjen (antallene først, 429 senker farten) | ✅ |
| 1.2.9 | Steams egen steamclient64.dll er standard overalt (spillets DLL = feilsøkingsvalg) | ✅ |
| 1.3.0 | Hver distribusjon nevner versjonen sin, ingen hull lenger | ✅ |
| 1.3.1 | Alle hurtigbuffere i én SQLite-fil (steam_cache.db), behandling av hurtigbufferen i innstillingene | ✅ |
| 1.3.2 | Komplett Windows-utgivelse av 1.3.1 (Flutter-tester også på Windows) | ✅ |
| 1.3.3 | Alltid den nyeste SQLite i begge programmene, versjonen vises i behandlingen av hurtigbufferen | ✅ |
| 1.3.4 | Behandlingen av hurtigbufferen er direkte og riktig, hurtigbuffer for gratispakker av alle slag | ✅ |
| 1.3.5 | Prøveinstallasjon for Windows til hver pull request (prøv før utgivelsen) | ✅ |
| 1.3.6 | AES-256-kryptering av alle hemmeligheter på hvert system + overføringspakke (Argon2id) | ✅ |
| 1.3.7 | Redigering av statistikk og prestasjoner (endre verdier som SAM/SGI, sikkerhetskopier, 20 valg) | ✅ |
| 1.3.8 | Tidsplaner for idling: når hver funksjon får kjøre (regler, per funksjon, datoperiode) | ✅ |
| 1.3.9 | Lagringssteder utenfor Steam Cloud fra Ludusavi-databasen | ✅ |
| 1.4.0 | Python-grensesnittet på 17 språk, følger systemspråket | ✅ |
| 1.4.1 | Redigering av spillagringer (JSON/INI/XML/plist/SQLite/register/hex, sikkerhetskopi før hver endring, 22 valg) | ✅ |
| 1.4.2 | Ekte iPhone-app med Liquid Glass (iOS 26), nye appikoner, 26 designvalg | ✅ |
| 1.4.3 | Flutter-grensesnittet på 17 språk, følger systemspråket | ✅ |
| 1.4.4 | Rettelse: Python-vinduet frøs ved «Se etter oppdateringer» | ✅ |
| 1.4.5 | Rettelse: Gratispakker viser ikke lenger spill som ikke er lansert («Kommer snart») | ✅ |
| 1.4.6 | Hurtigbuffer og Steam-katalog på ett sted, profilkontrollen begynner ikke lenger på nytt ved biblioteket | ✅ |
| 1.4.7 | Egen fane for spillagringer: søk i hele biblioteket, rediger, sikkerhetskopier eller åpne lagringer med ett klikk; høyreklikk → Rediger lagring | ✅ |
| 1.4.8 | Rettelse: musehjulet rullet også vinduet bak en dialog | ✅ |
| 1.4.9 | Fane for butikksøk: hele Steam-katalogen, filtre, ferdige søk, skjul eide spill | ✅ |
| 1.5.0 | Oppdateringsvinduet viser felles endringer; oppdatering med ett klikk når programmet er installert for alle brukere | ✅ |
| 1.5.1 | Gratispakker: fint filter etter vurdering, merkelapper og språk, spilltester, pause mens du spiller | ✅ |
| 1.5.2 | Idlingen tar pause mens du spiller på en annen enhet (f.eks. Steam Deck) | ✅ |
| 1.5.3 | Samlinger fyller seg selv etter regler (demoer, 100 %, sjanger, merkelapper, vurdering …), med forhåndsvisning og sikkerhetskopi | ✅ |
| 1.5.4 | Opplåsingstempo som en gjennomspilling: rekkefølge og pauser fra verdensandelene eller den offentlige profilen til en venn | ✅ |
| 1.5.5 | Kommandolinje og servermodus uten vindu, pluss et Docker-bilde med Steam | ✅ |
| 1.5.6 | KI-assistenter også i Flutter-programmet; ekte Claude-plugin i hver utgivelse; tilkoblingsvindu med lamper | ✅ |
| 1.5.7 | Spillagringer i klartekst, juksemeny for 20 spill, modder fra sitt eget GitHub-repositorium (bare spill uten nett) | ✅ |
| 1.5.8 | Nytt Python-vindu (Qt) med design, løpelys og jevn rulling; det klassiske vinduet er fortsatt tilgjengelig | ✅ |
| 1.5.9 | Bytt mellom dine egne Steam-kontoer uten passord; hver konto med egne lister og innstillinger | ✅ |
| 1.6.0 | Ett animert installasjonsprogram for Linux: begge programmene, x86_64 og ARM64 i én enkelt fil | ✅ |
| 1.6.1 | Samlekort, lager og marked i ett vindu: priser, verdi i edelstener, manglende kort, salg først etter ditt ja | ✅ |
| 1.6.2 | Hjelper for Steam-arrangementer: hva salget gir gratis, hva som fortsatt er åpent, datoer og påminnelser; oppdagelseskø på forespørsel | ✅ |
| 1.6.3 | Behandle skjermbilder (sikkerhetskopier, gjenopprett, eksporter, legg til) og Workshop-filer, også rester av avinstallerte spill | ✅ |
| 1.6.4 | Idlemålet «så lenge som folk trenger for å fullføre spillet» (IGDB eller egne tider) med en kolonne i biblioteket | ✅ |
| 1.6.5 | De raskeste 100 % i biblioteket ditt, guidesøk for hver prestasjon, diagram over opplåsingene dine over tid | ✅ |
| 1.6.6 | Bruk ledige prestasjonsplasser til spilletid | ✅ |
| 1.6.7 | Flutter-programmet: kan brukes rett etter en oppdatering, spill som kjører, forblir synlige, vinduet åpnes på riktig skjerm | ✅ |
| 1.6.8 | Manglende spillbilder fylles inn fra Steam og SteamGridDB, bilder i biblioteklisten i Python | ✅ |
| 1.6.9 | Steam-familie: lånte spill med eieren sin og forsiktige regler for å idle dem | ✅ |
| 1.7.0 | Alle nye funksjoner testet sammen: delte plasser, små vinduer og gjenglemte tyske tekster rettet | ✅ |
| 1.7.1 | Oppdateringsvindu med hele endringsloggen på språket ditt; uferdige utgivelser hoppes over | ✅ |
| 1.7.2 | Nytt vindu: jevn rulling, filtre uten venting, bilder lest på forhånd; spill fortsetter å kjøre når du bytter vindu | ✅ |
| 1.7.3 | Installasjonsprogrammet oppdaterer mens spill kjører | ✅ |
| 1.7.4 | Bilder av hele Steam-butikken på forhånd, hvis du vil: størrelsen måles først, pause og fortsett | ✅ |
| 1.7.5 | Spill uten lisens teller som kontrollert i stedet for å være åpne for alltid | ✅ |
| 1.7.6 | Radnumre helt til venstre i hver spilliste, bare som hjelp under rullingen | ✅ |
| 1.7.7 | Automatiske oppdateringer: av, bare last ned eller installer av seg selv, med egne søketider og uten spørsmål fra Windows | ✅ |
| 1.7.8 | Butikkbilder lastes igjen etter at Steam flyttet bildeserveren sin, og feil nevner den virkelige grunnen | ✅ |
| 1.7.9 | Det nye vinduet er ryddet og kompakt: egne menypunkter, sentrerte innstillinger, zoom for listene og vinduet | ✅ |
| 1.8.0 | Automatiske oppdateringer venter ikke lenger på Gratispakker, som etterpå fortsetter der den var | ✅ |
| 1.8.1 | Gratispakker fortsetter også etter en oppdatering når Steam-innloggingen ikke er lagret | ✅ |
| 1.8.2 | Spilletid telles én gang: riktige timer etter en oppdatering, en stopp eller en pause | ✅ |
| 1.8.3 | Alle mapper i én oversikt: flytt hver til et eget sted, trygt kopiert og sammenlignet | ✅ |
| 1.8.4 | Nye gratispakker kommer direkte fra Steams endringsliste og går fremst i køen | ✅ |
| 1.8.5 | Oppdateringer kan varsles med push i stedet for å letes etter; den faste søketiden er borte | ✅ |
| 1.8.6 | Etter en oppdatering kommer vinduet tilbake maksimert og på skjermen sin, også om det var minimert | ✅ |
| 1.8.7 | Ikonet ved siden av klokken er der så lenge programmet kjører | ✅ |
| 1.8.8 | Push-meldinger til telefonen, også når telefonappen er lukket, pluss en alarm når PC-en blir stille | ✅ |
| 1.8.9 | Kortmarked: høyeste kjøpsordre, nye priser for egne salg, lage og åpne booster-pakker, innlogging på fellesskapet reparert | ✅ |
| 1.9.0 | Gjennomspillingstid, Steam Deck og ProtonDB i butikksøket og samlingsreglene, malene «Mestret» og «Forlatt» | ✅ |
| 1.9.1 | Merkene viser hvilke manglende kort boten til SteamCardExchange har på lager, med en lenke (ingen byttetilbud sendes) | ✅ |
| 1.9.2 | Steam Deck: en Decky-plugin viser idlestatusen i spillmodus og starter eller stopper PC-en | ✅ |
| 1.9.3 | Lager som hovedside: filtrer, beskytt og selg alt du aldri bruker | ✅ |
| 1.9.4 | Snubletråd: programmet merker selv når Steam ikke legger til spilletid eller viser andre timer | ✅ |
| 1.9.5 | Ranglistejeger på statistikksiden: samlet spilletid, direkte nedtelling til neste mål, egen rangtittel | ✅ |
| 1.9.6 | En rapport hver morgen på telefonen: timer, nye gratisspill, prestasjoner og feil siden i går | ✅ |
| 1.9.7 | Én knapp stopper alt, en til lukker også programmet for godt | ✅ |
| 1.9.8 | Året i tilbakeblikk: personalmappen til PC-en din med timer, skift og attest, bare fra registrerte data | ✅ |
| 1.9.9 | Varsel når du selv starter et 33. spill; et idlespill kan gjøre plass | ✅ |
| 2.0.0 | Steam-innloggingen fornyer seg i tide; går den likevel ut, venter bare Gratispakker | ✅ |
| 2.0.1 | Ranglistejeger også i det klassiske vinduet, én samlet spilletid overalt, Steam-grensen forklart på språket ditt | ✅ |
| 2.0.2 | Mye mindre minne: Steam-katalogen ligger bare én gang i RAM, eller bare den aktive delen hvis du vil | ✅ |
| 2.0.3 | Logg inn på Steam fra telefonen: ett trykk åpner Steam-appen, Gratispakker fortsetter | ✅ |
| 2.0.4 | Raskere start av Python-programmet: vinduet, oversikten og spill som kjører først, resten ett for ett | ✅ |
| 2.0.5 | iPhone-app: hvert kort og hvert spill åpner en side, iOS 27-design, liveaktivitet, widgeter, Siri; de samme sidene på Android | ✅ |
| 2.0.6 | iPhone-appen heter nå *Idle Remote*, demo uten PC, forberedt for TestFlight og AltStore PAL | ✅ |
| 2.0.7 | Jevnt nytt vindu i Python-programmet: design, sider og lister reagerer med en gang, spill som kjører, er grønne | ✅ |
| 2.0.8 | Spillelister med opptil 32 favorittspill som kjører til du stopper dem, og en modus bare for betalte spill | ✅ |
| 2.0.9 | PC-belysning (RGB): tastatur, mus og vifter viser løpelyset i vinduet | ✅ |
| 2.1.0 | Spilletidsliste med fanene Alle, Åpne, Ferdig og Hoppet over, alltid direkte | ✅ |
| 2.1.1 | Butikksøk etter billige spillpakker med prisen per nytt spill, og merkede spill går sammen i Steam-handlekurven | ✅ |
| 2.1.2 | Steam Ladder i ranglistejegeren: plassen din i verden, regionen og landet, og hvem du går forbi neste gang | ✅ |
| 2.1.3 | Flytting av mapper: linjen går hele tiden; vinduer åpnes der programmet er; hele endringsloggen beholdes frakoblet | ✅ |
| 2.1.4 | Ett bildelager for alle vinduer; spilliste, ønskeliste, lager og priser er der med en gang etter starten; alle hurtigbuffere i én tabell | ✅ |
| 2.1.5 | Koble til en gammel datamappe etter et nytt Windows: gjenkjent og slått sammen, ingenting overskrevet | ✅ |
| 2.1.6 | Telefonfjernkontroll på farten uten VPN: gjennom en postkasse i din egen gratis Cloudflare-konto; Tailscale blir som et valg med hjelp trinn for trinn | ✅ |
| 2.1.7 | Idlespill gjør plass av seg selv når du starter et spill, så det blir ved 32; ingen 33 spill etter en oppdatering | ✅ |
| 2.1.8 | Prestasjoner telles én gang under en kjøring; spilletid og statuslinje følger den åpne visningen; det klassiske vinduet tegnes på nytt uten hakking | ✅ |
| 2.1.9 | Pakkekatalog: hver pakke på Steam i hurtigbufferdatabasen, holdt fersk av Steams endringsliste | ✅ |
| 2.2.0 | Endringsloggvindu: uferdige versjoner er merket, og hver eldre versjon kan hentes tilbake | ✅ |
| 2.2.1 | Tabell i fanen Prestasjoner: biblioteket, gratispakker og hvert spill på Steam, hver med det Steam-profilen teller | ✅ |
| 2.2.2 | Telefonfjernkontroll: adresselisten sier hvordan Cloudflare passer inn, og om den er satt opp | ✅ |
| 2.2.3 | Telefonfjernkontroll: ett kort for hjemme og på farten, en fast adresse, og hvilken vei som brukes | ✅ |
| 2.2.4 | Telefonapp: åpnes rett med hoved-PC-en, oversikten kan slås av, veien for forbindelsen vises | ✅ |
| 2.2.5 | Ny README: merker, appikon og bilder | ✅ |
| 2.2.6 | Telefonapp: pingknapp med millisekundene til PC-en og tilbake, endringslogg ved å trykke på appversjonen | ✅ |
| 2.2.7 | Delte plasser: spillet lengst fra målet sitt tar pause, et nesten ferdig venter ikke lenger etter en omstart | ✅ |
| 2.2.8 | Ett vindu for PC-programmet, det i Qt; det klassiske vinduet og Flutter-programmet for PC-en får en avskjedsutgivelse | ✅ |
| 2.2.9 | Ett program for PC-en, del 1: Flutter-programmet bygges ikke lenger | ✅ |
| 2.3.0 | Ett program for PC-en, del 2: kildekoden er fjernet | ✅ |
| 2.3.1 | Ett program for PC-en, del 3: resten er fjernet | ✅ |
| 2.3.2 | Ett program for PC-en: Flutter-programmet er ikke lenger med, telefonappene blir | ✅ |
| 2.3.3 | Pinghistorikk: hver måling beholdes på PC-en, i begge retninger, og vises i telefonappen | ✅ |
| 2.3.4 | Nye bilder i README: ett program for PC-en | ✅ |
| 2.3.5 | Oppdateringer godt synlig: knapper i tittellinjen, et Windows-varsel med nedtelling og et kort mens vinduet er borte | ✅ |
| 2.3.6 | Feil fra hverdagen: filer i bruk, spill Steam avviser, og innloggingen på markedet | ✅ |
| 2.3.7 | Varsler rett fra telefonappen, uten ntfy: med en gang på Android, forberedt for iPhone | ✅ |
| 2.3.8 | Lageret beholdt for godt: innhold, priser, prishistorikk og hele Steam-markedet hvis du vil | ✅ |
| 2.3.9 | Vinduet fryser ikke lenger når du åpner endringsloggen | ✅ |
| 2.4.0 | Historikk for hver gjenstand i lageret: hvor mange du hadde, hva den kostet, og når | ✅ |
| 2.4.1 | Bare to navn er igjen: dataprogram og telefonapp | ✅ |
| 2.4.2 | Vinduet fryser ikke lenger mens lageret lastes inn; Steam-markedet sier hva det venter på | ✅ |
| 2.4.3 | Alle innstillingene for hurtigbufferen i hele programmet står sortert på ett sted i innstillingene | ✅ |
| 2.4.4 | Prishistorikk for hver gjenstand på Steam-markedet hvis du vil, og egne oppdateringsintervaller for dine egne gjenstander og hele markedet | ✅ |
| 2.4.5 | Prestasjoner fra en manglende DLC sperrer ikke lenger kjøringen, og programmet viser hvilken DLC som har resten, og hva den koster | ✅ |
| 2.4.6 | Gratispakker ser etter gratis DLC-er til hvert spill og legger dem til rett etter det | ✅ |
| 2.4.7 | Gratispakker teller riktig igjen: ingen flere pakker som er «ikke lastet inn ennå» og allerede står i listen | ✅ |
| 2.4.8 | Telefonapp: loggen som en miniterminal | ✅ |
| 2.4.9 | Ranglistejeger: sammenlign bare betalte spill, direkte timer på iPhone | ✅ |
| 2.5.0 | Android-app: bygd opp på nytt fra grunnen av med Pixel-utseende | ✅ |
| 2.5.1 | Internettbrudd: spillene fortsetter å kjøre, etterpå sammenligner programmet med Steam, og en infotavle på telefonen viser resultatet | ✅ |
| 2.5.2 | Android-appen oppdaterer seg selv, rett ved siden av endringsloggen; iPhone-appen sier fra når det finnes en ny versjon | ✅ |
| 2.5.3 | Færre frys: Gratispakker, lageret og statistikken holder ikke lenger vinduet opp | ✅ |
| 2.5.4 | Opplåsingstempo etter virkelige profiler: flere profiler, forhåndsvisning per spill, egen profil per spill, rolige netter | ✅ |
| 2.5.5 | Spillagringer for spill som ikke er fra Steam, og tryggere sikkerhetskopier av lagringer i Windows-registeret | ✅ |
| 2.5.6 | Rask start: vinduet åpnes så snart oversikten er klar, de andre sidene følger i et rolig øyeblikk | ✅ |
| 2.5.7 | Administrer telefoner: en liste over alle sammenkoblede telefoner, rettigheter for hver (bare se, styre, administrator), avlogging av enkelttelefoner | ✅ |
| 2.5.8 | Meldingsapp mellom PC-en og telefonene: enkelt- og gruppechatter, ende-til-ende-kryptert | ✅ |
| 2.5.9 | Prestasjonssett med linjer og et eget mål; opplåsing for hånd hopper over det som er utenfor rekkevidde | ✅ |
| 2.6.0 | Nyheter til Discord, Telegram, Home Assistant eller en egen adresse, hver med sitt eget utvalg av meldinger og en testknapp | ✅ |
| 2.6.1 | En følgeliste for gjenstander på Steam-markedet med prisalarm på PC og telefon | ✅ |
| 2.6.2 | Ikke lenger et sjeldent krasj når vinduet åpnes eller lukkes | ✅ |
| 2.6.3 | iPhone-app: meldingsappen virker i demoen, og sier fra når nøkkelringen er lukket | ✅ |
| 2.6.4 | Viser og melder gratisspill hos Epic, GOG og Prime Gaming, med sluttdato og lenke til butikksiden | ✅ |
| 2.6.5 | Bytt ekstra samlekort én mot én med venner | ✅ |
| 2.6.6 | Selvdestruksjonsmodus: hele biblioteket på én gang | ✅ |
| 2.6.7 | Rettet: feil overskrifter i innstillingene | ✅ |
| 2.6.8 | Året i tilbakeblikk med en side for Steam Replay: Steams egne tall ved siden av programmets | ✅ |
| 2.6.9 | Rettet: selvdestruksjonsmodus på en Mac | ✅ |
| 2.7.0 | Rettet: én oppføring på oppgavelinjen og i Start-menyen i Windows | ✅ |
| 2.7.1 | Rettet: installasjonsprogrammet gir ikke lenger opp på grunn av et program som allerede er avsluttet | ✅ |
| 2.7.2 | Koble til en telefon hvor som helst fra, over mobildata og med VPN på | ✅ |
| 2.7.3 | iPhonen viser sitt eget navn, og desimalene du valgte, gjelder overalt | ✅ |
| 2.7.4 | Loggen på telefonen er direkte og så lang du vil | ✅ |
| 2.7.5 | Android-app: tilbake til en eldre versjon, og et nytt navn | ✅ |
| 2.7.6 | Samlet spilletid med opptil 20 desimaler, delt opp helt ned til attosekunder | ✅ |
| 2.7.7 | Året i tilbakeblikk er nå på telefonen også | ✅ |
| 2.7.8 | En nettleserutvidelse som på Steams sider viser hvor langt et spill er kommet her | ✅ |
| 2.7.9 | PC-en holder seg våken mens den idler, og kan gå i hvilemodus når alt er ferdig | ✅ |
| 2.8.0 | En terning velger fra ditt eget bibliotek hva du spiller i dag | ✅ |
| 2.8.1 | En lanseringskalender viser når spillene på ønskelisten din kommer ut | ✅ |
| 2.8.2 | Telefonapp: Android 7.0 når GitHub igjen | ✅ |
| 2.8.3 | Telefonapp: loggen brytes ikke lenger av under innlastingen | ✅ |
| 2.8.4 | Ranglistejeger: enkle nedtellinger, et mål til og summen i dager | ✅ |
| 2.8.5 | Kryss av for internettbrudd, slå dem opp senere og se alle IP-adresser | ✅ |
| 2.8.6 | Snubletråd: hvor mye som mangler, hvorfor, og hvordan det rettes | ✅ |
| 2.8.7 | Telefonapp: Android-telefoner viser modellen sin | ✅ |
| 2.8.8 | En telefon kan slippe inn en annen telefon | ✅ |
| 2.8.9 | Telefonfjernkontroll: alt på én oversiktlig side, med én QR-kode | ✅ |
| 2.9.0 | Android-app: demo uten PC, klar for Google Play | ✅ |
| 2.9.1 | Oppsettveiviser: trinn for trinn gjennom de viktigste innstillingene | ✅ |
| 2.9.2 | Ranglistejeger: hver neste plass, også langt under topp 100 | ✅ |
| 2.9.3 | Telefonapp: lange verdier klemmer ikke lenger sammen teksten | ✅ |
| 2.9.4 | Telefonliste: hvor gammel er sikkerhetsoppdateringen i Android? | ✅ |
| 2.9.5 | Meldingsapp: de samme innstillingene på alle enheter | ✅ |
| 2.9.6 | Varsler: én melding i stedet for 29, og ryddigere innstillinger | ✅ |
| 2.9.7 | De samme innstillingene på alle enheter, ikke bare i meldingsappen | ✅ |
| 2.9.8 | Innstillingene i programmet på telefonen | ✅ |
| 2.9.9 | Telefonapp: demoen blandes ikke lenger med den virkelige PC-en din | ✅ |
| 3.0.0 | Spør Steam Ladder igjen med ett trykk, på telefonen og på PC-en | ✅ |
| 3.0.1 | Ranglistejeger: plasser og timer i én liste, og tallkortene øverst | ✅ |
| 3.0.2 | Selvdestruksjonsmodus: installerte spill på ordentlig, og ingen telefon får starte den | ✅ |
| 3.0.3 | Gratisspill og betalte spill idles etter hverandre, og du velger den første listen | ✅ |
| 3.0.4 | Alle åpne samlekort i ett jafs, med en melding når et kort er kommet | ✅ |
| 3.0.5 | Like store lister i hver modus, og bare hele rader | ✅ |
| 3.0.6 | Ett nummer for hver endring, og en side for hjelp og kontakt | ✅ |
| 3.0.7 | En liten fest når den samlede spilletiden din når et mål, på PC-en og på telefonen | ✅ |
| 3.0.8 | Innhentingskalkulator for spilletidsranglisten til et spill | ✅ |
| 3.0.9 | Hva idling koster i strøm | ✅ |
| 3.1.0 | Android: en widget til startskjermen | ✅ |
| 3.1.1 | Si til PC-en hva den skal gjøre: talekommandoer i telefonappen | ✅ |
| 3.1.2 | Sammenlign spilletiden din med Steam-vennene dine | ✅ |
| 3.1.3 | iPhone: widgeten tar igjen Android | ✅ |
| 3.1.4 | Android- og iPhone-appene på like fot | ✅ |
| 3.1.5 | Telefoninnstillingene i ny rekkefølge, lik overalt fra begynnelsen | ✅ |
| 3.1.6 | En Lagre-knapp i stedet for å endre alt med en gang | ✅ |
| 3.1.7 | Spilletid bygges av blokker, på en egen side | ✅ |
| 3.1.8 | Sikkerhetsfunn kontrollert og hull tettet | ✅ |
| 3.1.9 | Rettelser for spilletidsplanene og telefonappene | ✅ |
| 3.2.0 | Tapte 100 %: ferdige spill som fikk nye prestasjoner | ✅ |
| 3.2.1 | Sammenlign spilletiden din med venner på telefonen også | ✅ |
| 3.2.2 | Skjul enkeltspill i hver liste | ✅ |
| 3.2.3 | Nettleserutvidelse: pris og laveste pris på butikksider | ✅ |
| 3.2.4 | Nyheter og oppdateringsnotater for dine egne spill | ✅ |
| 3.2.5 | Selg hele lageret i ditt eget tempo | ✅ |
| 3.2.6 | Sammenlign prestasjonene dine med Steam-vennene dine | ✅ |
| 3.2.7 | Kjøp manglende samlekort som én pakke | ✅ |
| 3.2.8 | Rettelser for salg, venner, nyheter og skjulte spill | ✅ |
| 3.2.9 | Usynlig for venner | ✅ |
| 3.3.0 | Betalte priser | ✅ |
| 3.3.1 | Kortvakt | ✅ |
| 3.3.2 | Rettelser for kortvakten, stopp og kontobytte | ✅ |
| 3.3.3 | Ønskepriser for ønskelisten din | ✅ |
| 3.3.4 | Spillagringer sikkerhetskopieres av seg selv | ✅ |
| 3.3.5 | Steam-nivået ditt og den billigste veien oppover | ✅ |
| 3.3.6 | Tryggere sikkerhetskopier av lagringer, rettelser for ønskepriser og Steam-nivået | ✅ |
| 3.3.7 | Steam-sjekken merker når Steam endrer noe | ✅ |
| 3.3.8 | Skjermbilder kopieres til din egen mappe av seg selv | ✅ |
| 3.3.9 | Tryggere kopier av skjermbilder og en skånsommere Steam-sjekk | ✅ |
| 3.4.0 | Hvilke spill som kan gå når en disk er full | ✅ |
| 3.4.1 | En dagbok over det du virkelig har spilt | ✅ |
| 3.4.2 | «Frigjør plass» og «Spilldagbok» sier det samme, og ingenting forsvinner uten et spørsmål | ✅ |
| 3.4.3 | Et troféskap med de sjeldneste prestasjonene dine | ✅ |
| 3.4.4 | Arbeid deg gjennom skambunken din | ✅ |
| 3.4.5 | «Troféskap» fylles uten prestasjonsmodusen, og «Skambunken» kjenner ditt virkelige tempo | ✅ |
| 3.4.6 | Steams nedlastinger på et blikk | ✅ |
| 3.4.7 | Se hvilke av spillene dine som ikke lenger kan kjøpes | ✅ |
| 3.4.8 | Idlingen kommer alltid tilbake etter en nedlasting, og «Stopp alt» når hvert spørsmål til Steam | ✅ |
| 3.4.9 | Se hvilke DLC-er spillene dine mangler, og hva de koster | ✅ |
| 3.5.0 | Se, endre og hent tilbake startalternativene for alle spillene dine | ✅ |
| 3.5.1 | Startalternativer forblir hele, passord forblir skjult, og ingen DLC utelates | ✅ |
| 3.5.2 | Hvor mange som spiller spillene dine akkurat nå | ✅ |
| 3.5.3 | Se spillagringene i Steam Cloud og kopier dem til PC-en din | ✅ |
| 3.5.4 | Steam Cloud blir virkelig kopiert, og spillertallene vet hva som er vanlig | ✅ |
| 3.5.5 | Egne notater, vurderinger og tilstander for hvert spill | ✅ |
| 3.5.6 | Spillene dine fra andre butikker, sammenlignet med Steam | ✅ |
| 3.5.7 | Notater overskrives aldri, og ingen launcher mister spillene sine | ✅ |
| 3.5.8 | Programmer som starter og slutter sammen med spillene dine | ✅ |
| 3.5.9 | Overvåk og ta vare på Workshop-moddene dine | ✅ |
| 3.6.0 | Hvert språk er en egen fil | ✅ |
| 3.6.1 | Velg skriften din: 60 følger med, over 1800 til ved behov | ✅ |
| 3.6.2 | Språkene blir, modder på frakoblede disker går ikke tapt, programmer starter pålitelig | ✅ |
| 3.6.3 | Fem nye språk: indonesisk, vietnamesisk, thai, bengali og urdu | ✅ |
| 3.6.4 | Nettleserutvidelse: markedsverdier på Steams sider | ✅ |
| 3.6.5 | Språk og skrifter bor bare i mappene sine | ✅ |
| 3.6.6 | Skriftterningen: en annen skrift med noen få minutters, timers, dagers, ukers eller måneders mellomrom | ✅ |
| 3.6.7 | En spillkveld med Steam-vennene dine | ✅ |
| 3.6.8 | Stille oppdateringer beholder snarveien på skrivebordet, en mislykket installasjon sier fra | ✅ |
| 3.6.9 | Tre dialekter: bayersk, plattysk og sveitsertysk | ✅ |
| 3.7.0 | Spillkvelden kjenner nye venner, nettleseren spør rolig, systemer på dialekt får tysk | ✅ |
| 3.7.1 | Hele telefonappen i sanntid | ✅ |
| 3.7.2 | Begge tidene på telefonen: for spillene du har nå, og med alle gratispakker | ✅ |
| 3.7.3 | Steam-innlogging med telefonen virker igjen, med en advarsel før den går ut | ✅ |
| 3.7.4 | En ny forside på GitHub, lesbar på et blikk | ✅ |
| 3.7.5 | Steam-nivå og samlekort finner merkene dine igjen | ✅ |
| 3.7.6 | Hver liste fyller vinduet, uansett størrelse | ✅ |
| 3.7.7 | Fullskjerm har en synlig vei ut, og en ny start åpner ikke et program til | ✅ |
| 3.7.8 | Et nytt banner: en endeløs knute av ståltråd | ✅ |
| 3.7.9 | Merkene på forsiden er i orden igjen | ✅ |
| 3.8.0 | Banneret beveger seg nå | ✅ |
| 3.8.1 | Dialektene flytter fra forsiden til wikien | ✅ |
| 3.8.2 | Nytt språk: spansk (Latin-Amerika) | ✅ |
| 3.8.3 | Én avslått pakke holder ikke lenger igjen alle de andre gratispakkene | ✅ |
| 3.8.4 | Du bestemmer hvor mange tilfeldige pakker som sjekkes etter et avslag | ✅ |
| 3.8.5 | Tolv små ting fra det gamle vinduet er tilbake | ✅ |
| 3.8.6 | Nytt språk: portugisisk (Portugal) | ✅ |
| 3.8.7 | Nytt språk: malayisk | ✅ |
| 3.8.8 | Nytt språk: tsjekkisk | ✅ |
| 3.8.9 | Nytt språk: ungarsk | ✅ |
| 3.9.0 | Nytt språk: rumensk | ✅ |
| 3.9.1 | Nytt språk: svensk | ✅ |
| 3.9.2 | Nytt språk: gresk | ✅ |
| 3.9.3 | Nytt språk: bulgarsk | ✅ |
| 3.9.4 | Vinduet holder seg innen rekkevidde når skjermer slås av og på | ✅ |
| 3.9.5 | Nytt språk: dansk | ✅ |
| 3.9.6 | Nytt språk: finsk | ✅ |
| 3.9.7 | Nytt språk: norsk bokmål | ✅ |
| 3.9.8 | Kjøp kort som mangler: PC-en leser prisene på alle sett | ✅ |
| 3.9.9 | Bare én liveaktivitet per PC på iPhone | ✅ |
| 4.0.0 | En levende knute på oversikten og et nytt appikon | ✅ |
| 4.0.1 | Kjøp kort som mangler: fullfør påbegynte sett og se hva det gir for Steam-nivået ditt | ✅ |
| 4.0.2 | Mobilappen forteller om nye versjoner | ✅ |
| 4.0.3 | Ingenting går tapt lenger når du snur telefonen | ✅ |
| 4.0.4 | 404: nyhetene ble ikke funnet | ✅ |
| 4.0.5 | Programmet fryser ikke lenger | ✅ |
| 4.0.6 | Demoer blir utenfor og har sin egen avkrysningsboks | ✅ |
| 4.0.7 | Steam Ladder: en bryter for støttespillere, og hele topplisten | ✅ |
| 4.0.8 | Nytt språk: kroatisk | ✅ |
| 4.0.9 | Nytt språk: slovakisk | ✅ |
| 4.1.0 | Nytt språk: litauisk | ✅ |
| 4.1.1 | Nytt språk: slovensk | ✅ |
| 4.1.2 | Nytt språk: latvisk | ✅ |
| 4.1.3 | Nytt språk: estisk | ✅ |
| 4.1.4 | Nytt språk: irsk | ✅ |
