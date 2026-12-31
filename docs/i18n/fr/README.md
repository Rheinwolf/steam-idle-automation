# <img src="../../../assets/icon.png" alt="" width="64" align="center"> Steam Idle Automation

> [!IMPORTANT]
> **Comment cette application est faite**
>
> Tout le code a été écrit par une IA (Claude). Je n'en ai pas écrit une seule ligne moi-même. Les idées, les fonctions et le design viennent de moi.
>
> Je ne sais pas programmer, mais je prends énormément de plaisir à développer et à tester cette application.
>
> Pourquoi existe-t-elle ? Beaucoup d'outils similaires se résument à du texte, un terminal et des fichiers de configuration. Je voulais une vraie interface que tout le monde comprend, avec la commande à distance depuis le téléphone et tout ce qui va avec.
>
> **Votre aide est la bienvenue !** Vous avez trouvé une erreur, vous avez une idée ou une meilleure formulation ? L'IA écrit aussi les traductions, les corrections dans votre langue sont donc très utiles. Dites-le-moi sur le [serveur Discord](https://discord.gg/tMVYPW7TgJ) ou par l'un des moyens indiqués sous [Aide et contact](SUPPORT.md). Chaque coup de main me fait plaisir.
>
> **🐞 [Signaler un bug](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) · 💡 [Proposer une idée](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) · 🌍 [Corriger une traduction](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) · 💬 [Lancer une discussion](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general)**

