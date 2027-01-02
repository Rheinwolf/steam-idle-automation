# Guia do desenvolvedor

## Estrutura do repositório

| Caminho | Conteúdo |
|---|---|
| `src/steam_idle/` | programa Python/Qt (`app.py` interface, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = um jogo, `library.py`, `freepackages.py`, ferramentas …) |
| `mobile/` | app de celular (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | testes Python (`unittest`), bibliotecas Steam falsas em C |
| `packaging/` | scripts PyInstaller/Inno Setup, auxiliares de build |
| `docs/` | `REMOTE_API.md`, traduções em `docs/i18n/<lang>/`, **esta wiki em `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Rodar e testar

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: a interface
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: a CI usa unittest – escreva testes como unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

O worker imprime `STATUS starting|achievements|running|finished|stopped|error`; códigos de saída `0` concluído/parado, `2` problema de biblioteca, `3` falha ao iniciar a Steam.

## Regras do projeto

- Tudo em **inglês**, mais 40 traduções: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Um número de versão em comum em `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Nunca partes com dois dígitos (nada de 2.10.0); coisas pequenas = passo de patch.
- Cada versão: entradas em `CHANGELOG.md`, `CHANGELOG-Python.md` (e `CHANGELOG-Mobile.md` se o app de celular mudar) mais suas 40 traduções.
- O repositório usa **IDs de objeto SHA-256**: `actions/checkout` não funciona, os workflows usam `git init --object-format=sha256`.
- Grave arquivos de dados só pelo **safe_store** (`src/steam_idle/safe_store.py`): arquivo temporário único, verificação, `.bak`, trava e mesclagem quando vários programas salvam (janela, modo servidor). Dados de teste comuns: `tests/fixtures/shared/`.

## Lançamento

Cada push em `main` gera uma versão `v<VERSION>`: Setup/Portable do Windows, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), `.apk` Android, `.ipa` iOS sem assinatura, ZIP do código e um pacote Docker no GHCR. Os arquivos para Mac e iPhone vêm depois do lançamento (`mac-files.yml`).

Uma release só é gerada depois que o job `verify` (`python -m unittest`) passou.

## SQLite (1.3.3)

O programa usa o SQLite fixado em `third_party/sqlite` (`VERSION.json` guarda a versão e o SHA3-256 de cada arquivo do sqlite.org). A compilação do app Python para Windows usa o `sqlite3.dll` oficial dessa versão. O job de CI *SQLite is the newest release* fica vermelho quando o sqlite.org tem um mais novo: rode `python packaging/sqlite_latest.py --update` e faça commit de `third_party/sqlite`.

## Cache de Free Packages por tipo (1.3.4)

A busca na Loja roda uma vez por tipo de conteúdo (`stream_all_kinds` / `FreeScanOptions.onlyKind`), primeiro os tipos exibidos; o filtro é aplicado ao exibir (`cached_kinds_view` / `filterAndSort`). `cache_store` faz um `wal_checkpoint` passivo após cada gravação e `TRUNCATE` ao fechar; `info()` conta a parte `items` como entradas e todas as linhas como tamanho.

## Instalador de prévia por pull request (1.3.5)

`.github/workflows/preview-setup.yml` gera o instalador x64, depois o `…-Windows-Setup.exe` combinado com `installer_combo.iss` (sem os programas ARM64; o script só os inclui quando existem), roda o autoteste da janela do instalador e o envia como artefato `preview-windows-setup` (guardado 7 dias). Um push mais novo no mesmo pull request cancela a geração anterior.

## Adicionar um idioma (3.6.0)

Todos os textos do app de desktop ficam em `languages/<code>.json`, um arquivo por idioma, ordenados por tema. Um novo idioma não precisa de código:

1. `python packaging/languages.py new <code> <nome> <nome em inglês>` cria o arquivo com os textos em inglês. A primeira linha diz como o idioma se chama e como os sistemas o chamam; não existe outra lista (3.6.5).
2. Traduza e deixe como está tudo entre `{chaves}`. `python packaging/languages.py open <code>` mostra o que ainda falta.
3. `python packaging/languages.py write` e depois `check`. Isso também inclui o idioma nos Setups.
4. Os apps de celular, a extensão do navegador, os plugins, este wiki, o README e os registros de alterações também fazem parte. `python packaging/language_complete.py <code>` mostra o que falta; um idioma só sai quando não falta nada. Só um dialeto (`dialect_of`) dispensa wiki, registros de alterações e a pergunta no Setup. Ele também não tem um README próprio: o do seu idioma o apresenta em poucas linhas, e a página do wiki `<idioma>-Dialects` conta o resto.

## Manter esta wiki atualizada

A wiki fica em **`docs/wiki/`** no repositório. O workflow `wiki.yml` a copia para a wiki do GitHub a cada push em `main` que mude `docs/wiki/`. **Não edite páginas no site da wiki** – elas são sobrescritas.

- Páginas em inglês: `docs/wiki/<Página>.md`
- Traduções: `docs/wiki/<lang>-<Página>.md` (nomes de página precisam ser únicos)
- Toda mudança em função ou configuração → atualize a página em inglês **e** as 40 traduções na mesma pull request.
- `tests/test_wiki.py` verifica que cada página existe nos 41 idiomas e que os links da wiki apontam para páginas existentes.
