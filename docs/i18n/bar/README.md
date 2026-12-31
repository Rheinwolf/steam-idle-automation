# <img src="../../../assets/icon.png" alt="" width="64" align="center"> Steam Idle Automation

> [!IMPORTANT]
> **So is de App entstandn**
>
> Da Code is komplett vo ana KI (Claude), i hob koa oanzige Zeiln selba gschriebn. De Ideen, de Funktionen und des Design kemman vo mia.
>
> I ko ned programmiern, hob aba an Mordsspaß dro, de App zum Entwickln und zum Testn.
>
> Warum's de gibt? Vui ähnliche Tools bestengan vor oim aus Text, Terminal und Konfigurationsdateien. I hob a gscheide Oberflächn woin, de jeda vasteht, mid Fernsteuerung üba's Handy und oim Drum und Dro.
>
> **Huif is ausdrücklich gern gseng!** Host an Fehla gfundn, a Idee oda a bessane Formulierung? Aa de Übasetzunga schreibt de KI, Vabesserunga in deina Sproch huifan oiso sehr. Schreib ma auf'm [Discord-Server](https://discord.gg/tMVYPW7TgJ) oda auf am vo de Weg unta [Huif und Kontakt](../de/SUPPORT.md). I gfrei mi üba jede Untastützung.
>
> **🐞 [Fehla meidn](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) · 💡 [Idee vorschlong](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) · 🌍 [Übasetzung vabessan](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) · 💬 [Diskussion ofanga](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general)**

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
> 🗣️ **Dialekte:** **Boarisch** · [Plattdüütsch](../nds/README.md) · [Schwyzerdütsch](../gsw/README.md)

> ℹ️ Des is a Übasetzung. Maßgeblich is de englische Fassung.

A Ois-in-oam-Werkzeugkastn mid grafischa Oberflächn fia **dei eigne** Steam-Bibliothek: Er sammlt Spuizeit, schoit Erfolge in deim Tempo frei (optional, ob Werk aus), hoit kostnlose Steam-Pakete ob und biat vui weidane Steam-Helfa – ohne dass a Spui wirklich start, ohne Terminal und ohne Konfigurationsdateien vo Hand zum Bearbeitn. Es is a Programm fia Windows, macOS (Apple Silicon) und Linux, dazua a optionale Handy-Fernbedienung (Android/iOS).

> ✅ **Aktuells Release ([GitHub Releases](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)) – Windows x64, macOS Apple Silicon (ARM64), Linux x86_64 & Linux ARM64.** Fertige Pakete fia olle 4 Plattformen (Windows `.exe` Installer & Portable, macOS ARM64 `.dmg`, Linux `.tar.gz` + `.deb`), vollständiga lokala & Web-API-Scan, Spuizeit-, Achievements- (7 Reihnfoign + Live-Umsortierung) & Free-Packages-Automatik mid Mini-Browser-Login und gmeinsamm Datnordna `Dokumente/Steam Idle Automation`.

<!-- tour:start -->
## 📸 A Blick eine

<a href="../../../docs/screenshots/bar/playtime.webp"><img src="../../../docs/screenshots/bar/playtime.webp" alt="Spuizeit" width="100%"></a>

**Spuizeit:** Bis zu 30 Spui laffa gleichzeitig. Greane Zeiln laffa grod, da Boikn zoagt, wia weit's no bis zum Zui is, und de Kachln obn sogn dir, wann ois fertig is.

<table>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/bar/achievements.webp"><img src="../../../docs/screenshots/bar/achievements.webp" alt="Achievements" width="100%"></a><br>
<b>Achievements</b><br>
Schaug, wia vui Achievements jedm Spui no fehln. Des Freischoitn is ob Werk aus; Tempo und Reihnfoig bestimmst du.
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/bar/free-packages.webp"><img src="../../../docs/screenshots/bar/free-packages.webp" alt="Free Packages" width="100%"></a><br>
<b>Free Packages</b><br>
Findt kostnlose Steam-Pakete und hoit's im Hintagrund, innahoib vo Steams Limit. De Fuita rechts bestimma, wos du kriagst.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/bar/statistics.webp"><img src="../../../docs/screenshots/bar/statistics.webp" alt="Statistik" width="100%"></a><br>
<b>Statistik</b><br>
Dei gsamte Spuizeit mid Countdown bis zua nächstn Etappn, dei Rang und des Datum, an dem'st as ungefähr dareichst.
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/bar/designs.webp"><img src="../../../docs/screenshots/bar/designs.webp" alt="Designs" width="100%"></a><br>
<b>Designs</b><br>
Zehne fertige Designs oda deine eigna Farbn. Oa Klick reicht, des Fensta ändert si sofort.
</td>
</tr>
</table>

<sub>Klick auf a Buidl, dann siehgst as groß. De Spui und Zoin auf de Buidl san dafundn.</sub>
<!-- tour:end -->

## Oa Programm fia'n PC

Steam Idle Automation is **oa Programm** fia Windows, macOS und Linux, überoi mid'm gleichn Fensta.