<!-- badges:start -->
[![Build](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/release.yml?branch=main&label=Build&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/release.yml?query=branch%3Amain)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/tests.yml?branch=main&label=Tests&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/tests.yml?query=branch%3Amain)
[![Updated](https://img.shields.io/github/last-commit/Rheinwolf/steam-idle-automation/main?label=Updated&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/commits/main)
[![Downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![License](https://img.shields.io/github/license/Rheinwolf/steam-idle-automation?label=License&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/blob/main/LICENSE)

[![Languages](https://img.shields.io/badge/Languages-22-blue?logo=googletranslate&logoColor=white)](https://github.com/Rheinwolf/steam-idle-automation/tree/main/docs/i18n)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20Android%20%7C%20iOS-8a2be2)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Wiki](https://img.shields.io/badge/Read-wiki-ff69b4?logo=github)](https://github.com/Rheinwolf/steam-idle-automation/wiki)

[![Stable](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?label=Stable&logo=github&color=blue)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: released](https://img.shields.io/github/release-date/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/latest/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)

[![Newest build](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?include_prereleases&sort=semver&label=Newest%20build&logo=github&color=orange)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: released](https://img.shields.io/github/release-date-pre/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: downloads](https://img.shields.io/github/downloads-pre/Rheinwolf/steam-idle-automation/latest/total?sort=semver&label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
<!-- badges:end -->

> 🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · **Français** · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md)

> ℹ️ Ceci est une traduction. La version anglaise fait foi.

Une boîte à outils tout-en-un avec interface graphique pour **votre propre** bibliothèque Steam : elle accumule du temps de jeu, débloque les succès à votre rythme (facultatif, désactivé par défaut), récupère les paquets Steam gratuits et propose de nombreux autres outils Steam – sans réellement lancer de jeu, sans terminal et sans modifier de fichiers de configuration à la main. C'est un seul programme pour Windows, macOS (Apple Silicon) et Linux, plus une télécommande mobile facultative (Android/iOS).

> ✅ **Version actuelle ([GitHub Releases](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)) – Windows x64, macOS Apple Silicon (ARM64), Linux x86_64 & Linux ARM64.** Paquets prêts à l'emploi pour les 4 plateformes (Windows `.exe`, macOS ARM64 `.dmg`, Linux `.tar.gz` + `.deb`), analyse locale/API, temps de jeu, succès (7 ordres), Free Packages avec mini-navigateur et dossier partagé `Documents/Steam Idle Automation`.

<!-- tour:start -->
## 📸 Un coup d'œil à l'intérieur

<a href="../../../docs/screenshots/fr/playtime.webp"><img src="../../../docs/screenshots/fr/playtime.webp" alt="Temps de jeu" width="100%"></a>

**Temps de jeu:** Jusqu'à 30 jeux tournent en même temps. Les lignes vertes sont en cours, la barre montre la distance jusqu'à l'objectif et les tuiles du haut indiquent quand tout sera terminé.

<table>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/fr/achievements.webp"><img src="../../../docs/screenshots/fr/achievements.webp" alt="Succès" width="100%"></a><br>
<b>Succès</b><br>
Voyez combien de succès il manque à chaque jeu. Le déblocage est désactivé par défaut ; vous choisissez le rythme et l'ordre.
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/fr/free-packages.webp"><img src="../../../docs/screenshots/fr/free-packages.webp" alt="Paquets gratuits" width="100%"></a><br>
<b>Paquets gratuits</b><br>
Trouve les paquets Steam gratuits et les récupère en arrière-plan, dans la limite fixée par Steam. Les filtres à droite décident de ce que vous obtenez.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/fr/statistics.webp"><img src="../../../docs/screenshots/fr/statistics.webp" alt="Statistiques" width="100%"></a><br>
<b>Statistiques</b><br>
Votre temps de jeu total avec un compte à rebours jusqu'au prochain palier, votre rang et la date à laquelle vous devriez l'atteindre.
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/fr/designs.webp"><img src="../../../docs/screenshots/fr/designs.webp" alt="Designs" width="100%"></a><br>
<b>Designs</b><br>
Dix designs prêts à l'emploi ou vos propres couleurs. Un clic suffit, la fenêtre change aussitôt.
</td>
</tr>
</table>

<sub>Cliquez sur une image pour l'agrandir. Les jeux et les chiffres des images sont inventés.</sub>
<!-- tour:end -->

## Un seul programme pour le PC

Steam Idle Automation est **un seul programme** pour Windows, macOS et Linux, avec la même fenêtre partout.

| | 🐍 **Steam Idle Automation** |
|---|---|
| Windows | `…-Setup.exe` / `…-Portable.exe` |
| Windows ARM64 | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` |
| macOS | `…-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` |
| Linux | `…-linux-….tar.gz` / `.deb` / `-Portable.AppImage` |
| Journal | [CHANGELOG.md](CHANGELOG.md) · [CHANGELOG-Python.md](CHANGELOG-Python.md) |

Seuls les deux fichiers de mise à jour `…-Python-Tkinter-…-Update.zip` gardent l'ancien nom, pour que les versions jusqu'à 2.7.0 trouvent leur mise à jour. Tkinter lui-même a disparu depuis la 2.2.8.

**🧩 Un Setup par système :** Windows `…-Windows-Setup.exe` (animé, choisit x64 ou ARM64 tout seul), Linux `…-Linux-Setup.run` (animé, choisit x86_64 ou ARM64 tout seul, lancer avec `sh <fichier>`) et macOS `…-macOS-Setup.dmg`. Tous les fichiers séparés du tableau ci-dessus (Setups, Portables, paquets) sont dans `…-All-Files.zip` sur la page de version.

**🎒 Portable sous Linux & Mac :** `…-linux-x86_64-Portable.AppImage` (ou `-arm64-`) est UN seul fichier – rendez-le exécutable (`chmod +x`, ou *Propriétés → Autoriser l'exécution*) puis double-cliquez, rien à installer. Sur Mac, décompressez `…-macos-arm64-Portable.zip` et lancez `SteamIdleAutomation.app` (la première fois : clic droit → **Ouvrir**, car elle n'est pas signée par Apple).

Le programme cherche lui-même ses mises à jour. Depuis la 1.2.5, il se met à jour en quelques secondes sans Setup : il télécharge `…-Update.zip` en arrière-plan et **⟳ Update now** l'installe pendant que les jeux continuent.

**Le programme Flutter pour PC est arrêté :** sa dernière version est la v2.2.8 et reste disponible sur [sa propre page](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). Une copie installée continue de fonctionner, mais ne reçoit plus de mises à jour. Les réglages et la progression sont communs : installez le programme de cette version et continuez. Les applications mobiles restent et sont livrées avec chaque version.

## Ce qu'il fait

- Charge toute votre bibliothèque Steam via la Steam Web API (`IPlayerService/GetOwnedGames`, y compris les jeux free-to-play déjà lancés).
- Lance un processus invisible en arrière-plan par jeu. Ce processus s'enregistre auprès de Steam avec l'AppID du jeu via `steam_api64.dll` (Steamworks Flat API via `ctypes`), afin que Steam affiche le jeu comme « en cours » et compte le temps de jeu.
- **Optionnel :** débloque tous les succès du jeu (**désactivé par défaut**).
- Fait tourner chaque jeu pendant une durée réglable (par défaut : 12 heures), puis l'arrête proprement.
- Jusqu'à 30 jeux simultanément (la limite de Steam est de 32), réglable.
- Ignore les jeux déjà terminés (la progression est enregistrée, vous pouvez donc arrêter et reprendre plus tard), les jeux au-delà d'une limite de temps de jeu et une liste d'exclusion (par défaut les jeux multijoueurs/anti-triche comme CS2, Dota 2, TF2, PUBG, Apex Legends, Rust, Rainbow Six Siege et GTA V).
- Journal en direct, ligne d'état, paramètres enregistrés dans `config.json`, démarrage par double-clic sur `start.bat`.

## Prérequis

- Windows 10 ou 11
- [Python 3.10 ou plus récent](https://www.python.org/downloads/) (cochez **« Add python.exe to PATH »** pendant l'installation)
- Le client Steam, lancé et connecté
- Une clé Steam Web API et votre SteamID64 (voir ci-dessous)
- Une copie de `steam_api64.dll` (voir ci-dessous – elle n'est **pas** incluse dans ce dépôt car elle appartient à Valve)

## Mode local (sans clé API) vs clé Steam Web API

| Aspect | ⚡ Client Steam local uniquement (sans clé) | ✔ Clé Steam Web API + cache local *(recommandé)* |
|---|---|---|
| **Configuration** | Aucune – démarre immédiatement, détecte le compte depuis `loginusers.vdf` | Clé gratuite sur <https://steamcommunity.com/dev/apikey> |
| **Profil Steam privé** | ✅ Fonctionne même si les détails des jeux sont privés | ❌ Nécessite *Détails des jeux → Public* |
| **Bibliothèque** | Tous les jeux, licences gratuites, applis et outils en cache local (`packageinfo.vdf` / `appinfo.vdf`) | Web API complète + cache local combinés (aucun titre manquant) |
| **Précision du temps de jeu** | Temps locaux synchronisés sur **ce PC** (`localconfig.vdf`) | ✅ **Temps cloud** exacts sur tous vos PC / Steam Deck |
| **Compteur de succès avant lancement** | Uniquement les jeux déjà en cache dans `appcache/stats/*.bin` (les autres affichent `?`) | ✅ `débloqués / total` exacts pour **tous** les jeux (~3 s), ignore les jeux à 100 % |
| **Idling et déblocage** | ✅ 100 % identique (via le client Steam + `steam_api64.dll`) | ✅ 100 % identique (via le client Steam + `steam_api64.dll`) |

## Installation (étape par étape)

1. **Télécharger :** sur la page du projet, cliquez sur le bouton vert **Code** → **Download ZIP**, ou téléchargez le dernier ZIP depuis les [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases). Décompressez-le dans le dossier de votre choix.
2. **Obtenir `steam_api64.dll` :** ouvrez votre dossier de bibliothèque Steam (p. ex. `C:\Program Files (x86)\Steam\steamapps\common`), cherchez `steam_api64.dll` dans le dossier d'un jeu installé et **copiez-la** dans le dossier de l'outil (à côté de `start.bat`).
3. **Obtenir votre clé API :** ouvrez <https://steamcommunity.com/dev/apikey>, connectez-vous, saisissez `localhost` comme nom de domaine, acceptez les conditions et cliquez sur **Enregistrer**. Gardez la clé secrète.
4. **Trouver votre SteamID64 :** dans le client Steam, cliquez sur votre nom (en haut à droite) → **Détails du compte**. Le nombre à 17 chiffres commençant par `7656119…` est votre SteamID64.
5. **Démarrer :** double-cliquez sur `start.bat`. Saisissez votre clé API et votre SteamID64, cliquez sur **Test (2 min)** pour vérifier que Steam affiche le jeu comme en cours, puis sur **Show list** pour voir quels jeux seront traités et combien de temps cela prendra, et enfin sur **Start**. Vous pouvez fermer la fenêtre à tout moment : les jeux en cours sont arrêtés proprement et le prochain démarrage reprend là où vous vous êtes arrêté. `test_worker.bat` reste disponible pour un test rapide sans interface.

## 📱 Télécommande mobile (nouveau dans 0.5.7)

Pilotez le programme depuis le navigateur de votre téléphone – sans App Store, sans compte, sans cloud.

1. **Sur le PC :** *Paramètres → Télécommande mobile → Activer*. Un QR code et un code d'appairage de 8 caractères s'affichent.
2. **Sur le téléphone (même Wi-Fi) :** scannez le QR code avec l'appareil photo. Au premier lancement, Windows pose une question sur le pare-feu – cliquez sur *Autoriser l'accès*.
3. **Comme une app :** iPhone : *Partager → Sur l'écran d'accueil* ; Android : *Installer l'application*.

Vous obtenez la vue d'ensemble avec progression et temps restant, démarrer/arrêter ⏱ Temps de jeu, 🏆 Succès et 🎁 Free Packages, les listes avec recherche, les jeux individuels d'un tap, le nombre de jeux en parallèle, le journal et des notifications (jeu à l'objectif, paquets ajoutés, exécution terminée).

- **En déplacement :** installez [Tailscale](https://tailscale.com/) sur le PC et le téléphone et utilisez l'adresse marquée *Tailscale* (100.x.x.x).
- **Sécurité :** désactivé par défaut. Chaque requête exige le code d'appairage, 10 codes faux bloquent l'adresse pendant une minute, *Nouveau code* déconnecte tous les téléphones. Les succès ne démarrent qu'après confirmation sur le téléphone.
- **Chiffrement (nouveau en 0.7.7) :** la connexion passe en HTTPS avec un certificat créé par le PC ; l'app vérifie son empreinte depuis le QR code, personne ne peut donc écouter ni se faire passer pour le PC. *Nouveau certificat* : *jamais*, *à chaque démarrage* ou *tous les X jours/semaines* – les téléphones appairés le reprennent seuls. Un navigateur avertit une fois par certificat (auto-signé) ; c'est normal.
- **Développeurs :** l'API pour une future app native est décrite dans [docs/REMOTE_API.md](../../REMOTE_API.md).

### 📱 Application mobile pour Android et iPhone (nouveau en 0.6.5)

Une vraie app au lieu de la page web – les mêmes fonctions, plus un scanner QR, plusieurs PC et des notifications en arrière-plan. Une application native par téléphone : Kotlin avec Material 3 Expressive de Google sur Android, SwiftUI avec Liquid Glass sur l'iPhone (`mobile/`) ; chaque version la livre avec le même numéro que le programme PC.

- **Android :** télécharge `SteamIdleAutomation-vX.Y.Z-Android.apk` depuis la version, ouvre-le et autorise une fois *Installer des applis inconnues*. Les mises à jour s'installent par-dessus l'ancienne version.
- **iPhone :** télécharge `SteamIdleAutomation-vX.Y.Z-iOS-unsigned.ipa` et installe-le avec [Sideloadly](https://sideloadly.io/) et ton propre identifiant Apple (gratuit). Apple laisse tourner ces apps 7 jours ; Sideloadly les renouvelle automatiquement tant qu'il tourne sur le PC.
- **Appairer :** sur le PC active *Paramètres → Télécommande mobile*, dans l'app touche *Ajouter un PC → Scanner le code QR*.
- **Notifications – directement depuis l'application du téléphone (2.3.7):** L'application garde sa propre ligne vers le PC, directement à la maison et par votre propre boîte aux lettres en déplacement. Android affiche pour cela un petit message muet que vous pouvez masquer. Vous choisissez ce qui est signalé. Le vrai push demande un compte développeur Apple payant et une clé dans votre propre boîte aux lettres Cloudflare. D'ici là, iOS décide quand l'application peut regarder ; un message peut donc arriver en retard.
- **Messages push vers le téléphone (1.8.8):** un jeu a atteint son objectif, tout est terminé, quelque chose s'est arrêté, de nouveaux paquets gratuits ont été ajoutés. Le message vous parvient désormais aussi en déplacement, sans que l'application du téléphone tourne. Apple n'autorise pas le push pour les applications installées avec Sideloadly, c'est donc l'application gratuite *ntfy* (iPhone et Android) qui reçoit les messages. Activez, saisissez une fois le canal privé dans ntfy, envoyez un test.

## 🤖 Assistants IA (MCP) (nouveau dans 1.1.0)

Interrogez une IA au lieu de parcourir des listes : *« Où en est ma bibliothèque ? »*, *« Quels sont les 10 jeux presque terminés ? »*, *« Pourquoi Free Packages est-il en pause ? »*, *« Comment marche l'objectif de prix ? »* – et, si vous l'autorisez, *« Arrête le temps de jeu »*.

Le programme parle **MCP** (Model Context Protocol), le standard ouvert que comprennent Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio et bien d'autres. Une seule interface pour toutes les IA – aucune n'a besoin de la sienne.

1. *Paramètres → Assistants IA (MCP) → Autoriser les assistants IA.*
2. Clique sur **Connecter Claude** → **Ouvrir l'extension dans Claude** et confirme *Installer* dans Claude. Autre app d'IA : **Autres apps d'IA…**, choisis-la et copie le texte affiché.
3. La fenêtre montre trois voyants ; le troisième passe au vert dès que Claude est venu. Demande à Claude : *« Où en est ma bibliothèque Steam ? »*

- **Toujours (lecture seule) :** état des trois modes avec temps restant · recherche dans les grandes listes (des milliers de jeux) par nom, état, progression, heures ou succès restants · statistiques d'une liste · trouver un jeu partout · le journal (secrets filtrés) · les événements (fin d'un cycle, objectif atteint, paquets ajoutés) · ce manuel en 22 langues.
- **Seulement avec *Autoriser le contrôle* :** démarrer/arrêter Temps de jeu, Succès et Free Packages · recharger la bibliothèque · jeux en parallèle · démarrer/arrêter un jeu. Les succès demandent en plus votre *oui* dans le chat : l'IA doit d'abord demander.
- **Désactivé par défaut.** Le contrôle est un second interrupteur séparé (demande une confirmation).
- N'écoute que sur **127.0.0.1** – rien sur votre réseau ni sur Internet ne peut l'atteindre.
- Ne divulgue jamais la clé Steam Web API, les cookies de connexion, le code du téléphone ni son secret. Les lignes du journal sont filtrées.
- 📖 [Wiki: Assistants IA (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/fr-AI-Assistants) · [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md) · [Claude plugin](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin)

## ⌨️ Ligne de commande et mode serveur (nouveau dans 1.5.5)

Démarre, arrête et surveille tout en tapant des commandes, ou laisse le programme tourner sans fenêtre, par exemple sur un serveur à la maison. Steam doit y tourner et être connecté. Seuls cet ordinateur et ton compte utilisateur peuvent s'en servir.

```bash
steam-idle status
steam-idle start playtime
steam-idle serve playtime
```

- **Image Docker :** `ghcr.io/rheinwolf/steam-idle-automation:server` avec Steam et une fenêtre de navigateur pour se connecter. Vous vous connectez vous-même. La connexion et le temps de jeu dans le conteneur n'ont pas encore été testés avec un vrai compte.
- 📖 [Wiki: Ligne de commande et mode serveur](https://github.com/Rheinwolf/steam-idle-automation/wiki/fr-Command-Line-and-Server)

## Feuille de route

| Version | Contenu | Statut |
|---|---|---|
| 0.0.1 | Premier commit : le dépôt avec son README | ✅ |
| 0.0.2 | Structure du projet, licence, documentation, traductions | ✅ |
| 0.0.3 | Correctif : workflow de publication pour le dépôt SHA-256 | ✅ |
| 0.0.4 | Processus d'arrière-plan (`steam_api64.dll` via `ctypes`, plusieurs versions du SDK, succès optionnels) | ✅ |
| 0.0.5 | Interface Tkinter, chargement de la bibliothèque, filtres, file d'attente, fichier de progression, `start.bat` | ✅ |
| 0.0.6 | Interface sombre moderne avec vue d'ensemble en direct : jeux en cours, temps restant, barres de progression | ✅ |
| 0.0.7 | Temps de jeu cible : chaque jeu tourne juste au-delà de la cible, les plus courts d'abord | ✅ |
| 0.0.8 | Mode « Succès uniquement » : débloquer les succès sans accumuler de temps de jeu | ✅ |
| 0.0.9 | Bibliothèque complète : licences gratuites, applis/outils installés, AppID perso, filtres, progression globale | ✅ |
| 0.1.0 | Bibliothèque Steam locale complète (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), détection auto de `steam_api64.dll`, `.exe` portable et installateur | ✅ |
| 0.1.1 | Correctif : test rapide de la version Windows dans GitHub Actions | ✅ |
| 0.1.2 | Correctif : succès avec les DLL du SDK Steam 1.35–1.49 (via ISteamClient) | ✅ |
| 0.1.3 | Cadence des succès (max. par jeu et délai en sec.) et dossier de données partagé sélectionnable (`Documents\Steam Idle Automation`) | ✅ |
| 0.1.4 | Vue d'ensemble complète des succès (`débloqués / total`, barres de progression, jeux ouverts et terminés, mises à jour en direct) | ✅ |
| 0.1.5 | Bouton Démarrer qui connaît le mode actuel, aperçu du rythme des succès | ✅ |
| 0.1.6 | Limite de jeux simultanés dédiée aux succès (par défaut 1), indépendante du temps de jeu | ✅ |
| 0.1.7 | Clé API optionnelle (mode Steam local immédiat + comparatif avantages/inconvénients, mode hybride avec clé) | ✅ |
| 0.1.8 | Nettoyage automatique des résidus Steam (`shadercache` vides et registre des jeux non installés), info-bulle UI et redémarrage Steam en un clic | ✅ |
| 0.1.9 | **🎁 Free Packages & Pipeline auto :** recherche détaillée et filtres (TOUS / sans démos / succès / import SteamDB) → ajout (boucle 50/h en arrière-plan) → rechargement → succès → temps de jeu | ✅ |
| 0.2.0 | **🎁 Vue en direct Free Packages et tri par plus de succès :** tableau 6 colonnes en direct avec détails, `🏆 Plus de succès d'abord`, correctif CookieJar, test de session et détection fiable du cooldown | ✅ |
| 0.2.1 | **🎁 Free Packages dans Vue d'ensemble, Paramètres épurés et test auto de cooldown :** Vue compacte dans Vue d'ensemble (`⏱` / `🏆` / `🎁`), session et pipeline déplacés dans Paramètres, test auto toutes les 60 s et reprise depuis le début sans perte | ✅ |
| 0.2.2 | **Pool partagé de 32 emplacements, démarrage/arrêt indépendants, mode `0 = désactivé` / infini et flux en direct de TOUS les Free Packages + cache :** Exécution indépendante Temps de jeu / Succès / Free Packages avec alerte `32/32`, case Succès retirée d'Extras et cache `free_cache.json` sans limite `x/50` | ✅ |
| 0.2.3 | **ETA adaptative dans les 3 modes (`eta_stats.json`) :** Durée restante et date/heure de fin pour Temps de jeu, Succès et Free Packages (apprend le rythme réel sur plusieurs jours et devient toujours plus précise) + ETA de scan | ✅ |
| 0.2.4 | **Tableaux virtualisés complets (`VirtualTable`, 60 FPS pour 66 000+ lignes) :** Limite de 450 lignes supprimée – tous les Free Packages défilables avec colonne `#` et plage en direct + tableau bibliothèque virtualisé et cache `packageinfo.vdf` | ✅ |
| 0.2.5 | **Actualisation auto (démarrage & direct) + Mode Veille :** Recharge toujours au démarrage, actualise périodiquement (3 min par défaut) et dès que Free Packages ajoute des jeux, puis reste en **⏸ Veille** jusqu’à l’arrêt manuel | ✅ |
| 0.2.6 | **Scanner Free Packages résilient à 100 % :** Reprise automatique `HTTP 429` avec compte à rebours & cadence adaptative, plus réessais auto sur `5xx` / `IncompleteRead` / pages vides pour scanner 10 000–66 000+ paquets sans coupure | ✅ |
| 0.2.7 | **Surlignage + Double-clic page Steam, Correctif UTF-8 worker & Scan 100 % :** Clic surligne la ligne, double-clic ouvre Steam ; crash `cp1252` corrigé ; pagination déterministe `Released_DESC` sans doublons + alerte session non bloquante | ✅ |
| 0.2.8 | **Mini-navigateur de connexion Steam & renouvellement auto 24 h (`steam_login.py`) :** Bouton `🌐 Steam Login` capturant `sessionid` + `steamLoginSecure` sans F12 + renouvellement silencieux 24 h en arrière-plan | ✅ |
| 0.2.9 | **Correctif Edge Windows 11 pour Mini-Navigateur :** Résout l’annulation précoce (`--edge-skip-compat-layer-relaunch`), suivi CDP, fermeture propre `Browser.close` sans orphelins et redirection vers l’accueil Steam | ✅ |
| 0.3.0 | **Journal de débogage continu (`debug_log.py`) :** 3 niveaux (**Désactivé** / **Important uniquement** / **Tout** incl. `worker --debug`, HTTP/CDP/pool/crashs) dans un `steam_idle.log` continu avec lignes vides à chaque redémarrage, masquage des secrets et barre rapide **📜 Journal** | ✅ |
| 0.3.1 | **Ignorer auto après 3 rejets hors cooldown et fenêtre « Ignorés ↗ » cliquable :** Ignore automatiquement les paquets bloqués/régionaux après 3 rejets confirmés (sondes rotatives), enregistre les motifs dans `claimed_free.json` et rend **`X ignorés ↗`** cliquable sous **Ajoutés** (filtre, recherche, lien Steam & **↻ Réessayer**) | ✅ |
| 0.3.2 | **Barres de défilement toujours visibles et plus grandes :** Hauteur minimale de 10 % (`virtual_table.py`) même sur 25 000–100 000+ lignes, style bleu acier permanent de ~19 px avec stries, sans rognage et barre fixe dans **📜 Journal** | ✅ |
| 0.3.3 | **Menu contextuel pour ignorer manuellement :** Clic droit sur une ligne de **🎁 Free Packages** pour ignorer/annuler, ouvrir Steam ou copier l’ID — actif en direct même pendant un cooldown et affiché sous **👤 Ignoré manuellement** dans **`X ignorés ↗`** | ✅ |
| 0.3.4 | **Test aléatoire sur tout le catalogue contre les blocs de 3+ paquets bloqués :** Avant un cooldown après 3 `HTTP 500`, teste jusqu’à 2 nouveaux paquets au hasard dans toute la liste (aucun blocage même avec 10+ jeux restreints à la suite ; sondes aléatoires) | ✅ |
| 0.3.5 | Les tests aléatoires échoués reviennent à leur place d'origine (plus de lignes vertes bloquées), couleurs de tableau plus claires | ✅ |
| 0.3.6 | Ordre des succès au choix (7 modes + remélange en direct) | ✅ |
| 0.3.7 | Le tableau des succès suit 1:1 la file de démarrage, clic droit « revérifier » | ✅ |
| 0.3.8 | Version stable multiplateforme : Windows x64, macOS Apple Silicon, Linux x86_64 et ARM64 | ✅ |
| 0.3.9 | Barre de titre Windows sombre, listes déroulantes propres, démarrage/ajout d'un seul élément par clic droit | ✅ |
| 0.4.0 | Les Free Packages envoient les nouveaux jeux en direct vers Temps de jeu et Succès | ✅ |
| 0.4.1 | Correctif : fermer une fenêtre agrandie ne clique plus dans la fenêtre derrière | ✅ |
| 0.4.2 | Nouvelle édition : application de bureau native Flutter/Dart | ✅ |
| 0.4.3 | Édition Flutter : toutes les fonctions de l'application Python, plus des tests de régression | ✅ |
| 0.4.4 | Édition Flutter : tous les réglages, cache des jaquettes, journal de débogage complet et installateur Windows | ✅ |
| 0.4.5 | Free Packages : statistiques en direct, réglages du scan sur place, 8 ordres de tri | ✅ |
| 0.4.6 | Liste des Free Packages corrigée : succès, tri, raisons de pause, noms, AppID et sélection | ✅ |
| 0.4.7 | Flutter : les réglages seulement enregistrés fonctionnent vraiment, questions de sécurité, « Afficher la liste » et « Tester la session » | ✅ |
| 0.4.8 | Flutter : menus clic droit, liste complète des ignorés, explications, dossier de données propre, ordre du scan de la boutique | ✅ |
| 0.4.9 | Application Flutter en anglais et en allemand avec choix de la langue | ✅ |
| 0.5.0 | Application Python : ordre de la liste Free Packages, onglets d'état et tuiles cliquables | ✅ |
| 0.5.1 | Les jeux refusés par Steam sont ignorés pendant la session Succès | ✅ |
| 0.5.2 | Installateurs séparés pour Python et Flutter, numéros de version corrects | ✅ |
| 0.5.3 | Python/Tkinter et Flutter/Dart deviennent deux programmes distincts | ✅ |
| 0.5.4 | Toute la bibliothèque est de nouveau trouvée (nouveau cache appinfo fractionné de Steam) | ✅ |
| 0.5.5 | Ordre du temps de jeu (le moins de temps restant d'abord) et arrêt fiable à l'objectif | ✅ |
| 0.5.6 | Une seule liste dans l'ordre de démarrage, onglets Succès, Flutter Portable en un seul EXE | ✅ |
| 0.5.7 | 📱 Télécommande par téléphone pour les deux programmes | ✅ |
| 0.5.8 | Setup combiné pour les deux programmes ; chaque Setup sert aussi de mise à jour | ✅ |
| 0.5.9 | Un champ de recherche dans chaque colonne de tableau | ✅ |
| 0.6.0 | La vraie limite de licences gratuites de Steam, correctif HTTP 403, les 84 codes de résultat | ✅ |
| 0.6.1 | Versions portables pour Linux (AppImage) et macOS (ZIP) | ✅ |
| 0.6.2 | Jeux possédés depuis le compte Steam, vérification avant l'ajout, filtres ignorés/liste de souhaits | ✅ |
| 0.6.3 | Les succès protégés sont ignorés, protection du remboursement | ✅ |
| 0.6.4 | Cookies de connexion Steam dans le Gestionnaire d'identification Windows | ✅ |
| 0.6.5 | 📱 Application mobile pour Android et iPhone | ✅ |
| 0.6.6 | Free Packages : uniquement les offres gratuites, démos vraiment désactivées | ✅ |
| 0.6.7 | Vue des succès par jeu : débloquer ou verrouiller des succès un par un | ✅ |
| 0.6.8 | Déblocage naturel : les plus courants d'abord, pauses aléatoires | ✅ |
| 0.6.9 | Mode veille : récupère automatiquement les offres gratuites limitées dans le temps | ✅ |
| 0.7.0 | Nettoyer les licences gratuites | ✅ |
| 0.7.1 | Farmer les cartes à échanger | ✅ |
| 0.7.2 | Le farm se met en pause pendant que vous jouez vous-même | ✅ |
| 0.7.3 | Utilise le steamclient64.dll de Steam | ✅ |
| 0.7.4 | Activer de nombreuses clés Steam d'un coup | ✅ |
| 0.7.5 | Liste de souhaits et alerte promo | ✅ |
| 0.7.6 | Espace disque et installations | ✅ |
| 0.7.7 | Télécommande mobile chiffrée (TLS avec épinglage de certificat) | ✅ |
| 0.7.8 | Gestionnaire de sauvegardes | ✅ |
| 0.7.9 | Les jeux en cours n'affichent plus deux fois la session actuelle | ✅ |
| 0.8.0 | Rangement optionnel de la bibliothèque, nettoyage plus malin des licences gratuites | ✅ |
| 0.8.1 | Estimation du temps restant en plusieurs étapes qui apprend votre rythme | ✅ |
| 0.8.2 | Certificats issus de bibliothèques éprouvées (pas de crypto maison) | ✅ |
| 0.8.3 | Objectif de farm « prix par heure » | ✅ |
| 0.8.4 | Mises à jour vérifiées, télécommande plus sûre, analyse du code revue | ✅ |
| 0.8.5 | Tableau de statistiques avec la valeur du compte | ✅ |
| 0.8.6 | Normes communautaires, modèles et wiki en 17 langues | ✅ |
| 0.8.7 | Wiki complet : 12 pages en 17 langues | ✅ |
| 0.8.8 | Wiki retiré pour l'instant | ✅ |
| 0.8.9 | Les Free Packages continuent après une coupure d'Internet | ✅ |
| 0.9.0 | Wiki complet : 12 pages en 17 langues | ✅ |
| 0.9.1 | Démarrage avec le PC, reprise après redémarrage, alarme hors ligne sur le téléphone | ✅ |
| 0.9.2 | Les DLC et mods sans leur jeu de base sont reconnus | ✅ |
| 0.9.3 | Jeux de base gratuits d'abord, jeux payants ignorés, « Réessayer les ignorés » corrigé | ✅ |
| 0.9.4 | Réessayer les succès protégés, dialogue de rechargement des Free Packages | ✅ |
| 0.9.5 | Cache des Free Packages enregistré lisible (une entrée par ligne) | ✅ |
| 0.9.6 | Réessayer les succès protégés via un menu dans son propre onglet | ✅ |
| 0.9.7 | Compteurs honnêtes pendant la recherche, les dialogues s'ouvrent sur la fenêtre de l'application | ✅ |
| 0.9.8 | Une raison claire pour chaque page de boutique sans licence gratuite | ✅ |
| 0.9.9 | Le Setup ferme d'abord le programme en cours, garde le raccourci du bureau, look Design Alpha | ✅ |
| 1.0.0 | Accès anticipé reconnu, Steam décide de la limite d'activation | ✅ |
| 1.0.1 | Le Setup Design Alpha affiche une liste en direct des fichiers copiés | ✅ |
| 1.0.2 | Enregistrement à l'épreuve des plantages dans les deux applications, verrou de publication | ✅ |
| 1.0.3 | Les paquets sont ajoutés dans l'ordre affiché par la liste | ✅ |
| 1.0.4 | Chaque version compile exactement le commit qui l'a lancée | ✅ |
| 1.0.5 | Plus de faux « session expirée » à la limite de Steam | ✅ |
| 1.0.6 | Page des réglages sur jusqu'à trois colonnes sur les écrans larges | ✅ |
| 1.0.7 | Temps restant total pour les trois modes | ✅ |
| 1.0.8 | Objectif combiné, modifier l'objectif en direct pendant une session | ✅ |
| 1.0.9 | Décompte des succès comme sur le profil Steam (désactivable) | ✅ |
| 1.1.0 | 🤖 Assistants IA (MCP) : Claude, ChatGPT/Codex, Gemini CLI, Cursor … peuvent lire et (en option) piloter le programme | ✅ |
| 1.1.1 | « Connecter Claude Desktop » trouve le nouveau dossier de données de Claude | ✅ |
| 1.1.2 | Continue de tourner près de l'horloge (icône avec aperçu), mémorise la fenêtre | ✅ |
| 1.1.3 | Vérification du profil Steam expliquée dans les réglages et relançable ; chiffre du profil corrigé | ✅ |
| 1.1.4 | Feuille de route de nouveau complète, chaque version devient un déploiement GitHub | ✅ |
| 1.1.5 | .exe Windows avec son propre bootloader et des détails de fichier (éditeur Rheinwolf), moins de fausses alertes Defender | ✅ |
| 1.1.6 | Chaque version reçoit aussi son package ; anciennes versions enregistrées comme déploiements | ✅ |
| 1.1.7 | Chaque fichier JSON lisible et trié A–Z / 0–∞, nouvelles entrées rangées à leur place | ✅ |
| 1.1.8 | Téléchargements Windows ARM64 natifs pour les deux programmes (le worker Steam reste x64) | ✅ |
| 1.1.9 | Mettre en cache tout le catalogue Steam (mise à jour / reconstruction) et dossier de cache dédié | ✅ |
| 1.2.0 | Le catalogue indexe chaque application (démos, DLC, mods …) avec données du magasin et fenêtre de statistiques | ✅ |
| 1.2.1 | Un seul journal commun : changements communs écrits une fois | ✅ |
| 1.2.2 | Appairage chiffré avec Windows, codes à usage unique, PC retrouvé, mot de passe TOTP personnel, écran de démarrage de l'app | ✅ |
| 1.2.3 | Correctif Flutter : le chiffrement des anciens réglages ne bloque plus config.json | ✅ |
| 1.2.4 | Un seul Setup Windows animé pour les deux programmes (x64/ARM64), fichiers séparés dans un ZIP | ✅ |
| 1.2.5 | Mise à jour en quelques secondes sans installateur : téléchargement en arrière-plan, un clic, les jeux continuent | ✅ |
| 1.2.6 | Programme Flutter sous Linux et macOS, un Setup pour Linux (.run) et un pour macOS (.dmg) | ✅ |
| 1.2.7 | La connexion Steam survit aux mises à jour, fermer la fenêtre de connexion ne bloque plus le bouton | ✅ |
| 1.2.8 | La vérification du profil Steam couvre de nouveau tout le catalogue (nombres d'abord, 429 ralentit) | ✅ |
| 1.2.9 | Le steamclient64.dll de Steam est la valeur par défaut partout (DLL du jeu = option de débogage) | ✅ |
| 1.3.0 | Chaque déploiement indique sa version, plus de trous | ✅ |
| 1.3.1 | Tous les caches dans un seul fichier SQLite (steam_cache.db), gestion des caches dans les paramètres | ✅ |
| 1.3.2 | Version Windows complète de la 1.3.1 (tests Flutter aussi sous Windows) | ✅ |
| 1.3.3 | Toujours le SQLite le plus récent dans les deux programmes, version dans la gestion des caches | ✅ |
| 1.3.4 | Gestion des caches en direct et juste, cache Free Packages avec tous les types | ✅ |
| 1.3.5 | Installateur Windows d'aperçu pour chaque pull request (essayer avant la publication) | ✅ |
| 1.3.6 | Chiffrement AES-256 de tous les secrets sur chaque système + paquet de transfert (Argon2id) | ✅ |
| 1.3.7 | Éditeur de statistiques et de succès (modifier les valeurs comme SAM/SGI, sauvegardes, 20 options) | ✅ |
| 1.3.8 | Plannings d'idle : quand chaque fonction peut tourner (règles, par fonction, période) | ✅ |
| 1.3.9 | Emplacements de sauvegarde hors de Steam Cloud via la base Ludusavi | ✅ |
| 1.4.0 | Interface Python en 17 langues, suit la langue du système | ✅ |
| 1.4.1 | Éditeur de sauvegardes (JSON/INI/XML/plist/SQLite/registre/hex, copie avant chaque modification, 22 options) | ✅ |
| 1.4.2 | App iPhone native avec Liquid Glass (iOS 26), nouvelles icônes, 26 options d'apparence | ✅ |
| 1.4.3 | Interface Flutter en 17 langues, suit la langue du système | ✅ |
| 1.4.4 | Correctif : la fenêtre Python se figeait sur « Rechercher une mise à jour » | ✅ |
| 1.4.5 | Correctif : Free Packages ne liste plus les jeux non sortis (« Bientôt disponible ») | ✅ |
| 1.4.6 | Cache & catalogue Steam au même endroit, la vérification du profil ne recommence plus à la bibliothèque | ✅ |
| 1.4.7 | Onglet Sauvegardes : chercher dans toute la bibliothèque, modifier, sauvegarder ou ouvrir en un clic ; clic droit → Modifier la sauvegarde | ✅ |
| 1.4.8 | Correctif : la molette faisait aussi défiler la fenêtre derrière une boîte de dialogue | ✅ |
| 1.4.9 | Onglet Recherche dans le Store : tout le catalogue Steam, filtres, préréglages, masquer les jeux possédés | ✅ |
| 1.5.0 | La fenêtre de mise à jour montre les changements communs ; mise à jour en un clic pour les installations tous utilisateurs | ✅ |
| 1.5.1 | Free Packages : filtre fin par évaluation, tags et langue, playtests, pause pendant que vous jouez | ✅ |
| 1.5.2 | L'idle se met en pause quand vous jouez sur un autre appareil (p. ex. Steam Deck) | ✅ |
| 1.5.3 | Les collections se remplissent selon des règles (démos, 100 %, genre, tags, évaluation …), avec aperçu et sauvegarde | ✅ |
| 1.5.4 | Rythme de déblocage comme une vraie partie : ordre et pauses d'après les taux mondiaux ou le profil public d'un ami | ✅ |
| 1.5.5 | Ligne de commande et mode serveur sans fenêtre, plus une image Docker avec Steam | ✅ |
| 1.5.6 | Assistants IA aussi dans le programme Flutter ; vrai plugin Claude dans chaque version ; fenêtre de connexion avec voyants | ✅ |
| 1.5.7 | Sauvegardes en clair, menu de triche pour 20 jeux, mods depuis leur propre dépôt GitHub (jeux hors ligne uniquement) | ✅ |
| 1.5.8 | Nouvelle fenêtre Python (Qt) avec designs, lumière tournante et défilement fluide ; la fenêtre classique reste disponible | ✅ |
| 1.5.9 | Changer entre ses propres comptes Steam sans mot de passe ; chaque compte avec ses listes et réglages | ✅ |
| 1.6.0 | Un Setup animé pour Linux : les deux programmes, x86_64 et ARM64 dans un seul fichier | ✅ |
| 1.6.1 | Cartes à échanger, inventaire et marché de la communauté dans une seule fenêtre : prix, valeur en gemmes, cartes manquantes, vente uniquement après votre accord | ✅ |
| 1.6.2 | Assistant pour les événements Steam : ce que les soldes offrent, ce qui reste, dates et rappels ; liste de découvertes sur demande | ✅ |
| 1.6.3 | Gérer les captures d'écran (sauvegarder, restaurer, exporter, ajouter) et les fichiers du Workshop, restes de jeux désinstallés compris | ✅ |
| 1.6.4 | Objectif « aussi longtemps qu'il faut pour finir le jeu » (IGDB ou temps personnels) avec colonne dans la bibliothèque | ✅ |
| 1.6.5 | 100 % les plus rapides de la bibliothèque, recherche de guide pour chaque succès, graphique de tes déblocages | ✅ |
| 1.6.6 | Utiliser les places de succès libres pour le temps de jeu | ✅ |
| 1.6.7 | Programme Flutter : utilisable dès la fin d'une mise à jour, jeux en cours toujours visibles, fenêtre sur le bon écran | ✅ |
| 1.6.8 | Images de jeux manquantes complétées depuis Steam et SteamGridDB, images dans la liste de la bibliothèque Python | ✅ |
| 1.6.9 | Famille Steam : jeux empruntés avec leur propriétaire et règles prudentes pour l’idle | ✅ |
| 1.7.0 | Toutes les nouvelles fonctions testées ensemble : places partagées, petites fenêtres et textes allemands restants corrigés | ✅ |
| 1.7.1 | Fenêtre de mise à jour avec tout le journal des modifications dans votre langue ; les versions inachevées sont ignorées | ✅ |
| 1.7.2 | Nouvelle fenêtre : défilement fluide, filtres sans attente, images chargées d'avance ; les jeux continuent au changement de fenêtre | ✅ |
| 1.7.3 | Le Setup met à jour pendant que les jeux tournent | ✅ |
| 1.7.4 | Les images de toute la boutique Steam à l'avance, si vous le souhaitez : taille mesurée d'abord, pause et reprise | ✅ |
| 1.7.5 | Les jeux sans licence comptent comme vérifiés au lieu de rester ouverts pour toujours | ✅ |
| 1.7.6 | Numéros de ligne tout à gauche de chaque liste de jeux, simple repère pendant le défilement | ✅ |
| 1.7.7 | Mises à jour automatiques : désactivées, télécharger seulement ou installer tout seul, à vos horaires et sans question de Windows | ✅ |
| 1.7.8 | Les images du magasin se chargent de nouveau après le déménagement du serveur d’images de Steam, et les erreurs donnent la vraie raison | ✅ |
| 1.7.9 | La nouvelle fenêtre est rangée et compacte : entrées de menu propres, paramètres centrés, zoom des listes et de la fenêtre | ✅ |
| 1.8.0 | Les mises à jour automatiques n'attendent plus Free Packages, qui reprend ensuite là où il en était | ✅ |
| 1.8.1 | Free Packages continue aussi après une mise à jour quand la connexion Steam n'est pas enregistrée | ✅ |
| 1.8.2 | Le temps de jeu n'est compté qu'une fois : heures justes après une mise à jour, un arrêt ou une pause | ✅ |
| 1.8.3 | Tous les dossiers dans une vue d'ensemble : chacun à son propre emplacement, copié et comparé en sécurité | ✅ |
| 1.8.4 | Les nouveaux paquets gratuits arrivent en direct de la liste des changements de Steam et passent en tête de la file | ✅ |
| 1.8.5 | Les mises à jour peuvent s'annoncer par push au lieu d'être cherchées ; l'heure de recherche fixe a disparu | ✅ |
| 1.8.6 | Après une mise à jour, la fenêtre revient agrandie et sur son écran, même si elle était réduite | ✅ |
| 1.8.7 | L'icône près de l'horloge reste affichée tant que le programme tourne | ✅ |
| 1.8.8 | Messages push vers le téléphone, même application fermée, et une alarme quand le PC ne répond plus | ✅ |
| 1.8.9 | Marché des cartes : meilleur ordre d'achat, nouveaux prix pour ses annonces, création et ouverture de boosters, connexion à la communauté réparée | ✅ |
| 1.9.0 | Durée de jeu, Steam Deck et ProtonDB dans la recherche du magasin et les règles de collections, modèles « Maîtrisés » et « Abandonnés » | ✅ |
| 1.9.1 | Les badges montrent quelles cartes manquantes le bot de SteamCardExchange a en stock, avec un lien (aucune offre d'échange n'est envoyée) | ✅ |
| 1.9.2 | Steam Deck : un plugin Decky affiche l'état de l'idle en mode Jeu et démarre ou arrête le PC | ✅ |
| 1.9.3 | L'inventaire comme page principale : filtrer, protéger et vendre tout ce qui ne sert jamais | ✅ |
| 1.9.4 | Fil d'alerte : l'application remarque seule si Steam n'ajoute pas de temps de jeu ou affiche d'autres heures | ✅ |
| 1.9.5 | Chasseur de classement sur la page des statistiques : temps de jeu total, compte à rebours en direct jusqu'au prochain objectif, titre personnel | ✅ |
| 1.9.6 | Chaque matin un rapport sur le téléphone : heures, nouveaux jeux gratuits, succès et erreurs depuis la veille | ✅ |
| 1.9.7 | Un bouton arrête tout, un second ferme aussi vraiment le programme | ✅ |
| 1.9.8 | Bilan de l'année : le dossier du personnel de votre PC avec heures, services et certificat de travail, uniquement à partir de données enregistrées | ✅ |
| 1.9.9 | Avertissement quand tu lances toi-même un 33e jeu ; un jeu en idle peut laisser sa place | ✅ |
| 2.0.0 | La connexion Steam se renouvelle à temps ; si elle expire, seul Free Packages attend | ✅ |
| 2.0.1 | Chasseur de classement aussi dans la fenêtre classique, un seul temps de jeu total partout, la limite Steam expliquée dans ta langue | ✅ |
| 2.0.2 | Beaucoup moins de mémoire : le catalogue Steam n'est plus qu'une fois en RAM, ou seulement sa partie active | ✅ |
| 2.0.3 | Se connecter à Steam depuis le téléphone : un appui ouvre l'application Steam, Free Packages reprend | ✅ |
| 2.0.4 | Démarrage plus rapide du programme Python : d'abord fenêtre, aperçu et jeux en cours, le reste un par un | ✅ |
| 2.0.5 | Application iPhone : chaque carte et chaque jeu ouvre une page, design iOS 27, activité en direct, widgets, Siri ; mêmes pages sur Android | ✅ |
| 2.0.6 | L'app iPhone s'appelle désormais *Idle Remote*, démo sans PC, préparée pour TestFlight et AltStore PAL | ✅ |
| 2.0.7 | Nouvelle fenêtre fluide du programme Python : thèmes, pages et listes réagissent aussitôt, les jeux en cours sont en vert | ✅ |
| 2.0.8 | Playlists de 32 jeux préférés au plus qui tournent jusqu'à l'arrêt, et un mode pour les jeux payants uniquement | ✅ |
| 2.0.9 | Éclairage du PC (RGB) : clavier, souris et ventilateurs affichent la lumière tournante de la fenêtre | ✅ |
| 2.1.0 | Liste du temps de jeu avec les onglets Tous, Restants, Terminés et Ignorés, toujours en direct | ✅ |
| 2.1.1 | Recherche de packs de jeux pas chers avec le prix par nouveau jeu, les jeux cochés vont ensemble dans le panier Steam | ✅ |
| 2.1.2 | Steam Ladder dans le chasseur de classement : votre place dans le monde, la région et le pays, et qui vous dépasserez ensuite | ✅ |
| 2.1.3 | Déplacement des dossiers : la barre avance tout le temps ; les fenêtres s'ouvrent là où est le programme ; journal des modifications complet hors ligne | ✅ |
| 2.1.4 | Une seule réserve d'images pour toutes les fenêtres ; jeux, liste de souhaits, inventaire et prix visibles dès le démarrage ; tous les caches dans un tableau | ✅ |
| 2.1.5 | Connecter un ancien dossier de données après un nouveau Windows : reconnu et fusionné, rien n'est écrasé | ✅ |
| 2.1.6 | Télécommande sur téléphone en déplacement sans VPN : via une boîte aux lettres dans votre propre compte Cloudflare gratuit ; Tailscale reste possible, avec une aide pas à pas | ✅ |
| 2.1.7 | Les jeux en idle laissent leur place d'eux-mêmes quand tu lances un jeu, on reste à 32 ; plus de 33 jeux après une mise à jour | ✅ |
| 2.1.8 | Les succès sont comptés une seule fois pendant une session ; temps de jeu et ligne d’état suivent la vue ouverte ; la fenêtre classique se redessine sans saccades | ✅ |
| 2.1.9 | Catalogue des packs : chaque pack de Steam dans la base de cache, tenu à jour par la liste des changements de Steam | ✅ |
| 2.2.0 | Journal des modifications : les versions inachevées sont signalées, et chaque ancienne version peut être reprise | ✅ |
| 2.2.1 | Tableau dans l'onglet Succès : bibliothèque, paquets gratuits et tous les jeux sur Steam, avec ce que compte le profil Steam | ✅ |
| 2.2.2 | Télécommande : la liste d'adresses indique le rôle de Cloudflare et s'il est configuré | ✅ |
| 2.2.3 | Télécommande : une carte pour la maison et les déplacements, une adresse fixe et le chemin utilisé | ✅ |
| 2.2.4 | Application mobile : s'ouvre directement sur le PC principal, liste des PC désactivable, chemin de connexion affiché | ✅ |
| 2.2.5 | Nouveau README : Badges, icône et images | ✅ |
| 2.2.6 | Application mobile : bouton Ping avec les millisecondes aller-retour vers le PC, nouveautés en touchant la version de l'application | ✅ |
| 2.2.7 | Places partagées : le jeu le plus éloigné de son objectif se met en pause, un jeu presque terminé n'attend plus après un redémarrage | ✅ |
| 2.2.8 | Une seule fenêtre pour le programme PC, celle en Qt ; la fenêtre classique et le programme Flutter pour PC reçoivent une version d’adieu | ✅ |
| 2.2.9 | Un seul programme pour le PC, partie 1 : Le programme Flutter n’est plus compilé | ✅ |
| 2.3.0 | Un seul programme pour le PC, partie 2 : Code source supprimé | ✅ |
| 2.3.1 | Un seul programme pour le PC, partie 3 : Le reste est supprimé | ✅ |
| 2.3.2 | Un seul programme pour le PC : le programme Flutter n’est plus inclus, les applications mobiles restent | ✅ |
| 2.3.3 | Historique des pings : chaque mesure est conservée sur le PC, dans les deux sens, et affichée dans l'app mobile | ✅ |
| 2.3.4 | Nouvelles images dans le README : Un seul programme pour le PC | ✅ |
| 2.3.5 | Mises à jour bien visibles : boutons dans la barre de titre, notification Windows avec compte à rebours et carte pendant l'absence de la fenêtre | ✅ |
| 2.3.6 | Défauts du quotidien : fichiers en cours d’utilisation, jeux refusés par Steam et connexion au marché | ✅ |
| 2.3.7 | Notifications directement depuis l'application mobile, sans ntfy : immédiates sur Android, préparées pour l'iPhone | ✅ |
| 2.3.8 | Inventaire conservé durablement : contenu, prix, historique des prix et, si tu veux, tout le marché Steam | ✅ |
| 2.3.9 | La fenêtre ne se fige plus à l’ouverture du journal des modifications | ✅ |
| 2.4.0 | Historique de chaque objet de l’inventaire : combien vous en aviez, à quel prix et quand | ✅ |
| 2.4.1 | Il ne reste que deux noms : application de bureau et application mobile | ✅ |
| 2.4.2 | La fenêtre ne se fige plus pendant le chargement de l’inventaire ; le marché Steam dit ce qu’il attend | ✅ |
| 2.4.3 | Tous les réglages de cache de l’application sont triés au même endroit dans les paramètres | ✅ |
| 2.4.4 | Au choix, l’historique des prix de tous les objets du marché Steam, et des intervalles de mise à jour séparés pour tes objets et tout le marché | ✅ |
| 2.4.5 | Les succès d’un DLC manquant ne bloquent plus la session, et le programme montre quel DLC contient le reste et son prix | ✅ |
| 2.4.6 | Free Packages cherche les DLC gratuits de chaque jeu et les ajoute juste après lui | ✅ |
| 2.4.7 | Free Packages compte de nouveau juste : plus de paquets « pas encore chargés » qui sont déjà dans la liste | ✅ |
| 2.4.8 | Application mobile : le journal en mini-terminal | ✅ |
| 2.4.9 | Chasseur de classement : comparer les jeux payants seuls, heures en direct sur l'iPhone | ✅ |
| 2.5.0 | Application Android : entièrement refaite dans le style Pixel | ✅ |
| 2.5.1 | Panne d'internet : les jeux continuent, l'application compare ensuite avec Steam, et un panneau sur le téléphone montre le résultat | ✅ |
| 2.5.2 | L'app Android se met à jour elle-même, juste à côté des nouveautés ; l'app iPhone signale les nouvelles versions | ✅ |
| 2.5.3 | Moins de blocages : Free Packages, l'inventaire et les statistiques ne retiennent plus la fenêtre | ✅ |
| 2.5.4 | Rythme de déblocage d'après de vrais profils : plusieurs profils, aperçu et profil propre par jeu, nuits calmes | ✅ |
| 2.5.5 | Sauvegardes des jeux hors Steam, et copies plus sûres des sauvegardes dans le registre Windows | ✅ |
| 2.5.6 | Démarrage éclair : la fenêtre s'ouvre dès que l'aperçu est prêt, les autres pages suivent dans un moment calme | ✅ |
| 2.5.7 | Gérer les téléphones : liste de tous les téléphones associés, droits pour chacun (lecture seule, commande, admin), déconnexion individuelle | ✅ |
| 2.5.8 | Messagerie entre le PC et les téléphones : discussions à deux et en groupe, chiffrées de bout en bout | ✅ |
| 2.5.9 | Ensembles de succès avec barres et objectif propre ; le déblocage à la main ignore ce qui est hors de portée | ✅ |
| 2.6.0 | Messages vers Discord, Telegram, Home Assistant ou votre propre adresse, chacun avec son choix de messages et un bouton de test | ✅ |
| 2.6.1 | Une liste de suivi pour les objets du marché Steam, avec alerte de prix sur le PC et le téléphone | ✅ |
| 2.6.2 | Plus de plantage rare à l'ouverture ou à la fermeture de la fenêtre | ✅ |
| 2.6.3 | App iPhone : la messagerie fonctionne dans la démo et prévient quand le trousseau est fermé | ✅ |
| 2.6.4 | Affiche et signale les jeux gratuits chez Epic, GOG et Prime Gaming, avec date de fin et lien vers la boutique | ✅ |
| 2.6.5 | Échanger des cartes en double une contre une avec des amis | ✅ |
| 2.6.6 | Mode autodestruction : toute la bibliothèque en même temps | ✅ |
| 2.6.7 | Corrigé: Titres erronés dans les réglages | ✅ |
| 2.6.8 | Bilan de l’année avec une page Steam Replay : les chiffres de Steam à côté de ceux de l’app | ✅ |
| 2.6.9 | Corrigé: Mode autodestruction sur Mac | ✅ |
| 2.7.0 | Corrigé: Une seule entrée dans la barre des tâches et le menu Démarrer de Windows | ✅ |
| 2.7.1 | Corrigé: Le Setup n'abandonne plus à cause d'un programme déjà terminé | ✅ |
| 2.7.2 | Associer un téléphone de n'importe où, avec les données mobiles et un VPN actif | ✅ |
| 2.7.3 | L'iPhone affiche son propre nom, et les décimales choisies valent partout | ✅ |
| 2.7.4 | Le journal sur le téléphone est en direct et aussi long que vous voulez | ✅ |
| 2.7.5 | App Android : retour à une ancienne version, et un nouveau nom | ✅ |
| 2.7.6 | Temps de jeu total avec jusqu'à 20 décimales, réparti jusqu'à l'attoseconde | ✅ |
| 2.7.7 | Le bilan de l’année est maintenant aussi sur le téléphone | ✅ |
| 2.7.8 | Une extension de navigateur montre sur les pages Steam où en est un jeu ici | ✅ |
| 2.7.9 | Le PC reste éveillé pendant l'idle et peut s'endormir quand tout est fini | ✅ |
| 2.8.0 | Un dé choisit dans votre bibliothèque à quoi vous jouez aujourd'hui | ✅ |
| 2.8.1 | Un calendrier des sorties montre quand paraissent les jeux de votre liste de souhaits | ✅ |
| 2.8.2 | App mobile : Android 7.0 accède de nouveau à GitHub | ✅ |
| 2.8.3 | App mobile : Le journal ne s'interrompt plus pendant le chargement | ✅ |
| 2.8.4 | Chasseur de classement : comptes à rebours sobres, un deuxième objectif et le total en jours | ✅ |
| 2.8.5 | Cocher les pannes d'internet, les revoir plus tard et voir toutes les adresses IP | ✅ |
| 2.8.6 | Fil d'alerte : combien il manque, pourquoi, et comment réparer | ✅ |
| 2.8.7 | App mobile : Les téléphones Android affichent leur modèle | ✅ |
| 2.8.8 | Un téléphone peut en associer un autre | ✅ |
| 2.8.9 | Télécommande mobile : tout sur une page claire, avec un seul QR code | ✅ |
| 2.9.0 | App Android : démo sans PC, prête pour Google Play | ✅ |
| 2.9.1 | Assistant de configuration : les réglages les plus importants, étape par étape | ✅ |
| 2.9.2 | Chasseur de classement : chaque place suivante, même loin du top 100 | ✅ |
| 2.9.3 | App mobile : les valeurs longues n'écrasent plus le texte | ✅ |
| 2.9.4 | Liste des téléphones : de quand date la mise à jour de sécurité Android ? | ✅ |
| 2.9.5 | Messagerie : les mêmes réglages sur tous les appareils | ✅ |
| 2.9.6 | Notifications : un message au lieu de 29, et des réglages mieux rangés | ✅ |
| 2.9.7 | Les mêmes réglages sur tous les appareils, pas seulement dans la messagerie | ✅ |
| 2.9.8 | Les réglages du programme sur le téléphone | ✅ |
| 2.9.9 | App mobile : la démo ne se mélange plus avec votre vrai PC | ✅ |
| 3.0.0 | Interroger à nouveau Steam Ladder d'un geste, sur le téléphone et le PC | ✅ |
| 3.0.1 | Chasseur de classement : places et heures dans une seule liste, cartes de chiffres en haut | ✅ |
| 3.0.2 | Mode autodestruction : les jeux installés pour de vrai, et aucun téléphone ne peut le lancer | ✅ |
| 3.0.3 | Jeux gratuits et payants l'un après l'autre, et vous choisissez la première liste | ✅ |
| 3.0.4 | Toutes les cartes restantes d'une traite, avec un message dès qu'une carte arrive | ✅ |
| 3.0.5 | Des listes de même taille dans chaque mode, et seulement des lignes entières | ✅ |
| 3.0.6 | Un numéro pour chaque changement et une page d'aide et de contact | ✅ |
| 3.0.7 | Une petite fête quand votre temps de jeu total atteint un objectif, sur le PC et le téléphone | ✅ |
| 3.0.8 | Calculateur de rattrapage pour le classement du temps de jeu d'un jeu | ✅ |
| 3.0.9 | Ce que l'idle coûte en électricité | ✅ |
| 3.1.0 | Android : un widget pour l'écran d'accueil | ✅ |
| 3.1.1 | Dites à votre PC quoi faire : commandes vocales dans l'app mobile | ✅ |
| 3.1.2 | Comparer votre temps de jeu avec celui de vos amis Steam | ✅ |
| 3.1.3 | iPhone : le widget rattrape Android | ✅ |
| 3.1.4 | Les apps Android et iPhone au même niveau | ✅ |
| 3.1.5 | Réglages du téléphone réorganisés, identiques partout dès le départ | ✅ |
| 3.1.6 | Un bouton Enregistrer au lieu de tout changer aussitôt | ✅ |
| 3.1.7 | Le temps de jeu se compose de blocs, sur sa propre page | ✅ |
| 3.1.8 | Alertes de sécurité vérifiées et failles corrigées | ✅ |
| 3.1.9 | Corrections pour les plans de temps de jeu et les applis mobiles | ✅ |
| 3.2.0 | 100 % perdus : des jeux terminés qui ont reçu de nouveaux succès | ✅ |
| 3.2.1 | Comparer aussi son temps de jeu avec ses amis sur le téléphone | ✅ |
| 3.2.2 | Masquer certains jeux dans toutes les listes | ✅ |
| 3.2.3 | Extension de navigateur : prix et prix le plus bas dans le magasin | ✅ |
| 3.2.4 | Actualités et notes de patch de vos propres jeux | ✅ |
| 3.2.5 | Vendre tout l'inventaire à votre rythme | ✅ |
| 3.2.6 | Comparer vos succès avec ceux de vos amis Steam | ✅ |
| 3.2.7 | Acheter les cartes manquantes en un seul lot | ✅ |
| 3.2.8 | Corrections pour la vente, les amis, les actualités et les jeux masqués | ✅ |
| 3.2.9 | Invisible pour les amis | ✅ |
| 3.3.0 | Prix payés | ✅ |
| 3.3.1 | Veille des cartes | ✅ |
| 3.3.2 | Corrections pour la veille des cartes, l'arrêt et le changement de compte | ✅ |
| 3.3.3 | Prix souhaités pour votre liste de souhaits | ✅ |
| 3.3.4 | Les sauvegardes de jeu se copient toutes seules | ✅ |
| 3.3.5 | Votre niveau Steam et le chemin le moins cher pour monter | ✅ |
| 3.3.6 | Sauvegardes plus sûres, corrections pour les prix souhaités et le niveau Steam | ✅ |
| 3.3.7 | Le contrôle Steam remarque quand Steam change quelque chose | ✅ |
| 3.3.8 | Les captures d'écran se copient toutes seules dans ton dossier | ✅ |
| 3.3.9 | Copies de captures plus sûres et un contrôle de Steam plus discret | ✅ |
| 3.4.0 | Quels jeux peuvent partir quand un disque est plein | ✅ |
| 3.4.1 | Un journal de ce à quoi tu as vraiment joué | ✅ |
| 3.4.2 | « Faire de la place » et « Journal de jeu » disent la même chose, et rien ne part sans question | ✅ |
| 3.4.3 | Une vitrine avec vos succès les plus rares | ✅ |
| 3.4.4 | Venir à bout de la pile de la honte | ✅ |
| 3.4.5 | « Vitrine à trophées » se remplit sans le mode succès, et « Pile de la honte » connaît votre vrai rythme | ✅ |
| 3.4.6 | Les téléchargements de Steam en un coup d'œil | ✅ |
| 3.4.7 | Voir lesquels de vos jeux ne sont plus en vente | ✅ |
| 3.4.8 | L'idle revient toujours après un téléchargement, et « Tout arrêter » atteint chaque question à Steam | ✅ |
| 3.4.9 | Voir quels DLC manquent à tes jeux et combien ils coûtent | ✅ |
| 3.5.0 | Voir, modifier et récupérer les options de lancement de tous vos jeux | ✅ |
| 3.5.1 | Les options de lancement restent intactes, les mots de passe cachés, et aucun DLC ne manque | ✅ |
| 3.5.2 | Combien de personnes jouent à tes jeux en ce moment | ✅ |
| 3.5.3 | Voir les sauvegardes de ton Steam Cloud et les copier sur ton PC | ✅ |
| 3.5.4 | Le Steam Cloud est vraiment copié, et le nombre de joueurs sait ce qui est habituel | ✅ |
| 3.5.5 | Tes propres notes, évaluations et états pour chaque jeu | ✅ |
| 3.5.6 | Tes jeux d'autres boutiques, comparés à Steam | ✅ |
| 3.5.7 | Les notes ne sont jamais écrasées, et aucun lanceur ne perd ses jeux | ✅ |
| 3.5.8 | Des programmes qui démarrent et se ferment avec tes jeux | ✅ |
| 3.5.9 | Surveiller et sauvegarder tes mods du Workshop | ✅ |
| 3.6.0 | Chaque langue est un fichier à part | ✅ |
| 3.6.1 | La police de ton choix : 60 incluses, plus de 1 800 autres à la demande | ✅ |
| 3.6.2 | Les langues restent, les mods débranchés ne sont pas perdus, les programmes démarrent à coup sûr | ✅ |
| 3.6.3 | Cinq nouvelles langues : indonésien, vietnamien, thaï, bengali et ourdou | ✅ |
| 3.6.4 | Extension de navigateur : valeurs du marché sur les pages de Steam | ✅ |
| 3.6.5 | Les langues et les polices ne dépendent plus que de leurs dossiers | ✅ |
| 3.6.6 | Le dé à polices : une autre police toutes les quelques minutes, heures, jours, semaines ou mois | ✅ |
| 3.6.7 | Une soirée jeux avec vos amis Steam | ✅ |
| 3.6.8 | Les mises à jour silencieuses gardent le raccourci du bureau, un échec du Setup est signalé | ✅ |
| 3.6.9 | Trois dialectes : bavarois, bas allemand et suisse allemand | ✅ |
| 3.7.0 | La soirée jeux connaît les nouveaux amis, le navigateur patiente, un système en dialecte passe à l'allemand | ✅ |
| 3.7.1 | Toute l'app mobile en temps réel | ✅ |
| 3.7.2 | Les deux durées sur le téléphone : pour les jeux actuels et avec tous les paquets gratuits | ✅ |
| 3.7.3 | La connexion à Steam avec le téléphone fonctionne à nouveau, avec un avertissement avant la fin | ✅ |

## Communauté

[Code de conduite](CODE_OF_CONDUCT.md) · [Contribuer](CONTRIBUTING.md) · [Politique de sécurité](SECURITY.md) · [Signature du code](CODE_SIGNING.md) · [Accessibilité](ACCESSIBILITY.md) · [Assistance](SUPPORT.md) · [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/fr-Home)

## Avertissement

Ce projet est destiné uniquement à **votre propre** compte Steam. Faire tourner des jeux pour le temps de jeu et débloquer des succès peut aller à l'encontre de l'esprit de l'accord de souscription Steam et des règles de certains jeux. Ne l'utilisez jamais avec des jeux protégés par un anti-triche. Utilisation à vos risques et périls. Ce projet n'est pas affilié à Valve Corporation. Steam et le logo Steam sont des marques de Valve Corporation.

## Licence

[MIT](../../../LICENSE) – seul le texte anglais de la licence a valeur juridique.

Le programme Python prêt à l'emploi contient aussi PySide6 (LGPLv3) et PySide6-Fluent-Widgets (GPLv3) ; il est donc distribué selon les termes de la GPLv3. Le code source de ce dépôt reste sous MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
