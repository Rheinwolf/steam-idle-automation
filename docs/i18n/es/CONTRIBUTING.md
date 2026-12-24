# Cómo contribuir

> 🌍 [English](../../../CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · **Español** · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md)

> ℹ️ Esta es una traducción. La versión en inglés es la que prevalece.

¡Gracias por querer ayudar! Cada informe de error, idea, traducción y pull request es bienvenido.

## Informar de un error o pedir una función
1. Busca primero en los [issues existentes](https://github.com/Rheinwolf/steam-idle-automation/issues).
2. Abre un issue nuevo con el formulario **Bug report** o **Feature request**.
3. Indica el programa (Python/Tkinter, Flutter/Dart o app móvil), la versión y tu sistema.
4. Adjunta si puedes `steam_idle.log` de `Documentos/Steam Idle Automation` – **quita antes claves API, cookies y contraseñas.**

Los problemas de seguridad nunca van en un issue público: ver [SECURITY.md](SECURITY.md).

## Hacer un cambio
1. Haz un fork del repositorio y crea una rama desde `main`.
2. Mantén iguales los dos programas de escritorio: una función en `src/steam_idle/` suele necesitar la misma en `flutter_preview/lib/`.
3. Ejecuta las pruebas:
   - Python: `python -m unittest discover -s tests` (pruebas nuevas como `unittest.TestCase`).
   - Flutter: `cd flutter_preview && flutter test`.
   - App móvil: `cd mobile && flutter test`.
4. Añade una entrada en `CHANGELOG-Python.md` / `CHANGELOG-Flutter.md` / `CHANGELOG-Mobile.md`.
5. Abre un pull request y rellena la plantilla.

## Reglas del proyecto
- **Idioma:** código, comentarios y documentación en inglés. Los textos y la documentación existen también en 16 traducciones (`docs/i18n/<idioma>/`); actualízalas o indica en el pull request que faltan.
- **Números de versión:** un único número para todos los programas, sin partes de dos cifras (después de 3.2.9 viene 3.3.0). Las correcciones pequeñas solo suben la última parte.
- **Solo tu propia cuenta:** nada de funciones para cuentas ajenas, trampas en multijugador ni para saltarse antitrampas.
- **Los logros siguen desactivados por defecto.**
- **Ningún secreto en el repositorio:** nunca subas claves, cookies, contraseñas ni archivos de firma.

## Código de conducta
Al participar aceptas el [Código de conducta](CODE_OF_CONDUCT.md).
