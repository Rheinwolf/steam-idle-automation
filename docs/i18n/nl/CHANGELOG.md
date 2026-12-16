# Wijzigingslogboek

> 🌍 [English](../../../CHANGELOG.md) · Nederlands

Alle noemenswaardige wijzigingen in dit project worden in dit bestand vastgelegd. Het formaat volgt [Keep a Changelog](https://keepachangelog.com/nl/1.1.0/) en het project gebruikt [Semantic Versioning](https://semver.org/lang/nl/).

## [2.7.2] – 2026-12-16

### Opgelost – schone Windows-pakketten, echte prestatieaantallen en het juiste versienummer
- **Python en Flutter overschrijven elkaar niet meer:** beide installers gebruikten dezelfde AppId, map en snelkoppelingsnaam; de ene installeren verving de andere en de snelkoppeling kon de verkeerde app starten. De Python-editie heeft nu een eigen AppId, map en snelkoppeling *Steam Idle Automation (Python)*; de Flutter-editie installeert als *Steam Idle Automation (Flutter)* en ruimt oude Python-resten in haar map op.
- **Duidelijke bestandsnamen:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` en `…-Python-Portable.exe`.
- **Prestatieaantallen laden voor de hele bibliotheek:** de Flutter-app vroeg Steam per spel (ongeveer 1.800 verzoeken tegelijk); Steam remde de meeste af en die spellen bleven *open (?)*. Nu vraagt ze 100 spellen per verzoek zoals de Python-app, herhaalt afgeremde verzoeken met pauze en herkent spellen zonder prestaties (dedicated servers, tools).
- **Overal de juiste versie:** venstertitel en zijbalk toonden vast *v2.2* / *v2.3*; de versie komt nu uit één constante.
- **Tests:** 2 nieuwe Flutter-tests (`ach_counts_test.dart`), 43 in totaal.

## [2.7.1] – 2026-12-16

### Opgelost – prestatieronde bleef hangen op een spel dat Steam weigert
- Als Steam weigert een spel voor prestaties te starten (bijv. *SteamAPI_InitFlat failed (code=1)*), probeert de Flutter-app dat spel niet meer eindeloos opnieuw. Het wordt de rest van de ronde overgeslagen, de wachtrij gaat door naar het volgende spel en een duidelijke melding noemt de gebruikelijke oorzaken (spel staat open, geleend via Family Sharing of licentie niet in bezit).

## [2.7.0] – 2026-12-15

### Toegevoegd – Python-app: lijstvolgorde, statustabbladen en klikbare tegels bij Free Packages
- **Lijstvolgorde** met dezelfde 8 keuzes als de Flutter-app: prestaties (meeste/minste eerst), naam A–Z / Z–A, AppID (nieuwste/oudste eerst), status en willekeurig. Sorteert alleen wat al geladen is – geen nieuwe Store-scan.
- **Statustabbladen** boven de Free Packages-tabel: *Alle*, *Open*, *Toegevoegd* en *Overgeslagen*, elk met aantal.
- **Klikbare tegels:** *Treffers* toont alles, *Toegevoegd* springt naar de toegevoegde, *Resterende tijd* naar de open pakketten.
- **Aparte Store-scanvolgorde** (relevantie, nieuwste, beste beoordelingen), opgeslagen als `free_store_sort_by`. Oude instellingen worden automatisch overgezet, zodat beide apps `free_sort_by` hetzelfde lezen (lijstvolgorde).
- **Opslaan behoudt instellingen van de andere app:** de Python-app gooit bij het opslaan van `config.json` geen sleutels meer weg die alleen de Flutter-app kent.
- **Tests:** 8 nieuwe tests (`test_free_view.py`), in totaal 154 Python-tests.

## [2.6.0] – 2026-12-15

### Toegevoegd – Flutter-app in het Engels en Duits met taalkeuze
- **Taalkeuze** onder Instellingen › Thema's: *Automatisch (systeem)*, *Deutsch* of *English*. De wijziging geldt meteen, zonder herstart, en wordt opgeslagen als `language` in `config.json` (zelfde sleutel als de Python-app).
- **Automatisch** volgt de systeemtaal zoals de Python-app: Duits systeem → Duits, elke andere taal → Engels.
- **Alles vertaald:** ongeveer 430 teksten – menu's, knoppen, tabellen, dialogen, meldingen, statusregels, uitlegteksten en het venster voor- en nadelen. Ook in het Duits opgeslagen pakketstatussen en de meldingen van de Store-scan verschijnen in de gekozen taal.
- **Tests:** 6 nieuwe tests (`l10n_test.dart`), waaronder de hele app in het Engels over alle tabbladen zonder overlopen en terugschakelen naar Duits in de instellingen.

## [2.5.0] – 2026-12-15

### Toegevoegd – Flutter: rechtsklikmenu's, volledige lijst overgeslagen, uitlegteksten, eigen gegevensmap en volgorde van de Store-scan
- **Rechtsklikmenu's** in de tabellen speeltijd, prestaties en Free Packages: nu idlen / stoppen, prestaties nu ontgrendelen (met bevestiging), terug in de wachtrij, nu claimen, overslaan / niet meer overslaan, Steam-pagina openen, AppID/SubID kopiëren.
- **Lijst overgeslagen zoals in de Python-app:** categorieën (handmatig, geweigerd, basisgame ontbreekt, geen gratis SubID, al in bezit), zoeken op naam/AppID/SubID, Steam-pagina openen, vrijgeven en **Alle geweigerde opnieuw proberen**.
- **Uitlegteksten:** actieve bibliotheekmodus (API-sleutel of lokaal), venster **Voor- en nadelen** van beide modi, live tekst voor de speeltijdmodus (doel / per ronde / eindeloos) en tempovoorbeeld voor prestaties.
- **Eigen gegevensmap:** de keuze van de opslaglocatie (Documenten, AppData, Portable, **eigen map**) werkt nu echt en wordt gedeeld met de Python-app (`location.json`). Bij wisselen worden configuratie, voortgang, Free Packages-geschiedenis en cache gekopieerd; de originelen blijven.
- **Store-scan:** eigen volgorde (relevantie, nieuwste, best beoordeeld) en optionele Store-zoekterm (`free_search_term`, zelfde sleutel als de Python-app).
- **Tests:** 8 nieuwe tests (`stage2_test.dart`) plus UI-controles voor rechtsklikmenu, lijst overgeslagen en voor-/nadelenvenster.

## [2.4.0] – 2026-12-15

### Opgelost – Flutter: instellingen die alleen werden opgeslagen werken nu echt (pipeline, batch, pauzes, stand-by, auto-vernieuwen, opruimen) + bevestigingen, "Lijst tonen" en "Sessie testen"
- **Speeltijd-wachtrij loopt door:** als games klaar zijn, starten de volgende uit de wachtrij automatisch tot alles klaar is (eerder kon de run na de eerste ronde stoppen). Games die het doel al haalden worden als klaar gemarkeerd in plaats van eindeloos te draaien.
- **"Stand-by / wachten op nieuwe games"** wordt nu gerespecteerd: aan = wacht op nieuwe games, uit = de run stopt als alles klaar is.
- **Auto-vernieuwen (min.)** laadt tijdens een run de Steam-bibliotheek op de achtergrond opnieuw; nieuwe games komen in de wachtrij, lopende games worden nooit onderbroken (ook niet bij het opslaan van instellingen).
- **Steam-restanten automatisch opruimen** draait nu na het einde van een speeltijd- of prestatierun.
- **Free Packages-pipeline:** Claimen → Herladen → Prestaties → Speeltijd → Eindeloze lus volgt nu de 5 schakelaars; **Batchgrootte** (0 = non-stop), **Pauze tussen verzoeken** en **Cooldown (min.)** vervangen vaste waarden; de inforegel toont reden en aftelling tussen rondes.
- **Bevestigingen** vóór het ontgrendelen van prestaties, het resetten van de voortgang, het herstarten van Steam en het sluiten van de app terwijl games draaien.
- **"Lijst tonen"** (tabbladen speeltijd en prestaties) toont alle open games met speeltijd/looptijd of open prestaties en de geschatte totale duur.
- **"Sessie testen"** in de Free Packages-instellingen controleert of de Steam-logincookies nog geldig zijn.
- **Tests:** 10 nieuwe tests (`run_control_test.dart`) plus UI-controles voor het lijstvenster en de bevestiging.

## [2.3.1] – 2026-12-15

### Opgelost – Free Packages-lijst: prestaties, sortering, pauzereden, namen, AppID en selectie
- **Aantal prestaties in plaats van streepjes:** onbekende aantallen worden automatisch op de achtergrond aangevuld – met API-sleutel via de snelle batchaanvraag, zonder sleutel via het openbare Steam-endpoint per game. Games zonder antwoord worden opnieuw gecontroleerd in plaats van als valse `0` opgeslagen. `…` = laadt nog, `—` = echt geen prestaties.
- **Strikte sortering:** alle 8 sorteeropties sorteren precies zoals gekozen (geen verborgen "open eerst"); namen hoofdletterongevoelig en zonder voorafgaande aanhalingstekens/symbolen; onbekende aantallen altijd onderaan.
- **Pauzereden:** de inforegel boven de lijst legt uit waarom de Store-scan (limiet HTTP 429, server- of netwerkfout) of Auto-Claim (Steam-limiet van ~50 nieuwe gratis licenties per uur, verlopen login) gepauzeerd is, met live aftelling.
- **Schone namen:** HTML-entiteiten zoals `&amp;`, `&quot;` en `&#39;` worden gedecodeerd en eenmalig in `free_cache.json` hersteld.
- **AppID-kolom en selectie:** nieuwe AppID-kolom (SubID als tooltip); een klik markeert een rij direct, dubbelklik opent de Steam Store-pagina, klikken op zijbalk, bovenbalk of instellingen heft de markering op.
- **CI:** Flutter-tests draaien nu ook bij elke pull request (regeleinden van de Flutter-bronnen terug naar LF).

## [2.3.0] – 2026-12-15

### Toegevoegd – Free Packages live statistieken, scanfilters boven de lijst en 8 sorteeropties
- **Scaninstellingen & presets direct boven de Free Packages-lijst (`main.dart`, `free_packages.dart`):** Snelle presets, 6 typefilters en 3 kenmerkfilters in een inklapbare balk met directe opslag en Steam Store-queryparameters.
- **Live overzicht & statistieken:** Klikbare KPI-kaarten (**Geladen**, **Open**, **Toegevoegd**, **Overgeslagen**, **ETA**), voortgangsbalk (`%` + actieve fase) en statustabs.
- **8 sorteeropties + rijmarkering:** Live sortering (Prestaties ↓/↑, Naam A–Z/Z–A, AppID ↓/↑, Status, Willekeurig + schudden), opgeslagen in `free_sort_by`.

## [2.2.0] – 2026-12-15

### Toegevoegd – Cover-cache in Documenten, volledige debuglog, alle oude instellingen & Flutter Windows-installer
- **Persistente Steam-covercache in `Documents/Steam Idle Automation/cover_cache/`:** 3 modi (**Uit** · **Alleen eigen spellen** · **Alles incl. Gratis pakketten**), live statistieken en knop **🔄 Vastgelopen afbeeldingen vernieuwen**.
- **Volledige 3-niveaus debuglog (`debug_log.dart`):** globale crash-hooks met geheimredactie, instellingensamenvatting in header, **DEBUG in venster**-schakelaar, map openen & kopiëren.
- **100 % pariteit met alle oude instellingen + geautomatiseerde Flutter Windows-installer (`flutter-setup.exe`) & Portable ZIP in GitHub Releases.**

## [2.1.0] – 2026-12-15

### 100 % functiepariteit & volledige regressietestsuite voor Flutter + Dart
- **Onafhankelijk stoppen + ⏸ Standby + 32-slot-waarschuwing:** `stopOwner()` houdt Speeltijd en Prestaties strikt gescheiden met automatisch ontwaken na 2,5 s.
- **Volledige lokale VDF-ondersteuning zonder API-key (`appinfo.vdf`, `loginusers.vdf`, `localconfig.vdf`):** echte gamenamen en lokale speeltijden.
- **Alle 7 Prestaties-sorteringen + complete Free Packages-engine + adaptieve ETA's + 3-niveaus debuglog + Steam-opschoning/herstart + altijd donkere Win11-titelbalk:** willekeurige diepe probe + 3× auto-skip, SteamDB SubID-import, unskip, 24u headless sessievernieuwing, geheimredactie en 12 geautomatiseerde regressietests.

## [2.0.0] – 2026-12-15

### Toegevoegd – 100 % Flutter + Dart Native Desktop Edition (`flutter_preview/`)
- **Moderne Flutter-interface met 3 live-schakelbare thema's:** **Steam Neon**, **Arcade Trophy** en **Minimal Studio**, compacte 38 px-tabellen met lokale Steam-covercache (`cover_cache.dart`), **MSI Afterburner OSD-Safe-Zone** en subtiele ambient-animaties die op de achtergrond pauzeren.
- **100 % pure Dart Steam-engine (`steam_worker.exe`):** Native `dart:ffi`-worker voor speeltijd & prestaties (`ISteamUserStats`) met gedeelde 32-slotpool, echte Steam Web API + `packageinfo.vdf`-bibliotheek & prestatietellers, Gratis pakketten met live store-scan, realtime push, ingebouwde CDP Mini-Browser-login en Steam-opschoning.

## [1.2.1] – 2026-12-14

### Opgelost
- **Doorklikken op gemaximaliseerd venster erachter bij sluiten (X) op Windows 10/11 HiDPI & multi-monitor (`src/steam_idle/app.py`):**
  - Native Windows **Per-Monitor V2 DPI Awareness** ingeschakeld vóór `tk.Tk()` met automatische schaling van venster- en rijhoogtes (`get_ui_scale()`). Dit verhelpt de Windows 10/11 mixed-DPI hit-test bug waarbij klikken op **X** rechtsboven het gemaximaliseerde venster erachter (bijv. de browser) kon sluiten, en maakt de UI haarscherp op 4K-schermen.
  - Re-entry-beveiliging (`_closing`) en 50 ms uitgestelde `root.destroy()` in `on_close()` zodat Windows `WM_NCLBUTTONUP` afrondt vóór het venster verdwijnt.

## [1.2.0] – 2026-12-14

### Toegevoegd en verbeterd
- **Realtime doorgifte van Gratis pakketten naar Speeltijd & Prestaties (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Elk pakket dat succesvol wordt geclaimd door de **🎁 Free Packages**-thread (continue pipeline, vroege cooldown-probe of enkel pakket via rechtermuisklik) wordt **direct in realtime (0 ms)** doorgezet naar de overzichten, tellers en ETA's van **⏱ Playtime** en **🏆 Achievements** – ook in rust, zonder te wachten op de Steam Web API-cache.
  - Actieve planners voegen het nieuwe spel direct toe aan hun live wachtrijen (met behoud van de actieve Prestaties-sortering), terwijl planners in **⏸ Standby** na een korte wachttijd van 2,5 s automatisch ontwaken zodra Steam de licentie lokaal heeft geregistreerd.
  - `_merge_live_library()` behoudt realtime toegevoegde spellen bij vertraagde Steam Web API-antwoorden, en SubID-only imports plannen automatisch een achtergrond-synchronisatie in.

## [1.1.0] – 2026-12-14

### Toegevoegd & Verbeterd
- **Donkere Windows 10/11-titelbalk, ook zonder focus (`src/steam_idle/app.py`):** Native DWM-attributen (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`) voor hoofdvenster en alle dialoogvensters.
- **Schone keuzelijsten zonder blijvende blauwe markering (`src/steam_idle/app.py`):** `TCombobox`-selectiekleuren aangepast en automatische selectie-opschoning na keuze.
- **Individueel starten / claimen per rechtermuisklik in alle 3 modi (`app.py`, `scheduler.py`):** **⏱ Speeltijd**, **🏆 Achievements** en **🎁 Free Packages** (*Dit pakket nu toevoegen*).

## [1.0.0] – 2026-12-14

### Toegevoegd – Eerste stabiele cross-platform release (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 & ARM64)
- **Volledige ondersteuning voor macOS Apple Silicon (ARM64) & Linux (x86_64 + ARM64):**
  - **Cross-platform Steamworks-detectie (`steamworks.py`):** vindt en valideert automatisch `steam_api64.dll` (Windows PE64), `libsteam_api.dylib` (macOS Mach-O `arm64` / Universal2, ook in `.app`/`.bundle`) en `libsteam_api.so` (Linux ELF64 `x86_64` & `aarch64`).
  - **Steam-mappen, instellingen, opschoning & login (`library.py`, `config.py`, `cleanup.py`, `steam_login.py`):** ondersteunt macOS (`~/Library/Application Support/Steam`) en Linux (native, Flatpak & Snap), Steam herstarten op macOS/Linux en POSIX-opschoning van de mini-browser.
  - **macOS- & Linux-UI-afwerking (`virtual_table.py`, `app.py`, `start.sh`):** macOS-rechtermuisklik (`<Button-2>` / `Ctrl+Klik`), vloeiend trackpad- & X11-scrollen, PNG-pictogram en `start.sh`.
- **Multi-platform packaging & 4-OS CI:** genereert `.ico`/`.png`/`.icns` en publiceert **8 bestanden** per release: Windows (`.exe` portable & setup), macOS ARM64 (`.dmg`), Linux x86_64 & ARM64 (`.tar.gz` + `install.sh` & `.deb`), bron-ZIP en GHCR-pakket.

## [0.27.1] – 2026-12-14

### Opgelost
- **Achievements-tabel en startwachtrij komen nu 1:1 overeen (geen verspringen bij starten) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Voorheen bleven spellen uit `achievements_done.json` met beschermde/DLC-achievements bovenaan staan als **`○ open`**, waarna ze bij starten werden overgeslagen en de lijst versprong.
  - Deze spellen krijgen nu de eigen status **`✔ gecontroleerd (beveiligd)`** (`ROW_CHECKED`) onder de echt open spellen, zodat tabel en wachtrij exact gelijk blijven.
- **Rechtermuisklik-menu in de overzichtstabel (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Rechtsklikken op een gecontroleerd/voltooid spel in **🏆 Achievements** biedt **↻ Opnieuw controleren op achievements** (ook live in de lopende wachtrij), naast Steam-pagina openen en AppID kopiëren.

## [0.27.0] – 2026-12-14

### Toegevoegd
- **Instelbare volgorde voor prestatie-overzicht en ontgrendeling (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Nieuwe keuzelijst **Volgorde** direct boven de tabel **🏆 Achievements** (gesynchroniseerd in **Instellingen → Extra's**), opgeslagen als `achievements_order` in `config.json`, met **7 sorteerstanden**:
    - **📈 Voortgang (dichtst bij 100 %)** *(standaard)*
    - **🏆 Meeste achievements eerst (hoog → laag)**
    - **🏆 Minste achievements eerst (laag → hoog)**
    - **🎯 Meeste open achievements eerst**
    - **🔤 Naam (A → Z)** en **🔤 Naam (Z → A)**
    - **🎲 Willekeurig** – stabiel bij verversen met een eigen **🔀 Opnieuw schudden**-knop
  - **Live hersorteren en exacte synchronisatie:** Het wijzigen van de volgorde werkt meteen de tabel, wachtrij-voorvertoning en elke **lopende** achievements-wachtrij bij (`Scheduler.reorder_pending`) zonder actieve spellen te onderbreken.

## [0.26.2] – 2026-12-14

### Opgelost
- **Mislukte willekeurige en cooldown-probes keren direct terug naar hun oorspronkelijke plaats (geen vastzittende groene rijen meer) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Voorheen zetten willekeurige controles in `run_deep_sanity_probe()` de status op `CLAIM_CLAIMING` (groen bovenaan vastgezet) zonder die bij een fout te resetten, waardoor mislukte probes zich bovenaan bleven opstapelen.
  - Mislukte willekeurige probes (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) en mislukte achtergrond-cooldown-probes geven nu direct `waiting` af, zodat elk pakket meteen terugkeert naar zijn oorspronkelijke gesorteerde rang (`○ Wachtend`).
  - Een race-condition tussen worker en UI in `_upsert_free_row(..., update_state=False)` is opgelost en overgebleven `CLAIM_CHECKING`-/ `CLAIM_CLAIMING`-statussen worden bij herstart na cooldown of stoppen opgeruimd.
- **Duidelijkere statuskleuren in de Free Packages-tabel (`src/steam_idle/app.py`):**
  - **Amber (`#f0b429`)** wordt nu gebruikt voor lopende verzoeken (`⏳ Controleren…` / `▶ Toevoegen…`), terwijl **Groen (`#a4d007`)** uitsluitend geldt voor **daadwerkelijk toegevoegde** pakketten (`✔ Toegevoegd`).

## [0.26.1] – 2026-12-14

### Verbeterd
- **Willekeurige catalogus-check tegen clusters van 3+ geblokkeerde pakketten (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Test voor het starten van een cooldown na 3 opeenvolgende `HTTP 500`-afwijzingen tot **2 nieuwe willekeurige pakketten uit de hele lijst** (slaagt er één, dan is er geen cooldown en lopen de 3×-skip-tellers direct op); ook cooldown-probes kiezen willekeurig uit de hele lijst.

## [0.26.0] – 2026-12-14

### Toegevoegd
- **Rechtermuisklik-menu om pakketten handmatig over te slaan (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`):**
  - Klik met rechts op een rij in **🎁 Free Packages** voor **⏭ Pakket overslaan** (of ongedaan maken), Steam-pagina openen of AppID/SubID kopiëren; werkt direct zelfs tijdens een actieve cooldown en verschijnt als **👤 Handmatig overgeslagen** onder **`X overgeslagen ↗`**.

## [0.25.1] – 2026-12-14

### Verbeterd
- **Altijd zichtbare, grotere scrollbalken met hoog contrast (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - Minimale duimhoogte van 10 % zelfs bij 25.000–100.000+ rijen, permanente breedte (~19 px) in staalblauw met griplijnen, rechts vast verankerd zonder wegvallen en vervanging van de automatisch verbergende scrollbalk in **📜 Logboek**.

## [0.25.0] – 2026-12-14

### Toegevoegd
- **Automatisch overslaan van niet-claimbare gratis pakketten na 3 bevestigde afwijzingen (`src/steam_idle/freepackages.py`):**
  - Als één pakket 3× individueel mislukt buiten een echte cooldown (bevestigd doordat een volgend pakket wel lukt, bijv. regioblokkade `HTTP 500`, instelbaar onder **Instellingen → Free Packages**), wordt het automatisch overgeslagen en roteren cooldown-probes verder.
- **Klikbare «X overgeslagen ↗»-link onder «Toegevoegd» (`src/steam_idle/app.py`):**
  - Opent een doorzoekbaar overzicht met alle overgeslagen pakketten, categorie, reden, dubbelklik naar Steam en knoppen **↻ Opnieuw proberen**.

## [0.24.0] – 2026-12-14

### Toegevoegd
- **Instelbare doorlopende debug-logging (`src/steam_idle/debug_log.py`):**
  - **Drie logniveaus** kiesbaar onder **Instellingen → Extra's** en direct in de balk van het tabblad **📜 Logboek** (`off` geen bestand, `important` standaard voor belangrijke meldingen/fouten, en `all` voor volledige trace van alle subsystemen incl. `worker --debug`, HTTP, CDP, 32-slot-pool en crash-hooks).
  - **Eén doorlopend logbestand met lege regels bij elke herstart:** Alles wordt doorlopend toegevoegd aan `steam_idle.log` (nooit overschreven) met **3 lege regels** en een sessiebanner bij iedere start.
  - **Automatische redactie van geheimen** (API-sleutel, `sessionid`, `steamLoginSecure`) en uitgebreide **📜 Logboek**-werkbalk (bestand/map openen, live debug-regels tonen, bestandsgrootte en legen).

## [0.23.1] – 2026-12-14

### Opgelost
- **Cookie-overname van de Mini-Browser met Microsoft Edge op Windows 11 (`src/steam_idle/steam_login.py`):**
  - Lost vroegtijdig afbreken door Edge’s compat-layer relauncher op (`--edge-skip-compat-layer-relaunch`), controleert via CDP of het venster open is, sluit netjes af met `Browser.close` (geen achterblijvende processen) en stuurt naar de Steam Store-startpagina i.p.v. `/account/licenses/`.

## [0.23.0] – 2026-12-14

### Toegevoegd
- **Ingebouwde Steam Mini-Browser-login & automatische 24-uurs sessievernieuwing (`src/steam_idle/steam_login.py`):**
  - **Eén-klik-knop `🌐 Steam Login`** in **🎁 Free Packages** en **Instellingen** – nooit meer handmatig `sessionid` en `steamLoginSecure` uit F12 kopiëren!
  - Opent een strakke mini-browser (Edge/Chrome/Brave) op `store.steampowered.com/login/` met geïsoleerd profiel (`steam_login_profile`), leest en verifieert beide cookies automatisch en sluit zelf af.
  - **Automatische nachtelijke 24-uurs vernieuwing:** Met “Onthoud mij” vernieuwt de pipeline verlopen cookies stil op de achtergrond (`--headless=new`). Inclusief knop om het inlogprofiel te wissen.

## [0.22.0] – 2026-12-14

### Toegevoegd
- **Rijmarkering bij klikken & dubbelklikken naar de Steam-pagina (`VirtualTable`):**
  - Klikken op een rij in **🎁 Free Packages**, **⏱ Speeltijd** of **🏆 Prestaties** markeert de hele rij (`#2e5c8a`) en blijft dat spel volgen tijdens scrollen en live sorteren.
  - Dubbelklikken (of `Enter`) opent direct de bijbehorende Steam Store-pagina (`/app/<appid>/` of `/sub/<subid>/`).

### Opgelost
- **Worker-crash `UnicodeEncodeError: 'charmap'` in de `.exe` (`entry.py` & `worker.py`):** Forceert UTF-8 (`errors="replace"`) op `stdout`/`stderr` zodat Unicode-/emoji-prestaties nooit meer een foutvenster tonen.
- **Volledige 100%-dekking bij Free Packages-scan:** Gebruikt deterministische `Released_DESC`-paginering (geen 15–35 % duplicaten meer uit Relevantie-sortering) en vult oudere onvolledige caches automatisch aan.
- **Niet-blokkerende melding bij verlopen sessie ’s nachts & auto-refresh van `sessionid`:** Controleert eerst `verify_session()` en toont een inline waarschuwing zonder de UI te blokkeren.

## [0.21.0] – 2026-12-14

### Opgelost
- **Free Packages-scan stopt niet meer na een paar duizend items (`src/steam_idle/freepackages.py`):**
  - **Automatisch hervatten bij `HTTP 429` met live aftelklok:** Slaat de cache direct op, past het paginatempo adaptief aan (`0,4 s` basis), wacht de Steam-limiet automatisch af (`15 s → 30 s → 60 s …`) met live aftelklok en gaat door tot 100 %.
  - **Herstel bij `5xx`, `IncompleteRead` en lege tussenpagina’s:** Vangt `http.client.HTTPException` op, herprobeert tijdelijke netwerk-/JSON-fouten en lege pagina’s midden in de catalogus zonder stil af te breken.

## [0.20.0] – 2026-12-14

### Toegevoegd
- **Automatisch vernieuwen (bij start & tijdens uitvoering) + Stand-by-/Pauzemodus voor nieuwe games:**
  - **Altijd vers bij starten:** Klikken op **▶ Start** in **⏱ Speeltijd** of **🏆 Prestaties** laadt altijd eerst je nieuwste Steam-bibliotheek (inclusief prestatie-voortgang).
  - **Periodiek live vernieuwen (`auto_refresh_minutes`, standaard `3 min`, `0 = uit`):** Tijdens het draaien of in stand-by wordt de bibliotheek op de achtergrond vernieuwd en worden nieuwe games direct toegevoegd.
  - **Direct wakker via Free Packages:** Zodra **🎁 Free Packages** nieuwe games claimt, wekt een achtergrondvernieuwing meteen **🏆 Prestaties** en **⏱ Speeltijd**.
  - **Stand-by-/Pauzemodus (`watch_for_new_games`, standaard aan):** Als alle open games klaar zijn, blijft de modus in **⏸ Stand-by** (amberkleurige badge + aftelklok) wachten op nieuwe games tot je handmatig op **■ Stop** klikt. **Herladen** werkt nu ook live.

## [0.19.0] – 2026-12-14

### Toegevoegd
- **Gevirtualiseerde volledige tabellen (`src/steam_idle/virtual_table.py`) – ALLE pakketten vloeiend met 60 FPS scrollbaar:**
  - **🎁 Free Packages:** De oude weergavelimiet van 450 rijen is volledig verwijderd. Elk geladen en geïmporteerd pakket (10.000–66.000+ items) staat nu in de scrollbare lijst – Actief → alle Open/Wachtend → alle Toegevoegd/Overgeslagen → alle Al in bezit – met een nieuwe **`#`**-rangkolom en live bereikindicator.
  - **⏱ Speeltijd & 🏆 Prestaties:** Ook het bibliotheekoverzicht gebruikt nu `VirtualTable`, zodat bibliotheken met meer dan 10.000 titels vloeiend blijven.
  - **Gecachte eigendomscontrole:** Lokale `packageinfo.vdf`-opzoekingen worden 30 s gecachet zodat live streamen van 66.000+ pakketten de interface nooit vertraagt.

## [0.18.0] – 2026-12-14

### Toegevoegd
- **Zelflerende ETA in alle 3 modi (`eta.py` + `eta_stats.json`):**
  - **⏱ Speeltijd:** Resterende duur en verwachte eindtijd zowel vooraf als live, rekening houdend met de 32-slotpool (of `∞` in eindeloze modus).
  - **🏆 Achievements:** Gebaseerd op open achievements, ingestelde pauze en geleerde Steam-overhead (`grof` → `lerend` → `precies`).
  - **🎁 Free Packages:** Eigen **ETA**-kaart met grove startschatting, burst-bescherming voor de eerste 90 s en meerdaagse ritme-kalibratie opgeslagen in `eta_stats.json` + live scan-ETA.

## [0.17.0] – 2026-12-13

### Toegevoegd
- **Gedeelde 32-slotpool (`SteamSlotPool`) & onafhankelijk starten/stoppen:** **⏱ Speeltijd**, **🏆 Achievements** en **🎁 Free Packages** zijn nu volledig los van elkaar te starten en te stoppen, met live waarschuwing bij `32 / 32` dat extra echte spellen geen speeltijd meer opslaan.
- **Max. uren per ronde `0 = uit` & eindeloze modus (`∞`):** Bij `0` geldt alleen de doelspeeltijd; bij beide `0` draait het oneindig door tot Stop (met duidelijke waarschuwing).
- **ALLE Free Packages realtime streamen & lokaal cachen (`free_cache.json`):** Geen 250-limiet en geen `x/50` meer: streamt en sorteert alle pakketten live in de tabel met lokale cache in Documenten.

### Gewijzigd
- **Oud vinkje „Achievements ontgrendelen“ verwijderd uit Instellingen → Extra's.**

## [0.16.0] – 2026-12-13

### Toegevoegd
- **Automatische cooldown-test (`free_cooldown_probe_enabled`, standaard elke 60 s):**
  - Test regelmatig het eerste afgewezen pakket tijdens Steam's 50/uur-limiet zodat het claimen direct hervat zodra er eerder ruimte vrijkomt in plaats van 61 minuten te wachten.
- **Verliesvrij herstarten vanaf het begin na cooldown:** Alle door cooldown (of opeenvolgende HTTP 500-fouten) afgewezen spellen blijven bewaard en worden vanaf het begin op aflopende achievements opnieuw geprobeerd.

### Gewijzigd
- **🎁 Free Packages verplaatst naar Overzicht (`⏱` / `🏆` / `🎁`):** Compacter overzicht en zoekfilters; websessie- en pipeline-instellingen verplaatst naar **Instellingen** (met snelknop **⚙ Session & Pipeline**).

## [0.15.0] – 2026-12-13

### Toegevoegd
- **Uitgebreid live-overzicht in 🎁 Free Packages:** 6-koloms kleurtabel met exacte reden/detail, voortgangsbalk en cooldown-banner.
- **Sortering `🏆 Meeste achievements eerst`:** haalt exacte achievement-aantallen op en sorteert aflopend.
- **Knop ✔ Sessie testen:** controleert `sessionid` + `steamLoginSecure` op `store.steampowered.com/account/licenses/`.

### Opgelost
- **Echte `CookieJar`-sessie:** verhelpt de 302-redirectlus waardoor winkelpagina's werden overgeslagen.
- **Betrouwbare 50/uur cooldown-detectie:** herkent HTTP 429, codes 53/84 en 3 opeenvolgende weigeringen zonder ze blijvend in `claimed_free.json` te verbergen.

## [0.14.0] – 2026-12-13

### Toegevoegd
- **Tabblad 🎁 Free Packages & Auto-Pipeline (draait op de achtergrond door zonder browsertab-pauze):**
  - Uitgebreide Steam Store-zoekfunctie met presets (**ALLE pakketten**, **Alle zonder demo's**, **Zonder demo's + achievements**, **Spellen + achievements**), type-/optiefilters, trefwoord en live voorbeeld.
  - **SteamDB**-import (`steamdb.info/freepackages/`) waarbij reeds gekochte/geclaimde pakketten direct via `packageinfo.vdf` worden overgeslagen.
  - Koppelt **1. Free Packages toevoegen (50/uur-limiet + cooldown) → 2. Bibliotheek herladen → 3. Achievements → 4. Speeltijd** met optionele doorlopende lus; cookies standaard alleen in RAM.

## [0.13.0] – 2026-12-13

### Toegevoegd
- **Automatisch opruimen van Steam-resten (`cleanup_steam_leftovers`, standaard aan):** verwijdert na elk niet-geïnstalleerd spel automatisch de lege map `steamapps/shadercache/<appid>` (0 bestanden) en de verweesde registersleutel `HKCU\Software\Valve\Steam\Apps\<appid>` zonder ooit echt geïnstalleerde spellen aan te raken.
- **Onderhoudsknoppen in Instellingen:** **🧹 Steam-resten nu opruimen** en **🔄 Steam herstarten** (netjes herstarten zonder uitloggen om de tijdelijke status 'geïnstalleerd' direct te resetten).
- Duidelijke tip in dashboard, instellingen en log dat niet-geïnstalleerde spellen 0 bytes innemen en na een Steam-herstart direct weer op 'Installeren' staan.

### Gewijzigd
- Workers zetten `SteamOverlayGameId` niet langer, zodat Steam Overlay niet onnodig aankoppelt.

## [0.12.0] – 2026-12-13

### Toegevoegd
- **Optionele API-key & SteamID64 (werkt direct zonder instellen):**
  - Zonder Steam Web API-key detecteert de app automatisch het actieve account via `config/loginusers.vdf` (of `userdata/`), laadt de hele bibliotheek lokaal uit de Steam-client en leest gecachte achievements uit `appcache/stats/*.bin` in <1 s.
  - Met API-key blijft de **hybride modus** (Web API + lokale cache) actief voor nauwkeurige cloud-speeltijden en volledige achievement-tellingen.
- Live indicator voor de **actieve modus**, dialoogvenster **ℹ️ Voor- en nadelen** in Instellingen en vergelijkingstabel in `README.md`.

### Gewijzigd
- Bij de eerste start zonder API-key wordt niet langer geforceerd naar Instellingen gegaan – de lokale bibliotheek laadt direct.

## [0.11.0] – 2026-12-13

### Toegevoegd
- Aparte instelling **Games tegelijk (1–32)** voor de achievements-modus (`achievements_max_parallel`, standaard: **1**), volledig los van de limiet voor speeltijd.
- Live voorbeeld, bevestigingsvenster en de tegel **Actief** tonen nu de eigen parallelle limiet voor achievements.

## [0.10.1] – 2026-12-13

### Opgelost
- Klikken op **Start** in het **🏆 Achievements**-overzicht start nu direct de achievements-modus (in plaats van terug te springen naar speeltijd) en de knoptekst past zich automatisch aan.
- Live voorbeeld toegevoegd onder **Instellingen → Achievement-tempo** zodat `Max. per game (0 = alle)` en `Pauze (sec.)` direct duidelijk zijn.
- Speeltijd-idlen met achievements ingeschakeld slaat games zonder open achievements nu over en server-beveiligde achievements blokkeren voltooiing niet langer permanent.

## [0.10.0] – 2026-12-13

### Toegevoegd
- Compleet **Achievements-overzicht** naast het speeltijdoverzicht, direct om te schakelen (**⏱ Speeltijd** | **🏆 Achievements**):
  - Toont elke titel in je bibliotheek (actief, met open achievements, 100% voltooid, zonder achievements, uitgesloten en uitgefilterd) met `ontgrendeld / totaal`, voortgangsbalk en status.
  - Totale achievement-voortgangsbalk geladen op de achtergrond via Steam's batch-API (`GetTopAchievementsForGames`), met live updates bij elke ontgrendeling.
- **Lijst tonen** past zich nu aan de actieve weergave aan (speeltijdwachtrij of games met open achievements).

### Gewijzigd
- **🏆 Alleen achievements** slaat games die al op 100% staan (en games met 0 achievements) automatisch over zonder onnodige workers en schakelt direct naar **🏆 Achievements**.

## [0.9.0] – 2026-12-13

### Toegevoegd
- Instelbaar achievement-tempo (voor zowel **Alleen achievements** als speeltijd-idlen):
  - **Max. per game** (`--achievements-max`, `0 = alle`): beperkt hoeveel achievements per game in één run worden ontgrendeld; games met resterende achievements worden nog niet als klaar gemarkeerd in `achievements_done.json`.
  - **Pauze (sec.)** (`--achievements-delay`, `0 = direct`): wacht het ingestelde aantal seconden tussen elke achievement en roept na elke ontgrendeling `StoreStats()` aan voor aparte tijdstempels, terwijl Stop direct reageert.
- Kiesbare gedeelde **Gegevensmap** in Instellingen (standaard: `Documents\Steam Idle Automation`, gedeeld door Installer, Portable `.exe` en broncode), met keuze uit **Documenten (gedeeld)**, **Naast het programma (portable)**, **AppData** en **Eigen map…** incl. **Bladeren** en **Openen** en automatische eenmalige import.

### Gewijzigd
- Het tabblad Instellingen is nu schuifbaar zodat Opslaan en Resetten altijd bereikbaar blijven op kleinere schermen of bij hoge DPI-schaling.

## [0.8.2] – 2026-12-13

### Opgelost
- Achievements werken nu ook met `steam_api64.dll`-kopieën uit SDK 1.35–1.49 die geen `SteamAPI_SteamUserStats_v011` of `SteamUserStats()` exporteren: de wrapper haalt `ISteamUserStats` nu op via `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` met de exacte ABI-versie uit de DLL-exports.
- `load_stats()` wacht nu tot de echte achievement-status van de gebruiker door Steam is geladen (niet alleen het aantal), probeert `StoreStats()` zo nodig nog eenmaal en slaat bij automatisch zoeken zeer oude DLL's zonder flat API over.

## [0.8.1] – 2026-12-13

### Opgelost
- De Windows-releaseworkflow voert de rooktest van de `.exe`-bestanden nu uit via `python packaging/build.py --smoke-test` (`subprocess.run`) in plaats van PowerShell, zodat de portable `.exe` en `Setup.exe` betrouwbaar naar GitHub Releases worden geüpload.

## [0.8.0] – 2026-12-13

### Toegevoegd
- Lokale lezer voor de Steam-clientcache (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` en `userdata/<id>/config/localconfig.vdf`): vindt gratis licenties, ongespeelde of kort gespeelde games en apps/tools die de Steam Web API weglaat, inclusief echte lokale speeltijd en achievement-informatie.
- Kant-en-klare Windows-uitvoerbare bestanden – geen Python-installatie meer nodig:
  - **Portable** (`SteamIdleAutomation-v0.8.0-portable.exe`): één losse `.exe` die instellingen, voortgang en logboek naast zichzelf opslaat.
  - **Installer** (`SteamIdleAutomation-v0.8.0-setup.exe`): Inno Setup-installatieprogramma met Startmenu-snelkoppeling, optioneel bureaubladpictogram, verwijderprogramma en gebruikersgegevens netjes in `%APPDATA%\Steam Idle Automation`.
- Automatische detectie van `steam_api64.dll` in geïnstalleerde Steam-games (met voorkeur voor een moderne 64-bits DLL met achievement-ondersteuning; een handmatig naast het programma geplaatste DLL heeft nog steeds voorrang).
- App-pictogram (`assets/icon.ico`), lokaal buildscript (`packaging/build.py`) en automatische Windows-builds in GitHub Actions.

### Gewijzigd
- Verpakte `.exe`-bestanden starten achtergrondworkers via `--worker` in plaats van `python -m steam_idle.worker`.
- De bibliotheeksamenvatting in het logboek telt nu alle lokaal gevonden apps en tools, niet alleen de geïnstalleerde.

## [0.7.0] – 2026-12-13

### Toegevoegd
- Meer bronnen: gratis licenties (`include_free_sub`), titels die Valve nog niet heeft beoordeeld, alle apps/tools/software in elke Steam-bibliotheekmap en je eigen AppID's.
- Filters in het overzicht: Games, Gratis, Apps & tools, Eigen AppID's, plus zoeken op naam. Alleen titels die door de filters komen worden geïdled.
- Knop 🔄 Opnieuw laden; de bibliotheek laadt automatisch bij het openen van het venster.

### Gewijzigd
- Het overzicht toont altijd de hele bibliotheek: type, uren (gespeeld / doel), voortgang in procent en status (loopt, wacht, open, klaar, uitgesloten, uitgefilterd) per titel. Lopende titels staan bovenaan.
- De totale voortgangsbalk geldt nu voor de hele bibliotheek (uitgesloten en uitgefilterde titels tellen niet mee).

### Opgelost
- Een foutmelding bij het laden van de bibliotheek kon het venster laten crashen in plaats van getoond te worden.

## [0.6.0] – 2026-12-13

### Toegevoegd
- Knop ‘🏆 Alleen prestaties’: ontgrendelt alle prestaties van elke game die ze heeft, zonder speeltijd te verzamelen. Elke game is maar enkele seconden open, tot het ingestelde aantal tegelijk. De uitsluitingslijst blijft gelden; games zonder prestaties worden overgeslagen.
- Eigen voortgangsbestand `achievements_done.json`; de klaarlijst toont de ontgrendelde prestaties per game en het logboek het totaal van de ronde.
- Worker-optie `--achievements-only`.

## [0.5.0] – 2026-12-13

### Gewijzigd
- ‘Overslaan boven’ is nu de **doelspeeltijd**: elke game loopt alleen tot net voorbij het doel (+6 minuten marge), bijv. 12,5 u gespeeld en doel 13 u → loopt 0,6 u. ‘Uren per game’ is nu de bovengrens voor één ronde.
- De wachtrij begint met de games die het dichtst bij het doel zitten. De lijst toont hoelang elke game loopt en de resterende-tijdschatting gebruikt de looptijd per game.
- Een game die door de bovengrens wordt afgebroken, telt niet als klaar en gaat de volgende ronde verder.

## [0.4.0] – 2026-12-13

### Toegevoegd
- Live-overzicht: tabel met lopende games met status, verstreken tijd, resterende tijd en voortgangsbalk; kaarten voor lopend, wachtend, klaar en totale resterende tijd; totale voortgangsbalk; lijsten ‘Hierna’ en ‘Klaar in deze ronde’.
- Modern donker ontwerp met tabbladen (Overzicht, Instellingen, Logboek).

### Gewijzigd
- Instellingen zijn gegroepeerd en uitgelegd; het test-AppID-veld is duidelijk alleen voor de Test-knop, en het overzicht vermeldt dat Start de hele bibliotheek automatisch laadt.

## [0.3.0] – 2026-12-13

### Toegevoegd
- Grafische interface (`start.bat`): velden voor API-sleutel (verborgen), SteamID64, uren per spel, spellen tegelijk, speeltijdgrens, uitsluitingslijst, prestaties en taal; knoppen Test, Lijst tonen, Start, Stop en Klaar-lijst wissen; live log en statusregel.
- Bibliotheek laden via `IPlayerService/GetOwnedGames` inclusief gespeelde free-to-play-spellen, met duidelijke meldingen bij een verkeerde sleutel of een privéprofiel.
- Wachtrij met tot 32 spellen tegelijk die klaar, uitgesloten en veel gespeelde spellen overslaat; voortgang in `done.json`, instellingen in `config.json`.
- Geschatte totale duur in de lijstweergave.
- Alle spellen netjes stoppen bij Stop en bij het sluiten van het venster.
- Logbestanden `steam_idle.log` (interface) en `test_worker.log` (testscript).

## [0.2.0] – 2026-12-13

### Toegevoegd
- Achtergrondproces `steam_idle.worker`: meldt zich via `steam_api64.dll` (ctypes) met de AppID van een spel aan bij Steam, draait een ingestelde tijd en sluit netjes af.
- Ondersteuning voor verschillende SDK-versies (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 en de oude toegang; optioneel `RequestCurrentStats`).
- Optioneel ontgrendelen van alle prestaties (`--achievements`, standaard uit).
- Stoppen via een stopbestand, bewaking van het ouderproces of Ctrl+C.
- `test_worker.bat`: dubbelkliktest met AppID 480 (Spacewar) voor 2 minuten.
- Automatische tests met nagebootste Steam-bibliotheken en een testworkflow.

## [0.1.1] – 2026-12-13

### Opgelost
- De release-workflow haalt de code nu op met gewone git, omdat `actions/checkout` geen SHA-256-repositories ondersteunt.

## [0.1.0] – 2026-12-13

### Toegevoegd
- Projectgeraamte: README, MIT-licentie, `.gitignore`, wijzigingslogboek.
- Automatische release- en pakketworkflow (GitHub Actions).
- Installatiehandleiding en roadmap.
- Vertalingen van README en wijzigingslogboek in 16 talen (`docs/i18n/`).
