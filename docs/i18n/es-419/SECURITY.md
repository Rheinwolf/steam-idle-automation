# Política de seguridad

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · **Español (Latinoamérica)** · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ Esta es una traducción. La versión en inglés es la que prevalece.

## Versiones compatibles
Solo la **última versión** recibe correcciones de seguridad. Actualiza antes de informar: el programa para PC y la app móvil buscan actualizaciones por sí solos.

| Versión | Compatible |
|---|---|
| Última versión 3.x | ✅ |
| Versiones anteriores | ❌ |

## Informar de una vulnerabilidad
**No abras un issue público para problemas de seguridad.**

1. Ve a la [pestaña Security](https://github.com/Rheinwolf/steam-idle-automation/security) y presiona **Report a vulnerability** (informe privado, solo lo ve el mantenedor).
2. Describe qué está afectado (programa, versión, sistema), cómo reproducirlo y qué podría hacer un atacante.
3. Nunca incluyas tu clave API real, cookies de Steam ni contraseñas.

## Qué pasa después
- Recibes una primera respuesta en **7 días**.
- Los problemas confirmados se corrigen lo antes posible en una nueva versión, los graves primero.
- Si quieres, se te menciona en el registro de cambios.
- Danos un tiempo razonable para corregirlo antes de hablar de ello en público.

## Zonas especialmente sensibles
- **Cookies de inicio de sesión de Steam** para Free Packages (guardadas en el Administrador de credenciales de Windows).
- **Clave Steam Web API** en `config.json`.
- **Control desde el celular:** servidor web local, código de emparejamiento, certificado TLS y pinning.
- **Procesos worker** que cargan `steam_api64.dll` / `steamclient64.dll`.
- **Comprobación de actualizaciones e instaladores.**

## Fuera de alcance
- Problemas que requieren que alguien ya controle tu PC o tu cuenta de Windows.
- Reglas o límites propios de Steam (por ejemplo, el límite de licencias gratuitas).
- Errores de Steam, Windows u otro software que no distribuimos.
