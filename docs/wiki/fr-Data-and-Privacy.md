# Données et confidentialité

## Où sont mes données ?

Par défaut dans **`Documents/Steam Idle Automation`** – partagé par toutes les versions. *Réglages → Dossier de données* permet de passer à : à côté du programme (portable), le dossier de données d'application du système, ou tout dossier de votre choix. Les fichiers existants sont copiés, rien n'est supprimé.

## Fichiers

| Fichier | Contenu |
|---|---|
| `config.json` | tous les réglages |
| `done.json` / `achievements_done.json` | jeux terminés (pour arrêter et reprendre) |
| `claimed_free.json` | paquets gratuits récupérés et ignorés, compteur d'activations |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | caches des données du magasin Steam ; `free_cache.json` et `appdetails_cache.json` sont enregistrés lisibles, une entrée par ligne (0.9.5) |
| `steam_catalog.json` (1.1.9) | tous les caches, dans leur propre dossier (par défaut `<dossier de données>\cache`, modifiable dans les paramètres) ; nouveau en 1.1.9 : `steam_catalog.json` = chaque application Steam avec son nombre de succès |
| `steam_cache.db` (1.3.1) | tous les caches dans un fichier SQLite du dossier de cache (catalogue, vérification du profil, recherche Free Packages, détails boutique, prix, tags, types de licence) ; les caches JSON ci-dessus sont repris une fois puis supprimés. *Paramètres → Gestion des caches* : actualiser, supprimer, exporter en JSON, mémoire uniquement |
| `store_pictures.db` (2.1.4) | Images des jeux (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | Liste des jeux, Famille Steam, Liste de souhaits, Inventaire, Prix du marché, Stock du bot d'échange, Dernières versions des mods |
| `ping_history` / `steam_cache.db` (2.3.3) | Historique des pings. Le temps que le téléphone et le PC ont mis à se répondre. L'app mobile l'affiche. Il n'existe qu'ici : « Actualiser » ne change rien et le supprimer est définitif. |
| `net_history` / `steam_cache.db` (2.8.5) | Pannes d'internet : début, fin, durée et résultat de la comparaison avec Steam. Elles n'existent qu'ici, les supprimer est donc définitif. |
| `store_pictures.db` (1.7.4) | Images de toute la boutique Steam, seulement si vous les avez activées |
| `family.json` (1.6.9) | Famille Steam : membres, jeux partagés, dernières parties |
| `changelog_cache` / `steam_cache.db` (2.1.3) | Journal des modifications, chargé depuis GitHub |
| `steam_packages` / `steam_cache.db` (2.1.9) | Catalogue des packages: tous les packages de Steam : nom, prix, contenu, même hors du magasin. Actualiser demande les prix et les changements et ne supprime rien. |
| `price_history` / `steam_cache.db` (2.3.8) | Historiques de prix: ce que les objets coûtaient et ce que valait ton inventaire. Actualiser les marque comme anciens, Steam est redemandé à la prochaine consultation ; rien n'est perdu. |
| `inventory_log` / `steam_cache.db` (2.4.0) | Historique de l'inventaire: Combien vous aviez de chaque objet et quand, avec les prix. Il n'existe qu'ici : « Actualiser » ne change rien et la suppression est définitive. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Marché Steam: chaque objet du marché Steam avec prix et offres. Actualiser parcourt à nouveau le marché et ne supprime rien. |
| `market_history.db` (2.4.4) | Historiques des prix du marché: Ce que chaque objet du marché Steam coûtait auparavant, dans un fichier à part (market_history.db). Actualiser continue de charger ce qui manque. |
| `card_swaps` / `steam_cache.db` (2.6.5) | Votre liste d'amis et les cartes des personnes avec qui vous avez comparé. |
| `friend_hours` / `steam_cache.db` (3.1.2) | Votre liste d'amis et les heures de vos amis dans leurs jeux, telles que Steam les montre à tout le monde. Les noms et les heures de vos amis vont alors de ce PC au téléphone, toujours par la ligne chiffrée. Le téléphone n'en enregistre rien. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | Combien de succès vos amis ont dans leurs jeux, tels que Steam les montre à tout le monde. Les noms de vos amis et leurs succès vont alors de ce PC au téléphone, toujours par la ligne chiffrée. Steam montre de toute façon les deux à tout le monde, et le téléphone n'en enregistre rien. |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | Vos groupes enregistrés pour la soirée jeux : un nom et les SteamID des amis qui en font partie, et qui était coché en dernier. Ce que la boutique dit d'un jeu est gardé quelques heures. Tout reste sur ce PC. Les noms de tes amis et leurs jeux vont alors de ce PC au téléphone, toujours par la ligne chiffrée. Steam montre de toute façon les deux à tout le monde, et le téléphone n'en enregistre rien. |
| `purchases.json` (3.3.0) | Vos achats Steam : jour, nom, prix et numéro de la transaction, et le jeu que vous avez choisi pour un nom. Aucune donnée de paiement. Cela reste sur ce PC. |
| `card_watch.json` (3.3.1) | Pour chaque compte Steam : la dernière vérification des cartes, les jeux qui en avaient encore et ceux que vous avez arrêtés à la main. Cela reste sur ce PC. |
| `wish_prices.json` (3.3.3) | Pour chaque compte Steam : vos prix souhaités, les prix les plus bas des jeux de votre liste et les offres déjà annoncées. Cela reste sur ce PC. |
| `steam_level.json` (3.3.5) | Pour chaque compte Steam : votre niveau, vos XP jour après jour et le nombre de vos badges. Il reste sur ce PC. |
| `steam_check.json` (3.3.7) | Ce qu'est devenue chaque question à Steam, la durée de la réponse, quand elle était bonne pour la dernière fois et pour quel compte Steam. Jamais le contenu des réponses. Il reste sur ce PC. |
| `shot_guard.json` (3.3.8) | Quelles captures ont été copiées, sous quels noms, et le dossier de chaque jeu. Aucune image. Cela reste sur ce PC. |
| `room_guard.json` (3.4.0) | Quels disques ont été signalés comme presque pleins, et quand. Cela reste sur ce PC. |
| `play_diary.json` (3.4.1) | À quels jeux tu as joué toi-même, de quand à quand. Cela reste sur ce PC ; les téléphones associés peuvent le consulter, sauf si tu le désactives. |
| `trophies.json` (3.4.3) | Vos succès débloqués avec leur nom et leur rareté, une liste par compte Steam. Elle reste sur ce PC ; les téléphones associés peuvent la voir tant que vous ne le désactivez pas. |
| `shame_pile.json` (3.4.4) | Les états que vous avez fixés et la hauteur de la pile chaque jour, par compte Steam. Le fichier reste sur ce PC ; les téléphones associés peuvent voir la pile sauf si vous le désactivez. |
| `gone_games.json` (3.4.7) | Ce que le magasin de Steam a dit en dernier de chacun de vos jeux, depuis quand un jeu a disparu et les derniers changements, par compte Steam. Le fichier reste sur ce PC ; les téléphones associés peuvent voir la liste sauf si vous le désactivez. |
| `addons.json` (3.4.9) | Les DLC de tes jeux, leurs derniers prix connus, ceux que tu possèdes et ceux qui sont nouveaux, par compte Steam. Tout reste sur ce PC ; les téléphones associés peuvent voir les listes, sauf si tu le désactives. |
| `launch_options.json` (3.5.0) | Les options de lancement de Steam telles que le programme les a lues en dernier, ce qui attend d'être écrit et les modifications de l'année passée, par compte Steam. Le dossier `launch_backups` à côté contient des copies du fichier de Steam d'avant chaque écriture. Les deux peuvent contenir des mots de passe si vous en avez mis dans une option. Ils restent sur ce PC. |
| `players_now.json` (3.5.2) | Combien de personnes jouaient à chacun de tes jeux : le dernier nombre, le meilleur de chaque jour, le maximum vu et les messages correspondants. Steam n'est interrogé que sur le numéro d'un jeu, jamais avec ton compte. |
| `cloud_saves.json` (3.5.3) | Lesquels de tes jeux ont des fichiers dans le Steam Cloud, combien et de quelle taille, et lesquels ont été copiés et quand. Les copies elles-mêmes sont dans le dossier que tu as choisi. Le programme interroge la page de Steam avec ta connexion web, et personne d'autre ne l'apprend. |
| `jotter.json` (3.5.5) | Ce que tu as écrit sur chaque jeu, ton évaluation, s'il est épinglé et quand tu l'as modifié. Des notes supprimées, il ne reste que l'heure, pour qu'une ancienne copie ne les ramène pas. Rien de tout cela ne va à Steam ni ailleurs. |
| `other_shops.json` (3.5.6) | Les jeux des autres boutiques tels qu'ils ont été lus la dernière fois : nom, boutique, installé ou non, tes heures là-bas et les correspondances déjà signalées. Aucun dossier et aucun identifiant. Rien de cela ne va à Steam, aux boutiques ou ailleurs. |
| `companions.json` (3.5.8) | Les programmes que tu as ajoutés : nom, fichier, options de lancement, dossier, jeux et ce qui se passe à la fin, plus l'historique des démarrages et des fermetures. Reste sur ce PC ; les téléphones ne reçoivent que les noms et les états. |
| `mod_watch.json` (3.5.9) | Tes mods du Workshop : numéro, nom, jeu, taille, dernière modification, depuis quand un mod a disparu et lesquels ont une copie. Reste sur ce PC ; Steam ne reçoit que les numéros des mods. Les copies se trouvent dans le dossier que tu as choisi. |
| `languages/` (3.6.0) | Les langues récupérées plus tard. Le programme les charge depuis GitHub. Tu peux aussi y mettre tes propres fichiers de langue, les mises à jour n'y touchent pas (3.6.5). |
| `downloads.json` (3.4.6) | Les jeux que Steam a téléchargés, avec taille, durée et vitesse, pendant un an sauf autre choix de votre part. Le fichier reste sur ce PC ; les téléphones associés peuvent le consulter sauf si vous le désactivez. |
| `friend_status.json` (3.2.9) | Votre statut Steam d'avant la session, pour chaque compte Steam, afin qu'il revienne même après un plantage. Il reste sur ce PC. |
| `card_buy` / `steam_cache.db` (3.2.7) | Vos badges, leurs cartes et le prix des cartes manquantes sur le marché. |
| `game_news` / `steam_cache.db` (3.2.4) | titres et premiers mots des derniers articles sur vos jeux. Une fois vidé, il se remplit tout seul ; les marques de lecture et les étoiles restent. |
| `market_watch.json` (2.6.1) | Liste de suivi / Alerte de prix |
| `own_games.json` (1.7.2) | vos propres jeux des dernières minutes, pour que le programme suivant ne les prenne pas pour un autre appareil |
| `eta_stats.json` | ce que l'estimation du temps a appris |
| `window_python.json` | où se trouvait la fenêtre la dernière fois (écran, position, taille, agrandie/plein écran) |
| `first_seen.json` | première apparition d'un jeu (protection remboursement) |
| `own_prices.json` | vos propres prix (cible prix par heure) |
| `own_times.json` (1.6.4) | vos propres temps de jeu pour finir un jeu |
| `rank_hunter.json` (1.9.5) | temps de jeu total mesuré et dernière réponse de Steam Ladder; votre place à chaque consultation (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | mémoire du veilleur et de l'alerte promo |
| `release_calendar.json` (2.8.1) | dates du calendrier des sorties, annonces déjà faites, jeux en sourdine |
| `news_marks.json` (3.2.4) | Actualités de vos jeux: les articles que vous avez lus, les jeux avec une étoile et les jeux masqués |
| `perfect_games.json` (3.2.0) | jeux à 100 % avec leur nombre de succès, et ceux qui les ont perdus |
| `free_live.json` (1.8.4) | trouvailles en direct et paquets gratuits pas encore sortis (liste des changements de Steam) |
| `phone_push.json` (1.8.8) | messages push en attente, compteur du jour et heure de l'alarme hors ligne |
| `morning_report.json` (1.9.6) | Image de votre bibliothèque pour le rapport du matin, et le dernier rapport |
| `messenger.json`, `messenger_post.json` (2.5.8) | Messagerie: clés et discussions de ce PC, chiffrées, et lettres scellées qui attendent encore leur destinataire |
| `rgb_restore.json` (2.0.9) | L'ancien éclairage du PC, pour pouvoir le rétablir ; présent seulement tant que le programme le pilote |
| `steam_login_profile/phone_login.json` (2.0.3) | Connexion à Steam avec le téléphone: Conserver cette connexion chiffrée et la renouveler automatiquement |
| `keys_redeemed.json` | clés activées, **masquées** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | certificat de la télécommande mobile |
| `steam_idle.log` (+ parties) | fichier journal |
| `self_destruct_….log` (2.6.6) | Mode autodestruction : journaux de plantage, un par lancement |
| `self_destruct_backup/` (2.6.6) | Mode autodestruction : copies des réglages, listes et bases de données d’avant les trois derniers lancements |
| `accounts/` (1.5.9) | listes et réglages des comptes non utilisés, un dossier par compte, secrets chiffrés ; `steam_backup/` contient les sauvegardes des réglages de Steam. Le paquet de transfert ne contient que les données de connexion du compte utilisé |
| `version_backups/`, `version_back_*.json` (2.2.0) | Retour à une ancienne version: Copier réglages et listes avant un retour en arrière |
| `screenshots/` (1.6.3) | sauvegardes des captures supprimées (`shots_backup_dir` change le dossier). Les noms des éléments du Workshop sont demandés à Steam sans ton compte et mis en cache |
| `control_….json` (1.5.5) | comment la ligne de commande trouve le programme en cours (port et clé à usage unique, lisible par vous seul, supprimé à la fermeture) |
| `savegames/`, `collections_backup/` | sauvegardes, y compris les automatiques (3.3.4) |
| `location.json` (par utilisateur) | dossier de données actif |

## Fichiers lisibles et triés (1.1.7)

Tous les fichiers JSON sont enregistrés lisibles, une entrée par ligne, triées de A à Z et de 0 à l'infini (AppID par valeur : 9, 10, 100). Une nouvelle entrée, par exemple un jeu nouvellement vérifié, est rangée à sa place au lieu d'aller à la fin. Les listes dont l'ordre compte (règles de collections, résultats de recherche, historiques) gardent leur ordre. Le fichier journal n'est pas modifié.

## Enregistrement sûr et récupération (1.0.2)

- Chaque fichier est d'abord écrit dans un fichier temporaire au nom unique, vérifié, puis seulement remplacé. Un plantage, une coupure de courant ou un disque plein laissent la version précédente intacte.
- Avant chaque enregistrement, la dernière bonne version est conservée sous `<fichier>.bak` (une copie par fichier). Si un fichier est endommagé au démarrage, le programme le restaure automatiquement depuis `.bak`, garde l'abîmé sous `<fichier>.corrupt` et vous prévient.
- Si l'enregistrement échoue (disque plein, pas de droits d'écriture), un message clair s'affiche – ce n'est jamais présenté comme enregistré.

## Ce qui va où

- Le programme ne parle **qu'à** Steam (magasin, communauté, Web API) et – si vous l'utilisez – à IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder et GitHub (vérification des mises à jour).
- Si vous choisissez le push pour les mises à jour (1.8.5), aussi à ntfy.sh : il voit votre adresse IP et la version du programme. Il ne reçoit rien d'autre du programme.
- Pas de télémétrie, pas de compte chez nous, pas de cloud.
- Télécommande mobile : téléphone ↔ PC directement, chiffré.
- Télécommande en déplacement (2.1.6, seulement si vous la configurez) : des messages scellés passent par votre propre compte Cloudflare. Cloudflare voit les adresses internet, l'heure et la taille, mais pas le contenu.
- Internet et adresses IP (2.8.5): Demande à Cloudflare de quelle adresse vient ce PC, uniquement quand on regarde l'aperçu sur le PC ou le téléphone. Rien d'autre n'est envoyé.
- Notifications – directement depuis l'application du téléphone (2.3.7): Les notifications sont facultatives. L'app demande elle-même les nouveautés à votre PC. Seulement si vous placez une clé push d'Apple dans votre propre boîte aux lettres Cloudflare, celle-ci garde l'adresse push de cet iPhone et Apple remet un court message général, sans noms de jeux. L'app séparée ntfy est un autre moyen, avec ses propres règles.
- Messagerie (2.5.8): Chaque message est scellé sur l'appareil de l'expéditeur et ne s'ouvre que chez le destinataire (HPKE avec X25519 et AES-256, signé avec Ed25519). Ni Cloudflare ni, entre deux téléphones, le PC au milieu ne peuvent le lire. Le PC voit qui écrit à qui, quand, et à peu près combien. Cloudflare voit seulement que quelque chose passe.
- Les réglages du programme sur le téléphone (2.9.8): **Encore réservé au PC :** les tableaux, les connexions, les boutons, l'apparence et quelques points qui pourraient vous bloquer l'accès. Les mots de passe et les clés ne voyagent jamais, le téléphone voit seulement s'il y en a un. La suite viendra peu à peu.
- Messagerie (2.9.5): Avec les mêmes réglages partout, les appareils participants s'échangent leurs réglages, scellés comme chaque message. Aucun ne participe sans votre accord sur l'appareil même. Un participant peut aussi modifier les réglages des autres, par exemple quand les anciens messages sont supprimés.
- Messages vers Discord, Telegram, Home Assistant ou votre propre adresse (2.6.0, seulement si vous les configurez) : le message part directement de votre PC. Discord et Telegram peuvent le lire et voient votre adresse IP. Les noms de jeux peuvent être omis.
- Jeux gratuits chez Epic, GOG et Prime Gaming (2.6.4, désactivable) : l'application lit des pages publiques d'Epic, de GOG et d'Amazon, sans connexion ni cookies. Les boutiques voient votre adresse IP ; Epic et GOG reçoivent aussi les deux lettres de votre pays.
- Steam Replay (2.6.8, désactivable) : à l’ouverture du bilan de l’année, l’app demande votre Replay à Steam, avec votre connexion Steam ou votre clé Web API. La demande ne va qu’à Steam et rien de la réponse n’est enregistré.
- Charger une police (3.6.1) : c'est seulement quand tu appuies sur « Charger » que le programme va chercher le fichier chez Google (fonts.gstatic.com, et fonts.google.com s'il a déménagé). Google voit alors ton adresse IP et de quelle police il s'agit. Sans ce clic, personne n'est interrogé.

