# Bidra

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · **Svenska** · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ Det här är en översättning. Den engelska versionen gäller.

Tack för att du vill hjälpa till! Varje felrapport, idé och översättning är välkommen.

## Rapportera en bugg eller önska en funktion
1. Fyll i formuläret: [Rapportera en bugg](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) eller [Föreslå en idé](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). Inget GitHub-konto? Skriv till [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Berätta vilket program (Python eller telefonappen), versionen och ditt system.
3. Bifoga `steam_idle.log` från `Documents/Steam Idle Automation` om du kan – **ta först bort API-nycklar, kakor och lösenord.**

Säkerhetsproblem hör aldrig hemma i ett vanligt meddelande eller ett offentligt inlägg: se [SECURITY.md](SECURITY.md).

## Gör en ändring
Pull requests i det här arkivet är bara öppna för förvaltaren, eftersom varje pull request-nummer är ett versionsnummer. Du kan ändå ändra koden i din egen kopia och visa den:
1. Gör en fork av arkivet och skapa en gren från `main`.
2. Kör testerna:
   - Python: `python -m unittest discover -s tests` (skriv nya tester som `unittest.TestCase`).
   - Telefonappen: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Posta länken till din gren: [Starta en diskussion](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Projektets regler
- **Språk:** kod, kommentarer och dokument på engelska. Texter för användare och dokument finns också i 40 översättningar (`docs/i18n/<lang>/`); uppdatera dem gärna eller skriv i ditt inlägg att de fortfarande behöver det.
- **Versionsnummer:** varje ändring på `main` är en version, och dess nummer är antalet: den 306:e är 3.0.6, den 1648:e är 16.4.8. Pull requesten har samma nummer, därför öppnar förvaltaren den först när den står på tur.
- **Bara ditt eget konto:** inga funktioner för andras konton, fusk i flerspelarspel eller för att kringgå fuskskydd.
- **Prestationer är avstängda från början.**
- **Inga hemligheter i arkivet:** lägg aldrig in nycklar, kakor, lösenord eller signeringsfiler.

## Uppförandekod
Genom att delta godkänner du [uppförandekoden](CODE_OF_CONDUCT.md).
