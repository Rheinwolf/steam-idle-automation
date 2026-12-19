# Instalacja i pierwsze uruchomienie

## 1. Pobierz
Otwórz [najnowsze wydanie](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) i wybierz plik:
- **Windows:** `…-Flutter-Dart-Setup.exe` (zalecany), `…-Python-Tkinter-Setup.exe` albo `…-Combo-Setup.exe` dla obu. Wersje przenośne (`…-Portable.exe`) nie wymagają instalacji.
- **macOS (Apple Silicon):** `…-macos-arm64.dmg` – przy pierwszym uruchomieniu: prawy klik → **Otwórz**.
- **Linux / Steam Deck:** `.deb`, `.tar.gz` lub `-Portable.AppImage` (nadaj prawo wykonywania, potem dwuklik).
- **Telefon:** `…-Android.apk` lub `…-iOS-unsigned.ipa` (zainstaluj przez Sideloadly).

## 2. Uruchom
1. Uruchom Steam i zaloguj się.
2. Uruchom Steam Idle Automation. Biblioteka ładuje się sama – klucz API nie jest potrzebny.
3. *Opcjonalnie:* w **Ustawieniach** wpisz darmowy klucz Steam Web API i swój SteamID64, aby mieć dokładne czasy gry z chmury. Nigdy nie udostępniaj klucza.

## 3. Pierwsza próba
1. Kliknij **Test (2 min)**: Steam powinien pokazać grę testową jako uruchomioną.
2. Wybierz **Czas gry** lub **Osiągnięcia** i kliknij **Start**.
3. Program możesz zamknąć w każdej chwili; przy następnym uruchomieniu kontynuuje od miejsca zatrzymania.

## Pilot w telefonie
Włącz na komputerze **Ustawienia → Pilot w telefonie** i zeskanuj kod QR aplikacją lub aparatem (ta sama sieć Wi-Fi). Poza domem użyj Tailscale.

Ustawienia i postęp są zapisane w `Dokumenty/Steam Idle Automation`.
