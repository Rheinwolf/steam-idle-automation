# Bijdragen

> 🌍 [English](../../../CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · **Nederlands** · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md)

> ℹ️ Dit is een vertaling. De Engelse versie is leidend.

Bedankt dat je wilt helpen! Elke foutmelding, elk idee, elke vertaling en elke pull request is welkom.

## Een fout melden of een functie vragen
1. Schrijf naar [support@rheinwolf.net](mailto:support@rheinwolf.net) wat er gebeurde of wat je graag wilt.
2. Vermeld het programma (Python of telefoon-app), de versie en je systeem.
3. Voeg als het kan `steam_idle.log` uit `Documenten/Steam Idle Automation` toe – **haal eerst API-sleutels, cookies en wachtwoorden weg.**

Beveiligingsproblemen horen nooit in een gewoon bericht of een openbare pull request: zie [SECURITY.md](SECURITY.md).

## Een wijziging maken
1. Fork de repository en maak een branch vanaf `main`.
2. Draai de tests:
   - Python: `python -m unittest discover -s tests` (nieuwe tests als `unittest.TestCase`).
   - Telefoon-app: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Voeg een regel toe aan `CHANGELOG.md` / `CHANGELOG-Python.md` / `CHANGELOG-Mobile.md`.
4. Open een pull request en vul het sjabloon in.

## Regels van het project
- **Taal:** code, commentaar en documentatie in het Engels. Teksten en documentatie bestaan ook in 16 vertalingen (`docs/i18n/<taal>/`); werk ze bij of zeg in de pull request dat ze nog ontbreken.
- **Versienummers:** elke wijziging op `main` is één versie en het nummer is de telling: de 306e is 3.0.6, de 1648e is 16.4.8. De pull request heeft hetzelfde nummer, dus open hem pas als hij de volgende is.
- **Alleen je eigen account:** geen functies voor accounts van anderen, valsspelen in multiplayer of omzeilen van anti-cheat.
- **Achievements blijven standaard uit.**
- **Geen geheimen in de repository:** commit nooit sleutels, cookies, wachtwoorden of ondertekeningsbestanden.

## Gedragscode
Door mee te doen ga je akkoord met de [Gedragscode](CODE_OF_CONDUCT.md).
