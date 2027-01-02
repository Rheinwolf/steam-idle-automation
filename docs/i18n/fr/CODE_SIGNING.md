# Politique de signature du code

> 🌍 [English](../../CODE_SIGNING.md) · [Deutsch](../de/CODE_SIGNING.md) · **Français** · [Español](../es/CODE_SIGNING.md) · [Italiano](../it/CODE_SIGNING.md) · [Português (BR)](../pt-BR/CODE_SIGNING.md) · [Nederlands](../nl/CODE_SIGNING.md) · [Polski](../pl/CODE_SIGNING.md) · [Русский](../ru/CODE_SIGNING.md) · [Українська](../uk/CODE_SIGNING.md) · [Türkçe](../tr/CODE_SIGNING.md) · [日本語](../ja/CODE_SIGNING.md) · [简体中文](../zh-CN/CODE_SIGNING.md) · [繁體中文](../zh-TW/CODE_SIGNING.md) · [한국어](../ko/CODE_SIGNING.md) · [العربية](../ar/CODE_SIGNING.md) · [हिन्दी](../hi/CODE_SIGNING.md) · [Bahasa Indonesia](../id/CODE_SIGNING.md) · [Tiếng Việt](../vi/CODE_SIGNING.md) · [ไทย](../th/CODE_SIGNING.md) · [বাংলা](../bn/CODE_SIGNING.md) · [اردو](../ur/CODE_SIGNING.md) · [Español (Latinoamérica)](../es-419/CODE_SIGNING.md) · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · [Čeština](../cs/CODE_SIGNING.md) · [Magyar](../hu/CODE_SIGNING.md) · [Română](../ro/CODE_SIGNING.md) · [Svenska](../sv/CODE_SIGNING.md) · [Ελληνικά](../el/CODE_SIGNING.md) · [Български](../bg/CODE_SIGNING.md) · [Dansk](../da/CODE_SIGNING.md) · [Suomi](../fi/CODE_SIGNING.md) · [Norsk bokmål](../nb/CODE_SIGNING.md) · [Hrvatski](../hr/CODE_SIGNING.md) · [Slovenčina](../sk/CODE_SIGNING.md) · [Lietuvių](../lt/CODE_SIGNING.md) · [Slovenščina](../sl/CODE_SIGNING.md) · [Latviešu](../lv/CODE_SIGNING.md) · [Eesti](../et/CODE_SIGNING.md) · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ Ceci est une traduction. La version anglaise fait foi.

**Free code signing provided by [SignPath.io](https://about.signpath.io/), certificate by [SignPath Foundation](https://signpath.org/).**

**État :** la candidature auprès de la SignPath Foundation est en cours. Tant qu'elle n'est pas acceptée, les fichiers Windows ne sont pas encore signés.

## Ce qui est signé

Uniquement les fichiers Windows que GitHub Actions construit à partir du code source de ce dépôt : les `.exe` Portable et les Setup Python, ainsi que le Setup combiné. Rien de ce qui est construit sur un ordinateur personnel n'est signé, et ce projet ne signe jamais les fichiers d'autrui.

## Rôles de l'équipe

- **Contributeurs et relecteurs :** [Rheinwolf](https://github.com/Rheinwolf) (propriétaire). Les modifications d'autres personnes sont relues avant la fusion.
- **Approbateurs :** [Rheinwolf](https://github.com/Rheinwolf). Chaque demande de signature est approuvée à la main.
- Toute personne ayant accès utilise l'authentification multifacteur sur GitHub et SignPath.

## Confidentialité

Ce programme ne transmet aucune information à d'autres systèmes en réseau, sauf demande expresse de l'utilisateur ou de la personne qui l'installe ou l'utilise. Il communique avec Steam (boutique, communauté, Web API) car c'est sa fonction, et seulement si vous les activez avec IsThereAnyDeal (prix) et GitHub (mises à jour). Aucune télémétrie.

## Signaler un problème

Un fichier signé fait quelque chose qu'il ne devrait pas ? Suivez la [politique de sécurité](SECURITY.md).
