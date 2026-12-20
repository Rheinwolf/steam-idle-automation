# Steam Idle Automation

> 🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · **Français** · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md)

> ℹ️ Ceci est une traduction. La version anglaise fait foi.

Une boîte à outils tout-en-un avec interface graphique pour **votre propre** bibliothèque Steam : elle accumule du temps de jeu, débloque les succès à votre rythme (facultatif, désactivé par défaut), récupère les paquets Steam gratuits et propose de nombreux autres outils Steam – sans réellement lancer de jeu, sans terminal et sans modifier de fichiers de configuration à la main. Elle existe en deux programmes indépendants – Python/Tkinter (Windows, macOS Apple Silicon et Linux) et Flutter/Dart (Windows) – plus une télécommande mobile facultative (Android/iOS).

> ✅ **Version actuelle ([GitHub Releases](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)) – Windows x64, macOS Apple Silicon (ARM64), Linux x86_64 & Linux ARM64.** Paquets prêts à l'emploi pour les 4 plateformes (Windows `.exe`, macOS ARM64 `.dmg`, Linux `.tar.gz` + `.deb`), analyse locale/API, temps de jeu, succès (7 ordres), Free Packages avec mini-navigateur et dossier partagé `Documents/Steam Idle Automation`.

## Deux programmes indépendants

Steam Idle Automation existe sous forme de **deux programmes indépendants** que vous pouvez installer, utiliser et mettre à jour séparément – ou côte à côte :

| | 🐍 **Python/Tkinter** | 🎯 **Flutter/Dart** |
|---|---|---|
| Nom | Steam Idle Automation vX.X (Python/Tkinter) | Steam Idle Automation vX.X (Flutter/Dart) |
| Windows | `…-Python-Tkinter-Setup.exe` / `…-Python-Tkinter-Portable.exe` | `…-Flutter-Dart-Setup.exe` / `…-Flutter-Dart-Portable.exe` / `…-Flutter-Dart-Portable.zip` |
| macOS / Linux | `…-Python-Tkinter-macos-arm64.dmg` / `-Portable.zip`, `…-Python-Tkinter-linux-….tar.gz/.deb/-Portable.AppImage` | – |
| Journal | [CHANGELOG-Python.md](CHANGELOG-Python.md) | [CHANGELOG-Flutter.md](CHANGELOG-Flutter.md) |

**🧩 Les deux d'un coup (Windows) :** `…-Combo-Setup.exe` est UN seul Setup pour les deux programmes. Il installe ou met à jour chacun exactement comme son propre Setup – nom, dossier, raccourci, désinstalleur et vérification des mises à jour séparés. Décochez celui que vous ne voulez pas. Relancez-le plus tard pour mettre les deux à jour.

**🎒 Portable sous Linux & Mac :** `…-Python-Tkinter-linux-x86_64-Portable.AppImage` (ou `-arm64-`) est UN seul fichier – rendez-le exécutable (`chmod +x`, ou *Propriétés → Autoriser l'exécution*) puis double-cliquez, rien à installer. Sur Mac, décompressez `…-Python-Tkinter-macos-arm64-Portable.zip` et lancez `SteamIdleAutomation.app` (la première fois : clic droit → **Ouvrir**, car elle n'est pas signée par Apple).

Chaque version contient les deux programmes avec un numéro de version commun. Chaque programme cherche lui-même ses mises à jour, n'affiche que ses propres changements et ne télécharge que son propre Setup. Les paramètres et la progression (`Documents/Steam Idle Automation`) sont partagés.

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

## 📱 Télécommande mobile (nouveau dans 3.0.0)

Pilotez les deux programmes depuis le navigateur de votre téléphone – sans App Store, sans compte, sans cloud.

1. **Sur le PC :** *Paramètres → Télécommande mobile → Activer*. Un QR code et un code d'appairage de 8 caractères s'affichent.
2. **Sur le téléphone (même Wi-Fi) :** scannez le QR code avec l'appareil photo. Au premier lancement, Windows pose une question sur le pare-feu – cliquez sur *Autoriser l'accès*.
3. **Comme une app :** iPhone : *Partager → Sur l'écran d'accueil* ; Android : *Installer l'application*.

