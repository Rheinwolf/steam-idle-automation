# Sodelovanje

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · **Slovenščina** · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ To je prevod. Velja angleška različica.

Hvala, ker želite pomagati! Vsaka prijava napake, ideja in prevod so dobrodošli.

## Prijavite napako ali predlagajte funkcijo
1. Izpolnite obrazec: [Prijavi napako](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) ali [Predlagaj idejo](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). Nimate računa GitHub? Pišite na [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Povejte nam, kateri program (Python ali aplikacija za telefon), različico in svoj sistem.
3. Če lahko, priložite `steam_idle.log` iz `Documents/Steam Idle Automation` – **prej odstranite ključe API, piškotke in gesla.**

Varnostne težave nikoli ne sodijo v običajno sporočilo ali javno objavo: glejte [SECURITY.md](SECURITY.md).

## Naredite spremembo
Pull requeste v tem repozitoriju lahko odpira samo vzdrževalec, ker je vsaka številka pull requesta številka različice. Kodo lahko kljub temu spremenite v svoji kopiji in jo pokažete:
1. Naredite fork repozitorija in iz `main` ustvarite vejo.
2. Zaženite teste:
   - Python: `python -m unittest discover -s tests` (nove teste pišite kot `unittest.TestCase`).
   - Aplikacija za telefon: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Objavite povezavo do svoje veje: [Začni razpravo](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Pravila projekta
- **Jezik:** koda, komentarji in dokumentacija v angleščini. Besedila za uporabnike in dokumentacija obstajajo tudi v 40 prevodih (`docs/i18n/<lang>/`); posodobite jih ali v svoji objavi povejte, da je to še treba narediti.
- **Številke različic:** vsaka sprememba v `main` je ena različica in njena številka je zaporedno število: 306. je 3.0.6, 1648. je 16.4.8. Pull request ima isto številko, zato ga vzdrževalec odpre šele, ko je na vrsti.
- **Samo vaš lastni račun:** brez funkcij za račune drugih ljudi, za goljufanje v igrah za več igralcev ali za obhod zaščite proti goljufanju.
- **Dosežki ostanejo privzeto izklopljeni.**
- **Brez skrivnosti v repozitoriju:** nikoli ne dodajajte ključev, piškotkov, gesel ali datotek za podpisovanje.

## Kodeks vedenja
S sodelovanjem sprejemate [kodeks vedenja](CODE_OF_CONDUCT.md).
