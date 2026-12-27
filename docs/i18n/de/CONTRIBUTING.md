# Mitmachen

> 🌍 [English](../../../CONTRIBUTING.md) · **Deutsch** · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md)

> ℹ️ Dies ist eine Übersetzung. Maßgeblich ist die englische Fassung.

Danke, dass du helfen willst! Jede Fehlermeldung, Idee, Übersetzung und jeder Pull Request ist willkommen.

## Fehler melden oder Funktion wünschen
1. Schreib an [support@rheinwolf.net](mailto:support@rheinwolf.net), was passiert ist oder was du dir wünschst.
2. Nenne das Programm (Python oder Handy-App), die Version und dein System.
3. Häng wenn möglich `steam_idle.log` aus `Dokumente/Steam Idle Automation` an – **entferne vorher API-Schlüssel, Cookies und Passwörter.**

Sicherheitsprobleme gehören nie in eine normale Nachricht oder einen öffentlichen Pull Request: siehe [SECURITY.md](SECURITY.md).

## Eine Änderung beitragen
1. Forke das Repository und erstelle einen Branch von `main`.
2. Lass die Tests laufen:
   - Python: `python -m unittest discover -s tests` (neue Tests als `unittest.TestCase`).
   - Handy-App: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Trag die Änderung in `CHANGELOG.md` / `CHANGELOG-Python.md` / `CHANGELOG-Mobile.md` ein.
4. Öffne einen Pull Request und füll die Vorlage aus.

## Regeln des Projekts
- **Sprache:** Code, Kommentare und Doku auf Englisch. Texte und Doku gibt es zusätzlich in 16 Übersetzungen (`docs/i18n/<sprache>/`); bitte aktualisiere sie oder schreib im Pull Request, dass sie noch fehlen.
- **Versionsnummern:** Jede Änderung auf `main` ist eine Version, und ihre Nummer ist die Anzahl: Die 306. ist 3.0.6, die 1648. ist 16.4.8. Der Pull Request hat dieselbe Nummer, also öffne ihn erst, wenn er als Nächster dran ist.
- **Nur das eigene Konto:** keine Funktionen für fremde Konten, Mehrspieler-Betrug oder Anti-Cheat-Umgehung.
- **Achievements bleiben standardmäßig aus.**
- **Keine Geheimnisse im Repository:** nie Schlüssel, Cookies, Passwörter oder Signierdateien committen.

## Verhaltenskodex
Wer mitmacht, akzeptiert den [Verhaltenskodex](CODE_OF_CONDUCT.md).
