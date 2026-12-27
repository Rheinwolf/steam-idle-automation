# Cómo contribuir

> 🌍 [English](../../../CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · **Español** · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md)

> ℹ️ Esta es una traducción. La versión en inglés es la que prevalece.

¡Gracias por querer ayudar! Cada informe de error, idea, traducción y pull request es bienvenido.

## Informar de un error o pedir una función
1. Escribe a [support@rheinwolf.net](mailto:support@rheinwolf.net) qué ha pasado o qué te gustaría.
2. Indica el programa (Python o app móvil), la versión y tu sistema.
3. Adjunta si puedes `steam_idle.log` de `Documentos/Steam Idle Automation` – **quita antes claves API, cookies y contraseñas.**

Los problemas de seguridad nunca van en un mensaje normal ni en una pull request pública: ver [SECURITY.md](SECURITY.md).

## Hacer un cambio
1. Haz un fork del repositorio y crea una rama desde `main`.
2. Ejecuta las pruebas:
   - Python: `python -m unittest discover -s tests` (pruebas nuevas como `unittest.TestCase`).
   - App móvil: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Añade una entrada en `CHANGELOG.md` / `CHANGELOG-Python.md` / `CHANGELOG-Mobile.md`.
4. Abre un pull request y rellena la plantilla.

## Reglas del proyecto
- **Idioma:** código, comentarios y documentación en inglés. Los textos y la documentación existen también en 16 traducciones (`docs/i18n/<idioma>/`); actualízalas o indica en el pull request que faltan.
- **Números de versión:** cada cambio en `main` es una versión y su número es la cuenta: la 306 es 3.0.6, la 1648 es 16.4.8. La pull request lleva el mismo número, así que ábrela solo cuando sea la siguiente.
- **Solo tu propia cuenta:** nada de funciones para cuentas ajenas, trampas en multijugador ni para saltarse antitrampas.
- **Los logros siguen desactivados por defecto.**
- **Ningún secreto en el repositorio:** nunca subas claves, cookies, contraseñas ni archivos de firma.

## Código de conducta
Al participar aceptas el [Código de conducta](CODE_OF_CONDUCT.md).
