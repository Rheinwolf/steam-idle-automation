# Journal des modifications

> 🌍 [English](../../../CHANGELOG.md) · Français

Toutes les modifications notables de ce projet sont documentées dans ce fichier. Le format suit [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/) et le projet utilise le [versionnage sémantique](https://semver.org/lang/fr/).

## [0.1.1] – 2026-12-13

### Corrigé
- Le workflow de publication récupère désormais le code avec git directement, car `actions/checkout` ne prend pas en charge les dépôts SHA-256.

## [0.1.0] – 2026-12-13

### Ajouté
- Structure du projet : README, licence MIT, `.gitignore`, journal des modifications.
- Workflow automatique de publication et de paquet (GitHub Actions).
- Guide d'installation et feuille de route.
- Traductions du README et du journal des modifications en 16 langues (`docs/i18n/`).
