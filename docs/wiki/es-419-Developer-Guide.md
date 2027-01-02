# Guía para desarrolladores

## Estructura del repositorio

| Ruta | Contenido |
|---|---|
| `src/steam_idle/` | programa Python/Qt (`app.py` interfaz, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = un juego, `library.py`, `freepackages.py`, herramientas …) |
| `mobile/` | app móvil (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | tests de Python (`unittest`), bibliotecas Steam falsas en C |
| `packaging/` | scripts de PyInstaller/Inno Setup, ayudas de compilación |
| `docs/` | `REMOTE_API.md`, traducciones en `docs/i18n/<lang>/`, **esta wiki en `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Ejecutar y probar

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: la interfaz
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: la CI usa unittest – escribe tests como unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

El worker imprime `STATUS starting|achievements|running|finished|stopped|error`; códigos de salida `0` terminado/detenido, `2` problema de biblioteca, `3` fallo al iniciar Steam.

## Reglas del proyecto

- Todo en **inglés**, más 40 traducciones: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Un número de versión común en `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Nunca partes de dos cifras (no 2.10.0); cosas pequeñas = paso de parche.
- Cada versión: entradas en `CHANGELOG.md`, `CHANGELOG-Python.md` (y `CHANGELOG-Mobile.md` si cambia la app móvil) más sus 40 traducciones.
- El repositorio usa **identificadores de objeto SHA-256**: `actions/checkout` no funciona, los workflows usan `git init --object-format=sha256`.
- Guarda los archivos de datos solo mediante **safe_store** (`src/steam_idle/safe_store.py`): archivo temporal único, comprobación, `.bak`, bloqueo y combinación cuando guardan varios programas (ventana, modo servidor). Datos de prueba comunes: `tests/fixtures/shared/`.

## Lanzamiento

Cada push a `main` crea una versión `v<VERSION>`: Setup/Portable de Windows, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), `.apk` de Android, `.ipa` de iOS sin firmar, ZIP del código y un paquete Docker en GHCR. Los archivos para Mac y iPhone llegan después de la publicación (`mac-files.yml`).

Una release solo se construye cuando el job `verify` (`python -m unittest`) pasó.

## SQLite (1.3.3)

El programa usa el SQLite fijado en `third_party/sqlite` (`VERSION.json` guarda la versión y el SHA3-256 de cada archivo de sqlite.org). La compilación de Windows de la app Python toma el `sqlite3.dll` oficial de esa versión. El trabajo de CI *SQLite is the newest release* se pone en rojo cuando sqlite.org tiene uno más nuevo: ejecuta `python packaging/sqlite_latest.py --update` y confirma `third_party/sqlite`.

## Caché de Free Packages por tipo (1.3.4)

La búsqueda en la Store se ejecuta una vez por tipo de contenido (`stream_all_kinds` / `FreeScanOptions.onlyKind`), primero los tipos visibles; el filtro se aplica al mostrar (`cached_kinds_view` / `filterAndSort`). `cache_store` hace un `wal_checkpoint` pasivo tras cada guardado y `TRUNCATE` al cerrar; `info()` cuenta la parte `items` como entradas y todas las filas como tamaño.

## Instalador de prueba por pull request (1.3.5)

`.github/workflows/preview-setup.yml` compila el instalador x64, luego el `…-Windows-Setup.exe` combinado con `installer_combo.iss` (sin los programas ARM64; el script solo los añade si existen), ejecuta la autoprueba de la ventana del instalador y lo sube como artefacto `preview-windows-setup` (7 días). Un push más reciente al mismo pull request cancela la compilación anterior.

## Añadir un idioma (3.6.0)

Todos los textos de la app de escritorio están en `languages/<code>.json`, un archivo por idioma, ordenados por tema. Un idioma nuevo no necesita código:

1. `python packaging/languages.py new <code> <nombre> <nombre en inglés>` crea el archivo con los textos en inglés. Su primera línea dice cómo se llama el idioma y cómo lo llaman los sistemas; no hay otra lista (3.6.5).
2. Traduce y deja como está todo lo que va entre `{llaves}`. `python packaging/languages.py open <code>` muestra lo que aún falta.
3. `python packaging/languages.py write` y luego `check`. Esto también añade el idioma a los Setups.
4. Las apps móviles, la extensión del navegador, los plugins, esta wiki, el README y los registros de cambios también forman parte. `python packaging/language_complete.py <code>` muestra lo que falta; un idioma solo se publica cuando no falta nada. Solo un dialecto (`dialect_of`) prescinde de la wiki, de los registros de cambios y de la pregunta en el Setup. Tampoco tiene un README propio: el de su idioma lo presenta en unas líneas, y la página de la wiki `<idioma>-Dialects` cuenta el resto.

## Mantener esta wiki al día

La wiki está en **`docs/wiki/`** del repositorio. El workflow `wiki.yml` la copia a la wiki de GitHub con cada push a `main` que cambie `docs/wiki/`. **No edites páginas en el sitio de la wiki** – se sobrescriben.

- Páginas en inglés: `docs/wiki/<Página>.md`
- Traducciones: `docs/wiki/<lang>-<Página>.md` (los nombres de página deben ser únicos)
- Cada cambio de función o ajuste → actualiza la página en inglés **y** las 40 traducciones en la misma pull request.
- `tests/test_wiki.py` comprueba que cada página existe en los 41 idiomas y que los enlaces de la wiki apuntan a páginas existentes.
