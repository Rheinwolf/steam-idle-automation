# Registro de alterações

> 🌍 [English](../../../CHANGELOG.md) · Português (BR)

Todas as alterações relevantes deste projeto são documentadas neste arquivo. O formato segue o [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e o projeto usa [Versionamento Semântico](https://semver.org/lang/pt-BR/).

## [0.2.0] – 2026-12-13

### Adicionado
- Processo em segundo plano `steam_idle.worker`: registra-se no Steam com o AppID de um jogo via `steam_api64.dll` (ctypes), roda por um tempo definido e encerra corretamente.
- Suporte a várias versões do SDK (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 e o acesso antigo; `RequestCurrentStats` opcional).
- Desbloqueio opcional de todas as conquistas (`--achievements`, desativado por padrão).
- Parada por arquivo de parada, monitoramento do processo pai ou Ctrl+C.
- `test_worker.bat`: teste com clique duplo usando o AppID 480 (Spacewar) por 2 minutos.
- Testes automatizados com bibliotecas Steam simuladas e um fluxo de testes.

## [0.1.1] – 2026-12-13

### Corrigido
- O fluxo de lançamento agora baixa o código com git diretamente, porque `actions/checkout` não suporta repositórios SHA-256.

## [0.1.0] – 2026-12-13

### Adicionado
- Estrutura do projeto: README, licença MIT, `.gitignore`, registro de alterações.
- Fluxo automático de lançamento e pacote (GitHub Actions).
- Guia de instalação e roteiro.
- Traduções do README e do registro de alterações para 16 idiomas (`docs/i18n/`).
