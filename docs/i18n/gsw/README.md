# <img src="../../../assets/icon.png" alt="" width="64" align="center"> Steam Idle Automation

> [!IMPORTANT]
> **So isch die App entstande**
>
> De Code stammt komplett vo ere KI (Claude), ich han kei einzigi Ziile sälber gschribe. D Idee, d Funktione und s Design chömed vo mir.
>
> Ich chan nöd programmiere, han aber en Riisespass, die App z entwickle und z teschte.
>
> Werum s si git? Vil ähnlichi Tools bestönd vor allem us Text, Terminal und Konfigurationsdateie. Ich han e richtigi Oberflächi wele, wo jede verstaat, mit Färnstüürig per Handy und allem Drum und Dra.
>
> **Hilf isch usdrücklich willkomme!** Du häsch en Fähler gfunde, en Idee oder e besseri Formulierig? Au d Übersetzige schriibt d KI, Korrekture i dinere Spraach hälfed also sehr. Schriib mir uf em [Discord-Server](https://discord.gg/tMVYPW7TgJ) oder uf eim vo de Wäg under [Hilf und Kontakt](../de/SUPPORT.md). Ich fröi mich über jedi Understützig.
>
> **🐞 [Fähler mälde](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) · 💡 [Idee vorschlaa](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) · 🌍 [Übersetzig verbessere](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) · 💬 [Diskussion aafange](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general)**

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
> 🗣️ **Dialäkt:** [Boarisch](../bar/README.md) · [Plattdüütsch](../nds/README.md) · **Schwyzerdütsch**

> ℹ️ Das isch en Übersetzig. Massgäbend isch di änglisch Fassig.

En Alles-i-eim-Wärchzüügchaschte mit grafischer Oberflächi für **dini eigeni** Steam-Bibliothek: Er sammlet Spielziit, schaltet Erfolge i dim Tämpo frei (optional, ab Wärch us), holt gratis Steam-Pakete ab und büütet vil wiiteri Steam-Hälfer – ohni dass es Spiel würkli startet, ohni Terminal und ohni Konfigurationsdateie vo Hand z bearbeite. Es isch es Programm für Windows, macOS (Apple Silicon) und Linux, dezue chunnt en optionali Handy-Färnbedienig (Android/iOS).

> ✅ **Aktuells Release ([GitHub Releases](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)) – Windows x64, macOS Apple Silicon (ARM64), Linux x86_64 & Linux ARM64.** Fertigi Pakete für alli 4 Plattforme (Windows `.exe` Installer & Portable, macOS ARM64 `.dmg`, Linux `.tar.gz` + `.deb`), vollständige lokale & Web-API-Scan, Automatik für Spielziit, Achievements (7 Reihefolge + live umsortiere) & Free Packages mit Mini-Browser-Login und gmeinsamem Dateordner `Dokumente/Steam Idle Automation`.

<!-- tour:start -->
## 📸 En Blick ine

<a href="../../../docs/screenshots/gsw/playtime.webp"><img src="../../../docs/screenshots/gsw/playtime.webp" alt="Spielziit" width="100%"></a>

**Spielziit:** Bis zu 30 Spiel laufed gliichziitig. Grüeni Ziile laufed grad, de Balke zeigt, wie wiit s no bis zum Ziil isch, und d Chachle obe säged dir, wänn alles fertig isch.

<table>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/gsw/achievements.webp"><img src="../../../docs/screenshots/gsw/achievements.webp" alt="Achievements-Lischte" width="100%"></a><br>
<b>Achievements</b><br>
Lueg, wie vil Achievements jedem Spiel no fähled. S Freischalte isch ab Wärch us; Tämpo und Reihefolg beschtimmsch du.
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/gsw/free-packages.webp"><img src="../../../docs/screenshots/gsw/free-packages.webp" alt="Free-Packages-Lischte" width="100%"></a><br>
<b>Free Packages</b><br>
Findt gratis Steam-Pakete und holt si im Hindergrund, innerhalb vo Steam sim Limit. D Filter rächts beschtimmed, was du überchunnsch.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/gsw/statistics.webp"><img src="../../../docs/screenshots/gsw/statistics.webp" alt="Statistik-Siite" width="100%"></a><br>
<b>Statistik</b><br>
Dini gsamti Spielziit mit Countdown bis zur nächschte Etappe, din Rang und s Datum, wo du si öppe erreichsch.
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/gsw/designs.webp"><img src="../../../docs/screenshots/gsw/designs.webp" alt="Designs zur Uswahl" width="100%"></a><br>
<b>Designs</b><br>
Zää fertigi Designs oder dini eigene Farbe. Ein Klick langet, s Fänschter änderet sich sofort.
</td>
</tr>
</table>

<sub>Klick uf es Bild, zum s gross gsee. D Spiel und Zaale uf de Bilder sind erfunde.</sub>
<!-- tour:end -->

## Eis Programm für de PC

Steam Idle Automation isch **eis Programm** für Windows, macOS und Linux, überall mit em gliiche Fänschter.

| | 🐍 **Steam Idle Automation** |
|---|---|
| Windows | `…-Setup.exe` / `…-Portable.exe` |
| Windows ARM64 | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` |
| macOS | `…-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` |
| Linux | `…-linux-….tar.gz` / `.deb` / `-Portable.AppImage` |
| Änderigsprotokoll | [CHANGELOG.md](../de/CHANGELOG.md) · [CHANGELOG-Python.md](../de/CHANGELOG-Python.md) |

Nume di zwei Update-Dateie `…-Python-Tkinter-…-Update.zip` träged intern no de alt Name, demit Versione bis 2.7.0 ires Update finded. Tkinter sälber isch sit 2.2.8 wägg.

**🧩 Eis Setup pro System:** Windows `…-Windows-Setup.exe` (animiert, wählt x64 oder ARM64 sälber), Linux `…-Linux-Setup.run` (animiert, wählt x86_64 oder ARM64 sälber, Start mit `sh <Datei>`) und macOS `…-macOS-Setup.dmg`. Alli Einzeldateie us de Tabälle obe (Setups, Portables, Pakete) liged i `…-All-Files.zip` uf de Release-Siite.

**🎒 Portable für Linux & Mac:** `…-linux-x86_64-Portable.AppImage` (oder `-arm64-`) isch EI Datei – usfüerbar mache (`chmod +x` oder *Eigenschaften → Ausführen erlauben*) und doppelklicke, kei Installation. Uf em Mac `…-macos-arm64-Portable.zip` uspacke und `SteamIdleAutomation.app` starte (bim erschte Mal: Rächtsklick → **Öffnen**, will si nöd vo Apple signiert isch).

S Programm suecht sälber nach Updates. Sit 1.2.5 aktualisiert s sich i Sekunde ohni Setup: Es ladt `…-Update.zip` im Hindergrund, und **⟳ Jetzt aktualisiere** tuuscht si ii, während laufendi Spiel wiiterlaufed.

**S Flutter-Programm für de PC isch iigstellt worde:** Sini letscht Version isch v2.2.8 und bliibt uf [ere eigene Siite](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8) verfüegbar. En installierti Kopie lauft wiiter, überchunnt aber kei Updates meh. Iistellige und Fortschritt sind gmeinsam: Installier s Programm us dem Release und mach eifach wiiter. D Handy-Apps bliibed und chömed mit jedem Release.

## Was es chan

- Ladt dini kompletti Steam-Bibliothek sowohl über d Steam Web API (`IPlayerService/GetOwnedGames`) als au us em lokale Steam-Client-Cache (`appinfo.vdf`, `packageinfo.vdf`, `localconfig.vdf`) – mitsamt de nie oder chuum gspilte gratis Lizänze, Apps und Wärchzüüg, wo d Web API wägglaat.
- Startet pro Spiel en unsichtbare Hindergrundprozäss. Dä mäldet sich über `steam_api64.dll` (Steamworks Flat API per `ctypes`) mit de AppID vom Spiel bi Steam aa, so dass Steam s Spiel als „lauft“ aazeigt und Spielziit zellt.
- **Optional:** schaltet Achievements vo eme Spiel frei (**ab Wärch us**) – mit iistellbarer Höchschtzahl pro Spiel und Sekunde-Abstand zwüsched jedem Unlock.
- Laat jedes Spiel en iistellbari Ziit laufe (Standard: 12 Stunde) und beändet s dänn suuber.
- Bis zu 30 Spiel gliichziitig (Steam-Limit: 32), iistellbar.
- Überspringt scho erledigti Spiel (de Fortschritt isch gspeicheret, du chasch also abbräche und spöter wiitermache), Spiel über ere Spielziitgränze und en Usschlusslischte (ab Wärch Multiplayer-/Anti-Cheat-Spiel wie CS2, Dota 2, TF2, PUBG, Apex Legends, Rust, Rainbow Six Siege und GTA V).
- **🎁 Free Packages:** Suecht gratis Steam-Pakete dure, mit detaillierte Filter (**ALLI Pakete**, **Alli ohni Demos**, **Ohni Demos + Achievements**, eigeni Typ-/Feature-Filter oder iigfüegti **SteamDB**-SubID-Lischte), tuet Pakete im Hindergrund dezue und zellt debii Steam sis Aktivierigslimit mit (öppe 30 pro 90 Minute, iistellbar) (ohni Browser-Tab-Pause) und git jedes neue Spiel sofort a d Lischte vo Spielziit und Achievements wiiter (die startisch du sälber i irne Register).
- Ruumt bi nöd installierte Spiel automatisch lääri `steamapps/shadercache/<AppID>`-Ordner und verwaisti Registry-Iiträg uf (ohni ächt installierti Spiel aazlange), mit Ein-Klick-Chnöpf **Steam-Reschte jetzt ufruume** und **Steam neu starte**.
- Live-Log-Fänschter, Statusziile, Iistellige i `config.json`, Start per Doppelklick uf `start.bat`.

## Was du bruuchsch

- Windows 10 oder 11 (64-Bit)
- De Steam-Client, gstartet und aagmäldet *(zum Idlen und Achievements-Freischalte immer nötig; dis Steam-Passwort oder Steam Guard bruucht s nie)*
- *(Optional, empfole für höchschti Gnauigkeit)* En Steam-Web-API-Key und dini SteamID64 – lueg de Vergliich une
- *(Nume bim Start us em Quellcode statt per `.exe`)* [Python 3.10 oder neuer](https://www.python.org/downloads/) (bi de Installation **„Add python.exe to PATH“** aachrüüzle)
- `steam_api64.dll` findt s Programm **automatisch** i dine installierte Steam-Spiel (du chasch si bi Bedarf wiiterhin vo Hand näbed s Programm kopiere; si isch **nöd** i dem Repository debii, will si Valve ghört)

## Lokal-Modus (ohni API-Key) vs. Steam Web API-Key

| Punkt | ⚡ Nume lokale Steam-Client (ohni Key) | ✔ Steam Web API-Key + lokale Cache *(empfole)* |
|---|---|---|
| **Iirichtig** | Keini – startet sofort, erkännt s Konto automatisch us `loginusers.vdf` | Gratis Key under <https://steamcommunity.com/dev/apikey> (kein iigschränkts Konto) |
| **Privats Steam-Profil** | ✅ Gaat au bi private Spieldetails | ❌ Bruucht *Spieldetails → Öffentlich* |
| **Bibliothek** | Alli lokal gcachte Spiel, gratis Lizänze, Apps & Tools (`packageinfo.vdf` / `appinfo.vdf`) | Kompletti Web API + lokale Cache kombiniert (kein Titel fählt) |
| **Gnauigkeit vo de Spielziit** | Lokali Spielziite uf **dem PC** (`localconfig.vdf`) | ✅ Ächti **Cloud-Spielziite** über alli PCs / Steam Deck |
| **Achievement-Stand vorab** | Nume für Spiel im lokale `appcache/stats/*.bin`-Cache (anderi zeiged `?`) | ✅ Exakts `freigeschaltet / gesamt` für **alli** Spiel (~3 Sek.), überspringt 100-%-Spiel sofort |
| **Idlen & Freischalte** | ✅ 100 % gliich (über de laufend Steam-Client + `steam_api64.dll`) | ✅ 100 % gliich (über de laufend Steam-Client + `steam_api64.dll`) |

## Installation (ein Schritt nach em andere)

1. **Abelade:** Mach [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) uf und wähl eini vo beidne Variante:
   - **Windows-Programm:** `SteamIdleAutomation-v…-Setup.exe` (Installer) oder `…-Portable.exe` (einzelni Datei), oder
   - **Quellcode-ZIP** – uspacke und `start.bat` mit Python starte.
   *(Ab Wärch teiled sich alli Variante `Dokumente\Steam Idle Automation` für Iistellige und Fortschritt – under **Iistellige** chasch jederziit uf Programmordner/Portable, `AppData` oder en eigene Ordner wächsle.)*
2. **Sofort starte (ohni API-Key):** Lueg, dass Steam lauft und aagmäldet isch, und start **Steam Idle Automation** – dini lokali Steam-Bibliothek ladt sofort automatisch.
3. *(Optional, für höchschti Cloud-Gnauigkeit)* **API-Key iiträge:** Mach <https://steamcommunity.com/dev/apikey> uf, mäld dich aa, träg `localhost` als Domänename ii und klick uf **Registrieren**. Träg de Key under **Iistellige** ii (di 17-stellig SteamID64 findt s Programm automatisch, oder si staat bi Steam under **Kontodetails**) und klick uf **Speichere**.
4. **Loslegge:** Prüef mit **Tescht (2 Min.)**, öb Steam s Spiel als laufend aazeigt, schalt obe zwüsched **⏱ Spielziit** und **🏆 Achievements** um und klick uf **▶ Start**. Du chasch s Fänschter jederziit zuemache – laufendi Spiel werded suuber beändet, und bim nächschte Start gaat s det wiiter, wo du ufghört häsch.

## 📱 Handy-Färnbedienig (neu i 0.5.7)

Stüür s Programm us em Browser vo dim Handy – ohni App Store, ohni Konto, ohni Cloud.

1. **Am PC:** *Iistellige → Handy-Färnbedienig* → iischalte. En QR-Code und en 8-stellige Kopplingscode erschiined.
2. **Am Handy (gliichs WLAN):** QR-Code mit de Kamera scanne. Bim erschte Start fröget Windows wäge de Firewall – *Zugriff zulassen* klicke.
3. **Wie en App:** iPhone: *Teilen → Zum Home-Bildschirm*; Android: *App installieren*.

Du überchunnsch d Übersicht mit Fortschritt und Reschtziit, Start/Stopp für ⏱ Spielziit, 🏆 Achievements und 🎁 Free Packages, d Lischte mit Suechi, einzelni Spiel per Tipp, d Zahl vo de parallele Spiel, s Protokoll und Mäldige (Spiel hät sis Ziil erreicht, Pakete dezuetaa, Lauf fertig).

- **Underwägs:** [Tailscale](https://tailscale.com/) uf PC und Handy installiere und die mit *Tailscale* markierti Adrässe (100.x.x.x) nää.
- **Sicherheit:** ab Wärch us. Jedi Aafrag bruucht de Kopplingscode, 10 falschi Codes sperred d Adrässe für e Minute, *Neue Code* trännt alli Handys. Achievements started erscht nach enere Bestätigung am Handy.
- **Verschlüsslig (neu i 0.7.7):** D Verbindig isch HTTPS mit eme Zertifikat, wo de PC sälber macht; d Handy-App prüeft de Fingerabdruck devo us em QR-Code, also chan niemer dezwüsched mitläse oder sich als PC usgää. *Neus Zertifikat*: *nie*, *bi jedem Programmstart* oder *alli X Täg/Wuche* – koppleti Handys übernämed s sälber. En Browser warnt eimal pro Zertifikat (sälber gmacht); das isch normal.
- **Entwickler:** D API für e spöteri nativi App staat i [docs/REMOTE_API.md](../../REMOTE_API.md).

### 📱 Handy-App für Android und iPhone (neu i 0.6.5)

En ächti App statt de Browsersiite – di gliiche Funktione, dezue QR-Scanner, mehreri PCs und Mäldige im Hindergrund. E nativi App pro Handy: Kotlin mit em Material 3 Expressive vo Google uf Android, SwiftUI mit Liquid Glass uf em iPhone (`mobile/`); jedes Release liferet si mit de gliiche Versionsnummere wie s PC-Programm.

- **Android:** `SteamIdleAutomation-vX.Y.Z-Android.apk` us em Release lade, uftue, eimal *Unbekannte Apps installieren* erlaube. Updates installiered sich über di alt Version.
- **iPhone:** `SteamIdleAutomation-vX.Y.Z-iOS-unsigned.ipa` lade und mit [Sideloadly](https://sideloadly.io/) und dinere eigene Apple-ID (gratis) installiere. Apple laat settigi Apps 7 Täg laufe; Sideloadly erneueret si automatisch, solang s am PC lauft.
- **Kopple:** am PC *Iistellige → Handy-Färnbedienig* iischalte, i de App *PC dezuetue → QR-Code scanne* tippe.
- **Mäldige – diräkt us de Handy-App (2.3.7):** D Handy-App haltet iri eigeni Leitig zum PC, dihei diräkt und underwägs über dis eigene Poschtfach. Android zeigt defür e chliini stummi Mäldig, wo du chasch usblände. Du wählsch, was gmäldet wird. Ächte Push bruucht es zalts Apple-Entwicklerkonto und en Schlüssel i dim eigene Cloudflare-Poschtfach. Bis det entscheidet iOS, wänn d App dörf naaluege, e Mäldig chan also spöter choo.
- **Push-Mäldige ufs Handy (1.8.8):** Es Spiel hät sis Ziil erreicht, alles isch fertig, öppis isch gstoppt worde, es git neui Gratis-Pakete. D Mäldig erreicht dich jetzt au underwägs, ohni dass d Handy-App lauft. Apple erlaubt für Sideloadly-Apps kein Push. Drum empfangt di gratis App *ntfy* (iPhone und Android) d Mäldige. Iischalte, de privat Kanal eimal i ntfy iiträge, Tescht schicke.

## 🤖 KI-Assistänte (MCP) (neu i 1.1.0)

Frag e KI nach dim Idlen, statt dich dur Lischte z klicke: *„Wie wiit isch mini Bibliothek?“*, *„Welli 10 Spiel sind fascht fertig?“*, *„Werum macht Free Packages Pause?“*, *„Wie gaat das mit em Priis-Ziil?“* – und, wänn du s erlaubsch, *„Stopp d Spielziit“*.

S Programm redt **MCP** (Model Context Protocol), de offe Standard, wo Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio und vil meh verstönd. Ei Schnittstell für jedi KI – keini bruucht en eigeni.

1. *Iistellige → KI-Assistänte (MCP) → KI-Assistänte erlaube.*
2. Uf **Claude verbinde** → **Erwiiterig i Claude uftue** klicke und i Claude *Installieren* bestätige. Anderi KI-App: **Anderi KI-Apps…**, App wähle und de aazeigt Text kopiere.
3. S Fänschter zeigt drüü Lämpli; s dritt wird grüen, sobald Claude da gsi isch. Frag Claude: *„Wie wiit isch mini Steam-Bibliothek?“*

- **Immer (nume läse):** Stand vo allne drüü Modi mit Reschtziit · di grosse Lischte (Tuusigi Spiel) nach Name, Status, Fortschritt, Stunde oder offene Achievements duresueche · Statistik vo ere Lischte · es Spiel überall finde · s Protokoll (Gheimniss usegfilteret) · Ereigniss (Lauf fertig, Ziil erreicht, Pakete dezue) · das Handbuech i 22 Spraache.
- **Nume mit *Stüüre erlaube*:** Spielziit, Achievements und Free Packages starte/stoppe · Bibliothek neu lade · Spiel gliichziitig · es Spiel starte/stoppe. Achievements bruuched zuesätzlich dis *Ja* im Chat: D KI mues vorher fröge.
- **Ab Wärch us.** Stüüre isch en zweite, eigene Schalter (fröget eimal naa).
- Lost **nume uf 127.0.0.1** – nüt i dim Netzwerch oder im Internet chunnt zueche.
- Git nie de Steam-Web-API-Schlüssel, Login-Cookies, de Handy-Code oder sis Gheimnis use. Protokollziile werded gfilteret.
- 📖 [Wiki: KI-Assistänte (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-AI-Assistants) · [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md) · [Claude plugin](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin)

## ⌨️ Kommandoziile & Server-Modus (neu i 1.5.5)

Start, stopp und beobacht alles per Textbefähl, oder laa s Programm ganz ohni Fänschter laufe, zum Biispil uf eme Heimserver. Steam mues det laufe und aagmäldet sii. Bruuche chan das nume de Computer da mit dim Benutzerkonto.

```bash
steam-idle status
steam-idle start playtime
steam-idle serve playtime
```

- **Docker-Image:** `ghcr.io/rheinwolf/steam-idle-automation:server` mit Steam und eme Browserfänschter zum Aamälde. Aamälde muesch dich sälber. Aamäldig und Idlen im Container sind no nöd mit eme ächte Konto teschtet.
- 📖 [Wiki: Kommandoziile & Server-Modus](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Command-Line-and-Server)

## Faarplan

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

## Community

[Verhaltenskodex](../de/CODE_OF_CONDUCT.md) · [Mitmache](../de/CONTRIBUTING.md) · [Sicherheitsrichtlinie](../de/SECURITY.md) · [Code-Signatur](../de/CODE_SIGNING.md) · [Barrierefreiheit](../de/ACCESSIBILITY.md) · [Hilf](../de/SUPPORT.md) · [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Home)

## Haftigsusschluss

Das Projekt isch nume für **dis eigene** Steam-Konto tänkt. Spielziit-Idling und s Freischalte vo Achievements chönd em Sinn vo de Steam-Nutzigsbedingige und de Regle vo einzelne Spiel widerspräche. Bruuch s nie mit Spiel, wo en Anti-Cheat-Schutz händ. Du bruuchsch s uf eigeni Gfaar. Das Projekt hät kei Verbindig zur Valve Corporation. Steam und s Steam-Logo sind Marke vo de Valve Corporation.

## Lizänz

[MIT](../../../LICENSE) – de Lizänztext isch nume uf Änglisch rächtsverbindlich.

S fertig Python-Programm enthaltet usserdem PySide6 (LGPLv3) und PySide6-Fluent-Widgets (GPLv3) und wird drum zu de Bedingige vo de GPLv3 wiitergää. De Quellcode i dem Repository bliibt MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
