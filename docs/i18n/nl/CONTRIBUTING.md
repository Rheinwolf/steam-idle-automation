# Bijdragen

> 🌍 [English](../../../CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · **Nederlands** · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md)

> ℹ️ Dit is een vertaling. De Engelse versie is leidend.

Bedankt dat je wilt helpen! Elke foutmelding, elk idee, elke vertaling en elke pull request is welkom.

## Een fout melden of een functie vragen
1. Zoek eerst in de [bestaande issues](https://github.com/Rheinwolf/steam-idle-automation/issues).
2. Open een nieuwe issue met het formulier **Bug report** of **Feature request**.
3. Vermeld het programma (Python/Tkinter, Flutter/Dart of telefoon-app), de versie en je systeem.
4. Voeg als het kan `steam_idle.log` uit `Documenten/Steam Idle Automation` toe – **haal eerst API-sleutels, cookies en wachtwoorden weg.**

Beveiligingsproblemen horen nooit in een openbare issue: zie [SECURITY.md](SECURITY.md).

## Een wijziging maken
1. Fork de repository en maak een branch vanaf `main`.
2. Houd de twee desktopprogramma's gelijk: een functie in `src/steam_idle/` heeft meestal dezelfde functie in `flutter_preview/lib/` nodig.
3. Draai de tests:
   - Python: `python -m unittest discover -s tests` (nieuwe tests als `unittest.TestCase`).
   - Flutter: `cd flutter_preview && flutter test`.
   - Telefoon-app: `cd mobile && flutter test`.
4. Voeg een regel toe aan `CHANGELOG-Python.md` / `CHANGELOG-Flutter.md` / `CHANGELOG-Mobile.md`.
5. Open een pull request en vul het sjabloon in.

## Regels van het project
- **Taal:** code, commentaar en documentatie in het Engels. Teksten en documentatie bestaan ook in 16 vertalingen (`docs/i18n/<taal>/`); werk ze bij of zeg in de pull request dat ze nog ontbreken.
- **Versienummers:** één gedeeld nummer voor alle programma's, geen delen van twee cijfers (na 3.2.9 komt 3.3.0). Kleine fixes verhogen alleen het laatste deel.
- **Alleen je eigen account:** geen functies voor accounts van anderen, valsspelen in multiplayer of omzeilen van anti-cheat.
- **Achievements blijven standaard uit.**
- **Geen geheimen in de repository:** commit nooit sleutels, cookies, wachtwoorden of ondertekeningsbestanden.

## Gedragscode
Door mee te doen ga je akkoord met de [Gedragscode](CODE_OF_CONDUCT.md).
