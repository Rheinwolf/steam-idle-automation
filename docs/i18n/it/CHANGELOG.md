# Registro delle modifiche

> 🌍 [English](../../../CHANGELOG.md) · Italiano

Tutte le modifiche rilevanti a questo progetto sono documentate in questo file. Il formato segue [Keep a Changelog](https://keepachangelog.com/it-IT/1.1.0/) e il progetto usa il [Versionamento Semantico](https://semver.org/lang/it/).

## [0.2.0] – 2026-12-13

### Aggiunto
- Processo in background `steam_idle.worker`: si registra su Steam con l'AppID di un gioco tramite `steam_api64.dll` (ctypes), resta attivo per un tempo stabilito e si chiude in modo pulito.
- Supporto per diverse versioni dell'SDK (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 e il vecchio accesso; `RequestCurrentStats` facoltativo).
- Sblocco facoltativo di tutti gli obiettivi (`--achievements`, disattivato per impostazione predefinita).
- Arresto tramite file di stop, controllo del processo padre o Ctrl+C.
- `test_worker.bat`: test con doppio clic con l'AppID 480 (Spacewar) per 2 minuti.
- Test automatici con librerie Steam simulate e un workflow di test.

## [0.1.1] – 2026-12-13

### Corretto
- Il workflow di rilascio ora scarica il codice con git direttamente, perché `actions/checkout` non supporta i repository SHA-256.

## [0.1.0] – 2026-12-13

### Aggiunto
- Struttura del progetto: README, licenza MIT, `.gitignore`, registro delle modifiche.
- Workflow automatico di rilascio e pacchetto (GitHub Actions).
- Guida all'installazione e tabella di marcia.
- Traduzioni di README e registro delle modifiche in 16 lingue (`docs/i18n/`).
