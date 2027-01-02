# Guide du développeur

## Structure du dépôt

| Chemin | Contenu |
|---|---|
| `src/steam_idle/` | programme Python/Qt (`app.py` interface, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = un jeu, `library.py`, `freepackages.py`, outils …) |
| `mobile/` | application mobile (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | tests Python (`unittest`), fausses bibliothèques Steam en C |
| `packaging/` | scripts PyInstaller/Inno Setup, aides de compilation |
| `docs/` | `REMOTE_API.md`, traductions dans `docs/i18n/<lang>/`, **ce wiki dans `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Lancer et tester

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: l'interface
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: la CI utilise unittest – écrire des unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

Le worker affiche `STATUS starting|achievements|running|finished|stopped|error` ; codes de sortie `0` terminé/arrêté, `2` problème de bibliothèque, `3` échec d'init Steam.

## Règles du projet

- Tout en **anglais**, plus 40 traductions : `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Un numéro de version commun dans `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Jamais de parties à deux chiffres (pas de 2.10.0) ; petites choses = pas de patch.
- Chaque version : entrées dans `CHANGELOG.md`, `CHANGELOG-Python.md` (et `CHANGELOG-Mobile.md` si l'app mobile change) plus leurs 40 traductions.
- Le dépôt utilise des **identifiants d'objet SHA-256** : `actions/checkout` ne fonctionne pas, les workflows utilisent `git init --object-format=sha256`.
- N'enregistrer les fichiers de données que via **safe_store** (`src/steam_idle/safe_store.py`) : fichier temporaire unique, vérification, `.bak`, verrou et fusion quand plusieurs programmes enregistrent (fenêtre, mode serveur). Données de test communes : `tests/fixtures/shared/`.

## Version publiée

Chaque push sur `main` construit une version `v<VERSION>` : Setup/Portable Windows, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), `.apk` Android, `.ipa` iOS non signé, ZIP des sources et un paquet Docker GHCR. Les fichiers Mac et iPhone suivent après la publication (`mac-files.yml`).

Une release n'est construite qu'une fois le job `verify` (`python -m unittest`) réussi.

## SQLite (1.3.3)

Le programme utilise le SQLite fixé dans `third_party/sqlite` (`VERSION.json` contient la version et le SHA3-256 de chaque fichier de sqlite.org). La compilation Windows de l’app Python prend le `sqlite3.dll` officiel de cette version. Le job CI *SQLite is the newest release* passe au rouge quand sqlite.org en a un plus récent : lancez `python packaging/sqlite_latest.py --update` et validez `third_party/sqlite`.

## Cache Free Packages par type (1.3.4)

La recherche Store s'exécute une fois par type de contenu (`stream_all_kinds` / `FreeScanOptions.onlyKind`), les types affichés d'abord ; le filtre s'applique à l'affichage (`cached_kinds_view` / `filterAndSort`). `cache_store` fait un `wal_checkpoint` passif après chaque enregistrement et `TRUNCATE` à la fermeture ; `info()` compte la partie `items` comme entrées et toutes les lignes comme taille.

## Installateur d'aperçu par pull request (1.3.5)

`.github/workflows/preview-setup.yml` construit l'installateur x64, puis le `…-Windows-Setup.exe` combiné avec `installer_combo.iss` (sans les programmes ARM64 ; le script ne les ajoute que s'ils existent), lance l'autotest de la fenêtre d'installation et le publie comme artefact `preview-windows-setup` (conservé 7 jours). Un push plus récent sur la même pull request annule la construction précédente.

## Ajouter une langue (3.6.0)

Tous les textes de l'app de bureau sont dans `languages/<code>.json`, un fichier par langue, triés par thème. Une nouvelle langue ne demande aucun code :

1. `python packaging/languages.py new <code> <nom> <nom anglais>` crée le fichier avec les textes anglais. Sa première ligne dit comment la langue s'appelle et comment les systèmes l'appellent ; il n'y a pas d'autre liste (3.6.5).
2. Traduire et laisser tel quel tout ce qui est entre `{accolades}`. `python packaging/languages.py open <code>` montre ce qui manque encore.
3. `python packaging/languages.py write`, puis `check`. Cela ajoute aussi la langue aux Setups.
4. Les apps mobiles, l'extension de navigateur, les plugins, ce wiki, le README et les journaux des modifications en font aussi partie. `python packaging/language_complete.py <code>` montre ce qui manque ; une langue ne sort que lorsqu'il ne manque rien. Seul un dialecte (`dialect_of`) se passe de wiki, de journaux et de la question dans le Setup. Il n'a pas non plus de README à lui : celui de sa langue le présente en quelques lignes, et la page de wiki `<langue>-Dialects` raconte le reste.

## Garder ce wiki à jour

Le wiki se trouve dans **`docs/wiki/`** du dépôt. Le workflow `wiki.yml` le copie dans le wiki GitHub à chaque push sur `main` qui modifie `docs/wiki/`. **Ne modifiez pas les pages sur le site du wiki** – elles sont écrasées.

- Pages anglaises : `docs/wiki/<Page>.md`
- Traductions : `docs/wiki/<lang>-<Page>.md` (les noms de pages doivent être uniques)
- Chaque changement de fonction ou de réglage → mettre à jour la page anglaise **et** les 40 traductions dans la même pull request.
- `tests/test_wiki.py` vérifie que chaque page existe dans les 41 langues et que les liens du wiki pointent vers des pages existantes.
