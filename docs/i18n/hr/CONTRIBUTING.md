# Doprinos

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · **Hrvatski** · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ Ovo je prijevod. Mjerodavna je engleska verzija.

Hvala što želiš pomoći! Svaka prijava greške, ideja i prijevod su dobrodošli.

## Prijavi grešku ili zatraži funkciju
1. Ispuni obrazac: [Prijavi grešku](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) ili [Predloži ideju](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). Nemaš GitHub račun? Piši na [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Navedi koji program (Python ili telefonska aplikacija), verziju i svoj sustav.
3. Ako možeš, priloži `steam_idle.log` iz `Documents/Steam Idle Automation` – **najprije ukloni API ključeve, kolačiće i lozinke.**

Sigurnosni problemi nikad ne idu u običnu poruku ili javnu objavu: vidi [SECURITY.md](SECURITY.md).

## Napravi promjenu
Pull requestovi u ovom repozitoriju otvoreni su samo održavatelju jer je svaki njihov broj broj verzije. Kod svejedno možeš promijeniti u vlastitoj kopiji i pokazati ga:
1. Napravi fork repozitorija i granu iz `main`.
2. Pokreni testove:
   - Python: `python -m unittest discover -s tests` (nove testove piši kao `unittest.TestCase`).
   - Telefonska aplikacija: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Objavi poveznicu na svoju granu: [Započni raspravu](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Pravila projekta
- **Jezik:** kod, komentari i dokumentacija na engleskom. Tekstovi za korisnike i dokumentacija postoje i u 40 prijevodu (`docs/i18n/<lang>/`); ažuriraj ih ili u svojoj objavi napiši da im to još treba.
- **Brojevi verzija:** svaka promjena na `main` jedna je verzija, a njezin je broj redni broj: 306. je 3.0.6, 1648. je 16.4.8. Pull request nosi isti broj, pa ga održavatelj otvara tek kad je na redu.
- **Samo vlastiti račun:** bez funkcija za tuđe račune, varanje u igrama za više igrača ili zaobilaženje zaštite protiv varanja.
- **Postignuća su prema zadanim postavkama isključena.**
- **Bez tajni u repozitoriju:** nikad ne šalji ključeve, kolačiće, lozinke ni datoteke za potpisivanje.

## Kodeks ponašanja
Sudjelovanjem prihvaćaš [Kodeks ponašanja](CODE_OF_CONDUCT.md).
