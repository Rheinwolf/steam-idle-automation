# Cómo contribuir

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · **Español** · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ Esta es una traducción. La versión en inglés es la que prevalece.

¡Gracias por querer ayudar! Cada informe de error, idea y traducción es bienvenido.

## Informar de un error o pedir una función
1. Rellena el formulario: [Informar de un error](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) o [Proponer una idea](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). ¿No tienes cuenta de GitHub? Escribe a [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Indica el programa (Python o app móvil), la versión y tu sistema.
3. Adjunta si puedes `steam_idle.log` de `Documentos/Steam Idle Automation` – **quita antes claves API, cookies y contraseñas.**

Los problemas de seguridad nunca van en un mensaje normal ni en una publicación pública: ver [SECURITY.md](SECURITY.md).

## Hacer un cambio
En este repositorio solo el responsable puede abrir pull requests, porque cada número de pull request es un número de versión. Aun así, puedes cambiar el código en tu propia copia y enseñarlo:
1. Haz un fork del repositorio y crea una rama desde `main`.
2. Ejecuta las pruebas:
   - Python: `python -m unittest discover -s tests` (pruebas nuevas como `unittest.TestCase`).
   - App móvil: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Publica el enlace a tu rama: [Iniciar un debate](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Reglas del proyecto
- **Idioma:** código, comentarios y documentación en inglés. Los textos y la documentación existen también en 40 traducciones (`docs/i18n/<idioma>/`); actualízalas o indica en tu publicación que faltan.
- **Números de versión:** cada cambio en `main` es una versión y su número es la cuenta: la 306 es 3.0.6, la 1648 es 16.4.8. La pull request lleva el mismo número, así que el responsable la abre solo cuando es la siguiente.
- **Solo tu propia cuenta:** nada de funciones para cuentas ajenas, trampas en multijugador ni para saltarse antitrampas.
- **Los logros siguen desactivados por defecto.**
- **Ningún secreto en el repositorio:** nunca subas claves, cookies, contraseñas ni archivos de firma.

## Código de conducta
Al participar aceptas el [Código de conducta](CODE_OF_CONDUCT.md).
