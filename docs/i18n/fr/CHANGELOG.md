# Journal des modifications

> 🌍 [English](../../../CHANGELOG.md) · Français

Toutes les modifications notables de ce projet sont documentées dans ce fichier. Le format suit [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/) et le projet utilise le [versionnage sémantique](https://semver.org/lang/fr/).

## [0.2.0] – 2026-12-13

### Ajouté
- Processus d'arrière-plan `steam_idle.worker` : s'enregistre auprès de Steam avec l'AppID d'un jeu via `steam_api64.dll` (ctypes), tourne pendant une durée définie et s'arrête proprement.
- Prise en charge de plusieurs versions du SDK (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init` ; ISteamUserStats v010–v013 et l'ancien accesseur ; `RequestCurrentStats` optionnel).
- Déblocage optionnel de tous les succès (`--achievements`, désactivé par défaut).
- Arrêt via un fichier d'arrêt, la surveillance du processus parent ou Ctrl+C.
- `test_worker.bat` : test par double-clic avec l'AppID 480 (Spacewar) pendant 2 minutes.
- Tests automatisés avec de fausses bibliothèques Steam et un workflow de tests.

## [0.1.1] – 2026-12-13

### Corrigé
- Le workflow de publication récupère désormais le code avec git directement, car `actions/checkout` ne prend pas en charge les dépôts SHA-256.

## [0.1.0] – 2026-12-13

### Ajouté
- Structure du projet : README, licence MIT, `.gitignore`, journal des modifications.
- Workflow automatique de publication et de paquet (GitHub Actions).
- Guide d'installation et feuille de route.
- Traductions du README et du journal des modifications en 16 langues (`docs/i18n/`).
