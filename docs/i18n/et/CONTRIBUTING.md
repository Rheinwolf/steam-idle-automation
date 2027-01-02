# Kaasalöömine

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · **Eesti** · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ See on tõlge. Määrav on ingliskeelne versioon.

Aitäh, et soovite aidata! Iga veateade, idee ja tõlge on teretulnud.

## Teatage veast või küsige funktsiooni
1. Täitke vorm: [Teatage veast](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) või [Pakkuge välja idee](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). Pole GitHubi kontot? Kirjutage aadressile [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Öelge meile, milline programm (Python või telefonirakendus), versioon ja teie süsteem.
3. Lisage võimalusel `steam_idle.log` kaustast `Documents/Steam Idle Automation` – **enne eemaldage API võtmed, küpsised ja paroolid.**

Turvaprobleemid ei käi kunagi tavalisse sõnumisse ega avalikku postitusse: vt [SECURITY.md](SECURITY.md).

## Tehke muudatus
Pull request’e saab selles hoidlas avada ainult haldaja, sest iga pull request’i number on versiooninumber. Koodi võite ikkagi oma koopias muuta ja seda näidata:
1. Tehke hoidlast fork ja looge haru `main` pealt.
2. Käivitage testid:
   - Python: `python -m unittest discover -s tests` (uued testid kirjutage kujul `unittest.TestCase`).
   - Telefonirakendus: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Postitage link oma harule: [Alustage arutelu](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Projekti reeglid
- **Keel:** kood, kommentaarid ja dokumentatsioon inglise keeles. Kasutajale mõeldud tekstid ja dokumentatsioon on olemas ka 40 tõlkes (`docs/i18n/<lang>/`); palun uuendage neid või öelge oma postituses, et see on veel tegemata.
- **Versiooninumbrid:** iga muudatus harus `main` on üks versioon ja selle number on järjekorranumber: 306. on 3.0.6, 1648. on 16.4.8. Pull request’il on sama number, seepärast avab haldaja selle alles siis, kui see on järgmine.
- **Ainult teie enda konto:** ei mingeid funktsioone teiste inimeste kontode, mitmikmängus petmise ega pettusevastasest kaitsest möödahiilimise jaoks.
- **Saavutused jäävad vaikimisi välja lülitatuks.**
- **Hoidlas pole saladusi:** ärge kunagi lisage commit’i võtmeid, küpsiseid, paroole ega allkirjastamisfaile.

## Käitumisjuhend
Kaasa lüües nõustute [käitumisjuhendiga](CODE_OF_CONDUCT.md).
