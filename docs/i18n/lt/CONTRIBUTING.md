# Prisidėjimas

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · **Lietuvių** · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ Tai vertimas. Galioja angliška versija.

Ačiū, kad norite padėti! Laukiamas kiekvienas pranešimas apie klaidą, kiekviena idėja ir kiekvienas vertimas.

## Pranešti apie klaidą arba paprašyti funkcijos
1. Užpildykite formą: [Pranešti apie klaidą](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) arba [Pasiūlyti idėją](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). Neturite GitHub paskyros? Rašykite [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Nurodykite, kuri programa (Python ar telefono programėlė), versiją ir savo sistemą.
3. Jei galite, pridėkite `steam_idle.log` iš `Documents/Steam Idle Automation` – **pirmiausia pašalinkite API raktus, slapukus ir slaptažodžius.**

Saugumo problemos niekada nerašomos į įprastą žinutę ar viešą įrašą: žr. [SECURITY.md](SECURITY.md).

## Pakeisti ką nors
Pull requests šioje saugykloje gali atidaryti tik prižiūrėtojas, nes kiekvieno pull request numeris yra versijos numeris. Vis tiek galite pakeisti kodą savo kopijoje ir jį parodyti:
1. Sukurkite saugyklos fork ir šaką iš `main`.
2. Paleiskite testus:
   - Python: `python -m unittest discover -s tests` (naujus testus rašykite kaip `unittest.TestCase`).
   - Telefono programėlė: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Įkelkite nuorodą į savo šaką: [Pradėti diskusiją](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Projekto taisyklės
- **Kalba:** kodas, komentarai ir dokumentacija anglų kalba. Naudotojams skirti tekstai ir dokumentacija yra ir 40 vertimu (`docs/i18n/<lang>/`); atnaujinkite juos arba savo įraše parašykite, kad to dar reikia.
- **Versijų numeriai:** kiekvienas `main` pakeitimas yra viena versija, o jos numeris – eilės skaičius: 306-oji yra 3.0.6, 1648-oji – 16.4.8. Pull request turi tą patį numerį, todėl prižiūrėtojas jį atidaro tik tada, kai ateina eilė.
- **Tik jūsų paties paskyra:** jokių funkcijų svetimoms paskyroms, sukčiavimui kelių žaidėjų žaidimuose ar anti-cheat apėjimui.
- **Pasiekimai iš pradžių lieka išjungti.**
- **Jokių paslapčių saugykloje:** niekada neįkelkite raktų, slapukų, slaptažodžių ar pasirašymo failų.

## Elgesio kodeksas
Dalyvaudami sutinkate su [elgesio kodeksu](CODE_OF_CONDUCT.md).
