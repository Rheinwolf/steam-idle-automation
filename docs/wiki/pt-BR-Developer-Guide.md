# Guia do desenvolvedor

## Estrutura do repositório

| Caminho | Conteúdo |
|---|---|
| `src/steam_idle/` | programa Python/Tkinter (`app.py` interface, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = um jogo, `library.py`, `freepackages.py`, ferramentas …) |
| `flutter_preview/` | programa Flutter/Dart (`lib/main.dart`, `lib/core/*`, worker Dart `bin/steam_worker.dart`) |
| `mobile/` | app de celular (Flutter, Android + iOS) |
| `tests/` | testes Python (`unittest`), bibliotecas Steam falsas em C |
| `packaging/` | scripts PyInstaller/Inno Setup, auxiliares de build |
| `docs/` | `REMOTE_API.md`, traduções em `docs/i18n/<lang>/`, **esta wiki em `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `wiki.yml` |

## Rodar e testar

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: a interface
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: a CI usa unittest – escreva testes como unittest.TestCase
cd flutter_preview && flutter test
```

O worker imprime `STATUS starting|achievements|running|finished|stopped|error`; códigos de saída `0` concluído/parado, `2` problema de biblioteca, `3` falha ao iniciar a Steam.

## Regras do projeto

- Tudo em **inglês**, mais 16 traduções: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi`.
- **Os dois programas** recebem cada função (paridade).
- Um número de versão em comum em `VERSION`, `src/steam_idle/__init__.py`, `flutter_preview/pubspec.yaml`, `mobile/pubspec.yaml`, `kAppVersion` em `flutter_preview/lib/main.dart` e `mobile/lib/version.dart`. Nunca partes com dois dígitos (nada de 2.10.0); coisas pequenas = passo de patch.
- Cada versão: entradas em `CHANGELOG-Python.md`, `CHANGELOG-Flutter.md` (e `CHANGELOG-Mobile.md` se o app de celular mudar) mais suas 16 traduções.
- O repositório usa **IDs de objeto SHA-256**: `actions/checkout` não funciona, os workflows usam `git init --object-format=sha256`.
- Grave arquivos de dados só pelo **safe_store** (`src/steam_idle/safe_store.py` / `flutter_preview/lib/core/safe_store.dart`): arquivo temporário único, verificação, `.bak`, trava e mesclagem quando os dois programas salvam. Dados de teste comuns aos dois apps: `tests/fixtures/shared/`.

## Lançamento

Cada push em `main` gera uma versão `v<VERSION>`: Setup/Portable do Windows para os dois programas + Combo Setup, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), `.apk` Android, `.ipa` iOS sem assinatura, ZIP do código e um pacote Docker no GHCR. Os arquivos para Mac e iPhone vêm depois do lançamento (`mac-files.yml`).

Uma release só é gerada depois que o job `verify` (todos os testes Python e Flutter mais `flutter analyze`) passou.

## SQLite (3.7.6)

Os dois programas usam o SQLite fixado em `third_party/sqlite` (`VERSION.json` guarda a versão e o SHA3-256 de cada arquivo do sqlite.org). O app Flutter compila `sqlite3.c` pela seção `hooks` de `flutter_preview/pubspec.yaml`; a compilação do app Python para Windows usa o `sqlite3.dll` oficial dessa versão. O job de CI *SQLite is the newest release* fica vermelho quando o sqlite.org tem um mais novo: rode `python packaging/sqlite_latest.py --update` e faça commit de `third_party/sqlite`. `sqlite3.c` e `sqlite3.h` não ficam no git (os scanners de código relatariam o código do SQLite como nosso): `python packaging/sqlite_latest.py --fetch` os baixa, conferidos com o SHA3-256 fixado, antes de cada build do Flutter – execute-o uma vez localmente também.

## Cache de Free Packages por tipo (3.7.7)

A busca na Loja roda uma vez por tipo de conteúdo (`stream_all_kinds` / `FreeScanOptions.onlyKind`), primeiro os tipos exibidos; o filtro é aplicado ao exibir (`cached_kinds_view` / `filterAndSort`). `cache_store` faz um `wal_checkpoint` passivo após cada gravação e `TRUNCATE` ao fechar; `info()` conta a parte `items` como entradas e todas as linhas como tamanho.

## Instalador de prévia por pull request (3.7.8)

`.github/workflows/preview-setup.yml` gera em paralelo os instaladores x64 de Python e Flutter, depois o `…-Windows-Setup.exe` combinado com `installer_combo.iss` (sem os programas ARM64; o script só os inclui quando existem), roda o autoteste da janela do instalador e o envia como artefato `preview-windows-setup` (guardado 7 dias). Um push mais novo no mesmo pull request cancela a geração anterior.

## Manter esta wiki atualizada

A wiki fica em **`docs/wiki/`** no repositório. O workflow `wiki.yml` a copia para a wiki do GitHub a cada push em `main` que mude `docs/wiki/`. **Não edite páginas no site da wiki** – elas são sobrescritas.

- Páginas em inglês: `docs/wiki/<Página>.md`
- Traduções: `docs/wiki/<lang>-<Página>.md` (nomes de página precisam ser únicos)
- Toda mudança em função ou configuração → atualize a página em inglês **e** as 16 traduções na mesma pull request.
- `tests/test_wiki.py` verifica que cada página existe nos 17 idiomas e que os links da wiki apontam para páginas existentes.
