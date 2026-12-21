# Guía para desarrolladores

## Estructura del repositorio

| Ruta | Contenido |
|---|---|
| `src/steam_idle/` | programa Python/Tkinter (`app.py` interfaz, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = un juego, `library.py`, `freepackages.py`, herramientas …) |
| `flutter_preview/` | programa Flutter/Dart (`lib/main.dart`, `lib/core/*`, worker Dart `bin/steam_worker.dart`) |
| `mobile/` | app móvil (Flutter, Android + iOS) |
| `tests/` | tests de Python (`unittest`), bibliotecas Steam falsas en C |
| `packaging/` | scripts de PyInstaller/Inno Setup, ayudas de compilación |
| `docs/` | `REMOTE_API.md`, traducciones en `docs/i18n/<lang>/`, **esta wiki en `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `wiki.yml` |

## Ejecutar y probar

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: la interfaz
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: la CI usa unittest – escribe tests como unittest.TestCase
cd flutter_preview && flutter test
```

El worker imprime `STATUS starting|achievements|running|finished|stopped|error`; códigos de salida `0` terminado/detenido, `2` problema de biblioteca, `3` fallo al iniciar Steam.

## Reglas del proyecto

- Todo en **inglés**, más 16 traducciones: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi`.
- **Ambos programas** reciben cada función (paridad).
- Un número de versión común en `VERSION`, `src/steam_idle/__init__.py`, `flutter_preview/pubspec.yaml`, `mobile/pubspec.yaml`, `kAppVersion` en `flutter_preview/lib/main.dart` y `mobile/lib/version.dart`. Nunca partes de dos cifras (no 2.10.0); cosas pequeñas = paso de parche.
- Cada versión: entradas en `CHANGELOG-Python.md`, `CHANGELOG-Flutter.md` (y `CHANGELOG-Mobile.md` si cambia la app móvil) más sus 16 traducciones.
- El repositorio usa **identificadores de objeto SHA-256**: `actions/checkout` no funciona, los workflows usan `git init --object-format=sha256`.
- Guarda los archivos de datos solo mediante **safe_store** (`src/steam_idle/safe_store.py` / `flutter_preview/lib/core/safe_store.dart`): archivo temporal único, comprobación, `.bak`, bloqueo y combinación cuando guardan ambos programas. Datos de prueba comunes para ambas apps: `tests/fixtures/shared/`.

## Publicación

Cada push a `main` crea una versión `v<VERSION>`: Setup/Portable de Windows para ambos programas + Combo Setup, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), `.apk` de Android, `.ipa` de iOS sin firmar, ZIP del código y un paquete Docker en GHCR. Los archivos para Mac y iPhone llegan después de la publicación (`mac-files.yml`).

Una release solo se construye cuando el job `verify` (todas las pruebas de Python y Flutter más `flutter analyze`) ha pasado.

## SQLite (3.7.6)

Ambos programas usan el SQLite fijado en `third_party/sqlite` (`VERSION.json` guarda la versión y el SHA3-256 de cada archivo de sqlite.org). La app Flutter compila `sqlite3.c` mediante la sección `hooks` de `flutter_preview/pubspec.yaml`; la compilación de Windows de la app Python toma el `sqlite3.dll` oficial de esa versión. El trabajo de CI *SQLite is the newest release* se pone en rojo cuando sqlite.org tiene uno más nuevo: ejecuta `python packaging/sqlite_latest.py --update` y confirma `third_party/sqlite`. `sqlite3.c` y `sqlite3.h` no se guardan en git (los escáneres de código informarían el código de SQLite como nuestro): `python packaging/sqlite_latest.py --fetch` los descarga, comprobados con el SHA3-256 fijado, antes de cada compilación de Flutter; ejecútalo también una vez en local.

## Caché de Free Packages por tipo (3.7.7)

La búsqueda en la Store se ejecuta una vez por tipo de contenido (`stream_all_kinds` / `FreeScanOptions.onlyKind`), primero los tipos visibles; el filtro se aplica al mostrar (`cached_kinds_view` / `filterAndSort`). `cache_store` hace un `wal_checkpoint` pasivo tras cada guardado y `TRUNCATE` al cerrar; `info()` cuenta la parte `items` como entradas y todas las filas como tamaño.

## Instalador de prueba por pull request (3.7.8)

`.github/workflows/preview-setup.yml` compila en paralelo los instaladores x64 de Python y Flutter, luego el `…-Windows-Setup.exe` combinado con `installer_combo.iss` (sin los programas ARM64; el script solo los añade si existen), ejecuta la autoprueba de la ventana del instalador y lo sube como artefacto `preview-windows-setup` (7 días). Un push más reciente al mismo pull request cancela la compilación anterior.

## Mantener esta wiki al día

La wiki está en **`docs/wiki/`** del repositorio. El workflow `wiki.yml` la copia a la wiki de GitHub con cada push a `main` que cambie `docs/wiki/`. **No edites páginas en el sitio de la wiki** – se sobrescriben.

- Páginas en inglés: `docs/wiki/<Página>.md`
- Traducciones: `docs/wiki/<lang>-<Página>.md` (los nombres de página deben ser únicos)
- Cada cambio de función o ajuste → actualiza la página en inglés **y** las 16 traducciones en la misma pull request.
- `tests/test_wiki.py` comprueba que cada página existe en los 17 idiomas y que los enlaces de la wiki apuntan a páginas existentes.
