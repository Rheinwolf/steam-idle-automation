# <img src="../../../assets/icon.png" alt="" width="64" align="center"> Steam Idle Automation

> [!IMPORTANT]
> **So is disse App tostannen kamen**
>
> De Kood stammt heel vun en KI (Claude), ik heff keen enkelte Reeg sülvst schreven. De Ideen, de Funkschonen un dat Design kaamt vun mi.
>
> Ik kann nich programmeren, heff aver bannig Spaß doran, disse App to entwickeln un to testen.
>
> Worüm dat ehr gifft? Vele Warktüüch vun disse Oort sünd vör allen Text, Terminal un Konfiguratschoonsdateien. Ik wull en richtig Böversiet, de jeedeen versteiht, mit Feernstüern per Handy un allens, wat dorto höört.
>
> **Hölp is bannig willkamen!** Du hest en Fehler funnen, en Idee oder en betere Formuleren? Ok de Översetten schrifft de KI, Verbetern in dien Spraak hölpt also bannig. Schriev mi op den [Discord-Server](https://discord.gg/tMVYPW7TgJ) oder op een vun de Weeg ünner [Hölp un Kontakt](../de/SUPPORT.md). Ik frei mi över jede Hölp.
>
> **🐞 [Fehler mellen](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) · 💡 [Idee vörslahn](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) · 🌍 [Översetten beter maken](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) · 💬 [Snack anfangen](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general)**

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

> 🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md)
>
> 🗣️ **Dialekten:** [Boarisch](../bar/README.md) · **Plattdüütsch** · [Schwyzerdütsch](../gsw/README.md)

> ℹ️ Dit is en Översetten. Gellen deit de engelsche Faten.

En Warktüüchkasten mit allens in een un mit grafische Böversiet för **dien egen** Steam-Bibliothek: He sammelt Speeltied, schalt Achievements in dien Tempo free (wenn du dat wullt, af Wark ut), haalt Steam-Paketen af, de nix kost, un bringt noch veel mehr Steam-Hölpers mit – ahn dat en Speel würklich start’t, ahn Terminal un ahn Konfiguratschoonsdateien vun Hand to ännern. Dat is een Programm för Windows, macOS (Apple Silicon) un Linux, un wenn du wullt, kummt en Handy-Feernbedenen (Android/iOS) dorto.

> ✅ **Aktuell Release ([GitHub Releases](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)) – Windows x64, macOS Apple Silicon (ARM64), Linux x86_64 & Linux ARM64.** Fardige Paketen för all 4 Plattformen (Windows `.exe` Installer & Portable, macOS ARM64 `.dmg`, Linux `.tar.gz` + `.deb`), kumplett Scan lokal & över de Web-API, Automatik för Speeltied, Achievements (7 Reegfolgen + Live-Ümsorteren) & Free Packages mit Mini-Browser-Login un gemeensam Datenorner `Dokumente/Steam Idle Automation`.

<!-- tour:start -->
## 📸 En Blick rin

<a href="../../../docs/screenshots/nds/playtime.webp"><img src="../../../docs/screenshots/nds/playtime.webp" alt="Speeltied" width="100%"></a>

**Speeltied:** Bet to 30 Spelen loopt togliek. Gröne Regen loopt jüst, de Balken wiest, wo wiet dat noch bet to’t Teel is, un de Kacheln baven seggt di, wannehr allens fardig is.

<table>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/nds/achievements.webp"><img src="../../../docs/screenshots/nds/achievements.webp" alt="De Achievements-Siet" width="100%"></a><br>
<b>Achievements</b><br>
Kiek, wo veel Achievements jeed Speel noch fehlt. Dat Freeschalten is af Wark ut; Tempo un Reegfolg bestimmst du.
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/nds/free-packages.webp"><img src="../../../docs/screenshots/nds/free-packages.webp" alt="De Free-Packages-Siet" width="100%"></a><br>
<b>Free Packages</b><br>
Finnt Steam-Paketen, de nix kost, un haalt se in’n Achtergrund, binnen dat Limit vun Steam. De Filters rechts bestimmt, wat du kriggst.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/nds/statistics.webp"><img src="../../../docs/screenshots/nds/statistics.webp" alt="De Statistiksiet" width="100%"></a><br>
<b>Statistik</b><br>
Dien Speeltied tosamen mit Countdown bet to de nächste Etapp, dien Rang un dat Datum, an dat du ehr so bi tofaat hest.
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/nds/designs.webp"><img src="../../../docs/screenshots/nds/designs.webp" alt="De Designs" width="100%"></a><br>
<b>Designs</b><br>
Teihn fardige Designs oder dien egen Farven. Een Klick langt, dat Finster ännert sik foorts.
</td>
</tr>
</table>

<sub>Klick op en Bild, üm dat groot to sehn. De Spelen un Tallen op de Biller sünd utdacht.</sub>
<!-- tour:end -->

## Een Programm för den PC

Steam Idle Automation is **een Programm** för Windows, macOS un Linux, överall mit datsülve Finster.

