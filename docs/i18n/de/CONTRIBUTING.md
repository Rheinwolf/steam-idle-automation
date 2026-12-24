# Mitmachen

> 🌍 [English](../../../CONTRIBUTING.md) · **Deutsch** · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md)

> ℹ️ Dies ist eine Übersetzung. Maßgeblich ist die englische Fassung.

Danke, dass du helfen willst! Jede Fehlermeldung, Idee, Übersetzung und jeder Pull Request ist willkommen.

## Fehler melden oder Funktion wünschen
1. Durchsuche zuerst die [vorhandenen Issues](https://github.com/Rheinwolf/steam-idle-automation/issues).
2. Öffne ein neues Issue mit dem Formular **Bug report** oder **Feature request**.
3. Nenne das Programm (Python/Tkinter, Flutter/Dart oder Handy-App), die Version und dein System.
4. Häng wenn möglich `steam_idle.log` aus `Dokumente/Steam Idle Automation` an – **entferne vorher API-Schlüssel, Cookies und Passwörter.**

Sicherheitsprobleme gehören nie in ein öffentliches Issue: siehe [SECURITY.md](SECURITY.md).

## Eine Änderung beitragen
1. Forke das Repository und erstelle einen Branch von `main`.
2. Halte beide Desktop-Programme gleich: Eine Funktion in `src/steam_idle/` braucht meist dieselbe in `flutter_preview/lib/`.
3. Lass die Tests laufen:
   - Python: `python -m unittest discover -s tests` (neue Tests als `unittest.TestCase`).
   - Flutter: `cd flutter_preview && flutter test`.
   - Handy-App: `cd mobile && flutter test`.
4. Trag die Änderung in `CHANGELOG-Python.md` / `CHANGELOG-Flutter.md` / `CHANGELOG-Mobile.md` ein.
5. Öffne einen Pull Request und füll die Vorlage aus.

## Regeln des Projekts
- **Sprache:** Code, Kommentare und Doku auf Englisch. Texte und Doku gibt es zusätzlich in 16 Übersetzungen (`docs/i18n/<sprache>/`); bitte aktualisiere sie oder schreib im Pull Request, dass sie noch fehlen.
- **Versionsnummern:** eine gemeinsame Nummer für alle Programme, keine zweistelligen Teile (auf 3.2.9 folgt 3.3.0). Kleine Fixes erhöhen nur die letzte Stelle.
- **Nur das eigene Konto:** keine Funktionen für fremde Konten, Mehrspieler-Betrug oder Anti-Cheat-Umgehung.
- **Achievements bleiben standardmäßig aus.**
- **Keine Geheimnisse im Repository:** nie Schlüssel, Cookies, Passwörter oder Signierdateien committen.

## Verhaltenskodex
Wer mitmacht, akzeptiert den [Verhaltenskodex](CODE_OF_CONDUCT.md).
