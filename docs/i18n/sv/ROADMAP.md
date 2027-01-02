# Färdplan

> 🌍 [English](../../ROADMAP.md) · [Deutsch](../de/ROADMAP.md) · [Français](../fr/ROADMAP.md) · [Español](../es/ROADMAP.md) · [Italiano](../it/ROADMAP.md) · [Português (BR)](../pt-BR/ROADMAP.md) · [Nederlands](../nl/ROADMAP.md) · [Polski](../pl/ROADMAP.md) · [Русский](../ru/ROADMAP.md) · [Українська](../uk/ROADMAP.md) · [Türkçe](../tr/ROADMAP.md) · [日本語](../ja/ROADMAP.md) · [简体中文](../zh-CN/ROADMAP.md) · [繁體中文](../zh-TW/ROADMAP.md) · [한국어](../ko/ROADMAP.md) · [العربية](../ar/ROADMAP.md) · [हिन्दी](../hi/ROADMAP.md) · [Bahasa Indonesia](../id/ROADMAP.md) · [Tiếng Việt](../vi/ROADMAP.md) · [ไทย](../th/ROADMAP.md) · [বাংলা](../bn/ROADMAP.md) · [اردو](../ur/ROADMAP.md) · [Español (Latinoamérica)](../es-419/ROADMAP.md) · [Português (Portugal)](../pt-PT/ROADMAP.md) · [Bahasa Melayu](../ms/ROADMAP.md) · [Čeština](../cs/ROADMAP.md) · [Magyar](../hu/ROADMAP.md) · [Română](../ro/ROADMAP.md) · **Svenska** · [Ελληνικά](../el/ROADMAP.md) · [Български](../bg/ROADMAP.md) · [Dansk](../da/ROADMAP.md) · [Suomi](../fi/ROADMAP.md) · [Norsk bokmål](../nb/ROADMAP.md) · [Hrvatski](../hr/ROADMAP.md) · [Slovenčina](../sk/ROADMAP.md) · [Lietuvių](../lt/ROADMAP.md) · [Slovenščina](../sl/ROADMAP.md) · [Latviešu](../lv/ROADMAP.md) · [Eesti](../et/ROADMAP.md) · [Gaeilge](../ga/ROADMAP.md)

[← Tillbaka till startsidan](README.md)

Varje version med det den förde med sig. Detaljerna står i [ändringsloggen](CHANGELOG.md).

