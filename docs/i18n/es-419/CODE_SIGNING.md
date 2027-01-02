# Política de firma de código

> 🌍 [English](../../CODE_SIGNING.md) · [Deutsch](../de/CODE_SIGNING.md) · [Français](../fr/CODE_SIGNING.md) · [Español](../es/CODE_SIGNING.md) · [Italiano](../it/CODE_SIGNING.md) · [Português (BR)](../pt-BR/CODE_SIGNING.md) · [Nederlands](../nl/CODE_SIGNING.md) · [Polski](../pl/CODE_SIGNING.md) · [Русский](../ru/CODE_SIGNING.md) · [Українська](../uk/CODE_SIGNING.md) · [Türkçe](../tr/CODE_SIGNING.md) · [日本語](../ja/CODE_SIGNING.md) · [简体中文](../zh-CN/CODE_SIGNING.md) · [繁體中文](../zh-TW/CODE_SIGNING.md) · [한국어](../ko/CODE_SIGNING.md) · [العربية](../ar/CODE_SIGNING.md) · [हिन्दी](../hi/CODE_SIGNING.md) · [Bahasa Indonesia](../id/CODE_SIGNING.md) · [Tiếng Việt](../vi/CODE_SIGNING.md) · [ไทย](../th/CODE_SIGNING.md) · [বাংলা](../bn/CODE_SIGNING.md) · [اردو](../ur/CODE_SIGNING.md) · **Español (Latinoamérica)** · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · [Čeština](../cs/CODE_SIGNING.md) · [Magyar](../hu/CODE_SIGNING.md) · [Română](../ro/CODE_SIGNING.md) · [Svenska](../sv/CODE_SIGNING.md) · [Ελληνικά](../el/CODE_SIGNING.md) · [Български](../bg/CODE_SIGNING.md) · [Dansk](../da/CODE_SIGNING.md) · [Suomi](../fi/CODE_SIGNING.md) · [Norsk bokmål](../nb/CODE_SIGNING.md) · [Hrvatski](../hr/CODE_SIGNING.md) · [Slovenčina](../sk/CODE_SIGNING.md) · [Lietuvių](../lt/CODE_SIGNING.md) · [Slovenščina](../sl/CODE_SIGNING.md) · [Latviešu](../lv/CODE_SIGNING.md) · [Eesti](../et/CODE_SIGNING.md) · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ Esta es una traducción. La versión en inglés es la que prevalece.

**Free code signing provided by [SignPath.io](https://about.signpath.io/), certificate by [SignPath Foundation](https://signpath.org/).**

**Estado:** la solicitud a la SignPath Foundation está en curso. Hasta que se apruebe, los archivos de Windows aún no están firmados.

## Qué se firma

Solo los archivos de Windows que GitHub Actions compila a partir del código fuente de este repositorio: los `.exe` Portable y los Setup de Python, y el Setup combinado. Nada compilado en una computadora personal se firma, y este proyecto nunca firma archivos de terceros.

## Roles del equipo

- **Autores y revisores:** [Rheinwolf](https://github.com/Rheinwolf) (propietario). Los cambios de otras personas se revisan antes de fusionarlos.
- **Aprobadores:** [Rheinwolf](https://github.com/Rheinwolf). Cada solicitud de firma se aprueba a mano.
- Todas las personas con acceso usan autenticación multifactor en GitHub y SignPath.

## Privacidad

Este programa no transfiere información a otros sistemas en red salvo que lo pida expresamente el usuario o la persona que lo instala o maneja. Habla con Steam (tienda, comunidad, Web API) porque es su función y, solo si los activas, con IsThereAnyDeal (precios) y GitHub (actualizaciones). Sin telemetría.

## Informar de un problema

¿Un archivo firmado hace algo que no debería? Sigue la [política de seguridad](SECURITY.md).