## Secrets

- **Mot de passe Steam :** jamais nécessaire, jamais stocké.
- **Tous les autres secrets** (clé API, appairage du téléphone, clé IA, clé IsThereAnyDeal/SteamGridDB, connexion Steam mémorisée) : dans `config.json`, chiffrés en AES-256-GCM (`sia1:…`). La clé maîtresse est dans le coffre du système (Windows DPAPI, trousseau macOS, Secret Service Linux) ou, à défaut, dans un fichier de clé lisible par vous seul (`master_key.json`). Le journal masque automatiquement clés, cookies et codes.
- **Nouveau PC ou compte (1.3.6) :** *Paramètres → Chiffrement & transfert → Créer un paquet de transfert*, choisissez un mot de passe, copiez le dossier de données et le paquet, puis *Importer un paquet de transfert* sur le nouveau PC.
- Ne partagez ni `config.json` ni des captures d'écran des paramètres.

## Tout supprimer

Désinstallez le programme, puis supprimez `Documents/Steam Idle Automation` et le dossier de la clé maîtresse : Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (plus l'entrée de trousseau `SteamIdleAutomation`), Linux `~/.config/SteamIdleAutomation`.

## Regarder dans steam_cache.db (1.3.1)

`steam_cache.db` est un fichier SQLite ordinaire que tout visualiseur SQLite peut ouvrir. Le logiciel gratuit [DB Browser for SQLite](https://sqlitebrowser.org) convient bien :

1. Installez DB Browser for SQLite et choisissez *Fichier → Ouvrir une base de données en lecture seule…*, puis `steam_cache.db` dans votre dossier de cache (*Paramètres → Dossier de cache → Ouvrir*). La lecture seule est sans risque pendant que l'application tourne.
2. Onglet *Parcourir les données*, table `docs` : `doc` est le cache (par exemple `steam_catalog`), `key` l'entrée (souvent un AppID), `value` l'entrée en JSON. Tapez dans la ligne de filtre au-dessus d'une colonne pour chercher, par exemple `steam_catalog` sous `doc` et `620` sous `key`.
3. La table `doc_info` indique quand chaque cache a changé pour la dernière fois, la table `meta` la version du format et l'heure de la dernière actualisation de chaque cache.
4. L'onglet *Exécuter le SQL* répond aux questions, par exemple `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Vous préférez un simple fichier ? *Paramètres → Gestion des caches → Exporter en JSON* écrit le cache choisi dans `<dossier de cache>\export\<cache>.json`. Ne modifiez pas la base pendant que l'application tourne.