Vous obtenez la vue d'ensemble avec progression et temps restant, démarrer/arrêter ⏱ Temps de jeu, 🏆 Succès et 🎁 Free Packages, les listes avec recherche, les jeux individuels d'un tap, le nombre de jeux en parallèle, le journal et des notifications (jeu à l'objectif, paquets ajoutés, exécution terminée).

- **En déplacement :** installez [Tailscale](https://tailscale.com/) sur le PC et le téléphone et utilisez l'adresse marquée *Tailscale* (100.x.x.x).
- **Sécurité :** désactivé par défaut. Chaque requête exige le code d'appairage, 10 codes faux bloquent l'adresse pendant une minute, *Nouveau code* déconnecte tous les téléphones. Les succès ne démarrent qu'après confirmation sur le téléphone.
- **Chiffrement (nouveau en 3.2.1) :** la connexion passe en HTTPS avec un certificat créé par le PC ; l'app vérifie son empreinte depuis le QR code, personne ne peut donc écouter ni se faire passer pour le PC. *Nouveau certificat* : *jamais*, *à chaque démarrage* ou *tous les X jours/semaines* – les téléphones appairés le reprennent seuls. Un navigateur avertit une fois par certificat (auto-signé) ; c'est normal.
- **Développeurs :** l'API pour une future app native est décrite dans [docs/REMOTE_API.md](../../REMOTE_API.md).

### 📱 Application mobile pour Android et iPhone (nouveau en 3.0.8)

Une vraie app au lieu de la page web – les mêmes fonctions, plus un scanner QR, plusieurs PC et des notifications en arrière-plan. Un seul code Flutter pour les deux téléphones (`mobile/`) ; chaque version la livre avec le même numéro que les programmes PC.

- **Android :** télécharge `SteamIdleAutomation-vX.Y.Z-Android.apk` depuis la version, ouvre-le et autorise une fois *Installer des applis inconnues*. Les mises à jour s'installent par-dessus l'ancienne version.
- **iPhone :** télécharge `SteamIdleAutomation-vX.Y.Z-iOS-unsigned.ipa` et installe-le avec [Sideloadly](https://sideloadly.io/) et ton propre identifiant Apple (gratuit). Apple laisse tourner ces apps 7 jours ; Sideloadly les renouvelle automatiquement tant qu'il tourne sur le PC.
- **Appairer :** sur le PC active *Paramètres → Télécommande mobile*, dans l'app touche *Ajouter un PC → Scanner le code QR*.

## 🤖 Assistants IA (MCP) (nouveau dans 3.5.3)

Interrogez une IA au lieu de parcourir des listes : *« Où en est ma bibliothèque ? »*, *« Quels sont les 10 jeux presque terminés ? »*, *« Pourquoi Free Packages est-il en pause ? »*, *« Comment marche l'objectif de prix ? »* – et, si vous l'autorisez, *« Arrête le temps de jeu »*.

Le programme parle **MCP** (Model Context Protocol), le standard ouvert que comprennent Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio et bien d'autres. Une seule interface pour toutes les IA – aucune n'a besoin de la sienne.

1. *Paramètres → Assistants IA (MCP) → Autoriser les assistants IA.*
2. Cliquez sur **Connecter Claude Desktop** – ou **Autres applis IA…**, choisissez votre appli et copiez le texte affiché.
3. Quittez complètement l'appli d'IA et relancez-la. Demandez : *« Où en est Steam Idle Automation ? »*

- **Toujours (lecture seule) :** état des trois modes avec temps restant · recherche dans les grandes listes (des milliers de jeux) par nom, état, progression, heures ou succès restants · statistiques d'une liste · trouver un jeu partout · le journal (secrets filtrés) · les événements (fin d'un cycle, objectif atteint, paquets ajoutés) · ce manuel en 17 langues.
- **Seulement avec *Autoriser le contrôle* :** démarrer/arrêter Temps de jeu, Succès et Free Packages · recharger la bibliothèque · jeux en parallèle · démarrer/arrêter un jeu. Les succès demandent en plus votre *oui* dans le chat : l'IA doit d'abord demander.
- **Désactivé par défaut.** Le contrôle est un second interrupteur séparé (demande une confirmation).
- N'écoute que sur **127.0.0.1** – rien sur votre réseau ni sur Internet ne peut l'atteindre.
- Ne divulgue jamais la clé Steam Web API, les cookies de connexion, le code du téléphone ni son secret. Les lignes du journal sont filtrées.
- 📖 [Wiki: Assistants IA (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/fr-AI-Assistants) · [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md) · [Claude Skill](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-skill)


## Feuille de route

| Version | Contenu | Statut |
|---|---|---|
| 0.1.0 | Structure du projet, licence, documentation, traductions | ✅ |
| 0.2.0 | Processus d'arrière-plan (`steam_api64.dll` via `ctypes`, plusieurs versions du SDK, succès optionnels) | ✅ |
| 0.3.0 | Interface Tkinter, chargement de la bibliothèque, filtres, file d'attente, fichier de progression, `start.bat` | ✅ |
| 0.4.0 | Interface sombre moderne avec vue d'ensemble en direct : jeux en cours, temps restant, barres de progression | ✅ |
| 0.5.0 | Temps de jeu cible : chaque jeu tourne juste au-delà de la cible, les plus courts d'abord | ✅ |
| 0.6.0 | Mode « Succès uniquement » : débloquer les succès sans accumuler de temps de jeu | ✅ |
| 0.7.0 | Bibliothèque complète : licences gratuites, applis/outils installés, AppID perso, filtres, progression globale | ✅ |
| 0.8.0 | Bibliothèque Steam locale complète (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), détection auto de `steam_api64.dll`, `.exe` portable et installateur | ✅ |
| 0.9.0 | Cadence des succès (max. par jeu et délai en sec.) et dossier de données partagé sélectionnable (`Documents\Steam Idle Automation`) | ✅ |
| 0.10.0 | Vue d'ensemble complète des succès (`débloqués / total`, barres de progression, jeux ouverts et terminés, mises à jour en direct) | ✅ |
| 0.11.0 | Limite de jeux simultanés dédiée aux succès (par défaut 1), indépendante du temps de jeu | ✅ |
| 0.12.0 | Clé API optionnelle (mode Steam local immédiat + comparatif avantages/inconvénients, mode hybride avec clé) | ✅ |
| 0.13.0 | Nettoyage automatique des résidus Steam (`shadercache` vides et registre des jeux non installés), info-bulle UI et redémarrage Steam en un clic | ✅ |
| 0.14.0 | **🎁 Free Packages & Pipeline auto :** recherche détaillée et filtres (TOUS / sans démos / succès / import SteamDB) → ajout (boucle 50/h en arrière-plan) → rechargement → succès → temps de jeu | ✅ |
| 0.15.0 | **🎁 Vue en direct Free Packages et tri par plus de succès :** tableau 6 colonnes en direct avec détails, `🏆 Plus de succès d'abord`, correctif CookieJar, test de session et détection fiable du cooldown | ✅ |
| 0.16.0 | **🎁 Free Packages dans Vue d'ensemble, Paramètres épurés et test auto de cooldown :** Vue compacte dans Vue d'ensemble (`⏱` / `🏆` / `🎁`), session et pipeline déplacés dans Paramètres, test auto toutes les 60 s et reprise depuis le début sans perte | ✅ |
| 0.17.0 | **Pool partagé de 32 emplacements, démarrage/arrêt indépendants, mode `0 = désactivé` / infini et flux en direct de TOUS les Free Packages + cache :** Exécution indépendante Temps de jeu / Succès / Free Packages avec alerte `32/32`, case Succès retirée d'Extras et cache `free_cache.json` sans limite `x/50` | ✅ |
| 0.18.0 | **ETA adaptative dans les 3 modes (`eta_stats.json`) :** Durée restante et date/heure de fin pour Temps de jeu, Succès et Free Packages (apprend le rythme réel sur plusieurs jours et devient toujours plus précise) + ETA de scan | ✅ |
| 0.19.0 | **Tableaux virtualisés complets (`VirtualTable`, 60 FPS pour 66 000+ lignes) :** Limite de 450 lignes supprimée – tous les Free Packages défilables avec colonne `#` et plage en direct + tableau bibliothèque virtualisé et cache `packageinfo.vdf` | ✅ |
| 0.20.0 | **Actualisation auto (démarrage & direct) + Mode Veille :** Recharge toujours au démarrage, actualise périodiquement (3 min par défaut) et dès que Free Packages ajoute des jeux, puis reste en **⏸ Veille** jusqu’à l’arrêt manuel | ✅ |
| 0.21.0 | **Scanner Free Packages résilient à 100 % :** Reprise automatique `HTTP 429` avec compte à rebours & cadence adaptative, plus réessais auto sur `5xx` / `IncompleteRead` / pages vides pour scanner 10 000–66 000+ paquets sans coupure | ✅ |
| 0.22.0 | **Surlignage + Double-clic page Steam, Correctif UTF-8 worker & Scan 100 % :** Clic surligne la ligne, double-clic ouvre Steam ; crash `cp1252` corrigé ; pagination déterministe `Released_DESC` sans doublons + alerte session non bloquante | ✅ |
| 0.23.0 | **Mini-navigateur de connexion Steam & renouvellement auto 24 h (`steam_login.py`) :** Bouton `🌐 Steam Login` capturant `sessionid` + `steamLoginSecure` sans F12 + renouvellement silencieux 24 h en arrière-plan | ✅ |
| 0.23.1 | **Correctif Edge Windows 11 pour Mini-Navigateur :** Résout l’annulation précoce (`--edge-skip-compat-layer-relaunch`), suivi CDP, fermeture propre `Browser.close` sans orphelins et redirection vers l’accueil Steam | ✅ |
| 0.24.0 | **Journal de débogage continu (`debug_log.py`) :** 3 niveaux (**Désactivé** / **Important uniquement** / **Tout** incl. `worker --debug`, HTTP/CDP/pool/crashs) dans un `steam_idle.log` continu avec lignes vides à chaque redémarrage, masquage des secrets et barre rapide **📜 Journal** | ✅ |
| 0.25.0 | **Ignorer auto après 3 rejets hors cooldown et fenêtre « Ignorés ↗ » cliquable :** Ignore automatiquement les paquets bloqués/régionaux après 3 rejets confirmés (sondes rotatives), enregistre les motifs dans `claimed_free.json` et rend **`X ignorés ↗`** cliquable sous **Ajoutés** (filtre, recherche, lien Steam & **↻ Réessayer**) | ✅ |
| 0.25.1 | **Barres de défilement toujours visibles et plus grandes :** Hauteur minimale de 10 % (`virtual_table.py`) même sur 25 000–100 000+ lignes, style bleu acier permanent de ~19 px avec stries, sans rognage et barre fixe dans **📜 Journal** | ✅ |
| 0.26.0 | **Menu contextuel pour ignorer manuellement :** Clic droit sur une ligne de **🎁 Free Packages** pour ignorer/annuler, ouvrir Steam ou copier l’ID — actif en direct même pendant un cooldown et affiché sous **👤 Ignoré manuellement** dans **`X ignorés ↗`** | ✅ |
| 0.26.1 | **Test aléatoire sur tout le catalogue contre les blocs de 3+ paquets bloqués :** Avant un cooldown après 3 `HTTP 500`, teste jusqu’à 2 nouveaux paquets au hasard dans toute la liste (aucun blocage même avec 10+ jeux restreints à la suite ; sondes aléatoires) | ✅ |
| 1.0.0 | Finitions et manuel complet | ✅ |

## Communauté

[Code de conduite](CODE_OF_CONDUCT.md) · [Contribuer](CONTRIBUTING.md) · [Politique de sécurité](SECURITY.md) · [Accessibilité](ACCESSIBILITY.md) · [Assistance](SUPPORT.md) · [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/fr-Home)

## Avertissement

Ce projet est destiné uniquement à **votre propre** compte Steam. Faire tourner des jeux pour le temps de jeu et débloquer des succès peut aller à l'encontre de l'esprit de l'accord de souscription Steam et des règles de certains jeux. Ne l'utilisez jamais avec des jeux protégés par un anti-triche. Utilisation à vos risques et périls. Ce projet n'est pas affilié à Valve Corporation. Steam et le logo Steam sont des marques de Valve Corporation.

## Licence

[MIT](../../../LICENSE) – seul le texte anglais de la licence a valeur juridique.
