# Temps de jeu ⏱

## Le temps de jeu se compose de blocs, sur sa propre page (3.1.7)

Un plan se compose de blocs qui passent l'un après l'autre. Chaque bloc dit quels jeux, combien de temps et dans quel ordre.

- **Quels jeux ?** Tous les jeux / Jeux payants / Jeux gratuits
- **Combien de temps ?** Fixe : jusqu'à … heures par jeu / Au hasard : à chaque jeu ses heures, de … à … / Chaque jeu … heures, quoi qu'il ait déjà / Jusqu'à un prix par heure assez bas / Prix par heure, fixe pour les jeux sans prix / Le temps qu'il faut pour finir le jeu / Quelques minutes, pour qu'aucun ne reste « jamais joué » / Jusqu'à ce que j'arrête
- **Et ensuite ?** Bloc suivant seulement quand tout est fini / Le bloc suivant prend tout de suite les places libres

- **Des blocs au lieu d'une longue liste de réglages :** ce qui tourne, combien de temps et dans quel ordre se règle maintenant sur la page Temps de jeu elle-même. Un plan se compose de blocs qui passent l'un après l'autre, par exemple : d'abord les jeux payants jusqu'à 36 à 384 heures, puis tous les jeux gratuits jusqu'à 10 heures. Vous pouvez garder plusieurs plans et passer de l'un à l'autre.
- **Des heures au hasard qui ont l'air vraies :** chaque jeu reçoit son propre objectif entre deux nombres que vous choisissez, de 1 minute à 1 million d'heures. Un petit réseau de neurones qui a appris de vrais temps de jeu le tire au sort : la plupart des jeux restent près du bas, quelques-uns deviennent des favoris. Il connaît aussi le temps de jeu habituel de 4 623 jeux. Tout est dans le programme, rien n'est demandé sur Internet.
- **Nouvel ordre :** le plus avancé d'abord, en pour cent de l'objectif.
- **Vos réglages suivent tout seuls :** le premier démarrage en fait un plan qui se comporte comme avant. L'ancien fichier reste à côté sous le nom `config.before-plans.json`. Chaque compte Steam a ses propres dés.
- **Android et iPhone :** les mêmes blocs s'ouvrent depuis la page Temps de jeu de l'application.

## Masquer certains jeux dans toutes les listes (3.2.2)