| | 🐍 **Steam Idle Automation** |
|---|---|
| Windows | `…-Setup.exe` / `…-Portable.exe` |
| Windows ARM64 | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` |
| macOS | `…-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` |
| Linux | `…-linux-….tar.gz` / `.deb` / `-Portable.AppImage` |
| Ännernprotokoll | [CHANGELOG.md](../de/CHANGELOG.md) · [CHANGELOG-Python.md](../de/CHANGELOG-Python.md) |

Blots de twee Update-Dateien `…-Python-Tkinter-…-Update.zip` hebbt binnen noch den olen Naam, dormit Versionen bet 2.7.0 ehr Update finnt. Tkinter sülvst is siet 2.2.8 weg.

**🧩 Een Setup je System:** Windows `…-Windows-Setup.exe` (animeert, söcht x64 oder ARM64 sülvst ut), Linux `…-Linux-Setup.run` (animeert, söcht x86_64 oder ARM64 sülvst ut, Start mit `sh <Datei>`) un macOS `…-macOS-Setup.dmg`. All enkelten Dateien ut de Tabell baven (Setups, Portables, Paketen) liggt in `…-All-Files.zip` op de Release-Siet.

**🎒 Portable för Linux & Mac:** `…-linux-x86_64-Portable.AppImage` (oder `-arm64-`) is EEN Datei – utföhrbor maken (`chmod +x` oder *Eigenschaften → Ausführen erlauben*) un duppelklicken, nix to installeren. Op den Mac `…-macos-arm64-Portable.zip` utpacken un `SteamIdleAutomation.app` starten (bi’t eerste Mal: Rechtsklick → **Öffnen**, wiel se nich vun Apple signeert is).

Dat Programm söcht sülvst na Updates. Siet 1.2.5 frischt dat sik in Sekunnen ahn Setup op: Dat laadt `…-Update.zip` in’n Achtergrund, un **⟳ Nu opfrischen** tuuscht se in, wieldes Spelen, de loopt, wiederloopt.

**Dat Flutter-Programm för den PC warrt nich mehr wiedermaakt:** Sien letzte Version is v2.2.8 un blifft op [en egen Siet](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8) to hebben. En installeerte Kopie löppt wieder, kriggt aver keen Updates mehr. Instellungen un Vörankamen sünd gemeensam: Installeer dat Programm ut dit Release un maak eenfach wieder. De Handy-Apps blievt un kaamt mit jeed Release.

## Wat dat kann

- Laadt dien kumplette Steam-Bibliothek över de Steam Web API (`IPlayerService/GetOwnedGames`) un ok ut dien lokalen Steam-Client-Cache (`appinfo.vdf`, `packageinfo.vdf`, `localconfig.vdf`) – ok mit Lizenzen för ümsünst, de nie oder meist nie speelt worrn sünd, Apps un Warktüüch, de de Web API weglett.
- Start’t je Speel en Achtergrundprozess, den een nich süht. De mellt sik över `steam_api64.dll` (Steamworks Flat API per `ctypes`) mit de AppID vun dat Speel bi Steam an, so dat Steam dat Speel as „löppt“ wiest un Speeltied tellt.
- **Wenn du dat wullt:** schalt Achievements vun en Speel free (**af Wark ut**) – instellen kannst du, wo veel hööchstens je Speel un wo veel Sekunnen dortwüschen liggt.
- Lett jeed Speel so lang lopen, as du instellst (Standard: 12 Stünnen), un beennt dat denn suver.
- Bet to 30 Spelen togliek (Steam-Limit: 32), to’n Instellen.
- Överspringt Spelen, de al fardig sünd (wat schafft is, warrt spiekert, du kannst also afbreken un later wiedermaken), Spelen över en Speeltiedgrenz un en Utsluutlist (af Wark Multiplayer-/Anti-Cheat-Spelen as CS2, Dota 2, TF2, PUBG, Apex Legends, Rust, Rainbow Six Siege un GTA V).
- **🎁 Free Packages:** Dörsöcht Steam-Paketen, de nix kost, mit naue Filters (**ALL Paketen**, **All ahn Demos**, **Ahn Demos + Achievements**, egen Typ-/Feature-Filters oder inföögte **SteamDB**-SubID-Listen), föögt Paketen in’n Achtergrund to un tellt dorbi dat Aktiverenslimit vun Steam mit (so bi 30 je 90 Minuten, to’n Instellen) (ahn Browser-Tab-Paus) un reckt jeed nieg Speel foorts an de Listen vun Speeltied un Achievements wieder (de startst du sülvst in ehr Tabs).
- Rüümt bi Spelen, de nich installeert sünd, automaatsch leddige `steamapps/shadercache/<AppID>`-Orners un Registry-Indrääg op, de nüms mehr höört (ahn Spelen antofaten, de würklich installeert sünd), ok mit de Een-Klick-Knööp **Steam-Resten nu oprümen** un **Steam nieg starten**.
- Live-Log-Finster, Statusreeg, Instellungen in `config.json`, Start per Duppelklick op `start.bat`.

## Wat du bruukst

- Windows 10 oder 11 (64-Bit)
- De Steam-Client, start’t un anmellt *(to’n Idlen un Achievements-Freeschalten jümmer nödig; dien Steam-Passwoort oder Steam Guard warrt nie bruukt)*
- *(Wenn du wullt, anraadt för de nausten Tallen)* En Steam-Web-API-Key un dien SteamID64 – kiek na den Vergliek ünnen
- *(Blots, wenn du ut den Bornkood statts per `.exe` startst)* [Python 3.10 oder nieger](https://www.python.org/downloads/) (bi’t Installeren **„Add python.exe to PATH“** anhaken)
- `steam_api64.dll` warrt **automaatsch** in dien installeerte Steam-Spelen funnen (wenn nödig, kannst du se jümmer noch vun Hand blangen dat Programm koperen; se is **nich** in dit Repository, wiel se Valve höört)

## Lokaal-Modus (ahn API-Key) vs. Steam Web API-Key

| Punkt | ⚡ Blots lokale Steam-Client (ahn Key) | ✔ Steam Web API-Key + lokale Cache *(anraadt)* |
|---|---|---|
| **Inrichten** | Keen – start’t foorts, finnt dat Konto automaatsch ut `loginusers.vdf` | Key för ümsünst ünner <https://steamcommunity.com/dev/apikey> (keen inschränkt Konto) |
| **Privaat Steam-Profil** | ✅ Geiht ok mit private Speeldetails | ❌ Bruukt *Spieldetails → Öffentlich* |
| **Bibliothek** | All Spelen, Lizenzen för ümsünst, Apps & Tools ut den lokalen Cache (`packageinfo.vdf` / `appinfo.vdf`) | Kumplette Web API + lokale Cache tosamen (keen Titel fehlt) |
| **Wo nau de Speeltied is** | Lokale Speeltieden op **dissen PC** (`localconfig.vdf`) | ✅ Echte **Cloud-Speeltieden** över all PCs / Steam Deck |
| **Achievement-Stand vörut** | Blots för Spelen in’n lokalen `appcache/stats/*.bin`-Cache (annere wiest `?`) | ✅ Nau `freigeschaltet / gesamt` för **all** Spelen (~3 Sek.), överspringt 100-%-Spelen foorts |
| **Idlen & Freeschalten** | ✅ 100 % liek (över den Steam-Client, de löppt, + `steam_api64.dll`) | ✅ 100 % liek (över den Steam-Client, de löppt, + `steam_api64.dll`) |

## Installeren (Schritt för Schritt)

1. **Daalladen:** Maak [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) op un söök een vun de twee Oorden ut:
   - **Windows-Programm:** `SteamIdleAutomation-v…-Setup.exe` (Installer) oder `…-Portable.exe` (een enkelte Datei), oder
   - **Bornkood-ZIP** – utpacken un `start.bat` mit Python starten.
   *(Af Wark deelt sik all Oorden `Dokumente\Steam Idle Automation` för Instellungen un Vörankamen – ünner **Instellungen** kannst du jümmer op Programmorner/Portable, `AppData` oder en egen Orner wesseln.)*
2. **Foorts starten (ahn API-Key):** Pass op, dat Steam löppt un anmellt is, un start **Steam Idle Automation** – dien lokale Steam-Bibliothek laadt foorts automaatsch.
3. *(Wenn du wullt, för de nausten Cloud-Tallen)* **API-Key indregen:** Maak <https://steamcommunity.com/dev/apikey> op, mell di an, dreeg `localhost` as Domänennaam in un klick op **Registrieren**. Dreeg den Key ünner **Instellungen** in (de 17-stellige SteamID64 warrt automaatsch funnen oder steiht bi Steam ünner **Kontodetails**) un klick op **Spiekern**.
4. **Loosleggen:** Prööv mit **Test (2 Min.)**, wat Steam dat Speel as lopen wiest, schalt baven twüschen **⏱ Speeltied** un **🏆 Achievements** üm un klick op **▶ Start**. Du kannst dat Finster jümmer tomaken – Spelen, de loopt, warrt suver beennt, un bi’n nächsten Start geiht dat dor wieder, wo du ophöört hest.

## 📱 Handy-Feernbedenen (nieg in 0.5.7)

Stüer dat Programm ut den Browser vun dien Handy – ahn App Store, ahn Konto, ahn Cloud.

1. **An’n PC:** *Instellungen → Handy-Feernbedenen* → anmaken. Dor kummt en QR-Code un en 8-stellige Koppelcode.
2. **An’t Handy (datsülve WLAN):** QR-Code mit de Kamera scannen. Bi’n eersten Start fraagt Windows na de Firewall – *Zugriff zulassen* klicken.
3. **As en App:** iPhone: *Teilen → Zum Home-Bildschirm*; Android: *App installieren*.

Du kriggst de Översicht mit Vörankamen un Resttied, Start/Stopp för ⏱ Speeltied, 🏆 Achievements un 🎁 Free Packages, de Listen mit Söök, enkelte Spelen per Tipp, de Tall vun Spelen togliek, dat Protokoll un Mellen (Speel hett sien Teel tofaat, Paketen toföögt, Loop fardig).

- **Ünnerwegens:** [Tailscale](https://tailscale.com/) op PC un Handy installeren un de Adress nehmen, an de *Tailscale* steiht (100.x.x.x).
- **Sekerheit:** af Wark ut. Jede Anfraag bruukt den Koppelcode, 10 verkehrte Codes sparrt de Adress för een Minuut, *Nieg Code* trennt all Handys. Achievements start’t eerst, wenn du dat an’t Handy bestätigt hest.
- **Verslöteln (nieg in 0.7.7):** De Verbinnen is HTTPS mit en Zertifikat, dat de PC sülvst maakt; de Handy-App pröövt sien Fingerafdruck ut den QR-Code, also kann nüms dortwüschen mitlesen oder sik as PC utgeven. *Nieg Zertifikat*: *nie*, *bi jeden Programmstart* oder *all X Daag/Weken* – koppelte Handys övernehmt dat sülvst. En Browser wohrschaut eenmal je Zertifikat (sülvst maakt); dat is normaal.
- **Entwicklers:** De API för en latere native App steiht in [docs/REMOTE_API.md](../../REMOTE_API.md).

### 📱 Handy-App för Android un iPhone (nieg in 0.6.5)

En echte App statts de Browsersiet – desülven Funkschonen, dorto QR-Scanner, mehrere PCs un Mellen in’n Achtergrund. Een native App je Handy: Kotlin mit Material 3 Expressive vun Google op Android, SwiftUI mit Liquid Glass op dat iPhone (`mobile/`); jeed Release bringt se mit desülve Versionsnummer as dat PC-Programm.

- **Android:** `SteamIdleAutomation-vX.Y.Z-Android.apk` ut dat Release laden, opmaken, eenmal *Unbekannte Apps installieren* verlöven. Updates installeert sik över de ole Version.
- **iPhone:** `SteamIdleAutomation-vX.Y.Z-iOS-unsigned.ipa` laden un mit [Sideloadly](https://sideloadly.io/) un dien egen Apple-ID (ümsünst) installeren. Apple lett so’n Apps 7 Daag lopen; Sideloadly maakt se automaatsch nieg, so lang as dat an’n PC löppt.
- **Koppeln:** an’n PC *Instellungen → Handy-Feernbedenen* anmaken, in de App op *PC tofögen → QR-Code scannen* tippen.
- **Mellen – direkt ut de Handy-App (2.3.7):** De Handy-App höllt ehr egen Lien to’n PC, tohuus direkt un ünnerwegens över dien egen Postfack. Android wiest dorför en lütte stumme Mellen, de du utblennen kannst. Du söchst ut, wat mellt warrt. Echte Push bruukt en Apple-Entwicklerkonto, dat Geld kost, un en Slötel in dien egen Cloudflare-Postfack. Bet dorhen bestimmt iOS, wannehr de App nakieken dröff, en Mellen kann also later kamen.
- **Push-Mellen op’t Handy (1.8.8):** En Speel hett sien Teel tofaat, allens is fardig, dor is wat stoppt worrn, niege Gratis-Paketen sünd dor. De Mellen kummt nu ok ünnerwegens an, ahn dat de Handy-App löppt. Apple verlöövt för Apps, de mit Sideloadly installeert sünd, keen Push. Dorüm kriggt de App *ntfy* (iPhone un Android, ümsünst) de Mellen. Anmaken, den privaten Kanaal eenmal in ntfy indregen, Test schicken.

## 🤖 KI-Assistenten (MCP) (nieg in 1.1.0)

Fraag en KI na dien Idlen, statts di dörch Listen to klicken: *„Wo wiet is mien Bibliothek?“*, *„Wölk 10 Spelen sünd meist fardig?“*, *„Worüm maakt Free Packages Paus?“*, *„Woans geiht dat mit dat Priesteel?“* – un, wenn du dat verlöövst, *„Stopp de Speeltied“*.

Dat Programm snackt **MCP** (Model Context Protocol), den apen Standard, den Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio un veel mehr verstaht. Een Snittsteed för jede KI – keen bruukt en egen.

1. *Instellungen → KI-Assistenten (MCP) → KI-Assistenten verlöven.*
2. Op **Claude verbinnen** → **Verwiedern in Claude opmaken** klicken un in Claude *Installieren* bestätigen. Anner KI-App: **Anner KI-Apps…**, App utsöken un den Text koperen, de dor wiest warrt.
3. Dat Finster wiest dree Lampen; de drüdde warrt gröön, sodraad Claude dor weer. Fraag Claude: *„Wo wiet is mien Steam-Bibliothek?“*

- **Jümmer (blots lesen):** Stand vun all dree Modi mit Resttied · de groten Listen (dusende Spelen) na Naam, Status, Vörankamen, Stünnen oder apen Achievements dörsöken · Statistik vun en List · en Speel överall finnen · dat Protokoll (Geheemnissen rutfiltert) · wat passeert is (Loop fardig, Teel tofaat, Paketen dorto) · dit Handbook in 22 Spraken.
- **Blots mit *Stüern verlöven*:** Speeltied, Achievements un Free Packages starten/stoppen · Bibliothek nieg laden · Spelen togliek · en Speel starten/stoppen. Achievements bruukt dorto dien *Jo* in’n Chat: De KI mutt vörher fragen.
- **Af Wark ut.** Stüern is en tweet, egen Schalter (fraagt eenmal na).
- Luustert **blots op 127.0.0.1** – nix in dien Nettwark oder in’t Internet kummt ran.
- Gifft nie den Steam-Web-API-Slötel, Login-Cookies, den Handy-Code oder sien Geheemnis rut. Protokollregen warrt filtert.
- 📖 [Wiki: KI-Assistenten (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-AI-Assistants) · [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md) · [Claude plugin](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin)

## ⌨️ Befehlsreeg & Server-Modus (nieg in 1.5.5)

Start, stopp un beluer allens per Textbefehl, oder laat dat Programm heel ahn Finster lopen, to’n Bispeel op en Heimserver. Steam mutt dor lopen un anmellt ween. Bruken kann dat blots disse Computer mit dien Brukerkonto.

```bash
steam-idle status
steam-idle start playtime
steam-idle serve playtime
```

- **Docker-Image:** `ghcr.io/rheinwolf/steam-idle-automation:server` mit Steam un en Browserfinster to’n Anmellen. Anmellen musst du di sülvst. Anmellen un Idlen in’n Container sünd noch nich mit en echt Konto test.
- 📖 [Wiki: Befehlsreeg & Server-Modus](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Command-Line-and-Server)

## Fohrplaan

| Version | Wat dorin is | Status |
|---|---|---|
| 0.0.1 | Eerste Commit: dat Repository mit sien README | ✅ |
| 0.0.2 | Projektrahmen, Lizenz, Dokumentatschoon, Översetten | ✅ |
| 0.0.3 | Fix: Release-Workflow för dat SHA-256-Repository | ✅ |
| 0.0.4 | Achtergrund-Worker (`steam_api64.dll` per `ctypes`, mehrere SDK-Versionen, Achievements op Wunsch) | ✅ |
| 0.0.5 | Tkinter-Böversiet, Bibliothek laden, Filters, Töövreeg, Vörankamen-Datei, `start.bat` | ✅ |
| 0.0.6 | Modern düüster Design mit Live-Översicht: Spelen, de loopt, Resttied, Vörankamen-Balken | ✅ |
| 0.0.7 | Teel-Speeltied: jeed Speel löppt blots bet knapp över dat Teel, de körtsten toeerst | ✅ |
| 0.0.8 | Modus „Blots Achievements“: Achievements freeschalten, ahn Speeltied to sammeln | ✅ |
| 0.0.9 | Hele Bibliothek: Lizenzen för ümsünst, installeerte Apps/Warktüüch, egen AppIDs, Filters, Vörankamen över de hele Bibliothek | ✅ |
| 0.1.0 | Kumplette lokale Steam-Bibliothek (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), automaatsche `steam_api64.dll`-Söök, Portable- & Installer-`.exe` | ✅ |
| 0.1.1 | Fix: Kottprööv vun dat Windows-Release in GitHub Actions | ✅ |
| 0.1.2 | Fix: Achievements mit Steam-SDK-1.35–1.49-DLLs (över ISteamClient) | ✅ |
| 0.1.3 | Achievement-Tempo (hööchstens je Speel & Afstand in Sek.) un gemeensam Spiekerplatz to’n Utsöken (`Dokumente\Steam Idle Automation`) | ✅ |
| 0.1.4 | Kumplette Achievements-Översicht (`freigeschaltet / gesamt`, Vörankamen-Balken, apen & fardige Spelen, Live-Updates) | ✅ |
| 0.1.5 | Start-Knoop kennt den Modus vun nu, Vörschau vun dat Achievement-Tempo | ✅ |
| 0.1.6 | Egen `Spiele gleichzeitig` för Achievements (Standard 1), nich afhängig vun de Speeltied | ✅ |
| 0.1.7 | API-Key op Wunsch (Lokaal-Modus foorts + Vergliek vun Vör- un Nadelen, Hybrid-Modus blifft mit Key aktiv) | ✅ |
| 0.1.8 | Automaatsch Oprümen vun Steam-Resten (leddige Shader-Cache & Registry bi Spelen, de nich installeert sünd), Henwies in de Böversiet & Steam-Niestart per Klick | ✅ |
| 0.1.9 | **🎁 Free Packages & Automatik-Pipeline:** Naue Söök & Filters (ALL / ahn Demos / Achievements / SteamDB-Import) → Tofögen (50/Stn.-Loop in’n Achtergrund) → Nieg laden → Achievements → Speeltied | ✅ |
| 0.2.0 | **🎁 Free-Packages-Live-Översicht & Sorteren na de meisten Achievements:** Live-Tabell mit 6 Spalten un Grund/Detail, `🏆 Meiste Achievements zuerst`, CookieJar-Fix, Sitzungstest & seker Afköhlen-Erkennen | ✅ |
| 0.2.1 | **🎁 Free Packages ünner Översicht, oprüümte Instellungen & Auto-Test bi’t Afköhlen:** Kumpakte Översicht & Filters as 3. Reiter ünner Översicht (`⏱` / `🏆` / `🎁`), Web-Sitzung & Pipeline in de Instellungen, 60-Sek.-Test to’n Instellen & Niestart vun vörn | ✅ |
| 0.2.2 | **Gemeensam Pool mit 32 Plätz, trennt Start/Stopp, `0 = aus` / Modus ahn Enn & Live-Stream för ALL Free Packages + Cache:** Loopwarken för Speeltied, Achievements & Free Packages, de nich vun’nanner afhangt, mit `32/32`-Wohrschau, Extras-Haken weg, Stream in echte Tied & `free_cache.json` ahn `x/50`-Grenz | ✅ |
| 0.2.3 | **Resttied, de dortolehrt, in all 3 Modi (`eta_stats.json`):** Restduer & Fardig-Tiedpunkt för Speeltied, Achievements & Free Packages (mit groff Schätten to’n Anfang & Anpassen an dien Rhythmus över mehrere Daag, dat jümmer nauer warrt) + Resttied för den Live-Scan | ✅ |
| 0.2.4 | **Virtualiseerte Kumplett-Listen (`VirtualTable`, 60 FPS för 66.000+ Indrääg):** Ole Grenz vun 450 Regen weg – all laadte Free Packages mit `#`-Rangspalt & Live-Regenrebeet to’n Scrollen + virtualiseerte Speeltied-/Achievement-Tabell & `packageinfo.vdf`-Cache | ✅ |
| 0.2.5 | **Automaatsch Opfrischen (bi’n Start & wieldes dat löppt) + Standby-Modus:** Laadt bi’n Start jümmer frisch, frischt wieldes regelmatig op (Standard 3 Min.) un foorts na jeed Afhalen bi Free Packages, un töövt dorna in **⏸ Standby** op niege Spelen, bet du vun Hand stoppst | ✅ |
| 0.2.6 | **Utfallseker 100-%-Free-Packages-Scanner:** Töövt `HTTP 429` automaatsch af mit Live-Countdown & passt sien Tempo an, versöcht dat bi `5xx` / Timeouts / `IncompleteRead` & leddige Twüschensieden vun sülvst nochmal, dormit Scans över 10.000–66.000+ Paketen ahn Afbreken bet 100 % dörchloopt | ✅ |
| 0.2.7 | **Regenmarkeren + Duppelklick op de Steam-Siet, Worker-UTF-8-Fix & 100-%-Scan:** Klick markeert de hele Reeg, Duppelklick (`Enter`) maakt de Steam-Store-Siet op; `cp1252`-Afstört in’n Worker weg; `Released_DESC`-Scan mit faste Reegfolg ahn ~30 % Dubbelte dörch de Relevanz + Sitzungswohrschau, de nix ophöllt | ✅ |
| 0.2.8 | **Inboot Steam-Mini-Browser-Login & automaatsch Niegmaken all 24 Stn. (`steam_login.py`):** Een-Klick-Knoop `🌐 Steam-Login` (Edge/Chrome/Brave) leest & pröövt `sessionid` + `steamLoginSecure` automaatsch ahn F12-DevTools + liesen Niegmaken all 24 Stn. in’n Achtergrund | ✅ |
| 0.2.9 | **Mini-Browser-Fix för Edge ünner Windows 11:** Brickt nich mehr to fröh af, wenn Edge sik mit sien Compat-Layer sülvst nieg start’t (`--edge-skip-compat-layer-relaunch`), beluert dat Finster direkt per CDP, maakt suver över `Browser.close` to ahn ole Prozessen un leidt op de Startsiet vun den Steam-Store üm | ✅ |
| 0.3.0 | **Lopen Debug-Protokoll to’n Instellen (`debug_log.py`):** 3 Stopen (**Ut** / **Blots Wichtiges** / **Kumplett ALLENS** mit `worker --debug`, HTTP/CDP/Pool/Crash-Hooks) in een lopen `steam_idle.log` mit leddige Regen as Trenner bi jeden Niestart, automaatsch swatt maakte Geheemnissen & flinke **📜 Protokoll**-Warktüüchreeg | ✅ |
| 0.3.1 | **3×-Auto-Överspringen, dat dat Afköhlen kennt, & anklickbore Detail-List „Utlaten“:** Överspringt enkelte Free Packages, de sik nich inlösen laat oder in dien Region sparrt sünd, automaatsch na 3 bestätigte Aflehnen (mit wesseln Tests bi’t Afköhlen), spiekert all Grünn in `claimed_free.json` un maakt **`X übersprungen ↗`** ünner **Toföögt** anklickbor (Filter, Söök, Steam-Link & **↻ Nochmal versöken**) | ✅ |
| 0.3.2 | **Jümmer to sehn, gröttere & düütlichere Scrollbalkens:** 10 % Hööchd as Minimum (`virtual_table.py`) ok bi 25.000–100.000+ Regen (nie wedder en Streek vun 1 px), breder (~19 px) in staalblauen Steam-Stil mit Greeplienen, fast an de rechte Siet un jümmer en Scrollbalken in’n **📜 Protokoll**-Tab | ✅ |
| 0.3.3 | **Rechtsklick-Menü to’n Överspringen vun Hand:** Rechtsklick op jeed Paket in **🎁 Free Packages** gifft **⏭ Paket utlaten** (oder trüchdreihen), Steam-Link & ID-Kopie – wirkt foorts, ok wieldes dat Afköhlen, un steiht as **👤 Vun Hand utlaten** in **`X übersprungen ↗`** | ✅ |
| 0.3.4 | **Tofalls-Test över de hele List gegen 3+ sparrte Paketen achter’nanner:** Pröövt vör en Afköhlen bi 3× `HTTP 500` bet to 2 frische Tofallspaketen ut den helen Katalog (blifft also ok bi 10+ sparrte Spelen ganz baven nich hangen; Tests bi’t Afköhlen sünd ok tofällig) | ✅ |
| 0.3.5 | Tofallstests, de nich klappt hebbt, springt an ehren olen Platz trüch (keen gröne Regen mehr, de hangen blievt), klorere Tabellenfarven | ✅ |
| 0.3.6 | Achievements-Reegfolg to’n Utsöken (7 Modi + Live-Nieg-Mischen) | ✅ |
| 0.3.7 | Achievements-Tabell is 1:1 de Start-Töövreeg, Rechtsklick „nochmal pröven“ | ✅ |
| 0.3.8 | Stabile Version för all Plattformen: Windows x64, macOS Apple Silicon, Linux x86_64 un ARM64 | ✅ |
| 0.3.9 | Düüster Windows-Titellist, suver Utwahllisten, enkelte Indrääg per Rechtsklick starten/tofögen | ✅ |
| 0.4.0 | Free Packages schufft niege Spelen live in Speeltied un Achievements | ✅ |
| 0.4.1 | Fix: Wenn du en maximeert Finster tomaakst, klickt dat nich mehr in dat Finster dorachter | ✅ |
| 0.4.2 | Niege Utgaav: native Flutter/Dart-Desktop-App | ✅ |
| 0.4.3 | Flutter-Utgaav: all Funkschonen vun de Python-App, dorto Regressionstests | ✅ |
| 0.4.4 | Flutter-Utgaav: all Instellungen, Cover-Cache, kumplett Debug-Protokoll un Windows-Installer | ✅ |
| 0.4.5 | Free Packages: Live-Statistik, Scan-Instellungen foorts vör Oort, 8 Sorterungen | ✅ |
| 0.4.6 | Free-Packages-List heelmaakt: Achievements, Sorteren, Pausengrünn, Naams, AppID un Utwahl | ✅ |
| 0.4.7 | Flutter: Instellungen, de blots spiekert weern, wirkt nu würklich, Sekerheitsfragen, „List wiesen“ un „Sitzung testen“ | ✅ |
| 0.4.8 | Flutter: Rechtsklick-Menüs, kumplette List vun dat, wat översprungen is, Texten to’n Verkloren, egen Datenorner, Reegfolg för den Store-Scan | ✅ |
| 0.4.9 | Flutter-App op Engelsch un Düütsch mit Spraak-Ümschalter | ✅ |
| 0.5.0 | Python-App: Reegfolg vun de Free-Packages-List, Status-Reiter un anklickbore Kacheln | ✅ |
| 0.5.1 | Spelen, de Steam aflehnt, warrt in’n Achievements-Loop översprungen | ✅ |
| 0.5.2 | Enkelte Installers för Python un Flutter, richtige Versionsnummern | ✅ |
| 0.5.3 | Python/Tkinter un Flutter/Dart warrt twee egenstännige Programmen | ✅ |
| 0.5.4 | De hele Bibliothek warrt wedder funnen (de niege opdeelte appinfo-Cache vun Steam) | ✅ |
| 0.5.5 | Speeltied-Reegfolg (wenigste Resttied toeerst) un toverlässig Stopp an’t Teel | ✅ |
| 0.5.6 | Een List in Startreegfolg, Achievements-Reiter, Flutter Portable as een EXE | ✅ |
| 0.5.7 | 📱 Handy-Feernbedenen för beide Programmen | ✅ |
| 0.5.8 | Kombi-Setup för beide Programmen; jeed Setup is ok de Updater | ✅ |
| 0.5.9 | En Söökfeld in jede Tabellenspalt | ✅ |
| 0.6.0 | Dat echte Steam-Limit för Gratis-Lizenzen, HTTP-403-Fix, all 84 Resultaat-Codes | ✅ |
| 0.6.1 | Portable-Versionen för Linux (AppImage) un macOS (ZIP) | ✅ |
| 0.6.2 | Egen Spelen ut dat Steam-Konto, Vörafpröven vör dat Tofögen, Filter för Ignoreren/Wunschlist | ✅ |
| 0.6.3 | Schuulte Achievements warrt översprungen, Schuul för de Trüchgaav | ✅ |
| 0.6.4 | Steam-Login-Cookies in de Windows-Anmeldeinformationsverwaltung | ✅ |
| 0.6.5 | 📱 Handy-App för Android un iPhone | ✅ |
| 0.6.6 | Free Packages: blots Gratis-Akschonen, Demos würklich ut | ✅ |
| 0.6.7 | Achievement-Ansicht je Speel: enkelte Achievements freeschalten oder sparren | ✅ |
| 0.6.8 | Natürlich Freeschalten: de fakensten toeerst, tofällige Pausen | ✅ |
| 0.6.9 | Wächter-Modus: haalt Gratis-Akschonen, de blots korte Tied gellt, automaatsch | ✅ |
| 0.7.0 | Gratis-Lizenzen oprümen | ✅ |
| 0.7.1 | Sammelkoorten farmen | ✅ |
| 0.7.2 | Idlen maakt Paus, wieldes du sülvst speelst | ✅ |
| 0.7.3 | Nimmt de egen steamclient64.dll vun Steam | ✅ |
| 0.7.4 | Vele Steam-Keys op eenmal inlösen | ✅ |
| 0.7.5 | Wunschlist un Anbott-Alarm | ✅ |
| 0.7.6 | Spiekerplatz un Installatschonen | ✅ |
| 0.7.7 | Verslötelte Handy-Feernbedenen (TLS mit Zertifikats-Pinning) | ✅ |
| 0.7.8 | Speelstänn verwalten | ✅ |
| 0.7.9 | Spelen, de loopt, wiest den Loop vun nu nich mehr dubbelt | ✅ |
| 0.8.0 | Oprümen vun de Bibliothek, wenn du dat wullt, un klöker Oprümen vun de Gratis-Lizenzen | ✅ |
| 0.8.1 | Klöker Resttied-Schätten in mehrere Stopen, dat dien Rhythmus lehrt | ✅ |
| 0.8.2 | Zertifikaten ut bewährte Bibliotheken (keen egen Kryptografie) | ✅ |
| 0.8.3 | Idle-Teel „Pries je Stünn“ | ✅ |
| 0.8.4 | Pröövte Updates, sekerere Handy-Feernbedenen, Kood-Scan pröövt | ✅ |
| 0.8.5 | Statistik-Översicht mit Kontoweert | ✅ |
| 0.8.6 | Community-Standards, Vörlagen un en Wiki in 17 Spraken | ✅ |
| 0.8.7 | Kumplett Wiki: 12 Sieden in 17 Spraken | ✅ |
| 0.8.8 | Wiki eerstmal trüchnahmen | ✅ |
| 0.8.9 | Free Packages löppt na en Internet-Utfall wieder | ✅ |
| 0.9.0 | Kumplett Wiki: 12 Sieden in 17 Spraken | ✅ |
| 0.9.1 | Autostart mit den PC, Wiedermaken na en Niestart, Offline-Alarm an’t Handy | ✅ |
| 0.9.2 | DLC un Mods ahn ehr Grundspeel warrt kennt | ✅ |
| 0.9.3 | Grundspelen, de nix kost, toeerst, de, de Geld kost, översprungen, „Översprungen nochmal versöken“ heelmaakt | ✅ |
| 0.9.4 | Schuulte Achievements nochmal versöken, Dialog to’n Nieg-Laden för Free Packages | ✅ |
| 0.9.5 | Free-Packages-Cache so spiekert, dat een em lesen kann (een Indrag je Reeg) | ✅ |
| 0.9.6 | Schuulte Achievements nochmal versöken per Menü in’n egen Reiter | ✅ |
| 0.9.7 | Ehrliche Tellers bi’t Söken, Dialogen gaht över dat App-Finster op | ✅ |
| 0.9.8 | En kloren Grund för jede Store-Siet ahn Gratis-Lizenz | ✅ |
| 0.9.9 | Setup maakt toeerst dat Programm to, dat löppt, behöllt de Desktop-Verknüppen, Design-Alpha-Look | ✅ |
| 1.0.0 | Early Access warrt kennt, Steam bestimmt över dat Aktiverenslimit | ✅ |
| 1.0.1 | Design-Alpha-Setup wiest en Live-List vun de kopeerten Dateien | ✅ |
| 1.0.2 | Afstörtseker Spiekern in beide Apps, Release-Sparr | ✅ |
| 1.0.3 | Paketen warrt in de Reegfolg vun de List toföögt | ✅ |
| 1.0.4 | Jeed Release boot nau den Commit, de dat start’t hett | ✅ |
| 1.0.5 | Keen verkehrt „Sitzung aflopen“ an dat Steam-Limit | ✅ |
| 1.0.6 | Siet mit Instellungen in bet to dree Spalten op brede Billschirmen | ✅ |
| 1.0.7 | Resttied tosamen för all dree Modi | ✅ |
| 1.0.8 | Kombineert Teel, Teel live ännern, wieldes dat löppt | ✅ |
| 1.0.9 | Achievement-Tellen as in’t Steam-Profil (kannst du utmaken) | ✅ |
| 1.1.0 | 🤖 KI-Assistenten (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … köönt dat Programm lesen un (wenn du dat wullt) stüern | ✅ |
| 1.1.1 | „Claude Desktop verbinnen“ finnt den niegen Claude-Datenorner | ✅ |
| 1.1.2 | Löppt blangen de Klock wieder (Tray-Symbol mit Översicht), markt sik dat Finster | ✅ |
| 1.1.3 | Steam-Profil-Pröven in de Instellungen verkloort un nieg to starten; Profil-Tall richtigstellt | ✅ |
| 1.1.4 | Fohrplaan wedder kumplett, jeed Release warrt en GitHub-Deployment | ✅ |
| 1.1.5 | Windows-.exe mit egen Bootloader un Datei-Infos (Hersteller Rheinwolf), weniger Defender-Fehlalarmen | ✅ |
| 1.1.6 | Jeed Release kriggt ok sien Package; ole Releases as Deployments nadragen | ✅ |
| 1.1.7 | Jede JSON-Datei good to lesen un sorteert A–Z / 0–∞, niege Indrääg an ehren Platz | ✅ |
| 1.1.8 | Native Windows-ARM64-Downloads för beide Programmen (Steam-Worker blifft x64) | ✅ |
| 1.1.9 | Helen Steam-Katalog cachen (opfrischen / nieg maken) un egen Cache-Orner | ✅ |
| 1.2.0 | Katalog kennt jede App (Demos, DLC, Mods …) mit Store-Angaven un Statistik-Finster | ✅ |
| 1.2.1 | Een gemeensam Ännernprotokoll: gemeensame Ännern blots eenmal | ✅ |
| 1.2.2 | Handy-Koppeln mit Windows verslötelt, Eenmal-Codes, PC warrt wedderfunnen, egen TOTP-Passwoort, App-Startbildschirm | ✅ |
| 1.2.3 | Flutter-Fix: Dat Verslöteln vun ole Instellungen sparrt config.json nich mehr | ✅ |
| 1.2.4 | Een animeert Windows-Setup för beide Programmen (x64/ARM64), enkelte Dateien in een ZIP | ✅ |
| 1.2.5 | Update in Sekunnen ahn Installer: Daalladen in’n Achtergrund, een Klick, Spelen, de loopt, loopt wieder | ✅ |
| 1.2.6 | Flutter-Programm op Linux un macOS, je een Setup för Linux (.run) un macOS (.dmg) | ✅ |
| 1.2.7 | Steam-Anmellen blifft bi Updates bestahn, Login-Finster tomaken klemmt den Knoop nich mehr | ✅ |
| 1.2.8 | Steam-Profil-Pröven geiht wedder över den helen Katalog (Tallen toeerst, 429 bremst) | ✅ |
| 1.2.9 | De egen steamclient64.dll vun Steam is överall Standard (Speel-DLL = Debug-Opschoon) | ✅ |
| 1.3.0 | Jeed Deployment nöömt sien Version, keen Lücken mehr | ✅ |
| 1.3.1 | All Caches in een SQLite-Datei (steam_cache.db), Cache-Verwalten in de Instellungen | ✅ |
| 1.3.2 | Kumplett Windows-Release vun 1.3.1 (Flutter-Tests ok ünner Windows) | ✅ |
| 1.3.3 | Jümmer de niegste SQLite in beide Programmen, Version in dat Cache-Verwalten | ✅ |
| 1.3.4 | Cache-Verwalten live un richtig, Free-Packages-Cache mit all Oorden | ✅ |
| 1.3.5 | Vöraf-Windows-Setup för jeden Pull Request (vör dat Release testen) | ✅ |
| 1.3.6 | AES-256-Verslöteln vun all Geheemnissen op jeed System + Ümtoogspaket (Argon2id) | ✅ |
| 1.3.7 | Statistik- un Achievement-Editor (Weerten ännern as SAM/SGI, Sekerungen, 20 Opschonen) | ✅ |
| 1.3.8 | Idle-Tiedplaans: wannehr jede Funkschoon lopen dröff (Regeln, je Funkschoon, Tiedruum) | ✅ |
| 1.3.9 | Speelstänn buten de Steam Cloud ut de Ludusavi-Datenbank | ✅ |
| 1.4.0 | Python-Böversiet in 17 Spraken, richt sik na de Systemspraak | ✅ |
| 1.4.1 | Savegame-Editor (JSON/INI/XML/plist/SQLite/Registry/Hex, Sekerung vör jede Ännern, 22 Opschonen) | ✅ |
| 1.4.2 | Native iPhone-App mit Liquid Glass (iOS 26), niege App-Symbolen, 26 Design-Opschonen | ✅ |
| 1.4.3 | Flutter-Böversiet in 17 Spraken, richt sik na de Systemspraak | ✅ |
| 1.4.4 | Fix: Python-Finster bleev bi „Update söken“ stahn | ✅ |
| 1.4.5 | Fix: Free Packages wiest keen Spelen mehr, de noch nich rut sünd („Bald dor“) | ✅ |
| 1.4.6 | Cache & Steam-Katalog an een Platz, Profil-Pröven fangt nich mehr bi de Bibliothek vun vörn an | ✅ |
| 1.4.7 | Egen Reiter Speelstänn: hele Bibliothek dörsöken, Speelstänn mit een Klick ännern, sekern oder opmaken; Rechtsklick → Speelstand ännern | ✅ |
| 1.4.8 | Fix: Dat Muusrad hett dat Finster achter en Dialog mitscrollt | ✅ |
| 1.4.9 | Reiter Store-Söök: hele Steam-Katalog, Filters, Vörlagen, Spelen ut de Bibliothek utblennen | ✅ |
| 1.5.0 | Update-Finster wiest gemeensame Ännern; Een-Klick-Update ok, wenn dat för all Brukers installeert is | ✅ |
| 1.5.1 | Free Packages: Fienfilter na Bewerten, Tags un Spraak, Playtests, Paus bi’t Spelen | ✅ |
| 1.5.2 | Idlen maakt Paus, wieldes du op en annern Apparaat speelst (to’n Bispeel Steam Deck) | ✅ |
| 1.5.3 | Sammlungen füllt sik na Regeln vun sülvst (Demos, 100 %, Genre, Tags, Bewerten …), mit Vörschau un Backup | ✅ |
| 1.5.4 | Freeschalt-Tempo as dörchspeelt: Reegfolg un Pausen ut de Quoten vun de hele Welt oder dat apen Profil vun en Fründ | ✅ |
| 1.5.5 | Befehlsreeg un Server-Modus ahn Finster, dorto en Docker-Image mit Steam | ✅ |
| 1.5.6 | KI-Assistenten ok in’t Flutter-Programm; echt Claude-Plugin in jeed Release; Verbinnen-Finster mit Lampen | ✅ |
| 1.5.7 | Speelstänn in Klortext, Cheat-Menü för 20 Spelen, Mods ut dat egen GitHub-Repository (blots Offline-Spelen) | ✅ |
| 1.5.8 | Nieg Python-Finster (Qt) mit Designs, Farvümloop un flüssig Scrollen; an dat klassische Finster kummst du liekers noch ran | ✅ |
| 1.5.9 | Twüschen egen Steam-Konten ahn Passwoort wesseln; jeed Konto mit egen Listen un Instellungen | ✅ |
| 1.6.0 | Een animeert Setup för Linux: beide Programmen, x86_64 un ARM64 in een Datei | ✅ |
| 1.6.1 | Sammelkoorten, Inventar un Community-Markt in een Finster: Priesen, Eddelsteen-Weerten, Koorten, de fehlt, Verköpen blots na dien Jo | ✅ |
| 1.6.2 | Hölper för Steam-Events: wat de Sale ümsünst gifft, wat noch apen is, Terminen un Erinnern; Entdeckungsliste, wenn du dat wullt | ✅ |
| 1.6.3 | Screenshots verwalten (sekern, trüchhalen, exporteren, tofögen) un Workshop-Dateien mitsamt Resten vun Spelen, de nich mehr installeert sünd | ✅ |
| 1.6.4 | Idle-Teel „so lang, as een to’n Dörchspelen bruukt“ (IGDB oder egen Tieden) mit Spalt in de Bibliothek | ✅ |
| 1.6.5 | Gauste 100 % in de Bibliothek, Söök na Anleidens för jeed Achievement, Diagramm vun dat, wat du freeschalt hest | ✅ |
| 1.6.6 | Fre’e Achievement-Plätz för Speeltied bruken | ✅ |
| 1.6.7 | Flutter-Programm: na en Update foorts to bruken, Spelen, de loopt, blievt to sehn, Finster geiht op den richtigen Monitor op | ✅ |
| 1.6.8 | Speelbiller, de fehlt, vun Steam un SteamGridDB, Biller in de Python-Bibliothekslist | ✅ |
| 1.6.9 | Steam-Familie: lehnte Spelen mit Egendömer un vörsichtige Regeln för’t Idlen | ✅ |
| 1.7.0 | All niegen Funkschonen tohoop test: deelte Plätz, lütte Finstern un düütsche Resten heelmaakt | ✅ |
| 1.7.1 | Update-Finster mit dat hele Ännernprotokoll in dien Spraak; Releases, de nich fardig sünd, warrt översprungen | ✅ |
| 1.7.2 | Nieg Finster: flüssig Scrollen, Filters ahn Töven, Biller vöraf laadt; Spelen loopt bi’n Finsterwessel wieder | ✅ |
| 1.7.3 | Dat Setup frischt op, wieldes Spelen loopt | ✅ |
| 1.7.4 | Wenn du dat wullt, de Biller vun den helen Steam-Store in’n Vörut: Grött vörher meten, anhollen un wiedermaken | ✅ |
| 1.7.5 | Spelen ahn Lizenz gellt as pröövt, statts ewig apen to blieven | ✅ |
| 1.7.6 | Reegnummern ganz links in jede Speellist, blots as Hölp bi’t Scrollen | ✅ |
| 1.7.7 | Automaatsche Updates: ut, blots laden oder vun sülvst installeren, mit egen Söök-Tieden un ahn Windows-Nafraag | ✅ |
| 1.7.8 | Store-Biller laadt wedder, nadem Steam sien Bild-Server ümtrocken hett, un Fehlers nöömt den wohren Grund | ✅ |
| 1.7.9 | Dat niege Finster is sorteert un kumpakt: egen Menüindrääg, Instellungen in de Merrn, Zoom för Listen un Finster | ✅ |
| 1.8.0 | Automaatsche Updates töövt nich mehr op Free Packages, dat dorna dor wiedermaakt, wo dat weer | ✅ |
| 1.8.1 | Free Packages löppt na en Update ok denn wieder, wenn de Steam-Anmellen nich spiekert is | ✅ |
| 1.8.2 | Speeltied warrt blots eenmal tellt: richtige Stünnen na Update, Stopp un Paus | ✅ |
| 1.8.3 | All Orners in een Översicht: jeden an en egen Oort schuven, seker kopeert un vergleken | ✅ |
| 1.8.4 | Niege Gratis-Paketen kaamt live ut de Ännernlist vun Steam un staht ganz vörn in de Töövreeg | ✅ |
| 1.8.5 | Updates köönt sik per Push mellen, statts söcht to warrn; de faste Söök-Klocktied is weg | ✅ |
| 1.8.6 | Na en Update kummt dat Finster maximeert un op sien Monitor trüch, ok wenn dat minimeert weer | ✅ |
| 1.8.7 | Dat Symbol blangen de Klock is dor, so lang as dat Programm löppt | ✅ |
| 1.8.8 | Push-Mellen op’t Handy, ok wenn de Handy-App to is, dorto en Alarm, wenn de PC still warrt | ✅ |
| 1.8.9 | Koorten-Markt: hööchst Koopgebott, niege Priesen för egen Anbotten, Booster-Packs maken un opmaken, Community-Anmellen heelmaakt | ✅ |
| 1.9.0 | Dörchspeeltied, Steam Deck un ProtonDB in de Store-Söök un de Sammlungs-Regeln, Vörlagen „Meistert“ un „Afbraken“ | ✅ |
| 1.9.1 | Afteken wiest, wölk Koorten, de di fehlt, de Bot vun SteamCardExchange op Lager hett, mit Link (dor warrt keen Tuuschanbotten verschickt) | ✅ |
| 1.9.2 | Steam Deck: En Decky-Plugin wiest den Idle-Status in’n Speelmodus un start’t oder stoppt den PC | ✅ |
| 1.9.3 | Inventar as grote Reiter: filtern, schulen un allens verköpen, wat du nie bruukst | ✅ |
| 1.9.4 | Stolperdraht: De App markt sülvst, wenn Steam keen Speeltied tellt oder annere Stünnen wiest | ✅ |
| 1.9.5 | Ranglisten-Jager op de Statistiksiet: Speeltied tosamen, lopen Countdown to’t nächste Teel, egen Rang-Titel | ✅ |
| 1.9.6 | Jeden Morgen en Bericht op’t Handy: Stünnen, niege Gratis-Spelen, Achievements un Fehlers siet güstern | ✅ |
| 1.9.7 | Een Knoop stoppt allens, en tweete beennt dorto dat Programm richtig | ✅ |
| 1.9.8 | Johrstrüchblick: de Personalakt vun dien PC mit Stünnen, Schichten un Arbeitstüügnis, blots ut optekent Daten | ✅ |
| 1.9.9 | Mellen, wenn du sülvst en 33. Speel startst; en Idle-Speel kann Platz maken | ✅ |
| 2.0.0 | Steam-Anmellen warrt rechttiedig vun sülvst nieg maakt; löppt se doch af, töövt blots Free Packages | ✅ |
| 2.0.1 | Ranglisten-Jager ok in’t klassische Finster, överall desülve Speeltied tosamen, dat Steam-Limit in dien Spraak verkloort | ✅ |
| 2.0.2 | Veel weniger Arbeitsspieker: De Steam-Katalog liggt blots noch eenmal in’n RAM, wenn du wullt, blots sien aktiv Deel | ✅ |
| 2.0.3 | Bi Steam över’t Handy anmellen: Een Tipp maakt de Steam-App op, Free Packages maakt wieder | ✅ |
| 2.0.4 | Gauer Start vun dat Python-Programm: eerst Finster, Översicht un Spelen, de loopt, de Rest een na’t anner | ✅ |
| 2.0.5 | iPhone-App: Jede Koort un jeed Speel maakt en Siet op, iOS-27-Design, Live-Aktivität, Widgets, Siri; desülven Sieden op Android | ✅ |
| 2.0.6 | iPhone-App heet nu *Idle Remote*, Demo ahn PC, vörbereidt för TestFlight un AltStore PAL | ✅ |
| 2.0.7 | Flüssig nieg Finster vun dat Python-Programm: Designs, Sieden un Listen reageert foorts, Spelen, de loopt, sünd gröön | ✅ |
| 2.0.8 | Playlists mit bet to 32 Leevlingsspelen, de loopt, bet du se stoppst, un en Modus blots för Spelen, de du betahlt hest | ✅ |
| 2.0.9 | PC-Licht (RGB): Tastatur, Muus un Lüfters wiest den farvigen Ümloop vun dat Finster | ✅ |
| 2.1.0 | Speeltied-List mit de Reiters All, Apen, Fardig un Översprungen, jümmer live | ✅ |
| 2.1.1 | Store-Söök na günstige Speelpaketen mit Pries je nieg Speel, markeerte Spelen kaamt tosamen in den Steam-Inkoopswagen | ✅ |
| 2.1.2 | Steam Ladder in’n Ranglisten-Jager: dien Platz in Welt, Region un Land un wokeen du as Nächstes överhaalst | ✅ |
| 2.1.3 | Orner-Ümtoog: Balken löppt in een Tour dörch; Pop-ups gaht dor op, wo dat Programm is; hele Ännernprotokoll offline | ✅ |
| 2.1.4 | Een Billerbestand för all Finstern; Speellist, Wunschlist, Inventar un Priesen sünd na den Start foorts dor; all Caches in een Tabell | ✅ |
| 2.1.5 | Olen Datenorner na en nieg Windows verbinnen: warrt kennt un tosamenföhrt, nix warrt överschreven | ✅ |
| 2.1.6 | Handy-Feernbedenen ünnerwegens ahn VPN: över en Postfack in’t egen Cloudflare-Konto, dat nix kost; Tailscale blifft as Opschoon mit Hölp Schritt för Schritt | ✅ |
| 2.1.7 | Idle-Spelen maakt vun sülvst Platz, wenn du en Speel startst, dat blifft bi 32; keen 33 Spelen na en Update | ✅ |
| 2.1.8 | Achievements warrt in een Loop blots eenmal tellt; Speeltied un Statusreeg passt to de Ansicht, de apen is; dat klassische Finster tekent ahn Ruckeln | ✅ |
| 2.1.9 | Paket-Katalog: jeed Paket op Steam in de Cache-Datenbank, frisch hollen dörch de Ännernlist vun Steam | ✅ |
| 2.2.0 | Ännernprotokoll: Versionen, de nich fardig sünd, sünd markeert, un jede öllere Version kannst du trüchhalen | ✅ |
| 2.2.1 | Tabell in’n Achievements-Reiter: Bibliothek, Free Packages un all Spelen op Steam, jümmer mit dat, wat dat Steam-Profil tellt | ✅ |
| 2.2.2 | Handy-Feernbedenen: De Adresslist seggt, wat mit Cloudflare is un wat dat inricht is | ✅ |
| 2.2.3 | Handy-Feernbedenen: een Koort för tohuus un ünnerwegens, faste Adress un wölk Weg dat jüst nimmt | ✅ |
| 2.2.4 | Handy-App: start’t direkt bi’n Hööft-PC, de Översicht kannst du utmaken, de Verbinnensweg warrt wiest | ✅ |
| 2.2.5 | Niege README: Afteken, App-Symbol un Biller | ✅ |
| 2.2.6 | Handy-App: Ping-Knoop mit de Millisekunnen to’n PC un trüch, Ännernlist per Tipp op de App-Version | ✅ |
| 2.2.7 | Deelte Plätz: Dat Speel, dat an’n wiedsten vun’t Teel weg is, maakt Paus, een, dat meist fardig is, töövt na en Niestart nich mehr | ✅ |
| 2.2.8 | Een Finster för dat PC-Programm, dat mit Qt; dat klassische Finster un Flutter-Programm för den PC kriegt en Afscheeds-Release | ✅ |
| 2.2.9 | Een Programm för den PC, Deel 1: Dat Flutter-Programm warrt nich mehr boot | ✅ |
| 2.3.0 | Een Programm för den PC, Deel 2: Bornkood rutnahmen | ✅ |
| 2.3.1 | Een Programm för den PC, Deel 3: De Rest is rutnahmen | ✅ |
| 2.3.2 | Een Programm för den PC: Dat Flutter-Programm is nich mehr dorbi, de Handy-Apps blievt | ✅ |
| 2.3.3 | Ping-Verloop: Jeed Meten warrt op den PC spiekert, in beide Richten, un in de Handy-App wiest | ✅ |
| 2.3.4 | Niege Biller in de README: Een Programm för den PC | ✅ |
| 2.3.5 | Updates good to sehn: Knööp in de Titellist, Windows-Mellen mit Countdown un en Koort, so lang as dat Finster weg is | ✅ |
| 2.3.6 | Fehlers ut’n Alldag: Dateien, de jüst bruukt warrt, Spelen, de Steam aflehnt, un dat Anmellen an’n Markt | ✅ |
| 2.3.7 | Mellen direkt ut de Handy-App, ahn ntfy: op Android foorts, för’t iPhone vörbereidt | ✅ |
| 2.3.8 | Inventar op Duer markt: Inholt, Priesen, Priesverloop un, wenn du wullt, de hele Steam-Markt | ✅ |
| 2.3.9 | Dat Finster blifft bi’t Opmaken vun den Changelog nich mehr stahn | ✅ |
| 2.4.0 | Verloop för jeed Deel in’t Inventar: wo veel du harrst, wat dat kost hett un wannehr | ✅ |
| 2.4.1 | Dat gifft blots noch twee Naams: Desktop-App un Handy-App | ✅ |
| 2.4.2 | Dat Finster blifft bi’t Laden vun dat Inventar nich mehr stahn; de Steam-Markt seggt, wo he op töövt | ✅ |
| 2.4.3 | All Cache-Instellungen vun de hele App staht sorteert an een Steed in de Instellungen | ✅ |
| 2.4.4 | Wenn du wullt, de Priesverloop vun all Saken op den Steam-Markt, un enkelte Afstänn to’n Opfrischen för egen Saken un den helen Markt | ✅ |
| 2.4.5 | Achievements vun en DLC, dat fehlt, hoolt den Loop nich mehr op, un dat Programm wiest, in wölk DLC de Rest steekt un wat dat kost | ✅ |
| 2.4.6 | Free Packages söcht to jeed Speel de Gratis-DLCs un lööst se foorts dorna in | ✅ |
| 2.4.7 | Free Packages tellt wedder richtig: keen „noch nich laadte“ Paketen mehr, de al lang in de List staht | ✅ |
| 2.4.8 | Handy-App: dat Protokoll as Mini-Terminal | ✅ |
| 2.4.9 | Ranglisten-Jager: blots betahlte Spelen verglieken, Stünnen live op dat iPhone | ✅ |
| 2.5.0 | Android-App: vun Grund op nieg in’n Pixel-Look | ✅ |
| 2.5.1 | Internet-Utfall: De Spelen loopt wieder, dorna verglickt de App mit Steam, un en Info-Tafel op’t Handy wiest, wat dorbi rutkamen is | ✅ |
| 2.5.2 | De Android-App frischt sik sülvst op, direkt blangen den Changelog; de iPhone-App seggt, wenn dat en niege Version gifft | ✅ |
| 2.5.3 | Weniger Hängers: Free Packages, Inventar un Statistik hoolt dat Finster nich mehr op | ✅ |
| 2.5.4 | Freeschalt-Tempo na echte Profilen: mehrere Profilen, Vörschau je Speel, egen Profil je Speel, rohige Nachten | ✅ |
| 2.5.5 | Speelstänn vun Spelen, de nich vun Steam sünd, un sekerere Sekerungen vun Speelstänn in de Windows-Registry | ✅ |
| 2.5.6 | Blitzstart: Dat Finster geiht op, sodraad de Översicht steiht, de annern Sieden kaamt in en rohigen Moment na | ✅ |
| 2.5.7 | Handys verwalten: List vun all koppelte Handys, Rechten för jeed (blots lesen, stüern, Admin), enkelt afmellen | ✅ |
| 2.5.8 | Messenger twüschen PC un Handys: Chats to tweet un in Gruppen, vun Enn to Enn verslötelt | ✅ |
| 2.5.9 | Achievement-Sets mit Balken un egen Teel; dat Freeschalten vun Hand lett ut, wat nich to schaffen is | ✅ |
| 2.6.0 | Mellen an Discord, Telegram, Home Assistant oder en egen Adress, jeed mit egen Utwahl vun Mellen un Testknoop | ✅ |
| 2.6.1 | En Kieklist för Saken op den Steam-Markt mit Priesalarm op PC un Handy | ✅ |
| 2.6.2 | Keen roor Afstört mehr, wieldes dat Finster op- oder togeiht | ✅ |
| 2.6.3 | iPhone-App: De Messenger geiht in de Demo un seggt Bescheed, wenn de Slötelbund to is | ✅ |
| 2.6.4 | Wiest un mellt Gratis-Spelen bi Epic, GOG un Prime Gaming, mit Afloopdatum un Link na de Ladensiet | ✅ |
| 2.6.5 | Dubbelte Sammelkoorten een to een mit Frünnen tuuschen | ✅ |
| 2.6.6 | Sülvstterstören-Modus: de hele Bibliothek togliek | ✅ |
| 2.6.7 | Heelmaakt: Verkehrte Överschriften in de Instellungen | ✅ |
| 2.6.8 | Johrstrüchblick mit de Siet „Steam Replay“: de egen Tallen vun Steam blangen de vun de App | ✅ |
| 2.6.9 | Heelmaakt: Sülvstterstören-Modus op den Mac | ✅ |
| 2.7.0 | Heelmaakt: Een Indrag in Taskliest un Startmenü vun Windows | ✅ |
| 2.7.1 | Heelmaakt: Dat Setup gifft nich mehr op wegen en Programm, dat al lang beennt is | ✅ |
| 2.7.2 | Handy vun överall koppeln, över mobile Daten un mit VPN | ✅ |
| 2.7.3 | Dat iPhone wiest sien egen Naam, un de utsöchten Stellen na dat Komma gellt överall | ✅ |
| 2.7.4 | Dat Protokoll an’t Handy is live un so lang, as du wullt | ✅ |
| 2.7.5 | Android-App: trüch na en öllere Version, un en niegen Naam | ✅ |
| 2.7.6 | Speeltied tosamen mit bet to 20 Stellen na dat Komma, opdeelt bet to de Attosekunn | ✅ |
| 2.7.7 | Den Johrstrüchblick gifft dat nu ok an’t Handy | ✅ |
| 2.7.8 | En Browser-Verwiedern wiest op de Steam-Sieden, wo wiet en Speel hier is | ✅ |
| 2.7.9 | De PC blifft bi’t Idlen waak un kann slapen gahn, wenn allens fardig is | ✅ |
| 2.8.0 | En Wörpel söcht ut dien egen Bibliothek ut, wat du vundaag speelst | ✅ |
| 2.8.1 | En Rutkamen-Kalenner wiest, wannehr de Spelen vun dien Wunschlist rutkaamt | ✅ |
| 2.8.2 | Handy-App: Android 7.0 kummt wedder an GitHub ran | ✅ |
| 2.8.3 | Handy-App: Dat Protokoll brickt bi’t Laden nich mehr af | ✅ |
| 2.8.4 | Ranglisten-Jager: slichte Countdowns, en tweet Teel un de Tied tosamen in Daag | ✅ |
| 2.8.5 | Internet-Utfäll afhaken, later nakieken un all IP-Adressen sehn | ✅ |
| 2.8.6 | Stolperdraht: wo veel fehlt, worüm, un wat hölpt | ✅ |
| 2.8.7 | Handy-App: Android-Handys wiest ehr Modell | ✅ |
| 2.8.8 | En Handy kann noch en Handy koppeln | ✅ |
| 2.8.9 | Handy-Feernbedenen: allens op een Siet mit good Översicht, mit een QR-Code | ✅ |
| 2.9.0 | Android-App: Demo ahn PC, praat för Google Play | ✅ |
| 2.9.1 | Inricht-Hölper: Schritt för Schritt dörch de wichtigsten Instellungen | ✅ |
| 2.9.2 | Ranglisten-Jager: jeed nächste Platz, ok wiet ünner de Top 100 | ✅ |
| 2.9.3 | Handy-App: Lange Weerten quetscht den Text nich mehr tosamen | ✅ |
| 2.9.4 | Handy-List: Wo oolt is dat Android-Sekerheitsupdate? | ✅ |
| 2.9.5 | Messenger: desülven Instellungen op all Apparaten | ✅ |
| 2.9.6 | Mellen: een Mellen statts 29, un oprüümte Instellungen | ✅ |
| 2.9.7 | Glieke Instellungen op all Apparaten, nich blots in’n Messenger | ✅ |
| 2.9.8 | De Instellungen vun dat Programm op’t Handy | ✅ |
| 2.9.9 | Handy-App: De Demo kummt nich mehr mit dien echten PC dörchenanner | ✅ |
| 3.0.0 | Steam Ladder mit een Tipp nieg afragen, an’t Handy un an’n PC | ✅ |
| 3.0.1 | Ranglisten-Jager: Plätz un Stünnen in een List, Tallenkoorten ganz baven | ✅ |
| 3.0.2 | Sülvstterstören-Modus: installeerte Spelen in echt, un keen Handy dröff em starten | ✅ |
| 3.0.3 | Gratis- un Koopspelen een na’t anner idlen, un du söchst de eerste List ut | ✅ |
| 3.0.4 | All apen Sammelkoorten in een Rutsch halen, mit Mellen, sodraad en Koort dor is | ✅ |
| 3.0.5 | Listen in jeden Modus liek groot, un blots noch hele Regen | ✅ |
| 3.0.6 | Een Nummer för jede Ännern un en Siet för Hölp un Kontakt | ✅ |
| 3.0.7 | Lütte Fier, wenn dien Speeltied tosamen en Teel tofaat hett, an’n PC un an’t Handy | ✅ |
| 3.0.8 | Ophaalrekner för de Speeltied-Ranglist vun en Speel | ✅ |
| 3.0.9 | Wat dat Idlen an Stroom kost | ✅ |
| 3.1.0 | För Android: Widget för den Startbildschirm | ✅ |
| 3.1.1 | Segg dien PC, wat he doon schall: Spraakbefehlen in de Handy-App | ✅ |
| 3.1.2 | Dien Speeltied mit de vun dien Steam-Frünnen verglieken | ✅ |
| 3.1.3 | iPhone: Dat Widget kann nu so veel as dat op Android | ✅ |
| 3.1.4 | Android- un iPhone-App op densülven Stand | ✅ |
| 3.1.5 | Handy-Instellungen nieg sorteert, af Wark överall liek | ✅ |
| 3.1.6 | En Spiekern-Knoop, statts allens foorts to ännern | ✅ |
| 3.1.7 | Speeltied ut Bosteens, op ehr egen Siet | ✅ |
| 3.1.8 | Sekerheitsmellen pröövt un Lücken tomaakt | ✅ |
| 3.1.9 | Verbetern för Speeltied-Plaans un Handy-Apps | ✅ |
| 3.2.0 | Verloren 100 %: fardige Spelen, de niege Achievements kregen hebbt | ✅ |
| 3.2.1 | Speeltied ok an’t Handy mit Frünnen verglieken | ✅ |
| 3.2.2 | Enkelte Spelen in all Listen utblennen | ✅ |
| 3.2.3 | Browser-Verwiedern: Pries un siedst Pries op Ladensieden | ✅ |
| 3.2.4 | Nieget un Patchnotes vun dien egen Spelen | ✅ |
| 3.2.5 | Dat hele Inventar in’t egen Tempo verköpen | ✅ |
| 3.2.6 | Dien Achievements mit de vun dien Steam-Frünnen verglieken | ✅ |
| 3.2.7 | Sammelkoorten, de fehlt, as Paket köpen | ✅ |
| 3.2.8 | Verbetern för Verköpen, Frünnen, Nieget un utblennte Spelen | ✅ |
| 3.2.9 | För Frünnen nich to sehn | ✅ |
| 3.3.0 | Wat du betahlt hest | ✅ |
| 3.3.1 | De Koortenwächter | ✅ |
| 3.3.2 | Verbetern för Koortenwächter, Stoppen un Kontowessel | ✅ |
| 3.3.3 | Wunschpriesen för dien Wunschlist | ✅ |
| 3.3.4 | Speelstänn sekert sik vun sülvst | ✅ |
| 3.3.5 | Dien Steam-Level un de billigste Weg na baven | ✅ |
| 3.3.6 | Sekerere Speelstänn, Verbetern för Wunschpriesen un Steam-Level | ✅ |
| 3.3.7 | De Steam-Check markt, wenn Steam wat ümboot | ✅ |
| 3.3.8 | Screenshots lannt vun sülvst in dien egen Orner | ✅ |
| 3.3.9 | Sekerere Screenshot-Kopien un en Steam-Check, de mehr Rücksicht nimmt | ✅ |
| 3.4.0 | Wölk Spelen weg köönt, wenn en Loopwark vull is | ✅ |
| 3.4.1 | En Dagbook, wat du würklich speelt hest | ✅ |
| 3.4.2 | „Platz maken“ un „Speeldagbook“ seggt datsülve, un nix geiht weg ahn Nafraag | ✅ |
| 3.4.3 | En Trophäenschapp mit dien roorsten Achievements | ✅ |
| 3.4.4 | Den Stapel vun de Schann afarbeiden | ✅ |
| 3.4.5 | „Trophäenschapp“ warrt vull ahn Achievements-Modus, un „Stapel vun de Schann“ kennt dien echt Tempo | ✅ |
| 3.4.6 | De Downloads vun Steam in’n Blick | ✅ |
| 3.4.7 | Sehn, wölk vun dien Spelen dat nich mehr to köpen gifft | ✅ |
| 3.4.8 | Dat Idlen kummt na en Download jümmer trüch, un „Allens stoppen“ stoppt ok jede Anfraag an Steam | ✅ |
| 3.4.9 | Sehn, wölk DLCs dien Spelen fehlt un wat se kost | ✅ |
| 3.5.0 | Startopschonen vun all Spelen sehn, ännern un trüchhalen | ✅ |
| 3.5.1 | Startopschonen blievt heel, Passwöör versteken, un keen DLC fehlt mehr | ✅ |
| 3.5.2 | Wo veel Minschen dien Spelen jüst speelt | ✅ |
| 3.5.3 | Speelstänn in de Steam-Cloud ankieken un op den PC sekern | ✅ |
| 3.5.4 | De Steam-Cloud warrt würklich kopeert, un de Spelertallen weet, wat normaal is | ✅ |
| 3.5.5 | Egen Notizen, Noten un Stand för jeed Speel | ✅ |
| 3.5.6 | Dien Spelen ut annere Ladens, vergleken mit Steam | ✅ |
| 3.5.7 | Notizen warrt nie överschreven, un keen Launcher verlüst sien Spelen | ✅ |
| 3.5.8 | Programmen, de mit dien Spelen anfangt un ophöört | ✅ |
| 3.5.9 | Workshop-Mods beluern un sekern | ✅ |
| 3.6.0 | Jede Spraak is en egen Datei | ✅ |
| 3.6.1 | Schrift na Wahl: 60 dorbi, över 1.800 mehr op Klick | ✅ |
| 3.6.2 | Spraken blievt, Mods op en aftrocken Loopwark gellt nich as weg, Programmen start’t toverlässig | ✅ |
| 3.6.3 | Fief niege Spraken: Indoneesch, Vietnameesch, Thai, Bengaalsch un Urdu | ✅ |
| 3.6.4 | Browser-Verwiedern: Marktweerten op de Sieden vun Steam | ✅ |
| 3.6.5 | Spraken un Schriften hangt blots noch an ehr Orners | ✅ |
| 3.6.6 | De Schriften-Wörpel: all poor Minuten, Stünnen, Daag, Weken oder Maanden en anner Schrift | ✅ |
| 3.6.7 | En Speelavend mit dien Steam-Frünnen | ✅ |
| 3.6.8 | Sinnige Updates laat dat Desktop-Symbol stahn, en Setup, dat nich klappt, seggt dat ok | ✅ |
| 3.6.9 | Dree Dialekten: Boarisch, Plattdüütsch un Schwyzerdütsch | ✅ |
| 3.7.0 | De Speelavend kennt nee Frünnen, de Browser fraagt sinnig, Dialekt-Systemen kriegt Düütsch | ✅ |
| 3.7.1 | De hele Handy-App in Echttiet | ✅ |
| 3.7.2 | Beide Tieden op’t Handy: för de Spelen vun nu un mit all Gratis-Paketen | ✅ |
| 3.7.3 | Steam-Anmellen över’t Handy geiht wedder, mit Vörwohrschoen vör dat Aflopen | ✅ |

## Community

[Verhollenskodex](../de/CODE_OF_CONDUCT.md) · [Mitmaken](../de/CONTRIBUTING.md) · [Sekerheitsrichtlien](../de/SECURITY.md) · [Kood-Signatur](../de/CODE_SIGNING.md) · [Ahn Barrieren](../de/ACCESSIBILITY.md) · [Hölp](../de/SUPPORT.md) · [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Home)

## Keen Haften

Dit Projekt is blots dorför dacht, dat du dat mit **dien egen** Steam-Konto bruukst. Speeltied-Idlen un dat Freeschalten vun Achievements köönt gegen den Sinn vun de Steam-Nutzungsbedingungen un gegen de Regeln vun enkelte Spelen gahn. Bruuk dat nie mit Spelen, de en Anti-Cheat-Schuul hebbt. Du bruukst dat op egen Risiko. Dit Projekt hett nix mit de Valve Corporation to doon. Steam un dat Steam-Logo sünd Marken vun de Valve Corporation.

## Lizenz

[MIT](../../../LICENSE) – de Lizenztext gellt vör’t Recht blots op Engelsch.

In dat fardige Python-Programm steekt ok noch PySide6 (LGPLv3) un PySide6-Fluent-Widgets (GPLv3), un dorüm warrt dat na de Bedingungen vun de GPLv3 wiedergeven. De Bornkood in dit Repository blifft MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
