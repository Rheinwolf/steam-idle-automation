# Données et confidentialité

## Où sont mes données ?

Par défaut dans **`Documents/Steam Idle Automation`** – partagé par toutes les versions. *Réglages → Dossier de données* permet de passer à : à côté du programme (portable), le dossier de données d'application du système, ou tout dossier de votre choix. Les fichiers existants sont copiés, rien n'est supprimé.

## Fichiers

| Fichier | Contenu |
|---|---|
| `config.json` | tous les réglages |
| `done.json` / `achievements_done.json` | jeux terminés (pour arrêter et reprendre) |
| `claimed_free.json` | paquets gratuits récupérés et ignorés, compteur d'activations |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | caches des données du magasin Steam ; `free_cache.json` et `appdetails_cache.json` sont enregistrés lisibles, une entrée par ligne (3.3.8) |
| `steam_catalog.json` (3.6.2) | tous les caches, dans leur propre dossier (par défaut `<dossier de données>\cache`, modifiable dans les paramètres) ; nouveau en 3.6.2 : `steam_catalog.json` = chaque application Steam avec son nombre de succès |
| `steam_cache.db` (3.7.4) | tous les caches dans un fichier SQLite du dossier de cache (catalogue, vérification du profil, recherche Free Packages, détails boutique, prix, tags, types de licence) ; les caches JSON ci-dessus sont repris une fois puis supprimés. *Paramètres → Gestion des caches* : actualiser, supprimer, exporter en JSON, mémoire uniquement |
| `store_pictures.db` (4.5.7) | Images des jeux (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (4.5.7) | Liste des jeux, Famille Steam, Liste de souhaits, Inventaire, Prix du marché, Stock du bot d'échange, Dernières versions des mods |
| `ping_history` / `steam_cache.db` (4.7.2) | Historique des pings. Le temps que le téléphone et le PC ont mis à se répondre. L'app mobile l'affiche. Il n'existe qu'ici : « Actualiser » ne change rien et le supprimer est définitif. |
| `net_history` / `steam_cache.db` (5.2.3) | Pannes d'internet : début, fin, durée et résultat de la comparaison avec Steam. Elles n'existent qu'ici, les supprimer est donc définitif. |
| `store_pictures.db` (4.1.7) | Images de toute la boutique Steam, seulement si vous les avez activées |
| `family.json` (4.1.2) | Famille Steam : membres, jeux partagés, dernières parties |
| `changelog_cache` / `steam_cache.db` (4.5.6) | Journal des modifications, chargé depuis GitHub |
| `steam_packages` / `steam_cache.db` (4.6.2) | Catalogue des packages: tous les packages de Steam : nom, prix, contenu, même hors du magasin. Actualiser demande les prix et les changements et ne supprime rien. |
| `price_history` / `steam_cache.db` (4.7.6) | Historiques de prix: ce que les objets coûtaient et ce que valait ton inventaire. Actualiser les marque comme anciens, Steam est redemandé à la prochaine consultation ; rien n'est perdu. |
| `inventory_log` / `steam_cache.db` (4.7.8) | Historique de l'inventaire: Combien vous aviez de chaque objet et quand, avec les prix. Il n'existe qu'ici : « Actualiser » ne change rien et la suppression est définitive. |
| `market_catalog` / `steam_cache.db` (4.7.6) | Marché Steam: chaque objet du marché Steam avec prix et offres. Actualiser parcourt à nouveau le marché et ne supprime rien. |
| `market_history.db` (4.8.2) | Historiques des prix du marché: Ce que chaque objet du marché Steam coûtait auparavant, dans un fichier à part (market_history.db). Actualiser continue de charger ce qui manque. |
| `card_swaps` / `steam_cache.db` (5.0.3) | Votre liste d'amis et les cartes des personnes avec qui vous avez comparé. |
| `market_watch.json` (4.9.9) | Liste de suivi / Alerte de prix |
| `own_games.json` (4.1.5) | vos propres jeux des dernières minutes, pour que le programme suivant ne les prenne pas pour un autre appareil |
| `eta_stats.json` | ce que l'estimation du temps a appris |
| `window_python.json` | où se trouvait la fenêtre la dernière fois (écran, position, taille, agrandie/plein écran) |
| `first_seen.json` | première apparition d'un jeu (protection remboursement) |
| `own_prices.json` | vos propres prix (cible prix par heure) |
| `own_times.json` (4.0.7) | vos propres temps de jeu pour finir un jeu |
| `rank_hunter.json` (4.3.8) | temps de jeu total mesuré et dernière réponse de Steam Ladder |
| `free_watch.json`, `wishlist_alerts.json` | mémoire du veilleur et de l'alerte promo |
| `release_calendar.json` (5.1.9) | dates du calendrier des sorties, annonces déjà faites, jeux en sourdine |
| `free_live.json` (4.2.7) | trouvailles en direct et paquets gratuits pas encore sortis (liste des changements de Steam) |
| `phone_push.json` (4.3.1) | messages push en attente, compteur du jour et heure de l'alarme hors ligne |
| `morning_report.json` (4.3.9) | Image de votre bibliothèque pour le rapport du matin, et le dernier rapport |
| `messenger.json`, `messenger_post.json` (4.9.6) | Messagerie: clés et discussions de ce PC, chiffrées, et lettres scellées qui attendent encore leur destinataire |
| `rgb_restore.json` (4.5.2) | L'ancien éclairage du PC, pour pouvoir le rétablir ; présent seulement tant que le programme le pilote |
| `steam_login_profile/phone_login.json` (4.4.6) | Connexion à Steam avec le téléphone: Conserver cette connexion chiffrée et la renouveler automatiquement |
| `keys_redeemed.json` | clés activées, **masquées** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | certificat de la télécommande mobile |
| `steam_idle.log` (+ parties) | fichier journal |
| `self_destruct_….log` (5.0.4) | Mode autodestruction : journaux de plantage, un par lancement |
| `self_destruct_backup/` (5.0.4) | Mode autodestruction : copies des réglages, listes et bases de données d’avant les trois derniers lancements |
| `accounts/` (4.0.2) | listes et réglages des comptes non utilisés, un dossier par compte, secrets chiffrés ; `steam_backup/` contient les sauvegardes des réglages de Steam. Le paquet de transfert ne contient que les données de connexion du compte utilisé |
| `version_backups/`, `version_back_*.json` (4.6.3) | Retour à une ancienne version: Copier réglages et listes avant un retour en arrière |
| `screenshots/` (4.0.6) | sauvegardes des captures supprimées (`shots_backup_dir` change le dossier). Les noms des éléments du Workshop sont demandés à Steam sans ton compte et mis en cache |
| `control_….json` (3.9.8) | comment la ligne de commande trouve le programme en cours (port et clé à usage unique, lisible par vous seul, supprimé à la fermeture) |
| `savegames/`, `collections_backup/` | sauvegardes |
| `location.json` (par utilisateur) | dossier de données actif |

## Fichiers lisibles et triés (3.6.0)

Tous les fichiers JSON sont enregistrés lisibles, une entrée par ligne, triées de A à Z et de 0 à l'infini (AppID par valeur : 9, 10, 100). Une nouvelle entrée, par exemple un jeu nouvellement vérifié, est rangée à sa place au lieu d'aller à la fin. Les listes dont l'ordre compte (règles de collections, résultats de recherche, historiques) gardent leur ordre. Le fichier journal n'est pas modifié.

## Enregistrement sûr et récupération (3.4.5)

- Chaque fichier est d'abord écrit dans un fichier temporaire au nom unique, vérifié, puis seulement remplacé. Un plantage, une coupure de courant ou un disque plein laissent la version précédente intacte.
- Avant chaque enregistrement, la dernière bonne version est conservée sous `<fichier>.bak` (une copie par fichier). Si un fichier est endommagé au démarrage, le programme le restaure automatiquement depuis `.bak`, garde l'abîmé sous `<fichier>.corrupt` et vous prévient.
- Si l'enregistrement échoue (disque plein, pas de droits d'écriture), un message clair s'affiche – ce n'est jamais présenté comme enregistré.

