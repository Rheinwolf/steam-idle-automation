# Mitmachen

> 🌍 [English](../../../.github/CONTRIBUTING.md) · **Deutsch** · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ Dies ist eine Übersetzung. Maßgeblich ist die englische Fassung.

Danke, dass du helfen willst! Jede Fehlermeldung, Idee und Übersetzung ist willkommen.

## Fehler melden oder Funktion wünschen
1. Füll das Formular aus: [Fehler melden](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) oder [Idee vorschlagen](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). Kein GitHub-Konto? Schreib an [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Nenne das Programm (Python oder Handy-App), die Version und dein System.
3. Häng wenn möglich `steam_idle.log` aus `Dokumente/Steam Idle Automation` an – **entferne vorher API-Schlüssel, Cookies und Passwörter.**

Sicherheitsprobleme gehören nie in eine normale Nachricht oder einen öffentlichen Beitrag: siehe [SECURITY.md](SECURITY.md).

## Eine Änderung beitragen
Pull Requests kann in diesem Repository nur der Maintainer öffnen, weil jede Pull-Request-Nummer eine Versionsnummer ist. Du kannst den Code trotzdem in deiner eigenen Kopie ändern und ihn zeigen:
1. Forke das Repository und erstelle einen Branch von `main`.
2. Lass die Tests laufen:
   - Python: `python -m unittest discover -s tests` (neue Tests als `unittest.TestCase`).
   - Handy-App: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Poste den Link zu deinem Branch: [Diskussion starten](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Regeln des Projekts
- **Sprache:** Code, Kommentare und Doku auf Englisch. Texte und Doku gibt es zusätzlich in 40 Übersetzungen (`docs/i18n/<sprache>/`); bitte aktualisiere sie oder schreib in deinem Beitrag, dass sie noch fehlen.
- **Versionsnummern:** Jede Änderung auf `main` ist eine Version, und ihre Nummer ist die Anzahl: Die 306. ist 3.0.6, die 1648. ist 16.4.8. Der Pull Request hat dieselbe Nummer, also öffnet ihn der Maintainer erst, wenn er als Nächster dran ist.
- **Nur das eigene Konto:** keine Funktionen für fremde Konten, Mehrspieler-Betrug oder Anti-Cheat-Umgehung.
- **Achievements bleiben standardmäßig aus.**
- **Keine Geheimnisse im Repository:** nie Schlüssel, Cookies, Passwörter oder Signierdateien committen.

## Verhaltenskodex
Wer mitmacht, akzeptiert den [Verhaltenskodex](CODE_OF_CONDUCT.md).
