# Bidrag

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · **Dansk** · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ Dette er en oversættelse. Den engelske version er den gældende.

Tak, fordi du vil hjælpe! Hver fejlmelding, idé og oversættelse er velkommen.

## Meld en fejl, eller ønsk en funktion
1. Udfyld formularen: [Meld en fejl](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) eller [Foreslå en idé](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). Ingen GitHub-konto? Skriv til [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Fortæl os, hvilket program (Python eller telefonapp), versionen og dit system.
3. Vedhæft `steam_idle.log` fra `Documents/Steam Idle Automation`, hvis du kan – **fjern først API-nøgler, cookies og adgangskoder.**

Sikkerhedsproblemer hører aldrig til i en almindelig besked eller et offentligt opslag: se [SECURITY.md](SECURITY.md).

## Lav en ændring
Pull requests i dette repository er kun åbne for vedligeholderen, fordi hvert pull request-nummer er et versionsnummer. Du kan stadig ændre koden i din egen kopi og vise den frem:
1. Fork repositoriet, og opret en branch fra `main`.
2. Kør testene:
   - Python: `python -m unittest discover -s tests` (skriv nye tests som `unittest.TestCase`).
   - Telefonapp: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Slå linket til din branch op: [Start en diskussion](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Projektets regler
- **Sprog:** kode, kommentarer og dokumenter på engelsk. Brugervendte tekster og dokumenter findes desuden i 40 oversættelser (`docs/i18n/<lang>/`); opdater dem venligst, eller skriv i dit opslag, at de stadig mangler det.
- **Versionsnumre:** Hver ændring på `main` er én version, og dens nummer er antallet: den 306. er 3.0.6, den 1648. er 16.4.8. Pull requesten har det samme nummer, så vedligeholderen åbner den først, når den er den næste.
- **Kun din egen konto:** ingen funktioner til andres konti, snyd i multiplayer eller omgåelse af anti-cheat.
- **Præstationer er slået fra som standard.**
- **Ingen hemmeligheder i repositoriet:** commit aldrig nøgler, cookies, adgangskoder eller signeringsfiler.

## Adfærdskodeks
Ved at deltage accepterer du [adfærdskodeksen](CODE_OF_CONDUCT.md).
