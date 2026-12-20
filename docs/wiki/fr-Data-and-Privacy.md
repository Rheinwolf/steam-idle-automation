# Données et confidentialité

## Où sont mes données ?

Par défaut dans **`Documents/Steam Idle Automation`** – partagé par les deux programmes et toutes les versions. *Réglages → Dossier de données* permet de passer à : à côté du programme (portable), le dossier de données d'application du système, ou tout dossier de votre choix. Les fichiers existants sont copiés, rien n'est supprimé.

## Fichiers

| Fichier | Contenu |
|---|---|
| `config.json` | tous les réglages |
| `done.json` / `achievements_done.json` | jeux terminés (pour arrêter et reprendre) |
| `claimed_free.json` | paquets gratuits récupérés et ignorés, compteur d'activations |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | caches des données du magasin Steam ; `free_cache.json` et `appdetails_cache.json` sont enregistrés lisibles, une entrée par ligne (3.3.8) |
| `steam_catalog.json` (3.6.2) | tous les caches, dans leur propre dossier (par défaut `<dossier de données>\cache`, modifiable dans les paramètres) ; nouveau en 3.6.2 : `steam_catalog.json` = chaque application Steam avec son nombre de succès |
| `eta_stats.json` | ce que l'estimation du temps a appris |
| `window_python.json`, `window_flutter.json` | où se trouvait la fenêtre la dernière fois (écran, position, taille, agrandie/plein écran) |
| `first_seen.json` | première apparition d'un jeu (protection remboursement) |
| `own_prices.json` | vos propres prix (cible prix par heure) |
| `free_watch.json`, `wishlist_alerts.json` | mémoire du veilleur et de l'alerte promo |
| `keys_redeemed.json` | clés activées, **masquées** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | certificat de la télécommande mobile |
| `steam_idle.log` (+ parties) | fichier journal |
| `savegames/`, `collections_backup/` | sauvegardes |
| `location.json` (par utilisateur) | dossier de données actif |

## Fichiers lisibles et triés (3.6.0)

Tous les fichiers JSON sont enregistrés lisibles, une entrée par ligne, triées de A à Z et de 0 à l'infini (AppID par valeur : 9, 10, 100). Une nouvelle entrée, par exemple un jeu nouvellement vérifié, est rangée à sa place au lieu d'aller à la fin. Les listes dont l'ordre compte (règles de collections, résultats de recherche, historiques) gardent leur ordre. Le fichier journal n'est pas modifié.

## Enregistrement sûr et récupération (3.4.5)

- Chaque fichier est d'abord écrit dans un fichier temporaire au nom unique, vérifié, puis seulement remplacé. Un plantage, une coupure de courant ou un disque plein laissent la version précédente intacte.
- Avant chaque enregistrement, la dernière bonne version est conservée sous `<fichier>.bak` (une copie par fichier). Si un fichier est endommagé au démarrage, le programme le restaure automatiquement depuis `.bak`, garde l'abîmé sous `<fichier>.corrupt` et vous prévient.
- Les deux programmes peuvent tourner en même temps : un enregistrement n'écrit que les réglages réellement modifiés et conserve les modifications de l'autre programme (pour le même réglage, le dernier enregistrement l'emporte). Les listes de jeux terminés sont fusionnées, rien ne se perd.
- Si l'enregistrement échoue (disque plein, pas de droits d'écriture), un message clair s'affiche – ce n'est jamais présenté comme enregistré.

## Ce qui va où

- Le programme ne parle **qu'à** Steam (magasin, communauté, Web API) et – si vous l'utilisez – à IsThereAnyDeal et GitHub (vérification des mises à jour).
- Pas de télémétrie, pas de compte chez nous, pas de cloud.
- Télécommande mobile : téléphone ↔ PC directement, chiffré.

## Secrets

- **Mot de passe Steam :** jamais nécessaire, jamais stocké.
- **Cookies du magasin :** sous Windows dans le Gestionnaire d'identification ; ailleurs dans `config.json` seulement si *Se souvenir de moi* est activé.
- **Clé API :** dans `config.json`. Le journal masque automatiquement clés, cookies et codes.
- Ne partagez pas `config.json` ni de captures des réglages.

## Tout supprimer

Désinstallez le programme, puis supprimez `Documents/Steam Idle Automation`. Sous Windows, retirez l'entrée `SteamIdleAutomation/FreePackagesCookies` du Gestionnaire d'identification.
