# Sikkerhetsregler

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · **Norsk bokmål** · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ Dette er en oversettelse. Den engelske versjonen er den gjeldende.

## Støttede versjoner
Bare den **nyeste utgivelsen** får sikkerhetsrettelser. Oppdater før du melder noe – PC-programmet og telefonappen ser selv etter oppdateringer.

| Versjon | Støttet |
|---|---|
| Nyeste 3.x-utgivelse | ✅ |
| Eldre utgivelser | ❌ |

## Meld en sårbarhet
**Ikke åpne en offentlig issue for sikkerhetsproblemer.**

1. Gå til [fanen Security](https://github.com/Rheinwolf/steam-idle-automation/security) og klikk på **Report a vulnerability** (privat melding, bare vedlikeholderen ser den).
2. Beskriv hva som er berørt (program, versjon, system), hvordan det gjenskapes, og hva en angriper kunne gjøre.
3. Ta aldri med den virkelige API-nøkkelen din, Steam-informasjonskapsler eller passord.

## Hva som skjer så
- Du får et første svar innen **7 dager**.
- Bekreftede problemer rettes i en ny utgivelse så snart som mulig; alvorlige først.
- Du nevnes i endringsloggen hvis du vil.
- Gi oss rimelig tid til å rette problemet før du snakker om det offentlig.

## Spesielt følsomme områder
- **Informasjonskapslene fra Steam-innloggingen** for Gratispakker (lagret i Windows Legitimasjonsbehandling).
- **Steam Web API-nøkkelen** i `config.json`.
- **Telefonfjernkontroll:** lokal webserver, tilkoblingskode, TLS-sertifikat og sertifikatlåsing.
- **Arbeiderprosesser** som laster inn `steam_api64.dll` / `steamclient64.dll`.
- **Oppdateringskontroll og installasjonsprogrammer.**

## Utenfor området
- Problemer som krever noen som allerede kontrollerer PC-en din eller Windows-kontoen din.
- Steams egne regler eller grenser (for eksempel grensen for gratislisenser).
- Feil i Steam, Windows eller annen programvare vi ikke leverer.
