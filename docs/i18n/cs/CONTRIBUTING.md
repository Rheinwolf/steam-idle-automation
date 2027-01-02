# Jak přispět

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · **Čeština** · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ Toto je překlad. Závazná je anglická verze.

Děkujeme, že chcete pomoci! Každé hlášení chyby, nápad i překlad je vítaný.

## Nahlásit chybu nebo požádat o funkci
1. Vyplňte formulář: [Nahlásit chybu](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) nebo [Navrhnout nápad](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). Nemáte účet GitHub? Napište na [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Řekněte nám, který program (Python nebo aplikace v telefonu), verzi a svůj systém.
3. Pokud můžete, přiložte `steam_idle.log` ze složky `Documents/Steam Idle Automation` – **nejdřív odstraňte klíče API, cookies a hesla.**

Bezpečnostní problémy nikdy nepatří do běžné zprávy ani veřejného příspěvku: viz [SECURITY.md](SECURITY.md).

## Udělat změnu
Pull requesty v tomto repozitáři smí otevírat jen správce, protože každé číslo pull requestu je číslo verze. Kód ale můžete měnit ve vlastní kopii a ukázat ho:
1. Vytvořte fork repozitáře a z `main` větev.
2. Spusťte testy:
   - Python: `python -m unittest discover -s tests` (nové testy pište jako `unittest.TestCase`).
   - Aplikace v telefonu: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Zveřejněte odkaz na svou větev: [Začít diskusi](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Pravidla projektu
- **Jazyk:** kód, komentáře a dokumentace anglicky. Texty pro uživatele a dokumentace existují i ve 40 překladech (`docs/i18n/<lang>/`); aktualizujte je prosím, nebo v příspěvku napište, že to ještě potřebují.
- **Čísla verzí:** každá změna na `main` je jedna verze a její číslo je pořadí: 306. je 3.0.6, 1648. je 16.4.8. Pull request má stejné číslo, proto ho správce otevře, až když je na řadě.
- **Jen vlastní účet:** žádné funkce pro účty jiných lidí, podvádění ve hře více hráčů ani obcházení anti-cheatu.
- **Achievementy zůstávají ve výchozím stavu vypnuté.**
- **Žádná tajemství v repozitáři:** nikdy necommitujte klíče, cookies, hesla ani podpisové soubory.

## Pravidla chování
Účastí souhlasíte s [Pravidly chování](CODE_OF_CONDUCT.md).