## Ce qui va où

- Le programme ne parle **qu'à** Steam (magasin, communauté, Web API) et – si vous l'utilisez – à IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder et GitHub (vérification des mises à jour).
- Si vous choisissez le push pour les mises à jour (4.2.8), aussi à ntfy.sh : il voit votre adresse IP et la version du programme. Il ne reçoit rien d'autre du programme.
- Pas de télémétrie, pas de compte chez nous, pas de cloud.
- Télécommande mobile : téléphone ↔ PC directement, chiffré.
- Télécommande en déplacement (4.5.9, seulement si vous la configurez) : des messages scellés passent par votre propre compte Cloudflare. Cloudflare voit les adresses internet, l'heure et la taille, mais pas le contenu.
- Internet et adresses IP (5.2.3): Demande à Cloudflare de quelle adresse vient ce PC, uniquement quand on regarde l'aperçu sur le PC ou le téléphone. Rien d'autre n'est envoyé.
- Notifications – directement depuis l'application du téléphone (4.7.5): Les notifications sont facultatives. L'app demande elle-même les nouveautés à votre PC. Seulement si vous placez une clé push d'Apple dans votre propre boîte aux lettres Cloudflare, celle-ci garde l'adresse push de cet iPhone et Apple remet un court message général, sans noms de jeux. L'app séparée ntfy est un autre moyen, avec ses propres règles.
- Messagerie (4.9.6): Chaque message est scellé sur l'appareil de l'expéditeur et ne s'ouvre que chez le destinataire (HPKE avec X25519 et AES-256, signé avec Ed25519). Ni Cloudflare ni, entre deux téléphones, le PC au milieu ne peuvent le lire. Le PC voit qui écrit à qui, quand, et à peu près combien. Cloudflare voit seulement que quelque chose passe.
- Messages vers Discord, Telegram, Home Assistant ou votre propre adresse (4.9.8, seulement si vous les configurez) : le message part directement de votre PC. Discord et Telegram peuvent le lire et voient votre adresse IP. Les noms de jeux peuvent être omis.
- Jeux gratuits chez Epic, GOG et Prime Gaming (5.0.2, désactivable) : l'application lit des pages publiques d'Epic, de GOG et d'Amazon, sans connexion ni cookies. Les boutiques voient votre adresse IP ; Epic et GOG reçoivent aussi les deux lettres de votre pays.
- Steam Replay (5.0.6, désactivable) : à l’ouverture du bilan de l’année, l’app demande votre Replay à Steam, avec votre connexion Steam ou votre clé Web API. La demande ne va qu’à Steam et rien de la réponse n’est enregistré.

