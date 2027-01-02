# Jak pomóc

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · **Polski** · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ To jest tłumaczenie. Wiążąca jest wersja angielska.

Dziękujemy, że chcesz pomóc! Każde zgłoszenie błędu, pomysł i tłumaczenie są mile widziane.

## Zgłoś błąd lub poproś o funkcję
1. Wypełnij formularz: [Zgłoś błąd](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) lub [Zaproponuj pomysł](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). Nie masz konta GitHub? Napisz na [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Podaj program (Python lub aplikacja na telefon), wersję i swój system.
3. Jeśli możesz, dołącz `steam_idle.log` z `Dokumenty/Steam Idle Automation` – **najpierw usuń klucze API, ciasteczka i hasła.**

Problemy z bezpieczeństwem nigdy nie trafiają do zwykłej wiadomości ani do publicznego wpisu: zobacz [SECURITY.md](SECURITY.md).

## Wprowadź zmianę
W tym repozytorium pull requesty może otwierać tylko opiekun projektu, bo każdy numer pull requesta to numer wersji. Możesz jednak zmienić kod we własnej kopii i go pokazać:
1. Zrób fork repozytorium i utwórz gałąź z `main`.
2. Uruchom testy:
   - Python: `python -m unittest discover -s tests` (nowe testy jako `unittest.TestCase`).
   - Aplikacja na telefon: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Opublikuj link do swojej gałęzi: [Rozpocznij dyskusję](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Zasady projektu
- **Język:** kod, komentarze i dokumentacja po angielsku. Teksty i dokumentacja istnieją też w 40 tłumaczeniach (`docs/i18n/<język>/`); zaktualizuj je albo napisz w swoim wpisie, że jeszcze ich brakuje.
- **Numery wersji:** każda zmiana na `main` to jedna wersja, a jej numer to kolejność: 306. to 3.0.6, 1648. to 16.4.8. Pull request ma ten sam numer, więc opiekun otwiera go dopiero, gdy jest następny.
- **Tylko własne konto:** żadnych funkcji dla cudzych kont, oszukiwania w trybie wieloosobowym ani obchodzenia anty-cheatów.
- **Osiągnięcia domyślnie pozostają wyłączone.**
- **Żadnych sekretów w repozytorium:** nigdy nie commituj kluczy, ciasteczek, haseł ani plików podpisu.

## Kodeks postępowania
Biorąc udział, akceptujesz [Kodeks postępowania](CODE_OF_CONDUCT.md).
