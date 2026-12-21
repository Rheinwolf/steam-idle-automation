# Guide du développeur

## Structure du dépôt

| Chemin | Contenu |
|---|---|
| `src/steam_idle/` | programme Python/Tkinter (`app.py` interface, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = un jeu, `library.py`, `freepackages.py`, outils …) |
| `flutter_preview/` | programme Flutter/Dart (`lib/main.dart`, `lib/core/*`, worker Dart `bin/steam_worker.dart`) |
| `mobile/` | application mobile (Flutter, Android + iOS) |
| `tests/` | tests Python (`unittest`), fausses bibliothèques Steam en C |
| `packaging/` | scripts PyInstaller/Inno Setup, aides de compilation |
| `docs/` | `REMOTE_API.md`, traductions dans `docs/i18n/<lang>/`, **ce wiki dans `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `wiki.yml` |

## Lancer et tester

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: l'interface
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: la CI utilise unittest – écrire des unittest.TestCase
cd flutter_preview && flutter test
```

Le worker affiche `STATUS starting|achievements|running|finished|stopped|error` ; codes de sortie `0` terminé/arrêté, `2` problème de bibliothèque, `3` échec d'init Steam.

## Règles du projet

- Tout en **anglais**, plus 16 traductions : `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi`.
- **Les deux programmes** reçoivent chaque fonction (parité).
- Un numéro de version commun dans `VERSION`, `src/steam_idle/__init__.py`, `flutter_preview/pubspec.yaml`, `mobile/pubspec.yaml`, `kAppVersion` dans `flutter_preview/lib/main.dart` et `mobile/lib/version.dart`. Jamais de parties à deux chiffres (pas de 2.10.0) ; petites choses = pas de patch.
- Chaque version : entrées dans `CHANGELOG-Python.md`, `CHANGELOG-Flutter.md` (et `CHANGELOG-Mobile.md` si l'app mobile change) plus leurs 16 traductions.
- Le dépôt utilise des **identifiants d'objet SHA-256** : `actions/checkout` ne fonctionne pas, les workflows utilisent `git init --object-format=sha256`.
- N'enregistrer les fichiers de données que via **safe_store** (`src/steam_idle/safe_store.py` / `flutter_preview/lib/core/safe_store.dart`) : fichier temporaire unique, vérification, `.bak`, verrou et fusion quand les deux programmes enregistrent. Données de test communes aux deux applis : `tests/fixtures/shared/`.

## Version publiée

Chaque push sur `main` construit une version `v<VERSION>` : Setup/Portable Windows pour les deux programmes + Combo Setup, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), `.apk` Android, `.ipa` iOS non signé, ZIP des sources et un paquet Docker GHCR. Les fichiers Mac et iPhone suivent après la publication (`mac-files.yml`).

Une release n'est construite qu'une fois le job `verify` (tous les tests Python et Flutter plus `flutter analyze`) réussi.

## SQLite (3.7.6)

Les deux programmes utilisent le SQLite fixé dans `third_party/sqlite` (`VERSION.json` contient la version et le SHA3-256 de chaque fichier de sqlite.org). L’app Flutter compile `sqlite3.c` via la section `hooks` de `flutter_preview/pubspec.yaml` ; la compilation Windows de l’app Python prend le `sqlite3.dll` officiel de cette version. Le job CI *SQLite is the newest release* passe au rouge quand sqlite.org en a un plus récent : lancez `python packaging/sqlite_latest.py --update` et validez `third_party/sqlite`. `sqlite3.c` et `sqlite3.h` ne sont pas dans git (les analyseurs de code signaleraient le code SQLite comme le nôtre) : `python packaging/sqlite_latest.py --fetch` les télécharge, vérifiés avec le SHA3-256 épinglé, avant chaque build Flutter – lancez-le aussi une fois en local.

## Cache Free Packages par type (3.7.7)

La recherche Store s'exécute une fois par type de contenu (`stream_all_kinds` / `FreeScanOptions.onlyKind`), les types affichés d'abord ; le filtre s'applique à l'affichage (`cached_kinds_view` / `filterAndSort`). `cache_store` fait un `wal_checkpoint` passif après chaque enregistrement et `TRUNCATE` à la fermeture ; `info()` compte la partie `items` comme entrées et toutes les lignes comme taille.

## Installateur d'aperçu par pull request (3.7.8)

`.github/workflows/preview-setup.yml` construit en parallèle les installateurs x64 Python et Flutter, puis le `…-Windows-Setup.exe` combiné avec `installer_combo.iss` (sans les programmes ARM64 ; le script ne les ajoute que s'ils existent), lance l'autotest de la fenêtre d'installation et le publie comme artefact `preview-windows-setup` (conservé 7 jours). Un push plus récent sur la même pull request annule la construction précédente.

## Garder ce wiki à jour

Le wiki se trouve dans **`docs/wiki/`** du dépôt. Le workflow `wiki.yml` le copie dans le wiki GitHub à chaque push sur `main` qui modifie `docs/wiki/`. **Ne modifiez pas les pages sur le site du wiki** – elles sont écrasées.

- Pages anglaises : `docs/wiki/<Page>.md`
- Traductions : `docs/wiki/<lang>-<Page>.md` (les noms de pages doivent être uniques)
- Chaque changement de fonction ou de réglage → mettre à jour la page anglaise **et** les 16 traductions dans la même pull request.
- `tests/test_wiki.py` vérifie que chaque page existe dans les 17 langues et que les liens du wiki pointent vers des pages existantes.
