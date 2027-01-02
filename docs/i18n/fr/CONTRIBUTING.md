# Contribuer

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · **Français** · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ Ceci est une traduction. La version anglaise fait foi.

Merci de vouloir aider ! Chaque rapport de bug, idée et traduction est bienvenu.

## Signaler un bug ou demander une fonction
1. Remplis le formulaire : [Signaler un bug](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) ou [Proposer une idée](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). Pas de compte GitHub ? Écris à [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Indique le programme (Python ou application mobile), la version et ton système.
3. Joins si possible `steam_idle.log` depuis `Documents/Steam Idle Automation` – **retire d'abord les clés API, cookies et mots de passe.**

Les problèmes de sécurité ne vont jamais dans un message ordinaire ni dans un message public : voir [SECURITY.md](SECURITY.md).

## Proposer une modification
Dans ce dépôt, seul le mainteneur peut ouvrir des pull requests, car chaque numéro de pull request est un numéro de version. Tu peux quand même modifier le code dans ta propre copie et le montrer :
1. Fais un fork du dépôt et crée une branche depuis `main`.
2. Lance les tests :
   - Python : `python -m unittest discover -s tests` (nouveaux tests en `unittest.TestCase`).
   - Application mobile : `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Publie le lien vers ta branche : [Lancer une discussion](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Règles du projet
- **Langue :** code, commentaires et docs en anglais. Les textes et docs existent aussi en 40 traductions (`docs/i18n/<langue>/`) ; mets-les à jour ou indique dans ton message qu'elles restent à faire.
- **Numéros de version :** chaque changement sur `main` est une version et son numéro est son rang : la 306e est 3.0.6, la 1648e est 16.4.8. La pull request porte le même numéro, le mainteneur ne l'ouvre donc que quand c'est son tour.
- **Ton propre compte uniquement :** pas de fonctions pour les comptes d'autrui, la triche en multijoueur ou le contournement d'anti-triche.
- **Les succès restent désactivés par défaut.**
- **Aucun secret dans le dépôt :** ne commite jamais de clés, cookies, mots de passe ou fichiers de signature.

## Code de conduite
En participant, tu acceptes le [Code de conduite](CODE_OF_CONDUCT.md).
