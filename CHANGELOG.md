# Changelog

All notable changes to this project are documented in this file. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/).

## [0.1.1] – 2026-12-13

### Fixed
- Release workflow now checks out the code with plain git, because `actions/checkout` does not support SHA-256 repositories.

## [0.1.0] – 2026-12-13

### Added
- Project skeleton: README, MIT license, `.gitignore`, changelog.
- Automatic release and package workflow (GitHub Actions).
- Installation guide and roadmap.
- Translations of README and changelog into 16 languages (`docs/i18n/`).
