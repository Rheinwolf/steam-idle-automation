<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 jeux à la fois. Zéro effort." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · **Français** · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Accumulez du temps de jeu sans jouer

Ce programme accumule du temps de jeu pour vos jeux Steam, **jusqu'à 32 à la fois et sans en lancer un seul**. Vous cliquez sur Démarrer, vous allez chercher un café, et votre bibliothèque avance toute seule.

S'y ajoutent les succès, les jeux gratuits, les cartes à échanger, des statistiques et une application pour téléphone. Le tout dans une vraie fenêtre : pas de terminal, pas de fichiers de configuration, pas de diplôme d'informatique.

**[⬇️ Télécharger](#télécharger)** · **[🚀 Premiers pas](https://github.com/Rheinwolf/steam-idle-automation/wiki/fr-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/fr-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **À lire une fois avant de commencer**
>
> **Qui a construit cela.** Une IA (Claude) écrit tout le code, pas une seule ligne n'est de moi. Les idées, les fonctions, le design et les tests viennent de moi. Je ne sais pas programmer, et cela m'amuse énormément quand même. Je le dis ouvertement pour que vous puissiez décider vous-même si vous faites confiance au programme. Tout le code source est ici, chacun peut le vérifier.
>
> **Pourquoi il existe.** Beaucoup d'outils semblables se résument à du texte, un terminal et des fichiers de configuration. Je voulais une interface que tout le monde comprend tout de suite, avec une télécommande sur le téléphone et tout ce qui va avec.
>
> **Ce que Steam en pense.** Rien de bon. La section 4 de l'[accord de souscription Steam](https://store.steampowered.com/subscriber_agreement/) interdit les programmes automatisés et cite le temps de jeu simulé comme exemple. Valve peut donc restreindre ou fermer un compte, même sans avertissement. Certains jeux ont aussi leurs propres règles. N'utilisez donc le programme qu'avec **votre propre** compte et **jamais avec des jeux protégés par un anti-triche** : cela peut y mener à un bannissement. Le déblocage des succès est désactivé par défaut.
>
> **Responsabilité et licence.** Vous utilisez le programme à vos risques et périls, sans aucune garantie. Le code source est sous [licence MIT](../../../LICENSE) : vous pouvez l'utiliser, le modifier et le partager tant que le texte de la licence l'accompagne. Le programme PC prêt à l'emploi est sous GPLv3 à cause de la bibliothèque de fenêtres qu'il contient. Ce projet n'est pas affilié à Valve Corporation. Steam et le logo Steam sont des marques de Valve Corporation.
>
> **Toute aide est la bienvenue.** Comme je ne sais pas programmer, chaque remarque compte double : un bug, une idée ou une phrase bancale, car l'IA écrit aussi les traductions. Tous les moyens se trouvent sous [Communauté](#communauté).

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

## Télécharger

| Votre appareil | Ce fichier de la [page des versions](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Lancez ensuite Steam, ouvrez le programme et cliquez sur **Test (2 min)**. Si Steam affiche un jeu en cours, tout fonctionne, et **▶ Démarrer** s'occupe du reste. Le programme ne demande jamais votre mot de passe Steam.

📖 [Installation](https://github.com/Rheinwolf/steam-idle-automation/wiki/fr-Installation)

# Ce qu'il sait faire

<sub>Les jeux, les noms et les chiffres sur toutes les images sont inventés.</sub>

## ⏱ Temps de jeu

Vous fixez l'objectif, le programme parcourt la liste : un nombre d'heures, la durée habituelle pour finir un jeu, ou jusqu'à ce que son prix soit rentabilisé. Si vous lancez vous-même un jeu, il lui laisse la place.

<img src="../../../docs/screenshots/fr/playtime.webp" alt="Temps de jeu" width="100%">

📖 [Temps de jeu](https://github.com/Rheinwolf/steam-idle-automation/wiki/fr-Playtime)

## 🏆 Succès

Voyez ce qui manque à chaque jeu et débloquez-le si vous le voulez. Vous choisissez le rythme et l'ordre, si vous le souhaitez aussi tranquillement que de vrais joueurs plutôt que tout en une seconde.

<img src="../../../docs/screenshots/fr/achievements.webp" alt="Succès" width="100%">

📖 [Succès](https://github.com/Rheinwolf/steam-idle-automation/wiki/fr-Achievements)

## 🎁 Jeux gratuits et cartes à échanger

Trouve les paquets Steam gratuits et les récupère en arrière-plan, dans la limite fixée par Steam. Il vous signale les jeux gratuits chez Epic, GOG et Prime, et récolte aussi les cartes à échanger si vous le souhaitez.

<img src="../../../docs/screenshots/fr/free-packages.webp" alt="Jeux gratuits et cartes à échanger" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/fr-Free-Packages)

## 📚 Pile de la honte

Tout ce que vous avez acheté sans jamais y toucher, avec le temps qu'il faudrait pour le finir. Seules les vraies heures comptent, l'idling est déduit. Se tromper soi-même serait de toute façon un peu bête.

<img src="../../../docs/screenshots/fr/library.webp" alt="Pile de la honte" width="100%">

## 🎲 Soirée jeux

Cochez qui joue ce soir et vous voyez quels jeux vous avez tous, à qui il manque quoi et combien cela coûte. Si vous n'arrivez pas à vous mettre d'accord, le programme tire au sort.

<img src="../../../docs/screenshots/fr/friends.webp" alt="Soirée jeux" width="100%">

## 📊 Statistiques

Votre temps de jeu total, votre rang et le jour où vous atteindrez la prochaine étape. C'est aussi d'ici que s'ouvrent la rétrospective de l'année, le journal de jeu, les DLC manquants et plus d'une douzaine d'autres outils.

<img src="../../../docs/screenshots/fr/statistics.webp" alt="Statistiques" width="100%">

📖 [Outils supplémentaires](https://github.com/Rheinwolf/steam-idle-automation/wiki/fr-Extra-Tools)

## 📱 Application Android

Tout voir et tout piloter depuis le canapé, à la maison comme en déplacement, chiffré et sans compte. Avec widget, notifications et rétrospective de l'année ; elle sait se mettre à jour toute seule.

<img src="../../../docs/screenshots/fr/android.webp" alt="Application Android" width="100%">

📖 [Télécommande mobile](https://github.com/Rheinwolf/steam-idle-automation/wiki/fr-Phone-Remote)

## 🍏 iPhone, iPad et Mac

**iPhone et iPad :** une application à part entière dans le style verre d'Apple, avec tout ce que montre l'application Android, plus Siri et les activités en direct. Elle n'est pas dans l'App Store. Vous l'installez avec [Sideloadly](https://sideloadly.io/) et votre identifiant Apple gratuit ; Apple la laisse alors fonctionner 7 jours à la fois, et Sideloadly la renouvelle depuis le PC. Les widgets et les vraies notifications push restent le plus souvent désactivés avec un identifiant Apple gratuit.

<img src="../../../docs/screenshots/fr/iphone.webp" alt="iPhone, iPad et Mac" width="100%">

**Mac :** le même programme que sous Windows, pour les Mac avec Apple Silicon. Au premier lancement, faites une fois un clic droit puis **Ouvrir**, car Apple ne connaît pas l'application. Sur Mac, Steam ne révèle pas à quel jeu vous jouez vous-même ; les fonctions qui attendent cette information y manquent donc.

## 🧭 Extension de navigateur

Montre directement sur les pages Steam où en est un jeu, ce qu'il vaut et s'il est en cours. Vous pouvez aussi le lancer et l'arrêter de là.

<img src="../../../docs/screenshots/fr/browser.webp" alt="Extension de navigateur" width="100%">

## 🤖 Assistants IA

Demandez à Claude, ChatGPT ou d'autres : « Où en est ma bibliothèque ? » Ils ne peuvent lire que si vous l'activez, et piloter seulement après un second oui.

<img src="../../../docs/screenshots/fr/assistants.webp" alt="Assistants IA" width="100%">

📖 [Assistants IA (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/fr-AI-Assistants) · [Ligne de commande et mode serveur](https://github.com/Rheinwolf/steam-idle-automation/wiki/fr-Command-Line-and-Server)

## 🎨 Apparence

Dix designs ou vos propres couleurs, plus de 1 800 polices, 41 langues et 3 dialectes. Bas allemand compris, parce que c'était possible.

<img src="../../../docs/screenshots/fr/designs.webp" alt="Apparence" width="100%">

## 🔑 Ai-je besoin d'une clé API ?

Non. Sans clé, le programme lit votre bibliothèque directement dans Steam. Avec la [clé gratuite](https://steamcommunity.com/dev/apikey), il connaît aussi les heures de vos autres appareils, si les détails de vos jeux sont publics.

📖 [Avec ou sans clé API ?](https://github.com/Rheinwolf/steam-idle-automation/wiki/fr-Getting-Started#avec-ou-sans-clé-api-) · [Données et confidentialité](https://github.com/Rheinwolf/steam-idle-automation/wiki/fr-Data-and-Privacy)

# Comment tout a commencé

La première version tenait en une seule ligne de texte. C'était le 13 décembre 2026.

**0.0.6 · La première vraie fenêtre** · 13 décembre 2026

<img src="../../../docs/history/v0.0.6.webp" alt="La première vraie fenêtre" width="100%">

**0.6.5 · L'application mobile** · 19 décembre 2026

<img src="../../../docs/history/v0.6.5.webp" alt="L'application mobile" width="100%">

**1.5.8 · La nouvelle fenêtre** · 22 décembre 2026

<img src="../../../docs/history/v1.5.8.webp" alt="La nouvelle fenêtre" width="100%">

**3.6.8 · Le serveur Discord raconte tout** · 31 décembre 2026

<img src="../../../docs/history/v3.6.8.webp" alt="Le serveur Discord raconte tout" width="100%">

**📜 [Toute l'histoire avec toutes les grandes mises à jour et leurs images](HISTORY.md)** · [Feuille de route](ROADMAP.md) · [Journal des modifications](CHANGELOG.md)

# Communauté

**[💬 Rejoignez le serveur Discord](https://discord.gg/tMVYPW7TgJ)**: des forums pour les questions, les bugs et les souhaits, et chaque mise à jour dans votre langue.

| 🐞 [Signaler un bug](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Proposer une idée](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Corriger une traduction](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Lancer une discussion](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [FAQ et dépannage](https://github.com/Rheinwolf/steam-idle-automation/wiki/fr-FAQ) | 🆘 [Aide et contact](SUPPORT.md) |

Le [code de conduite](CODE_OF_CONDUCT.md) s'applique. En bref : soyez sympa.

# Pour les développeurs

| 🛠️ [Contribuer](CONTRIBUTING.md) | 📘 [Guide du développeur](https://github.com/Rheinwolf/steam-idle-automation/wiki/fr-Developer-Guide) | 🔌 [Remote API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Politique de sécurité](SECURITY.md) |
| ✍️ [Politique de signature du code](CODE_SIGNING.md) | ♿ [Accessibilité](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/fr-Home) |

# Licence

[MIT](../../../LICENSE) – seul le texte anglais de la licence a valeur juridique.

Le programme Python prêt à l'emploi contient aussi PySide6 (LGPLv3) et PySide6-Fluent-Widgets (GPLv3) ; il est donc distribué selon les termes de la GPLv3. Le code source de ce dépôt reste sous MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).

<sub>Ceci est une traduction. La version anglaise fait foi.</sub>
