# Sikkerhedspolitik

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · **Dansk** · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ Dette er en oversættelse. Den engelske version er den gældende.

## Understøttede versioner
Kun den **nyeste udgivelse** får sikkerhedsrettelser. Opdater venligst, før du melder noget – pc-programmet og telefonappen søger selv efter opdateringer.

| Version | Understøttet |
|---|---|
| Nyeste 3.x-udgivelse | ✅ |
| Ældre udgivelser | ❌ |

## Meld en sårbarhed
**Opret venligst ikke en offentlig issue om sikkerhedsproblemer.**

1. Gå til [fanen Security](https://github.com/Rheinwolf/steam-idle-automation/security), og klik på **Report a vulnerability** (privat indberetning, kun vedligeholderen ser den).
2. Beskriv, hvad der er berørt (program, version, system), hvordan det genskabes, og hvad en angriber kunne gøre.
3. Medtag aldrig din rigtige API-nøgle, Steam-cookies eller adgangskoder.

## Sådan går det videre
- Du får et første svar inden for **7 dage**.
- Bekræftede problemer rettes i en ny udgivelse så hurtigt som muligt; de alvorlige først.
- Du nævnes i ændringsloggen, hvis du ønsker det.
- Giv os venligst rimelig tid til at rette problemet, før du taler offentligt om det.

## Særligt følsomme områder
- **Steams logincookies** til Gratispakker (gemt i Windows Legitimationsadministration).
- **Steam Web API-nøglen** i `config.json`.
- **Telefonfjernbetjening:** lokal webserver, parringskode, TLS-certifikat og pinning.
- **Workerprocesser**, der indlæser `steam_api64.dll` / `steamclient64.dll`.
- **Opdateringstjek og installationsprogrammer.**

## Uden for området
- Problemer, der kræver en person, som allerede har kontrol over din pc eller Windows-konto.
- Steams egne regler eller grænser (for eksempel grænsen for gratis licenser).
- Fejl i Steam, Windows eller anden software, vi ikke leverer.
