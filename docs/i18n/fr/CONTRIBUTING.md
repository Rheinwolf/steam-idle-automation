# Contribuer

> 🌍 [English](../../../CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · **Français** · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md)

> ℹ️ Ceci est une traduction. La version anglaise fait foi.

Merci de vouloir aider ! Chaque rapport de bug, idée, traduction et pull request est bienvenu.

## Signaler un bug ou demander une fonction
1. Cherche d'abord dans les [issues existantes](https://github.com/Rheinwolf/steam-idle-automation/issues).
2. Ouvre une nouvelle issue avec le formulaire **Bug report** ou **Feature request**.
3. Indique le programme (Python/Tkinter, Flutter/Dart ou application mobile), la version et ton système.
4. Joins si possible `steam_idle.log` depuis `Documents/Steam Idle Automation` – **retire d'abord les clés API, cookies et mots de passe.**

Les problèmes de sécurité ne vont jamais dans une issue publique : voir [SECURITY.md](SECURITY.md).

## Proposer une modification
1. Fais un fork du dépôt et crée une branche depuis `main`.
2. Garde les deux programmes de bureau alignés : une fonction dans `src/steam_idle/` demande en général la même dans `flutter_preview/lib/`.
3. Lance les tests :
   - Python : `python -m unittest discover -s tests` (nouveaux tests en `unittest.TestCase`).
   - Flutter : `cd flutter_preview && flutter test`.
   - Application mobile : `cd mobile && flutter test`.
4. Ajoute une entrée dans `CHANGELOG-Python.md` / `CHANGELOG-Flutter.md` / `CHANGELOG-Mobile.md`.
5. Ouvre une pull request et remplis le modèle.

## Règles du projet
- **Langue :** code, commentaires et docs en anglais. Les textes et docs existent aussi en 16 traductions (`docs/i18n/<langue>/`) ; mets-les à jour ou indique dans la pull request qu'elles restent à faire.
- **Numéros de version :** un seul numéro pour tous les programmes, sans partie à deux chiffres (après 3.2.9 vient 3.3.0). Les petits correctifs n'augmentent que la dernière partie.
- **Ton propre compte uniquement :** pas de fonctions pour les comptes d'autrui, la triche en multijoueur ou le contournement d'anti-triche.
- **Les succès restent désactivés par défaut.**
- **Aucun secret dans le dépôt :** ne commite jamais de clés, cookies, mots de passe ou fichiers de signature.

## Code de conduite
En participant, tu acceptes le [Code de conduite](CODE_OF_CONDUCT.md).
