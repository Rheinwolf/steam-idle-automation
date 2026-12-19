# Jak pomóc

> 🌍 [English](../../../CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · **Polski** · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md)

> ℹ️ To jest tłumaczenie. Wiążąca jest wersja angielska.

Dziękujemy, że chcesz pomóc! Każde zgłoszenie błędu, pomysł, tłumaczenie i pull request są mile widziane.

## Zgłoś błąd lub poproś o funkcję
1. Najpierw przeszukaj [istniejące issues](https://github.com/Rheinwolf/steam-idle-automation/issues).
2. Otwórz nowe issue formularzem **Bug report** lub **Feature request**.
3. Podaj program (Python/Tkinter, Flutter/Dart lub aplikacja na telefon), wersję i swój system.
4. Jeśli możesz, dołącz `steam_idle.log` z `Dokumenty/Steam Idle Automation` – **najpierw usuń klucze API, ciasteczka i hasła.**

Problemy z bezpieczeństwem nigdy nie trafiają do publicznego issue: zobacz [SECURITY.md](SECURITY.md).

## Wprowadź zmianę
1. Zrób fork repozytorium i utwórz gałąź z `main`.
2. Utrzymuj oba programy desktopowe w zgodzie: funkcja w `src/steam_idle/` zwykle wymaga tej samej w `flutter_preview/lib/`.
3. Uruchom testy:
   - Python: `python -m unittest discover -s tests` (nowe testy jako `unittest.TestCase`).
   - Flutter: `cd flutter_preview && flutter test`.
   - Aplikacja na telefon: `cd mobile && flutter test`.
4. Dodaj wpis do `CHANGELOG-Python.md` / `CHANGELOG-Flutter.md` / `CHANGELOG-Mobile.md`.
5. Otwórz pull request i wypełnij szablon.

## Zasady projektu
- **Język:** kod, komentarze i dokumentacja po angielsku. Teksty i dokumentacja istnieją też w 16 tłumaczeniach (`docs/i18n/<język>/`); zaktualizuj je albo napisz w pull requeście, że jeszcze ich brakuje.
- **Numery wersji:** jeden wspólny numer dla wszystkich programów, bez części dwucyfrowych (po 3.2.9 jest 3.3.0). Małe poprawki zwiększają tylko ostatnią część.
- **Tylko własne konto:** żadnych funkcji dla cudzych kont, oszukiwania w trybie wieloosobowym ani obchodzenia anty-cheatów.
- **Osiągnięcia domyślnie pozostają wyłączone.**
- **Żadnych sekretów w repozytorium:** nigdy nie commituj kluczy, ciasteczek, haseł ani plików podpisu.

## Kodeks postępowania
Biorąc udział, akceptujesz [Kodeks postępowania](CODE_OF_CONDUCT.md).
