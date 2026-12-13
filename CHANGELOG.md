# Changelog

All notable changes to this project are documented in this file. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/).

## [0.2.0] – 2026-12-13

### Added
- Background worker `steam_idle.worker`: registers with Steam under a game's AppID via `steam_api64.dll` (ctypes), runs for a set time and shuts down cleanly.
- Support for different SDK versions (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 and the legacy accessor; optional `RequestCurrentStats`).
- Optional unlocking of all achievements (`--achievements`, off by default).
- Stop via stop file, parent process watchdog or Ctrl+C.
- `test_worker.bat`: double-click test with AppID 480 (Spacewar) for 2 minutes.
- Automated tests with fake Steam libraries and a test workflow.

## [0.1.1] – 2026-12-13

### Fixed
- Release workflow now checks out the code with plain git, because `actions/checkout` does not support SHA-256 repositories.

## [0.1.0] – 2026-12-13

### Added
- Project skeleton: README, MIT license, `.gitignore`, changelog.
- Automatic release and package workflow (GitHub Actions).
- Installation guide and roadmap.
- Translations of README and changelog into 16 languages (`docs/i18n/`).
