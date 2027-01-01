# Free Packages 🎁

Steam offre régulièrement des jeux, DLC et outils gratuits (« licences gratuites »). Le programme les trouve et les ajoute à votre compte – comme un collectionneur qui ramasse chaque échantillon gratuit du magasin.

## Connexion

Pour récupérer, il faut une connexion au magasin Steam (cookies `sessionid` + `steamLoginSecure`).

1. Onglet 🎁 → **🌐 Connexion Steam**. Une petite fenêtre de navigateur (Edge/Chrome/Brave) s'ouvre.
2. Connectez-vous normalement (Steam Guard inclus). La fenêtre se ferme toute seule.
3. Les cookies sont stockés dans `config.json`, chiffrés en AES-256-GCM sur chaque système (depuis 1.3.6 ; avant, Windows les gardait dans le Gestionnaire d'identification), jamais en clair. *Se souvenir de moi* les renouvelle toutes les 24 heures en arrière-plan.
4. **Depuis 1.2.7**, la connexion survit aussi aux mises à jour et redémarrages : si le programme démarre sans cookies, il les lit en arrière-plan dans le mini-navigateur (qui garde sa propre connexion Steam). Fermer la fenêtre de connexion compte comme *annulé*.
5. **Renouvelée à temps :** jusqu'à trois heures avant l'expiration de la connexion Steam, le programme en récupère une nouvelle en arrière-plan, sans interrompre Free Packages. Pour cela, coche une fois *Se souvenir de moi* en te connectant. La petite fenêtre du navigateur est désormais fermée proprement, la connexion est donc vraiment conservée. **Seul Free Packages attend :** si tu dois quand même te reconnecter, le temps de jeu et les succès continuent. Après la connexion, Free Packages reprend au même paquet. Aucun message ne bloque plus tout le programme. (2.0.0)

## Recherche et filtres

- Types : jeux, démos (désactivées par défaut), DLC, logiciels, bandes-son, mods.
- Seulement avec succès (activé), seulement avec cartes, terme de recherche.
- **Seulement les offres** (`free_only_promos`) : uniquement les offres -100 % limitées, pas de free-to-play.
- **Seulement la liste de souhaits**, ignorer les apps ignorées, ignorer ce que vous possédez.
- Coller une liste de SubID depuis **SteamDB**.

### Filtre fin pour Free Packages (1.5.1)

- **Filtrer par évaluation, tags et langue :** Free Packages peut être affiné par évaluation minimale (part d'avis positifs, nombre minimal d'avis), tags voulus et non voulus, et langues, au choix seulement avec doublage complet. Pour les DLC et démos sans avis propres, l'évaluation du jeu de base compte. Rien n'est jeté : assouplissez le filtre et les titres reviennent aussitôt.
- **Les playtests sont un type à part :** désactivé par défaut. Le programme rejoint directement les playtests ouverts ; pour les fermés, il ne demande l'accès que si vous l'autorisez. Ils ne comptent pas dans la limite d'activation de Steam.
- **La récupération fait une pause pendant que vous jouez :** quand un jeu que le programme n'a pas lancé est en cours, la récupération attend et reprend dès que vous le fermez, au choix après quelques minutes de plus. Activé par défaut.
- **Après la mise à jour :** le catalogue demande une fois à Steam les langues de tous les titres (environ 25 minutes en arrière-plan). Toutes les options sont dans `config.json` (`free_*`).

### Les nouveaux paquets gratuits en direct de Steam (1.8.4)

- **Quelques minutes au lieu de la prochaine recherche :** Steam tient une liste publique de tout ce qui change dans son magasin. Le programme la lit désormais toutes les cinq minutes, et un nouveau paquet gratuit passe en tête de la file dans Free Packages, avant les milliers qui attendent déjà. Jusqu'ici, il n'apparaissait qu'après une nouvelle recherche complète.
- **Sans connexion :** la liste est lue anonymement, sans votre compte, votre nom ni votre mot de passe. Seule la récupération demande votre connexion Steam, comme avant.
- **Gratuit, mais pas encore sorti :** ces paquets sont retenus et ajoutés dès leur sortie. Ce qui s'est passé pendant que le programme était fermé est rattrapé au démarrage suivant.
- **Le catalogue Steam reste frais lui aussi :** la même liste nomme chaque jeu, DLC et démo qui vient de changer. Si le catalogue Steam est activé, le programme les consulte dans le magasin et écrit les réponses directement dans le cache : prix, remise, date de sortie, évaluations, nouveaux titres. La mise à jour habituelle du catalogue continue pour ce que la liste de Steam ne couvre plus.
- **À vous de choisir :** neuf options dans le nouveau cadre *En direct de Steam* de Free Packages : à quelle fréquence, ce qui passe en tête, ce qui est signalé, si les trouvailles sont récupérées aussitôt même quand Free Packages est arrêté (désactivé par défaut), et combien de temps tout est retenu.

### Chaque jeu amène ses DLC gratuits (2.4.6)

- **Le jeu d’abord, ses DLC juste derrière :** à chaque jeu ajouté, le programme demande à Steam lesquels de ses DLC sont gratuits et les place ensuite dans la file. Le jeu de base est donc déjà là, et « nécessite le jeu de base » ne leur arrive plus.
- **Les jeux que vous avez déjà :** ils sont parcourus en arrière-plan, puis de nouveau après 14 jours. Les trouvailles figurent dans la liste avec leur nombre de succès. Tout ce qui est payant est écarté.
- **Gratuit, mais seulement via Steam :** certains DLC gratuits n’ont pas de paquet sur le web, seul Steam peut les ajouter. Ils restent parmi les ignorés, un clic droit les ouvre dans Steam, et le programme peut le faire seul sur demande.
- **À vous de choisir :** neuf options dans le nouveau bloc *DLC gratuits de vos jeux* : quels jeux, ce qui passe devant, ce qui est ajouté sans démarrer, les messages et la fréquence des vérifications.

### « 19 pas encore chargés » alors que tout était là (2.4.7)

- **Un compte juste :** Les paquets du flux en direct et les DLC gratuits étaient dans la liste, mais pas dans le nombre *chargés*. La page réclamait donc des paquets qu'aucun clic ne pouvait charger. Désormais, tout ce qui est dans la liste compte, et il ne manque quelque chose que tant que la recherche n'est vraiment pas terminée.
- ***Tout charger* répond :** Pendant l'ajout de paquets ou l'attente de Steam, un clic n'affichait rien du tout. Un court message donne maintenant le résultat.

### La fenêtre se figeait alors que seul l'arrière-plan travaillait (2.5.3)

- **Free Packages :** La page relisait sans cesse la longue liste de paquets de Steam dans la fenêtre même. Cela se fait maintenant en arrière-plan, et seulement quand Steam a modifié la liste.
- **Inventaire et statistiques :** Les prix après frais sont calculés une fois par prix au lieu d'une fois par ligne. Les statistiques sont comptées à côté de la fenêtre.
- **Aucun jeu perdu lors d'une mise à jour :** Si Windows ou un outil de nettoyage avait vidé le dossier temporaire, certains jeux ne pouvaient pas être transmis à la nouvelle version. Le dossier est maintenant simplement recréé.
- **Le journal nomme le coupable :** Si la fenêtre ne répond pas pendant plus de 1,5 seconde, le journal note aussi quelle autre partie du programme était occupée.

## Vérifications avant récupération (0.6.2)

Le programme demande à Steam ce que vous possédez déjà, ce qui est dans votre liste de souhaits et d'ignorés, et saute les paquets que Steam refuserait de toute façon (DLC sans jeu de base, pas de page magasin). Économise du temps et des activations.

**DLC, bandes-son et mods (0.9.2) :** le jeu de base vient des données de la boutique Steam ou, pour les mods communautaires, de la page de la boutique. Steam refuse un tel paquet sans son jeu de base avec un HTTP 500 vide ; le programme vérifie alors la boutique, ignore le paquet définitivement (*needs the base game …*) et ne le compte pas comme signe de cooldown.

**Depuis le catalogue** (1.2.0) : avec *Mettre en cache tout le catalogue Steam*, le jeu de base et le test payant/gratuit viennent d'abord du catalogue, et les applications gratuites du catalogue que vous ne possédez pas encore (0 € avec un paquet, free to play) sont ajoutées à la liste.

**Free Packages : jeux de base gratuits, jeux payants, bouton Réessayer (0.9.3):**

- **Jeu de base gratuit d'abord :** quand un DLC exige un jeu de base lui-même gratuit (free-to-play ou offert à -100 %), le programme ajoute d'abord le jeu de base puis le DLC, au lieu d'ignorer le DLC pour toujours. Certains free-to-play (p. ex. *Simutrans*) ne s'ajoutent que dans le client Steam – le DLC l'indique alors, et clic droit › *Ajouter le jeu de base dans Steam (client)* ouvre la fenêtre d'installation de Steam (fermez-la, le jeu reste dans la bibliothèque).
- **Les éléments ignorés reviennent d'eux-mêmes :** les DLC qui attendent un jeu de base repassent dans *Ouverts* dès que vous possédez le jeu de base.
- **Les jeux payants ne sont plus tentés :** la recherche « gratuit » de Steam liste aussi des jeux en week-end gratuit ou en essai (p. ex. *Battlefield 6* à 17,49 €). Ils sont désormais ignorés comme *Payant* avant même la recherche d'une licence.
- **Bouton Réessayer réparé :** *Réessayer les ignorés ▾* ouvre un menu : tous les paquets ignorés (sauf ceux déjà possédés et ignorés à la main) ou un type de motif, chacun avec son nombre. Avant, il ne reprenait que les paquets « refusés » et semblait ne rien faire. Les « payants » sont revérifiés après une semaine.

**Réessayer les succès protégés, vrai rechargement des Free Packages, surlignage (0.9.4):**

- **🔄 Recharger repart vraiment de zéro :** une petite fenêtre demande quoi effacer : cache de recherche (liste, total, nombre de succès), cache des détails d'app (prix, jeux de base), ignorés automatiques (payant, jeu de base manquant, pas de paquet gratuit …) et, si vous voulez, vos propres ignorés. Le choix est mémorisé. Les titres déjà ajoutés restent toujours. Les compteurs repartent de 0 pendant que tout le Store est parcouru. *⚡ Tout charger* garde tout et reprend seulement là où la dernière recherche s'est arrêtée.
- **Le surlignage disparaît :** un clic en dehors d'une liste (au-dessus, sur un bouton, dans une autre liste) ou sur une zone vide de la liste retire maintenant la ligne surlignée. Choisir une entrée du menu clic droit la garde.

**Compteurs pendant la recherche, fenêtres sur le bon écran (0.9.7) :**

- **Compteurs pendant la recherche :** *Chargés / Total* affiche le total de Steam avec un *~* tant que toutes les pages ne sont pas chargées (Steam ne fait que l'estimer), et *ouverts* ne compte que les titres déjà chargés – le même nombre que l'onglet *Ouverts*, p. ex. *10 530 ouverts · ~13 104 pas encore chargés*. Avant, les titres pas encore chargés comptaient comme ouverts (23 634 au lieu de 10 530). La ligne de progression indique *Chargés : 11 600 / ~24 704*.
- **Les fenêtres s'ouvrent sur le bon écran :** les fenêtres supplémentaires (fenêtre Recharger, historique, nettoyage des licences …) et les messages s'ouvrent centrés sur la fenêtre du programme, sur le même écran. Avant, Windows les plaçait en haut à gauche de l'écran principal – avec le programme en plein écran sur un second écran, on aurait dit un plantage.

**Une raison claire au lieu de « pas de SubID gratuit » (0.9.8) :**

- **Des raisons claires au lieu de « pas de SubID gratuit » :** quand une page du magasin n'offre rien à ajouter, la liste dit maintenant pourquoi : *payant (17,49€, -75%)* pour les jeux seulement en promo ou en week-end gratuit, *Accès anticipé sans option d'achat – n'est plus vendu aux nouveaux joueurs*, *retiré de la vente*, *pas encore sorti (bientôt disponible)*, *free-to-play uniquement via le client Steam* ou *pas d'option d'achat sur la page – retiré ou non vendu dans ta région*. Les titres payants vont dans le groupe *payant* et sont revérifiés après une semaine.
- Les entrées ignorées auparavant gardent leur ancien texte jusqu'à ce que tu utilises *Réessayer les ignorés*.

**Accès anticipé, playtests fermés, Steam décide de la limite (1.0.0) :**

- **L'accès anticipé est reconnu :** la 0.9.8 écrivait encore « pas de SubID gratuit » pour Idle Medieval Tavern. La raison : chaque page du magasin Steam contient une règle de style qui mentionne la zone d'achat, même quand la page n'en a pas, et la vérification la prenait pour une. Seule une vraie zone d'achat compte désormais, la liste affiche donc *Accès anticipé sans option d'achat – n'est plus vendu aux nouveaux joueurs*. Quand `/api/appdetails` ne sait rien d'une app (jeux retirés), la page du magasin elle-même est lue au lieu de « pas de page magasin pour ton compte ».
- **Playtests fermés :** Gridiron, NightSpawn et pages similaires ne proposent que *Demander l'accès* – la liste affiche maintenant *playtest fermé – uniquement via « Demander l'accès » sur la page du magasin*.
- **Steam décide de la limite, pas notre compteur :** notre compteur (environ 30 par 90 minutes) ne fait qu'estimer la limite de Steam ; les ajouts manuels et l'autre app peuvent le faire avancer trop vite (il affichait 32/30 alors que l'ajout manuel marchait encore). Quand il dit « plein », le paquet suivant est quand même essayé : si Steam l'accepte, c'est Steam qui décide ensuite jusqu'à ce qu'il signale lui-même la limite – seulement alors le cooldown commence.

**Ordre d’ajout = ordre de la liste (1.0.3) :**

- **Le haut visible passe en premier :** avec *recherche Store : les plus récents* et la liste triée par succès, l’app prenait les titres les plus récents (souvent sans nombre de succès connu, donc loin en bas) pendant que le haut de la liste ne bougeait pas. Elle prend maintenant les paquets exactement dans l’ordre affiché : le premier titre est vérifié, ajouté et quitte *En attente*, puis le suivant remonte.

**Page de connexion alors que connecté = limite d’activations (1.0.5) :**

- **Fini les faux « session expirée » :** après environ 30 paquets en quelques minutes, Steam renvoyait les suivants vers sa page de connexion, alors que la connexion était valide (la vérification disait *connecté* à chaque fois). L’app y voyait une session expirée, la renouvelait encore et encore puis réclamait de nouveaux cookies. Désormais elle vérifie la connexion : connecté mais renvoyé vers la page de connexion = limite d’activations de Steam, le délai d’attente normal démarre et la session n’est pas touchée.

## La limite de Steam

Steam autorise environ **30 activations par 90 minutes** (fenêtre glissante). Le programme les compte lui-même (`free_window_limit` / `free_window_minutes`, réglables) et attend pendant la pause (91 minutes par défaut) au lieu de bombarder Steam.

## Erreurs expliquées

Chaque réponse de Steam (les 84 codes de résultat d'achat) est affichée en clair, groupée (limite, déjà possédé, blocage régional, …). **HTTP 403 avec une connexion valide** = ce paquet est bloqué, il est ignoré. Si un paquet est refusé, d’autres pris au hasard décident (`free_random_checks`, 2 par défaut) : si l’un passe, le paquet refusé est ignoré, sinon le programme fait une pause. Clic droit › *Ignorer* / *Réessayer* à la main.

**Pas d'internet (0.8.9) :** si Steam est totalement injoignable, cela ne compte pas comme un refus. Le programme affiche *Pas d'internet*, attend le retour de la connexion puis réessaie le même paquet. Une coupure ne déclenche donc jamais de pause ni d'ignorance automatique.

## Ajout de paquets uniquement (depuis 1.0.5)

*Démarrer* ajoute seulement des paquets. Avec la boucle continue (`pipeline_loop`) activée, les paquets suivants sont récupérés automatiquement après l’attente. Succès et Temps de jeu se lancent séparément dans leurs propres onglets ; l’ancienne chaîne automatique (recharger la bibliothèque → succès → temps de jeu) a été supprimée en 1.0.5.

## Veilleur (0.6.9)

Vérifie toutes les N heures les nouvelles offres (`free_watch_hours`, 0 = désactivé) et les récupère (ou les signale seulement).

## Nettoyer les licences gratuites (0.7.0)

Liste les licences gratuites de votre compte avec type (jeu, démo, DLC, logiciel) et succès. Retirez celles dont vous ne voulez pas (ex. toutes les démos). **Les jeux avec succès sont protégés** par défaut.

**Pourquoi Free Packages affichait soudain ~29 000 entrées au lieu de ~24 700 ?** Jusqu'à 1.4.4, le catalogue Steam complet ajoutait environ 4 600 jeux annoncés mais non sortis (*Bientôt disponible*) que Steam dit gratuits. Aucune démo. Depuis 1.4.5 ils restent dans le cache et n'apparaissent qu'à leur sortie.

## Jeux gratuits d'autres boutiques (2.6.4)

Regarde ce qu'Epic, GOG et Prime Gaming offrent et vous prévient. Aucune connexion à ces boutiques n'est nécessaire et rien n'est récupéré à votre place : le bouton ouvre la page de la boutique, le reste vous revient. Prime exige un abonnement Amazon Prime payant, et Amazon n'indique pas de date de fin.

- **Une liste pour trois boutiques :** *Paquets gratuits → Epic, GOG, Prime* montre ce qu'Epic, GOG et Prime Gaming offrent en ce moment, jusqu'à quand, et ce qui est annoncé. Un clic ouvre la page de la boutique.
- **Prévient à temps :** les nouveaux jeux gratuits sont signalés sur le PC, sur le téléphone et, si vous le souhaitez, sur Discord et autres. Sous « Avancé », ajoutez un rappel avant la fin et les jeux annoncés. Ce que vous cochez n'est plus jamais mentionné.
- **Ni connexion ni récupération :** l'application lit seulement des pages publiques. Récupérer le jeu reste votre affaire ; c'est l'ami qui crie « pizza gratuite » sans vous la livrer.
- **Honnête pour Prime :** Amazon n'indique que le jour de début, jamais la fin ; la liste affiche donc « fin non indiquée ». Les jeux Prime exigent un abonnement Amazon Prime payant.
