# Bidra

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · **Norsk bokmål** · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ Dette er en oversettelse. Den engelske versjonen er den gjeldende.

Takk for at du vil hjelpe! Hver feilmelding, idé og oversettelse er velkommen.

## Meld en feil eller be om en funksjon
1. Fyll ut skjemaet: [Meld en feil](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) eller [Foreslå en idé](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). Ingen GitHub-konto? Skriv til [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Fortell oss hvilket program (Python eller telefonappen), versjonen og systemet ditt.
3. Legg ved `steam_idle.log` fra `Documents/Steam Idle Automation` hvis du kan – **fjern API-nøkler, informasjonskapsler og passord først.**

Sikkerhetsproblemer hører aldri hjemme i en vanlig melding eller et offentlig innlegg: se [SECURITY.md](SECURITY.md).

## Gjør en endring
Pull requests i dette repositoriet er bare åpne for vedlikeholderen, fordi hvert pull request-nummer er et versjonsnummer. Du kan likevel endre koden i din egen kopi og vise den frem:
1. Lag en fork av repositoriet og en gren fra `main`.
2. Kjør testene:
   - Python: `python -m unittest discover -s tests` (skriv nye tester som `unittest.TestCase`).
   - Telefonapp: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Legg ut lenken til grenen din: [Start en diskusjon](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Prosjektets regler
- **Språk:** kode, kommentarer og dokumenter på engelsk. Tekster og dokumenter for brukere finnes dessuten i 40 oversettelser (`docs/i18n/<lang>/`); oppdater dem gjerne, eller skriv i innlegget ditt at de fortsatt mangler det.
- **Versjonsnumre:** hver endring på `main` er én versjon, og nummeret er antallet: den 306. er 3.0.6, den 1648. er 16.4.8. Pull requesten har samme nummer, så vedlikeholderen åpner den først når den står for tur.
- **Bare din egen konto:** ingen funksjoner for andres kontoer, juks i flerspiller eller omgåelse av antijuks.
- **Prestasjoner forblir av som standard.**
- **Ingen hemmeligheter i repositoriet:** legg aldri inn nøkler, informasjonskapsler, passord eller signeringsfiler.

## Retningslinjer for oppførsel
Ved å delta godtar du [retningslinjene for oppførsel](CODE_OF_CONDUCT.md).