- **Hors de vue :** faites un clic droit sur un jeu et choisissez « Masquer le jeu ». Il disparaît des listes, et pendant quelques secondes un clic le ramène. Une ligne sous la liste indique combien de jeux sont masqués et ouvre une page où vous en masquez ou affichez plusieurs à la fois.
- **Il continue à tourner :** un jeu masqué tourne et compte toujours dans les totaux. C'est la différence avec la liste d'exclusion, qui arrête un jeu mais continue à l'afficher.
- **À vous de choisir :** masquer seulement à certains endroits (temps de jeu et succès ; statistiques, rapports et outils ; sauvegardes, captures d'écran et Workshop ; téléphone, voix et IA), afficher un jeu masqué tant qu'il tourne, laisser les jeux masqués tout à fait tranquilles ou les retirer des totaux. Chaque compte Steam a ses propres jeux masqués.
- **Android et iPhone :** touchez un jeu, puis « Masquer le jeu ». La page *Listes* indique combien sont masqués et en ramène un ou tous.

## Fonctionnement

Pour chaque jeu, le programme lance un petit processus invisible. Celui-ci dit à Steam « je suis le jeu 12345 » via la bibliothèque de Steam – Steam affiche le jeu comme *en cours* et compte le temps de jeu. Le vrai jeu n'est jamais lancé, rien n'est téléchargé, le jeu n'a même pas besoin d'être installé.

Comme une veste sur une chaise de café : la place compte comme occupée, même si personne ne mange.

## Quels jeux tournent ?

La file contient toute votre bibliothèque – jeux achetés, licences gratuites, apps/outils installés et AppID ajoutés à la main – **sauf** :

- les jeux ayant déjà atteint le **temps cible**,
- les jeux de la **liste d'exclusion** (anti-triche/multijoueur par défaut),
- les jeux encore **remboursables** (protection remboursement, voir plus bas),
- les jeux ignorés par clic droit.

- **Onglets au-dessus de la liste du temps de jeu :** *Tous*, *Restants*, *Terminés* et *Ignorés*, chacun avec son nombre de jeux, comme pour les succès et Free Packages.
- **Toujours en direct :** un jeu qui atteint son objectif passe de lui-même de *Restants* à *Terminés*. L'ordre choisi est conservé, et le temps de jeu et les succès gardent chacun leur propre onglet.

## Cible et limites

| Réglage | Signification |
|---|---|
| Temps cible (`skip_above_hours`) | chaque jeu tourne jusqu'à ce nombre d'heures (plus ~6 minutes de marge), puis s'arrête. `0` = pas de cible |
| Heures par jeu (`hours_per_game`) | limite haute d'une session, `0` = aucune |
| Jeux simultanés (`max_parallel`) | 1–32, par défaut 30 |
| Ordre (`playtime_order`) | le moins d'heures restantes d'abord (défaut), le plus, nom A–Z / Z–A, aléatoire |
| Mode de cible (`target_mode`) | `hours` = une cible fixe, `price` = par jeu jusqu'à un **prix par heure** visé (depuis 0.8.3) |

**Prix par heure (0.8.3) :** un jeu payé 0,49 € tourne jusqu'à ce que 0,49 € ÷ heures s'arrondisse à 0,00 € → 98 h. Une limite haute (`price_max_hours`) évite que les jeux chers demandent des milliers d'heures. Sources de prix : prix Steam normal, prix actuel, prix le plus bas historique (IsThereAnyDeal, clé gratuite personnelle) ou vos propres prix (clic droit › *Définir mon prix*, ou import CSV).

**Combiné (1.0.8) :** `target_mode` = `combo` fait tourner les jeux avec un prix jusqu'à l'objectif de prix par heure et tout ce qui n'a pas de prix (jeux gratuits, applications, outils) jusqu'au temps de jeu cible fixe. Avec un temps cible de 0, seuls les jeux avec un prix tournent.

**Idler aussi longtemps qu'il faut pour finir le jeu (1.6.4, `target_mode` = `beat`):** Chaque jeu tourne jusqu'à atteindre le temps nécessaire pour le finir : histoire, histoire avec extras ou 100 %. Un pourcentage, des heures en plus et des limites basse et haute l'ajustent. D'IGDB, la base de données de jeux de Twitch, avec votre propre clé gratuite, ou de vous : clic droit sur un jeu ou import CSV. Vos propres temps l'emportent toujours. HowLongToBeat ne laisse pas les programmes lire ses temps, le menu du clic droit ouvre donc seulement sa recherche dans le navigateur.

**Changement en direct (1.0.8) :** les quatre types de cible (temps fixe, sans fin avec les deux valeurs à 0, prix par heure, combiné) se changent pendant que Playtime tourne ; le programme demande d'abord puis ne redémarre que les jeux en cours dont le temps restant change.

## Places partagées (temps de jeu + succès) (1.6.6)

Le temps de jeu occupe toutes les places. Quand des jeux avec de nouveaux succès attendent, autant de jeux que nécessaire se mettent en pause, les succès sont débloqués, puis la place est rendue. Les deux modes doivent être en marche.

- **Désactivé par défaut, tout est réglable :** nombre de places, jeu qui laisse sa place (par défaut le plus éloigné de son objectif), nombre de jeux en attente nécessaire, protection des jeux presque terminés, délai de restitution et limite propre aux déblocages lents. Plusieurs jeux de succès simultanés empruntent autant de places. Les jeux en pause reprennent en premier (`slot_share*` dans `config.json`).
- Si le jeu en attente tourne déjà, il utilise sa propre place.
- Les 32 places sont prises : un jeu que tu lances toi-même ne compte pas de temps. Baisse le nombre ou active la pause quand tu joues.

### Le bon jeu laisse sa place aux succès (2.2.7)

- **Un jeu presque terminé n'attend plus :** tant que le temps de jeu prête des places aux succès, c'est désormais toujours le jeu le plus éloigné de son objectif qui se met en pause. Après un redémarrage, par exemple pour une mise à jour, un jeu à quelques minutes de la fin pouvait attendre pendant qu'un autre continuait avec encore de nombreuses heures. Maintenant, les deux échangent leur place, et le jeu en pause reprend en premier dès qu'une place se libère. Les jeux lancés à la main gardent leur place.
- **La valeur par défaut pour tous :** *Le plus loin de son objectif* est la valeur par défaut pour le jeu qui laisse sa place, aussi pour les nouvelles installations. Si tu as choisi un autre jeu ou un autre ordre dans les réglages, cela reste ainsi et rien n'est échangé.

## Playlists et jeux payants uniquement (2.0.8)

Une playlist contient jusqu'à 32 jeux préférés. Un bouton les lance et ils tournent jusqu'à ce que vous les arrêtiez. Steam ne compte pas plus de 32 jeux à la fois.

- **Playlists :** mets jusqu'à 32 jeux préférés dans une liste à ton nom, appuie sur un bouton, et ils tournent jusqu'à ce que tu les arrêtes. Autant de listes que tu veux ; un clic droit sur un jeu l'y ajoute.
- **Jeux payants uniquement :** le temps de jeu ne prend alors que les jeux qui ont un prix, sur Steam ou saisi par toi. Les jeux gratuits, les titres sans prix et les jeux empruntés à la famille restent dehors.
- **À toi de choisir :** au lieu de tourner jusqu'à l'arrêt, une liste peut aussi aller jusqu'à un nombre d'heures par jeu. L'ordre, le nombre de jeux simultanés et la liste d'exclusion se règlent pour chaque liste. Tu peux changer pendant que des jeux tournent.
- **Ce qui tourne :** *Toute la bibliothèque* / *Jeux payants uniquement* / *Playlists* → *Modifier les playlists …* → *Lancer maintenant*
- **Combien de temps :**
  - jusqu'à votre arrêt
  - jusqu'à X h par jeu au total
  - X h par jeu, puis arrêt
  - objectif des paramètres
- **Lancer aussi les jeux de la liste d'exclusion :** Attention : cette liste contient des jeux en ligne avec anti-triche, comme Counter-Strike 2. Ils restent dehors sauf si vous en décidez autrement.

## Jeux gratuits et payants l'un après l'autre, et vous choisissez la première liste (3.0.3)

- **Deux tableaux superposés :** sous « Ce qui tourne », il y a maintenant « D'abord les jeux gratuits, puis les payants » et « D'abord les jeux payants, puis les gratuits ». Chaque type a son propre tableau, ils ne sont jamais mélangés. Celui du bas ne démarre que lorsque celui du haut est terminé. L'ordre choisi, par exemple le plus proche de l'objectif d'abord, vaut dans chaque tableau.
- **Un seul type :** « Jeux gratuits uniquement » est nouveau, à côté de « Jeux payants uniquement ».
- **Lancer chaque jeu quelques minutes:** aucun jeu ne reste « jamais joué ». Chacun tourne jusqu'à avoir 5 minutes, puis vient le suivant. Vous réglez les minutes (1 à 600) sous Paramètres → Temps de jeu, et cela marche aussi pour les jeux gratuits ou payants seuls, ou un type après l'autre.
- **Tout de suite la bonne liste :** Paramètres → Général → « Première liste d'une vue » décide quel onglet est sélectionné quand vous passez au temps de jeu, aux succès ou aux packs gratuits. Au départ c'est « Tout », avec « En attente » vous n'avez plus à changer. Chaque vue peut différer, et l'application mobile suit.
- **Vos propres règles :** choisissez où vont les jeux sans prix et ceux empruntés à la famille, et si le tableau du bas peut utiliser les places laissées libres par celui du haut. La ligne entre les tableaux se déplace.

## À quoi je joue aujourd'hui ? (2.8.0)

Le dé choisit un jeu dans votre bibliothèque, pour jouer enfin au lieu de seulement laisser tourner. Vous décidez de ce qui peut sortir.

- **Le dé décide :** le nouveau bouton de la page Temps de jeu tire au hasard un à six jeux et montre image, heures, durée pour finir et avis. De là, vous jouez ou installez, ouvrez la page du magasin, lancez l'idle ou l'ajoutez à une playlist. « Plus jamais » écarte un jeu pour de bon.
- **Seul le vrai jeu compte :** le temps généré par ce programme est retiré. Un jeu avec 100 heures d'idle que vous n'avez jamais vu reste donc « jamais vraiment joué ».
- **Vous pipez le dé :** jeux nouveaux, commencés ou oubliés, seul ou à plusieurs, genre, durée, avis, installé ou non. Sous « Avancé » : ce qui sort plus souvent, combien de temps une proposition ne revient pas, et des conditions personnelles comme pour les règles de collections.
- **Bon à savoir :** les durées demandent votre propre clé IGDB gratuite. Les jeux aux données manquantes ne participent que sur demande. Seules les sessions d'idle enregistrées par ce programme peuvent être retirées, pas celles d'autres outils.

## Mode autodestruction (2.6.6)

- **Toute la bibliothèque d’un coup, pour de vrai :** *Temps de jeu → Ce qui tourne → Mode autodestruction*, ou le bouton rouge sur la première page de l’appli mobile. Un avertissement rouge feu indique combien de jeux cela fait chez toi, et « Démarrer » reste bloqué au moins 120 secondes, sur le PC comme sur le téléphone. C’est le PC qui mesure le temps.
- **Un journal qui survit au plantage :** chaque ligne est écrite aussitôt sur le disque : chaque jeu lancé, et chaque seconde la mémoire, le processeur et les handles. Après un plantage, l’appli montre combien de temps le PC a tenu, combien de jeux tournaient et lequel était le dernier.
- **Le filet de sécurité :** avant le départ, l’appli copie les réglages, les listes et les bases de données. « Tout arrêter » marche toujours, aussi depuis le téléphone. Le mode ne démarre et ne reprend jamais seul après un plantage, un redémarrage ou une mise à jour, et il ne débloque aucun succès.
- Ceci n'est pas une simulation. Votre temps de jeu sera peut-être enregistré, mais le PC peut se figer ou planter avec un écran bleu. Enregistrez tout et fermez tous les autres programmes AVANT de démarrer. On sait que Steam compte 32 jeux à la fois. Rien ne prouve qu'il en compte plus. Les jeux exclus, empruntés ou encore remboursables restent à l'écart.

### Mode autodestruction : les jeux installés pour de vrai, et aucun téléphone ne peut le lancer (3.0.2)

- **Désormais aussi pour de vrai :** sous « Type d'autodestruction », vous choisissez ce qui démarre : « Toute la bibliothèque en idle » (comme avant), « Tous les jeux installés, pour de vrai » ou « Les deux : installés pour de vrai, le reste en idle ». Les vrais jeux s'ouvrent avec fenêtres, graphismes et son. L'arrêt les ferme, de force s'il le faut : la progression non enregistrée est perdue.
- **Aucun téléphone ne peut le lancer, pas même un téléphone admin :** c'est le réglage d'origine. Au lieu de l'avertissement rouge, le téléphone affiche une page verte : « Ouf, quelle chance ! Vous ne pouvez pas lancer ce mode à distance. Votre PC reste en vie. » Seul le PC peut l'autoriser, avec « Les téléphones peuvent lancer ce mode ». L'arrêt marche toujours.
- **Si vous l'autorisez, les deux avertissent :** l'avertissement rouge du téléphone reste tel quel. Le PC l'affiche aussi, avec le nom du téléphone, le minuteur et un bouton « Désamorcer ».
- « Pour de vrai » : Steam lance le jeu comme si vous aviez cliqué sur Jouer. Les logiciels, les outils, les jeux à mettre à jour et tout ce que les protections écartent restent dehors. Les jeux passant par un autre lanceur devront peut-être être fermés à la main.

## Tu lances toi-même un 33e jeu (1.9.9)

- **Tu lances toi-même un 33e jeu :** Steam compte au plus 32 jeux à la fois. Si l'idle les occupe tous et que tu en lances un de plus, une notification Windows, l'application mobile et le journal te préviennent désormais, car ton propre jeu risque de ne pas recevoir de temps de jeu.
- **Laisser la place (facultatif) :** si tu le souhaites, le jeu en idle le plus éloigné de son objectif laisse sa place. Il garde ses heures et reprend dès que tu fermes ton jeu. Quel jeu s'arrête, à partir de combien de jeux, dans quel délai et à quelle fréquence tu es prévenu : tout est réglable.
- Steam compte au plus 32 jeux à la fois : ton propre jeu risque de ne pas recevoir de temps de jeu. Pendant un jeu en plein écran, Windows peut retenir les messages ; ils sont alors dans le centre de notifications.
- « Mettre en pause quand je joue moi-même » est activé : tous les jeux en idle s'arrêtent alors de toute façon.

### On reste à 32 jeux quand tu en lances un toi-même (2.1.7)

- **La place se libère toute seule :** si tu lances un jeu alors que les 32 places sont prises, le jeu en idle le plus éloigné de son objectif laisse désormais sa place de lui-même, en général en quelques secondes. Ton jeu et les jeux en idle font de nouveau 32 ensemble, et la liste le montre. Quand tu fermes ton jeu, le jeu en idle reprend avec ses heures. Si « Mettre en pause quand je joue moi-même » est activé, tous les jeux en idle s'arrêtent comme avant.
- **Tes réglages suivent :** jusqu'ici, le programme se contentait de t'avertir, sauf si tu l'avais changé. Au premier démarrage, chaque installation passe une seule fois à la libération d'une place. Si tu préfères seulement le message, choisis *Seulement m'avertir* dans les réglages ; ce choix reste ensuite.
- **Plus de 33 après une mise à jour :** après le redémarrage d'une mise à jour, le temps de jeu donnait à un autre jeu la place d'un jeu à succès encore en cours, et 33 jeux tournaient un moment. Les jeux qui continuent pendant une mise à jour gardent maintenant leur place.

## Jeux de la famille Steam (1.6.9)

- **Voir à qui appartient un jeu :** les jeux que ta famille Steam te prête apparaissent maintenant dans la bibliothèque avec leur propriétaire. Un tableau montre qui possède, partage et emprunte combien de jeux, et lesquels de tes jeux la famille ne peut pas jouer et pourquoi.
- **L’idle des jeux empruntés est désactivé par défaut :** un jeu emprunté en cours occupe un exemplaire de la famille. Une fois activé, le programme laisse tranquilles les jeux auxquels d’autres ont joué ces 14 derniers jours, sauf si un exemplaire est libre. Jours, exemplaires, jeux simultanés et membres exclus sont réglables, et les succès ont leur propre option (`family_*` dans `config.json`).
- **Comportement modifié :** les jeux empruntés installés tournaient jusqu’ici sans que cela se voie. Ils attendent maintenant ton accord. Lancer un seul jeu à la main reste toujours possible.
- **Lecture seule :** le programme n’invite personne, ne retire personne et n’approuve rien. Il a besoin de la connexion Steam, et Steam ne dit pas qui joue en ce moment. Testé pour l’instant seulement avec des réponses simulées, pas avec une vraie famille.
- Les succès et le temps de jeu comptent pour votre compte, pas pour le propriétaire. Évitez les jeux multijoueurs avec anti-triche : un bannissement touche aussi le propriétaire.
- Ce sont les exemplaires qui comptent : si la famille en possède plus que d'autres n'en ont utilisé récemment, l'un est libre et le jeu peut tourner.

## Pendant l'exécution

- La liste montre chaque jeu avec *heures actuelles / cible*, temps restant et état (en cours, en attente, terminé).
- **Actualisation automatique** (toutes les 3 minutes par défaut) : la bibliothèque est rechargée, les jeux récupérés rejoignent la file.
- **Veille :** quand tout est fini, le programme attend de nouveaux jeux au lieu de s'arrêter (`watch_for_new_games`).
- **Pause quand vous jouez** (0.7.2) : si vous lancez vous-même un vrai jeu, l'idle se met en pause puis reprend.
- **Jeu sur un autre appareil** (1.5.2): L'idle se met en pause quand un jeu tourne sur votre Steam Deck, portable ou second PC et reprend deux minutes après sa fermeture. Les jeux idlés par ce programme ne comptent jamais, même si Steam les affiche aussi « en jeu ».
- **Clic droit** sur un jeu : lancer seulement celui-ci, ignorer, ouvrir la page du magasin, copier l'AppID, définir un prix.

## Fil d'alerte : surveiller le temps de jeu (1.9.4)

- **Elle le remarque seule :** toutes les 10 minutes, l'application demande à Steam ses propres heures. Elle prévient si rien ne s'ajoute pendant deux heures alors que des jeux tournent, si certains jeux sont oubliés ou si l'écart avec Steam dépasse 3 heures. Le message arrive dans le journal, sur le PC et sur le téléphone, puis la fin d'alerte.
- **Presque pas de fausses alertes :** Steam répond souvent en retard. Seul le vrai temps de marche compte, il faut plusieurs contrôles suspects d'affilée, une pause, un PC en veille ou des réponses manquantes de Steam relancent l'attente, et l'application apprend le retard habituel de Steam.
- **À vous de choisir :** toutes les limites se trouvent dans les réglages sous « Fil d'alerte ». La clé Steam Web API est nécessaire ; les jeux empruntés à la famille ne peuvent pas être vérifiés.

### Fil d'alerte : combien il manque, pourquoi, et comment réparer (2.8.6)

- **Fini le « quelque chose ne va pas » :** le fil d'alerte nomme chaque jeu concerné, avec les heures dans l'application, les heures chez Steam, l'écart entre les deux et le moment depuis lequel Steam ne compte plus. En dessous figure la cause probable, par exemple une coupure d'internet avec ses horaires, sur le PC et sur le téléphone.
- **Réparer d'un seul geste :** « Relancer le jeu » ferme le jeu, le relance et rattrape le temps manquant. Avec « Réparer automatiquement », l'application le fait seule, au plus deux fois par jeu ; ensuite, elle dit ce qui peut encore aider. Les deux peuvent être désactivés, et la page montre ce qui a été réparé et si Steam compte à nouveau.
- **Alerte plus tôt :** une mise à jour de l'application ne relance plus l'attente depuis le début. Pour un jeu déjà terminé, 30 minutes manquantes suffisent pour une alerte au lieu de trois heures. Les deux limites se trouvent dans les réglages.

## Panne d'internet : continuer, puis comparer (2.5.1)

- **Garde son calme :** Quand internet tombe, l'application le remarque au lieu de se plaindre. Les jeux et les succès continuent, seul Free Packages attend. Une fois par minute (réglable, 1–60), elle regarde si internet est revenu.
- **Liste de contrôle ensuite :** Dès que le PC est de nouveau en ligne, l'application compare avec Steam si le temps de jeu et les succès sont arrivés, et rattrape ce qui manque. Elle mesure au lieu de promettre : Valve documente que les succès sont envoyés plus tard, mais ne dit rien du temps de jeu.
- **Panneau sur le téléphone :** À la prochaine ouverture de l'application mobile, un panneau s'affiche une fois : combien de temps le PC était absent, ce qui a continué et ce qui est arrivé. Un message indique quand le PC est revenu et comment la comparaison s'est terminée.
- **Fausse alerte supprimée :** Pendant une panne, l'application prenait sa propre connexion de test pour un jeu que vous aviez lancé (« Spacewar ») et redémarrait un autre jeu chaque minute.

### Cocher les pannes d'internet, les revoir plus tard et voir toutes les adresses IP (2.8.5)

- **Coché, donc parti :** le message sur une panne a un bouton « Marquer comme lu ». Il disparaît alors de l'aperçu, sur le PC et sur chaque téléphone. Avant, il restait une journée entière.
- **Historique des pannes :** le PC note quand internet a manqué, combien de temps, et si tout est arrivé chez Steam ensuite. PC et téléphone l'affichent sous « Internet et adresses IP », avec le nombre, la durée totale et la plus longue. La durée de conservation, les coupures brèves et l'enregistrement lui-même se règlent (*Paramètres → Cache*).
- **Quel appareil a quelle IP :** la même page donne les adresses du PC et de vos téléphones : réseau domestique, réseau mobile, VPN et l'adresse vue par internet avec son pays. Un appui la copie. L'adresse sur internet vient de Cloudflare ; cela peut être désactivé.

## Protection

- **Protection remboursement** (0.6.3) : les jeux achetés il y a moins de 14 jours **et** joués moins de 2 heures ne sont pas touchés, pour ne jamais perdre votre droit au remboursement.
- **Liste d'exclusion :** les jeux avec anti-triche ne sont jamais lancés.
- Steam autorise 32 jeux simultanés par compte ; le programme ne dépasse jamais.

## Veille du PC (2.7.9)

Le PC ne se met pas en veille tout seul tant que quelque chose tourne. Quand tout est fini, il peut s'endormir si vous le souhaitez.

- **Fini de piquer du nez :** tant que le temps de jeu, les succès, les paquets gratuits ou les cartes tournent, le PC ne se met pas en veille tout seul. L'écran peut s'éteindre, et dès que le travail se termine, le PC peut dormir comme d'habitude. Sur batterie, c'est désactivé.
- **Une vente compte aussi (3.2.8) :** tant que votre inventaire est mis en vente sur le marché, le PC ne s'endort pas et ne s'éteint pas non plus.
- **Puis extinction des feux, si vous voulez :** quand tout est fini, le PC peut passer en veille, en veille prolongée ou s'arrêter. Désactivé par défaut (*Paramètres → Veille du PC*) ; après une fois, l'option se coupe d'elle-même, sauf si vous la voulez à chaque fois.
- **Rien ne se perd :** d'abord, personne ne doit toucher la souris ni le clavier pendant 10 minutes, puis une fenêtre au premier plan décompte 2 minutes : annuler, plus tard ou maintenant. Aucun programme n'est fermé de force ; s'il reste du travail non enregistré, Windows demande et le PC reste allumé.
- **Plein d'égards :** il attend tant que vous jouez, tant qu'un autre programme garde le PC éveillé (film, téléchargement) et, au choix, certaines heures. Ce que vous arrêtez vous-même ne compte pas comme terminé. « Tout arrêter » sur le téléphone l'annule aussi.
- **Bon à savoir :** fermer le capot ou choisir la veille soi-même marche toujours. Sous Linux, l'arrêt ne fonctionne qu'avec GNOME et KDE, car les autres bureaux ne demandent rien aux programmes ouverts ; macOS n'a pas de veille prolongée.

## Invisible pour les amis (3.2.9)

- Pendant que des jeux tournent, Steam vous montre hors ligne à vos amis. Ensuite, votre ancien statut revient. Votre profil ne change pas : les heures et les jeux récents y restent visibles, selon vos réglages de confidentialité.
- **Caché avant le lancement du premier jeu :** votre statut change d'abord, les jeux suivent. Après le dernier jeu, votre ancien statut revient, même si le programme a planté ou a été fermé entre-temps.
- **Désactivé tant que vous ne l'activez pas :** *Paramètres → Invisible pour les amis*. Vous choisissez invisible ou hors ligne, le statut d'après, pour quels modes et entre quelles heures. Un statut que vous changez vous-même reste.
- « Comme avant » ne marche que si Steam indique votre statut au programme. Sinon, rien n'est caché et le journal le dit. Un statut fixe marche toujours.
- **Aussi sur Android et iPhone :** les pages du temps de jeu et des succès montrent si vous êtes caché, et « Me montrer maintenant » ou « Me cacher à nouveau » le change pour cette session. Tous les réglages sont aussi sur le téléphone.
- Sinon, le premier jeu attend 12 secondes au plus et démarre même si Steam ne suit pas. (*Ne lancer les jeux qu'une fois caché*)

## Prix payés (3.3.0)

- Lit votre propre historique d'achats Steam, pour que le prix par heure compte avec ce que vous avez vraiment payé. Il faut la connexion web (sessionid et steamLoginSecure). Le programme ne fait que lire : il n'achète et ne rembourse rien, et la liste reste sur ce PC.
- **Le prix par heure compte enfin avec votre argent :** choisissez « Ce que j'ai vraiment payé (historique d'achats) » comme source de prix, et l'objectif et les statistiques prennent ce que vous avez payé en promotion au lieu du plein tarif. Si le programme ne reconnaît pas un nom, vous lui dites une fois de quel jeu il s'agit.
- Steam n'affiche que le total d'un panier. Le programme le répartit et marque ces prix comme estimation (≈).
- **Les remboursements à l'œil :** Steam reprend un jeu dans les 14 jours et avec moins de 2 heures de jeu. La liste montre le dernier jour, et le programme vous prévient avant la fin ou quand un tel jeu est devenu bien moins cher. C'est vous qui décidez et cliquez dans Steam.
- **Aussi sur Android et iPhone :** la page « Prix payés » dans la bibliothèque montre les totaux, les achats et les délais, avec recherche et filtres. Seuls les téléphones admin la voient tant que vous n'en décidez pas autrement sur le PC, et le téléphone ne garde rien.

## Ce que l'idle coûte en électricité (3.0.9)

- **Un montant simple au lieu d'une impression :** la page des statistiques sur le PC et la page du temps de jeu sur le téléphone montrent ce que coûte l'idle aujourd'hui, en 7 jours, ce mois-ci, cette année et au total. Les heures déjà enregistrées comptent aussi. Plusieurs jeux à la fois restent un seul PC, son courant n'est donc compté qu'une fois.
- **Une estimation, et c'est écrit :** le programme ne peut pas mesurer la consommation. Il part de valeurs typiques (60 W, 0,373 € par kWh) et le dit tant que vous n'avez pas saisi les vôtres. Si vous changez une valeur, le passé est recalculé.
- **Si le PC est allumé de toute façon :** seuls comptent alors les quelques watts en plus de l'idle, toujours ou aux heures et jours choisis. Un second prix pour les heures creuses est possible, ainsi que 30 devises.

## Un seul bouton arrête tout (1.9.7)

- **Tout arrêter :** met fin en un clic à tout ce qui tourne : jeux, succès, Free Packages, cartes à échanger, recherches et téléchargements. Le programme reste ouvert et les démarrages automatiques sont suspendus jusqu'à ce que tu lances toi-même quelque chose.
- **Tout arrêter et quitter :** arrête tout proprement, enregistre, puis ferme vraiment le programme, y compris tout ce qui tourne en arrière-plan. Contrairement au X, il ne se réduit jamais simplement à côté de l'horloge.
- **À toi de choisir :** ce qui est arrêté, s'il faut confirmer, combien de temps les démarrages automatiques sont suspendus et le temps laissé aux jeux pour se fermer. Les deux boutons se trouvent aussi dans le menu de l'icône à côté de l'horloge.

## 🏆 Chasseur de classement (1.9.5)

- **Temps de jeu total avec compte à rebours en direct :** la page des statistiques additionne hors ligne les heures de toute votre bibliothèque et compte à la seconde près le temps restant jusqu'au prochain objectif : 10 000, 20 000, 50 000 … ou un tous les 2 000 heures, comme vous voulez. Le compte à rebours n'avance que lorsque des jeux tournent.
- **Votre vrai rythme :** le programme mesure combien d'heures par jour s'accumulent réellement au lieu de supposer 32 jeux jour et nuit. Si votre objectif de temps de jeu est atteint avant la prochaine étape, il le dit. Un titre l'accompagne, de « Nouveau venu » à « Seigneur des horloges ».
- **Votre place sur Steam Ladder (2.1.2):** avec votre propre clé Steam Ladder, vous voyez aussi votre rang dans le monde, la région et le pays, et qui vous dépasserez ensuite et quand. Sans clé, tout le reste fonctionne de la même façon. La clé vient de votre compte sur steamladder.com, elle est enregistrée chiffrée et ne va nulle part ailleurs. De lui-même, le programme demande toutes les 10 minutes (réglable, 3.0.0), plus souvent seulement avec le bouton, et un lien vers steamladder.com se trouve à côté des chiffres.
- **Chasseur de classement : chaque place suivante, même loin du top 100 (2.9.2):** Des progrès chaque jour : l'application retient votre place sur Steam Ladder à chaque consultation. À côté du pays, de la région et du monde, vous voyez combien de places vous avez gagnées depuis la veille (ou une semaine, un mois, la toute première consultation). Les prochaines places : un tableau montre les places juste au-dessus de la vôtre, combien d'heures elles demandent et quand vous y serez à peu près. L'écart, le nombre de lignes et la comparaison sont réglables, jusqu'à chaque place une par une. Des numéros plutôt que des noms : Steam Ladder ne donne à l'application que les noms des 100 meilleurs. Les heures pour les places en dessous sont d'abord estimées, puis suivent votre vraie progression après environ un jour. Pour que votre place bouge vraiment, l'application demande à Steam Ladder de relire votre profil avant une consultation, au plus toutes les 4 heures ; cela peut être désactivé.
- **Une petite fête quand votre temps de jeu total atteint un objectif, sur le PC et le téléphone (3.0.7):** 20 000 heures, cela n'arrive qu'une fois : quand votre temps de jeu total atteint un objectif, le PC et l'application mobile vous le disent. Chaque objectif est fêté exactement une fois, même après un redémarrage. S'il a été dépassé jusqu'à 7 jours avant cette mise à jour, la fête est rattrapée. Elle ne dérange pas : une petite note avec le bouton « Voir l'image », rien de plus. Elle attend tant que vous jouez vous-même, et la nuit jusqu'au matin. Une image à partager : vos heures, les jours d'affilée, la date et le nombre de jeux, en large, carré ou vertical. Sur le PC vous l'enregistrez ou la copiez, sur le téléphone vous la partagez. Jusque-là, elle reste sur votre appareil. Tous les objectifs atteints se trouvent sous Objectifs atteints. Vos objectifs : 20 000 heures, ce n'est qu'un début. Sous Paramètres → Chasseur de classement → Fête pour un objectif, vous en saisissez autant que vous voulez, même avec un nom, ou vous fêtez les étapes du compte à rebours. Confettis, heures calmes, couleurs et contenu de l'image sont aussi réglables.
- **Interroger à nouveau Steam Ladder d'un geste, sur le téléphone et le PC (3.0.0):** Un bouton juste à côté des chiffres : « Interroger à nouveau Steam Ladder » se trouve sur le téléphone sous Heures totales et dans la fenêtre du PC sous vos places. Le téléphone transmet la demande au PC, la clé y reste. Pays, région et monde d'un coup : toutes les 10 minutes, le PC charge les trois. Vous passez de l'un à l'autre dans les prochaines places, sans nouvelle requête. De nouvelles heures à heures fixes : à 0, 4, 8, 12, 16 et 20 h, l'application demande à Steam Ladder de relire votre profil. S'il refuse, elle réessaie chaque minute. La première fois attend la prochaine de ces heures. Les deux intervalles sont réglables. La limite sous les yeux : en bas s'affiche combien des 1 000 requêtes par heure cette application a utilisées, et à partir de quand Steam Ladder peut lire de nouvelles heures. L'application compte ses propres requêtes, car Steam Ladder ne l'indique pas. Après « trop de requêtes », elle fait une pause d'une heure.
- **Calculateur de rattrapage pour le classement du temps de jeu d'un jeu (3.0.8):** Quand dépassez-vous qui : saisissez les heures d'autres joueurs, plusieurs à la fois si vous voulez. L'application montre combien de temps il faut et quel jour vous passez devant : si l'autre s'arrête, s'il continue ainsi et s'il tourne 24 h/24. Vos propres heures y sont déjà. Un lien au lieu de la saisie : collez le lien d'un profil Steam public, et le PC récupère les heures et le rythme des deux dernières semaines directement chez Steam. Pour les heures saisies, l'application calcule le rythme dès que vous les saisissez à nouveau un jour plus tard. Elle dit aussi « jamais » : un jeu compte au plus 24 heures par jour, celui qui tourne sans arrêt ne peut donc pas être rattrapé. L'application prévient aussi quand votre temps de jeu cible arrêterait le jeu avant. Où le trouver : clic droit sur un jeu dans la liste du temps de jeu → « Rattraper au classement … », ou le bouton « Calculateur de rattrapage » sur la page des statistiques. Le téléphone affiche le résultat sur la page du jeu. L'application ne lit pas les classements par jeu sur steamladder.com ; un lien les ouvre.
- **Chasseur de classement : places et heures dans une seule liste, cartes de chiffres en haut (3.0.1):** Une liste au lieu de deux : les prochaines places et les objectifs en heures sont réunis dans une liste triée par heures. Chaque ligne montre la place et les heures côte à côte. Pour un objectif comme 20 000 h, vous voyez aussi à quelle place il mène (≈ = estimation). Plus facile à lire jusqu'au bout : une ligne sur deux est colorée et la ligne sous la souris ressort. Paramètres → Chasseur de classement → Colorer en alternance la liste des places et des objectifs propose lignes, colonnes, les deux ou rien. La vue d'ensemble d'abord : les cartes avec les titres, le temps de jeu total, la valeur du compte et les succès sont maintenant au-dessus du chasseur de classement. Cela peut être désactivé (Afficher les cartes de chiffres au-dessus du chasseur de classement). Meilleure estimation : une progression rapide ou lente ne fausse plus les places proches du top 100, et chaque ligne utilise le rythme affiché au-dessus de la liste.

### Comparer les jeux payants seuls, heures en direct sur l'iPhone (2.4.9)

- **Deux totaux l'un sous l'autre :** Le chasseur de classement affiche un tableau avec toute la bibliothèque et avec les jeux payants seuls : heures, jeux, ce qui tourne, rythme et prochain objectif. Les deux avancent chaque seconde.
- **Un seul sélecteur :** Le grand nombre, le compte à rebours et le tableau des objectifs passent de *Tout* à *Jeux payants uniquement*. À vous de décider si les jeux qui ne sont plus vendus comptent comme payants.
- **(2.7.3) Nouvelle vue du temps de jeu total : « Compte pour Steam ».** Elle laisse de côté les jeux que Steam apprend encore à connaître, sur le PC et dans les apps mobiles, avec son propre compte à rebours et ses objectifs. Sur le téléphone, touchez une ligne pour changer.
- **(2.7.6) Temps de jeu total avec jusqu'à 20 décimales :** à partir de la quatrième, il est réparti en heures, minutes, secondes, millisecondes, etc. jusqu'à l'attoseconde. Il compte en direct, sur le PC et dans les apps mobiles.
- **Une blague honnête :** Steam ne compte que les minutes, le programme continue à partir de là. Son horloge s'arrête aux nanosecondes. Les trois niveaux en dessous ne sont que du spectacle, et le réglage le dit.
- **(2.8.4) Compte à rebours sans tuiles :** le temps jusqu'à la prochaine étape s'écrit maintenant comme le temps de jeu total, sur une ligne sobre : 3 jours · 21 h · 47 min · 49 s. Toute la zone est plus compacte.
- **(2.8.4) Deux objectifs à la fois :** à côté de la prochaine étape, un deuxième compte à rebours va vers un objectif lointain, 100 000 heures sauf réglage contraire (*Réglages → Chasseur de classement → Deuxième objectif à côté, en heures*, 0 = désactivé). Dans une fenêtre étroite, les deux sont l'un sous l'autre.
- **(2.8.4) Le total en jours :** sous le temps de jeu total figure « = 730,4 jours au total ». C'est le même temps converti, rien à ajouter. Au choix, il est réparti en jours, heures, minutes et secondes, ou désactivé (*Convertir en dessous le temps de jeu total en jours*).
- **App iPhone :** Le total d'heures affiche deux décimales et avance en direct, avec le même sélecteur pour les jeux payants.

## Temps estimé (ETA)

Le programme apprend sa vitesse réelle et les heures où votre PC est allumé. L'heure de fin est une vraie date. Survolez la tuile ETA pour voir le calcul.

**Temps restant total (tous les modes)** (1.0.7) : le bandeau en haut de la vue d'ensemble réunit Free Packages, Succès et Temps de jeu. Ils tournent en parallèle : le total est donc le moment où le mode le plus lent – le *goulot d'étranglement* – a fini, pas la somme. Les jeux récupérés sont d'abord débloqués puis idlés ; Succès et Temps de jeu se partagent les 32 places de Steam. Si rien ne tourne, il montre un aperçu des étapes Free Packages cochées.
