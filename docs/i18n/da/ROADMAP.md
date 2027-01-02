# Køreplan

> 🌍 [English](../../ROADMAP.md) · [Deutsch](../de/ROADMAP.md) · [Français](../fr/ROADMAP.md) · [Español](../es/ROADMAP.md) · [Italiano](../it/ROADMAP.md) · [Português (BR)](../pt-BR/ROADMAP.md) · [Nederlands](../nl/ROADMAP.md) · [Polski](../pl/ROADMAP.md) · [Русский](../ru/ROADMAP.md) · [Українська](../uk/ROADMAP.md) · [Türkçe](../tr/ROADMAP.md) · [日本語](../ja/ROADMAP.md) · [简体中文](../zh-CN/ROADMAP.md) · [繁體中文](../zh-TW/ROADMAP.md) · [한국어](../ko/ROADMAP.md) · [العربية](../ar/ROADMAP.md) · [हिन्दी](../hi/ROADMAP.md) · [Bahasa Indonesia](../id/ROADMAP.md) · [Tiếng Việt](../vi/ROADMAP.md) · [ไทย](../th/ROADMAP.md) · [বাংলা](../bn/ROADMAP.md) · [اردو](../ur/ROADMAP.md) · [Español (Latinoamérica)](../es-419/ROADMAP.md) · [Português (Portugal)](../pt-PT/ROADMAP.md) · [Bahasa Melayu](../ms/ROADMAP.md) · [Čeština](../cs/ROADMAP.md) · [Magyar](../hu/ROADMAP.md) · [Română](../ro/ROADMAP.md) · [Svenska](../sv/ROADMAP.md) · [Ελληνικά](../el/ROADMAP.md) · [Български](../bg/ROADMAP.md) · **Dansk** · [Suomi](../fi/ROADMAP.md) · [Norsk bokmål](../nb/ROADMAP.md) · [Hrvatski](../hr/ROADMAP.md) · [Slovenčina](../sk/ROADMAP.md) · [Lietuvių](../lt/ROADMAP.md) · [Slovenščina](../sl/ROADMAP.md) · [Latviešu](../lv/ROADMAP.md) · [Eesti](../et/ROADMAP.md) · [Gaeilge](../ga/ROADMAP.md)

[← Tilbage til forsiden](README.md)

Hver version med det, den bragte. Detaljerne står i [ændringsloggen](CHANGELOG.md).

