# Bijdragen

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · **Nederlands** · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ Dit is een vertaling. De Engelse versie is leidend.

Bedankt dat je wilt helpen! Elke foutmelding, elk idee en elke vertaling is welkom.

## Een fout melden of een functie vragen
1. Vul het formulier in: [Fout melden](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) of [Idee voorstellen](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). Geen GitHub-account? Schrijf naar [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Vermeld het programma (Python of telefoon-app), de versie en je systeem.
3. Voeg als het kan `steam_idle.log` uit `Documenten/Steam Idle Automation` toe – **haal eerst API-sleutels, cookies en wachtwoorden weg.**

Beveiligingsproblemen horen nooit in een gewoon bericht of een openbaar bericht: zie [SECURITY.md](SECURITY.md).

## Een wijziging maken
In deze repository kan alleen de beheerder pull requests openen, omdat elk pull-requestnummer een versienummer is. Je kunt de code wel in je eigen kopie aanpassen en laten zien:
1. Fork de repository en maak een branch vanaf `main`.
2. Draai de tests:
   - Python: `python -m unittest discover -s tests` (nieuwe tests als `unittest.TestCase`).
   - Telefoon-app: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Plaats de link naar je branch: [Discussie starten](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Regels van het project
- **Taal:** code, commentaar en documentatie in het Engels. Teksten en documentatie bestaan ook in 40 vertalingen (`docs/i18n/<taal>/`); werk ze bij of zeg in je bericht dat ze nog ontbreken.
- **Versienummers:** elke wijziging op `main` is één versie en het nummer is de telling: de 306e is 3.0.6, de 1648e is 16.4.8. De pull request heeft hetzelfde nummer, dus de beheerder opent hem pas als hij de volgende is.
- **Alleen je eigen account:** geen functies voor accounts van anderen, valsspelen in multiplayer of omzeilen van anti-cheat.
- **Achievements blijven standaard uit.**
- **Geen geheimen in de repository:** commit nooit sleutels, cookies, wachtwoorden of ondertekeningsbestanden.

## Gedragscode
Door mee te doen ga je akkoord met de [Gedragscode](CODE_OF_CONDUCT.md).