| | 🐍 **Steam Idle Automation** |
|---|---|
| Windows | `…-Setup.exe` / `…-Portable.exe` |
| Windows ARM64 | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` |
| macOS | `…-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` |
| Linux | `…-linux-….tar.gz` / `.deb` / `-Portable.AppImage` |
| Änderungsprotokoll | [CHANGELOG.md](../de/CHANGELOG.md) · [CHANGELOG-Python.md](../de/CHANGELOG-Python.md) |

Bloß de zwoa Update-Dateien `…-Python-Tkinter-…-Update.zip` ham intern no den oidn Nama, damit Versionen bis 2.7.0 eana Update findn. Tkinter selba is seit 2.2.8 weg.

**🧩 Oa Setup pro System:** Windows `…-Windows-Setup.exe` (animiert, suacht x64 oda ARM64 selba aus), Linux `…-Linux-Setup.run` (animiert, suacht x86_64 oda ARM64 selba aus, Start mid `sh <Datei>`) und macOS `…-macOS-Setup.dmg`. Olle Einzeldateien aus da Tabelln obn (Setups, Portables, Pakete) liegn in `…-All-Files.zip` auf da Release-Seitn.

**🎒 Portable fia Linux & Mac:** `…-linux-x86_64-Portable.AppImage` (oda `-arm64-`) is OA Datei – ausführbar macha (`chmod +x` oda *Eigenschaften → Ausführen erlauben*) und doppelklickn, koa Installation. Auf'm Mac `…-macos-arm64-Portable.zip` entpackn und `SteamIdleAutomation.app` startn (beim erstn Moi: Rechtsklick → **Öffnen**, wei sie ned vo Apple signiert is).

Des Programm suacht selba noch Updates. Seit 1.2.5 aktualisiert's si in Sekundn ohne Setup: Es ladt `…-Update.zip` im Hintagrund, und **⟳ Jetz auffrischn** tauscht's ei, während laffade Spui weidalaffa.

**Des Flutter-Programm fia'n PC is eigstellt:** Sei letzte Version is v2.2.8 und bleibt auf [ana eigna Seitn](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8) verfügbar. A installierte Kopie lafft weida, kriagt aba koane Updates mehr. Einstellunga und Fortschritt san gmeinsam: Installier des Programm aus dem Release und mach oafach weida. De Handy-Apps bleibn und kemman mid jedm Release.

## Wos's ko

- Ladt dei komplette Steam-Bibliothek sowohl üba de Steam Web API (`IPlayerService/GetOwnedGames`) ois aa aus deim lokaln Steam-Client-Cache (`appinfo.vdf`, `packageinfo.vdf`, `localconfig.vdf`) – mid nia oda kaum gspuite kostnlose Lizenzn, Apps und Werkzeig, de de Web API weglasst.
- Start pro Spui an unsichtbarn Hintagrundprozess. Der meidt si üba `steam_api64.dll` (Steamworks Flat API pa `ctypes`) mid da AppID vom Spui bei Steam o, damit Steam des Spui ois „lafft“ ozoagt und Spuizeit zoit.
- **Optional:** schoit Achievements vo am Spui frei (**ob Werk aus**) – mid eistellbara Höchstzoi pro Spui und Sekundn-Obstand zwischn jedm Unlock.
- Lasst jeds Spui a eistellbare Zeit laffa (Standard: 12 Stund) und macht's dann sauba zua.
- Bis zu 30 Spui gleichzeitig (Steam-Limit: 32), eistellbar.
- Übaspringt scho daledigte Spui (da Fortschritt werd gspeichert, du kannst oiso obbrecha und späta weidamacha), Spui üba ana Spuizeitgrenz und a Ausschlusslistn (ob Werk Multiplayer-/Anti-Cheat-Spui wia CS2, Dota 2, TF2, PUBG, Apex Legends, Rust, Rainbow Six Siege und GTA V).
- **🎁 Free Packages:** Durchsuacht kostnlose Steam-Pakete mid gnaue Fuita (**OLLE Pakete**, **Olle ohne Demos**, **Ohne Demos + Achievements**, eigne Typ-/Feature-Fuita oda eigfügte **SteamDB**-SubID-Listn), duat Pakete im Hintagrund dazua und zoit dabei Steams Aktivierungslimit mid (ungefähr 30 pro 90 Minutn, eistellbar) (ohne Browser-Tab-Pause) und gibt jeds neie Spui sofort an de Listn vo Spuizeit und Achievements weida (de startst du selba in eanane Tabs).
- Ramt bei ned installierte Spui automatisch laare `steamapps/shadercache/<AppID>`-Ordna und vawaiste Registry-Eiträg auf (ohne dass's echt installierte Spui olangt), mid Oa-Klick-Buttons **Steam-Reste jetz auframa** und **Steam nei startn**.
- Live-Log-Fensta, Statuszeiln, Einstellunga in `config.json`, Start pa Doppelklick auf `start.bat`.

## Wos'd brauchst

- Windows 10 oda 11 (64-Bit)
- Den Steam-Client, gstart und ogmeidt *(zum Idln und Achievements-Freischoitn oiwei nötig; dei Steam-Passwort oda Steam Guard braucht's niemois)*
- *(Optional, empfohln, wenn's ganz gnau sei soi)* An Steam-Web-API-Key und dei SteamID64 – schaug da Vagleich untn
- *(Bloß beim Start aus'm Quellcode statt pa `.exe`)* [Python 3.10 oda neiana](https://www.python.org/downloads/) (bei da Installation **„Add python.exe to PATH“** ohakn)
- `steam_api64.dll` werd **automatisch** in deine installiertn Steam-Spui gfundn (du kannst as bei Bedarf weida vo Hand nebn des Programm kopiern; sie is **ned** in dem Repository dabei, wei sie Valve ghört)

## Lokal-Modus (ohne API-Key) vs. Steam Web API-Key

| Punkt | ⚡ Bloß lokala Steam-Client (ohne Key) | ✔ Steam Web API-Key + lokala Cache *(empfohln)* |
|---|---|---|
| **Eirichtung** | Koane – start sofort, dakennt den Account automatisch aus `loginusers.vdf` | Kostnlosa Key unta <https://steamcommunity.com/dev/apikey> (koa eigschränkts Konto) |
| **Privats Steam-Profil** | ✅ Geht aa bei private Spuidetails | ❌ Braucht *Spieldetails → Öffentlich* |
| **Bibliothek** | Olle lokal gcachtn Spui, kostnlose Lizenzn, Apps & Tools (`packageinfo.vdf` / `appinfo.vdf`) | Komplette Web API + lokala Cache zam (koa Titel feid) |
| **Wia gnau de Spuizeit is** | Lokale Spuizeitn auf **dem PC** (`localconfig.vdf`) | ✅ Echte **Cloud-Spuizeitn** üba olle PCs / Steam Deck |
| **Achievement-Stand vorob** | Bloß fia Spui im lokaln `appcache/stats/*.bin`-Cache (andere zoagn `?`) | ✅ Gnaus `freigschoit / gsamt` fia **olle** Spui (~3 Sek.), übaspringt 100-%-Spui sofort |
| **Idln & Freischoitn** | ✅ 100 % gleich (üba laffadn Steam-Client + `steam_api64.dll`) | ✅ 100 % gleich (üba laffadn Steam-Client + `steam_api64.dll`) |

## Installation (Schritt fia Schritt)

1. **Obaladn:** Mach [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) auf und suach oane vo de zwoa Variantn aus:
   - **Windows-Programm:** `SteamIdleAutomation-v…-Setup.exe` (Installer) oda `…-Portable.exe` (oa Datei), oda
   - **Quellcode-ZIP** – entpackn und `start.bat` mid Python startn.
   *(Ob Werk teiln si olle Variantn `Dokumente\Steam Idle Automation` fia Einstellunga und Fortschritt – unta **Einstellunga** kannst jedazeit auf Programmordna/Portable, `AppData` oda an eigna Ordna wechsln.)*
2. **Sofort startn (ohne API-Key):** Schaug, dass Steam lafft und ogmeidt is, und start **Steam Idle Automation** – dei lokale Steam-Bibliothek ladt sofort automatisch.
3. *(Optional, damit de Cloud-Zeitn gnau san)* **API-Key eitrogn:** Mach <https://steamcommunity.com/dev/apikey> auf, meid di o, trog `localhost` ois Domänennama ei und klick auf **Registrieren**. Trog den Key unta **Einstellunga** ei (de 17-stellige SteamID64 werd automatisch dakannt oda steht bei Steam unta **Kontodetails**) und klick auf **Speichan**.
4. **Loslegn:** Prüf mid **Test (2 Min.)**, ob Steam des Spui ois laffad ozoagt, schoit obn zwischn **⏱ Spuizeit** und **🏆 Achievements** um und klick auf **▶ Start**. Du kannst des Fensta jedazeit zuamacha – laffade Spui wern sauba zuagmacht, und beim nächstn Start geht's dort weida, wo'st aufghört host.

## 📱 Handy-Fernbedienung (nei in 0.5.7)

Steuer des Programm aus'm Browser vo deim Handy – ohne App Store, ohne Konto, ohne Cloud.

1. **Am PC:** *Einstellunga → Handy-Fernbedienung* → eischoitn. A QR-Code und a 8-stelliga Kopplungscode kemman daher.
2. **Am Handy (gleichs WLAN):** QR-Code mid da Kamera scannen. Beim erstn Start frogt Windows weng da Firewall – *Zugriff zulassen* klickn.
3. **Wia a App:** iPhone: *Teilen → Zum Home-Bildschirm*; Android: *App installieren*.

Du kriagst de Übasicht mid Fortschritt und Restzeit, Start/Stopp fia ⏱ Spuizeit, 🏆 Achievements und 🎁 Free Packages, de Listn mid Suach, oanzlne Spui pa Tippa, de Zoi vo de gleichzeitign Spui, des Protokoll und Meidunga (Spui hod sei Zui dareicht, Pakete dazuado, Lauf fertig).

- **Untawegs:** [Tailscale](https://tailscale.com/) auf PC und Handy installiern und de Adress nehma, wo *Tailscale* dabeisteht (100.x.x.x).
- **Sichaheit:** ob Werk aus. Jede Ofrog braucht den Kopplungscode, 10 foische Codes sperrn de Adress fia a Minutn, *Neia Code* trennt olle Handys. Achievements startn erst noch ana Bestätigung am Handy.
- **Verschlüsslung (nei in 0.7.7):** De Vabindung is HTTPS mid am Zertifikat, des der PC selba macht; de Handy-App prüft den Fingaobdruck davo aus'm QR-Code, oiso ko neamad dazwischn midlesn oda si ois PC ausgebn. *Neis Zertifikat*: *nia*, *bei jedm Programmstart* oda *olle X Dog/Wocha* – koppelte Handys übanehma's selba. A Browser warnt oamoi pro Zertifikat (selba gmacht); des is normal.
- **Entwickla:** De API fia a spätane native App steht in [docs/REMOTE_API.md](../../REMOTE_API.md).

### 📱 Handy-App fia Android und iPhone (nei in 0.6.5)

A echte App statt da Browserseitn – de gleichn Funktionen, dazua QR-Scanner, mehrane PCs und Benachrichtigunga im Hintagrund. Oa native App je Handy: Kotlin mid Googles Material 3 Expressive auf Android, SwiftUI mid Liquid Glass auf'm iPhone (`mobile/`); jeds Release liefert's mid da gleichn Versionsnumma wia des PC-Programm.

- **Android:** `SteamIdleAutomation-vX.Y.Z-Android.apk` aus'm Release ladn, aufmacha, oamoi *Unbekannte Apps installieren* erlaubn. Updates installiern si üba de oide Version.
- **iPhone:** `SteamIdleAutomation-vX.Y.Z-iOS-unsigned.ipa` ladn und mid [Sideloadly](https://sideloadly.io/) und deina eigna Apple-ID (kostnlos) installiern. Apple lasst so Apps 7 Dog laffa; Sideloadly daneiert's automatisch, solang's am PC lafft.
- **Koppln:** am PC *Einstellunga → Handy-Fernbedienung* eischoitn, in da App *PC dazuadoa → QR-Code scannen* tippn.
- **Benachrichtigunga – direkt aus da Handy-App (2.3.7):** De Handy-App hoit eana eigne Leitung zum PC, dahoam direkt und untawegs üba dei eigns Postfach. Android zoagt dafia a kloane stumme Meidung, de'st ausblendn kannst. Du suachst aus, wos gmeidt werd. Echta Push braucht a zoits Apple-Entwicklakonto und an Schlüssl in deim eigna Cloudflare-Postfach. Bis dohi entscheidt iOS, wann de App nochschaugn derf, a Meidung ko oiso späta kemma.
- **Push-Meidunga aufs Handy (1.8.8):** A Spui hod sei Zui dareicht, ois is fertig, wos is gstoppt worn, neie Gratis-Pakete san do. De Meidung dareicht di jetz aa untawegs, ohne dass de Handy-App lafft. Apple erlaubt fia Apps, de mid Sideloadly installiert worn san, koan Push. Drum kriagt de kostnlose App *ntfy* (iPhone und Android) de Meidunga. Eischoitn, den privatn Kanal oamoi in ntfy eitrogn, Test schicka.

## 🤖 KI-Assistentn (MCP) (nei in 1.1.0)

Frog a KI noch deim Idln, statt di durch Listn zum Klickn: *„Wia weit is mei Bibliothek?“*, *„Wejche 10 Spui san fast fertig?“*, *„Warum pausiert Free Packages?“*, *„Wia geht des Preis-Zui?“* – und, wennst as erlaubst, *„Stopp de Spuizeit“*.

Des Programm redt **MCP** (Model Context Protocol), den offna Standard, den Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio und vui mehra vastengan. Oa Schnittstelln fia jede KI – koane braucht a eigne.

1. *Einstellunga → KI-Assistentn (MCP) → KI-Assistentn erlaubn.*
2. Auf **Claude vabindn** → **Erweiterung in Claude aufmacha** klickn und in Claude *Installieren* bestätign. Andere KI-App: **Andere KI-Apps…**, App aussuacha und den ozoagtn Text kopiern.
3. Des Fensta zoagt drei Lampn; de dritte werd grea, sobald Claude do war. Frog Claude: *„Wia weit is mei Steam-Bibliothek?“*

- **Oiwei (bloß lesn):** Stand vo olle drei Modi mid Restzeit · de großn Listn (Tausende Spui) noch Nama, Status, Fortschritt, Stund oda offne Achievements durchsuacha · Statistik vo ana Listn · a Spui überoi findn · des Protokoll (Ghoamnisse gfuitert) · Ereignisse (Lauf fertig, Zui dareicht, Pakete dazua) · des Handbuach in 22 Sprochn.
- **Bloß mid *Steuan erlaubn*:** Spuizeit, Achievements und Free Packages startn/stoppn · Bibliothek nei ladn · Spui gleichzeitig · a Spui startn/stoppn. Achievements brauchan zuasätzlich dei *Ja* im Chat: De KI muaß vorher frogn.
- **Ob Werk aus.** Steuan is a zwoata, eigna Schoita (frogt oamoi noch).
- Horcht **bloß auf 127.0.0.1** – nix in deim Netzwerk oda im Internet kimmt hi.
- Gibt nia den Steam-Web-API-Schlüssl, Login-Cookies, den Handy-Code oda des Ghoamnis davo raus. Protokollzeiln wern gfuitert.
- 📖 [Wiki: KI-Assistentn (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-AI-Assistants) · [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md) · [Claude plugin](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin)

## ⌨️ Kommandozeiln & Server-Modus (nei in 1.5.5)

Start, stopp und beobacht ois per Textbefehl, oda lass des Programm ganz ohne Fensta laffa, zum Beispui auf am Heimserver. Steam muaß dort laffa und ogmeidt sei. Hernehma ko des bloß der Computer mid deim Benutzakonto.

```bash
steam-idle status
steam-idle start playtime
steam-idle serve playtime
```

- **Docker-Image:** `ghcr.io/rheinwolf/steam-idle-automation:server` mid Steam und am Browserfensta zum Omeidn. Omeidn muaßt di selba. Omeidung und Idln im Container san no ned mid am echtn Konto gtest.
- 📖 [Wiki: Kommandozeiln & Server-Modus](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Command-Line-and-Server)

## Fahrplan

| Version | Inhoit | Status |
|---|---|---|
| 0.0.1 | Ersta Commit: des Repository mid seina README | ✅ |
| 0.0.2 | Projektgrüst, Lizenz, Dokumentation, Übasetzunga | ✅ |
| 0.0.3 | Fix: Release-Workflow fia des SHA-256-Repository | ✅ |
| 0.0.4 | Hintagrund-Worker (`steam_api64.dll` pa `ctypes`, mehrane SDK-Versionen, optionale Achievements) | ✅ |
| 0.0.5 | Tkinter-Oberflächn, Bibliothek ladn, Fuita, Warteschlangn, Fortschrittsdatei, `start.bat` | ✅ |
| 0.0.6 | Moderns dunkls Design mid Live-Übasicht: laffade Spui, Restzeit, Fortschrittsboikn | ✅ |
| 0.0.7 | Zui-Spuizeit: jeds Spui lafft bloß bis knapp üba des Zui, de kürzestn zerst | ✅ |
| 0.0.8 | Modus „Bloß Achievements“: Achievements freischoitn, ohne Spuizeit zum Sammln | ✅ |
| 0.0.9 | Ganze Bibliothek: kostnlose Lizenzn, installierte Apps/Werkzeig, eigne AppIDs, Fuita, Fortschritt üba de ganze Bibliothek | ✅ |
| 0.1.0 | Vollständige lokale Steam-Bibliothek (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), automatische `steam_api64.dll`-Suach, Portable- & Installer-`.exe` | ✅ |
| 0.1.1 | Fix: Windows-Release-Kurztest in GitHub Actions | ✅ |
| 0.1.2 | Fix: Achievements mid Steam-SDK-1.35–1.49-DLLs (üba ISteamClient) | ✅ |
| 0.1.3 | Achievement-Tempo (Max. pro Spui & Obstand in Sek.) und auswählbara gmeinsama Speichaort (`Dokumente\Steam Idle Automation`) | ✅ |
| 0.1.4 | Vollständige Achievements-Übasicht (`freigschoit / gsamt`, Fortschrittsboikn, offne & fertige Spui, Live-Updates) | ✅ |
| 0.1.5 | Start-Knopf kennt den aktuelln Modus, Vorschau vom Achievement-Tempo | ✅ |
| 0.1.6 | Eigns `Spui gleichzeitig` fia Achievements (Standard 1), unobhängig vo Spuizeit | ✅ |
| 0.1.7 | Optionala API-Key (sofortiga Lokal-Modus + Vor-/Nochteile-Vagleich, Hybrid-Modus bleibt bei Key aktiv) | ✅ |
| 0.1.8 | Automatischs Auframa vo Steam-Restln (laara Shader-Cache & Registry bei ned installierte Spui), UI-Hiweis & Steam-Neistart pa Klick | ✅ |
| 0.1.9 | **🎁 Free Packages & Automatik-Pipeline:** Gnaue Suach & Fuita (OLLE / ohne Demos / Achievements / SteamDB-Import) → Dazuadoa (50/Std.-Hintagrund-Loop) → Reload → Achievements → Spuizeit | ✅ |
| 0.2.0 | **🎁 Free-Packages-Live-Übasicht & Sortierung noch de meistn Achievements:** 6-Spoitn-Live-Tabelln mid Grund/Detail, `🏆 Meiste Achievements zerst`, CookieJar-Fix, Session-Test & zuavalässige Cooldown-Dakennung | ✅ |
| 0.2.1 | **🎁 Free Packages unta Übasicht, aufgramte Einstellunga & Cooldown-Auto-Test:** Kompakte Übasicht & Fuita ois 3. Reita unta Übasicht (`⏱` / `🏆` / `🎁`), Web-Session & Pipeline in de Einstellunga, eistellbara 60-Sek.-Cooldown-Test & Neistart vo vorn | ✅ |
| 0.2.2 | **Gmeinsama 32-Slot-Pool, trennts Start/Stop, `0 = aus` / Endlos-Modus & Live-Stream fia OLLE Free Packages + Cache:** Unobhängige Runner fia Spuizeit, Achievements & Free Packages mid `32/32`-Warnung, Extras-Checkbox weg, Echtzeit-Stream & `free_cache.json` ohne `x/50`-Grenz | ✅ |
| 0.2.3 | **Lernade ETA in olle 3 Modi (`eta_stats.json`):** Restdauer & Fertig-Zeitpunkt fia Spuizeit, Achievements & Free Packages (mid groba Startschätzung & mehrdogiga Rhythmus-Kalibrierung, de oiwei gnaua werd) + Live-Scan-ETA | ✅ |
| 0.2.4 | **Virtualisierte Komplett-Listn (`VirtualTable`, 60 FPS fia 66.000+ Eiträg):** Oids 450-Zeiln-Limit weg – olle gladna Free Packages mid `#`-Rangspoitn & Live-Zeilnbereich zum Scrolln + virtualisierte Spuizeit-/Achievement-Tabelln & `packageinfo.vdf`-Cache | ✅ |
| 0.2.5 | **Auto-Aktualisierung (Start & im Lauf) + Standby-Modus:** Ladt beim Start oiwei frisch, aktualisiert im Lauf regelmäßig (Standard 3 Min.) und direkt noch Free-Packages-Claims und wart noch'm Obschluss in **⏸ Standby** auf neie Spui, bis ma vo Hand stoppt | ✅ |
| 0.2.6 | **Ausfoisichera 100-%-Free-Packages-Scanner:** Automatischs `HTTP 429`-Obwartn mid Live-Countdown & passadm Tempo und Auto-Retry bei `5xx` / Timeouts / `IncompleteRead` & laare Zwischnseitn, damit Scans üba 10.000–66.000+ Pakete ohne Obbruch bis 100 % durchlaffa | ✅ |
| 0.2.7 | **Zeilnmarkierung + Doppelklick auf Steam-Seitn, Worker-UTF-8-Fix & 100-%-Scan:** Klick markiert de ganze Zeiln, Doppelklick (`Enter`) macht de Steam-Store-Seitn auf; `cp1252`-Crash im Worker behobn; deterministischa `Released_DESC`-Scan ohne ~30-%-Relevanz-Duplikate + Session-Warnung, de nix blockiert | ✅ |
| 0.2.8 | **Eibauta Steam-Mini-Browser-Login & automatische 24-Std.-Daneierung (`steam_login.py`):** Oa-Klick-Button `🌐 Steam-Login` (Edge/Chrome/Brave) liest & prüft `sessionid` + `steamLoginSecure` automatisch ohne F12-DevTools + stade 24-Std.-Daneierung im Hintagrund | ✅ |
| 0.2.9 | **Mini-Browser Windows-11-Edge-Fix:** Behebt den z'frian Obbruch durch Edges Compat-Layer-Relaunch (`--edge-skip-compat-layer-relaunch`), übawacht Fensta direkt pa CDP, macht sauba üba `Browser.close` zua ohne oide Prozesse und leit auf de Steam-Store-Startseitn um | ✅ |
| 0.3.0 | **Eistellbars fortlaffads Debug-Protokoll (`debug_log.py`):** 3 Stufn zum Aussuacha (**Aus** / **Bloß Wichtigs** / **Komplett OIS** mid `worker --debug`, HTTP/CDP/Pool/Crash-Hooks) in ana fortlaffadn `steam_idle.log` mid Laarzeiln-Trenna bei jedm Neistart, automatischa Ghoamnis-Schwärzung & schnella **📜 Protokoll**-Toolbar | ✅ |
| 0.3.1 | **Cooldown-sichers 3×-Auto-Übaspringa & klickbare „Übasprunga“-Detail-Listn:** Übaspringt oanzlne ned eilösbare / regional gsperrte Free Packages automatisch noch 3 bestätigte Oanzl-Oblehnunga (mid rotierade Cooldown-Probes), speichert olle Gründ in `claimed_free.json` und macht **`X übasprunga ↗`** unta **Dazuado** oklickbar (Fuita, Suach, Steam-Link & **↻ No amoi probiern**) | ✅ |
| 0.3.2 | **Oiwei sichtbare, größane & kontrastreiche Scrollboikn:** 10-%-Mindesthöh (`virtual_table.py`) aa bei 25.000–100.000+ Zeiln (nia wieda 1-px-Strich), broata (~19 px) stahlblaua Steam-Stil mid Griff-Linien, vorrangige Rechts-Vaankerung und dauerhafta Scrollboikn im **📜 Protokoll**-Tab | ✅ |
| 0.3.3 | **Rechtsklick-Kontextmenü zum Übaspringa vo Hand:** Rechtsklick auf jeds Paket in **🎁 Free Packages** biat **⏭ Paket übaspringa** (bzw. rückgängig), Steam-Link & ID-Kopie – wirkt sofort aa im laffadn Cooldown und steht ois **👤 Vo Hand übasprunga** in **`X übasprunga ↗`** | ✅ |
| 0.3.4 | **Zuafälliga Gsamtlistn-Kontrolltest gegn 3+ gsperrte Pakete hintaranand:** Prüft vor am Cooldown bei 3× `HTTP 500` bis zu 2 frische Zuafallspakete aus'm gsamtn Katalog (aa bei 10+ gsperrte Spui ganz obn koa Hängableibn; Cooldown-Probes aa zuafällig) | ✅ |
| 0.3.5 | Schiefgangane Zuafallstests springa an eanan oidn Platz zruck (koane hängadn greana Zeiln), klarane Tabellnfarbn | ✅ |
| 0.3.6 | Achievements-Reihnfoig zum Aussuacha (7 Modi + Live-Neimischn) | ✅ |
| 0.3.7 | Achievements-Tabelln passt 1:1 zua Start-Warteschlangn, Rechtsklick „no amoi prüfn“ | ✅ |
| 0.3.8 | Stabile Version fia olle Plattformen: Windows x64, macOS Apple Silicon, Linux x86_64 und ARM64 | ✅ |
| 0.3.9 | Dunkle Windows-Titelleistn, saubane Auswahllistn, Rechtsklick-Start/-Dazuadoa vo oanzlne Eiträg | ✅ |
| 0.4.0 | Free Packages schiam neie Spui live in Spuizeit und Achievements | ✅ |
| 0.4.1 | Fix: Des Zuamacha vo am maximiertn Fensta klickt nimma ins Fensta dahinta | ✅ |
| 0.4.2 | Neie Ausgob: native Flutter/Dart-Desktop-App | ✅ |
| 0.4.3 | Flutter-Ausgob: olle Funktionen vo da Python-App, dazua Regressionstests | ✅ |
| 0.4.4 | Flutter-Ausgob: olle Einstellunga, Cover-Cache, vollständigs Debug-Protokoll und Windows-Installer | ✅ |
| 0.4.5 | Free Packages: Live-Statistik, Scan-Einstellunga direkt vor Ort, 8 Sortierunga | ✅ |
| 0.4.6 | Free-Packages-Listn gricht: Achievements, Sortierung, Pausngründ, Nama, AppID und Auswahl | ✅ |
| 0.4.7 | Flutter: Einstellunga, de bloß gspeichert worn san, wirkn jetz wirklich, Sichaheitsfrong, „Listn zoagn“ und „Sitzung testn“ | ✅ |
| 0.4.8 | Flutter: Rechtsklick-Menüs, komplette Übasprunga-Listn, Erklärtexte, eigna Datnordna, Store-Scan-Reihnfoig | ✅ |
| 0.4.9 | Flutter-App auf Englisch und Deutsch mid Sprochumschoita | ✅ |
| 0.5.0 | Python-App: Reihnfoig vo da Free-Packages-Listn, Status-Reita und klickbare Kachln | ✅ |
| 0.5.1 | Spui, de Steam oblehnt, wern im Achievements-Lauf übasprunga | ✅ |
| 0.5.2 | Trennte Installer fia Python und Flutter, richtige Versionsogabn | ✅ |
| 0.5.3 | Python/Tkinter und Flutter/Dart wern zwoa eignständige Programme | ✅ |
| 0.5.4 | De ganze Bibliothek werd wieda gfundn (Steams neia aufteilta appinfo-Cache) | ✅ |
| 0.5.5 | Spuizeit-Reihnfoig (wenigste Restzeit zerst) und zuavalässiga Stopp am Zui | ✅ |
| 0.5.6 | Oa Listn in Startreihnfoig, Achievements-Reita, Flutter Portable ois oa EXE | ✅ |
| 0.5.7 | 📱 Handy-Fernbedienung fia boade Programme | ✅ |
| 0.5.8 | Kombi-Setup fia boade Programme; jeds Setup is aa da Updater | ✅ |
| 0.5.9 | A Suachfeid in jeda Tabellnspoitn | ✅ |
| 0.6.0 | Steams echts Limit fia Gratis-Lizenzn, HTTP-403-Fix, olle 84 Ergebniscodes | ✅ |
| 0.6.1 | Portable-Versionen fia Linux (AppImage) und macOS (ZIP) | ✅ |
| 0.6.2 | Eigne Spui aus'm Steam-Konto, Vorobprüfung vor'm Dazuadoa, Ignoriern-/Wunschlistn-Fuita | ✅ |
| 0.6.3 | Gschützte Achievements wern übasprunga, Schutz fia Ruckdastattunga | ✅ |
| 0.6.4 | Steam-Login-Cookies in da Windows-Anmeldeinformationsverwaltung | ✅ |
| 0.6.5 | 📱 Handy-App fia Android und iPhone | ✅ |
| 0.6.6 | Free Packages: bloß Gratis-Aktionen, Demos wirklich aus | ✅ |
| 0.6.7 | Achievement-Osicht pro Spui: oanzlne Achievements freischoitn oda sperrn | ✅ |
| 0.6.8 | Natürlichs Freischoitn: häufigste zerst, zuafällige Pausn | ✅ |
| 0.6.9 | Wächta-Modus: hoit zeitlich begrenzte Gratis-Aktionen automatisch | ✅ |
| 0.7.0 | Gratis-Lizenzn auframa | ✅ |
| 0.7.1 | Sammlkartn farmen | ✅ |
| 0.7.2 | Idln pausiert, während'st selba spuist | ✅ |
| 0.7.3 | Nimmt Steams eigne steamclient64.dll | ✅ |
| 0.7.4 | Vui Steam-Keys auf oamoi eilösn | ✅ |
| 0.7.5 | Wunschlistn und Ogebots-Alarm | ✅ |
| 0.7.6 | Speichaplatz und Installationen | ✅ |
| 0.7.7 | Verschlüsslte Handy-Fernbedienung (TLS mid Zertifikats-Pinning) | ✅ |
| 0.7.8 | Spuistand-Vawoitung | ✅ |
| 0.7.9 | Laffade Spui zoagn den aktuelln Lauf nimma doppelt | ✅ |
| 0.8.0 | Optionals Auframa vo da Bibliothek, gscheidas Auframa vo de Gratis-Lizenzn | ✅ |
| 0.8.1 | Gscheidane mehrstufige Restzeit-Schätzung, de dein Rhythmus lernt | ✅ |
| 0.8.2 | Zertifikate aus bewährte Bibliothekn (koa eigne Kryptografie) | ✅ |
| 0.8.3 | Idle-Zui „Preis pro Stund“ | ✅ |
| 0.8.4 | Prüfte Updates, sicharane Handy-Fernbedienung, Code-Scan prüft | ✅ |
| 0.8.5 | Statistik-Dashboard mid Kontowert | ✅ |
| 0.8.6 | Community-Standards, Vorlagn und a Wiki in 17 Sprochn | ✅ |
| 0.8.7 | Vollständigs Wiki: 12 Seitn in 17 Sprochn | ✅ |
| 0.8.8 | Wiki fia'n Moment zruckgnumma | ✅ |
| 0.8.9 | Free Packages laffa noch am Internetausfoi weida | ✅ |
| 0.9.0 | Vollständigs Wiki: 12 Seitn in 17 Sprochn | ✅ |
| 0.9.1 | Autostart mid'm PC, Weidamacha noch'm Neistart, Offline-Alarm am Handy | ✅ |
| 0.9.2 | DLC und Mods ohne eana Basisspui wern dakannt | ✅ |
| 0.9.3 | Kostnlose Basisspui zerst, kostnpflichtige übasprunga, „Übasprungane no amoi probiern“ gricht | ✅ |
| 0.9.4 | Gschützte Achievements no amoi probiern, Nei-ladn-Dialog fia Free Packages | ✅ |
| 0.9.5 | Free-Packages-Cache lesbar gspeichert (oa Eitrog pro Zeiln) | ✅ |
| 0.9.6 | Gschützte Achievements no amoi probiern pa Menü im eigna Reita | ✅ |
| 0.9.7 | Ehrliche Zähla beim Suacha, Dialoge genga üba'm App-Fensta auf | ✅ |
| 0.9.8 | A klara Grund fia jede Store-Seitn ohne Gratis-Lizenz | ✅ |
| 0.9.9 | Setup macht des laffade Programm zerst zua, bhoit de Desktop-Vaknüpfung, Design-Alpha-Look | ✅ |
| 1.0.0 | Early Access werd dakannt, Steam entscheidt üba des Aktivierungslimit | ✅ |
| 1.0.1 | Design-Alpha-Setup zoagt a Live-Listn vo de kopiertn Dateien | ✅ |
| 1.0.2 | Obsturzsichers Speichan in boade Apps, Release-Sperr | ✅ |
| 1.0.3 | Pakete wern in da Reihnfoig vo da Listn dazuado | ✅ |
| 1.0.4 | Jeds Release baut gnau den Commit, der's gstart hod | ✅ |
| 1.0.5 | Koa foischs „Sitzung obglaffa“ an Steams Limit | ✅ |
| 1.0.6 | Einstellungsseitn in bis zu drei Spoitn auf broade Buidschirm | ✅ |
| 1.0.7 | Gsamt-Restzeit fia olle drei Modi | ✅ |
| 1.0.8 | Kombinierts Zui, Zui während'm Lauf live ändern | ✅ |
| 1.0.9 | Achievement-Zählung wia im Steam-Profil (zum Ausschoitn) | ✅ |
| 1.1.0 | 🤖 KI-Assistentn (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … kenna des Programm lesn und (optional) steuan | ✅ |
| 1.1.1 | „Claude Desktop vabindn“ findt den nein Claude-Datnordna | ✅ |
| 1.1.2 | Lafft nebn da Uhr weida (Tray-Symbol mid Übasicht), merkt si des Fensta | ✅ |
| 1.1.3 | Steam-Profil-Prüfung in de Einstellunga erklärt und nei zum Startn; Profil-Zoi gricht | ✅ |
| 1.1.4 | Fahrplan wieda vollständig, jeds Release werd a GitHub-Deployment | ✅ |
| 1.1.5 | Windows-.exe mid eignm Bootloader und Datei-Infos (Hersteller Rheinwolf), weniga Defender-Fehlalarme | ✅ |
| 1.1.6 | Jeds Release kriagt aa sei Package; oide Releases ois Deployments nochtrogn | ✅ |
| 1.1.7 | Jede JSON-Datei lesbar und sortiert A–Z / 0–∞, neie Eiträg an eanan Platz | ✅ |
| 1.1.8 | Native Windows-ARM64-Downloads fia boade Programme (Steam-Worker bleibt x64) | ✅ |
| 1.1.9 | Den ganzn Steam-Katalog cachen (auffrischn / nei baun) und eigna Cache-Ordna | ✅ |
| 1.2.0 | Katalog kennt jede App (Demos, DLC, Mods …) mid Store-Ogabn und Statistik-Fensta | ✅ |
| 1.2.1 | Oa gmeinsams Änderungsprotokoll: gmeinsame Änderunga bloß oamoi | ✅ |
| 1.2.2 | Handy-Kopplung mid Windows verschlüsslt, Oamoi-Codes, PC werd wiedagfundn, eigns TOTP-Passwort, App-Startbuidschirm | ✅ |
| 1.2.3 | Flutter-Fix: Des Verschlüssln vo oide Einstellunga blockiert config.json nimma | ✅ |
| 1.2.4 | Oa animierts Windows-Setup fia boade Programme (x64/ARM64), Einzeldateien in ana ZIP | ✅ |
| 1.2.5 | Update in Sekundn ohne Installer: Download im Hintagrund, oa Klick, laffade Spui laffa weida | ✅ |
| 1.2.6 | Flutter-Programm auf Linux und macOS, je oa Setup fia Linux (.run) und macOS (.dmg) | ✅ |
| 1.2.7 | Steam-Omeidung übasteht Updates, wenn ma's Login-Fensta zuamacht, klemmt da Knopf nimma | ✅ |
| 1.2.8 | Steam-Profil-Prüfung umfasst wieda den ganzn Katalog (Zoin zerst, 429 bremst) | ✅ |
| 1.2.9 | Steams eigne steamclient64.dll is überoi Standard (Spui-DLL = Debug-Option) | ✅ |
| 1.3.0 | Jeds Deployment nennt sei Version, koane Lückn mehr | ✅ |
| 1.3.1 | Olle Caches in ana SQLite-Datei (steam_cache.db), Cache-Vawoitung in de Einstellunga | ✅ |
| 1.3.2 | Vollständigs Windows-Release vo 1.3.1 (Flutter-Tests aa unta Windows) | ✅ |
| 1.3.3 | Oiwei de neieste SQLite in boade Programme, Version in da Cache-Vawoitung | ✅ |
| 1.3.4 | Cache-Vawoitung live und richtig, Free-Packages-Cache mid olle Artn | ✅ |
| 1.3.5 | Vorob-Windows-Setup fia jedn Pull Request (vor'm Release testn) | ✅ |
| 1.3.6 | AES-256-Verschlüsslung vo olle Ghoamnisse auf jedm System + Umzugspaket (Argon2id) | ✅ |
| 1.3.7 | Statistik- & Achievement-Editor (Werte ändern wia SAM/SGI, Sicherunga, 20 Optionen) | ✅ |
| 1.3.8 | Idle-Zeitpläne: wann jede Funktion laffa derf (Regln, pro Funktion, Zeitraum) | ✅ |
| 1.3.9 | Spuiständ außahoib vo da Steam Cloud aus da Ludusavi-Datnbank | ✅ |
| 1.4.0 | Python-Oberflächn in 17 Sprochn, foigt da Systemsproch | ✅ |
| 1.4.1 | Savegame-Editor (JSON/INI/XML/plist/SQLite/Registry/Hex, Sicherung vor jeda Änderung, 22 Optionen) | ✅ |
| 1.4.2 | Native iPhone-App mid Liquid Glass (iOS 26), neie App-Symbole, 26 Design-Optionen | ✅ |
| 1.4.3 | Flutter-Oberflächn in 17 Sprochn, foigt da Systemsproch | ✅ |
| 1.4.4 | Fix: Python-Fensta is bei „Update suacha“ eigfrorn | ✅ |
| 1.4.5 | Fix: Free Packages zoagt koane unvaöffentlichtn („Demnächst“) Spui mehr | ✅ |
| 1.4.6 | Cache & Steam-Katalog an oam Platz, Profil-Prüfung fangt nimma bei da Bibliothek nei o | ✅ |
| 1.4.7 | Eigna Reita Spuiständ: ganze Bibliothek durchsuacha, Spuiständ mid oam Klick bearbeitn, sichern oda aufmacha; Rechtsklick → Spuistand bearbatn | ✅ |
| 1.4.8 | Fix: Mausradl hod des Fensta hinta am Dialog midgscrollt | ✅ |
| 1.4.9 | Reita Store-Suach: ganza Steam-Katalog, Fuita, Vorlagn, Bibliotheksspui ausblendn | ✅ |
| 1.5.0 | Update-Fensta zoagt gmeinsame Änderunga; Oa-Klick-Update aa bei Installation fia olle Benutza | ✅ |
| 1.5.1 | Free Packages: Feinfuita noch Bewertung, Tags und Sproch, Playtests, Pause beim Spuin | ✅ |
| 1.5.2 | Idln pausiert, während'st auf am andern Gerät spuist (z. B. Steam Deck) | ✅ |
| 1.5.3 | Sammlunga fuin si noch Regln vo selba (Demos, 100 %, Genre, Tags, Bewertung …), mid Vorschau und Backup | ✅ |
| 1.5.4 | Freischoit-Tempo wia durchgspuit: Reihnfoig und Pausn aus weltweite Quotn oda'm öffentlichn Profil vo am Freind | ✅ |
| 1.5.5 | Kommandozeiln und Server-Modus ohne Fensta, dazua a Docker-Image mid Steam | ✅ |
| 1.5.6 | KI-Assistentn aa im Flutter-Programm; echts Claude-Plugin in jedm Release; Vabindn-Fensta mid Lampn | ✅ |
| 1.5.7 | Spuiständ im Klartext, Cheat-Menü fia 20 Spui, Mods aus'm eigna GitHub-Repository (bloß Offline-Spui) | ✅ |
| 1.5.8 | Neis Python-Fensta (Qt) mid Designs, Farbumlauf und flüssigm Scrolln; des klassische Fensta bleibt zum dareicha | ✅ |
| 1.5.9 | Zwischn eigne Steam-Kontn ohne Passwort wechsln; jeds Konto mid eigne Listn und Einstellunga | ✅ |
| 1.6.0 | Oa animierts Setup fia Linux: boade Programme, x86_64 und ARM64 in oana Datei | ✅ |
| 1.6.1 | Sammlkartn, Inventar und Community-Markt in oam Fensta: Preis, Edelstoa-Werte, fehlade Kartn, Vakaffa bloß noch deim Ja | ✅ |
| 1.6.2 | Helfa fia Steam-Events: wos da Sale gratis gibt, wos no offn is, Termine und Erinnerunga; Entdeckungslistn auf Wunsch | ✅ |
| 1.6.3 | Screenshots vawoitn (sichern, zruckhoin, exportiern, dazuadoa) und Workshop-Dateien mid de Restln vo deinstallierte Spui | ✅ |
| 1.6.4 | Idle-Zui „so lang, wia ma zum Durchspuin braucht“ (IGDB oda eigne Zeitn) mid Spoitn in da Bibliothek | ✅ |
| 1.6.5 | Schnellste 100 % in da Bibliothek, Oleitungssuach fia jeds Achievement, Diagramm vo deine Freischoitunga | ✅ |
| 1.6.6 | Freie Achievement-Plätz fia Spuizeit hernehma | ✅ |
| 1.6.7 | Flutter-Programm: noch am Update sofort zum Bedienen, laffade Spui bleibn sichtbar, Fensta geht auf'm richtign Monitor auf | ✅ |
| 1.6.8 | Fehlade Spuibuidl vo Steam und SteamGridDB, Buidl in da Python-Bibliothekslistn | ✅ |
| 1.6.9 | Steam-Familie: ausgliehne Spui mid Bsitza und vorsichtige Regln fias Idln | ✅ |
| 1.7.0 | Olle nein Funktionen zam gtest: teilte Plätz, kloane Fensta und deutsche Restln gricht | ✅ |
| 1.7.1 | Update-Fensta mid'm ganzn Änderungsprotokoll in deina Sproch; ned fertige Releases wern übasprunga | ✅ |
| 1.7.2 | Neis Fensta: flüssigs Scrolln, Fuita ohne Wartezeit, Buidl vorob gladn; Spui laffa beim Fenstawechsl weida | ✅ |
| 1.7.3 | Des Setup aktualisiert, während Spui laffa | ✅ |
| 1.7.4 | Auf Wunsch de Buidl vom ganzn Steam-Store im Voraus: Größ vorher gmessn, ohoitn und weidamacha | ✅ |
| 1.7.5 | Spui ohne Lizenz geitn ois prüft, statt ewig offn zum Bleibn | ✅ |
| 1.7.6 | Zeilnnumman ganz links in jeda Spuilistn, bloß ois Orientierung beim Scrolln | ✅ |
| 1.7.7 | Automatische Updates: aus, bloß ladn oda vo selba installiern, mid eigne Suachzeitn und ohne Windows-Obfrog | ✅ |
| 1.7.8 | Store-Buidl ladn wieda, nochdem Steam sein Buidl-Server umzogn hod, und Fehla nennan den wahrn Grund | ✅ |
| 1.7.9 | Des neie Fensta is sortiert und kompakt: eigne Menüeiträg, zentrierte Einstellunga, Zoom fia Listn und Fensta | ✅ |
| 1.8.0 | Automatische Updates wartn nimma auf Free Packages, des danoch dort weidamacht, wo's war | ✅ |
| 1.8.1 | Free Packages lafft noch am Update aa dann weida, wenn de Steam-Omeidung ned gspeichert is | ✅ |
| 1.8.2 | Spuizeit werd bloß oamoi zoit: richtige Stund noch Update, Stopp und Pause | ✅ |
| 1.8.3 | Olle Ordna in oana Übasicht: jedn an an eigna Ort vaschiam, sicha kopiert und vaglicha | ✅ |
| 1.8.4 | Neie Gratis-Pakete kemman live aus Steams Änderungslistn und stenga ganz vorn in da Schlangn | ✅ |
| 1.8.5 | Updates kenna si pa Push meidn, statt gsuacht zum Wern; de feste Suach-Uhrzeit is weg | ✅ |
| 1.8.6 | Noch am Update kimmt des Fensta maximiert und auf seim Monitor zruck, aa wenn's minimiert war | ✅ |
| 1.8.7 | Des Symbol nebn da Uhr is do, solang des Programm lafft | ✅ |
| 1.8.8 | Push-Meidunga aufs Handy, aa wenn de Handy-App zua is, dazua a Alarm, wenn der PC stad werd | ✅ |
| 1.8.9 | Kartn-Markt: höchsts Kaufgebot, neie Preis fia eigne Ogebote, Booster-Packs macha und aufreißn, Community-Omeidung gricht | ✅ |
| 1.9.0 | Durchspuizeit, Steam Deck und ProtonDB in da Store-Suach und de Sammlungs-Regln, Vorlagn „Gmoastat“ und „Obbrocha“ | ✅ |
| 1.9.1 | Obzeichn zoagn, wejche fehladn Kartn da Bot vo SteamCardExchange auf Lager hod, mid Link (es wern koane Tauschogebote vaschickt) | ✅ |
| 1.9.2 | Steam Deck: A Decky-Plugin zoagt den Idle-Status im Spuimodus und start oda stoppt den PC | ✅ |
| 1.9.3 | Inventar ois großa Reita: fuitern, schützn und ois vakaffa, wos'd nia hernimmst | ✅ |
| 1.9.4 | Stolperdraht: De App merkt selba, wenn Steam koa Spuizeit zoit oda andere Stund zoagt | ✅ |
| 1.9.5 | Ranglistn-Jaga auf da Statistikseitn: Gsamtspuizeit, laffada Countdown zum nächstn Zui, eigna Rang-Titel | ✅ |
| 1.9.6 | Jedn Moang a Bericht aufs Handy: Stund, neie Gratis-Spui, Achievements und Fehla seit gestan | ✅ |
| 1.9.7 | Oa Knopf stoppt ois, a zwoata macht zuasätzlich des Programm richtig zua | ✅ |
| 1.9.8 | Johresruckblick: de Personalakte vo deim PC mid Stund, Schichtn und Arbatszeignis, bloß aus aufzeichnete Datn | ✅ |
| 1.9.9 | Meidung, wennst selba a 33. Spui startst; a Idle-Spui ko Platz macha | ✅ |
| 2.0.0 | Steam-Omeidung daneiert si rechtzeitig selba; lafft's doch ob, wart bloß Free Packages | ✅ |
| 2.0.1 | Ranglistn-Jaga aa im klassischn Fensta, überoi de gleiche Gsamtspuizeit, des Steam-Limit in deina Sproch erklärt | ✅ |
| 2.0.2 | Vui weniga Arbatsspeicha: Da Steam-Katalog liegt bloß no oamoi im RAM, auf Wunsch bloß sei aktiva Teil | ✅ |
| 2.0.3 | Bei Steam üba's Handy omeidn: Oa Tippa macht de Steam-App auf, Free Packages macht weida | ✅ |
| 2.0.4 | Schnellana Start vom Python-Programm: erst Fensta, Übasicht und laffade Spui, da Rest nochanand | ✅ |
| 2.0.5 | iPhone-App: Jede Kartn und jeds Spui macht a Seitn auf, iOS-27-Design, Live-Aktivität, Widgets, Siri; de gleichn Seitn auf Android | ✅ |
| 2.0.6 | iPhone-App hoaßt jetz *Idle Remote*, Demo ohne PC, vorbereit fia TestFlight und AltStore PAL | ✅ |
| 2.0.7 | Flüssigs neis Fensta vom Python-Programm: Designs, Seitn und Listn reagiern sofort, laffade Spui san grea | ✅ |
| 2.0.8 | Playlists mid bis zu 32 Liablingsspui, de laffa, bis'd as stoppst, und a Modus bloß fia zoite Spui | ✅ |
| 2.0.9 | PC-Beleichtung (RGB): Tastatur, Maus und Lüfta zoagn den farbign Umlauf vom Fensta | ✅ |
| 2.1.0 | Spuizeit-Listn mid de Reita Olle, Offn, Fertig und Übasprunga, oiwei live | ✅ |
| 2.1.1 | Store-Suach noch günstige Spuipakete mid Preis pro neim Spui, markierte Spui kemman zam in'n Steam-Warnkorb | ✅ |
| 2.1.2 | Steam Ladder im Ranglistn-Jaga: dei Platz in Welt, Region und Land und wen'st ois Nächsts übahoist | ✅ |
| 2.1.3 | Ordna-Umzug: Boikn lafft durchgehend; Pop-ups genga dort auf, wo des Programm is; ganzs Änderungsprotokoll offline | ✅ |
| 2.1.4 | Oa Buidl-Bestand fia olle Fensta; Spuilistn, Wunschlistn, Inventar und Preis san noch'm Start sofort do; olle Caches in oana Tabelln | ✅ |
| 2.1.5 | Oidn Datnordna noch neim Windows vabindn: werd dakannt und zamgführt, nix werd übaschriebn | ✅ |
| 2.1.6 | Handy-Fernbedienung untawegs ohne VPN: üba a Postfach im eigna kostnlosn Cloudflare-Konto; Tailscale bleibt ois Option mid Schritt-fia-Schritt-Huif | ✅ |
| 2.1.7 | Idle-Spui macha vo selba Platz, wennst a Spui startst, es bleibt bei 32; koane 33 Spui noch am Update | ✅ |
| 2.1.8 | Achievements wern während am Lauf bloß oamoi zoit; Spuizeit und Statuszeiln passn zua offna Osicht; des klassische Fensta zeichnt ohne Ruckln | ✅ |
| 2.1.9 | Paket-Katalog: jeds Paket auf Steam in da Cache-Datnbank, frisch ghoitn durch Steams Änderungslistn | ✅ |
| 2.2.0 | Änderungsprotokoll: ned fertige Versionen san markiert, und jede äitane Version lasst si zruckhoin | ✅ |
| 2.2.1 | Tabelln im Achievements-Reita: Bibliothek, Free Packages und olle Spui auf Steam, jeweils mid dem, wos des Steam-Profil zoit | ✅ |
| 2.2.2 | Handy-Fernbedienung: De Adresslistn sogt, wos mid Cloudflare is und ob's eigricht is | ✅ |
| 2.2.3 | Handy-Fernbedienung: oa Kartn fia dahoam und untawegs, feste Adress und Ozeig vom aktuelln Weg | ✅ |
| 2.2.4 | Handy-App: start direkt beim Haupt-PC, de Übasicht lasst si ausschoitn, da Vabindungsweg werd ozoagt | ✅ |
| 2.2.5 | Neie README: Obzeichn, App-Symbol und Buidl | ✅ |
| 2.2.6 | Handy-App: Ping-Knopf mid de Millisekundn zum PC und zruck, Änderungslistn pa Tippa auf de App-Version | ✅ |
| 2.2.7 | Teilte Plätz: Des Spui, des am weitastn vom Zui weg is, pausiert, a fast fertigs wart noch am Neistart nimma | ✅ |
| 2.2.8 | Oa Fensta fia des PC-Programm, des mid Qt; klassischs Fensta und Flutter-Programm fia'n PC kriagn a Obschieds-Release | ✅ |
| 2.2.9 | Oa Programm fia'n PC, Teil 1: Des Flutter-Programm werd nimma baut | ✅ |
| 2.3.0 | Oa Programm fia'n PC, Teil 2: Quellcode weg | ✅ |
| 2.3.1 | Oa Programm fia'n PC, Teil 3: Da Rest is weg | ✅ |
| 2.3.2 | Oa Programm fia'n PC: Des Flutter-Programm is nimma dabei, de Handy-Apps bleibn | ✅ |
| 2.3.3 | Ping-Verlauf: Jede Messung werd auf'm PC gspeichert, in boade Richtunga, und in da Handy-App ozoagt | ✅ |
| 2.3.4 | Neie Buidl in da README: Oa Programm fia'n PC | ✅ |
| 2.3.5 | Updates guad sichtbar: Knöpf in da Titelleistn, Windows-Benachrichtigung mid Countdown und a Kartn, solang des Fensta weg is | ✅ |
| 2.3.6 | Fehla aus'm Oidog: Dateien in Benutzung, vo Steam oglehnte Spui und de Omeidung am Markt | ✅ |
| 2.3.7 | Benachrichtigunga direkt aus da Handy-App, ohne ntfy: auf Android sofort, fia's iPhone vorbereit | ✅ |
| 2.3.8 | Inventar dauerhaft gmerkt: Inhoit, Preis, Preisverlauf und auf Wunsch da ganze Steam-Markt | ✅ |
| 2.3.9 | Des Fensta friert beim Aufmacha vom Changelog nimma ei | ✅ |
| 2.4.0 | Verlauf je Gegnstand im Inventar: wia vui du ghabt host, wos er kost hod und wann | ✅ |
| 2.4.1 | Es gibt bloß no zwoa Nama: Desktop-App und Handy-App | ✅ |
| 2.4.2 | Des Fensta friert beim Ladn vom Inventar nimma ei; da Steam-Markt sogt, auf wos er wart | ✅ |
| 2.4.3 | Olle Cache-Einstellunga vo da ganzn App stengan sortiert an oana Stell in de Einstellunga | ✅ |
| 2.4.4 | Auf Wunsch da Preisverlauf vo olle Gegnständ auf'm Steam-Markt, und trennte Obständ zum Auffrischn fia eigne Gegnständ und ganzn Markt | ✅ |
| 2.4.5 | Achievements vo am fehladn DLC hoitn den Lauf nimma auf, und des Programm zoagt, in wejchm DLC da Rest steckt und wos des kost | ✅ |
| 2.4.6 | Free Packages suacht zu jedm Spui de Gratis-DLCs und löst's direkt danoch ei | ✅ |
| 2.4.7 | Free Packages zoit wieda richtig: koane „no ned gladna“ Pakete mehr, de scho lang in da Listn stengan | ✅ |
| 2.4.8 | Handy-App: des Protokoll ois Mini-Terminal | ✅ |
| 2.4.9 | Ranglistn-Jaga: bloß zoite Spui vagleicha, Stund live auf'm iPhone | ✅ |
| 2.5.0 | Android-App: vo Grund auf nei im Pixel-Look | ✅ |
| 2.5.1 | Internet-Ausfoi: De Spui laffa weida, danoch vagleicht de App mid Steam, und a Info-Tafl auf'm Handy zoagt des Ergebnis | ✅ |
| 2.5.2 | De Android-App aktualisiert si selba, direkt nebn'm Changelog; de iPhone-App sogt, wenn's a neie Version gibt | ✅ |
| 2.5.3 | Weniga Hänga: Free Packages, Inventar und Statistik hoitn des Fensta nimma auf | ✅ |
| 2.5.4 | Freischoit-Tempo noch echte Profile: mehrane Profile, Vorschau je Spui, eigns Profil je Spui, ruhige Nächt | ✅ |
| 2.5.5 | Spuiständ vo Spui, de ned vo Steam san, und sicharane Sicherunga vo Spuiständ in da Windows-Registry | ✅ |
| 2.5.6 | Blitzstart: Des Fensta geht auf, sobald de Übasicht steht, de andern Seitn kemman in am ruhign Moment noch | ✅ |
| 2.5.7 | Handys vawoitn: Listn vo olle koppeltn Handys, Rechte fia jeds (bloß lesn, steuan, Admin), oanzln obmeidn | ✅ |
| 2.5.8 | Messenger zwischn PC und Handys: Einzl- und Gruppnchats, Ende-zu-Ende verschlüsslt | ✅ |
| 2.5.9 | Achievement-Sets mid Boikn und eignm Zui; des Freischoitn vo Hand lasst weg, wos ned zum dareicha is | ✅ |
| 2.6.0 | Meidunga an Discord, Telegram, Home Assistant oda a eigne Adress, je mid eigna Meidungsauswahl und Testknopf | ✅ |
| 2.6.1 | A Merklistn fia Gegnständ auf'm Steam-Markt mid Preisalarm auf PC und Handy | ✅ |
| 2.6.2 | Koa seltna Obsturz mehr, während des Fensta auf- oda zuageht | ✅ |
| 2.6.3 | iPhone-App: Da Messenger geht in da Demo und sogt Bescheid, wenn da Schlüsslbund zua is | ✅ |
| 2.6.4 | Zoagt und meidt Gratis-Spui bei Epic, GOG und Prime Gaming, mid Oblaufdatum und Link zua Ladn-Seitn | ✅ |
| 2.6.5 | Doppelte Sammlkartn oans zu oans mid Freind tauschn | ✅ |
| 2.6.6 | Selbstzerstörungsmodus: de ganze Bibliothek gleichzeitig | ✅ |
| 2.6.7 | Behobn: Foische Übaschriftn in de Einstellunga | ✅ |
| 2.6.8 | Johresruckblick mid Seitn „Steam Replay“: Steams eigne Zoin nebn dene vo da App | ✅ |
| 2.6.9 | Behobn: Selbstzerstörungsmodus auf'm Mac | ✅ |
| 2.7.0 | Behobn: Oa Eitrog in Taskleistn und Startmenü vo Windows | ✅ |
| 2.7.1 | Behobn: Des Setup gibt nimma weng am Programm auf, des scho lang zua is | ✅ |
| 2.7.2 | Handy vo überoi koppln, üba mobile Datn und mid VPN | ✅ |
| 2.7.3 | Des iPhone zoagt sein eigna Nama, und de ausgsuachtn Nochkommastelln geitn überoi | ✅ |
| 2.7.4 | Des Protokoll am Handy is live und so lang, wia'st as mogst | ✅ |
| 2.7.5 | Android-App: zruck zu ana äitan Version, und a neia Nama | ✅ |
| 2.7.6 | Gsamtspuizeit mid bis zu 20 Nochkommastelln, aufteilt bis zua Attosekundn | ✅ |
| 2.7.7 | Den Johresruckblick gibt's jetz aa am Handy | ✅ |
| 2.7.8 | A Browser-Erweiterung zoagt auf de Steam-Seitn, wia weit a Spui do is | ✅ |
| 2.7.9 | Der PC bleibt beim Idln wach und ko schlaffa geh, wenn ois fertig is | ✅ |
| 2.8.0 | A Würfl suacht aus deina eigna Bibliothek aus, wos'd heid spuist | ✅ |
| 2.8.1 | A Erscheinungskalender zoagt, wann de Spui vo deina Wunschlistn rauskemman | ✅ |
| 2.8.2 | Handy-App: Android 7.0 dareicht GitHub wieda | ✅ |
| 2.8.3 | Handy-App: Des Protokoll bricht beim Ladn nimma ob | ✅ |
| 2.8.4 | Ranglistn-Jaga: schlichte Countdowns, a zwoats Zui und de Gsamtzeit in Dog | ✅ |
| 2.8.5 | Internet-Ausfäi obhakn, späta nochschaugn und olle IP-Adressn seng | ✅ |
| 2.8.6 | Stolperdraht: wia vui feid, warum, und wos huift | ✅ |
| 2.8.7 | Handy-App: Android-Handys zoagn eana Modell | ✅ |
| 2.8.8 | A Handy ko no a Handy koppln | ✅ |
| 2.8.9 | Handy-Fernbedienung: ois auf oana übasichtlichn Seitn, mid oam QR-Code | ✅ |
| 2.9.0 | Android-App: Demo ohne PC, bereit fia Google Play | ✅ |
| 2.9.1 | Eirichtungsassistent: Schritt fia Schritt durch de wichtigstn Einstellunga | ✅ |
| 2.9.2 | Ranglistn-Jaga: jeda nächste Platz, aa weit unta de Top 100 | ✅ |
| 2.9.3 | Handy-App: Lange Werte zquetschn den Text nimma | ✅ |
| 2.9.4 | Handy-Listn: Wia oid is des Android-Sichaheitsupdate? | ✅ |
| 2.9.5 | Messenger: gleiche Einstellunga auf olle Geräte | ✅ |
| 2.9.6 | Benachrichtigunga: oa Meidung statt 29, und aufgramte Einstellunga | ✅ |
| 2.9.7 | Gleiche Einstellunga auf olle Geräte, ned bloß im Messenger | ✅ |
| 2.9.8 | De Einstellunga vom Programm auf'm Handy | ✅ |
| 2.9.9 | Handy-App: De Demo mischt si nimma mid deim echtn PC | ✅ |
| 3.0.0 | Steam Ladder mid oam Tippa nei obfrong, am Handy und am PC | ✅ |
| 3.0.1 | Ranglistn-Jaga: Plätz und Stund in oana Listn, Zoinkartn ganz obn | ✅ |
| 3.0.2 | Selbstzerstörungsmodus: installierte Spui in echt, und koa Handy derf'n startn | ✅ |
| 3.0.3 | Gratis- und Kaufspui nochanand idln, und du suachst de erste Listn aus | ✅ |
| 3.0.4 | Olle offna Sammlkartn in oam Rutsch hoin, mid Meidung, sobald a Kartn do is | ✅ |
| 3.0.5 | Listn in jedm Modus gleich groß, und bloß no ganze Zeiln | ✅ |
| 3.0.6 | Oa Numma fia jede Änderung und a Seitn fia Huif und Kontakt | ✅ |
| 3.0.7 | Kloane Feier, wenn dei Gsamtspuizeit a Zui dareicht, am PC und am Handy | ✅ |
| 3.0.8 | Aufhoirechna fia de Spuizeit-Ranglistn vo am Spui | ✅ |
| 3.0.9 | Wos des Idln an Strom kost | ✅ |
| 3.1.0 | Android: Widget fia'n Startbuidschirm | ✅ |
| 3.1.1 | Sog deim PC, wos er doa soi: Sprochbefehle in da Handy-App | ✅ |
| 3.1.2 | Dei Spuizeit mid dera vo deine Steam-Freind vagleicha | ✅ |
| 3.1.3 | iPhone: Des Widget ziagt mid Android gleich | ✅ |
| 3.1.4 | Android- und iPhone-App auf'm gleichn Stand | ✅ |
| 3.1.5 | Handy-Einstellunga nei gordnet, ob Werk überoi gleich | ✅ |
| 3.1.6 | A Speichan-Knopf, statt ois sofort zum Ändern | ✅ |
| 3.1.7 | Spuizeit aus Baustoana, auf eana eigna Seitn | ✅ |
| 3.1.8 | Sichaheitsmeidunga prüft und Lückn zuagmacht | ✅ |
| 3.1.9 | Korrekturn fia Spuizeit-Pläne und Handy-Apps | ✅ |
| 3.2.0 | Valorne 100 %: fertige Spui, de neie Achievements kriagt ham | ✅ |
| 3.2.1 | Spuizeit aa am Handy mid Freind vagleicha | ✅ |
| 3.2.2 | Oanzlne Spui in olle Listn ausblendn | ✅ |
| 3.2.3 | Browser-Erweiterung: Preis und Diafstpreis auf Shop-Seitn | ✅ |
| 3.2.4 | Neiigkeitn und Patchnotes vo deine eigna Spui | ✅ |
| 3.2.5 | Des ganze Inventar im eigna Tempo vakaffa | ✅ |
| 3.2.6 | Deine Achievements mid dene vo deine Steam-Freind vagleicha | ✅ |
| 3.2.7 | Fehlade Sammlkartn ois Paket kaffa | ✅ |
| 3.2.8 | Korrekturn fia Vakaffa, Freind, Neiigkeitn und ausblendte Spui | ✅ |
| 3.2.9 | Fia Freind unsichtbar | ✅ |
| 3.3.0 | Zoite Preis | ✅ |
| 3.3.1 | Kartnwächta | ✅ |
| 3.3.2 | Korrekturn fia Kartnwächta, Stoppn und Kontowechsl | ✅ |
| 3.3.3 | Wunschpreis fia dei Wunschlistn | ✅ |
| 3.3.4 | Spuiständ sichern geht vo selba | ✅ |
| 3.3.5 | Dei Steam-Level und da billigste Weg auffe | ✅ |
| 3.3.6 | Sicharane Spuiständ, Korrekturn fia Wunschpreis und Steam-Level | ✅ |
| 3.3.7 | Da Steam-Check merkt, wenn Steam wos umbaut | ✅ |
| 3.3.8 | Screenshots landn vo selba in deim eigna Ordna | ✅ |
| 3.3.9 | Sicharane Screenshot-Kopien und a rücksichtsvollara Steam-Check | ✅ |
| 3.4.0 | Wejche Spui weg kenna, wenn a Laufwerk voi is | ✅ |
| 3.4.1 | A Dogbuach, wos'd wirklich gspuit host | ✅ |
| 3.4.2 | „Platz schaffa“ und „Spuidogbuach“ sogn des Gleiche, und nix geht ohne Nochfrog | ✅ |
| 3.4.3 | A Trophäenschrank mid deine seltnstn Achievements | ✅ |
| 3.4.4 | Den Stapl vo da Schand obarbatn | ✅ |
| 3.4.5 | „Trophäenschrank“ fuit si ohne Achievements-Modus, und „Stapl vo da Schand“ kennt dei echts Tempo | ✅ |
| 3.4.6 | Steams Downloads im Blick | ✅ |
| 3.4.7 | Seng, wejche vo deine Spui's nimma zum Kaffa gibt | ✅ |
| 3.4.8 | Des Idln kimmt noch am Download oiwei zruck, und „Ois stoppn“ dareicht jede Frog an Steam | ✅ |
| 3.4.9 | Seng, wejche DLCs deine Spui fehln und wos de kostn | ✅ |
| 3.5.0 | Startoptionen vo olle Spui seng, ändern und zruckhoin | ✅ |
| 3.5.1 | Startoptionen bleibn ganz, Passwörta vasteckt, und koa DLC feid mehr | ✅ |
| 3.5.2 | Wia vui Leit deine Spui grod spuin | ✅ |
| 3.5.3 | Spuiständ in da Steam-Cloud oschaugn und auf'n PC sichern | ✅ |
| 3.5.4 | De Steam-Cloud werd wirklich kopiert, und de Spuiazoin wissn, wos üblich is | ✅ |
| 3.5.5 | Eigne Notizn, Notn und Stand fia jeds Spui | ✅ |
| 3.5.6 | Deine Spui aus andere Lädn, vaglicha mid Steam | ✅ |
| 3.5.7 | Notizn wern nia übaschriebn, und koa Launcher valiert seine Spui | ✅ |
| 3.5.8 | Programme, de mid deine Spui startn und zuagengan | ✅ |
| 3.5.9 | Workshop-Mods im Aug hoitn und sichern | ✅ |
| 3.6.0 | Jede Sproch is a eigne Datei | ✅ |
| 3.6.1 | Schrift noch Wahl: 60 dabei, üba 1.800 weidane auf Klick | ✅ |
| 3.6.2 | Sprochn bleibn, obgsteckte Mods geitn ned ois weg, Programme startn zuavalässig | ✅ |
| 3.6.3 | Fünf neie Sprochn: Indonesisch, Vietnamesisch, Thai, Bengalisch und Urdu | ✅ |
| 3.6.4 | Browser-Erweiterung: Marktwerte auf de Seitn vo Steam | ✅ |
| 3.6.5 | Sprochn und Schriftn hänga bloß no an eanane Ordna | ✅ |
| 3.6.6 | Da Schriftn-Würfe: olle paar Minutn, Stundn, Dog, Wocha oda Monat a andane Schrift | ✅ |
| 3.6.7 | A Spuieabend mid deine Steam-Freind | ✅ |
| 3.6.8 | Staade Updates lassn's Desktop-Symbol do, a gscheitats Setup sogt's aa | ✅ |
| 3.6.9 | Drei Dialekte: Boarisch, Plattdüütsch und Schwyzerdütsch | ✅ |
| 3.7.0 | Da Spuieabend kennt neie Freind, da Browser frogt staad, Dialekt-Systeme kriagn Deitsch | ✅ |
| 3.7.1 | De ganze Handy-App in Echtzeit | ✅ |
| 3.7.2 | Beide Zeitn aufm Handy: fia de Spui vo jetz und mit olle Gratis-Pakete | ✅ |
| 3.7.3 | Steam-Omeidung übers Handy geht wieda, mit Vorwarnung vorm Oblaffa | ✅ |

## Community

[Vahoitnskodex](../de/CODE_OF_CONDUCT.md) · [Midmacha](../de/CONTRIBUTING.md) · [Sichaheitsrichtlinie](../de/SECURITY.md) · [Code-Signatur](../de/CODE_SIGNING.md) · [Barrierefreiheit](../de/ACCESSIBILITY.md) · [Huif](../de/SUPPORT.md) · [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Home)

## Haftungsausschluss

Des Projekt is bloß fia de Nutzung mid **deim eigna** Steam-Konto denkt. Spuizeit-Idln und des Freischoitn vo Achievements kenna am Sinn vo de Steam-Nutzungsbedingunga und de Regln vo oanzlne Spui widersprecha. Nimm's niemois mid Spui her, de an Anti-Cheat-Schutz ham. Nutzung auf eigne Gfahr. Des Projekt steht in koana Vabindung zua Valve Corporation. Steam und des Steam-Logo san Markn vo da Valve Corporation.

## Lizenz

[MIT](../../../LICENSE) – da Lizenztext is bloß auf Englisch rechtsvabindlich.

Des fertige Python-Programm hod außadem PySide6 (LGPLv3) und PySide6-Fluent-Widgets (GPLv3) dabei und werd drum zu de Bedingunga vo da GPLv3 weidagebn. Da Quellcode in dem Repository bleibt MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
