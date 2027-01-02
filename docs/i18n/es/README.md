<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 juegos a la vez. Cero esfuerzo." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · **Español** · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Acumula tiempo de juego sin jugar

Este programa acumula tiempo de juego para tus juegos de Steam, **hasta 32 a la vez y sin iniciar ni uno solo**. Haces clic en Iniciar, vas a por un café y tu biblioteca avanza sola.

A eso se suman logros, juegos gratis, cromos, estadísticas y una app para el móvil. Todo en una ventana de verdad: sin terminal, sin archivos de configuración y sin carrera de informática.

**[⬇️ Descargar](#descargar)** · **[🚀 Primeros pasos](https://github.com/Rheinwolf/steam-idle-automation/wiki/es-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/es-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Léelo una vez antes de empezar**
>
> **Quién lo ha hecho.** Todo el código lo escribe una IA (Claude), ni una sola línea es mía. Las ideas, las funciones, el diseño y las pruebas son cosa mía. No sé programar, y aun así disfruto muchísimo. Lo digo abiertamente para que decidas por tu cuenta si confías en el programa. Todo el código fuente está aquí y cualquiera puede revisarlo.
>
> **Por qué existe.** Muchas herramientas parecidas son sobre todo texto, terminal y archivos de configuración. Yo quería una interfaz que cualquiera entienda enseguida, con mando a distancia en el móvil y todo lo que hace falta.
>
> **Qué opina Steam.** Nada bueno. La sección 4 del [Acuerdo de Suscriptor a Steam](https://store.steampowered.com/subscriber_agreement/) prohíbe los programas automatizados y pone el tiempo de juego simulado como ejemplo. Por eso Valve puede restringir o cerrar una cuenta, incluso sin aviso. Algunos juegos tienen además sus propias reglas. Usa el programa solo con **tu propia** cuenta y **nunca con juegos que tengan protección antitrampas**: ahí puede acabar en un baneo. Desbloquear logros viene desactivado de serie.
>
> **Responsabilidad y licencia.** Usas el programa bajo tu propia responsabilidad, sin garantía alguna. El código fuente está bajo la [licencia MIT](../../../LICENSE): puedes usarlo, modificarlo y compartirlo siempre que lo acompañe el texto de la licencia. El programa de PC ya empaquetado está bajo la GPLv3 por la biblioteca de ventanas que contiene. Este proyecto no está afiliado a Valve Corporation. Steam y el logotipo de Steam son marcas de Valve Corporation.
>
> **Toda ayuda es bienvenida.** Como no sé programar, cada aviso cuenta el doble: un error, una idea o una frase torcida, porque la IA también escribe las traducciones. Todas las vías están en [Comunidad](#comunidad).

<!-- badges:start -->
[![Build](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/release.yml?branch=main&label=Build&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/release.yml?query=branch%3Amain)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/tests.yml?branch=main&label=Tests&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/tests.yml?query=branch%3Amain)
[![Updated](https://img.shields.io/github/last-commit/Rheinwolf/steam-idle-automation/main?label=Updated&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/commits/main)
[![Downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![License](https://img.shields.io/github/license/Rheinwolf/steam-idle-automation?label=License&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/blob/main/LICENSE)

[![Languages](https://img.shields.io/badge/Languages-41-blue?logo=googletranslate&logoColor=white)](https://github.com/Rheinwolf/steam-idle-automation/tree/main/docs/i18n)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20Android%20%7C%20iOS-8a2be2)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Wiki](https://img.shields.io/badge/Read-wiki-ff69b4?logo=github)](https://github.com/Rheinwolf/steam-idle-automation/wiki)

[![Stable](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?label=Stable&logo=github&color=blue)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: released](https://img.shields.io/github/release-date/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/latest/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)

[![Newest build](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?include_prereleases&sort=semver&label=Newest%20build&logo=github&color=orange)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: released](https://img.shields.io/github/release-date-pre/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: downloads](https://img.shields.io/github/downloads-pre/Rheinwolf/steam-idle-automation/latest/total?sort=semver&label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
<!-- badges:end -->

## Descargar

| Tu dispositivo | Este archivo de la [página de versiones](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Después inicia Steam, abre el programa y haz clic en **Prueba (2 min)**. Si Steam muestra un juego en marcha, todo funciona, y **▶ Iniciar** se encarga del resto. El programa nunca te pide la contraseña de Steam.

📖 [Instalación](https://github.com/Rheinwolf/steam-idle-automation/wiki/es-Installation)

# Qué sabe hacer

<sub>Los juegos, nombres y números de todas las imágenes son inventados.</sub>

## ⏱ Tiempo de juego

Tú marcas el objetivo y el programa recorre la lista: horas fijas, el tiempo habitual para terminar un juego o hasta que haya compensado su precio. Si inicias un juego tú, le deja sitio.

<img src="../../../docs/screenshots/es/playtime.webp" alt="Tiempo de juego" width="100%">

📖 [Tiempo de juego](https://github.com/Rheinwolf/steam-idle-automation/wiki/es-Playtime)

## 🏆 Logros

Mira qué le falta a cada juego y desbloquéalo si quieres. Tú decides el ritmo y el orden, si te apetece con la misma calma que un jugador real en vez de todo en un segundo.

<img src="../../../docs/screenshots/es/achievements.webp" alt="Logros" width="100%">

📖 [Logros](https://github.com/Rheinwolf/steam-idle-automation/wiki/es-Achievements)

## 🎁 Juegos gratis y cromos

Encuentra paquetes gratuitos de Steam y los consigue en segundo plano, dentro del límite de Steam. Te avisa de los juegos gratis de Epic, GOG y Prime y, si quieres, recoge también los cromos.

<img src="../../../docs/screenshots/es/free-packages.webp" alt="Juegos gratis y cromos" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/es-Free-Packages)

## 📚 Pila de la vergüenza

Todo lo que compraste y nunca tocaste, con el tiempo que necesitarías para terminarlo. Solo cuentan las horas reales, el idling se resta. Hacerse trampas a uno mismo sería una tontería.

<img src="../../../docs/screenshots/es/library.webp" alt="Pila de la vergüenza" width="100%">

## 🎲 Noche de juegos

Marca quién juega hoy y verás qué juegos tenéis todos, a quién le falta qué y cuánto cuesta. Si no os ponéis de acuerdo, el programa lo echa a suertes.

<img src="../../../docs/screenshots/es/friends.webp" alt="Noche de juegos" width="100%">

## 📊 Estadísticas

Tu tiempo de juego total, tu puesto y el día en que alcanzas la próxima meta. Desde aquí abres también el resumen del año, el diario de juego, los DLC que te faltan y más de una docena de herramientas.

<img src="../../../docs/screenshots/es/statistics.webp" alt="Estadísticas" width="100%">

📖 [Herramientas extra](https://github.com/Rheinwolf/steam-idle-automation/wiki/es-Extra-Tools)

## 📱 App para Android

Ver y controlar todo desde el sofá, en casa y fuera, cifrado y sin cuenta. Con widget, avisos y resumen del año; sabe actualizarse sola.

<img src="../../../docs/screenshots/es/android.webp" alt="App para Android" width="100%">

📖 [Mando desde el móvil](https://github.com/Rheinwolf/steam-idle-automation/wiki/es-Phone-Remote)

## 🍏 iPhone, iPad y Mac

**iPhone y iPad:** una app propia con el aspecto de cristal de Apple y todo lo que muestra la de Android, además de Siri y Actividades en directo. No está en la App Store. Se instala con [Sideloadly](https://sideloadly.io/) y tu ID de Apple gratuito; Apple la deja funcionar entonces 7 días cada vez y Sideloadly la renueva desde el PC. Los widgets y los avisos push de verdad suelen quedar desactivados con un ID de Apple gratuito.

<img src="../../../docs/screenshots/es/iphone.webp" alt="iPhone, iPad y Mac" width="100%">

**Mac:** el mismo programa que en Windows, para Mac con Apple Silicon. La primera vez, haz clic derecho y elige **Abrir**, porque Apple no conoce la app. En Mac, Steam no revela a qué juego estás jugando tú, así que faltan las funciones que dependen de ello.

## 🧭 Extensión del navegador

Muestra en las propias páginas de Steam cómo va un juego, cuánto vale y si está en marcha. Desde ahí también se inicia y se detiene.

<img src="../../../docs/screenshots/es/browser.webp" alt="Extensión del navegador" width="100%">

## 🤖 Asistentes de IA

Pregunta a Claude, ChatGPT u otros: «¿Cómo va mi biblioteca?» Solo pueden leer cuando tú lo activas, y controlar solo con un segundo sí.

<img src="../../../docs/screenshots/es/assistants.webp" alt="Asistentes de IA" width="100%">

📖 [Asistentes de IA (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/es-AI-Assistants) · [Línea de comandos y modo servidor](https://github.com/Rheinwolf/steam-idle-automation/wiki/es-Command-Line-and-Server)

## 🎨 Aspecto

Diez diseños o tus propios colores, más de 1800 fuentes, 41 idiomas y 3 dialectos. Bajo alemán incluido, porque se podía.

<img src="../../../docs/screenshots/es/designs.webp" alt="Aspecto" width="100%">

## 🔑 ¿Necesito una clave API?

No. Sin clave, el programa lee tu biblioteca directamente de Steam. Con la [clave gratuita](https://steamcommunity.com/dev/apikey) conoce también las horas de tus otros dispositivos, si los detalles de tus juegos son públicos.

📖 [¿Con o sin clave API?](https://github.com/Rheinwolf/steam-idle-automation/wiki/es-Getting-Started#con-o-sin-clave-api) · [Datos y privacidad](https://github.com/Rheinwolf/steam-idle-automation/wiki/es-Data-and-Privacy)

# Cómo empezó todo

La primera versión era exactamente una línea de texto. Fue el 13 de diciembre de 2026.

**0.0.6 · La primera ventana de verdad** · 13 de diciembre de 2026

<img src="../../../docs/history/v0.0.6.webp" alt="La primera ventana de verdad" width="100%">

**0.6.5 · La app para el móvil** · 19 de diciembre de 2026

<img src="../../../docs/history/v0.6.5.webp" alt="La app para el móvil" width="100%">

**1.5.8 · La ventana nueva** · 22 de diciembre de 2026

<img src="../../../docs/history/v1.5.8.webp" alt="La ventana nueva" width="100%">

**3.6.8 · El servidor de Discord lo cuenta** · 31 de diciembre de 2026

<img src="../../../docs/history/v3.6.8.webp" alt="El servidor de Discord lo cuenta" width="100%">

**📜 [La historia completa con todas las grandes actualizaciones e imágenes](HISTORY.md)** · [Hoja de ruta](ROADMAP.md) · [Registro de cambios](CHANGELOG.md)

# Comunidad

**[💬 Únete al servidor de Discord](https://discord.gg/tMVYPW7TgJ)**: foros para preguntas, errores y deseos, y cada actualización en tu idioma.

| 🐞 [Informar de un error](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Proponer una idea](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Corregir una traducción](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Iniciar un debate](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [Preguntas y solución de problemas](https://github.com/Rheinwolf/steam-idle-automation/wiki/es-FAQ) | 🆘 [Ayuda y contacto](SUPPORT.md) |

Se aplica el [código de conducta](CODE_OF_CONDUCT.md). Versión corta: sé amable.

# Para desarrolladores

| 🛠️ [Cómo contribuir](CONTRIBUTING.md) | 📘 [Guía para desarrolladores](https://github.com/Rheinwolf/steam-idle-automation/wiki/es-Developer-Guide) | 🔌 [Remote API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Política de seguridad](SECURITY.md) |
| ✍️ [Política de firma de código](CODE_SIGNING.md) | ♿ [Accesibilidad](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/es-Home) |

# Licencia

[MIT](../../../LICENSE) – solo el texto en inglés de la licencia es jurídicamente vinculante.

El programa Python empaquetado contiene además PySide6 (LGPLv3) y PySide6-Fluent-Widgets (GPLv3), por lo que se distribuye según los términos de la GPLv3. El código fuente de este repositorio sigue siendo MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).

<sub>Esto es una traducción. La versión en inglés es la que vale.</sub>
