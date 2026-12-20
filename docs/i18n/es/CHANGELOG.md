# Registro de cambios

> 🌍 [English](../../../CHANGELOG.md) · Español

Los cambios que afectan a ambos programas se listan aquí **una sola vez**, primero los más recientes. Los dos registros de los programas solo listan lo que cambió en ese programa.

Steam Idle Automation consta de dos programas independientes, cada uno con su propio registro de cambios:

- 🐍 [Steam Idle Automation (Python/Tkinter)](CHANGELOG-Python.md)
- 🎯 [Steam Idle Automation (Flutter/Dart)](CHANGELOG-Flutter.md)

## [3.6.4] – 2026-12-20

### Cambiado – Un único registro de cambios común
- Los cambios que afectan a ambos programas se escriben ahora **una sola vez** en `CHANGELOG.md` y al principio de las notas de la versión (*Novedades en ambos programas*). Los registros de Python y Flutter solo listan sus propios cambios y, si no hay, *Sin cambios propios*.

## [3.6.3] – 2026-12-20

### Añadido – El catálogo indexa todo Steam, con una ventana de estadísticas
- **Cada aplicación, cada tipo:** el catálogo de Steam ahora incluye juegos, demos, DLC, mods, software, bandas sonoras, vídeos y hardware y guarda los datos de la tienda de cada uno – tipo, gratis o no, precio, descuento, paquete, juego base, demo, logros y cromos (`IStoreBrowseService/GetItems`, sin clave, 200 aplicaciones por petición). Los datos de más de un día se vuelven a pedir; las demos encontradas en la página de un juego se añaden al catálogo.
- **Logros:** el número de logros y la comprobación del perfil de Steam solo se piden para aplicaciones que de verdad tienen logros, así la pasada completa es mucho más corta.
- **Free Packages** lee primero el juego base y la comprobación de pago/gratis del catálogo y añade a su lista los candidatos gratis del catálogo que aún no tienes (0 € con paquete, free to play).
- **Estadísticas del catálogo …:** una ventana nueva muestra cuántas aplicaciones de cada tipo tiene Steam, cuántas son gratis ahora, free to play, regaladas (100 % de descuento) o rebajadas, cuántas tienen logros y cromos, cuántas tienes tú y hasta dónde llegó la comprobación del perfil.
- **Potencial de logros:** la pestaña Logros muestra también cuántos logros tendrías con todos los free packages canjeados y cada logro desbloqueado (*Potencial …*: tus logros, los free packages que aún no tienes, sus logros, el total, lo que queda pendiente y los free packages con más logros). Las aplicaciones que ya tienes cuentan una sola vez.
- **Pruebas:** +6 Python (`tests/test_catalog.py`, `tests/test_ach_potential.py`), +2 Flutter (`test/catalog_test.dart`, `test/ach_potential_test.dart`)
