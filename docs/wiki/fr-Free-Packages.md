# Free Packages 🎁

Steam offre régulièrement des jeux, DLC et outils gratuits (« licences gratuites »). Le programme les trouve et les ajoute à votre compte – comme un collectionneur qui ramasse chaque échantillon gratuit du magasin.

## Connexion

Pour récupérer, il faut une connexion au magasin Steam (cookies `sessionid` + `steamLoginSecure`).

1. Onglet 🎁 → **🌐 Connexion Steam**. Une petite fenêtre de navigateur (Edge/Chrome/Brave) s'ouvre.
2. Connectez-vous normalement (Steam Guard inclus). La fenêtre se ferme toute seule.
3. Sous Windows, les cookies sont stockés dans le **Gestionnaire d'identification Windows** (entrée `SteamIdleAutomation/FreePackagesCookies`), pas en clair. *Se souvenir de moi* les renouvelle toutes les 24 heures en arrière-plan.

## Recherche et filtres

- Types : jeux, démos (désactivées par défaut), DLC, logiciels, bandes-son, mods.
- Seulement avec succès (activé), seulement avec cartes, terme de recherche.
- **Seulement les offres** (`free_only_promos`) : uniquement les offres -100 % limitées, pas de free-to-play.
- **Seulement la liste de souhaits**, ignorer les apps ignorées, ignorer ce que vous possédez.
- Coller une liste de SubID depuis **SteamDB**.

## Vérifications avant récupération (3.0.5)

Le programme demande à Steam ce que vous possédez déjà, ce qui est dans votre liste de souhaits et d'ignorés, et saute les paquets que Steam refuserait de toute façon (DLC sans jeu de base, pas de page magasin). Économise du temps et des activations.

**DLC, bandes-son et mods (3.3.5) :** le jeu de base vient des données de la boutique Steam ou, pour les mods communautaires, de la page de la boutique. Steam refuse un tel paquet sans son jeu de base avec un HTTP 500 vide ; le programme vérifie alors la boutique, ignore le paquet définitivement (*needs the base game …*) et ne le compte pas comme signe de cooldown.

## La limite de Steam

Steam autorise environ **30 activations par 90 minutes** (fenêtre glissante). Le programme les compte lui-même (`free_window_limit` / `free_window_minutes`, réglables) et attend pendant la pause (91 minutes par défaut) au lieu de bombarder Steam.

## Erreurs expliquées

Chaque réponse de Steam (les 84 codes de résultat d'achat) est affichée en clair, groupée (limite, déjà possédé, blocage régional, …). **HTTP 403 avec une connexion valide** = ce paquet est bloqué, il est ignoré. Après 3 refus confirmés, un paquet est ignoré automatiquement (`free_max_item_rejections`). Clic droit › *Ignorer* / *Réessayer* à la main.

**Pas d'internet (3.3.1) :** si Steam est totalement injoignable, cela ne compte pas comme un refus. Le programme affiche *Pas d'internet*, attend le retour de la connexion puis réessaie le même paquet. Une coupure ne déclenche donc jamais de pause ni d'ignorance automatique.

## Pipeline automatique

Après récupération, en option : recharger la bibliothèque → débloquer les succès → accumuler le temps → recommencer (`pipeline_*`). Tout tourne en arrière-plan.

## Veilleur (3.1.2)

Vérifie toutes les N heures les nouvelles offres (`free_watch_hours`, 0 = désactivé) et les récupère (ou les signale seulement).

## Nettoyer les licences gratuites (3.1.3)

Liste les licences gratuites de votre compte avec type (jeu, démo, DLC, logiciel) et succès. Retirez celles dont vous ne voulez pas (ex. toutes les démos). **Les jeux avec succès sont protégés** par défaut.
