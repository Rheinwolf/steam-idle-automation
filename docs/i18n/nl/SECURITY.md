# Beveiligingsbeleid

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · **Nederlands** · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ Dit is een vertaling. De Engelse versie is leidend.

## Ondersteunde versies
Alleen de **nieuwste release** krijgt beveiligingsfixes. Werk bij voordat je iets meldt – het pc-programma en de telefoon-app zoeken zelf naar updates.

| Versie | Ondersteund |
|---|---|
| Nieuwste 3.x-release | ✅ |
| Oudere releases | ❌ |

## Een kwetsbaarheid melden
**Open geen openbare issue voor beveiligingsproblemen.**

1. Ga naar het [tabblad Security](https://github.com/Rheinwolf/steam-idle-automation/security) en klik op **Report a vulnerability** (privémelding, alleen de maintainer ziet die).
2. Beschrijf wat getroffen is (programma, versie, systeem), hoe je het reproduceert en wat een aanvaller zou kunnen doen.
3. Stuur nooit je echte API-sleutel, Steam-cookies of wachtwoorden mee.

## Wat er daarna gebeurt
- Je krijgt binnen **7 dagen** een eerste antwoord.
- Bevestigde problemen worden zo snel mogelijk opgelost in een nieuwe release, ernstige eerst.
- Als je wilt, word je genoemd in het wijzigingslogboek.
- Geef ons redelijk de tijd om het op te lossen voordat je er openbaar over praat.

## Extra gevoelige onderdelen
- **Steam-logincookies** voor Free Packages (opgeslagen in Windows Referentiebeheer).
- **Steam Web API-sleutel** in `config.json`.
- **Telefoonbediening:** lokale webserver, koppelcode, TLS-certificaat en pinning.
- **Workerprocessen** die `steam_api64.dll` / `steamclient64.dll` laden.
- **Updatecontrole en installers.**

## Buiten de reikwijdte
- Problemen waarvoor iemand je pc of Windows-account al moet beheersen.
- Steams eigen regels of limieten (bijvoorbeeld de limiet voor gratis licenties).
- Fouten in Steam, Windows of andere software die we niet meeleveren.
