# Osallistuminen

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · **Suomi** · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ Tämä on käännös. Englanninkielinen versio on ratkaiseva.

Kiitos, että haluat auttaa! Jokainen virheilmoitus, idea ja käännös on tervetullut.

## Ilmoita virheestä tai pyydä ominaisuutta
1. Täytä lomake: [Ilmoita virheestä](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) tai [Ehdota ideaa](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). Eikö sinulla ole GitHub-tiliä? Kirjoita osoitteeseen [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Kerro, mikä ohjelma (Python vai puhelinsovellus), versio ja järjestelmäsi.
3. Liitä mukaan `steam_idle.log` kansiosta `Documents/Steam Idle Automation`, jos voit – **poista ensin API-avaimet, evästeet ja salasanat.**

Tietoturvaongelmat eivät koskaan kuulu tavalliseen viestiin tai julkiseen julkaisuun: katso [SECURITY.md](SECURITY.md).

## Tee muutos
Pull requestit ovat tässä tietovarastossa avoinna vain ylläpitäjälle, koska jokainen pull requestin numero on versionumero. Voit silti muuttaa koodia omassa kopiossasi ja näyttää sen:
1. Haarauta tietovarasto ja luo haara `main`-haarasta.
2. Aja testit:
   - Python: `python -m unittest discover -s tests` (kirjoita uudet testit muodossa `unittest.TestCase`).
   - Puhelinsovellus: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Julkaise linkki haaraasi: [Aloita keskustelu](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Projektin säännöt
- **Kieli:** koodi, kommentit ja dokumentaatio englanniksi. Käyttäjälle näkyvät tekstit ja dokumentaatio ovat olemassa myös 40 käännöksenä (`docs/i18n/<lang>/`); päivitä ne tai sano julkaisussasi, että ne vielä tarvitsevat sitä.
- **Versionumerot:** jokainen muutos `main`-haarassa on yksi versio, ja sen numero on järjestysluku: 306. on 3.0.6, 1648. on 16.4.8. Pull requestilla on sama numero, joten ylläpitäjä avaa sen vasta, kun se on vuorossa.
- **Vain oma tilisi:** ei ominaisuuksia muiden tileille, moninpelihuijaukseen tai huijauksenestojen kiertämiseen.
- **Saavutukset pysyvät oletuksena pois käytöstä.**
- **Ei salaisuuksia tietovarastoon:** älä koskaan lisää avaimia, evästeitä, salasanoja tai allekirjoitustiedostoja.

## Käytössäännöt
Osallistumalla hyväksyt [käytössäännöt](CODE_OF_CONDUCT.md).
