# Säkerhetspolicy

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · **Svenska** · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ Det här är en översättning. Den engelska versionen gäller.

## Versioner som stöds
Bara den **senaste versionen** får säkerhetsrättningar. Uppdatera innan du rapporterar – datorprogrammet och telefonappen söker efter uppdateringar av sig själva.

| Version | Stöds |
|---|---|
| Senaste 3.x-versionen | ✅ |
| Äldre versioner | ❌ |

## Rapportera en sårbarhet
**Öppna inget offentligt ärende för säkerhetsproblem.**

1. Gå till fliken [Security](https://github.com/Rheinwolf/steam-idle-automation/security) och klicka på **Report a vulnerability** (privat rapport, bara förvaltaren ser den).
2. Beskriv vad som är drabbat (program, version, system), hur det återskapas och vad en angripare skulle kunna göra.
3. Ta aldrig med din riktiga API-nyckel, Steam-kakor eller lösenord.

## Vad som händer sedan
- Du får ett första svar inom **7 dagar**.
- Bekräftade problem rättas i en ny version så snart som möjligt; de allvarliga först.
- Du nämns i ändringsloggen om du vill.
- Ge oss rimlig tid att rätta problemet innan du talar offentligt om det.

## Särskilt känsliga områden
- **Steams inloggningskakor** för Free Packages (förvarade i Windows Autentiseringshanteraren).
- **Steam Web API-nyckeln** i `config.json`.
- **Telefonfjärrkontroll:** lokal webbserver, kopplingskod, TLS-certifikat och fästning av det.
- **Arbetsprocesser** som läser in `steam_api64.dll` / `steamclient64.dll`.
- **Uppdateringskontroll och installationsprogram.**

## Utanför området
- Problem som kräver någon som redan styr din dator eller ditt Windows-konto.
- Steams egna regler eller gränser (till exempel gränsen för gratislicenser).
- Buggar i Steam, Windows eller annan programvara som vi inte levererar.