| Version | Innehåll | Status |
|---|---|---|
| 0.0.1 | Första commit: arkivet med sin README | ✅ |
| 0.0.2 | Projektstomme, licens, dokumentation, översättningar | ✅ |
| 0.0.3 | Rättat: releaseflödet för SHA-256-arkivet | ✅ |
| 0.0.4 | Bakgrundsprocess (`steam_api64.dll` via `ctypes`, flera SDK-versioner, prestationer som tillval) | ✅ |
| 0.0.5 | Tkinter-gränssnitt, inläsning av biblioteket, filter, kö, förloppsfil, `start.bat` | ✅ |
| 0.0.6 | Modernt mörkt gränssnitt med liveöversikt: spel som körs, tid kvar, förloppsindikatorer | ✅ |
| 0.0.7 | Målspeltid: varje spel körs bara tills strax över målet, kortast först | ✅ |
| 0.0.8 | Läget ”Bara prestationer”: lås upp prestationer utan att idla speltid | ✅ |
| 0.0.9 | Hela biblioteket: gratislicenser, installerade appar/verktyg, egna AppID, filter, förlopp för hela biblioteket | ✅ |
| 0.1.0 | Komplett lokalt Steam-bibliotek (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), automatisk `steam_api64.dll`, `.exe` som portabel version och installationsprogram | ✅ |
| 0.1.1 | Rättat: röktestet av Windows-versionen i GitHub Actions | ✅ |
| 0.1.2 | Rättat: prestationer med DLL:er från Steam SDK 1.35–1.49 (via ISteamClient) | ✅ |
| 0.1.3 | Takt för prestationer (högst antal per spel + fördröjning i sekunder) och valbar delad datamapp (`Documents\Steam Idle Automation`) | ✅ |
| 0.1.4 | Komplett översikt över prestationer (`upplåsta / totalt`, förloppsindikatorer, öppna och färdiga spel, liveuppdateringar) | ✅ |
| 0.1.5 | Startknapp som känner till det aktuella läget, förhandsvisning av prestationstakten | ✅ |
| 0.1.6 | Eget antal samtidiga för prestationer (`Spel samtidigt`, standard 1), oberoende av idlandet av speltid | ✅ |
| 0.1.7 | API-nyckel som tillval (omedelbart lokalt läge via Steam-klienten + jämförelse av för- och nackdelar, hybridläget med API finns kvar) | ✅ |
| 0.1.8 | Automatisk städning av Steam-rester (tom shadercache och övergivna registerposter för avinstallerade spel), tips i gränssnittet och omstart av Steam med ett klick | ✅ |
| 0.1.9 | **🎁 Free Packages och automatisk kedja:** Detaljerad sökning efter gratispaket med filter (ALLA / Inga demon / Prestationer / SteamDB-import) → Inlösning (50/h i bakgrunden) → Läs in igen → Prestationer → Speltid | ✅ |
| 0.2.0 | **🎁 Liveöversikt för Free Packages och flest prestationer först:** Livetabell med 6 kolumner i färg, rangordningen `🏆 Flest prestationer först`, rättad session med CookieJar, `✔ Testa sessionen` och pålitlig upptäckt av väntetiden vid 50/h | ✅ |
| 0.2.1 | **🎁 Free Packages under Översikt, städade inställningar och automatisk kontroll av väntetiden:** Kompakt Free Packages-vy i Översikt (`⏱` / `🏆` / `🎁`), inställningar för session och kedja flyttade till Inställningar, inställbart automatiskt test av väntetiden var 60:e s och omstart från början utan förlust | ✅ |
| 0.2.2 | **Gemensam pool med 32 platser, oberoende start/stopp, `0 = av` / ändlöst läge och liveström av ALLA gratispaket + cache:** Oberoende körningar för Speltid / Prestationer / Free Packages med varning vid `32/32`, den gamla kryssrutan för prestationer under Extra borttagen, direktströmning i realtid och diskcachen `free_cache.json` för ALLA gratispaket utan paketgränsen `x/50` | ✅ |
| 0.2.3 | **Lärande tid kvar i alla 3 lägena (`eta_stats.json`):** Tid till färdigt samt datum och klockslag i Speltid, Prestationer och Free Packages (med inlärning av rytmen över flera dagar, skyddad mot toppar, som blir exaktare med tiden) + tid kvar för sökningen live | ✅ |
| 0.2.4 | **Virtualiserade tabeller för hela katalogen (`VirtualTable`, 60 FPS för fler än 66 000 rader):** Visningsgränsen på 450 rader borttagen, så att varje inläst gratispaket går att rulla fram till med rangkolumnen `#` och en liveindikator för området (`Rader 1–18 av 66 122`), plus virtualiserade tabeller för Speltid/Prestationer och cachade uppslag i `packageinfo.vdf` | ✅ |
| 0.2.5 | **Automatisk uppdatering (vid start och live) + standby / bevakningsläge:** Uppdaterar alltid biblioteket vid start, regelbundet under körningen (inställbart, standard 3 min) och automatiskt när Free Packages löser in nya spel – färdiga körningar av Speltid/Prestationer stannar i **⏸ Standby** och väntar på nya spel tills de stoppas för hand | ✅ |
| 0.2.6 | **Tålig sökning av 100 % av Free Packages:** Tålmodig automatisk fortsättning efter `HTTP 429` med nedräkning live och anpassad takt, automatiska nya försök vid `5xx` / timeouter / `IncompleteRead` och tomma sidor mitt i katalogen, så att sökningar på 10 000–66 000+ poster går hela vägen till 100 % utan att sluta i förtid | ✅ |
| 0.2.7 | **Radmarkering + Steam-länkar med dubbelklick, UTF-8-rättning i arbetsprocessen och deterministisk 100 %-sökning:** Klicka på en rad för att markera den över alla kolumner och dubbelklicka (`Enter`) för att öppna dess Steam-butikssida; rättad `cp1252`-krasch i arbetsprocessen vid prestationsnamn med Unicode; deterministisk katalogsökning med `Released_DESC` (inga ~30 % dubbletter från Relevance) + en varning om sessionen som går ut över natten, utan att blockera | ✅ |
| 0.2.8 | **Inbyggd Steam-inloggning i miniwebbläsaren och automatisk förnyelse av sessionen var 24:e timme (`steam_login.py`):** Det ramlösa popupfönstret `🌐 Steam-inloggning` (Edge/Chrome/Brave) fångar och kontrollerar `sessionid` + `steamLoginSecure` automatiskt med ett klick, utan utvecklarverktygen på F12, plus tyst förnyelse av kakorna i bakgrunden var 24:e timme när ”Kom ihåg mig” är på | ✅ |
| 0.2.9 | **Rättad omstart av Edge i Windows 11 för miniwebbläsaren:** Rättar det för tidiga avbrottet som orsakades av omstarten i Edges kompatibilitetslager (`--edge-skip-compat-layer-relaunch`), följer via CDP om webbläsaren lever, stänger snyggt via `Browser.close` utan en enda övergiven process och leder till Steam-butikens startsida i stället för `/account/licenses/` | ✅ |
| 0.3.0 | **Inställbar löpande felsökningslogg (`debug_log.py`):** 3 valbara nivåer för loggfilen (**Av** / **Bara viktigt** / **Allt**, fullständig spårning inkl. `worker --debug` och krokar för HTTP/CDP/pool/krascher) som fyller på en enda löpande `steam_idle.log` med tomrader vid omstarter, automatisk maskning av hemligheter och ett snabbt verktygsfält i fliken **📜 Logg** | ✅ |
| 0.3.1 | **Automatiskt överhopp efter 3 försök, säkert under väntetid, och klickbar dialog med detaljer om överhoppade:** Hoppar automatiskt över enskilda gratispaket som inte går att lösa in / är regionlåsta efter 3 bekräftade avslag utan väntetid (med växlande kontroller under väntetiden så att inget fastnar), sparar de exakta skälen i `claimed_free.json` och gör **`X överhoppade ↗`** under **Tillagda** klickbart med kategorifilter, sökning, länk till Steam-butiken och **↻ Försök igen** | ✅ |
| 0.3.2 | **Alltid synliga, större rullningslister med hög kontrast:** Ser till att handtaget är minst 10 % högt (`virtual_table.py`), så att listor med 25 000–100 000+ rader aldrig krymper det till 1 px, gör alla rullningslister till permanenta, ~19 px breda stålblå i Steam-stil med greppränder, placerar dem först så att de aldrig klipps av, och ersätter loggflikens inbyggda självdöljande rullningslist | ✅ |
| 0.3.3 | **Högerklicksmeny för att hoppa över gratispaket för hand:** Högerklicka på en paketrad för att hoppa över (eller ångra det), öppna dess Steam-sida eller kopiera dess AppID/SubID — gäller direkt även under en pågående väntetid och visas under **👤 Överhoppat för hand** i den klickbara dialogen **`X överhoppade ↗`** | ✅ |
| 0.3.4 | **Slumpmässig kontroll mot hela katalogen vid 3+ blockerade i rad:** Innan väntetid utropas efter 3 `HTTP 500` i följd testas upp till 2 nya slumpvisa paket från hela katalogen — löser snyggt upp låsningar även med 10+ regionlåsta spel i följd högst upp (och slumpar också kontrollerna under väntetiden) | ✅ |
| 0.3.5 | **Städning efter misslyckade slumpkontroller och tydligare tabellfärger:** Misslyckade slumpvisa kontroller, även under väntetiden, återgår direkt till `"waiting"` på sin ursprungliga plats (inga gröna rader som fastnar) med uppdateringar av gränssnittet utan kapplöpning; varm bärnsten för pågående förfrågningar, grönt enbart för tillagda paket | ✅ |
| 0.3.6 | **Inställbar ordning för upplåsning och visning av prestationer (7 lägen + omblandning live):** Valbar ordning i listrutan i **🏆 Prestationer** och Inställningar (`Förlopp`, `Flest prestationer först`, `Färst först`, `Flest öppna först`, `Namn A→Z`, `Namn Z→A`, `Slumpvis + blanda om`) med omsortering av kön live | ✅ |
| 0.3.7 | **Prestationstabellen och kön 1:1 i takt och åter i kö med högerklick:** Redan kontrollerade titlar med serverskyddade prestationer visas snyggt under `✔ kontrollerad (skyddad)` nedanför de verkligt öppna spelen (inget hoppande vid start/stopp), med högerklick **↻ Kontrollera prestationer igen** | ✅ |
| 0.3.8 | **Stabil version för alla plattformar (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 och ARM64):** Fullständigt Steamworks för macOS/Linux (`libsteam_api.dylib` Universal2/ARM64 och `libsteam_api.so` ELF64), Steam-mappar (inkl. Flatpak/Snap), finslipat gränssnitt för macOS/Linux, paketering som `.dmg` / `.tar.gz` / `.deb` och CI/release-kedja för 4 system | ✅ |
| 0.3.9 | **Mörk titelrad i Windows utan fokus, rena listrutor och start/inlösning av enstaka poster med högerklick:** Inbyggd mörk DWM-titelrad i Windows 10/11 som förblir mörk utan fokus, ingen blå textmarkering som hänger kvar i listrutor, och start och inlösning av ett enda spel/paket med högerklick i alla 3 lägena (**⏱ Speltid**, **🏆 Prestationer**, **🎁 Free Packages**) | ✅ |
| 0.4.0 | Free Packages skickar nya spel live till Speltid och Prestationer | ✅ |
| 0.4.1 | Rättat: att stänga ett maximerat fönster klickar inte längre igenom till fönstret bakom | ✅ |
| 0.4.2 | Ny utgåva: inbyggd datorapp i Flutter/Dart | ✅ |
| 0.4.3 | Flutter-utgåvan: alla funktioner från Python-appen, plus regressionstester | ✅ |
| 0.4.4 | Flutter-utgåvan: alla inställningar, omslagscache, komplett felsökningslogg och ett installationsprogram för Windows | ✅ |
| 0.4.5 | Free Packages: statistik live, sökinställningar på plats, 8 sorteringar | ✅ |
| 0.4.6 | Listan i Free Packages rättad: prestationer, sortering, pausskäl, namn, AppID och markering | ✅ |
| 0.4.7 | Flutter: inställningar som bara sparades fungerar nu på riktigt, säkerhetsfrågor, ”Visa lista” och ”Testa sessionen” | ✅ |
| 0.4.8 | Flutter: högerklicksmenyer, fullständig lista över överhoppade, förklaringar, egen datamapp, sökordning i butiken | ✅ |
| 0.4.9 | Flutter-appen på engelska och tyska med språkväxling | ✅ |
| 0.5.0 | Python-appen: listordning i Free Packages, statusflikar och klickbara brickor | ✅ |
| 0.5.1 | Spel som Steam nekar hoppas över under körningen av Prestationer | ✅ |
| 0.5.2 | Separata installationsprogram för Python och Flutter, rätt versionsangivelser | ✅ |
| 0.5.3 | Python/Tkinter och Flutter/Dart blir två separata program | ✅ |
| 0.5.4 | Hela biblioteket hittas igen (Steams nya delade appinfo-cache) | ✅ |
| 0.5.5 | Ordning för speltid (minst tid kvar först) och ett pålitligt stopp vid målet | ✅ |
| 0.5.6 | En enda lista i startordning, flikar för Prestationer, Flutter Portable som en enda EXE | ✅ |
| 0.5.7 | 📱 Telefonfjärrkontroll för båda programmen | ✅ |
| 0.5.8 | Kombinerat Setup för båda programmen; varje Setup är också uppdaterare | ✅ |
| 0.5.9 | En sökruta i varje tabellkolumn | ✅ |
| 0.6.0 | Steams verkliga gräns för gratislicenser, rättad HTTP 403, alla 84 resultatkoder | ✅ |
| 0.6.1 | Portabla versioner för Linux (AppImage) och macOS (ZIP) | ✅ |
| 0.6.2 | Ägda spel från Steam-kontot, kontroll före inlösning, filter för ignorerade/önskelista | ✅ |
| 0.6.3 | Skyddade prestationer hoppas över, skydd för återbetalning | ✅ |
| 0.6.4 | Steams inloggningskakor förvaras i Windows Autentiseringshanteraren | ✅ |
| 0.6.5 | 📱 Telefonapp för Android och iPhone | ✅ |
| 0.6.6 | Free Packages: bara utdelningar, demon verkligen avstängda | ✅ |
| 0.6.7 | Prestationsvy för varje spel: lås upp eller lås enskilda prestationer | ✅ |
| 0.6.8 | Naturlig upplåsning av prestationer: vanligast först, slumpvisa pauser | ✅ |
| 0.6.9 | Väktarläge: löser automatiskt in tidsbegränsade utdelningar | ✅ |
| 0.7.0 | Städa gratislicenser | ✅ |
| 0.7.1 | Samla in samlarkort | ✅ |
| 0.7.2 | Idlandet pausar medan du spelar själv | ✅ |
| 0.7.3 | Använder Steams egen steamclient64.dll | ✅ |
| 0.7.4 | Lös in många Steam-nycklar på en gång | ✅ |
| 0.7.5 | Önskelista och realarm | ✅ |
| 0.7.6 | Diskutrymme och installationer | ✅ |
| 0.7.7 | Krypterad telefonfjärrkontroll (TLS med fästa certifikat) | ✅ |
| 0.7.8 | Sparfilshanterare | ✅ |
| 0.7.9 | Spel som körs visar inte längre den pågående körningen dubbelt | ✅ |
| 0.8.0 | Städning av biblioteket som tillval, smartare rensning av gratislicenser | ✅ |
| 0.8.1 | Smartare uppskattning av tiden kvar i flera steg som lär sig din rytm | ✅ |
| 0.8.2 | Certifikat från beprövade bibliotek (ingen egen kryptering) | ✅ |
| 0.8.3 | Idlingsmålet ”pris per timme” | ✅ |
| 0.8.4 | Kontrollerade uppdateringar, säkrare telefonfjärrkontroll, kodgenomsökningen genomgången | ✅ |
| 0.8.5 | Statistiköversikt med kontots värde | ✅ |
| 0.8.6 | Gemenskapsstandarder, mallar och en wiki på 17 språk | ✅ |
| 0.8.7 | Komplett wiki: 12 sidor på 17 språk | ✅ |
| 0.8.8 | Wikin tillbakadragen tills vidare | ✅ |
| 0.8.9 | Free Packages fortsätter efter ett internetavbrott | ✅ |
| 0.9.0 | Komplett wiki: 12 sidor på 17 språk | ✅ |
| 0.9.1 | Autostart med datorn, fortsättning efter omstart, larm när telefonen är offline | ✅ |
| 0.9.2 | DLC och moddar utan sitt grundspel känns igen | ✅ |
| 0.9.3 | Gratis grundspel först, köpta spel hoppas över, ”Försök överhoppade igen” rättat | ✅ |
| 0.9.4 | Försök igen med skyddade prestationer, dialog för att läsa in Free Packages igen | ✅ |
| 0.9.5 | Cachen för Free Packages sparas läsbart (en post per rad) | ✅ |
| 0.9.6 | Försök igen med skyddade prestationer från en meny i den egna fliken | ✅ |
| 0.9.7 | Ärliga räknare under sökningen, dialoger öppnas ovanpå appfönstret | ✅ |
| 0.9.8 | Ett tydligt skäl för varje butikssida utan gratislicens | ✅ |
| 0.9.9 | Setup stänger först programmet som körs, behåller skrivbordsgenvägen, utseendet Design Alpha | ✅ |
| 1.0.0 | Early Access känns igen, Steam avgör aktiveringsgränsen | ✅ |
| 1.0.1 | Setup i Design Alpha visar en livelista över kopierade filer | ✅ |
| 1.0.2 | Kraschsäker lagring i båda apparna, spärr före release | ✅ |
| 1.0.3 | Paket löses in i den ordning listan visar | ✅ |
| 1.0.4 | Varje release bygger exakt den commit som startade den | ✅ |
| 1.0.5 | Inget falskt ”sessionen har gått ut” vid Steams gräns | ✅ |
| 1.0.6 | Inställningssidan i upp till tre kolumner på breda skärmar | ✅ |
| 1.0.7 | Total tid kvar för alla tre lägena | ✅ |
| 1.0.8 | Kombinerat mål, ändra målet live under en körning | ✅ |
| 1.0.9 | Antal prestationer som i Steam-profilen (går att växla) | ✅ |
| 1.1.0 | 🤖 AI-assistenter (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … kan läsa och (som tillval) styra programmet | ✅ |
| 1.1.1 | ”Anslut Claude Desktop” hittar den nya datamappen för Claude | ✅ |
| 1.1.2 | Fortsätter köra bredvid klockan (ikon i meddelandefältet med översikt), minns fönstret | ✅ |
| 1.1.3 | Steam-profilkontrollen förklaras i inställningarna och kan börja om; profiltalet rättat | ✅ |
| 1.1.4 | Komplett färdplan igen, varje release blir en GitHub-distribution | ✅ |
| 1.1.5 | Windows-.exe med egen startladdare och filuppgifter (utgivare Rheinwolf), färre falsklarm från Defender | ✅ |
| 1.1.6 | Varje release får också sitt paket; gamla releaser registrerade som distributioner | ✅ |
| 1.1.7 | Varje JSON-fil läsbar och sorterad A–Z / 0–∞, nya poster hamnar på rätt plats | ✅ |
| 1.1.8 | Inbyggda hämtningar för Windows ARM64 för båda programmen (Steam-processen förblir x64) | ✅ |
| 1.1.9 | Cacha hela Steam-katalogen (uppdatera / bygg om) och en egen cachemapp | ✅ |
| 1.2.0 | Katalogen registrerar varje app (demon, DLC, moddar …) med butiksuppgifter och ett statistikfönster | ✅ |
| 1.2.1 | En gemensam ändringslogg: gemensamma ändringar skrivs en gång | ✅ |
| 1.2.2 | Telefonkoppling krypterad med Windows, engångskoder, datorn hittas igen, eget TOTP-lösenord, appens startskärm | ✅ |
| 1.2.3 | Flutter-rättning: krypteringen av gamla inställningar blockerar inte längre config.json | ✅ |
| 1.2.4 | Ett animerat Windows-Setup för båda programmen (x64/ARM64), enskilda filer i en ZIP | ✅ |
| 1.2.5 | Uppdatering på några sekunder utan installationsprogram: hämtning i bakgrunden, ett klick, spelen som körs fortsätter | ✅ |
| 1.2.6 | Flutter-programmet på Linux och macOS, ett Setup var för Linux (.run) och macOS (.dmg) | ✅ |
| 1.2.7 | Steam-inloggningen överlever uppdateringar, knappen fastnar inte längre när inloggningsfönstret stängs | ✅ |
| 1.2.8 | Steam-profilkontrollen täcker hela katalogen igen (antalen först, 429 saktar ned) | ✅ |
| 1.2.9 | Steams egen steamclient64.dll är standard överallt (spelets DLL = felsökningsval) | ✅ |
| 1.3.0 | Varje distribution nämner sin version, inga luckor längre | ✅ |
| 1.3.1 | Alla cacheminnen i en enda SQLite-fil (steam_cache.db), cachehantering i inställningarna | ✅ |
| 1.3.2 | Komplett Windows-version av 1.3.1 (Flutter-testerna även i Windows) | ✅ |
| 1.3.3 | Alltid nyaste SQLite i båda programmen, versionen visas i cachehanteringen | ✅ |
| 1.3.4 | Cachehanteringen live och korrekt, Free Packages-cachen med alla sorter | ✅ |
| 1.3.5 | Förhandsversion av Windows-Setup för varje pull request (prova före release) | ✅ |
| 1.3.6 | AES-256-kryptering av alla hemligheter på varje system + flyttpaket (Argon2id) | ✅ |
| 1.3.7 | Redigerare för statistik och prestationer (ändra värden som SAM/SGI, säkerhetskopior, 20 alternativ) | ✅ |
| 1.3.8 | Idlingsscheman: när varje funktion får köras (regler, per funktion, datumintervall) | ✅ |
| 1.3.9 | Sparplatser utanför Steam Cloud från Ludusavi-databasen | ✅ |
| 1.4.0 | Python-gränssnittet på 17 språk, följer systemets språk | ✅ |
| 1.4.1 | Sparfilsredigerare (JSON/INI/XML/plist/SQLite/register/hex, säkerhetskopia före varje ändring, 22 alternativ) | ✅ |
| 1.4.2 | Inbyggd iPhone-app med Liquid Glass (iOS 26), nya appikoner, 26 designalternativ | ✅ |
| 1.4.3 | Flutter-gränssnittet på 17 språk, följer systemets språk | ✅ |
| 1.4.4 | Rättat: Python-fönstret frös vid ”Sök efter uppdateringar” | ✅ |
| 1.4.5 | Rättat: Free Packages listar inte längre outgivna spel (”Kommer snart”) | ✅ |
| 1.4.6 | Cache och Steam-katalog på ett ställe, profilkontrollen börjar inte längre om vid biblioteket | ✅ |
| 1.4.7 | Egen flik för sparfiler: sök i hela biblioteket, redigera, säkerhetskopiera eller öppna sparfiler med ett klick; högerklick → Redigera sparfil | ✅ |
| 1.4.8 | Rättat: mushjulet rullade även fönstret bakom en dialog | ✅ |
| 1.4.9 | Flik för butikssökning: hela Steam-katalogen, filter, snabbval, dölj ägda spel | ✅ |
| 1.5.0 | Uppdateringsfönstret visar gemensamma ändringar; uppdatering med ett klick för installationer för alla användare | ✅ |
| 1.5.1 | Free Packages: finfilter efter betyg, taggar och språk, speltester, paus medan du spelar | ✅ |
| 1.5.2 | Idlandet pausar medan du spelar på en annan enhet (t.ex. Steam Deck) | ✅ |
| 1.5.3 | Samlingar fyller sig själva enligt regler (demon, 100 %, genre, taggar, betyg …), med förhandsvisning och säkerhetskopia | ✅ |
| 1.5.4 | Upplåsningstakt som en genomspelning: ordning och pauser från de globala andelarna eller en väns offentliga profil | ✅ |
| 1.5.5 | Kommandorad och serverläge utan fönster, plus en Docker-avbildning med Steam | ✅ |
| 1.5.6 | AI-assistenter även i Flutter-programmet; riktigt Claude-insticksprogram i varje release; anslutningsfönster med lampor | ✅ |
| 1.5.7 | Sparfiler i klartext, fuskmeny för 20 spel, moddar från deras egna GitHub-arkiv (bara offlinespel) | ✅ |
| 1.5.8 | Nytt Python-fönster (Qt) med utseenden, löpande ljus och mjuk rullning; det klassiska fönstret finns kvar | ✅ |
| 1.5.9 | Växla mellan dina egna Steam-konton utan lösenord; varje konto med egna listor och inställningar | ✅ |
| 1.6.0 | Ett animerat Setup för Linux: båda programmen, x86_64 och ARM64 i en enda fil | ✅ |
| 1.6.1 | Samlarkort, förråd och gemenskapsmarknad i ett fönster: priser, ädelstensvärden, saknade kort, försäljning först efter ditt ja | ✅ |
| 1.6.2 | Hjälp vid Steam-evenemang: vad rean ger gratis, vad som fortfarande är öppet, datum och påminnelser; Discovery-kön på begäran | ✅ |
| 1.6.3 | Hantera skärmbilder (säkerhetskopiera, återställa, exportera, lägga till) och Workshop-filer, inklusive rester från avinstallerade spel | ✅ |
| 1.6.4 | Idlingsmålet ”så länge som folk behöver för att bli klara med spelet” (IGDB eller egna tider) med en kolumn i biblioteket | ✅ |
| 1.6.5 | Snabbaste 100 % i ditt bibliotek, guidesökning för varje prestation, diagram över dina upplåsningar över tid | ✅ |
| 1.6.6 | Använd lediga prestationsplatser för speltid | ✅ |
| 1.6.7 | Flutter-programmet: går att använda direkt efter en uppdatering, spel som körs förblir synliga, fönstret öppnas på rätt skärm | ✅ |
| 1.6.8 | Saknade spelbilder fylls i från Steam och SteamGridDB, bilder i Python-programmets bibliotekslista | ✅ |
| 1.6.9 | Steam-familj: lånade spel med sin ägare och försiktiga regler för att idla dem | ✅ |
| 1.7.0 | Alla nya funktioner testade tillsammans: delade platser, små fönster och kvarvarande tyska texter rättade | ✅ |
| 1.7.1 | Uppdateringsfönster med hela ändringsloggen på ditt språk; ofärdiga releaser hoppas över | ✅ |
| 1.7.2 | Nytt fönster: mjuk rullning, filter utan väntan, bilder läses in i förväg; spelen fortsätter när du byter fönster | ✅ |
| 1.7.3 | Setup uppdaterar medan spel körs | ✅ |
| 1.7.4 | Bilder för hela Steam-butiken i förväg om du vill: storleken mäts först, pausa och fortsätt | ✅ |
| 1.7.5 | Spel utan licens räknas som kontrollerade i stället för att vara öppna för alltid | ✅ |
| 1.7.6 | Radnummer längst till vänster i varje spellista, bara som riktmärke vid rullning | ✅ |
| 1.7.7 | Automatiska uppdateringar: av, bara hämta eller installera av sig själva, med egna söktider och utan någon Windows-fråga | ✅ |
| 1.7.8 | Butiksbilder läses in igen sedan Steam flyttat sin bildserver, och fel nämner det verkliga skälet | ✅ |
| 1.7.9 | Det nya fönstret är ordnat och kompakt: egna menyposter, centrerade inställningar, zoom för listorna och fönstret | ✅ |
| 1.8.0 | Automatiska uppdateringar väntar inte längre på Free Packages, som efteråt fortsätter där det var | ✅ |
| 1.8.1 | Free Packages fortsätter efter en uppdatering även när Steam-inloggningen inte är sparad | ✅ |
| 1.8.2 | Speltiden räknas en gång: rätt timmar efter en uppdatering, ett stopp eller en paus | ✅ |
| 1.8.3 | Alla mappar i en översikt: flytta var och en till en egen plats, säkert kopierad och jämförd | ✅ |
| 1.8.4 | Nya gratispaket kommer live från Steams ändringslista och hamnar först i kön | ✅ |
| 1.8.5 | Uppdateringar kan meddelas med push i stället för att sökas; den fasta söktiden är borta | ✅ |
| 1.8.6 | Efter en uppdatering kommer fönstret tillbaka maximerat och på sin skärm, även om det var minimerat | ✅ |
| 1.8.7 | Ikonen bredvid klockan finns där så länge programmet körs | ✅ |
| 1.8.8 | Pushmeddelanden till telefonen även när telefonappen är stängd, plus ett larm när datorn tystnar | ✅ |
| 1.8.9 | Kortmarknad: högsta köporder, nya priser för egna annonser, tillverka och öppna boosterpaket, gemenskapsinloggningen lagad | ✅ |
| 1.9.0 | Genomspelningstid, Steam Deck och ProtonDB i butikssökningen och samlingsreglerna, mallarna ”Bemästrat” och ”Övergivna” | ✅ |
| 1.9.1 | Märkena visar vilka saknade kort boten hos SteamCardExchange har i lager, med länk (inga byteserbjudanden skickas) | ✅ |
| 1.9.2 | Steam Deck: ett Decky-insticksprogram visar idlingsläget i Game Mode och startar eller stoppar datorn | ✅ |
| 1.9.3 | Förråd som huvudsida: filtrera, skydda och sälj allt du aldrig använder | ✅ |
| 1.9.4 | Snubbeltråd: appen märker själv när Steam inte lägger till någon speltid eller visar andra timmar | ✅ |
| 1.9.5 | Rankningsjägare på statistiksidan: total speltid, nedräkning live till nästa mål, egen ranktitel | ✅ |
| 1.9.6 | En rapport varje morgon i telefonen: timmar, nya gratisspel, prestationer och fel sedan i går | ✅ |
| 1.9.7 | En knapp stoppar allt, en andra stänger också programmet på riktigt | ✅ |
| 1.9.8 | Årsöversikt: datorns personalakt med timmar, skift och arbetsintyg, bara av registrerade uppgifter | ✅ |
| 1.9.9 | Meddelande när du själv startar ett 33:e spel; ett idlande spel kan lämna plats | ✅ |
| 2.0.0 | Steam-inloggningen förnyar sig i tid; går den ändå ut väntar bara Free Packages | ✅ |
| 2.0.1 | Rankningsjägaren även i det klassiska fönstret, en och samma totala speltid överallt, Steam-gränsen förklarad på ditt språk | ✅ |
| 2.0.2 | Mycket mindre minne: Steam-katalogen ligger bara en gång i minnet, eller bara dess aktiva del om du vill | ✅ |
| 2.0.3 | Logga in på Steam från telefonen: ett tryck öppnar Steam-appen, Free Packages fortsätter | ✅ |
| 2.0.4 | Snabbare start av Python-programmet: fönster, översikt och spel som körs först, resten i tur och ordning | ✅ |
| 2.0.5 | iPhone-appen: varje kort och varje spel öppnar en sida, iOS 27-design, liveaktivitet, widgetar, Siri; samma sidor i Android | ✅ |
| 2.0.6 | iPhone-appen heter nu *Idle Remote*, demo utan dator, förberedd för TestFlight och AltStore PAL | ✅ |
| 2.0.7 | Mjukt nytt fönster i Python-programmet: utseenden, sidor och listor reagerar direkt, spel som körs är gröna | ✅ |
| 2.0.8 | Spellistor med upp till 32 favoritspel som körs tills du stoppar dem, och ett läge bara för köpta spel | ✅ |
| 2.0.9 | Datorbelysning (RGB): tangentbord, mus och fläktar visar fönstrets löpande ljus | ✅ |
| 2.1.0 | Speltidslistan med flikarna Alla, Öppna, Klara och Överhoppade, alltid live | ✅ |
| 2.1.1 | Butikssökning efter billiga spelpaket med priset per nytt spel, och markerade spel läggs tillsammans i Steams kundvagn | ✅ |
| 2.1.2 | Steam Ladder i rankningsjägaren: din plats i världen, regionen och landet, och vem du går om härnäst | ✅ |
| 2.1.3 | Flytt av mappar: indikatorn rör sig hela tiden; popupfönster öppnas där programmet är; hela ändringsloggen sparas offline | ✅ |
| 2.1.4 | Ett bildlager för alla fönster; spellista, önskelista, förråd och priser finns där direkt efter starten; alla cacheminnen i en tabell | ✅ |
| 2.1.5 | Anslut en gammal datamapp efter ett nytt Windows: känns igen och slås ihop, inget skrivs över | ✅ |
| 2.1.6 | Telefonfjärrkontroll på språng utan VPN: via en brevlåda i ditt eget kostnadsfria Cloudflare-konto; Tailscale finns kvar som alternativ med hjälp steg för steg | ✅ |
| 2.1.7 | Idlande spel lämnar plats av sig själva när du startar ett spel, så det stannar vid 32; inga 33 spel efter en uppdatering | ✅ |
| 2.1.8 | Prestationer räknas en gång under en körning; speltid och statusrad följer den öppna vyn; det klassiska fönstret ritas om utan fördröjning | ✅ |
| 2.1.9 | Paketkatalog: varje paket på Steam i cachedatabasen, hållet färskt av Steams ändringslista | ✅ |
| 2.2.0 | Ändringsloggens fönster: ofärdiga versioner är märkta, och varje äldre version går att hämta tillbaka | ✅ |
| 2.2.1 | Tabell i fliken Prestationer: bibliotek, gratispaket och varje spel på Steam, vart och ett med vad Steam-profilen räknar | ✅ |
| 2.2.2 | Telefonfjärrkontroll: adresslistan säger hur Cloudflare passar in och om det är inställt | ✅ |
| 2.2.3 | Telefonfjärrkontroll: ett kort för hemma och på språng, en fast adress, och vilken väg som används | ✅ |
| 2.2.4 | Telefonappen: öppnas direkt med huvuddatorn, översikten går att stänga av, anslutningens väg visas | ✅ |
| 2.2.5 | Ny README: märken, appikon och bilder | ✅ |
| 2.2.6 | Telefonappen: pingknapp med millisekunderna till datorn och tillbaka, ändringsloggen genom att trycka på appversionen | ✅ |
| 2.2.7 | Delade platser: spelet längst från sitt mål pausar, ett nästan klart väntar inte längre efter en omstart | ✅ |
| 2.2.8 | Ett fönster för datorprogrammet, Qt-fönstret; det klassiska fönstret och Flutter-programmet för datorn får en avskedsversion | ✅ |
| 2.2.9 | Ett program för datorn, del 1: Flutter-programmet byggs inte längre | ✅ |
| 2.3.0 | Ett program för datorn, del 2: Källkoden borttagen | ✅ |
| 2.3.1 | Ett program för datorn, del 3: Resten är borttaget | ✅ |
| 2.3.2 | Ett program för datorn: Flutter-programmet följer inte längre med, telefonapparna stannar | ✅ |
| 2.3.3 | Pinghistorik: varje mätning sparas på datorn, i båda riktningarna, och visas i telefonappen | ✅ |
| 2.3.4 | Nya bilder i README: Ett program för datorn | ✅ |
| 2.3.5 | Uppdateringar väl synliga: knappar i titelraden, en Windows-avisering med nedräkning och ett kort medan fönstret är borta | ✅ |
| 2.3.6 | Fel från vardagen: filer som används, spel som Steam nekar, och inloggningen till marknaden | ✅ |
| 2.3.7 | Aviseringar direkt från telefonappen, utan ntfy: genast i Android, förberett för iPhone | ✅ |
| 2.3.8 | Förrådet sparas för gott: innehåll, priser, prishistorik och hela Steam-marknaden om du vill | ✅ |
| 2.3.9 | Fönstret fryser inte längre när du öppnar ändringsloggen | ✅ |
| 2.4.0 | Historik för varje föremål i förrådet: hur många du hade, vad det kostade och när | ✅ |
| 2.4.1 | Bara två namn finns kvar: datorapp och telefonapp | ✅ |
| 2.4.2 | Fönstret fryser inte längre medan förrådet läses in; Steam-marknaden säger vad den väntar på | ✅ |
| 2.4.3 | Alla cacheinställningar i hela appen står sorterade på ett ställe i inställningarna | ✅ |
| 2.4.4 | Prishistorik för varje föremål på Steam-marknaden om du vill, och skilda uppdateringsintervall för egna föremål och hela marknaden | ✅ |
| 2.4.5 | Prestationer från en DLC som saknas blockerar inte längre körningen, och programmet visar vilken DLC som har resten och vad den kostar | ✅ |
| 2.4.6 | Free Packages letar efter gratis DLC till varje spel och lägger till dem direkt efter det | ✅ |
| 2.4.7 | Free Packages räknar rätt igen: inga fler paket som ”inte är inlästa än” men redan finns i listan | ✅ |
| 2.4.8 | Telefonappen: loggen som en miniterminal | ✅ |
| 2.4.9 | Rankningsjägaren: jämför bara köpta spel, timmar live på iPhone | ✅ |
| 2.5.0 | Android-appen: byggd på nytt från grunden i Pixel-utseende | ✅ |
| 2.5.1 | Internetavbrott: spelen fortsätter, efteråt jämför appen med Steam, och en infotavla i telefonen visar resultatet | ✅ |
| 2.5.2 | Android-appen uppdaterar sig själv, precis intill ändringsloggen; iPhone-appen säger till när det finns en ny version | ✅ |
| 2.5.3 | Färre frysningar: Free Packages, förråd och statistik håller inte längre upp fönstret | ✅ |
| 2.5.4 | Upplåsningstakt efter riktiga profiler: flera profiler, förhandsvisning per spel, egen profil per spel, lugna nätter | ✅ |
| 2.5.5 | Sparfiler från spel som inte är från Steam, och säkrare säkerhetskopior av sparfiler i Windows-registret | ✅ |
| 2.5.6 | Snabb start: fönstret öppnas så snart översikten är klar, de andra sidorna följer i ett lugnt ögonblick | ✅ |
| 2.5.7 | Hantera telefoner: en lista över alla kopplade telefoner, rättigheter för var och en (bara titta, styra, administratör), logga ut enskilda telefoner | ✅ |
| 2.5.8 | Messenger mellan datorn och telefonerna: enskilda chattar och gruppchattar, krypterade hela vägen | ✅ |
| 2.5.9 | Prestationsset med indikatorer och ett eget mål; upplåsning för hand hoppar över det som inte går att nå | ✅ |
| 2.6.0 | Nyheter till Discord, Telegram, Home Assistant eller en egen adress, var och en med eget urval av meddelanden och en testknapp | ✅ |
| 2.6.1 | En bevakningslista för föremål på Steam-marknaden med prisalarm på dator och telefon | ✅ |
| 2.6.2 | Ingen sällsynt krasch längre när fönstret öppnas eller stängs | ✅ |
| 2.6.3 | iPhone-appen: messengern fungerar i demon, och säger till när nyckelringen är stängd | ✅ |
| 2.6.4 | Visar och meddelar gratisspel hos Epic, GOG och Prime Gaming, med slutdatum och länk till butikssidan | ✅ |
| 2.6.5 | Byt samlarkort du har över ett mot ett med vänner | ✅ |
| 2.6.6 | Självförstöringsläge: hela biblioteket på en gång | ✅ |
| 2.6.7 | Rättat: Fel rubriker i inställningarna | ✅ |
| 2.6.8 | Årsöversikt med en Steam Replay-sida: Steams egna siffror bredvid appens | ✅ |
| 2.6.9 | Rättat: Självförstöringsläget på en Mac | ✅ |
| 2.7.0 | Rättat: En enda post i Windows aktivitetsfält och Start-meny | ✅ |
| 2.7.1 | Rättat: Setup ger inte längre upp på grund av ett program som redan har avslutats | ✅ |
| 2.7.2 | Koppla en telefon var som helst, via mobildata och med en VPN på | ✅ |
| 2.7.3 | iPhonen visar sitt eget namn, och decimalerna du har valt gäller överallt | ✅ |
| 2.7.4 | Loggen i telefonen är live och så lång du vill | ✅ |
| 2.7.5 | Android-appen: tillbaka till en äldre version, och ett nytt namn | ✅ |
| 2.7.6 | Total speltid med upp till 20 decimaler, uppdelad ända ned till attosekunder | ✅ |
| 2.7.7 | Årsöversikten finns nu även i telefonen | ✅ |
| 2.7.8 | Ett webbläsartillägg som på Steams sidor visar hur långt ett spel har kommit här | ✅ |
| 2.7.9 | Datorn håller sig vaken medan den idlar och kan gå i viloläge när allt är klart | ✅ |
| 2.8.0 | En tärning väljer ur ditt eget bibliotek vad du ska spela i dag | ✅ |
| 2.8.1 | En släppkalender visar när spelen på din önskelista kommer ut | ✅ |
| 2.8.2 | Telefonappen: Android 7.0 når GitHub igen | ✅ |
| 2.8.3 | Telefonappen: Loggen bryts inte längre av under inläsningen | ✅ |
| 2.8.4 | Rankningsjägaren: enkla nedräkningar, ett andra mål och summan i dagar | ✅ |
| 2.8.5 | Bocka av internetavbrott, slå upp dem senare och se alla IP-adresser | ✅ |
| 2.8.6 | Snubbeltråd: hur mycket som saknas, varför, och hur det rättas till | ✅ |
| 2.8.7 | Telefonappen: Android-telefoner visar sin modell | ✅ |
| 2.8.8 | En telefon kan släppa in en annan telefon | ✅ |
| 2.8.9 | Telefonfjärrkontroll: allt på en tydlig sida, med en QR-kod | ✅ |
| 2.9.0 | Android-appen: demo utan dator, redo för Google Play | ✅ |
| 2.9.1 | Installationsguide: steg för steg genom de viktigaste inställningarna | ✅ |
| 2.9.2 | Rankningsjägaren: varje nästa plats, även långt under topp 100 | ✅ |
| 2.9.3 | Telefonappen: långa värden klämmer inte längre ihop texten | ✅ |
| 2.9.4 | Telefonlistan: hur gammal är Androids säkerhetsuppdatering? | ✅ |
| 2.9.5 | Messenger: samma inställningar på alla enheter | ✅ |
| 2.9.6 | Aviseringar: ett meddelande i stället för 29, och prydligare inställningar | ✅ |
| 2.9.7 | Samma inställningar på alla enheter, inte bara i messengern | ✅ |
| 2.9.8 | Programmets inställningar i telefonen | ✅ |
| 2.9.9 | Telefonappen: demon blandas inte längre ihop med din riktiga dator | ✅ |
| 3.0.0 | Fråga Steam Ladder igen med ett tryck, i telefonen och på datorn | ✅ |
| 3.0.1 | Rankningsjägaren: platser och timmar i en lista, och sifferkorten överst | ✅ |
| 3.0.2 | Självförstöringsläge: installerade spel på riktigt, och ingen telefon får starta det | ✅ |
| 3.0.3 | Gratisspel och köpta spel idlas efter varandra, och du väljer den första listan | ✅ |
| 3.0.4 | Alla öppna samlarkort i ett svep, med ett meddelande när ett kort har kommit | ✅ |
| 3.0.5 | Lika stora listor i varje läge, och bara hela rader | ✅ |
| 3.0.6 | Ett nummer för varje ändring, och en sida för hjälp och kontakt | ✅ |
| 3.0.7 | En liten fest när din totala speltid når ett mål, på datorn och i telefonen | ✅ |
| 3.0.8 | Ikappräknare för speltidsrankningen i ett spel | ✅ |
| 3.0.9 | Vad idlandet kostar i el | ✅ |
| 3.1.0 | Android: en widget för startskärmen | ✅ |
| 3.1.1 | Säg åt datorn vad den ska göra: röstkommandon i telefonappen | ✅ |
| 3.1.2 | Jämför din speltid med dina Steam-vänner | ✅ |
| 3.1.3 | iPhone: widgeten hinner i kapp Android | ✅ |
| 3.1.4 | Android- och iPhone-apparna på lika villkor | ✅ |
| 3.1.5 | Telefoninställningarna i ny ordning, från början likadana överallt | ✅ |
| 3.1.6 | En Spara-knapp i stället för att ändra allt direkt | ✅ |
| 3.1.7 | Speltiden byggs av block, på en egen sida | ✅ |
| 3.1.8 | Säkerhetsfynd kontrollerade och luckor täppta | ✅ |
| 3.1.9 | Rättningar för speltidsplanerna och telefonapparna | ✅ |
| 3.2.0 | Förlorade 100 %: färdiga spel som har fått nya prestationer | ✅ |
| 3.2.1 | Jämför speltiden med vänner även i telefonen | ✅ |
| 3.2.2 | Dölj enskilda spel i varje lista | ✅ |
| 3.2.3 | Webbläsartillägg: pris och lägsta pris på butikssidor | ✅ |
| 3.2.4 | Nyheter och uppdateringsinformation för dina egna spel | ✅ |
| 3.2.5 | Sälj hela förrådet i din egen takt | ✅ |
| 3.2.6 | Jämför dina prestationer med dina Steam-vänner | ✅ |
| 3.2.7 | Köp saknade samlarkort som ett enda paket | ✅ |
| 3.2.8 | Rättningar för försäljning, vänner, nyheter och dolda spel | ✅ |
| 3.2.9 | Osynlig för vänner | ✅ |
| 3.3.0 | Betalda priser | ✅ |
| 3.3.1 | Kortvakt | ✅ |
| 3.3.2 | Rättningar för kortbevakningen, stopp och kontobyte | ✅ |
| 3.3.3 | Önskepriser för din önskelista | ✅ |
| 3.3.4 | Sparfiler säkerhetskopieras av sig själva | ✅ |
| 3.3.5 | Din Steam-nivå och den billigaste vägen uppåt | ✅ |
| 3.3.6 | Säkrare säkerhetskopior av sparfiler, rättningar för önskepriser och Steam-nivån | ✅ |
| 3.3.7 | Steam-kontrollen märker när Steam ändrar något | ✅ |
| 3.3.8 | Skärmbilder kopieras av sig själva till din egen mapp | ✅ |
| 3.3.9 | Säkrare kopior av skärmbilder och en varsammare Steam-kontroll | ✅ |
| 3.4.0 | Vilka spel som kan gå när en enhet är full | ✅ |
| 3.4.1 | En dagbok över vad du verkligen har spelat | ✅ |
| 3.4.2 | ”Frigör utrymme” och ”Speldagbok” säger samma sak, och inget försvinner utan en fråga | ✅ |
| 3.4.3 | Ett troféskåp med dina mest sällsynta prestationer | ✅ |
| 3.4.4 | Beta av din skamhög | ✅ |
| 3.4.5 | ”Troféskåp” fylls utan prestationsläget, och ”Skamhögen” känner din verkliga takt | ✅ |
| 3.4.6 | Steams hämtningar i en överblick | ✅ |
| 3.4.7 | Se vilka av dina spel som inte längre går att köpa | ✅ |
| 3.4.8 | Idlandet kommer alltid tillbaka efter en hämtning, och ”Stoppa allt” når varje fråga till Steam | ✅ |
| 3.4.9 | Se vilka DLC dina spel saknar och vad de kostar | ✅ |
| 3.5.0 | Se, ändra och få tillbaka startalternativen för alla dina spel | ✅ |
| 3.5.1 | Startalternativen förblir hela, lösenord förblir dolda, och ingen DLC utelämnas | ✅ |
| 3.5.2 | Hur många som spelar dina spel just nu | ✅ |
| 3.5.3 | Se sparfilerna i ditt Steam Cloud och kopiera dem till datorn | ✅ |
| 3.5.4 | Steam Cloud kopieras verkligen, och spelarsiffrorna vet vad som är vanligt | ✅ |
| 3.5.5 | Egna anteckningar, betyg och lägen för varje spel | ✅ |
| 3.5.6 | Dina spel från andra butiker, jämförda med Steam | ✅ |
| 3.5.7 | Anteckningar skrivs aldrig över, och ingen startare tappar sina spel | ✅ |
| 3.5.8 | Program som startar och slutar med dina spel | ✅ |
| 3.5.9 | Bevaka och spara dina Workshop-moddar | ✅ |
| 3.6.0 | Varje språk är en egen fil | ✅ |
| 3.6.1 | Välj ditt typsnitt: 60 följer med, över 1 800 till vid behov | ✅ |
| 3.6.2 | Språken stannar, moddar på urkopplade enheter går inte förlorade, program startar pålitligt | ✅ |
| 3.6.3 | Fem nya språk: indonesiska, vietnamesiska, thailändska, bengali och urdu | ✅ |
| 3.6.4 | Webbläsartillägg: marknadsvärden på Steams sidor | ✅ |
| 3.6.5 | Språk och typsnitt bor bara i sina mappar | ✅ |
| 3.6.6 | Typsnittstärningen: ett nytt typsnitt med några minuters, timmars, dagars, veckors eller månaders mellanrum | ✅ |
| 3.6.7 | En spelkväll med dina Steam-vänner | ✅ |
| 3.6.8 | Tysta uppdateringar behåller skrivbordsgenvägen, ett misslyckat Setup säger till | ✅ |
| 3.6.9 | Tre dialekter: bayerska, lågtyska och schweizertyska | ✅ |
| 3.7.0 | Spelkvällen känner nya vänner, webbläsaren frågar lugnt, system på dialekt får tyska | ✅ |
| 3.7.1 | Hela telefonappen i realtid | ✅ |
| 3.7.2 | Båda tiderna i telefonen: för spelen du har nu, och med alla gratispaket | ✅ |
| 3.7.3 | Steam-inloggning med telefonen fungerar igen, med en varning innan den går ut | ✅ |
| 3.7.4 | En ny startsida på GitHub, läsbar med en blick | ✅ |
| 3.7.5 | Steam-nivå och samlarkort hittar dina märken igen | ✅ |
| 3.7.6 | Varje lista fyller fönstret, oavsett storlek | ✅ |
| 3.7.7 | Helskärmen har en synlig väg ut, och en andra start öppnar inget andra program | ✅ |
| 3.7.8 | En ny banderoll: en ändlös knut av ståltråd | ✅ |
| 3.7.9 | Märkena på startsidan är i ordning igen | ✅ |
| 3.8.0 | Bannern rör sig nu | ✅ |
| 3.8.1 | Dialekterna flyttar från förstasidan till wikin | ✅ |
| 3.8.2 | Nytt språk: spanska (Latinamerika) | ✅ |
| 3.8.3 | Ett nekat paket håller inte längre upp alla andra gratispaket | ✅ |
| 3.8.4 | Du bestämmer hur många slumpvisa paket som prövas efter ett nekande | ✅ |
| 3.8.5 | Tolv små saker från det gamla fönstret är tillbaka | ✅ |
| 3.8.6 | Nytt språk: portugisiska (Portugal) | ✅ |
| 3.8.7 | Nytt språk: malajiska | ✅ |
| 3.8.8 | Nytt språk: tjeckiska | ✅ |
| 3.8.9 | Nytt språk: ungerska | ✅ |
| 3.9.0 | Nytt språk: rumänska | ✅ |
| 3.9.1 | Nytt språk: svenska | ✅ |
| 3.9.2 | Nytt språk: grekiska | ✅ |
| 3.9.3 | Nytt språk: bulgariska | ✅ |
| 3.9.4 | Fönstret förblir inom räckhåll när skärmar stängs av och slås på | ✅ |
| 3.9.5 | Nytt språk: danska | ✅ |
| 3.9.6 | Nytt språk: finska | ✅ |
| 3.9.7 | Nytt språk: norskt bokmål | ✅ |
| 3.9.8 | Köp kort som saknas: datorn läser priserna för alla set | ✅ |
| 3.9.9 | Bara en liveaktivitet per dator på iPhone | ✅ |
| 4.0.0 | En levande knut på översikten och en ny appikon | ✅ |
| 4.0.1 | Köp kort som saknas: gör klart påbörjade set och se vad det ger för din Steam-nivå | ✅ |
| 4.0.2 | Mobilappen berättar om nya versioner | ✅ |
| 4.0.3 | Inget försvinner längre när du vrider telefonen | ✅ |
| 4.0.4 | 404: nyheterna hittades inte | ✅ |
| 4.0.5 | Programmet hänger sig inte längre | ✅ |
| 4.0.6 | Demon stannar utanför och har en egen kryssruta | ✅ |
| 4.0.7 | Steam Ladder: ett reglage för den som stöder dem, och hela topplistan | ✅ |
| 4.0.8 | Nytt språk: kroatiska | ✅ |
| 4.0.9 | Nytt språk: slovakiska | ✅ |
| 4.1.0 | Nytt språk: litauiska | ✅ |
| 4.1.1 | Nytt språk: slovenska | ✅ |
| 4.1.2 | Nytt språk: lettiska | ✅ |
| 4.1.3 | Nytt språk: estniska | ✅ |
| 4.1.4 | Nytt språk: iriska | ✅ |