| Version | Indhold | Status |
|---|---|---|
| 0.0.1 | Første commit: repositoriet med dets README | ✅ |
| 0.0.2 | Projektskelet, licens, dokumentation, oversættelser | ✅ |
| 0.0.3 | Rettelse: udgivelsesworkflow til SHA-256-repositoriet | ✅ |
| 0.0.4 | Baggrundsworker (`steam_api64.dll` via `ctypes`, flere SDK-versioner, valgfri præstationer) | ✅ |
| 0.0.5 | Tkinter-brugerflade, indlæsning af bibliotek, filtre, kø, fremskridtsfil, `start.bat` | ✅ |
| 0.0.6 | Moderne mørk brugerflade med liveoversigt: kørende spil, tid tilbage, statuslinjer | ✅ |
| 0.0.7 | Målspilletid: Hvert spil kører kun til lige efter målet, korteste først | ✅ |
| 0.0.8 | Tilstanden »Kun præstationer«: lås præstationer op uden at idle spilletid | ✅ |
| 0.0.9 | Hele biblioteket: gratis licenser, installerede apps/værktøjer, egne AppID'er, filtre, fremskridt for hele biblioteket | ✅ |
| 0.1.0 | Fuldstændigt lokalt Steam-bibliotek (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), automatisk `steam_api64.dll`, Portable og Installer `.exe` | ✅ |
| 0.1.1 | Rettelse: Windows-udgivelsens røgtest i GitHub Actions | ✅ |
| 0.1.2 | Rettelse: præstationer med DLL'er fra Steam SDK 1.35–1.49 (via ISteamClient) | ✅ |
| 0.1.3 | Præstationstempo (maks. pr. spil + ventetid i sekunder) og valgbar fælles datamappe (`Documents\Steam Idle Automation`) | ✅ |
| 0.1.4 | Fuldstændig præstationsoversigt (`låst op / i alt`, statuslinjer, åbne og færdige spil, liveopdateringer) | ✅ |
| 0.1.5 | Startknap, der kender den aktuelle tilstand, forhåndsvisning af præstationstempoet | ✅ |
| 0.1.6 | Separat antal for præstationer (`Spil på samme tid`, standard 1), uafhængigt af idling af spilletid | ✅ |
| 0.1.7 | Valgfri API-nøgle (øjeblikkelig lokal tilstand via Steam-klienten + sammenligning af fordele og ulemper, hybrid API-tilstand holdt aktiv) | ✅ |
| 0.1.8 | Automatisk oprydning i Steam-rester (tom shadercache og forældreløse registreringsdatabaseposter fra afinstallerede spil), tip i brugerfladen og genstart af Steam med ét klik | ✅ |
| 0.1.9 | **🎁 Gratispakker og automatisk kæde:** Detaljeret søgning efter gratispakker og filtre (ALLE / Ingen demoer / Præstationer / SteamDB-import) → Hent (baggrundssløjfe med 50/t) → Genindlæs → Præstationer → Spilletid | ✅ |
| 0.2.0 | **🎁 Liveoversigt over gratispakker og sortering med flest præstationer først:** livetabel med 6 kolonner i farver, rangeringen `🏆 Flest præstationer først`, rettet CookieJar-session, `✔ Test session` og pålidelig genkendelse af ventetiden ved 50/t | ✅ |
| 0.2.1 | **🎁 Gratispakker under Oversigt, oprydning i indstillinger og automatisk prøve under ventetid:** kompakt visning af gratispakker i Oversigt (`⏱` / `🏆` / `🎁`), sessions- og kædeindstillinger flyttet til Indstillinger, indstillelig automatisk test hvert 60. s under ventetid og genstart forfra uden tab | ✅ |
| 0.2.2 | **Fælles pulje med 32 pladser, uafhængig start/stop, `0 = fra` / endeløs tilstand og livestrøm af ALLE gratispakker + cache:** uafhængige kørsler for spilletid / præstationer / gratispakker med advarsel ved `32/32`, det gamle afkrydsningsfelt for præstationer under Ekstra fjernet, livestrømning i realtid og diskcachen `free_cache.json` til ALLE gratispakker uden portionsgrænsen `x/50` | ✅ |
| 0.2.3 | **Adaptivt, lærende skøn over tid tilbage i alle 3 tilstande (`eta_stats.json`):** varighed og dato/klokkeslæt for afslutningen i Spilletid, Præstationer og Gratispakker (med rytmelæring over flere dage, beskyttet mod udsving, som bliver mere præcis med tiden) + live tid tilbage for scanningen | ✅ |
| 0.2.4 | **Virtualiserede tabeller over hele kataloget (`VirtualTable`, 60 FPS ved over 66.000 rækker):** visningsgrænsen på 450 rækker fjernet, så hver eneste indlæst gratispakke kan rulles frem, med rangkolonnen `#` og en live områdeviser (`Rækker 1–18 af 66.122`), plus virtualiserede tabeller for spilletid/præstationer og cachet opslag i `packageinfo.vdf` | ✅ |
| 0.2.5 | **Automatisk opdatering (ved start og live) + standby / vagttilstand:** opdaterer altid biblioteket ved Start, med jævne mellemrum undervejs (indstilleligt, standard 3 min) og automatisk, når Gratispakker henter nye spil – færdige kørsler for spilletid/præstationer bliver i **⏸ Standby** og venter på nye spil, til du selv stopper | ✅ |
| 0.2.6 | **Robust scanner til 100 % af gratispakkerne:** tålmodig automatisk fortsættelse efter `HTTP 429` med live nedtælling og tilpasset tempo, automatiske nye forsøg ved `5xx` / timeouts / `IncompleteRead` og tomme sider midt i kataloget, så scanninger med 10.000–66.000+ poster kører helt til 100 % uden at stoppe for tidligt | ✅ |
| 0.2.7 | **Rækkemarkering + dobbeltklik til Steam-links, UTF-8-rettelse i workeren og deterministisk 100 %-scanning:** klik på en vilkårlig række for at markere den på tværs af alle kolonner, og dobbeltklik (`Enter`) for at åbne dens Steam-butiksside; rettet `cp1252`-nedbrud i workeren ved Unicode-navne på præstationer; deterministisk katalogscanning efter `Released_DESC` (ingen ~30 % dubletter fra relevanssorteringen) + ikke-blokerende advarsel om sessionsudløb om natten | ✅ |
| 0.2.8 | **Indbygget Steam-login i minibrowser og automatisk sessionsfornyelse hver 24. time (`steam_login.py`):** rammeløst popupvindue med ét klik på `🌐 Steam-login` (Edge/Chrome/Brave) opfanger og bekræfter automatisk `sessionid` + `steamLoginSecure` uden F12-udviklerværktøjer, plus stille automatisk cookiefornyelse hver 24. time i baggrunden, når »Husk mig« er slået til | ✅ |
| 0.2.9 | **Rettelse af Edge-genstart i minibrowseren på Windows 11:** retter for tidlig afbrydelse forårsaget af Edges kompatibilitetslag, der genstarter browseren (`--edge-skip-compat-layer-relaunch`), følger via CDP, om browseren lever, lukker rent via `Browser.close` uden forældreløse processer og sender videre til Steam-butikkens forside i stedet for `/account/licenses/` | ✅ |
| 0.3.0 | **Indstillelig, fortløbende fejlsøgningslog (`debug_log.py`):** 3 valgbare logniveauer til filen (**Fra** / **Kun vigtigt** / **Alt** med fuldt spor inkl. `worker --debug`, HTTP/CDP/pulje/nedbrudskroge), der føjes til én fortløbende `steam_idle.log` med tomme linjer ved genstart, automatisk sløring af hemmeligheder og hurtig værktøjslinje i fanen **📜 Log** | ✅ |
| 0.3.1 | **Automatisk overspring efter 3 forsøg, sikkert under ventetid, og klikbar dialog med detaljer om oversprungne:** springer automatisk enkelte gratispakker over, der ikke kan hentes eller er regionslåst, efter 3 bekræftede afvisninger uden for ventetid (skiftende prøver under ventetiden, så intet går i stå), gemmer de præcise årsager i `claimed_free.json` og gør **`X sprunget over ↗`** under **Tilføjet** klikbar med kategorifilter, søgning, link til Steam-butikken og **↻ Prøv igen** | ✅ |
| 0.3.2 | **Altid synlige, større rullepaneler med høj kontrast:** sikrer, at håndtaget mindst er 10 % højt (`virtual_table.py`), så lister med 25.000–100.000+ rækker aldrig krymper det til 1 px, løfter alle rullepaneler til en fast, ~19 px bred stålblå Steam-stil med gribelinjer, placerer dem først, så de aldrig skæres af, og erstatter fanen Logs indbyggede rullepanel, der skjulte sig selv | ✅ |
| 0.3.3 | **Højrekliksmenu til manuelt overspring af gratispakker:** højreklik på en vilkårlig pakkerække for at springe den over (eller fortryde det), åbne dens Steam-side eller kopiere dens AppID/SubID – virker live, også under en aktiv ventetid, og vises under **👤 Sprunget over manuelt** i den klikbare dialog **`X sprunget over ↗`** | ✅ |
| 0.3.4 | **Tilfældig kontrolprøve fra hele kataloget mod klynger på 3+ blokerede:** før der erklæres ventetid efter 3 `HTTP 500` i træk, testes op til 2 nye tilfældige pakker fra hele kataloget – det løser fastlåste situationer pænt, også med 10+ regionslåste spil i træk øverst (og gør også prøverne under ventetid tilfældige) | ✅ |
| 0.3.5 | **Oprydning efter mislykkede tilfældige prøver og tydeligere tabelfarver:** mislykkede tilfældige kontrol- og ventetidsprøver vender straks tilbage til `"waiting"` på deres oprindelige plads (ingen fastlåste grønne rækker) med opdateringer af brugerfladen uden kapløb; varm ravgul til igangværende forespørgsler, grøn udelukkende til tilføjede pakker | ✅ |
| 0.3.6 | **Indstillelig rækkefølge for oplåsning og oversigt af præstationer (7 tilstande + live omblanding):** rullemenu med rækkefølgen i **🏆 Præstationer** og Indstillinger (`Fremskridt`, `Flest præstationer først`, `Færrest først`, `Flest åbne først`, `Navn A→Z`, `Navn Z→A`, `Tilfældig + omblanding`) med live omsortering af køen | ✅ |
| 0.3.7 | **1:1-synkronisering af præstationstabel ↔ kø og tilbage i køen med højreklik:** allerede tjekkede titler med serverbeskyttede præstationer vises pænt under `✔ tjekket (beskyttet)` neden for de virkelig åbne spil (ingen hop ved Start/Stop), med højreklik **↻ Tjek igen for præstationer** | ✅ |
| 0.3.8 | **Stabil udgivelse på tværs af platforme (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 og ARM64):** fuldt Steamworks til macOS/Linux (`libsteam_api.dylib` Universal2/ARM64 og `libsteam_api.so` ELF64), Steam-mapper (inkl. Flatpak/Snap), finpudset brugerflade til macOS/Linux, pakning som `.dmg` / `.tar.gz` / `.deb` og en CI-/udgivelseskæde på 4 styresystemer | ✅ |
| 0.3.9 | **Mørk Windows-titellinje uden fokus, rene rullemenuer og start/hentning af enkelte poster med højreklik:** ægte mørk DWM-titellinje på Windows 10/11, der forbliver mørk uden fokus, ingen hængende blå tekstmarkering i rullemenuer og start og hentning af et enkelt spil/en enkelt pakke med højreklik i alle 3 tilstande (**⏱ Spilletid**, **🏆 Præstationer**, **🎁 Gratispakker**) | ✅ |
| 0.4.0 | Gratispakker sender nye spil live videre til Spilletid og Præstationer | ✅ |
| 0.4.1 | Rettelse: At lukke et maksimeret vindue klikker ikke længere igennem til vinduet bag det | ✅ |
| 0.4.2 | Ny udgave: native pc-app i Flutter/Dart | ✅ |
| 0.4.3 | Flutter-udgaven: alle funktioner fra Python-appen, plus regressionstests | ✅ |
| 0.4.4 | Flutter-udgaven: alle indstillinger, covercache, fuldstændig fejlsøgningslog og et Windows-installationsprogram | ✅ |
| 0.4.5 | Gratispakker: live statistik, scanningsindstillinger på stedet, 8 sorteringer | ✅ |
| 0.4.6 | Listen over gratispakker rettet: præstationer, sortering, pauseårsager, navne, AppID og markering | ✅ |
| 0.4.7 | Flutter: Indstillinger, der kun blev gemt, virker nu rigtigt, sikkerhedsspørgsmål, »Vis liste« og »Test session« | ✅ |
| 0.4.8 | Flutter: højrekliksmenuer, fuld liste over oversprungne, forklaringer, egen datamappe, butikkens scanningsrækkefølge | ✅ |
| 0.4.9 | Flutter-appen på engelsk og tysk med sprogskifter | ✅ |
| 0.5.0 | Python-appen: gratispakkelistens rækkefølge, statusfaner og klikbare fliser | ✅ |
| 0.5.1 | Spil, Steam afviser, springes over under præstationskørslen | ✅ |
| 0.5.2 | Separate installationsprogrammer til Python og Flutter, rigtige versionsmærker | ✅ |
| 0.5.3 | Python/Tkinter og Flutter/Dart bliver to adskilte programmer | ✅ |
| 0.5.4 | Hele biblioteket findes igen (Steams nye opdelte appinfo-cache) | ✅ |
| 0.5.5 | Spilletidens rækkefølge (mindst tid tilbage først) og et pålideligt stop ved målet | ✅ |
| 0.5.6 | Én liste i startrækkefølge, præstationsfaner, Flutter Portable som én enkelt EXE | ✅ |
| 0.5.7 | 📱 Telefonfjernbetjening til begge programmer | ✅ |
| 0.5.8 | Kombineret installationsprogram til begge programmer; hvert installationsprogram opdaterer også | ✅ |
| 0.5.9 | Et søgefelt i hver tabelkolonne | ✅ |
| 0.6.0 | Steams rigtige grænse for gratis licenser, rettelse af HTTP 403, alle 84 resultatkoder | ✅ |
| 0.6.1 | Portable versioner til Linux (AppImage) og macOS (ZIP) | ✅ |
| 0.6.2 | Ejede spil fra Steam-kontoen, tjek før hentning, filtre for ignorerede/ønskeliste | ✅ |
| 0.6.3 | Beskyttede præstationer springes over, refunderingsbeskyttelse | ✅ |
| 0.6.4 | Steams logincookies gemmes i Windows Legitimationsadministration | ✅ |
| 0.6.5 | 📱 Telefonapp til Android og iPhone | ✅ |
| 0.6.6 | Gratispakker: kun foræringer, demoer virkelig slået fra | ✅ |
| 0.6.7 | Præstationsvisning for hvert spil: lås enkelte præstationer op eller i | ✅ |
| 0.6.8 | Naturlig oplåsning af præstationer: mest almindelige først, tilfældige pauser | ✅ |
| 0.6.9 | Vagttilstand: henter automatisk tidsbegrænsede foræringer | ✅ |
| 0.7.0 | Ryd op i gratis licenser | ✅ |
| 0.7.1 | Farm byttekort | ✅ |
| 0.7.2 | Idling holder pause, mens du selv spiller | ✅ |
| 0.7.3 | Bruger Steams egen steamclient64.dll | ✅ |
| 0.7.4 | Indløs mange Steam-nøgler på én gang | ✅ |
| 0.7.5 | Ønskeliste og tilbudsalarm | ✅ |
| 0.7.6 | Diskplads og installationer | ✅ |
| 0.7.7 | Krypteret telefonfjernbetjening (TLS med certificate pinning) | ✅ |
| 0.7.8 | Håndtering af gemte spil | ✅ |
| 0.7.9 | Kørende spil viser ikke længere den aktuelle kørsel to gange | ✅ |
| 0.8.0 | Valgfri oprydning i biblioteket, klogere oprydning i gratis licenser | ✅ |
| 0.8.1 | Klogere skøn over tid tilbage i flere trin, der lærer din rytme | ✅ |
| 0.8.2 | Certifikater fra gennemprøvede biblioteker (ingen egen kryptografi) | ✅ |
| 0.8.3 | Idlemålet »pris pr. time« | ✅ |
| 0.8.4 | Bekræftede opdateringer, sikrere telefonfjernbetjening, kodescanning gennemgået | ✅ |
| 0.8.5 | Statistikoversigt med kontoens værdi | ✅ |
| 0.8.6 | Fællesskabsstandarder, skabeloner og en wiki på 17 sprog | ✅ |
| 0.8.7 | Fuldstændig wiki: 12 sider på 17 sprog | ✅ |
| 0.8.8 | Wikien taget tilbage for nu | ✅ |
| 0.8.9 | Gratispakker fortsætter efter en internetafbrydelse | ✅ |
| 0.9.0 | Fuldstændig wiki: 12 sider på 17 sprog | ✅ |
| 0.9.1 | Autostart sammen med pc'en, genoptagelse efter en genstart, telefonalarm ved offline | ✅ |
| 0.9.2 | DLC og mods uden deres basisspil genkendes | ✅ |
| 0.9.3 | Gratis basisspil først, betalte spil springes over, »Prøv oversprungne igen« rettet | ✅ |
| 0.9.4 | Prøv beskyttede præstationer igen, dialog til genindlæsning af gratispakker | ✅ |
| 0.9.5 | Gratispakkernes cache gemmes læsbart (én post pr. linje) | ✅ |
| 0.9.6 | Prøv beskyttede præstationer igen fra en menu på dens egen fane | ✅ |
| 0.9.7 | Ærlige tællere under søgning, dialoger åbner over appens vindue | ✅ |
| 0.9.8 | En klar årsag for hver butiksside uden gratis licens | ✅ |
| 0.9.9 | Installationsprogrammet lukker først det kørende program, beholder genvejen på skrivebordet, udseendet Design Alpha | ✅ |
| 1.0.0 | Early Access genkendes, Steam afgør aktiveringsgrænsen | ✅ |
| 1.0.1 | Installationsprogrammet med Design Alpha viser en live liste over kopierede filer | ✅ |
| 1.0.2 | Nedbrudssikker lagring i begge apps, udgivelsesspærre | ✅ |
| 1.0.3 | Pakker hentes i den rækkefølge, listen viser | ✅ |
| 1.0.4 | Hver udgivelse bygger præcis det commit, der startede den | ✅ |
| 1.0.5 | Ingen falsk »session udløbet« ved Steams grænse | ✅ |
| 1.0.6 | Indstillingssiden i op til tre kolonner på brede skærme | ✅ |
| 1.0.7 | Samlet tid tilbage for alle tre tilstande | ✅ |
| 1.0.8 | Kombineret mål, målet kan ændres live under en kørsel | ✅ |
| 1.0.9 | Antal præstationer som i Steam-profilen (kan slås til og fra) | ✅ |
| 1.1.0 | 🤖 AI-assistenter (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … kan læse og (valgfrit) styre programmet | ✅ |
| 1.1.1 | »Forbind Claude Desktop« finder den nye Claude-datamappe | ✅ |
| 1.1.2 | Kører videre ved siden af uret (ikon i systembakken med oversigt), husker vinduet | ✅ |
| 1.1.3 | Tjekket af Steam-profilen er forklaret i indstillingerne og kan begynde forfra; profilens tal rettet | ✅ |
| 1.1.4 | Fuldstændig køreplan igen, hver udgivelse bliver et GitHub-deployment | ✅ |
| 1.1.5 | Windows-.exe med egen bootloader og fildetaljer (udgiver Rheinwolf), færre falske alarmer fra Defender | ✅ |
| 1.1.6 | Hver udgivelse får også sin pakke; gamle udgivelser registreret som deployments | ✅ |
| 1.1.7 | Hver JSON-fil er læsbar og sorteret A–Z / 0–∞, nye poster sættes på plads | ✅ |
| 1.1.8 | Native Windows ARM64-downloads til begge programmer (Steam-workeren forbliver x64) | ✅ |
| 1.1.9 | Cache hele Steam-kataloget (opdater / genopbyg) og en egen cachemappe | ✅ |
| 1.2.0 | Kataloget indekserer hver app (demoer, DLC, mods …) med butiksdetaljer og et statistikvindue | ✅ |
| 1.2.1 | Én fælles ændringslog: fælles ændringer skrives én gang | ✅ |
| 1.2.2 | Telefonparring krypteret med Windows, engangskoder, pc'en findes igen, egen TOTP-adgangskode, appens startskærm | ✅ |
| 1.2.3 | Flutter-rettelse: Kryptering af gamle indstillinger blokerer ikke længere config.json | ✅ |
| 1.2.4 | Ét animeret Windows-installationsprogram til begge programmer (x64/ARM64), enkeltfiler i én ZIP | ✅ |
| 1.2.5 | Opdatering på få sekunder uden installationsprogram: hentning i baggrunden, ét klik, kørende spil fortsætter | ✅ |
| 1.2.6 | Flutter-programmet på Linux og macOS, ét installationsprogram hver til Linux (.run) og macOS (.dmg) | ✅ |
| 1.2.7 | Steam-login overlever opdateringer, lukning af loginvinduet blokerer ikke længere knappen | ✅ |
| 1.2.8 | Tjekket af Steam-profilen dækker hele kataloget igen (antal først, 429 sænker farten) | ✅ |
| 1.2.9 | Steams egen steamclient64.dll er standard overalt (spillets DLL = fejlsøgningsvalg) | ✅ |
| 1.3.0 | Hvert deployment nævner sin version, ingen huller mere | ✅ |
| 1.3.1 | Alle cacher i én SQLite-fil (steam_cache.db), cacheadministration i indstillingerne | ✅ |
| 1.3.2 | Fuldstændig Windows-udgivelse af 1.3.1 (Flutter-tests også på Windows) | ✅ |
| 1.3.3 | Altid den nyeste SQLite i begge programmer, versionen vises i cacheadministrationen | ✅ |
| 1.3.4 | Cacheadministrationen er live og korrekt, gratispakkernes cache med alle slags | ✅ |
| 1.3.5 | Forhåndsversion af Windows-installationsprogrammet for hver pull request (prøv før udgivelsen) | ✅ |
| 1.3.6 | AES-256-kryptering af alle hemmeligheder på alle systemer + overførselspakke (Argon2id) | ✅ |
| 1.3.7 | Statistik- og præstationseditor (rediger værdier som i SAM/SGI, sikkerhedskopier, 20 valgmuligheder) | ✅ |
| 1.3.8 | Tidsplaner for idling: hvornår hver funktion må køre (regler, pr. funktion, datointerval) | ✅ |
| 1.3.9 | Gemmesteder ud over Steam Cloud fra Ludusavi-databasen | ✅ |
| 1.4.0 | Python-brugerfladen på 17 sprog, følger systemets sprog | ✅ |
| 1.4.1 | Editor til gemte spil (JSON/INI/XML/plist/SQLite/registreringsdatabase/hex, sikkerhedskopi før hver ændring, 22 valgmuligheder) | ✅ |
| 1.4.2 | Native iPhone-app med Liquid Glass (iOS 26), nye appikoner, 26 designvalg | ✅ |
| 1.4.3 | Flutter-brugerfladen på 17 sprog, følger systemets sprog | ✅ |
| 1.4.4 | Rettelse: Python-vinduet frøs ved »Søg efter opdateringer« | ✅ |
| 1.4.5 | Rettelse: Gratispakker viser ikke længere spil, der ikke er udkommet (»Kommer snart«) | ✅ |
| 1.4.6 | Cache og Steam-katalog på ét sted, profiltjekket begynder ikke længere forfra ved biblioteket | ✅ |
| 1.4.7 | Egen fane til gemte spil: søg i hele biblioteket, rediger, sikkerhedskopiér eller åbn gemte spil med ét klik; højreklik → Rediger gemt spil | ✅ |
| 1.4.8 | Rettelse: Musehjulet rullede også vinduet bag en dialog | ✅ |
| 1.4.9 | Fanen Butikssøgning: hele Steam-kataloget, filtre, forudindstillinger, skjul ejede spil | ✅ |
| 1.5.0 | Opdateringsvinduet viser fælles ændringer; opdatering med ét klik for installationer til alle brugere | ✅ |
| 1.5.1 | Gratispakker: finfilter efter bedømmelse, tags og sprog, playtests, pause mens du spiller | ✅ |
| 1.5.2 | Idling holder pause, mens du spiller på en anden enhed (f.eks. Steam Deck) | ✅ |
| 1.5.3 | Samlinger fylder sig selv efter regler (demoer, 100 %, genre, tags, bedømmelse …), med forhåndsvisning og sikkerhedskopi | ✅ |
| 1.5.4 | Oplåsningstempo som i en gennemspilning: rækkefølge og pauser efter procenttallene på verdensplan eller en vens offentlige profil | ✅ |
| 1.5.5 | Kommandolinje og servertilstand uden vindue, plus et Docker-image med Steam | ✅ |
| 1.5.6 | AI-assistenter også i Flutter-programmet; rigtigt Claude-plugin i hver udgivelse; forbindelsesvindue med lamper | ✅ |
| 1.5.7 | Gemte spil med almindelige ord, snydemenu til 20 spil, mods fra deres eget GitHub-repository (kun offlinespil) | ✅ |
| 1.5.8 | Nyt Python-vindue (Qt) med designs, løbelys og blød rulning; det klassiske vindue er der stadig | ✅ |
| 1.5.9 | Skift mellem dine egne Steam-konti uden adgangskode; hver konto med sine egne lister og indstillinger | ✅ |
| 1.6.0 | Ét animeret installationsprogram til Linux: begge programmer, x86_64 og ARM64 i én fil | ✅ |
| 1.6.1 | Byttekort, lager og fællesskabsmarked i ét vindue: priser, værdi i ædelsten, manglende kort, salg først efter dit ja | ✅ |
| 1.6.2 | Hjælp til Steam-begivenheder: hvad udsalget giver gratis, hvad der stadig er åbent, datoer og påmindelser; opdagelseskø efter ønske | ✅ |
| 1.6.3 | Administrer skærmbilleder (sikkerhedskopi, gendannelse, eksport, tilføjelse) og Workshop-filer, også rester fra afinstallerede spil | ✅ |
| 1.6.4 | Idlemålet »så længe folk er om at gennemføre spillet« (IGDB eller dine egne tider) med en kolonne i biblioteket | ✅ |
| 1.6.5 | Hurtigste 100 % i dit bibliotek, søgning efter vejledninger til hver præstation, diagram over dine oplåsninger over tid | ✅ |
| 1.6.6 | Brug ledige præstationspladser til spilletid | ✅ |
| 1.6.7 | Flutter-programmet: brugbart lige efter en opdatering, kørende spil forbliver synlige, vinduet åbner på den rigtige skærm | ✅ |
| 1.6.8 | Manglende spilbilleder hentes fra Steam og SteamGridDB, billeder i Python-bibliotekslisten | ✅ |
| 1.6.9 | Steam-familie: lånte spil med deres ejer og forsigtige regler for at idle dem | ✅ |
| 1.7.0 | Alle nye funktioner afprøvet sammen: fælles pladser, små vinduer og tilbageværende tyske tekster rettet | ✅ |
| 1.7.1 | Opdateringsvindue med hele ændringsloggen på dit sprog; ufærdige udgivelser springes over | ✅ |
| 1.7.2 | Nyt vindue: blød rulning, filtre uden ventetid, billeder læst på forhånd; spil kører videre, når du skifter vindue | ✅ |
| 1.7.3 | Installationsprogrammet opdaterer, mens spil kører | ✅ |
| 1.7.4 | Billeder fra hele Steam-butikken på forhånd, hvis du vil: størrelsen måles først, sæt på pause og fortsæt | ✅ |
| 1.7.5 | Spil uden licens tæller som tjekket i stedet for at være åbne for evigt | ✅ |
| 1.7.6 | Rækkenumre yderst til venstre i hver spilliste, kun som rettesnor under rulning | ✅ |
| 1.7.7 | Automatiske opdateringer: fra, kun hent eller installer af sig selv, med dine egne søgetider og uden spørgsmål fra Windows | ✅ |
| 1.7.8 | Butiksbilleder indlæses igen, efter at Steam flyttede sin billedserver, og fejl nævner den rigtige årsag | ✅ |
| 1.7.9 | Det nye vindue er ordnet og kompakt: egne menupunkter, centrerede indstillinger, zoom til listerne og vinduet | ✅ |
| 1.8.0 | Automatiske opdateringer venter ikke længere på Gratispakker, som fortsætter bagefter, hvor den slap | ✅ |
| 1.8.1 | Gratispakker fortsætter også efter en opdatering, når Steam-login ikke er gemt | ✅ |
| 1.8.2 | Spilletid tælles én gang: rigtige timer efter en opdatering, et stop eller en pause | ✅ |
| 1.8.3 | Alle mapper i én oversigt: flyt hver enkelt til sin egen plads, sikkert kopieret og sammenlignet | ✅ |
| 1.8.4 | Nye gratispakker kommer live fra Steams ændringsliste og stilles forrest i køen | ✅ |
| 1.8.5 | Opdateringer kan meldes via push i stedet for at blive søgt efter; det faste søgetidspunkt er væk | ✅ |
| 1.8.6 | Efter en opdatering kommer vinduet tilbage maksimeret og på sin skærm, også hvis det var minimeret | ✅ |
| 1.8.7 | Ikonet ved siden af uret er der, så længe programmet kører | ✅ |
| 1.8.8 | Push-beskeder til telefonen, også når telefonappen er lukket, plus en alarm, når pc'en bliver tavs | ✅ |
| 1.8.9 | Kortmarked: højeste købsordre, nye priser for egne annoncer, fremstilling og åbning af boosterpakker, fællesskabslogin repareret | ✅ |
| 1.9.0 | Gennemspilningstid, Steam Deck og ProtonDB i butikssøgningen og samlingsreglerne, skabelonerne »Mestret« og »Opgivet« | ✅ |
| 1.9.1 | Emblemer viser, hvilke manglende kort botten hos SteamCardExchange har på lager, med link (der sendes ingen byttetilbud) | ✅ |
| 1.9.2 | Steam Deck: Et Decky-plugin viser idlestatus i spiltilstand og starter eller stopper pc'en | ✅ |
| 1.9.3 | Lageret som hovedside: filtrer, beskyt og sælg alt det, du aldrig bruger | ✅ |
| 1.9.4 | Snubletråd: Appen opdager selv, når Steam ikke lægger spilletid til eller viser andre timer | ✅ |
| 1.9.5 | Placeringsjæger på statistiksiden: samlet spilletid, live nedtælling til næste mål, egen rangtitel | ✅ |
| 1.9.6 | En rapport hver morgen på din telefon: timer, nye gratis spil, præstationer og fejl siden i går | ✅ |
| 1.9.7 | Én knap stopper alt, en anden lukker også programmet helt | ✅ |
| 1.9.8 | Årets tilbageblik: din pc's personalemappe med timer, vagter og en udtalelse, kun ud fra registrerede data | ✅ |
| 1.9.9 | Besked, når du selv starter et 33. spil; et idlet spil kan gøre plads | ✅ |
| 2.0.0 | Steam-login fornyer sig selv i tide; udløber det alligevel, venter kun Gratispakker | ✅ |
| 2.0.1 | Placeringsjæger også i det klassiske vindue, én samlet spilletid overalt, Steams grænse forklaret på dit sprog | ✅ |
| 2.0.2 | Meget mindre hukommelse: Steam-kataloget ligger kun én gang i RAM, eller kun den aktive del, hvis du vil | ✅ |
| 2.0.3 | Log på Steam fra telefonen: ét tryk åbner Steam-appen, og Gratispakker fortsætter | ✅ |
| 2.0.4 | Hurtigere start af Python-programmet: vindue, oversigt og kørende spil først, resten efterhånden | ✅ |
| 2.0.5 | iPhone-app: Hvert kort og hvert spil åbner en side, iOS 27-design, Live Activity, widgets, Siri; de samme sider på Android | ✅ |
| 2.0.6 | iPhone-appen hedder nu *Idle Remote*, demo uden pc, forberedt til TestFlight og AltStore PAL | ✅ |
| 2.0.7 | Jævnt nyt vindue i Python-programmet: designs, sider og lister reagerer med det samme, kørende spil er grønne | ✅ |
| 2.0.8 | Spillelister med op til 32 yndlingsspil, der kører, til du stopper dem, og en tilstand kun til betalte spil | ✅ |
| 2.0.9 | Pc-belysning (RGB): tastatur, mus og blæsere viser vinduets løbelys | ✅ |
| 2.1.0 | Spilletidslisten med fanerne Alle, Åbne, Færdige og Sprunget over, altid live | ✅ |
| 2.1.1 | Butikssøgning efter billige spilpakker med prisen pr. nyt spil, og markerede spil lægges samlet i Steam-kurven | ✅ |
| 2.1.2 | Steam Ladder i placeringsjægeren: din plads i verden, regionen og landet, og hvem du overhaler som den næste | ✅ |
| 2.1.3 | Flytning af mapper: Bjælken kører hele tiden; pop op-vinduer åbner, hvor programmet er; hele ændringsloggen gemt offline | ✅ |
| 2.1.4 | Ét billedlager til alle vinduer; spilliste, ønskeliste, lager og priser er der med det samme efter start; alle cacher i én tabel | ✅ |
| 2.1.5 | Forbind en gammel datamappe efter et nyt Windows: genkendt og flettet sammen, intet overskrevet | ✅ |
| 2.1.6 | Telefonfjernbetjening på farten uden VPN: gennem en postkasse på din egen gratis Cloudflare-konto; Tailscale forbliver en mulighed med hjælp trin for trin | ✅ |
| 2.1.7 | Idlede spil gør selv plads, når du starter et spil, så det bliver ved 32; ingen 33 spil efter en opdatering | ✅ |
| 2.1.8 | Præstationer tælles én gang under en kørsel; spilletid og statuslinje følger den åbne visning; det klassiske vindue tegner uden forsinkelse | ✅ |
| 2.1.9 | Pakkekatalog: hver pakke på Steam i cachedatabasen, holdt frisk af Steams ændringsliste | ✅ |
| 2.2.0 | Ændringslogvinduet: Ufærdige versioner er markeret, og hver ældre version kan hentes tilbage | ✅ |
| 2.2.1 | Tabel i fanen Præstationer: bibliotek, gratispakker og hvert spil på Steam, hver med det, Steam-profilen tæller | ✅ |
| 2.2.2 | Telefonfjernbetjening: Adresselisten siger, hvordan Cloudflare passer ind, og om det er sat op | ✅ |
| 2.2.3 | Telefonfjernbetjening: ét kort til hjemme og på farten, en fast adresse, og hvilken vej der er i brug | ✅ |
| 2.2.4 | Telefonapp: åbner direkte med hoved-pc'en, oversigten kan slås fra, forbindelsens vej vises | ✅ |
| 2.2.5 | Ny README: mærker, appikon og billeder | ✅ |
| 2.2.6 | Telefonapp: pingknap med millisekunderne til pc'en og tilbage, ændringslog ved tryk på appens version | ✅ |
| 2.2.7 | Fælles pladser: Spillet længst fra sit mål holder pause, et næsten færdigt venter ikke længere efter en genstart | ✅ |
| 2.2.8 | Ét vindue til pc-programmet, Qt-vinduet; det klassiske vindue og Flutter-programmet til pc'en får en afskedsudgivelse | ✅ |
| 2.2.9 | Ét program til pc'en, del 1: Flutter-programmet bygges ikke længere | ✅ |
| 2.3.0 | Ét program til pc'en, del 2: Kildekoden fjernet | ✅ |
| 2.3.1 | Ét program til pc'en, del 3: Resten fjernes | ✅ |
| 2.3.2 | Ét program til pc'en: Flutter-programmet er ikke længere med, telefonappene bliver | ✅ |
| 2.3.3 | Pinghistorik: Hver måling gemmes på pc'en, i begge retninger, og vises i telefonappen | ✅ |
| 2.3.4 | Nye billeder i README: Ét program til pc'en | ✅ |
| 2.3.5 | Opdateringer i fuldt dagslys: knapper i titellinjen, en Windows-notifikation med nedtælling og et kort, mens vinduet er væk | ✅ |
| 2.3.6 | Fejl fra hverdagen: filer i brug, spil, Steam afviser, og markedslogin | ✅ |
| 2.3.7 | Notifikationer direkte fra telefonappen, uden ntfy: med det samme på Android, forberedt til iPhone | ✅ |
| 2.3.8 | Lageret gemt for altid: indhold, priser, prishistorik og hele Steam-markedet, hvis du vil | ✅ |
| 2.3.9 | Vinduet fryser ikke længere, når du åbner ændringsloggen | ✅ |
| 2.4.0 | Historik for hver lagergenstand: hvor mange du havde, hvad den kostede, og hvornår | ✅ |
| 2.4.1 | Kun to navne er tilbage: pc-app og telefonapp | ✅ |
| 2.4.2 | Vinduet fryser ikke længere, mens lageret indlæses; Steam-markedet siger, hvad det venter på | ✅ |
| 2.4.3 | Alle appens cacheindstillinger står ordnet på ét sted i indstillingerne | ✅ |
| 2.4.4 | Prishistorik for hver genstand på Steam-markedet, hvis du vil, og separate opdateringsintervaller for dine egne genstande og hele markedet | ✅ |
| 2.4.5 | Præstationer fra et manglende DLC blokerer ikke længere kørslen, og programmet viser, hvilket DLC der har resten, og hvad det koster | ✅ |
| 2.4.6 | Gratispakker leder efter gratis DLC'er til hvert spil og tilføjer dem lige efter det | ✅ |
| 2.4.7 | Gratispakker tæller rigtigt igen: ingen pakker »ikke indlæst endnu«, som allerede er på listen | ✅ |
| 2.4.8 | Telefonapp: loggen som en miniterminal | ✅ |
| 2.4.9 | Placeringsjæger: sammenlign kun betalte spil, live timer på iPhone | ✅ |
| 2.5.0 | Android-app: genopbygget fra bunden i Pixel-look | ✅ |
| 2.5.1 | Internetafbrydelse: Spillene kører videre, bagefter sammenligner appen med Steam, og en infotavle på telefonen viser resultatet | ✅ |
| 2.5.2 | Android-appen opdaterer sig selv, lige ved siden af ændringsloggen; iPhone-appen siger til, når der er en ny version | ✅ |
| 2.5.3 | Færre fastfrysninger: Gratispakker, lager og statistik holder ikke længere vinduet op | ✅ |
| 2.5.4 | Oplåsningstempo efter rigtige profiler: flere profiler, forhåndsvisning pr. spil, egen profil pr. spil, rolige nætter | ✅ |
| 2.5.5 | Gemte spil fra spil, der ikke er fra Steam, og sikrere sikkerhedskopier af gemte spil i Windows' registreringsdatabase | ✅ |
| 2.5.6 | Hurtig start: Vinduet åbner, så snart oversigten er klar, de andre sider følger i et roligt øjeblik | ✅ |
| 2.5.7 | Administrer telefoner: en liste over alle parrede telefoner, rettigheder til hver (kun kigge, styre, administrator), log enkelte telefoner af | ✅ |
| 2.5.8 | Messenger mellem pc'en og telefonerne: enkelt- og gruppechats, end-to-end-krypteret | ✅ |
| 2.5.9 | Præstationssæt med bjælker og et eget mål; manuel oplåsning springer det over, der er uden for rækkevidde | ✅ |
| 2.6.0 | Nyheder til Discord, Telegram, Home Assistant eller din egen adresse, hver med sit eget udvalg af beskeder og en testknap | ✅ |
| 2.6.1 | En huskeliste til genstande på Steam-markedet med prisalarm på pc og telefon | ✅ |
| 2.6.2 | Ikke flere sjældne nedbrud, når vinduet åbner eller lukker | ✅ |
| 2.6.3 | iPhone-app: Messengeren virker i demoen og siger til, når nøgleringen er lukket | ✅ |
| 2.6.4 | Viser og melder gratis spil hos Epic, GOG og Prime Gaming, med slutdato og link til butikssiden | ✅ |
| 2.6.5 | Byt overskydende byttekort én til én med venner | ✅ |
| 2.6.6 | Selvdestruktionstilstand: hele biblioteket på én gang | ✅ |
| 2.6.7 | Rettet: Forkerte overskrifter i indstillingerne | ✅ |
| 2.6.8 | Årets tilbageblik med en Steam Replay-side: Steams egne tal ved siden af appens | ✅ |
| 2.6.9 | Rettet: Selvdestruktionstilstand på en Mac | ✅ |
| 2.7.0 | Rettet: Én post på proceslinjen og i startmenuen i Windows | ✅ |
| 2.7.1 | Rettet: Installationsprogrammet giver ikke længere op på grund af et program, der allerede er afsluttet | ✅ |
| 2.7.2 | Par en telefon hvor som helst, via mobildata og med VPN slået til | ✅ |
| 2.7.3 | iPhonen viser sit eget navn, og de decimaler, du har valgt, gælder overalt | ✅ |
| 2.7.4 | Loggen på telefonen er live og så lang, som du vil | ✅ |
| 2.7.5 | Android-app: tilbage til en ældre version og et nyt navn | ✅ |
| 2.7.6 | Samlet spilletid med op til 20 decimaler, delt helt ned til attosekunder | ✅ |
| 2.7.7 | Årets tilbageblik er nu også på telefonen | ✅ |
| 2.7.8 | En browserudvidelse, der på Steams sider viser, hvor langt et spil er her | ✅ |
| 2.7.9 | Pc'en holder sig vågen, mens den idler, og kan gå i dvale, når alt er færdigt | ✅ |
| 2.8.0 | En terning vælger fra dit eget bibliotek, hvad du spiller i dag | ✅ |
| 2.8.1 | En udgivelseskalender viser, hvornår spillene på din ønskeliste udkommer | ✅ |
| 2.8.2 | Telefonapp: Android 7.0 når GitHub igen | ✅ |
| 2.8.3 | Telefonapp: Loggen afbrydes ikke længere under indlæsning | ✅ |
| 2.8.4 | Placeringsjæger: enkle nedtællinger, et andet mål og den samlede tid i dage | ✅ |
| 2.8.5 | Kvittér for internetafbrydelser, slå dem op senere, og se alle IP-adresser | ✅ |
| 2.8.6 | Snubletråd: hvor meget der mangler, hvorfor, og hvordan det løses | ✅ |
| 2.8.7 | Telefonapp: Android-telefoner viser deres model | ✅ |
| 2.8.8 | En telefon kan tage en anden telefon med | ✅ |
| 2.8.9 | Telefonfjernbetjening: alt på én overskuelig side, med én QR-kode | ✅ |
| 2.9.0 | Android-app: demo uden pc, klar til Google Play | ✅ |
| 2.9.1 | Opsætningsassistent: trin for trin gennem de vigtigste indstillinger | ✅ |
| 2.9.2 | Placeringsjæger: hver næste plads, også langt under top 100 | ✅ |
| 2.9.3 | Telefonapp: Lange værdier klemmer ikke længere teksten | ✅ |
| 2.9.4 | Telefonliste: Hvor gammel er Androids sikkerhedsopdatering? | ✅ |
| 2.9.5 | Messenger: de samme indstillinger på alle enheder | ✅ |
| 2.9.6 | Notifikationer: én besked i stedet for 29 og mere ordnede indstillinger | ✅ |
| 2.9.7 | De samme indstillinger på alle enheder, ikke kun i messengeren | ✅ |
| 2.9.8 | Programmets indstillinger på telefonen | ✅ |
| 2.9.9 | Telefonapp: Demoen blandes ikke længere sammen med din rigtige pc | ✅ |
| 3.0.0 | Spørg Steam Ladder igen med ét tryk, på telefonen og på pc'en | ✅ |
| 3.0.1 | Placeringsjæger: pladser og timer i én liste, og talkortene øverst | ✅ |
| 3.0.2 | Selvdestruktionstilstand: installerede spil for alvor, og ingen telefon må starte den | ✅ |
| 3.0.3 | Gratis og betalte spil idler efter hinanden, og du vælger den første liste | ✅ |
| 3.0.4 | Alle åbne byttekort i ét hug, med en besked, når et kort er kommet | ✅ |
| 3.0.5 | Lister af samme størrelse i alle tilstande og kun hele rækker | ✅ |
| 3.0.6 | Ét nummer til hver ændring og en side til hjælp og kontakt | ✅ |
| 3.0.7 | En lille fest, når din samlede spilletid når et mål, på pc'en og på telefonen | ✅ |
| 3.0.8 | Indhentningsberegner til et spils rangliste over spilletid | ✅ |
| 3.0.9 | Hvad idling koster i strøm | ✅ |
| 3.1.0 | Android: en widget til hjemmeskærmen | ✅ |
| 3.1.1 | Fortæl din pc, hvad den skal gøre: stemmekommandoer i telefonappen | ✅ |
| 3.1.2 | Sammenlign din spilletid med dine Steam-venner | ✅ |
| 3.1.3 | iPhone: Widgetten indhenter Android | ✅ |
| 3.1.4 | Android- og iPhone-appene på lige fod | ✅ |
| 3.1.5 | Telefonens indstillinger i en ny rækkefølge, den samme overalt fra starten | ✅ |
| 3.1.6 | En Gem-knap i stedet for at ændre alt på én gang | ✅ |
| 3.1.7 | Spilletid bygges af blokke på sin egen side | ✅ |
| 3.1.8 | Sikkerhedsfund gennemgået og huller lukket | ✅ |
| 3.1.9 | Rettelser til spilletidsplanerne og telefonappene | ✅ |
| 3.2.0 | Tabte 100 %: færdige spil, der fik nye præstationer | ✅ |
| 3.2.1 | Sammenlign din spilletid med venner, også på telefonen | ✅ |
| 3.2.2 | Skjul enkelte spil i hver liste | ✅ |
| 3.2.3 | Browserudvidelse: pris og laveste pris på butikssider | ✅ |
| 3.2.4 | Nyheder og patchnoter til dine egne spil | ✅ |
| 3.2.5 | Sælg hele lageret i dit eget tempo | ✅ |
| 3.2.6 | Sammenlign dine præstationer med dine Steam-venner | ✅ |
| 3.2.7 | Køb manglende byttekort som én samlet pakke | ✅ |
| 3.2.8 | Rettelser til salg, venner, nyheder og skjulte spil | ✅ |
| 3.2.9 | Usynlig for venner | ✅ |
| 3.3.0 | Betalte priser | ✅ |
| 3.3.1 | Kortvagt | ✅ |
| 3.3.2 | Rettelser til kortvagten, stop og kontoskift | ✅ |
| 3.3.3 | Ønskepriser til din ønskeliste | ✅ |
| 3.3.4 | Gemte spil sikkerhedskopieres af sig selv | ✅ |
| 3.3.5 | Dit Steam-niveau og den billigste vej op | ✅ |
| 3.3.6 | Sikrere sikkerhedskopier af gemte spil, rettelser til ønskepriser og Steam-niveauet | ✅ |
| 3.3.7 | Steam-tjekket opdager, når Steam ændrer noget | ✅ |
| 3.3.8 | Skærmbilleder kopieres af sig selv til din egen mappe | ✅ |
| 3.3.9 | Sikrere kopier af skærmbilleder og et mildere Steam-tjek | ✅ |
| 3.4.0 | Hvilke spil kan ryge ud, når et drev er fuldt | ✅ |
| 3.4.1 | En dagbog over det, du virkelig spillede | ✅ |
| 3.4.2 | »Skaf plads« og »Spildagbog« siger det samme, og intet ryger ud uden et spørgsmål | ✅ |
| 3.4.3 | Et trofæskab med dine sjældneste præstationer | ✅ |
| 3.4.4 | Arbejd dig gennem din skammens bunke | ✅ |
| 3.4.5 | »Trofæskab« fyldes uden præstationstilstanden, og »Skammens bunke« kender dit rigtige tempo | ✅ |
| 3.4.6 | Steams downloads på et øjeblik | ✅ |
| 3.4.7 | Se, hvilke af dine spil der ikke længere kan købes | ✅ |
| 3.4.8 | Idling kommer altid tilbage efter en download, og »Stop alt« når hvert spørgsmål til Steam | ✅ |
| 3.4.9 | Se, hvilke DLC'er dine spil mangler, og hvad de koster | ✅ |
| 3.5.0 | Se, ændr og få alle dine spils startparametre tilbage | ✅ |
| 3.5.1 | Startparametre forbliver hele, adgangskoder forbliver skjult, og intet DLC udelades | ✅ |
| 3.5.2 | Hvor mange der spiller dine spil lige nu | ✅ |
| 3.5.3 | Se de gemte spil i din Steam Cloud, og kopiér dem til din pc | ✅ |
| 3.5.4 | Steam Cloud kopieres virkelig, og spillertallene ved, hvad der er sædvanligt | ✅ |
| 3.5.5 | Dine egne noter, bedømmelser og tilstande til hvert spil | ✅ |
| 3.5.6 | Dine spil fra andre butikker, sammenlignet med Steam | ✅ |
| 3.5.7 | Noter overskrives aldrig, og ingen launcher mister sine spil | ✅ |
| 3.5.8 | Programmer, der starter og slutter sammen med dine spil | ✅ |
| 3.5.9 | Hold øje med og gem dine Workshop-mods | ✅ |
| 3.6.0 | Hvert sprog er sin egen fil | ✅ |
| 3.6.1 | Vælg din skrifttype: 60 medfølger, over 1.800 flere efter behov | ✅ |
| 3.6.2 | Sprog bliver, frakoblede mods går ikke tabt, programmer starter pålideligt | ✅ |
| 3.6.3 | Fem nye sprog: indonesisk, vietnamesisk, thai, bengali og urdu | ✅ |
| 3.6.4 | Browserudvidelse: markedsværdier på Steams sider | ✅ |
| 3.6.5 | Sprog og skrifttyper bor kun i deres mapper | ✅ |
| 3.6.6 | Skrifttypeterningen: en anden skrifttype hver få minutter, timer, dage, uger eller måneder | ✅ |
| 3.6.7 | En spilaften med dine Steam-venner | ✅ |
| 3.6.8 | Stille opdateringer beholder genvejen på skrivebordet, en mislykket installation siger det | ✅ |
| 3.6.9 | Tre dialekter: bayersk, plattysk og schweizertysk | ✅ |
| 3.7.0 | Spilaftenen kender nye venner, browseren spørger roligt, systemer på dialekt får tysk | ✅ |
| 3.7.1 | Hele telefonappen i realtid | ✅ |
| 3.7.2 | Begge tider på telefonen: for de spil, du har nu, og med alle gratispakker | ✅ |
| 3.7.3 | Steam-login med telefonen virker igen, med en advarsel, før det udløber | ✅ |
| 3.7.4 | En ny forside på GitHub, der kan læses på et øjeblik | ✅ |
| 3.7.5 | Steam-niveau og byttekort finder dine emblemer igen | ✅ |
| 3.7.6 | Hver liste fylder vinduet, uanset dets størrelse | ✅ |
| 3.7.7 | Fuld skærm har en synlig vej ud, og en anden start åbner ikke et andet program | ✅ |
| 3.7.8 | Et nyt banner: en endeløs knude af ståltråd | ✅ |
| 3.7.9 | Mærkerne på forsiden er i orden igen | ✅ |
| 3.8.0 | Banneret bevæger sig nu | ✅ |
| 3.8.1 | Dialekterne flytter fra forsiden ind i wikien | ✅ |
| 3.8.2 | Nyt sprog: spansk (Latinamerika) | ✅ |
| 3.8.3 | Én afvist pakke holder ikke længere alle de andre gratispakker tilbage | ✅ |
| 3.8.4 | Du bestemmer, hvor mange tilfældige pakker der tjekkes efter et afslag | ✅ |
| 3.8.5 | Tolv små ting fra det gamle vindue er tilbage | ✅ |
| 3.8.6 | Nyt sprog: portugisisk (Portugal) | ✅ |
| 3.8.7 | Nyt sprog: malajisk | ✅ |
| 3.8.8 | Nyt sprog: tjekkisk | ✅ |
| 3.8.9 | Nyt sprog: ungarsk | ✅ |
| 3.9.0 | Nyt sprog: rumænsk | ✅ |
| 3.9.1 | Nyt sprog: svensk | ✅ |
| 3.9.2 | Nyt sprog: græsk | ✅ |
| 3.9.3 | Nyt sprog: bulgarsk | ✅ |
| 3.9.4 | Vinduet forbliver inden for rækkevidde, når skærme slukkes og tændes | ✅ |
| 3.9.5 | Nyt sprog: dansk | ✅ |
| 3.9.6 | Nyt sprog: finsk | ✅ |
| 3.9.7 | Nyt sprog: bokmål | ✅ |
| 3.9.8 | Køb manglende kort: pc’en læser priserne på alle sæt | ✅ |
| 3.9.9 | Kun én Live Activity pr. pc på iPhone | ✅ |
| 4.0.0 | En levende knude på oversigten og et nyt appikon | ✅ |
| 4.0.1 | Køb manglende kort: gør påbegyndte sæt færdige, og se, hvad det giver til dit Steam-niveau | ✅ |
| 4.0.2 | Mobilappen fortæller om nye versioner | ✅ |
| 4.0.3 | Intet går længere tabt, når du drejer telefonen | ✅ |
| 4.0.4 | 404: nyhederne blev ikke fundet | ✅ |
| 4.0.5 | Programmet fryser ikke længere | ✅ |
| 4.0.6 | Demoer bliver udenfor og har deres eget flueben | ✅ |
| 4.0.7 | Steam Ladder: en kontakt til støtter, og hele ranglisten | ✅ |
| 4.0.8 | Nyt sprog: kroatisk | ✅ |
| 4.0.9 | Nyt sprog: slovakisk | ✅ |
| 4.1.0 | Nyt sprog: litauisk | ✅ |
| 4.1.1 | Nyt sprog: slovensk | ✅ |
| 4.1.2 | Nyt sprog: lettisk | ✅ |
| 4.1.3 | Nyt sprog: estisk | ✅ |
| 4.1.4 | Nyt sprog: irsk | ✅ |
