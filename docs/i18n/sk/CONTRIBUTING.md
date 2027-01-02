# Prispievanie

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · **Slovenčina** · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ Toto je preklad. Záväzná je anglická verzia.

Ďakujeme, že chcete pomôcť! Každé hlásenie chyby, nápad aj preklad je vítaný.

## Nahlásiť chybu alebo požiadať o funkciu
1. Vyplňte formulár: [Nahlásiť chybu](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) alebo [Navrhnúť nápad](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). Nemáte účet GitHub? Napíšte na [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Napíšte nám, ktorý program (Python alebo aplikácia v telefóne), verziu a svoj systém.
3. Ak môžete, priložte `steam_idle.log` z `Documents/Steam Idle Automation` – **najprv odstráňte kľúče API, súbory cookie a heslá.**

Bezpečnostné problémy nikdy nepatria do bežnej správy ani verejného príspevku: pozri [SECURITY.md](SECURITY.md).

## Navrhnúť zmenu
Pull requesty v tomto repozitári môže otvárať len správca, lebo číslo každého pull requestu je číslom verzie. Kód však môžete zmeniť vo vlastnej kópii a ukázať ho:
1. Vytvorte fork repozitára a vetvu z `main`.
2. Spustite testy:
   - Python: `python -m unittest discover -s tests` (nové testy píšte ako `unittest.TestCase`).
   - Aplikácia v telefóne: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Zverejnite odkaz na svoju vetvu: [Začať diskusiu](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Pravidlá projektu
- **Jazyk:** kód, komentáre a dokumentácia po anglicky. Texty pre používateľov a dokumentácia existujú aj v 40 prekladoch (`docs/i18n/<lang>/`); aktualizujte ich, prosím, alebo v príspevku napíšte, že to ešte potrebujú.
- **Čísla verzií:** každá zmena na `main` je jedna verzia a jej číslo je poradie: 306. je 3.0.6, 1648. je 16.4.8. Pull request má rovnaké číslo, preto ho správca otvára, až keď je na rade.
- **Len vlastný účet:** žiadne funkcie pre cudzie účty, podvádzanie v hrách pre viac hráčov ani obchádzanie ochrany proti podvádzaniu.
- **Achievementy zostávajú predvolene vypnuté.**
- **Žiadne tajné údaje v repozitári:** nikdy necommitujte kľúče, súbory cookie, heslá ani podpisové súbory.

## Kódex správania
Účasťou súhlasíte s [Kódexom správania](CODE_OF_CONDUCT.md).