## Secrets

- **Mot de passe Steam :** jamais nécessaire, jamais stocké.
- **Tous les autres secrets** (clé API, appairage du téléphone, clé IA, clé IsThereAnyDeal/SteamGridDB, connexion Steam mémorisée) : dans `config.json`, chiffrés en AES-256-GCM (`sia1:…`). La clé maîtresse est dans le coffre du système (Windows DPAPI, trousseau macOS, Secret Service Linux) ou, à défaut, dans un fichier de clé lisible par vous seul (`master_key.json`). Le journal masque automatiquement clés, cookies et codes.
- **Nouveau PC ou compte (3.7.9) :** *Paramètres → Chiffrement & transfert → Créer un paquet de transfert*, choisissez un mot de passe, copiez le dossier de données et le paquet, puis *Importer un paquet de transfert* sur le nouveau PC.
- Ne partagez ni `config.json` ni des captures d'écran des paramètres.

## Tout supprimer

Désinstallez le programme, puis supprimez `Documents/Steam Idle Automation` et le dossier de la clé maîtresse : Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (plus l'entrée de trousseau `SteamIdleAutomation`), Linux `~/.config/SteamIdleAutomation`.

## Regarder dans steam_cache.db (3.7.4)

`steam_cache.db` est un fichier SQLite ordinaire que tout visualiseur SQLite peut ouvrir. Le logiciel gratuit [DB Browser for SQLite](https://sqlitebrowser.org) convient bien :

1. Installez DB Browser for SQLite et choisissez *Fichier → Ouvrir une base de données en lecture seule…*, puis `steam_cache.db` dans votre dossier de cache (*Paramètres → Dossier de cache → Ouvrir*). La lecture seule est sans risque pendant que l'application tourne.
2. Onglet *Parcourir les données*, table `docs` : `doc` est le cache (par exemple `steam_catalog`), `key` l'entrée (souvent un AppID), `value` l'entrée en JSON. Tapez dans la ligne de filtre au-dessus d'une colonne pour chercher, par exemple `steam_catalog` sous `doc` et `620` sous `key`.
3. La table `doc_info` indique quand chaque cache a changé pour la dernière fois, la table `meta` la version du format et l'heure de la dernière actualisation de chaque cache.
4. L'onglet *Exécuter le SQL* répond aux questions, par exemple `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Vous préférez un simple fichier ? *Paramètres → Gestion des caches → Exporter en JSON* écrit le cache choisi dans `<dossier de cache>\export\<cache>.json`. Ne modifiez pas la base pendant que l'application tourne.
