# <img src="../../../assets/icon.png" alt="" width="64" align="center"> Steam Idle Automation

> [!IMPORTANT]
> **Hoe deze app wordt gemaakt**
>
> Alle code is geschreven door een AI (Claude). Ik heb zelf geen enkele regel geschreven. De ideeën, de functies en het ontwerp zijn van mij.
>
> Ik kan niet programmeren, maar ik heb enorm veel plezier in het ontwikkelen en testen van deze app.
>
> Waarom bestaat hij? Veel vergelijkbare tools bestaan vooral uit tekst, terminal en configuratiebestanden. Ik wilde een echte interface die iedereen begrijpt, met bediening op afstand via de telefoon en alles erop en eraan.
>
> **Hulp is van harte welkom!** Heb je een fout gevonden, een idee of een betere formulering? De AI schrijft ook de vertalingen, dus verbeteringen in jouw taal helpen enorm. Laat het me weten op de [Discord-server](https://discord.gg/tMVYPW7TgJ) of via een van de manieren onder [Hulp en contact](SUPPORT.md). Ik ben blij met alle steun.
>
> **🐞 [Fout melden](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) · 💡 [Idee voorstellen](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) · 🌍 [Vertaling verbeteren](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) · 💬 [Discussie starten](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general)**

<!-- badges:start -->
[![Build](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/release.yml?branch=main&label=Build&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/release.yml?query=branch%3Amain)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/tests.yml?branch=main&label=Tests&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/tests.yml?query=branch%3Amain)
[![Updated](https://img.shields.io/github/last-commit/Rheinwolf/steam-idle-automation/main?label=Updated&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/commits/main)
[![Downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![License](https://img.shields.io/github/license/Rheinwolf/steam-idle-automation?label=License&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/blob/main/LICENSE)

[![Languages](https://img.shields.io/badge/Languages-22-blue?logo=googletranslate&logoColor=white)](https://github.com/Rheinwolf/steam-idle-automation/tree/main/docs/i18n)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20Android%20%7C%20iOS-8a2be2)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Wiki](https://img.shields.io/badge/Read-wiki-ff69b4?logo=github)](https://github.com/Rheinwolf/steam-idle-automation/wiki)

[![Stable](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?label=Stable&logo=github&color=blue)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: released](https://img.shields.io/github/release-date/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/latest/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)

[![Newest build](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?include_prereleases&sort=semver&label=Newest%20build&logo=github&color=orange)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: released](https://img.shields.io/github/release-date-pre/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: downloads](https://img.shields.io/github/downloads-pre/Rheinwolf/steam-idle-automation/latest/total?sort=semver&label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
<!-- badges:end -->

> 🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · **Nederlands** · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md)

> ℹ️ Dit is een vertaling. De Engelse versie is leidend.

Een alles-in-één-gereedschapskist met grafische interface voor **je eigen** Steam-bibliotheek: hij verzamelt speeltijd, ontgrendelt achievements in jouw tempo (optioneel, standaard uit), claimt gratis Steam-pakketten en biedt nog veel meer Steam-hulpmiddelen – zonder dat een spel echt start, zonder terminal en zonder configuratiebestanden met de hand te bewerken. Het is één programma voor Windows, macOS (Apple Silicon) en Linux, plus een optionele afstandsbediening voor je telefoon (Android/iOS).

> ✅ **Huidige release ([GitHub Releases](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)) – Windows x64, macOS Apple Silicon (ARM64), Linux x86_64 & Linux ARM64.** Kant-en-klare pakketten voor alle 4 platformen (Windows `.exe`, macOS ARM64 `.dmg`, Linux `.tar.gz` + `.deb`), lokale/API-bibliotheek, speeltijd, achievements (7 volgordes), Free Packages met mini-browser en gedeelde map `Documents/Steam Idle Automation`.

<!-- tour:start -->
## 📸 Een kijkje binnenin

<a href="../../../docs/screenshots/nl/playtime.webp"><img src="../../../docs/screenshots/nl/playtime.webp" alt="Speeltijd" width="100%"></a>

**Speeltijd:** Tot 30 games draaien tegelijk. Groene rijen draaien nu, de balk laat zien hoe ver het doel nog is en de tegels bovenaan vertellen wanneer alles klaar is.

<table>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/nl/achievements.webp"><img src="../../../docs/screenshots/nl/achievements.webp" alt="Prestaties" width="100%"></a><br>
<b>Prestaties</b><br>
Bekijk hoeveel prestaties elke game nog mist. Ontgrendelen staat standaard uit; jij bepaalt het tempo en de volgorde.
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/nl/free-packages.webp"><img src="../../../docs/screenshots/nl/free-packages.webp" alt="Gratis pakketten" width="100%"></a><br>
<b>Gratis pakketten</b><br>
Vindt gratis Steam-pakketten en haalt ze op de achtergrond op, binnen de limiet van Steam. De filters rechts bepalen wat je krijgt.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/nl/statistics.webp"><img src="../../../docs/screenshots/nl/statistics.webp" alt="Statistieken" width="100%"></a><br>
<b>Statistieken</b><br>
Je totale speeltijd met een aftelklok tot de volgende mijlpaal, je rang en de datum waarop je die ongeveer haalt.
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/nl/designs.webp"><img src="../../../docs/screenshots/nl/designs.webp" alt="Ontwerpen" width="100%"></a><br>
<b>Ontwerpen</b><br>
Tien kant-en-klare ontwerpen of je eigen kleuren. Eén klik is genoeg, het venster verandert meteen.
</td>
</tr>
</table>

<sub>Klik op een afbeelding om die groot te zien. De games en getallen op de afbeeldingen zijn verzonnen.</sub>
<!-- tour:end -->

## Eén programma voor de pc

Steam Idle Automation is **één programma** voor Windows, macOS en Linux, overal met hetzelfde venster.

| | 🐍 **Steam Idle Automation** |
|---|---|
| Windows | `…-Setup.exe` / `…-Portable.exe` |
| Windows ARM64 | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` |
| macOS | `…-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` |
| Linux | `…-linux-….tar.gz` / `.deb` / `-Portable.AppImage` |
| Wijzigingslog | [CHANGELOG.md](CHANGELOG.md) · [CHANGELOG-Python.md](CHANGELOG-Python.md) |

Alleen de twee updatebestanden `…-Python-Tkinter-…-Update.zip` hebben intern nog de oude naam, zodat versies tot en met 2.7.0 hun update vinden. Tkinter zelf is sinds 2.2.8 weg.

**🧩 Eén Setup per systeem:** Windows `…-Windows-Setup.exe` (geanimeerd, kiest zelf x64 of ARM64), Linux `…-Linux-Setup.run` (geanimeerd, kiest zelf x86_64 of ARM64, start met `sh <bestand>`) en macOS `…-macOS-Setup.dmg`. Alle losse bestanden uit de tabel hierboven (Setups, Portables, pakketten) staan in `…-All-Files.zip` op de releasepagina.

**🎒 Portable op Linux & Mac:** `…-linux-x86_64-Portable.AppImage` (of `-arm64-`) is ÉÉN bestand – maak het uitvoerbaar (`chmod +x`, of *Eigenschappen → Uitvoeren toestaan*) en dubbelklik, niets te installeren. Op een Mac pak je `…-macos-arm64-Portable.zip` uit en start je `SteamIdleAutomation.app` (eerste keer: rechtsklik → **Open**, omdat de app niet door Apple ondertekend is).

Het programma zoekt zelf naar updates. Sinds 1.2.5 werkt het zichzelf in seconden bij zonder Setup: het downloadt `…-Update.zip` op de achtergrond en **⟳ Update now** wisselt die in terwijl draaiende spellen doorgaan.

**Het Flutter-programma voor de pc is gestopt:** de laatste versie is v2.2.8 en blijft beschikbaar op [een eigen pagina](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). Een geïnstalleerde kopie blijft werken, maar krijgt geen updates meer. Instellingen en voortgang zijn gedeeld: installeer het programma uit deze release en ga verder. De telefoon-apps blijven en komen met elke release.

## Wat het doet

- Laadt je volledige Steam-bibliotheek via de Steam Web API (`IPlayerService/GetOwnedGames`, inclusief gespeelde free-to-play-spellen).
- Start per spel een onzichtbaar achtergrondproces. Dat proces meldt zich via `steam_api64.dll` (Steamworks Flat API via `ctypes`) met de AppID van het spel aan bij Steam, zodat Steam het spel als „actief” toont en speeltijd telt.
- **Optioneel:** ontgrendelt alle prestaties van het spel (**standaard uit**).
- Laat elk spel een instelbare tijd draaien (standaard: 12 uur) en sluit het daarna netjes af.
- Tot 30 spellen tegelijk (de Steam-limiet is 32), instelbaar.
- Slaat spellen over die al klaar zijn (de voortgang wordt opgeslagen, dus je kunt stoppen en later verdergaan), spellen boven een speeltijdgrens en een uitsluitingslijst (standaard multiplayer-/anti-cheatspellen zoals CS2, Dota 2, TF2, PUBG, Apex Legends, Rust, Rainbow Six Siege en GTA V).
- Live logvenster, statusregel, instellingen opgeslagen in `config.json`, starten met dubbelklik op `start.bat`.

## Vereisten

- Windows 10 of 11
- [Python 3.10 of nieuwer](https://www.python.org/downloads/) (vink tijdens de installatie **„Add python.exe to PATH”** aan)
- De Steam-client, gestart en ingelogd
- Een Steam Web API-sleutel en je SteamID64 (zie hieronder)
- Een kopie van `steam_api64.dll` (zie hieronder – deze zit **niet** in deze repository omdat hij van Valve is)

## Lokale modus (zonder API-sleutel) vs. Steam Web API-sleutel

| Aspect | ⚡ Alleen lokale Steam-client (geen sleutel) | ✔ Steam Web API-sleutel + lokale cache *(aanbevolen)* |
|---|---|---|
| **Instelling** | Geen setup – start direct, detecteert account uit `loginusers.vdf` | Gratis sleutel op <https://steamcommunity.com/dev/apikey> |
| **Privé Steam-profiel** | ✅ Werkt ook bij privé *Spelgegevens* | ❌ Vereist *Spelgegevens → Openbaar* |
| **Bibliotheek** | Alle lokaal gecachete spellen, gratis licenties, apps & tools (`packageinfo.vdf` / `appinfo.vdf`) | Volledige Web API + lokale cache gecombineerd (niets gemist) |
| **Nauwkeurigheid speeltijd** | Lokale speeltijden gesynchroniseerd op **deze pc** (`localconfig.vdf`) | ✅ Exacte **cloud-speeltijden** over alle pc's / Steam Deck |
| **Achievements vooraf** | Alleen spellen al gecachet in `appcache/stats/*.bin` (overige tonen `?`) | ✅ Exacte `ontgrendeld / totaal` voor **alle** spellen (~3 s), slaat 100%-spellen direct over |
| **Idlen & ontgrendelen** | ✅ 100 % identiek (via draaiende Steam-client + `steam_api64.dll`) | ✅ 100 % identiek (via draaiende Steam-client + `steam_api64.dll`) |

## Installatie (stap voor stap)

1. **Downloaden:** klik op de projectpagina op de groene knop **Code** → **Download ZIP**, of download de nieuwste ZIP via [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases). Pak hem uit in een map naar keuze.
2. **`steam_api64.dll` regelen:** open je Steam-bibliotheekmap (bijv. `C:\Program Files (x86)\Steam\steamapps\common`), zoek in de map van een willekeurig geïnstalleerd spel naar `steam_api64.dll` en **kopieer** die naar de map van de tool (naast `start.bat`).
3. **API-sleutel ophalen:** open <https://steamcommunity.com/dev/apikey>, log in, vul `localhost` in als domeinnaam, accepteer de voorwaarden en klik op **Registreren**. Houd de sleutel geheim.
4. **SteamID64 vinden:** klik in de Steam-client rechtsboven op je naam → **Accountgegevens**. Het getal van 17 cijfers dat begint met `7656119…` is je SteamID64.
5. **Starten:** dubbelklik op `start.bat`. Vul je API-sleutel en SteamID64 in, klik op **Test (2 min)** om te controleren of Steam het spel als actief toont, daarna op **Show list** om te zien welke spellen worden afgewerkt en hoe lang dat duurt, en tot slot op **Start**. Je kunt het venster altijd sluiten – lopende spellen worden netjes gestopt en bij de volgende start ga je verder waar je was gebleven. `test_worker.bat` blijft beschikbaar voor een snelle test zonder interface.

## 📱 Afstandsbediening via telefoon (nieuw in 0.5.7)

Bedien het programma vanuit de browser van je telefoon – zonder app store, zonder account, zonder cloud.

1. **Op de pc:** *Instellingen → Afstandsbediening via telefoon → Inschakelen*. Er verschijnen een QR-code en een koppelcode van 8 tekens.
2. **Op de telefoon (zelfde wifi):** scan de QR-code met de camera. Bij de eerste start vraagt Windows naar de firewall – klik op *Toegang toestaan*.
3. **Als een app:** iPhone: *Deel → Zet op beginscherm*; Android: *App installeren*.

Je krijgt het overzicht met voortgang en resterende tijd, starten/stoppen voor ⏱ Speeltijd, 🏆 Prestaties en 🎁 Free Packages, de lijsten met zoeken, losse games met één tik, het aantal parallelle games, het logboek en meldingen (game heeft doel bereikt, pakketten toegevoegd, run klaar).

- **Onderweg:** installeer [Tailscale](https://tailscale.com/) op pc en telefoon en gebruik het adres gemarkeerd met *Tailscale* (100.x.x.x).
- **Veiligheid:** standaard uit. Elk verzoek vraagt de koppelcode, 10 foute codes blokkeren dat adres een minuut, *Nieuwe code* koppelt alle telefoons los. Prestaties starten pas na een bevestiging op de telefoon.
- **Versleuteling (nieuw in 0.7.7):** de verbinding is HTTPS met een certificaat dat de pc zelf maakt; de app controleert de vingerafdruk uit de QR-code, dus niemand ertussen kan meeluisteren of zich voordoen als de pc. *Nieuw certificaat*: *nooit*, *bij elke start* of *elke X dagen/weken* – gekoppelde telefoons nemen het zelf over. Een browser waarschuwt één keer per certificaat (zelf gemaakt); dat is normaal.
- **Ontwikkelaars:** de API voor een toekomstige native app staat in [docs/REMOTE_API.md](../../REMOTE_API.md).

### 📱 Telefoon-app voor Android en iPhone (nieuw in 0.6.5)

Een echte app in plaats van de browserpagina – dezelfde functies, plus een QR-scanner, meerdere pc's en meldingen op de achtergrond. Een native app per telefoon: Kotlin met Googles Material 3 Expressive op Android, SwiftUI met Liquid Glass op de iPhone (`mobile/`); elke release levert hem met hetzelfde versienummer als het pc-programma.

- **Android:** download `SteamIdleAutomation-vX.Y.Z-Android.apk` uit de release, open hem en sta één keer *Onbekende apps installeren* toe. Updates installeren over de oude versie heen.
- **iPhone:** download `SteamIdleAutomation-vX.Y.Z-iOS-unsigned.ipa` en installeer hem met [Sideloadly](https://sideloadly.io/) en je eigen Apple ID (gratis). Apple laat zulke apps 7 dagen draaien; Sideloadly vernieuwt ze automatisch zolang het op de pc draait.
- **Koppelen:** zet op de pc *Instellingen → Telefoon-afstandsbediening* aan, tik in de app op *Pc toevoegen → QR-code scannen*.
- **Meldingen – rechtstreeks uit de telefoonapp (2.3.7):** De telefoonapp houdt een eigen lijn met de pc open, thuis rechtstreeks en onderweg via je eigen postbus. Android toont daarvoor een kleine stille melding, die je kunt verbergen. Jij kiest wat er gemeld wordt. Echte push vraagt een betaald Apple-ontwikkelaarsaccount en een sleutel in je eigen Cloudflare-postbus. Tot die tijd bepaalt iOS wanneer de app mag kijken, dus een melding kan later komen.
- **Pushberichten naar de telefoon (1.8.8):** een spel heeft zijn doel bereikt, alles is klaar, iets is gestopt, er zijn nieuwe gratis pakketten. Het bericht bereikt je nu ook onderweg, zonder dat de telefoon-app draait. Apple staat geen push toe voor apps die met Sideloadly zijn geïnstalleerd. Daarom ontvangt de gratis app *ntfy* (iPhone en Android) de berichten. Inschakelen, het privékanaal één keer in ntfy invoeren, een test sturen.

## 🤖 AI-assistenten (MCP) (nieuw in 1.1.0)

Vraag een AI in plaats van door lijsten te klikken: *„Hoe ver is mijn bibliotheek?”*, *„Welke 10 games zijn bijna klaar?”*, *„Waarom pauzeert Free Packages?”*, *„Hoe werkt het prijsdoel?”* – en, als je het toestaat, *„Stop de speeltijd”*.

Het programma spreekt **MCP** (Model Context Protocol), de open standaard die Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio en vele andere begrijpen. Eén koppeling voor elke AI – geen enkele heeft een eigen nodig.

1. *Instellingen → AI-assistenten (MCP) → AI-assistenten toestaan.*
2. Klik op **Claude verbinden** → **Extensie openen in Claude** en bevestig *Installeren* in Claude. Andere AI-app: **Andere AI-apps…**, kies hem en kopieer de getoonde tekst.
3. Het venster toont drie lampjes; het derde wordt groen zodra Claude er was. Vraag Claude: *'Hoe ver is mijn Steam-bibliotheek?'*

- **Altijd (alleen lezen):** stand van alle drie de modi met resterende tijd · de grote lijsten (duizenden games) doorzoeken op naam, status, voortgang, uren of open prestaties · statistieken van een lijst · één game overal vinden · het logboek (geheimen gefilterd) · gebeurtenissen (ronde klaar, doel bereikt, pakketten toegevoegd) · deze handleiding in 22 talen.
- **Alleen met *Besturen toestaan*:** Speeltijd, Prestaties en Free Packages starten/stoppen · bibliotheek herladen · games tegelijk · één game starten/stoppen. Prestaties vragen bovendien jouw *ja* in de chat: de AI moet eerst vragen.
- **Standaard uit.** Besturen is een tweede, aparte schakelaar (vraagt één keer).
- Luistert **alleen op 127.0.0.1** – niets in je netwerk of op internet kan erbij.
- Geeft nooit de Steam Web API-sleutel, inlogcookies, de telefooncode of het geheim ervan prijs. Logregels worden gefilterd.
- 📖 [Wiki: AI-assistenten (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/nl-AI-Assistants) · [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md) · [Claude plugin](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin)

## ⌨️ Opdrachtregel en servermodus (nieuw in 1.5.5)

Start, stop en volg alles met tekstopdrachten, of laat het programma zonder venster draaien, bijvoorbeeld op een thuisserver. Steam moet daar draaien en ingelogd zijn. Alleen deze computer en jouw gebruikersaccount kunnen dit gebruiken.

```bash
steam-idle status
steam-idle start playtime
steam-idle serve playtime
```

- **Docker-image:** `ghcr.io/rheinwolf/steam-idle-automation:server` met Steam en een browservenster om je aan te melden. Aanmelden doe je zelf. Aanmelden en idlen in de container zijn nog niet met een echt account getest.
- 📖 [Wiki: Opdrachtregel en servermodus](https://github.com/Rheinwolf/steam-idle-automation/wiki/nl-Command-Line-and-Server)

## Roadmap

| Versie | Inhoud | Status |
|---|---|---|
| 0.0.1 | Eerste commit: de repository met de README | ✅ |
| 0.0.2 | Projectgeraamte, licentie, documentatie, vertalingen | ✅ |
| 0.0.3 | Fix: releaseworkflow voor de SHA-256-repository | ✅ |
| 0.0.4 | Achtergrondproces (`steam_api64.dll` via `ctypes`, meerdere SDK-versies, optionele prestaties) | ✅ |
| 0.0.5 | Tkinter-interface, bibliotheek laden, filters, wachtrij, voortgangsbestand, `start.bat` | ✅ |
| 0.0.6 | Moderne donkere interface met live-overzicht: lopende games, resterende tijd, voortgangsbalken | ✅ |
| 0.0.7 | Doelspeeltijd: elke game loopt alleen tot net voorbij het doel, kortste eerst | ✅ |
| 0.0.8 | Modus ‘Alleen prestaties’: prestaties ontgrendelen zonder speeltijd te verzamelen | ✅ |
| 0.0.9 | Hele bibliotheek: gratis licenties, geïnstalleerde apps/tools, eigen AppID's, filters, voortgang over alles | ✅ |
| 0.1.0 | Volledige lokale Steam-bibliotheek (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), automatische `steam_api64.dll`, portable & installer `.exe` | ✅ |
| 0.1.1 | Fix: snelle test van de Windows-release in GitHub Actions | ✅ |
| 0.1.2 | Fix: prestaties met Steam SDK 1.35–1.49-DLL's (via ISteamClient) | ✅ |
| 0.1.3 | Achievement-tempo (max. per game + pauze in sec.) en kiesbare gedeelde gegevensmap (`Documents\Steam Idle Automation`) | ✅ |
| 0.1.4 | Compleet achievements-overzicht (`ontgrendeld / totaal`, voortgangsbalken, open & voltooide games, live updates) | ✅ |
| 0.1.5 | Startknop die de huidige modus kent, voorbeeld van het prestatietempo | ✅ |
| 0.1.6 | Aparte parallelle limiet voor achievements (standaard 1), los van speeltijd | ✅ |
| 0.1.7 | Optionele API-key (directe lokale Steam-modus + voor-/nadelenvergelijking, hybride modus met key) | ✅ |
| 0.1.8 | Automatisch opruimen van Steam-resten (lege `shadercache` & register voor niet-geïnstalleerde spellen), UI-tip & Steam-herstart met één klik | ✅ |
| 0.1.9 | **🎁 Free Packages & Auto-Pipeline:** uitgebreide zoekfunctie & filters (ALLE / zonder demo's / achievements / SteamDB-import) → toevoegen (50/u achtergrondlus) → herladen → achievements → speeltijd | ✅ |
| 0.2.0 | **🎁 Free Packages live-overzicht & sortering op meeste achievements:** 6-koloms live-tabel met details, `🏆 Meeste achievements eerst`, CookieJar-fix, sessietest & betrouwbare cooldown-detectie | ✅ |
| 0.2.1 | **🎁 Free Packages onder Overzicht, opgeruimde Instellingen & Cooldown-autotest:** Compacte weergave in Overzicht (`⏱` / `🏆` / `🎁`), sessie & pipeline naar Instellingen verplaatst, instelbare 60 s-cooldown-test & herstart vanaf het begin | ✅ |
| 0.2.2 | **Gedeelde 32-slotpool, los starten/stoppen, `0 = uit` / eindeloze modus & live stream voor ALLE Free Packages + cache:** Onafhankelijke aansturing met `32/32`-waarschuwing, oude Extra-optie verwijderd en realtime `free_cache.json`-cache zonder `x/50`-limiet | ✅ |
| 0.2.3 | **Zelflerende ETA in alle 3 modi (`eta_stats.json`):** Resterende tijd en verwachte einddatum/-tijd voor Speeltijd, Achievements & Free Packages (leert het echte ritme over uren en dagen en wordt steeds nauwkeuriger) + live scan-ETA | ✅ |
| 0.2.4 | **Gevirtualiseerde volledige tabellen (`VirtualTable`, 60 FPS voor 66.000+ rijen):** Limiet van 450 rijen verwijderd – alle Free Packages scrollbaar met `#`-kolom en live bereik + gevirtualiseerde bibliotheektabel en `packageinfo.vdf`-cache | ✅ |
| 0.2.5 | **Automatisch vernieuwen (start & live) + Stand-bymodus:** Ververst altijd bij start, periodiek (standaard 3 min) en na Free Packages-claims, en blijft in **⏸ Stand-by** wachten op nieuwe games tot handmatige Stop | ✅ |
| 0.2.6 | **Betrouwbare 100%-Free-Packages-scanner:** Automatisch hervatten bij `HTTP 429` met live aftelklok & adaptief tempo, plus auto-retry bij `5xx` / `IncompleteRead` / lege pagina’s om 10.000–66.000+ pakketten volledig te laden | ✅ |
| 0.2.7 | **Rijmarkering + Dubbelklik Steam-pagina, Worker-UTF-8-fix & 100%-scan:** Klik markeert rij, dubbelklik opent Steam; `cp1252`-crash opgelost; deterministische `Released_DESC`-scan zonder duplicaten + niet-blokkerende sessiemelding | ✅ |
| 0.2.8 | **Ingebouwde Steam Mini-Browser-login & 24-uurs auto-vernieuwing (`steam_login.py`):** Eén-klik `🌐 Steam Login` haalt `sessionid` + `steamLoginSecure` op zonder F12 + stille 24-uurs achtergrondvernieuwing | ✅ |
| 0.2.9 | **Mini-Browser Windows 11 Edge-fix:** Lost vroeg afbreken op (`--edge-skip-compat-layer-relaunch`), volgt via CDP, sluit netjes met `Browser.close` zonder restprocessen en opent Steam-startpagina | ✅ |
| 0.3.0 | **Doorlopende debug-logging (`debug_log.py`):** 3 niveaus (**Uit** / **Alleen belangrijk** / **Alles** incl. `worker --debug`, HTTP/CDP/pool/crashes) in één doorlopend `steam_idle.log` met lege regels bij elke herstart, geheimen-redactie & snelle **📜 Logboek**-werkbalk | ✅ |
| 0.3.1 | **Cooldown-veilig 3× auto-overslaan & klikbaar «Overgeslagen ↗»-overzicht:** Slaat onclaimbare/regio-geblokkeerde pakketten automatisch over na 3 bevestigde afwijzingen (met roterende probes), slaat redenen op in `claimed_free.json` en maakt **`X overgeslagen ↗`** klikbaar onder **Toegevoegd** (filter, zoeken, Steam-link & **↻ Opnieuw**) | ✅ |
| 0.3.2 | **Altijd zichtbare, grotere scrollbalken:** 10 %-minimumhoogte (`virtual_table.py`) bij 25.000–100.000+ rijen, permanente ~19 px staalblauwe stijl met griplijnen, rechts vast verankerd en vaste scrollbalk in **📜 Logboek** | ✅ |
| 0.3.3 | **Rechtermuisklik-menu voor handmatig overslaan:** Rechtsklik op een rij in **🎁 Free Packages** om over te slaan/ongedaan te maken, Steam te openen of ID te kopiëren — werkt direct tijdens cooldown en verschijnt als **👤 Handmatig overgeslagen** in **`X overgeslagen ↗`** | ✅ |
| 0.3.4 | **Willekeurige catalogus-check tegen 3+ geblokkeerde pakketten op rij:** Test voor cooldown bij 3× `HTTP 500` tot 2 nieuwe willekeurige pakketten uit de hele lijst (geen vastlopen zelfs bij 10+ geblokkeerde spellen; ook willekeurige cooldown-probes) | ✅ |
| 0.3.5 | Mislukte willekeurige tests gaan terug naar hun oude plek (geen vastzittende groene rijen), duidelijkere tabelkleuren | ✅ |
| 0.3.6 | Te kiezen volgorde voor prestaties (7 modi + live opnieuw schudden) | ✅ |
| 0.3.7 | Prestatietabel komt 1:1 overeen met de startwachtrij, rechtsklik „opnieuw controleren" | ✅ |
| 0.3.8 | Stabiele versie voor alle platforms: Windows x64, macOS Apple Silicon, Linux x86_64 en ARM64 | ✅ |
| 0.3.9 | Donkere Windows-titelbalk, nette keuzelijsten, losse items starten/toevoegen met rechtsklik | ✅ |
| 0.4.0 | Free Packages sturen nieuwe games live door naar Speeltijd en Prestaties | ✅ |
| 0.4.1 | Fix: een gemaximaliseerd venster sluiten klikt niet meer door naar het venster erachter | ✅ |
| 0.4.2 | Nieuwe editie: native Flutter/Dart-desktopapp | ✅ |
| 0.4.3 | Flutter-editie: alle functies van de Python-app, plus regressietests | ✅ |
| 0.4.4 | Flutter-editie: alle instellingen, cover-cache, volledig debuglogboek en een Windows-installatieprogramma | ✅ |
| 0.4.5 | Free Packages: live statistieken, scaninstellingen ter plekke, 8 sorteringen | ✅ |
| 0.4.6 | Free Packages-lijst gerepareerd: prestaties, sortering, pauzeredenen, namen, AppID en selectie | ✅ |
| 0.4.7 | Flutter: instellingen die alleen werden opgeslagen werken nu echt, veiligheidsvragen, „Lijst tonen" en „Sessie testen" | ✅ |
| 0.4.8 | Flutter: rechtsklikmenu's, volledige lijst met overgeslagen items, uitleg, eigen gegevensmap, scanvolgorde van de winkel | ✅ |
| 0.4.9 | Flutter-app in het Engels en Duits met taalkeuze | ✅ |
| 0.5.0 | Python-app: volgorde van de Free Packages-lijst, statustabbladen en klikbare tegels | ✅ |
| 0.5.1 | Games die Steam weigert worden overgeslagen tijdens de prestatieronde | ✅ |
| 0.5.2 | Aparte installatieprogramma's voor Python en Flutter, juiste versienummers | ✅ |
| 0.5.3 | Python/Tkinter en Flutter/Dart worden twee aparte programma's | ✅ |
| 0.5.4 | De hele bibliotheek wordt weer gevonden (Steams nieuwe opgesplitste appinfo-cache) | ✅ |
| 0.5.5 | Speeltijdvolgorde (minste resterende tijd eerst) en een betrouwbare stop bij het doel | ✅ |
| 0.5.6 | Eén lijst in startvolgorde, prestatietabbladen, Flutter Portable als één EXE | ✅ |
| 0.5.7 | 📱 Afstandsbediening via de telefoon voor beide programma's | ✅ |
| 0.5.8 | Combo-Setup voor beide programma's; elke Setup is ook de updater | ✅ |
| 0.5.9 | Een zoekveld in elke tabelkolom | ✅ |
| 0.6.0 | Steams echte limiet voor gratis licenties, HTTP 403-fix, alle 84 resultaatcodes | ✅ |
| 0.6.1 | Draagbare versies voor Linux (AppImage) en macOS (ZIP) | ✅ |
| 0.6.2 | Eigen games uit het Steam-account, controle vóór het toevoegen, filters voor genegeerd/verlanglijst | ✅ |
| 0.6.3 | Beschermde prestaties worden overgeslagen, bescherming van terugbetaling | ✅ |
| 0.6.4 | Steam-inlogcookies in Windows Referentiebeheer | ✅ |
| 0.6.5 | 📱 Telefoonapp voor Android en iPhone | ✅ |
| 0.6.6 | Free Packages: alleen weggevers, demo's echt uit | ✅ |
| 0.6.7 | Prestatieweergave per game: losse prestaties ontgrendelen of vergrendelen | ✅ |
| 0.6.8 | Natuurlijk ontgrendelen: de meest voorkomende eerst, willekeurige pauzes | ✅ |
| 0.6.9 | Wachtermodus: claimt tijdelijke weggevers automatisch | ✅ |
| 0.7.0 | Gratis licenties opruimen | ✅ |
| 0.7.1 | Ruilkaarten farmen | ✅ |
| 0.7.2 | Idlen pauzeert terwijl je zelf speelt | ✅ |
| 0.7.3 | Gebruikt Steams eigen steamclient64.dll | ✅ |
| 0.7.4 | Veel Steam-sleutels tegelijk inwisselen | ✅ |
| 0.7.5 | Verlanglijst en aanbiedingsalarm | ✅ |
| 0.7.6 | Schijfruimte en installaties | ✅ |
| 0.7.7 | Versleutelde afstandsbediening (TLS met certificaat-pinning) | ✅ |
| 0.7.8 | Beheer van opgeslagen spellen | ✅ |
| 0.7.9 | Lopende games tonen de huidige ronde niet meer dubbel | ✅ |
| 0.8.0 | Optioneel opruimen van de bibliotheek, slimmer opruimen van gratis licenties | ✅ |
| 0.8.1 | Slimmere meertraps schatting van de resterende tijd die je ritme leert | ✅ |
| 0.8.2 | Certificaten uit beproefde bibliotheken (geen eigen cryptografie) | ✅ |
| 0.8.3 | Idle-doel „prijs per uur" | ✅ |
| 0.8.4 | Gecontroleerde updates, veiligere afstandsbediening, codescan nagekeken | ✅ |
| 0.8.5 | Statistiekendashboard met accountwaarde | ✅ |
| 0.8.6 | Communitynormen, sjablonen en een wiki in 17 talen | ✅ |
| 0.8.7 | Volledige wiki: 12 pagina's in 17 talen | ✅ |
| 0.8.8 | Wiki voorlopig teruggetrokken | ✅ |
| 0.8.9 | Free Packages gaan door na een internetstoring | ✅ |
| 0.9.0 | Volledige wiki: 12 pagina's in 17 talen | ✅ |
| 0.9.1 | Automatisch starten met de pc, hervatten na herstart, offline-alarm op de telefoon | ✅ |
| 0.9.2 | DLC en mods zonder hun basisgame worden herkend | ✅ |
| 0.9.3 | Gratis basisgames eerst, betaalde games overgeslagen, „Overgeslagen opnieuw proberen" gerepareerd | ✅ |
| 0.9.4 | Beschermde prestaties opnieuw proberen, herlaaddialoog voor Free Packages | ✅ |
| 0.9.5 | Free Packages-cache leesbaar opgeslagen (één regel per item) | ✅ |
| 0.9.6 | Beschermde prestaties opnieuw proberen via een menu op een eigen tabblad | ✅ |
| 0.9.7 | Eerlijke tellers tijdens het zoeken, dialogen openen boven het appvenster | ✅ |
| 0.9.8 | Een duidelijke reden voor elke winkelpagina zonder gratis licentie | ✅ |
| 0.9.9 | Setup sluit eerst het draaiende programma, behoudt de bureaubladsnelkoppeling, Design Alpha-uiterlijk | ✅ |
| 1.0.0 | Early Access wordt herkend, Steam beslist over de activeringslimiet | ✅ |
| 1.0.1 | Design Alpha-Setup toont een live lijst van gekopieerde bestanden | ✅ |
| 1.0.2 | Crashbestendig opslaan in beide apps, releaseblokkade | ✅ |
| 1.0.3 | Pakketten worden toegevoegd in de volgorde die de lijst toont | ✅ |
| 1.0.4 | Elke release bouwt precies de commit die hem startte | ✅ |
| 1.0.5 | Geen valse „sessie verlopen" meer bij Steams limiet | ✅ |
| 1.0.6 | Instellingenpagina in maximaal drie kolommen op brede schermen | ✅ |
| 1.0.7 | Totale resterende tijd voor alle drie de modi | ✅ |
| 1.0.8 | Gecombineerd doel, het doel live wijzigen tijdens een ronde | ✅ |
| 1.0.9 | Prestatietelling zoals op het Steam-profiel (uitschakelbaar) | ✅ |
| 1.1.0 | 🤖 AI-assistenten (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … kunnen het programma lezen en (optioneel) bedienen | ✅ |
| 1.1.1 | „Claude Desktop verbinden" vindt de nieuwe Claude-gegevensmap | ✅ |
| 1.1.2 | Blijft naast de klok draaien (systeemvakpictogram met overzicht), onthoudt het venster | ✅ |
| 1.1.3 | Steam-profielcontrole uitgelegd in de instellingen en opnieuw te starten; profielgetal gecorrigeerd | ✅ |
| 1.1.4 | Roadmap weer volledig, elke release wordt een GitHub-deployment | ✅ |
| 1.1.5 | Windows-.exe met eigen bootloader en bestandsdetails (uitgever Rheinwolf), minder vals alarm van Defender | ✅ |
| 1.1.6 | Elke release krijgt ook zijn package; oude releases vastgelegd als deployments | ✅ |
| 1.1.7 | Elk JSON-bestand leesbaar en gesorteerd A–Z / 0–∞, nieuwe items op hun plek | ✅ |
| 1.1.8 | Native Windows ARM64-downloads voor beide programma's (Steam-worker blijft x64) | ✅ |
| 1.1.9 | De hele Steam-catalogus cachen (bijwerken / opnieuw opbouwen) en een eigen cachemap | ✅ |
| 1.2.0 | Catalogus indexeert elke app (demo's, DLC, mods …) met winkelgegevens en statistiekvenster | ✅ |
| 1.2.1 | Eén gezamenlijk logboek: gedeelde wijzigingen één keer | ✅ |
| 1.2.2 | Koppeling versleuteld met Windows, eenmalige codes, pc wordt teruggevonden, eigen TOTP-wachtwoord, startscherm van de app | ✅ |
| 1.2.3 | Flutter-fix: versleutelen van oude instellingen blokkeert config.json niet meer | ✅ |
| 1.2.4 | Eén geanimeerde Windows-Setup voor beide programma's (x64/ARM64), losse bestanden in één ZIP | ✅ |
| 1.2.5 | Update in seconden zonder installer: download op de achtergrond, één klik, lopende games gaan door | ✅ |
| 1.2.6 | Flutter-programma op Linux en macOS, één Setup voor Linux (.run) en één voor macOS (.dmg) | ✅ |
| 1.2.7 | Steam-aanmelding overleeft updates, aanmeldvenster sluiten laat de knop niet meer hangen | ✅ |
| 1.2.8 | Steam-profielcontrole omvat weer de hele catalogus (aantallen eerst, 429 remt af) | ✅ |
| 1.2.9 | Steams eigen steamclient64.dll is overal de standaard (game-DLL = debugoptie) | ✅ |
| 1.3.0 | Elke deployment noemt zijn versie, geen gaten meer | ✅ |
| 1.3.1 | Alle caches in één SQLite-bestand (steam_cache.db), cachebeheer in de instellingen | ✅ |
| 1.3.2 | Volledige Windows-release van 1.3.1 (Flutter-tests ook op Windows) | ✅ |
| 1.3.3 | Altijd de nieuwste SQLite in beide programma’s, versie in het cachebeheer | ✅ |
| 1.3.4 | Cachebeheer live en correct, Free Packages-cache met alle soorten | ✅ |
| 1.3.5 | Voorbeeld-Windows-setup voor elke pull request (testen vóór de release) | ✅ |
| 1.3.6 | AES-256-versleuteling van alle geheimen op elk systeem + verhuispakket (Argon2id) | ✅ |
| 1.3.7 | Statistieken- & prestatie-editor (waarden wijzigen zoals SAM/SGI, back-ups, 20 opties) | ✅ |
| 1.3.8 | Idle-schema's: wanneer elke functie mag draaien (regels, per functie, periode) | ✅ |
| 1.3.9 | Savegame-locaties buiten Steam Cloud uit de Ludusavi-database | ✅ |
| 1.4.0 | Python-interface in 17 talen, volgt de systeemtaal | ✅ |
| 1.4.1 | Savegame-editor (JSON/INI/XML/plist/SQLite/register/hex, back-up vóór elke wijziging, 22 opties) | ✅ |
| 1.4.2 | Native iPhone-app met Liquid Glass (iOS 26), nieuwe app-iconen, 26 ontwerpopties | ✅ |
| 1.4.3 | Flutter-interface in 17 talen, volgt de systeemtaal | ✅ |
| 1.4.4 | Fix: Python-venster bevroor bij "Naar updates zoeken" | ✅ |
| 1.4.5 | Fix: Free Packages toont geen niet-uitgebrachte ("Binnenkort") games meer | ✅ |
| 1.4.6 | Cache & Steam-catalogus op één plek, profielcontrole begint niet meer opnieuw bij de bibliotheek | ✅ |
| 1.4.7 | Eigen tabblad Savegames: hele bibliotheek doorzoeken, savegames met één klik bewerken, back-uppen of openen; rechtsklik → Savegame bewerken | ✅ |
| 1.4.8 | Fix: muiswiel scrolde ook het venster achter een dialoog | ✅ |
| 1.4.9 | Tabblad Store zoeken: hele Steam-catalogus, filters, voorinstellingen, eigen games verbergen | ✅ |
| 1.5.0 | Updatevenster toont gezamenlijke wijzigingen; update met één klik bij installatie voor alle gebruikers | ✅ |
| 1.5.1 | Free Packages: fijnfilter op beoordeling, tags en taal, playtests, pauze terwijl je speelt | ✅ |
| 1.5.2 | Idlen pauzeert terwijl je op een ander apparaat speelt (bijv. Steam Deck) | ✅ |
| 1.5.3 | Collecties vullen zichzelf met regels (demo's, 100 %, genre, tags, beoordeling …), met voorbeeld en back-up | ✅ |
| 1.5.4 | Ontgrendeltempo als bij echt spelen: volgorde en pauzes uit wereldwijde percentages of het openbare profiel van een vriend | ✅ |
| 1.5.5 | Opdrachtregel en servermodus zonder venster, plus een Docker-image met Steam | ✅ |
| 1.5.6 | AI-assistenten ook in het Flutter-programma; echte Claude-plugin in elke release; verbindvenster met lampjes | ✅ |
| 1.5.7 | Savegames in gewone taal, cheatmenu voor 20 games, mods uit hun eigen GitHub-repository (alleen offline games) | ✅ |
| 1.5.8 | Nieuw Python-venster (Qt) met designs, rondlopend licht en vloeiend scrollen; het klassieke venster blijft beschikbaar | ✅ |
| 1.5.9 | Zonder wachtwoord wisselen tussen je eigen Steam-accounts; elk account met eigen lijsten en instellingen | ✅ |
| 1.6.0 | Eén geanimeerde Setup voor Linux: beide programma's, x86_64 en ARM64 in één bestand | ✅ |
| 1.6.1 | Ruilkaarten, inventaris en communitymarkt in één venster: prijzen, waarde in edelstenen, ontbrekende kaarten, verkopen alleen na jouw ja | ✅ |
| 1.6.2 | Hulp voor Steam-evenementen: wat de uitverkoop gratis geeft, wat nog openstaat, data en herinneringen; ontdekkingslijst op verzoek | ✅ |
| 1.6.3 | Screenshots beheren (back-up, terugzetten, exporteren, toevoegen) en Workshop-bestanden, ook resten van verwijderde spellen | ✅ |
| 1.6.4 | Idle-doel “zo lang als nodig is om het spel uit te spelen” (IGDB of eigen tijden) met kolom in de bibliotheek | ✅ |
| 1.6.5 | Snelste 100 % in je bibliotheek, gids zoeken voor elke achievement, grafiek van je ontgrendelingen | ✅ |
| 1.6.6 | Vrije achievement-plekken voor speeltijd gebruiken | ✅ |
| 1.6.7 | Flutter-programma: direct na een update bruikbaar, lopende games blijven zichtbaar, venster opent op de juiste monitor | ✅ |
| 1.6.8 | Ontbrekende spelafbeeldingen van Steam en SteamGridDB, afbeeldingen in de Python-bibliotheeklijst | ✅ |
| 1.6.9 | Steam-familie: geleende spellen met hun eigenaar en voorzichtige regels voor het idlen | ✅ |
| 1.7.0 | Alle nieuwe functies samen getest: gedeelde plekken, kleine vensters en Duitse restteksten opgelost | ✅ |
| 1.7.1 | Updatevenster met het hele wijzigingslogboek in jouw taal; onvoltooide releases worden overgeslagen | ✅ |
| 1.7.2 | Nieuw venster: vloeiend scrollen, filters zonder wachten, afbeeldingen vooraf geladen; spellen blijven draaien bij een vensterwissel | ✅ |
| 1.7.3 | De Setup werkt bij terwijl games draaien | ✅ |
| 1.7.4 | Desgewenst de afbeeldingen van de hele Steam-winkel vooraf: grootte eerst gemeten, pauzeren en verdergaan | ✅ |
| 1.7.5 | Spellen zonder licentie gelden als gecontroleerd in plaats van eeuwig open te blijven | ✅ |
| 1.7.6 | Regelnummers links in elke spellenlijst, alleen als houvast bij het scrollen | ✅ |
| 1.7.7 | Automatische updates: uit, alleen downloaden of vanzelf installeren, met je eigen zoektijden en zonder vraag van Windows | ✅ |
| 1.7.8 | Winkelafbeeldingen laden weer nadat Steam zijn afbeeldingsserver verhuisde, en fouten noemen de echte reden | ✅ |
| 1.7.9 | Het nieuwe venster is gesorteerd en compact: eigen menu-items, gecentreerde instellingen, zoom voor lijsten en venster | ✅ |
| 1.8.0 | Automatische updates wachten niet meer op Free Packages, dat daarna verdergaat waar het was | ✅ |
| 1.8.1 | Free Packages gaat na een update ook verder als de Steam-aanmelding niet is opgeslagen | ✅ |
| 1.8.2 | Speeltijd wordt één keer geteld: juiste uren na een update, stop of pauze | ✅ |
| 1.8.3 | Alle mappen in één overzicht: elk naar een eigen plek, veilig gekopieerd en vergeleken | ✅ |
| 1.8.4 | Nieuwe gratis pakketten komen live uit Steams lijst met wijzigingen en staan vooraan in de rij | ✅ |
| 1.8.5 | Updates kunnen zich via push melden in plaats van gezocht te worden; het vaste zoektijdstip is weg | ✅ |
| 1.8.6 | Na een update komt het venster gemaximaliseerd en op zijn monitor terug, ook als het geminimaliseerd was | ✅ |
| 1.8.7 | Het pictogram naast de klok staat er zolang het programma draait | ✅ |
| 1.8.8 | Pushberichten naar de telefoon, ook als de app dicht is, plus een alarm als de pc stilvalt | ✅ |
| 1.8.9 | Kaartenmarkt: hoogste kooporder, nieuwe prijzen voor eigen aanbiedingen, boosterpakketten maken en openen, community-aanmelding hersteld | ✅ |
| 1.9.0 | Uitspeeltijd, Steam Deck en ProtonDB in de winkelzoekfunctie en de collectieregels, sjablonen “Gemeesterd” en “Gestopt” | ✅ |
| 1.9.1 | Badges tonen welke ontbrekende kaarten de bot van SteamCardExchange op voorraad heeft, met link (er worden geen ruilaanbiedingen verstuurd) | ✅ |
| 1.9.2 | Steam Deck: een Decky-plugin toont de idle-status in de Spelmodus en start of stopt de pc | ✅ |
| 1.9.3 | Inventaris als hoofdpagina: filteren, beschermen en alles verkopen wat je nooit gebruikt | ✅ |
| 1.9.4 | Struikeldraad: de app merkt zelf als Steam geen speeltijd bijtelt of andere uren toont | ✅ |
| 1.9.5 | Ranglijstjager op de statistiekpagina: totale speeltijd, live aftellen tot het volgende doel, eigen rangtitel | ✅ |
| 1.9.6 | Elke ochtend een rapport op je telefoon: uren, nieuwe gratis games, prestaties en fouten sinds gisteren | ✅ |
| 1.9.7 | Eén knop stopt alles, een tweede sluit ook het programma echt af | ✅ |
| 1.9.8 | Jaaroverzicht: het personeelsdossier van je pc met uren, diensten en getuigschrift, alleen uit vastgelegde gegevens | ✅ |
| 1.9.9 | Melding als je zelf een 33e spel start; een idle-spel kan plaats maken | ✅ |
| 2.0.0 | Steam-aanmelding vernieuwt zich op tijd; verloopt ze toch, dan wacht alleen Free Packages | ✅ |
| 2.0.1 | Ranglijstjager ook in het klassieke venster, overal dezelfde totale speeltijd, de Steam-limiet uitgelegd in jouw taal | ✅ |
| 2.0.2 | Veel minder geheugen: de Steam-catalogus staat nog maar één keer in het RAM, of alleen het actieve deel | ✅ |
| 2.0.3 | Bij Steam aanmelden vanaf de telefoon: één tik opent de Steam-app, Free Packages gaat verder | ✅ |
| 2.0.4 | Snellere start van het Python-programma: eerst venster, overzicht en lopende spellen, de rest één voor één | ✅ |
| 2.0.5 | iPhone-app: elke kaart en elk spel opent een pagina, iOS 27-ontwerp, live-activiteit, widgets, Siri; dezelfde pagina's op Android | ✅ |
| 2.0.6 | iPhone-app heet nu *Idle Remote*, demo zonder pc, voorbereid op TestFlight en AltStore PAL | ✅ |
| 2.0.7 | Soepel nieuw venster van het Python-programma: thema’s, pagina’s en lijsten reageren meteen, actieve games zijn groen | ✅ |
| 2.0.8 | Playlists met maximaal 32 favoriete games die draaien tot je ze stopt, en een modus voor alleen betaalde games | ✅ |
| 2.0.9 | Pc-verlichting (RGB): toetsenbord, muis en ventilatoren tonen het rondlopende licht van het venster | ✅ |
| 2.1.0 | Speeltijdlijst met de tabbladen Alle, Open, Klaar en Overgeslagen, altijd live | ✅ |
| 2.1.1 | Winkelzoeker voor goedkope gamepakketten met de prijs per nieuwe game; aangevinkte games gaan samen in het Steam-winkelwagentje | ✅ |
| 2.1.2 | Steam Ladder in de ranglijstjager: je plaats in de wereld, de regio en het land, en wie je als volgende inhaalt | ✅ |
| 2.1.3 | Mappen verplaatsen: de balk loopt steeds mee; vensters openen waar het programma is; volledige wijzigingen offline | ✅ |
| 2.1.4 | Eén opslag met afbeeldingen voor alle vensters; games, verlanglijst, inventaris en prijzen direct na de start zichtbaar; alle caches in één tabel | ✅ |
| 2.1.5 | Oude gegevensmap verbinden na een nieuwe Windows: herkend en samengevoegd, niets wordt overschreven | ✅ |
| 2.1.6 | Telefoonbediening onderweg zonder VPN: via een postbus in je eigen gratis Cloudflare-account; Tailscale blijft als optie met stap-voor-staphulp | ✅ |
| 2.1.7 | Idle-spellen maken vanzelf plaats als je een spel start, het blijven er 32; geen 33 spellen na een update | ✅ |
| 2.1.8 | Prestaties worden tijdens een run één keer geteld; speeltijd en statusregel volgen de open weergave; het klassieke venster tekent zonder haperen | ✅ |
| 2.1.9 | Pakketcatalogus: elk pakket op Steam in de cachedatabase, bijgehouden door de wijzigingenlijst van Steam | ✅ |
| 2.2.0 | Wijzigingenlogboek: onvoltooide versies zijn gemarkeerd en elke oudere versie is terug te halen | ✅ |
| 2.2.1 | Tabel op het tabblad Prestaties: bibliotheek, gratis pakketten en alle spellen op Steam, met wat het Steam-profiel telt | ✅ |
| 2.2.2 | Afstandsbediening: de adreslijst legt Cloudflare uit en toont of het is ingesteld | ✅ |
| 2.2.3 | Afstandsbediening: één kaart voor thuis en onderweg, een vast adres en de weg die in gebruik is | ✅ |
| 2.2.4 | Telefoon-app: opent meteen met de hoofd-pc, overzicht uitschakelbaar, verbindingsweg zichtbaar | ✅ |
| 2.2.5 | Nieuwe README: Badges, app-pictogram en afbeeldingen | ✅ |
| 2.2.6 | Telefoon-app: pingknop met de milliseconden naar de pc en terug, wijzigingen via een tik op de app-versie | ✅ |
| 2.2.7 | Gedeelde plaatsen: het spel dat het verst van zijn doel is pauzeert, een bijna klaar spel wacht niet meer na een herstart | ✅ |
| 2.2.8 | Eén venster voor het pc-programma, dat met Qt; het klassieke venster en het Flutter-programma voor de pc krijgen een afscheidsrelease | ✅ |
| 2.2.9 | Eén programma voor de pc, deel 1: Het Flutter-programma wordt niet meer gebouwd | ✅ |
| 2.3.0 | Eén programma voor de pc, deel 2: Broncode verwijderd | ✅ |
| 2.3.1 | Eén programma voor de pc, deel 3: De rest is verwijderd | ✅ |
| 2.3.2 | Eén programma voor de pc: het Flutter-programma zit er niet meer bij, de telefoon-apps blijven | ✅ |
| 2.3.3 | Pinggeschiedenis: elke meting wordt op de pc bewaard, in beide richtingen, en in de telefoon-app getoond | ✅ |
| 2.3.4 | Nieuwe afbeeldingen in de README: Eén programma voor de pc | ✅ |
| 2.3.5 | Updates goed zichtbaar: knoppen in de titelbalk, Windows-melding met aftelbalk en een kaart zolang het venster weg is | ✅ |
| 2.3.6 | Fouten uit het dagelijks gebruik: bestanden in gebruik, spellen die Steam weigert en de aanmelding bij de markt | ✅ |
| 2.3.7 | Meldingen rechtstreeks uit de telefoonapp, zonder ntfy: meteen op Android, voorbereid voor de iPhone | ✅ |
| 2.3.8 | Inventaris blijvend bewaard: inhoud, prijzen, prijsverloop en als je wilt de hele Steam-markt | ✅ |
| 2.3.9 | Het venster loopt niet meer vast bij het openen van de wijzigingenlijst | ✅ |
| 2.4.0 | Verloop per item in de inventaris: hoeveel je had, wat het kostte en wanneer | ✅ |
| 2.4.1 | Er zijn nog maar twee namen: desktop-app en telefoon-app | ✅ |
| 2.4.2 | Het venster loopt niet meer vast tijdens het laden van de inventaris; de Steam-markt zegt waarop hij wacht | ✅ |
| 2.4.3 | Alle cache-instellingen van de hele app staan gesorteerd op één plek in de instellingen | ✅ |
| 2.4.4 | Als je wilt het prijsverloop van elk voorwerp op de Steam-markt, en aparte intervallen voor je eigen voorwerpen en de hele markt | ✅ |
| 2.4.5 | Achievements van een ontbrekende DLC houden de run niet meer op, en het programma toont welke DLC de rest bevat en wat die kost | ✅ |
| 2.4.6 | Free Packages zoekt bij elke game de gratis DLC's en voegt ze er meteen achteraan toe | ✅ |
| 2.4.7 | Free Packages telt weer goed: geen pakketten meer die “nog niet geladen” heten maar al in de lijst staan | ✅ |
| 2.4.8 | Telefoonapp: het log als mini-terminal | ✅ |
| 2.4.9 | Ranglijstjager: alleen betaalde games vergelijken, uren live op de iPhone | ✅ |
| 2.5.0 | Android-app: van de grond af opnieuw gebouwd in Pixel-stijl | ✅ |
| 2.5.1 | Internetstoring: de spellen draaien door, daarna vergelijkt de app met Steam, en een infobord op de telefoon toont het resultaat | ✅ |
| 2.5.2 | De Android-app werkt zichzelf bij, direct naast het wijzigingslogboek; de iPhone-app meldt nieuwe versies | ✅ |
| 2.5.3 | Minder haperingen: Free Packages, inventaris en statistieken houden het venster niet meer op | ✅ |
| 2.5.4 | Ontgrendeltempo volgens echte profielen: meerdere profielen, voorbeeld en eigen profiel per spel, rustige nachten | ✅ |
| 2.5.5 | Savegames van spellen die niet van Steam zijn, en veiligere back-ups van savegames in het Windows-register | ✅ |
| 2.5.6 | Bliksemstart: het venster opent zodra het overzicht klaar is, de andere pagina's volgen op een rustig moment | ✅ |
| 2.5.7 | Telefoons beheren: lijst van alle gekoppelde telefoons, rechten per telefoon (alleen kijken, bedienen, beheerder), apart afmelden | ✅ |
| 2.5.8 | Messenger tussen de pc en de telefoons: losse chats en groepen, end-to-end versleuteld | ✅ |
| 2.5.9 | Sets met achievements met balken en een eigen doel; ontgrendelen met de hand slaat het onbereikbare over | ✅ |
| 2.6.0 | Berichten naar Discord, Telegram, Home Assistant of een eigen adres, elk met een eigen keuze aan berichten en een testknop | ✅ |
| 2.6.1 | Een volglijst voor voorwerpen op de Steam-markt met prijsalarm op pc en telefoon | ✅ |
| 2.6.2 | Geen zeldzame crash meer bij het openen of sluiten van het venster | ✅ |
| 2.6.3 | iPhone-app: de messenger werkt in de demo en meldt het als de sleutelhanger dicht is | ✅ |
| 2.6.4 | Toont en meldt gratis games bij Epic, GOG en Prime Gaming, met einddatum en link naar de winkelpagina | ✅ |
| 2.6.5 | Dubbele ruilkaarten één tegen één ruilen met vrienden | ✅ |
| 2.6.6 | Zelfvernietigingsmodus: de hele bibliotheek tegelijk | ✅ |
| 2.6.7 | Opgelost: Verkeerde koppen in de instellingen | ✅ |
| 2.6.8 | Jaaroverzicht met een pagina Steam Replay: de cijfers van Steam naast die van de app | ✅ |
| 2.6.9 | Opgelost: Zelfvernietigingsmodus op de Mac | ✅ |
| 2.7.0 | Opgelost: Eén vermelding in de taakbalk en het Startmenu van Windows | ✅ |
| 2.7.1 | Opgelost: De Setup geeft niet meer op vanwege een programma dat al gestopt is | ✅ |
| 2.7.2 | Een telefoon vanaf elke plek koppelen, via mobiele data en met een VPN aan | ✅ |
| 2.7.3 | De iPhone toont zijn eigen naam, en de gekozen decimalen gelden overal | ✅ |
| 2.7.4 | Het logboek op de telefoon is live en zo lang als je wilt | ✅ |
| 2.7.5 | Android-app: terug naar een oudere versie, en een nieuwe naam | ✅ |
| 2.7.6 | Totale speeltijd met tot 20 decimalen, opgesplitst tot de attoseconde | ✅ |
| 2.7.7 | Het jaaroverzicht staat nu ook op je telefoon | ✅ |
| 2.7.8 | Een browserextensie toont op de Steam-pagina’s hoe ver een game hier is | ✅ |
| 2.7.9 | De pc blijft wakker tijdens het idlen en kan gaan slapen als alles klaar is | ✅ |
| 2.8.0 | Een dobbelsteen kiest uit je eigen bibliotheek wat je vandaag speelt | ✅ |
| 2.8.1 | Een releasekalender laat zien wanneer de games op je verlanglijst uitkomen | ✅ |
| 2.8.2 | Telefoon-app: Android 7.0 bereikt GitHub weer | ✅ |
| 2.8.3 | Telefoon-app: Het logboek breekt niet meer af tijdens het laden | ✅ |
| 2.8.4 | Ranglijstjager: eenvoudige aftellingen, een tweede doel en het totaal in dagen | ✅ |
| 2.8.5 | Internetstoringen afvinken, later terugkijken en alle IP-adressen zien | ✅ |
| 2.8.6 | Struikeldraad: hoeveel er ontbreekt, waarom, en wat helpt | ✅ |
| 2.8.7 | Telefoon-app: Android-telefoons tonen hun model | ✅ |
| 2.8.8 | Een telefoon kan een andere telefoon koppelen | ✅ |
| 2.8.9 | Telefoonbediening: alles op één overzichtelijke pagina, met één QR-code | ✅ |
| 2.9.0 | Android-app: demo zonder pc, klaar voor Google Play | ✅ |
| 2.9.1 | Installatieassistent: stap voor stap door de belangrijkste instellingen | ✅ |
| 2.9.2 | Ranglijstjager: elke volgende plaats, ook ver onder de top 100 | ✅ |
| 2.9.3 | Telefoon-app: lange waarden drukken de tekst niet meer plat | ✅ |
| 2.9.4 | Telefoonlijst: hoe oud is de beveiligingsupdate van Android? | ✅ |
| 2.9.5 | Messenger: dezelfde instellingen op alle apparaten | ✅ |
| 2.9.6 | Meldingen: één bericht in plaats van 29, en opgeruimde instellingen | ✅ |
| 2.9.7 | Dezelfde instellingen op alle apparaten, niet alleen in de messenger | ✅ |
| 2.9.8 | De instellingen van het programma op de telefoon | ✅ |
| 2.9.9 | Telefoon-app: de demo loopt niet meer door je echte pc heen | ✅ |
| 3.0.0 | Steam Ladder met één tik opnieuw opvragen, op de telefoon en op de pc | ✅ |
| 3.0.1 | Ranglijstjager: plaatsen en uren in één lijst, cijferkaarten bovenaan | ✅ |
| 3.0.2 | Zelfvernietigingsmodus: geïnstalleerde games echt, en geen telefoon mag hem starten | ✅ |
| 3.0.3 | Gratis en betaalde games na elkaar, en jij kiest de eerste lijst | ✅ |
| 3.0.4 | Alle openstaande ruilkaarten in één keer, met een melding zodra er een kaart is | ✅ |
| 3.0.5 | Lijsten in elke modus even groot, en alleen hele rijen | ✅ |
| 3.0.6 | Eén nummer voor elke wijziging en een pagina voor hulp en contact | ✅ |
| 3.0.7 | Een klein feestje als je totale speeltijd een doel bereikt, op de pc en op de telefoon | ✅ |
| 3.0.8 | Inhaalcalculator voor de speeltijdranglijst van een game | ✅ |
| 3.0.9 | Wat idlen aan stroom kost | ✅ |
| 3.1.0 | Android: een widget voor het startscherm | ✅ |
| 3.1.1 | Zeg je pc wat hij moet doen: spraakopdrachten in de telefoon-app | ✅ |
| 3.1.2 | Je speeltijd vergelijken met die van je Steam-vrienden | ✅ |
| 3.1.3 | iPhone: de widget haalt Android in | ✅ |
| 3.1.4 | Android- en iPhone-app op gelijke hoogte | ✅ |
| 3.1.5 | Telefooninstellingen opnieuw geordend, vanaf het begin overal gelijk | ✅ |
| 3.1.6 | Een knop Opslaan in plaats van alles meteen te wijzigen | ✅ |
| 3.1.7 | Speeltijd bestaat uit blokken, op een eigen pagina | ✅ |
| 3.1.8 | Beveiligingsmeldingen gecontroleerd en lekken gedicht | ✅ |
| 3.1.9 | Verbeteringen voor speeltijdplannen en de telefoon-apps | ✅ |
| 3.2.0 | Verloren 100 %: voltooide games die nieuwe achievements kregen | ✅ |
| 3.2.1 | Speeltijd ook op de telefoon met vrienden vergelijken | ✅ |
| 3.2.2 | Losse games in alle lijsten verbergen | ✅ |
| 3.2.3 | Browserextensie: prijs en laagste prijs op winkelpagina's | ✅ |
| 3.2.4 | Nieuws en patchnotes van je eigen games | ✅ |
| 3.2.5 | De hele inventaris verkopen in je eigen tempo | ✅ |
| 3.2.6 | Vergelijk je achievements met die van je Steam-vrienden | ✅ |
| 3.2.7 | Ontbrekende ruilkaarten als één pakket kopen | ✅ |
| 3.2.8 | Verbeteringen voor verkopen, vrienden, nieuws en verborgen games | ✅ |
| 3.2.9 | Onzichtbaar voor vrienden | ✅ |
| 3.3.0 | Betaalde prijzen | ✅ |
| 3.3.1 | Kaartenwacht | ✅ |
| 3.3.2 | Verbeteringen voor kaartenwacht, stoppen en van account wisselen | ✅ |
| 3.3.3 | Wensprijzen voor je verlanglijst | ✅ |
| 3.3.4 | Savegames maken vanzelf een back-up | ✅ |
| 3.3.5 | Je Steam-level en de goedkoopste weg omhoog | ✅ |
| 3.3.6 | Veiligere savegames, verbeteringen voor wensprijzen en Steam-level | ✅ |
| 3.3.7 | De Steam-controle merkt het als Steam iets verandert | ✅ |
| 3.3.8 | Screenshots komen vanzelf in je eigen map terecht | ✅ |
| 3.3.9 | Veiligere kopieën van screenshots en een rustigere Steam-check | ✅ |
| 3.4.0 | Welke games weg kunnen als een schijf vol is | ✅ |
| 3.4.1 | Een dagboek van wat je echt hebt gespeeld | ✅ |
| 3.4.2 | ‘Ruimte maken’ en ‘Speeldagboek’ zeggen hetzelfde, en niets gaat weg zonder vraag | ✅ |
| 3.4.3 | Een prijzenkast met je zeldzaamste prestaties | ✅ |
| 3.4.4 | De stapel der schaamte wegwerken | ✅ |
| 3.4.5 | ‘Prijzenkast’ vult zich zonder de prestatiemodus, en ‘Stapel der schaamte’ kent je echte tempo | ✅ |
| 3.4.6 | De downloads van Steam in één oogopslag | ✅ |
| 3.4.7 | Zien welke van je games niet meer te koop zijn | ✅ |
| 3.4.8 | Idlen komt na een download altijd terug, en ‘Alles stoppen’ bereikt elke vraag aan Steam | ✅ |
| 3.4.9 | Zien welke DLC's je games missen en wat ze kosten | ✅ |
| 3.5.0 | De opstartopties van al je games zien, wijzigen en terughalen | ✅ |
| 3.5.1 | Opstartopties blijven heel, wachtwoorden verborgen en er ontbreekt geen DLC meer | ✅ |
| 3.5.2 | Hoeveel mensen jouw games nu spelen | ✅ |
| 3.5.3 | De savegames in je Steam Cloud bekijken en naar je pc kopiëren | ✅ |
| 3.5.4 | De Steam Cloud wordt echt gekopieerd, en spelersaantallen weten wat normaal is | ✅ |
| 3.5.5 | Je eigen notities, cijfers en status voor elke game | ✅ |
| 3.5.6 | Je games uit andere winkels, vergeleken met Steam | ✅ |
| 3.5.7 | Notities worden nooit overschreven, en geen launcher raakt zijn games kwijt | ✅ |
| 3.5.8 | Programma's die met je games starten en stoppen | ✅ |
| 3.5.9 | Je Workshop-mods in de gaten houden en bewaren | ✅ |
| 3.6.0 | Elke taal is een eigen bestand | ✅ |
| 3.6.1 | Kies je lettertype: 60 inbegrepen, ruim 1.800 andere met één klik | ✅ |
| 3.6.2 | Talen blijven, losgekoppelde mods zijn niet kwijt, programma's starten betrouwbaar | ✅ |
| 3.6.3 | Vijf nieuwe talen: Indonesisch, Vietnamees, Thai, Bengaals en Urdu | ✅ |
| 3.6.4 | Browserextensie: marktwaarden op de pagina's van Steam | ✅ |
| 3.6.5 | Talen en lettertypen hangen alleen nog aan hun mappen | ✅ |
| 3.6.6 | De lettertypedobbelsteen: elke paar minuten, uren, dagen, weken of maanden een ander lettertype | ✅ |
| 3.6.7 | Een spelavond met je Steam-vrienden | ✅ |
| 3.6.8 | Stille updates behouden de snelkoppeling op het bureaublad, een mislukte Setup zegt het | ✅ |
| 3.6.9 | Drie dialecten: Beiers, Nederduits en Zwitserduits | ✅ |
| 3.7.0 | De spelavond kent nieuwe vrienden, de browser vraagt rustig, systemen in een dialect krijgen Duits | ✅ |
| 3.7.1 | De hele telefoonapp in realtime | ✅ |
| 3.7.2 | Beide tijden op de telefoon: voor de huidige games en met alle gratis pakketten | ✅ |
| 3.7.3 | Aanmelden bij Steam met de telefoon werkt weer, met een waarschuwing vooraf | ✅ |

## Community

[Gedragscode](CODE_OF_CONDUCT.md) · [Bijdragen](CONTRIBUTING.md) · [Beveiligingsbeleid](SECURITY.md) · [Codeondertekening](CODE_SIGNING.md) · [Toegankelijkheid](ACCESSIBILITY.md) · [Ondersteuning](SUPPORT.md) · [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/nl-Home)

## Disclaimer

Dit project is alleen bedoeld voor gebruik met **je eigen** Steam-account. Speeltijd laten oplopen en prestaties ontgrendelen kan ingaan tegen de geest van de Steam-abonneeovereenkomst en de regels van afzonderlijke spellen. Gebruik het nooit met spellen die anti-cheatbeveiliging hebben. Gebruik op eigen risico. Dit project is niet verbonden aan Valve Corporation. Steam en het Steam-logo zijn handelsmerken van Valve Corporation.

## Licentie

[MIT](../../../LICENSE) – alleen de Engelse licentietekst is juridisch bindend.

Het kant-en-klare Python-programma bevat ook PySide6 (LGPLv3) en PySide6-Fluent-Widgets (GPLv3) en wordt daarom onder de voorwaarden van de GPLv3 verspreid. De broncode in deze repository blijft MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
