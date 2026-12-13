# Registro de cambios

> 🌍 [English](../../../CHANGELOG.md) · Español

Todos los cambios relevantes de este proyecto se documentan en este archivo. El formato sigue [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y el proyecto usa [Versionado Semántico](https://semver.org/lang/es/).

## [0.2.0] – 2026-12-13

### Añadido
- Proceso en segundo plano `steam_idle.worker`: se registra en Steam con el AppID de un juego mediante `steam_api64.dll` (ctypes), se ejecuta durante un tiempo definido y se cierra limpiamente.
- Compatibilidad con varias versiones del SDK (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 y el acceso antiguo; `RequestCurrentStats` opcional).
- Desbloqueo opcional de todos los logros (`--achievements`, desactivado por defecto).
- Detención mediante archivo de parada, vigilancia del proceso padre o Ctrl+C.
- `test_worker.bat`: prueba con doble clic con el AppID 480 (Spacewar) durante 2 minutos.
- Pruebas automáticas con bibliotecas de Steam simuladas y un flujo de pruebas.

## [0.1.1] – 2026-12-13

### Corregido
- El flujo de publicación ahora descarga el código con git directamente, porque `actions/checkout` no admite repositorios SHA-256.

## [0.1.0] – 2026-12-13

### Añadido
- Estructura del proyecto: README, licencia MIT, `.gitignore`, registro de cambios.
- Flujo automático de publicación y paquete (GitHub Actions).
- Guía de instalación y hoja de ruta.
- Traducciones del README y del registro de cambios a 16 idiomas (`docs/i18n/`).
