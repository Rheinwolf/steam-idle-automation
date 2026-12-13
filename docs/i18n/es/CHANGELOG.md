# Registro de cambios

> 🌍 [English](../../../CHANGELOG.md) · Español

Todos los cambios relevantes de este proyecto se documentan en este archivo. El formato sigue [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y el proyecto usa [Versionado Semántico](https://semver.org/lang/es/).

## [0.1.1] – 2026-12-13

### Corregido
- El flujo de publicación ahora descarga el código con git directamente, porque `actions/checkout` no admite repositorios SHA-256.

## [0.1.0] – 2026-12-13

### Añadido
- Estructura del proyecto: README, licencia MIT, `.gitignore`, registro de cambios.
- Flujo automático de publicación y paquete (GitHub Actions).
- Guía de instalación y hoja de ruta.
- Traducciones del README y del registro de cambios a 16 idiomas (`docs/i18n/`).
