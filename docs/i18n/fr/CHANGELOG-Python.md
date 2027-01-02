# Journal des modifications – Steam Idle Automation (Application de bureau)

> 🌍 [English](../../CHANGELOG-Python.md) · Français

Une version absente ici ne contient aucune modification de ce programme.

## [4.1.4] – 2027-01-02

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [4.1.3] – 2027-01-02

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [4.1.2] – 2027-01-02

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [4.1.1] – 2027-01-02

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [4.1.0] – 2027-01-02

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [4.0.9] – 2027-01-02

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [4.0.8] – 2027-01-02

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [4.0.7] – 2027-01-02

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +4 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [4.0.6] – 2027-01-02

### Nouveau – Les démos restent dehors et ont leur propre case
- **Apps, outils et démos séparément :** chacun a désormais sa propre case, partout où on les choisissait ensemble. Les démos sont désactivées par défaut, et une petite note apparaît dès que quelque chose les active.
- **Une vraie vérification :** ce sont les données de Steam qui disent ce qui est une démo, pas le nom. Tant que les démos sont désactivées, aucune ne reçoit de temps de jeu, quelle que soit la façon de la lancer. Les titres que Steam ne classe pas attendent aussi, et vous voyez combien il y en a.
- **Paquets gratuits :** chaque paquet est vérifié avant l’ajout pour savoir s’il s’agit d’une démo.
- **Tests:** +15 (`tests/test_demo_check.py`)

## [4.0.5] – 2027-01-02

### Corrigé – Le programme ne se fige plus
- **Plus de blocage :** depuis la v4.0.0, le nœud vivant et le chargement des images de jeux pouvaient s’attendre l’un l’autre sans fin. La fenêtre se figeait, le processeur tournait à près de 100 % et l’application mobile croyait le PC hors ligne. Désormais, aucun n’attend l’autre.
- **Nœud désactivé à cause de cela ?** Vous pouvez le réactiver.
- **Tests:** +2 (`tests/test_picture_standstill.py`)

## [4.0.4] – 2027-01-02

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [4.0.3] – 2027-01-02

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +5 (`tests/test_break_it.py`)

## [4.0.2] – 2027-01-02

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +12 (`tests/test_version_news.py`, `tests/test_remote_relay.py`)

## [4.0.1] – 2027-01-02

### Nouveau – Acheter les cartes manquantes : terminer les séries commencées et voir ce que cela apporte au niveau Steam
- **Terminer d’abord ce qui est commencé :** la liste ne montre plus que ce qui manque au prochain badge de chaque série. De 22 cartes par série, il n’en reste qu’une poignée. Le calcul jusqu’au niveau de badge choisi reste à portée d’un geste.
- **Trier à votre façon :** le moins de cartes manquantes, le moins cher, le plus joué ou par nom, maintenant aussi sur le téléphone.
- **Ce que cela apporte :** la page indique combien de badges, et environ combien d’argent, demande le prochain niveau Steam, et combien d’XP donnent toutes les séries ouvertes ensemble. Les séries complètes et les cartes encore gratuites sont comptées à part.
- **Tests:** +9 (`tests/test_card_buy.py`, `tests/test_card_round.py`, `tests/test_steam_level.py`, `tests/test_qt_card_buy.py`)

## [4.0.0] – 2027-01-02

### Nouveau – Nœud vivant dans la vue d’ensemble
- **Un regard suffit pour voir ce qui tourne :** chaque jeu en cours est un point lumineux qui voyage le long des fils d’acier, orange pour les heures, bleu pour les succès. Un point vert circule pendant l’ajout de paquets gratuits. Tant que quelque chose tourne, le nœud lui-même se balance dans l’espace ; sinon il reste immobile, en acier froid, et ne demande aucun calcul.
- **Les nouveautés en lumière :** chaque nouveau succès envoie un anneau de lumière bleu à travers tout le nœud, chaque nouveau paquet gratuit un anneau vert.
- **À vous de choisir :** dans les paramètres, sous « Style visuel », le nœud peut bouger, rester immobile ou être désactivé. Dans une petite fenêtre, il se place dans la tuile « En cours », et la liste ne perd aucune ligne.
- **Tests:** +20 (`tests/test_qt_knot.py`)

## [3.9.9] – 2027-01-02

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [3.9.8] – 2027-01-02

### Corrigé – Acheter les cartes manquantes : le PC lit les prix de toutes les séries
- **Toutes, pas seulement les dix premières :** le PC lit désormais peu à peu les prix de toutes les séries qui conviennent, que le téléphone soit ouvert ou non. Il interroge Steam assez lentement, donc une longue liste prend quelques heures. Après un redémarrage, il reprend là où il s’était arrêté.
- **Un ancien prix reste visible, avec sa date :** avant, il disparaissait au bout de six heures et redevenait « prix inconnu ». Le panier n’est toujours jamais rempli avec d’anciens prix : le PC redemande d’abord à Steam.
- **Vous voyez où il en est :** le PC et le téléphone affichent par exemple « 120 sur 507 » et disent pourquoi un prix manque encore.
- **Tests:** +24 (`tests/test_card_round.py`, `tests/test_qt_card_buy.py`)

## [3.9.7] – 2027-01-02

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [3.9.6] – 2027-01-02

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [3.9.5] – 2027-01-01

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [3.9.4] – 2027-01-01

### Corrigé – La fenêtre reste à portée quand on éteint et rallume les écrans
- **De retour à sa place :** quand des écrans s’éteignent ou s’allument, Windows déplace la fenêtre dans tous les sens. Environ trois secondes après le retour au calme, le programme la remet là où elle était, sur le même écran.
- **La barre de titre reste à l’écran :** certaines pages rendaient la fenêtre plus haute que l’écran, et elle grandissait vers le haut, jusqu’à ce que la barre de titre soit hors d’atteinte. Aucune page ne peut plus le faire.
- **F11 maintenue compte une fois :** elle basculait jusqu’à 31 fois par seconde entre plein écran et fenêtre, et la barre des tâches clignotait en même temps.
- **Tests:** +12 (`tests/test_in_reach.py`)

## [3.9.3] – 2027-01-01

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [3.9.2] – 2027-01-01

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [3.9.1] – 2027-01-01

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [3.9.0] – 2027-01-01

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [3.8.9] – 2027-01-01

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [3.8.8] – 2027-01-01

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [3.8.7] – 2027-01-01

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [3.8.6] – 2027-01-01

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [3.8.5] – 2027-01-01

### Nouveau – Douze petites choses de l’ancienne fenêtre sont de retour
- **Il demande avant d’effacer :** « Effacer le profil de connexion » pose maintenant la question d’abord. Et si tu supprimes le catalogue Steam, la question prévient que le recharger prend environ une demi-heure.
- **Il ne se tait plus :** si les paramètres ne peuvent pas être enregistrés, un message reste affiché jusqu’à ce que ça marche, et le programme réessaie chaque minute. Le journal dit maintenant quand une session passe en veille et pourquoi un lancement attend encore les prix ou les durées.
- **Paquets gratuits :** désactive « Utiliser la recherche du Steam Store » sous « Types », et seule ta liste SteamDB collée est traitée. Sous la liste, tu vois quelles lignes sont à l’écran.
- **Des explications et une touche :** les conseils sont de retour sur les boutons de lancement, pour les sauvegardes, dans la recherche du Store et au-dessus de l’icône de la zone de notification. La touche Suppr retire un jeu d’une liste, et le journal note de nouveau plus de changements.
- **Tests:** +14 (`tests/test_qt_back_from_tk.py`, `tests/test_qt_playlists.py`)

## [3.8.4] – 2027-01-01

### Nouveau – Vous choisissez combien de paquets au hasard sont testés après un refus
- **Paquets au hasard à tester après un refus :** après un refus, 1, 2, 3, 5 ou 10 paquets au hasard décident, ou autant qu’il faut jusqu’à ce qu’un passe. La valeur de départ est 2. Le réglage se trouve dans les réglages des paquets gratuits.
- **Un réglage au lieu de trois :** « Jusqu’à ce qu’un passe » continue aussi pendant la pause, à intervalles de plus en plus longs, de 1 à 10 minutes, et toujours avec un autre paquet. Il remplace l’ancien test pendant le délai, son intervalle et l’omission automatique après échecs.
- **Tests:** +5 (`tests/test_random_checks.py`)

## [3.8.3] – 2027-01-01

### Corrigé – Un paquet refusé ne bloque plus tous les autres paquets gratuits
- **La file avance de nouveau :** quand Steam refusait un paquet, le programme demandait la raison une seconde fois, arrivait sur une page de connexion et croyait à la limite d’activations de Steam. Désormais, la première réponse de Steam compte. Après un refus, deux paquets tirés au hasard décident : si l’un passe, seul le paquet refusé est écarté, sinon le programme fait une pause. Chaque vérification en tire d’autres.
- **Les mots de Steam sont de retour :** le paquet affiche ce que Steam a vraiment répondu. S’il manque le produit de base, le paquet rejoint aussitôt les paquets ignorés, sans pause.
- **Tests:** +12 (`tests/test_claim_dead_package.py`)

## [3.8.2] – 2027-01-01

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [3.8.1] – 2027-01-01

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [3.8.0] – 2027-01-01

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [3.7.9] – 2027-01-01

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [3.7.8] – 2027-01-01

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [3.7.7] – 2026-12-31

### Corrigé – Le plein écran a une sortie visible, et un deuxième lancement n’ouvre pas de deuxième programme
- **Une porte avec une poignée :** après F11, le bouton d’agrandissement ne faisait que passer du plein écran à la fenêtre agrandie. La barre de titre affiche maintenant « Quitter le plein écran ». Échap, un double-clic, le bouton d’agrandissement et tirer la barre de titre permettent aussi d’en sortir, à la taille d’avant.
- **Un seul suffit :** si le programme est déjà ouvert, un nouveau lancement ramène sa fenêtre au premier plan au lieu d’ouvrir un deuxième programme qui lancerait les mêmes jeux une fois de plus. S’il est en train de se fermer, le nouveau attend. Le journal indique désormais qui l’a lancé et comment la fenêtre change.
- **Plus de rétrécissement :** une fenêtre fermée en mode agrandi perdait environ 16 pixels à chaque lancement. Elle garde maintenant sa taille.
- **Tests:** +19 (`tests/test_full_screen.py`, `tests/test_one_window.py`, `tests/test_qt_background.py`)

## [3.7.6] – 2026-12-31

### Modifié – Chaque liste remplit la fenêtre, quelle que soit sa taille
- **Fini l’espace perdu :** chaque grande liste descend maintenant jusqu’au bord inférieur, dans Temps de jeu, Succès, Free Packages et sur toutes les autres pages, quelle que soit la taille de la fenêtre. Jusqu’ici, la page la plus remplie fixait la hauteur des autres, et le bas restait en friche.
- **Le zoom reste dans le cadre :** plus grand ou plus petit ne change que les lignes, le texte et les images. Le cadre de la liste ne bouge pas. Les lignes ne sont toujours jamais coupées.
- **Trois options de moins :** la même hauteur, les listes qui la partagent et le nombre fixe de lignes ont disparu. Les anciennes valeurs de vos réglages n’ont plus d’effet.
- **Tests:** +2, −4 (`tests/test_list_size.py`)

## [3.7.5] – 2026-12-31

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +9 (`tests/test_card_farming.py`, `tests/test_card_buy.py`, `tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.7.4] – 2026-12-31

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +2 (`tests/test_readme_badges.py`, `tests/test_roadmap.py`)

## [3.7.3] – 2026-12-31

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +6 (`tests/test_phone_login.py`, `tests/test_login_pause.py`, `tests/test_steam_login.py`)

## [3.7.2] – 2026-12-31

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +4 (`tests/test_eta_text.py`, `tests/test_qt_tools.py`)

## [3.7.1] – 2026-12-31

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +11 (`tests/test_remote_live.py`)

## [3.6.8] – 2026-12-31

### Corrigé – Les mises à jour silencieuses gardent le raccourci du bureau, un échec du Setup est signalé
- **Ton bureau reste tel quel :** quand le Setup Windows s'exécute sans fenêtre, par exemple depuis un script ou un gestionnaire de paquets, une mise à jour ne supprime plus le raccourci du bureau. Celui que tu as supprimé toi-même ne revient pas non plus. Les mises à jour lancées depuis le programme n'ont jamais eu ce défaut.
- **Un échec s'appelle un échec :** si l'installation ne fonctionne pas, le Setup Windows sans fenêtre se termine désormais par un code d'erreur au lieu d'annoncer une réussite. La fenêtre du Setup sous Linux fait de même.

- **Tests:** +4 (`tests/test_combo_installer.py`, `tests/test_desktop_setups.py`)

## [3.6.7] – 2026-12-31

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +31 (`tests/test_game_night.py`, `tests/test_qt_night.py`)

## [3.6.6] – 2026-12-30

### Nouveau – Le dé à polices : une autre police toutes les quelques minutes, heures, jours, semaines ou mois
- **Une surprise programmée :** avec « Changer de police au hasard » sous « Polices », la fenêtre tire une nouvelle police toutes les 20 minutes, tous les 3 jours ou une fois par mois, comme tu veux. C'est désactivé au départ.
- **Tes règles :** choisis quelles polices participent (incluses, favorites, celles de ce PC ou toutes), quels genres, et si tout change, seulement les titres ou chaque partie séparément. Aucune ne revient avant que toutes soient passées.
- **Toujours un retour possible :** « Remettre ma police » dans l'avis, dans le menu de la zone de notification ou Ctrl+Maj+F ramène aussitôt ta police. Ces boutons sont toujours écrits dans la police habituelle, même si le dé tombe sur des hiéroglyphes.
- **Sans déranger :** seules participent les polices qui savent écrire ta langue, rien n'est chargé depuis Internet, et un changement attend tant que tu écris, fais défiler ou réponds à une question. L'idling ne remarque rien.
- **Essaie les polices avec ton texte :** sous « Polices », ton texte d'essai peut s'afficher à chaque ligne de la liste (« Aussi dans la liste »), avec des exemples tout prêts pour les lettres et les sosies comme 0 et O. Donne une étoile aux meilleures.
- **Des pages à part :** les paramètres se terminent maintenant par « Polices » puis « Langues ». Tu y ajoutes et retires des langues directement, sans autre fenêtre, et les dialectes auront leur propre liste.

- **Tests:** +44 (`tests/test_font_shuffle.py`, `tests/test_qt_font_dice.py`, `tests/test_qt_languages.py`)

## [3.6.5] – 2026-12-30

### Nouveau – Les langues et les polices ne dépendent plus que de leurs dossiers
- **Dépose le fichier et c'est prêt :** mets un fichier de langue dans `languages` ou une police dans `fonts`, et tu peux la choisir au prochain démarrage. Supprime-le et elle disparaît. Rien d'autre à modifier.
- **Un fichier manquant n'est pas un drame :** ce qui est abîmé ou absent est ignoré sans un mot, seul le journal le note. Si la langue choisie manque, le programme parle anglais, sinon une langue qu'il trouve ; si la police manque, il prend la police standard. Il démarre même quand les deux dossiers sont vides.
- **Chaque fichier parle pour lui-même :** un fichier de langue indique son nom, son sens d'écriture et sa façon d'écrire les nombres. La liste centrale a disparu, un fichier ne peut donc plus faire tomber les autres.
- **Tes propres fichiers restent :** le Setup, les mises à jour et les téléchargements n'y touchent pas. Si tu as modifié un fichier de langue du programme, ta version est gardée dans le dossier de données avant qu'une mise à jour ne la remplace.
- **Droit au dossier :** « Gérer les langues » a le nouveau bouton « Ouvrir le dossier ». Les langues sont maintenant par ordre alphabétique, l'anglais en premier.

- **Tests:** +19 (`tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_portable_builds.py`, `tests/test_qt_languages.py`)

## [3.6.4] – 2026-12-30

### Ajouté – Extension de navigateur : valeurs du marché sur les pages de Steam
- **Ce que valent les objets :** dans la recherche du marché et dans votre inventaire, une petite étiquette sur chaque objet indique ce que vous en tireriez après les frais et combien vous en avez. Les valeurs viennent de ce que le programme sait déjà : une page pleine ne coûte aucune requête à Steam. « ≈ » signale une valeur approximative tirée de la liste de tout le marché.
- **L'objet dont la page est ouverte :** prix, ce que vous recevez après les frais, nombre d'exemplaires, évolution sur 30 jours et sur un an, fourchette de la dernière année et ventes des dernières 24 heures.
- **Votre inventaire :** la page de l'inventaire indique combien d'objets vous avez et ce qu'ils rapportent après les frais.
- **Badges :** sur la page d'un badge, un clic récupère le coût des cartes manquantes pour le niveau suivant et pour le niveau maximal. Le bouton suivant ouvre la page d'achat de Steam avec ces cartes.
- **Regarder seulement :** l'extension n'achète, ne vend et ne confirme jamais rien, c'est vous qui le faites sur Steam. Chaque partie peut être désactivée, et vous choisissez le montant affiché sur les étiquettes et à partir de quel montant elles apparaissent.

- **Tests:** +14 (`tests/test_market_lookup.py`, `tests/test_browser_link.py`)

## [3.6.3] – 2026-12-30

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +11 (`tests/test_qt_rtl.py`, `tests/test_language_complete.py`, `tests/test_combo_installer.py`, `tests/test_desktop_setups.py`, `tests/test_roadmap.py`)

## [3.6.2] – 2026-12-30

### Corrigé – Les langues restent, les mods débranchés ne sont pas perdus, les programmes démarrent à coup sûr
- **Un fichier de langue abîmé laisse sa place :** le programme prend alors le bon fichier suivant au lieu d'afficher des trous. Un téléchargement raté ne bloque plus les autres, une erreur est signalée une fois et non sans cesse, et supprimer la langue affichée ne fait plus planter la fenêtre.
- **« Programmes pour tes jeux » ne se bloque plus :** un programme qui refuse de démarrer n'arrête plus les autres, et celui qui est en train de se fermer redémarre pour le jeu suivant. Un historique vidé reste vide. Sous Linux, les raccourcis et les scripts simples démarrent aussi.
- **Débranché ne veut pas dire disparu :** « Mods du Workshop » ne signale plus tes mods comme disparus simplement parce qu'un disque manque. Un mod qui ne tient plus ou qui est illisible n'interrompt plus la copie des autres.
- **« Polices » n'oublie rien :** les polices avec une apostrophe dans leur nom fonctionnent, une police sur un disque débranché reste choisie, et un disque plein ne te coûte plus la liste des polices chargées.
- **Occupé veut seulement dire occupé :** si « Pile de la honte », « Journal de jeu », « Téléchargements Steam » ou l'historique de jeu ne peuvent pas lire leur fichier un instant, ils ne le remplacent plus par une sauvegarde plus ancienne. Sous Windows, la fenêtre attend moins souvent pendant un enregistrement.

- **Tests:** +35 (`tests/test_companions.py`, `tests/test_diary.py`, `tests/test_downloads.py`, `tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_mods.py`, `tests/test_pile.py`, `tests/test_play_history.py`, `tests/test_qt_companions.py`, `tests/test_qt_fonts.py`, `tests/test_window_never_queues.py`)

## [3.6.1] – 2026-12-30

### Nouveau – La police de ton choix : 60 incluses, plus de 1 800 autres à la demande
- **À chaque partie sa police :** sous « Apparence » → « Polices », tu choisis avec quoi s'écrivent le texte, les titres, les listes et le code. La fenêtre change aussitôt, et un clic ramène la police habituelle.
- **Une liste qui supporte des milliers de polices :** chaque nom est écrit dans sa propre police, même avant de la charger. Cherche, filtre par type, origine et écriture, et essaie ta propre phrase dans la taille de ton choix.
- **Ne charge que ce qui te plaît :** 60 familles sont incluses. Plus de 1 800 polices libres de Google Fonts se chargent une par une avec « Charger », toujours vérifiées et avec leur licence.
- **Ta propre collection :** avec « Mes dossiers », tu montres tes dossiers de polices au programme. Ils sont seulement lus, rien n'y est modifié ni copié.
- **Pas de cases vides :** ce qu'une police ne sait pas écrire, comme l'arabe, le hindi ou le japonais, est écrit par une autre qui convient. Pour 19 écritures, de petites polices Noto sont incluses au cas où ton système n'en aurait pas.

- **Tests:** +27 (`tests/test_fonts.py`, `tests/test_qt_fonts.py`)

## [3.6.0] – 2026-12-30

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### Corrigé – Les notes ne sont jamais écrasées, et aucun lanceur ne perd ses jeux
- **Personne n'écrase ta note :** avant d'enregistrer, « Notes de jeu » regarde ce que contient le fichier entre-temps. Si un autre PC ou ton téléphone a modifié la note, le programme te le dit et ton texte reste dans la fenêtre.
- **Fermé veut dire enregistré :** la fenêtre d'une note ne se ferme que lorsque la note est vraiment enregistrée. Un fichier occupé un instant ou un autre compte Steam ne te coûte plus le texte, et il n'arrive jamais sur le mauvais compte.
- **Les rappels comptent juste :** la mise en veille et une horloge modifiée ne faussent plus le temps de jeu, et une note réécrite est de nouveau affichée.
- **Un fichier abîmé n'arrête personne :** si un fichier d'un lanceur est illisible, « Jeux d'autres boutiques » montre quand même tout ce qu'il y a dans les autres et garde le reste de la dernière fois. Jusqu'ici, tous les jeux de ce lanceur pouvaient manquer.
- **Seul le nouveau est nouveau :** un lanceur lu pour la première fois, une autre façon de comparer ou un deuxième PC avec le même dossier n'envoient plus de messages sur des jeux que tu as depuis des années.
- **Masqué reste masqué :** un jeu masqué n'apparaît plus dans « Jeux d'autres boutiques » quand il vient seulement de la bibliothèque familiale ou que ta bibliothèque se charge encore. Les heures ont une décimale : une demi-heure n'est plus « 0 h ».

- **Tests:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### Corrigé – Le Steam Cloud est vraiment copié, et le nombre de joueurs sait ce qui est habituel
- **Les copies se font vraiment toutes seules :** ouvrir « Sauvegardes dans le Steam Cloud » tous les quelques jours repoussait sans cesse la copie automatique. Et après une erreur, un arrêt ou la fermeture du programme, elle reprend au bout de quelques heures ou au démarrage suivant, pas des jours plus tard.
- **Une page en panne n'arrête personne :** si Steam ne peut pas afficher les fichiers d'un jeu, tous les autres sont copiés quand même. Et si Steam refait sa page, le programme ne prétend plus que la copie est complète.
- **Deux comptes, deux dossiers :** si deux comptes d'un même PC ont le même jeu, chacun reçoit son propre dossier. Jusqu'ici, l'un pouvait chasser les sauvegardes de l'autre des anciennes versions.
- **Noms étranges, dossiers profonds :** les fichiers dont l'adresse contient des accents ou des espaces arrivent, tout comme les chemins très longs sous Windows.
- **Plus d'attente sans fin :** un lecteur réseau qui ne répond jamais ne garde plus le PC allumé. Et un jeu ouvert pendant que Steam est encore interrogé affiche maintenant ses fichiers au lieu d'une liste vide.
- **« Nombre de joueurs » apprend même en regardant rarement :** avec un contrôle tous les cinq jours ou moins souvent, le nombre habituel n'était jamais connu. Les jeux sans réponse ne bloquent plus les autres, et un jeu qui se réveille à partir de zéro est tout en haut.
- **Désactivé veut dire désactivé :** si tu coupes « Nombre de joueurs » pendant un contrôle, il s'arrête aussitôt. Les grandes bibliothèques ne figent plus la fenêtre à l'enregistrement, et rien n'est perdu à la fermeture.

- **Tests:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### Corrigé – Les options de lancement restent intactes, les mots de passe cachés, et aucun DLC ne manque
- **Les mots de passe restent sur le PC :** « Options de lancement » les masque désormais aussi pour le téléphone lorsqu'ils sont entre apostrophes, après un point-virgule ou dans une adresse web.
- **Seul ce qui manque est ajouté :** un modèle `-novid -nojoy` n'écrit plus `-novid` deux fois. Les variables comme `PROTON_LOG=1` restent tout devant, sinon le jeu n'aurait pas démarré.
- **Rien n'est supprimé par erreur :** si tu modifies plusieurs jeux aux options différentes et valides la ligne vide avec OK, tout reste tel quel. Retirer quelque chose ne touche plus les jeux qui ne l'avaient pas.
- **Prêt tout de suite :** les options de lancement s'ouvrent aussi avant le chargement de ta bibliothèque. Ce que tu changes dans Steam est remarqué même si une autre modification attend encore.
- **« DLC de tes jeux » sur un serveur :** sans fenêtre, la page annonçait toujours l'absence de connexion à Steam. Tes DLC y apparaissent maintenant aussi.
- **Chaque DLC compte :** les jeux de plus de 500 DLC étaient tronqués, Train Simulator en a presque 900. Et avec des milliers de promotions, la fenêtre ne se fige plus pendant des secondes.
- **Pas de fausse alerte :** si tu changes le pays de la boutique, chaque DLC n'est plus annoncé comme nouvelle promotion. Une option changée pendant un contrôle n'est plus oubliée.

- **Tests:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### Corrigé – L'idle revient toujours après un téléchargement, et « Tout arrêter » atteint chaque question à Steam
- **Céder la place finit toujours :** si un dossier Steam ne répondait plus, par exemple un lecteur réseau éteint, l'idle pouvait rester en pause pour toujours. La durée maximale réglée s'applique maintenant dans tous les cas.
- **« Téléchargements Steam » en manque moins :** une petite mise à jour commencée et finie entre deux contrôles figure maintenant dans la liste. Les jeux ignorés comptent quand même pour savoir si Steam est occupé, et une horloge reculée ne fausse plus la vitesse.
- **Les options agissent aussitôt :** désactiver la surveillance met aussi fin à la pause de l'idle et ne garde plus le PC éveillé. La durée de conservation de la liste s'applique tout de suite, et un contrôle à la main montre son résultat même sans surveillance.
- **« Tout arrêter » atteint tout :** les questions pour « Plus en vente » s'arrêtent aussi. Changer une autre option ne relance plus celles sur votre niveau Steam. Pendant un changement de compte ou hors ligne, la boutique reste tranquille.
- **« Plus en vente » demande moins :** si la boutique omet un jeu dans sa réponse, elle est interrogée de nouveau au plus tôt après une heure, et non toutes les 30 secondes. Une boutique qui ne connaît que peu de vos jeux n'est plus prise pour une boutique modifiée.
- **Les notes restent :** si un jeu manque un moment dans votre bibliothèque, le jour où il a disparu de la boutique est gardé 90 jours.

- **Tests:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### Corrigé – « Vitrine à trophées » se remplit sans le mode succès, et « Pile de la honte » connaît votre vrai rythme
- **« Vitrine à trophées » ne reste plus vide :** elle ne connaissait que les jeux dont le mode succès avait déjà compté les succès. Elle interroge maintenant Steam sur chaque jeu, et de nouveau à chaque passage sur les jeux joués récemment.
- **Le premier compte aussi :** le premier succès d'un jeu, et tout ce qui vient d'un jeu tout juste commencé, apparaît maintenant parmi les derniers et dans les messages. Avant, il fallait que le jeu en ait déjà un.
- **Moins de fausses alertes :** un seul jeu dont Steam ne dit rien ne fait plus passer votre profil pour privé. Une bibliothèque vide ne vide plus la vitrine, et un jeu avec cinquante succès à 0,0 % ne cache plus les autres.
- **« Tout arrêter » reste valable :** changer une option ne relance plus les questions à Steam. Ce qui a été lu avant l'arrêt est tout de même signalé.
- **« Pile de la honte » sépare les comptes :** si vous changez de SteamID pendant la lecture de la liste, les heures d'un compte n'arrivent plus dans les notes de l'autre.
- **Un rythme plus juste :** ce que vous avez joué sur un Steam Deck ou un autre PC compte maintenant pour « Pile de la honte ». Les jeux ajoutés reçoivent tout de suite leur durée, et une durée saisie pendant la lecture n'est plus perdue.

- **Tests:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### Corrigé – « Faire de la place » et « Journal de jeu » disent la même chose, et rien ne part sans question
- **Partout les mêmes heures réelles :** « Faire de la place », « Journal de jeu » et « À quoi je joue aujourd'hui ? » retirent maintenant l'idling de la même façon. Un jeu mis en idling depuis le chargement de la bibliothèque avait trop peu d'heures réelles, ou semblait tout juste joué.
- **Joué d'abord, idling ensuite :** Steam ne garde que la dernière date. « Faire de la place » demande maintenant au journal quand vous avez vraiment joué ; un tel jeu n'est plus proposé comme oublié.
- **Toujours une question d'abord :** les deux listes de jeux installés demandent avant de transmettre quoi que ce soit à Steam, même s'il y a une copie. Une copie incomplète des sauvegardes ne compte plus. Steam redemande ensuite lui-même.
- **« Tout arrêter » reste valable :** une page ouverte sur le téléphone ne relance plus aussitôt la lecture. Une liste de plus de dix minutes est relue quand vous la regardez, et une bibliothèque que Steam connaît sous deux noms compte une fois.
- **Le journal** trouve votre compte même s'il n'est connu que plus tard, retire tout de suite les sessions trop anciennes et se remplit dès que la bibliothèque est chargée.
- **Téléphones :** un téléphone qui ne peut pas voir une page ne peut plus non plus utiliser ses boutons. Cela vaut pour « Faire de la place », « Journal de jeu », les sauvegardes, les captures, le niveau Steam, le contrôle de Steam, les prix et la liste de souhaits.

- **Tests:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### Corrigé – Copies de captures plus sûres et un contrôle de Steam plus discret
- **Rien n'est jamais remplacé :** une copie est écrite à côté de sa place, comparée à l'original et ne reçoit son nom qu'ensuite. Si un autre programme y dépose au même moment un fichier du même nom, les deux restent.
- **Une image abîmée n'arrête rien :** une capture illisible, ou un jeu dont le dossier refuse les fichiers, ne bloque plus les images des autres jeux. Un disque plein est maintenant indiqué comme cause.
- **Le dossier :** « Recopier ce qui manque » s'assure d'abord que le dossier est accessible avant d'oublier quoi que ce soit. Un dossier situé dans celui de Steam est reconnu même sous un autre nom, par exemple par un lien.
- **Le contrôle de Steam interroge avec retenue :** il y a une pause entre deux requêtes. Si Steam dit que c'est trop, cette adresse est laissée tranquille pendant 15 minutes, même si vous lancez le contrôle à la main.
- **Le second regard** ne redemande que ce qui était douteux, pas tout. Une question interrompue en route ne compte plus comme « Steam a changé quelque chose ».
- **« Tout arrêter »** laisse le contrôle de Steam arrêté même si vous modifiez une de ses options juste après.

- **Tests:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### Corrigé – Des sauvegardes qui restent sûres
- **Vérifiée avant de compter :** chaque sauvegarde terminée est relue avant d'être conservée. Une sauvegarde vide ou abîmée ne passe plus pour une vraie, et les fichiers illisibles sont nommés.
- **Restaurer tout ou rien :** la sauvegarde est d'abord vérifiée, et vos parties ne sont remplacées que lorsque chaque fichier est prêt. Un disque plein ne laisse plus une moitié de partie.
- **Rangement :** la sauvegarde qui vient d'être faite reste toujours, les incomplètes n'évincent plus les complètes, et deux comptes Steam sur un même PC ne s'évincent plus.
- **Extinction et déplacement :** le PC ne se met en veille ou ne s'éteint qu'une fois le jeu que vous venez de quitter sauvegardé. Pendant le déplacement du dossier des sauvegardes, les nouvelles attendent.
- **« Tout arrêter »** termine maintenant aussi une sauvegarde lancée à la main, après le jeu en cours. Une lecture arrêtée de votre niveau Steam ne recommence plus une demi-minute plus tard.
- **Prix souhaités :** les jeux offerts sont signalés, un souhait fixé avant le premier prix connu garde sa valeur, et après un changement de pays vous êtes de nouveau averti des offres. Les longues listes reçoivent le prix le plus bas de chaque jeu.
- **Niveau Steam :** si un autre compte est connecté sur le site de Steam, ses cartes ne sont plus mélangées à votre niveau.

- **Tests:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### Corrigé – Ce qui est arrêté reste arrêté
- **Veille des cartes :** les jeux arrêtés à la main ou avec « Tout arrêter » restent vraiment au repos jusqu'à l'arrivée de nouvelles cartes. Avant, elle pouvait les relancer aussitôt.
- **« Tout arrêter » et la fermeture** arrêtent maintenant aussi la vérification des 100 % perdus et la lecture des prix payés. Un passage interrompu est rattrapé plus tard au lieu de compter comme fait, et le message sur un délai de remboursement ne se perd plus.
- **Changement de compte Steam :** les prix payés et les cartes d'un compte n'apparaissent plus dans l'autre, et votre statut auprès des amis est rétabli avant la fermeture de Steam.
- **Protection du remboursement :** si la veille continue après un changement de compte, elle laisse toujours de côté les jeux encore remboursables.
- **Un message honnête :** si la veille a laissé des jeux de côté, elle ne dit plus que toutes les cartes sont récoltées.

- **Tests:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### Corrigé – Une vente n'est plus interrompue
- **Vente de l'inventaire :** tant que vos objets sont mis en vente, le PC reste allumé, les mises à jour attendent et une question s'affiche avant de quitter. Avant un changement de compte Steam, la vente est arrêtée proprement.
- **Temps restant d'une vente :** il s'arrête quand vous mettez la vente en pause ou devez d'abord confirmer des annonces. Avant, il continuait à diminuer.
- **Les jeux masqués restent hors des messages :** les actualités et les 100 % perdus ne les nomment plus, et les nombres sur les boutons correspondent aux listes.
- **Succès des amis :** les amis qui cachent leurs heures sont relus en entier, les nouveaux succès apparaissent donc. Une réponse vide de Steam ne compte plus comme « aucun succès ».
- **Actualités :** un ancien article peut être remis en non lu, même avec des milliers d'articles.

- **Tests:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### Corrigé – Le journal des modifications affiche de nouveau les bons textes
- **Après le passage depuis une ancienne 5.x :** la fenêtre montrait les textes d'anciennes versions qui portaient autrefois le même numéro. Le programme reconnaît maintenant ces restes tout seul et charge les bons textes. Les mises à jour automatiques ne restent plus désactivées à cause d'une ancienne note.
- **L'indication « s'affiche en anglais »** n'apparaît plus que pour les versions où quelque chose est vraiment en anglais.
- **Nouveau bouton « Supprimer et reconstruire »** sous la liste des versions : il supprime seulement les textes enregistrés du journal et les recharge. Les réglages et les temps de jeu ne sont pas touchés, et sans Internet les anciens textes restent.
- **Tests:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### Ajouté – Extension de navigateur : prix et prix le plus bas dans le magasin
- **Prix et prix le plus bas :** sur la page du magasin d'un jeu que vous n'avez pas encore, l'encadré montre le prix du jour, le prix le plus bas de tous les temps avec sa date et l'écart entre les deux. Au prix le plus bas, il devient vert. Il faut pour cela votre propre clé gratuite IsThereAnyDeal dans les paramètres de prix du programme.
- **Sans clé :** l'encadré montre le prix le plus bas que le programme a vu lui-même, et depuis quand il regarde. Il ne prétend pas que c'est le plus bas de tous les temps.
- **Réglable :** désactivez-le dans le programme ou dans l'extension, affichez-le aussi pour vos propres jeux et choisissez à quelle distance du prix le plus bas l'encadré devient vert.
- **Devises :** les prix en zlotys, francs, dollars canadiens et bien d'autres sont maintenant reconnus au lieu d'être pris pour des euros ou des dollars américains.
- **Tests:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### Corrigé – Les plans de temps de jeu ne restent plus bloqués
- **Blocs avec « Comme indiqué dans la playlist » :** si la playlist visait un prix par heure ou la fin du jeu, le bloc attendait sans fin et rien ne démarrait. Il tourne maintenant, et les réglages montrent les options correspondantes.
- **Un nouvel objectif vaut pour chaque jeu :** après plus d'heures, un autre plan ou un nouveau tirage, les jeux déjà passés restaient « terminés ». Ils continuent maintenant jusqu'au nouvel objectif.
- **Anciennes applis mobiles et ligne de commande :** changer les heures ne change que les heures. Avant, le bloc pouvait devenir d'un autre type.
- **Sans fenêtre (serveur) :** un plan envoyé du téléphone avec un prix pour objectif charge maintenant ses prix tout de suite.
- **Calculateur de rattrapage :** les liens Steam contenant un « = » sont acceptés.

- **Tests:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### Sécurité – Alertes de sécurité vérifiées et failles corrigées
- **Dossiers (Linux) :** un chemin relatif dans `XDG_CONFIG_HOME` ou `XDG_DATA_HOME` est maintenant ignoré, comme le veut la norme. Avant, les réglages et la clé pouvaient se retrouver dans le dossier depuis lequel le programme était lancé.
- **Chemins venus de l'extérieur :** les dossiers des variables système, le dossier Steam et la bibliothèque Steam passent maintenant par un contrôle commun qui n'accepte que les chemins complets. Vos données restent où elles sont.
- **Navigateur de connexion (Linux, macOS) :** avant la connexion, seul un navigateur de connexion resté ouvert par ce programme est fermé. Avant, un autre programme avec un chemin semblable dans sa commande pouvait aussi être touché.
- **AppImage :** la ligne de commande ne se relance que depuis un vrai fichier `.AppImage`.
- **Plugin Steam Deck :** deux failles signalées dans un outil de construction sont corrigées. Le plugin lui-même ne change pas.

- **Tests:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +21 (`tests`)

## [3.0.9] – 2026-12-27

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +31 (`tests`)

## [3.0.7] – 2026-12-27

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +52 (`tests`)

## [3.0.6] – 2026-12-27

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### Nouveau – Des listes de même taille dans chaque mode, et seulement des lignes entières
- **Une seule taille :** les listes du temps de jeu, des succès et des packs gratuits ont maintenant exactement la même hauteur, rien ne saute quand vous changez de mode. Au choix, cela vaut pour toutes les pages avec une grande liste.
- **Un zoom qui s'aligne :** chaque cran montre exactement une ligne de plus ou de moins, et les lignes remplissent la liste. Plus aucune ligne n'est coupée en bas, quelle que soit la taille de la fenêtre.
- **Ligne par ligne :** le défilement s'arrête toujours sur une ligne entière, désormais aussi après avoir tiré la barre. La fin de la liste est elle aussi une ligne entière.
- **Un seul endroit :** *Paramètres → Apparence → Taille des listes et lignes entières*. Vous y choisissez aussi un nombre fixe de lignes pour tous les modes, les lignes par cran de zoom et les lignes par cran de molette.
- **Tests:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +35 (`tests`)

## [3.0.2] – 2026-12-27

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### Modifié – Chasseur de classement : places et heures dans une seule liste, cartes de chiffres en haut
- **Une liste au lieu de deux :** les prochaines places et les objectifs en heures sont réunis dans une liste triée par heures. Chaque ligne montre la place et les heures côte à côte. Pour un objectif comme 20 000 h, vous voyez aussi à quelle place il mène (≈ = estimation).
- **Plus facile à lire jusqu'au bout :** une ligne sur deux est colorée et la ligne sous la souris ressort. *Paramètres → Chasseur de classement → Colorer en alternance la liste des places et des objectifs* propose lignes, colonnes, les deux ou rien.
- **La vue d'ensemble d'abord :** les cartes avec les titres, le temps de jeu total, la valeur du compte et les succès sont maintenant au-dessus du chasseur de classement. Cela peut être désactivé (*Afficher les cartes de chiffres au-dessus du chasseur de classement*).
- **Meilleure estimation :** une progression rapide ou lente ne fausse plus les places proches du top 100, et chaque ligne utilise le rythme affiché au-dessus de la liste.
- **Tests:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +11 (`tests`)

## [2.9.8] – 2026-12-27

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### Ajouté – Assistant de configuration : les réglages les plus importants, étape par étape
- **Au premier démarrage**, il pose une question à la fois, en neuf petites étapes : langue, compte Steam, temps de jeu, apparence, téléphone, IA, images et ce qui se passe à la fermeture de la fenêtre. De bonnes suggestions sont déjà choisies ou marquées « recommandé ».
- **Rien n'est obligatoire :** « Passer » le ferme à tout moment, et tout peut être modifié plus tard dans les paramètres. Ceux qui utilisent déjà le programme ne sont pas dérangés. Vous le retrouvez à tout moment dans les paramètres, sous « Général ».
- **Arabe :** les cercles des choix sont maintenant à droite et leur texte n'est plus coupé.
- **Tests:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### Modifié – Télécommande mobile : tout sur une page claire, avec un seul QR code
- **Trois étapes de haut en bas :** activer, choisir où utiliser le téléphone, l'associer. Vos téléphones associés sont juste en dessous. Tout ce qui est rare est rangé sous « Avancé ».
- **« Seulement à la maison » ou « À la maison et en déplacement » :** Cloudflare n'est plus un second monde à côté de votre Wi-Fi, il s'y ajoute. À la maison, tout continue de passer par le Wi-Fi.
- **Un QR code au lieu de deux :** la page montre toujours celui qui correspond à votre choix. Avec « À la maison et en déplacement », vous le scannez une fois, puis le téléphone passe tout seul du Wi-Fi à la boîte aux lettres.

## [2.8.8] – 2026-12-26

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### Modifié – Chasseur de classement : comptes à rebours sobres, un deuxième objectif et le total en jours
- **Compte à rebours sans tuiles :** le temps jusqu'à la prochaine étape s'écrit maintenant comme le temps de jeu total, sur une ligne sobre : 3 jours · 21 h · 47 min · 49 s. Toute la zone est plus compacte.
- **Deux objectifs à la fois :** à côté de la prochaine étape, un deuxième compte à rebours va vers un objectif lointain, 100 000 heures sauf réglage contraire (*Réglages → Chasseur de classement → Deuxième objectif à côté, en heures*, 0 = désactivé). Dans une fenêtre étroite, les deux sont l'un sous l'autre.
- **Le total en jours :** sous le temps de jeu total figure « = 730,4 jours au total ». C'est le même temps converti, rien à ajouter. Au choix, il est réparti en jours, heures, minutes et secondes, ou désactivé (*Convertir en dessous le temps de jeu total en jours*).
- **Tests:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### Ajouté – Une extension de navigateur montre sur les pages Steam où en est un jeu ici
- **Un encadré sur la page du jeu :** dans le magasin, la communauté et les cartes à échanger, vous voyez heures, objectif, succès et si le jeu tourne. Un clic le lance ou l’arrête. S’il est dans votre liste gratuite, l’encadré le dit aussi.
- **De petites marques sur les images :** dans la recherche, les listes et la page d’accueil, chaque jeu de votre bibliothèque porte ses heures. ▶ = en cours, ✓ = objectif atteint.
- **L’icône dans le navigateur :** elle montre combien de jeux tournent. Un clic les affiche, en arrête un seul, et lance ou arrête le temps de jeu.
- **Comment l’obtenir :** Paramètres → Extension de navigateur → « Installer l'extension » montre les trois étapes. Elle fonctionne dans Chrome, Edge, Brave, Opera, Vivaldi et Firefox. Elle n’est pas encore dans les boutiques des navigateurs, vous la chargez donc depuis un dossier ; après une mise à jour du programme, elle se renouvelle seule. Firefox l’oublie à la fermeture.
- **Privé :** elle ne parle qu’au programme du même PC, avec sa propre clé. Elle ne voit ni mots de passe ni connexion Steam et ne peut pas débloquer de succès. Si vous voulez, elle regarde seulement.
- **Tests:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### Corrigé – Le Setup n'abandonne plus à cause d'un programme déjà terminé
- **Les restes n'arrêtent plus le Setup :** Windows garde parfois un programme terminé dans sa liste jusqu'au prochain redémarrage. Le Setup voulait le fermer, n'y arrivait pas et s'arrêtait sans rien changer. Il voit maintenant que le programme est terminé et continue.
- **Un échec se voit :** la dernière page montre une croix, dit « Échec » au lieu de « Terminé », et donne la raison et la marche à suivre.
- **Noms de fichiers plus courts :** les téléchargements n'ont plus « Python-Tkinter » dans leur nom. Seuls les deux fichiers de mise à jour le gardent, car les anciennes versions le cherchent. La page de la version les montre sans.
- **Les nouvelles installations** vont dans le dossier « Steam Idle Automation ». Les installations existantes restent à leur place.
- **Tests:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### Corrigé – Une seule entrée dans la barre des tâches et le menu Démarrer de Windows
- **Plus de restes dans les paramètres de la barre des tâches :** les entrées comme « SteamIdleAutomation.exe.sia-old7 » sont supprimées. Elles venaient des mises à jour de l’ancienne fenêtre. Les entrées des autres programmes ne sont pas touchées.
- **L’icône reste activée :** si vous l’avez activée dans les paramètres de la barre des tâches et que Windows l’oublie, le programme la réactive. Si vous la désactivez, elle reste désactivée. Nouveau réglage : « Garder l'icône activée dans les paramètres de la barre des tâches ».
- **Un seul raccourci, nommé « Steam Idle Automation » :** plus de « Python/Tkinter » dans le menu Démarrer, sur le bureau et dans « Applications installées ». Les copies installées se renomment d’elles-mêmes. La désinstallation passe par « Applications installées ».
- **Tests:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### Corrigé – Mode autodestruction sur Mac
- **La mémoire du Mac s’affiche :** l’avertissement rouge et le journal indiquent aussi sur Mac la mémoire libre et totale ainsi que la charge du processeur. Avant, il n’y avait qu’un tiret, et la limite « Frein d'urgence » n’agissait jamais.
- **Après un plantage :** l’application reconnaît aussi sur Mac si tout l’ordinateur a redémarré ou si elle seule avait planté.
- **Tests:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### Ajouté – Steam Replay dans le bilan de l’année
- **Une sixième page, « Steam Replay » :** le bilan de l’année montre aussi ce que Steam a compté : heures, jeux, succès, jours d’affilée, heures par mois et jeux les plus joués, à côté de ce que l’app a enregistré.
- **Rien d’estimé :** Steam compte du 1er janvier au 14 décembre sur tous vos appareils, l’app seulement ce qu’elle a lancé sur ce PC. La page le précise. Si Steam ne donne aucun chiffre, elle dit pourquoi, et un bouton ouvre le Replay sur le site de Steam.
- **En toute honnêteté :** la lecture a été testée avec de vrais Replays publics. Un Replay privé demande votre connexion Steam ou votre clé Web API ; cela n’a été testé qu’avec un Steam simulé.
- **Tests:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### Corrigé – Titres erronés dans les réglages
- **Les bons noms sont de retour :** « Téléphones associés » s’appelait « Historique des prix » et « Connexion à Steam avec le téléphone » s’appelait « Playlists », avec la mauvaise explication. Deux parties de l’application utilisaient le même nom interne pour des textes différents.
- **Cela n’arrivera plus :** un nouveau test trouve les noms internes utilisés deux fois.
- **Mode autodestruction :** quand vous fermez l’avertissement rouge, sa clé de démarrage est jetée aussitôt. Jusqu’ici, elle restait valable jusqu’à la disparition de la fenêtre.
- **Tests:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### Ajouté – Échanger des cartes en double avec des amis
- **« Échange de cartes » dans l’inventaire :** l’application compare tes cartes en double avec les inventaires publics de tes amis et liste des échanges un contre un, toujours même jeu et même type. Tu peux ajouter d’autres personnes avec leur lien d’échange.
- **Elle ne fait que regarder :** l’application n’envoie, n’accepte et ne confirme jamais d’offre. Elle montre la liste exacte et ouvre la page d’échange de Steam dans ton navigateur ; tu composes l’offre, l’envoies et la confirmes toi-même. Un message pour le chat est prêt à copier.
- **« Échanger des cartes » dans les réglages :** ce que chacun peut recevoir, les exemplaires à garder, cartes brillantes, badges terminés, limite de prix, jeux ignorés et pause entre deux inventaires. Dans une fenêtre étroite, l’inventaire montre désormais une liste au lieu d’onglets coupés.
- **Tests:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### Corrigé – Plantage rare à l'ouverture ou à la fermeture de la fenêtre
- **La mémoire est toujours nettoyée au bon endroit :** Depuis la 2.2.8, tant que la fenêtre est ouverte, seul le fil qui la dessine nettoie la mémoire. Au démarrage et à la fermeture, un autre fil pouvait encore le faire et démonter une fenêtre qui n'est pas la sienne. La règle vaut maintenant de la première fenêtre jusqu'à la toute fin.
- **Pourquoi c'est important pour les mises à jour :** Pendant que l'ancienne version se ferme, elle passe le relais à la nouvelle. Un plantage à ce moment aurait pu empêcher ce passage.
- **Tests:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### Ajouté – Une liste de suivi avec alerte de prix pour le marché Steam
- **« Liste de suivi » dans l’inventaire :** ajoute des objets d’un clic droit, depuis ton inventaire ou tout le marché, ou par le lien d’une page du marché. Pour chacun, tu choisis un prix souhaité minimal et maximal, une variation en pour cent, la période et un intervalle propre.
- **Elle ne fait que prévenir :** l’alerte n’achète et ne vend jamais rien et interroge Steam sans ta connexion. Elle se déclenche une fois, est prête à nouveau quand le prix est revenu, et arrive sur le PC et le téléphone. Pendant les heures calmes, elle attend leur fin.
- **« Alerte de prix » dans les réglages :** fréquence, prix pris en compte, nombre de vérifications de suite, rappels, heures calmes et pause entre deux questions. Si c’est trop pour Steam, elle ralentit d’elle-même.
- **Tests:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### Ensembles de succès avec objectifs
- **Onglet « Ensembles » :** Clic droit sur un jeu → succès → « Ensembles ». Chaque mise à jour, DLC ou classe que Steam présente comme un ensemble a sa ligne avec une barre, ce qui reste et ce qui est hors de portée.
- **Un objectif par ensemble :** 50%, un nombre ou 0 pour ne pas y toucher. « Débloquer jusqu'à l'objectif » débloque exactement cela, par défaut les plus courants d'abord.
- **Le mode automatique le respecte :** Quand tous les ensembles sont à l'objectif, le jeu est coché et sa place passe au suivant. Un nouvel objectif le rouvre.
- **À la main aussi :** Les succès d'un DLC manquant et les succès archivés portent un 🧩 et sont ignorés lors du déblocage manuel, comme le faisait déjà le mode automatique.
- **Un résultat honnête :** Après l'enregistrement, le programme vérifie et dit combien de succès ont été ignorés, refusés ou annulés par Steam.
- **Tests:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### Ajouté – Sauvegardes des jeux hors Steam, registre plus sûr
- **Jeux hors Steam :** L'onglet *Sauvegardes* trouve maintenant aussi celles des jeux que vous avez ajoutés vous-même à Steam et des jeux situés dans les dossiers que vous indiquez. Il les cherche dans la base Ludusavi (environ 2 700 jeux absents de Steam, plus ceux qui existent aussi ailleurs).
- **Mes propres jeux :** Pour tout ce qu'aucune liste ne connaît, saisissez un nom et choisissez les dossiers ou fichiers. La copie et la restauration fonctionnent comme pour tout autre jeu. Les disques entiers et les dossiers comme Documents sont refusés.
- **Restauration sûre du registre :** Avant une restauration, les clés de registre actuelles sont désormais copiées aussi, et la question affiche les clés. Seules les clés que la base attribue à ce jeu sont écrites ; tout le reste d'une copie est ignoré. Si une partie de la copie est abîmée, rien n'est modifié.
- **Plus de valeurs coupées :** Les jeux Unity stockent certains nombres sous une forme inhabituelle que les copies coupaient en deux. Ils sont maintenant conservés octet par octet. Nouvelles options : clés communes à tous les utilisateurs, garder les valeurs plus récentes ou restaurer à l'identique, limite de taille. Les sauvegardes dans le registre des jeux lancés avec Proton sous Linux ne sont pas encore prises en charge.
- **Tests:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### Corrigé – La fenêtre se figeait alors que seul l'arrière-plan travaillait
- **Free Packages :** La page relisait sans cesse la longue liste de paquets de Steam dans la fenêtre même. Cela se fait maintenant en arrière-plan, et seulement quand Steam a modifié la liste.
- **Inventaire et statistiques :** Les prix après frais sont calculés une fois par prix au lieu d'une fois par ligne. Les statistiques sont comptées à côté de la fenêtre.
- **Aucun jeu perdu lors d'une mise à jour :** Si Windows ou un outil de nettoyage avait vidé le dossier temporaire, certains jeux ne pouvaient pas être transmis à la nouvelle version. Le dossier est maintenant simplement recréé.
- **Le journal nomme le coupable :** Si la fenêtre ne répond pas pendant plus de 1,5 seconde, le journal note aussi quelle autre partie du programme était occupée.
- **Tests:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### Corrigé – « 19 pas encore chargés » alors que tout était là
- **Un compte juste :** Les paquets du flux en direct et les DLC gratuits étaient dans la liste, mais pas dans le nombre *chargés*. La page réclamait donc des paquets qu'aucun clic ne pouvait charger. Désormais, tout ce qui est dans la liste compte, et il ne manque quelque chose que tant que la recherche n'est vraiment pas terminée.
- ***Tout charger* répond :** Pendant l'ajout de paquets ou l'attente de Steam, un clic n'affichait rien du tout. Un court message donne maintenant le résultat.
- **Tests:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### Nouveau – Chaque jeu amène ses DLC gratuits
- **Le jeu d’abord, ses DLC juste derrière :** à chaque jeu ajouté, le programme demande à Steam lesquels de ses DLC sont gratuits et les place ensuite dans la file. Le jeu de base est donc déjà là, et « nécessite le jeu de base » ne leur arrive plus.
- **Les jeux que vous avez déjà :** ils sont parcourus en arrière-plan, puis de nouveau après 14 jours. Les trouvailles figurent dans la liste avec leur nombre de succès. Tout ce qui est payant est écarté.
- **Gratuit, mais seulement via Steam :** certains DLC gratuits n’ont pas de paquet sur le web, seul Steam peut les ajouter. Ils restent parmi les ignorés, un clic droit les ouvre dans Steam, et le programme peut le faire seul sur demande.
- **À vous de choisir :** neuf options dans le nouveau bloc *DLC gratuits de vos jeux* : quels jeux, ce qui passe devant, ce qui est ajouté sans démarrer, les messages et la fréquence des vérifications.
- **Tests:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### Corrigé – Bloqué à 244 sur 1001 : le reste appartient à un DLC
- **La session continue :** Steam ne débloque pas les succès d’un DLC absent de ton compte, et le programme frappait pourtant à chaque porte. Il demande maintenant d’abord à Steam, les laisse de côté, coche le jeu dès que tout le reste est débloqué et donne sa place au suivant. Les succès archivés par le développeur sont aussi ignorés.
- **« DLC manquants » :** un bouton au-dessus de la liste des succès montre chaque DLC concerné avec son jeu, le nombre de succès et le prix. Un DLC gratuit s’ouvre dans Steam d’un clic ; le programme n’achète et n’ajoute jamais rien tout seul.
- **Revient tout seul :** dès que le DLC est sur le compte, 10 minutes après l’avoir ouvert dans Steam ou après 7 jours, le jeu est de nouveau ouvert. Tout se règle ou se désactive.
- **Pas de pause après un refus :** si Steam refuse un succès, le programme n’attend plus avant le suivant.
- **Tests:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### Ajouté – L’historique des prix de tout le marché
- **« Historique des prix de tout le marché » (désactivé par défaut) :** charge ce que chacun des quelque 460 000 objets a coûté depuis qu’il existe : les tiens d’abord, lentement et sans ta connexion. Cela demande environ six à sept semaines de fonctionnement et un demi-gigaoctet ; le programme calcule les deux avant de démarrer. Il reprend après chaque redémarrage, peut être suspendu et attend pendant que ton inventaire ou la liste du marché se charge. Étendue, ordre, durée, rythme et taille se règlent.
- **« Fréquence des mises à jour » :** tes objets (chaque jour) et tout le marché (tous les 7 jours, 30 auparavant) ont chacun leur intervalle, de chaque jour à chaque année ou seulement à la main. Avant de charger tout le marché chaque jour, le programme avertit avec des chiffres : environ 14 Go par mois.
- **Chargé une fois, prolongé sans frais :** ensuite, chaque mise à jour de la liste du marché ajoute le nouveau prix. La vue du marché a une colonne sur 30 jours, et un graphique s’ouvre sans redemander à Steam.
- **Tests:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### Modifié – Tous les réglages de cache au même endroit
- **Tout sous Paramètres → « Cache et catalogue Steam » :** les options de l’inventaire, de l’historique, des prix du marché, des packs de jeux, de ProtonDB, de la durée des jeux, des taux de succès, de la famille, des classements, des pings et des images étaient dispersées sur d’autres pages et fenêtres. Elles sont maintenant ici, triées par thème ; toutes vos valeurs restent inchangées.
- **Vite trouvé :** des boutons en haut mènent à chaque thème. La recherche trouve aussi l’historique de vos objets, et un résultat mène directement au bon endroit.
- **L’historique est plus facile à charger :** à côté de ses options, des boutons permettent de le voir, de lire l’inventaire maintenant et de charger l’historique des prix. Les anciens endroits gardent un bouton vers les réglages du cache.
- **Tests:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### Corrigé – Blocages pendant le chargement de l’inventaire
- **Plus d’arrêts :** avec un grand inventaire, la fenêtre pouvait se figer plusieurs secondes, encore et encore, pendant le chargement des prix ou de leur historique. La liste se remplit maintenant environ 14 fois plus vite dans notre mesure avec 1 137 lignes, et rien n’est calculé tant qu’une autre page est ouverte.
- **Le marché Steam dit pourquoi il attend :** il fait une pause pendant que votre inventaire interroge Steam, mais affichait seulement qu’il demandait quels jeux ont un marché. Il indique maintenant qu’il attend et que rien n’est perdu.
- **Reprise immédiate après un redémarrage :** il continue tout de suite à l’endroit enregistré, sans redemander la liste des jeux.
- **Tests:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **Réglages plus clairs :** « Tout recharger automatiquement » s’appelle maintenant « Mettre à jour automatiquement », pour le marché Steam et pour les packs. Sur le marché Steam, rien n’est supprimé. La carte du marché indique aussi quel jeu elle lit : elle commence par Steam lui-même.
- **Tests:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### Ajouté – Un journal de bord pour l’inventaire
- **Chaque objet a un historique (désactivé par défaut) :** une fois activé, chaque lecture de l’inventaire note avec date et heure ce qui est nouveau, parti, en plus, en moins, plus cher ou moins cher. Si Steam ne donne pas l’inventaire d’un jeu, celui-ci ne compte pas comme parti. La période d’avant ne peut pas être rattrapée.
- **« Historique » :** une nouvelle vue liste tous les changements ; « Ce qu'il y avait un jour donné » montre ce que vous aviez n’importe quel jour et ce que cela valait alors. Un clic droit sur un objet puis « Quantité et prix dans le temps » montre son graphique, sa liste et l’export en CSV.
- **Vous choisissez la durée :** 3, 7, 14 ou 30 jours, 3 ou 6 mois, 1 an, tout, ou un nombre de jours au choix ; pour tous les objets ou pour un seul. Une durée plus courte demande avant de supprimer les entrées plus anciennes. L’inventaire peut être lu tout seul toutes les 24 heures, pour qu’aucun jour ne manque.
- **Les graphiques** des prix et de la valeur proposent aussi 3, 7 et 14 jours et 6 mois.

### Corrigé – Un plantage rare
- **La recherche d’un blocage pouvait provoquer un plantage :** Depuis la v2.3.9, le journal note où la fenêtre est restée bloquée. Cette vérification pouvait garder en vie trop longtemps une partie de la fenêtre à moitié dessinée, et le programme pouvait planter. Désormais, elle ne fait que lire.
- **Tests:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### Corrigé – La fenêtre attendait le cache
- **Journal des modifications sans pause :** il était déjà dans le cache, mais son ouverture devait attendre qu’une autre partie du programme ait fini d’enregistrer une grande liste, parfois plusieurs secondes juste après le démarrage. Il est maintenant lu à côté de la fenêtre.
- **La lecture n’attend plus l’enregistrement :** cela vaut pour toutes les listes du cache, comme les prix, les packs et la bibliothèque.
- **Le journal indique où cela bloquait :** si la fenêtre ne répond pas pendant plus de 1,5 seconde, le journal note ce qu’elle faisait.
- **Tests:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### Ajouté – L’inventaire se souvient de tout
- **Contenu et prix restent :** la page Inventaire s’ouvre aussitôt avec le dernier état connu, même hors ligne ou sans connexion au compte. Les anciens prix deviennent gris au lieu de disparaître. Rien n’est jamais vendu d’après un ancien prix ; Steam est d’abord interrogé à nouveau.
- **« Historique des prix » :** un clic droit sur un objet montre son graphique avec les quantités vendues ; s’y ajoutent une colonne de tendance sur 30 jours et l’export en CSV. « Valeur dans le temps » montre ce que ton inventaire valait jour après jour.
- **« Tout le marché » (désactivé par défaut) :** met environ 460 000 objets avec prix et offres dans le cache et permet d’y chercher. Les questions sont lentes et sans ta connexion, la position est retenue et la pause est possible. Toutes les limites se règlent.
- **Tests:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### Corrigé – Trouvé dans le journal du quotidien
- **Un fichier en cours d’utilisation ne passe plus pour endommagé :** quand un antivirus ou un programme de synchronisation bloquait un instant un fichier de réglages, le programme prenait l’ancienne copie de sauvegarde. Il attend maintenant un peu et relit le fichier.
- **Jeux refusés par Steam :** sans licence sur votre compte, ils échouaient à chaque exécution. Si Steam en refuse un deux fois alors qu’il est en ligne, ce jeu est laissé de côté un certain temps, puis redemandé plus tard.
- **Inventaire et marché :** si la communauté Steam ne reconnaît pas votre connexion, la page Inventaire affiche maintenant le bouton qui y mène. Le programme n’attend plus non plus jusqu’à 20 secondes encore et encore.
- **Assistant d’événements :** après le dernier jeu de la liste, il laisse à Steam un moment pour ajouter l’objet des soldes avant de s’arrêter pour la journée.
- **Tests:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [2.2.8] – 2026-12-24

### Modifié – Une seule fenêtre
- **La fenêtre classique disparaît :** elle était dessinée avec Tkinter et saccadait. Ceux qui l’utilisaient obtiennent la nouvelle fenêtre (Qt) après la mise à jour, sans rien faire ; les réglages et les jeux en cours restent. Le retour est possible avec les anciennes versions dans la fenêtre de mise à jour ou avec la version d’adieu.
- **Désormais aussi dans la nouvelle fenêtre :** un bouton pour la clé gratuite IsThereAnyDeal, « 32/32 plein » en haut, un avertissement si une clé API n’a pas la bonne longueur, un message si l’enregistrement échoue et plus de lignes dans le journal.
- **Plantage rare juste après le démarrage :** la mémoire n’est plus nettoyée que dans le fil qui dessine la fenêtre, jamais au milieu du dessin. C’était la cause la plus probable.
- **Tests:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [2.2.4] – 2026-12-24

### Corrigé – Recherche de packs
- **Les anciens packs disparaissent :** Une fois le catalogue de packs complet pour la première fois, la recherche pouvait encore afficher des packs périmés. Ils disparaissent maintenant aussitôt.
- **Tests:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [2.2.2] – 2026-12-24

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [2.2.1] – 2026-12-24

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### Corrigé
- **Réglages dans la nouvelle fenêtre :** les options placées sous un bloc *Avancé* replié disparaissaient avec lui, par exemple le tableau des caches. Elles sont de nouveau visibles.

- **Tests:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests :** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### Nouveau – Filtrer la liste du temps de jeu
- **Onglets au-dessus de la liste du temps de jeu :** *Tous*, *Restants*, *Terminés* et *Ignorés*, chacun avec son nombre de jeux, comme pour les succès et Free Packages. Dans la fenêtre classique et la nouvelle.
- **Toujours en direct :** un jeu qui atteint son objectif passe de lui-même de *Restants* à *Terminés*. L'ordre choisi est conservé, et le temps de jeu et les succès gardent chacun leur propre onglet.
- **Tests:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### Nouveau – L'éclairage du PC aux couleurs de la fenêtre
- **Clavier, souris, ventilateurs et mémoire participent :** ils affichent les mêmes couleurs en mouvement que la lumière tournante de la fenêtre, au même rythme. Une comète lente glisse de lampe en lampe au lieu de sauter.
- **Deux voies, rien à installer :** via OpenRGB si vous l'utilisez déjà (activez-y « SDK Server »), sinon via l'éclairage dynamique de Windows, qui n'agit que lorsque la fenêtre est au premier plan.
- **L'ancien éclairage revient :** à la désactivation, à la fermeture du programme et, après un plantage, au démarrage suivant. Les couleurs ne sont jamais écrites dans la mémoire des appareils.
- **Désactivé par défaut, avec de nombreuses options :** effet, couleurs, sens, vitesse, luminosité, une lumière à travers tous les appareils ou un tour complet sur chacun, seulement quand des jeux tournent, et une case par appareil. Dans les deux fenêtres.
- Expérimental : pas encore testé avec de vrais appareils RGB. Que cela fonctionne ou non chez vous, dites-le-nous dans une issue GitHub.
- **Tests:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests :** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### Amélioré – La nouvelle fenêtre est fluide
- **Thèmes et pages :** un nouveau thème ne fige plus la fenêtre. Ce que vous voyez change aussitôt, le reste suit. Les pages et les menus s’ouvrent sans animation lente, et les grands groupes de réglages se construisent peu à peu.
- **Lumière tournante :** une comète lente glisse maintenant régulièrement au lieu d’avancer par à-coups.
- **Listes :** tous les jeux en cours sont en vert. Un clic dans le vide annule la sélection, et celle-ci reste sur son jeu quand la liste raccourcit ou s’allonge. Entrée ouvre le jeu sélectionné, le menu du jeu signale une licence manquante, et la copie d’un AppID est confirmée.
- **Tests :** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### Amélioré – La fenêtre d'abord, le reste ensuite
- **La fenêtre ne se fige plus après le démarrage :** la page des réglages, invisible, était construite à chaque démarrage et bloquait la fenêtre pendant la lecture de la bibliothèque. Cela se fait maintenant quand tu ouvres la page. Dans un test avec une bibliothèque de 8 secondes, le plus long blocage est passé de 8 secondes à une demi-seconde (Linux).
- **L'un après l'autre :** les jeux en cours et l'aperçu passent d'abord. La connexion Steam, le catalogue Steam et la vérification du profil suivent un par un. La bibliothèque n'attend plus non plus jusqu'à 20 secondes le navigateur invisible qui renouvelle la connexion. Dans les réglages généraux, tu peux choisir *Tout en même temps* et régler les pauses.
- **Corrigé – un démarrage juste avant une mise à jour était perdu :** si tu appuyais sur Démarrer et que le programme redémarrait pour une mise à jour pendant la lecture de la bibliothèque, la nouvelle version n'en savait rien. Maintenant, elle lance les jeux. Après une mise à jour, la bibliothèque est lue une fois au lieu de deux.
- **Corrigé – la fenêtre fermée se termine vraiment :** sur un PC, le programme de la fenêtre classique restait en arrière-plan, invisible, après la fermeture et gardait 2 Go réservés pendant des heures. Il se termine maintenant juste après l'enregistrement, comme la nouvelle fenêtre.
- **Tests :** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### Amélioré – Un quart de la mémoire
- **Beaucoup moins de RAM :** avec tout le catalogue Steam (317 000 apps), la fenêtre prenait 1 393 Mo, maintenant 331 Mo (mesuré sous Linux).
- **À toi de choisir :** sous « Cache et catalogue Steam », il y a *Automatique*, *Tout en RAM* et *Seulement la partie active* (210 Mo dans le même test). *Automatique* garde tout à partir de 24 Go de RAM installée ; la limite et le nombre d'apps gardées sont réglables. Avec *Seulement la partie active*, une recherche filtrée dans le magasin prend quelques secondes.
- **Processus de jeu plus légers :** le petit processus de chaque jeu ne charge plus les réglages. Avec 32 jeux à la fois, cela compte.
- **Tests :** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### Corrigé
- **Nouvelle fenêtre et mode serveur :** répondre « Oui » pour arrêter un mode serveur en cours affichait seulement qu'il était arrêté. Il s'arrête maintenant vraiment.

## [2.0.1] – 2026-12-23

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests :** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### Corrigé – Qt
- **La nouvelle fenêtre (Qt) se fige beaucoup moins souvent :** le travail en arrière-plan cède la place pendant que la fenêtre se dessine.
- **Tests :** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests :** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### Nouveau – Bilan de l'année
- **Le dossier du personnel de votre PC :** le bouton *Bilan de l’année* de la page des statistiques ouvre un dossier de cinq pages : Pointage, Horaires, Missions, Mérites, Certificat. Chaque page peut être enregistrée comme image.
- **Seulement ce qui est prouvé :** il compte les sessions enregistrées et les heures de déblocage de Steam, n'estime rien et indique à partir de quel jour il y a des données. Au premier démarrage, il lit les sessions plus anciennes dans le journal du programme. Avec plusieurs comptes Steam, il s'en abstient, car le journal ne dit pas à qui appartient une session.
- **Six options :** par exemple le nombre de jeux dans la liste, masquer les noms des jeux ou des phrases sobres au lieu du clin d'œil.
- **Tests :** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests :** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests :** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests :** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests :** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests :** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests :** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests :** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### Corrigé – Liste des caches
- Un clic sur les noms de tags ou les noms du Workshop dans la liste des caches montre de nouveau à quoi sert le cache, au lieu de rien.
- **Tests :** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests :** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests :** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests :** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### Corrigé – La fenêtre reste sur son écran
- **Après une mise à jour, fenêtre réduite :** une petite fenêtre pouvait ensuite s'ouvrir sur l'écran principal. Elle est maintenant mise à sa place avant d'être réduite.
- **Déplacée ou masquée :** une fenêtre agrandie déplacée vers un autre écran avec Win + Maj + flèche s'y ouvre la fois suivante, et une fenêtre masquée à côté de l'horloge garde sa dernière place.
- **Tests :** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests :** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests :** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests :** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### Corrigé – Le temps de jeu n'est compté qu'une fois
- **Après un arrêt ou une pause :** une session n'est plus ajoutée à des heures que Steam a déjà mises à jour. Avant, ces jeux passaient pour terminés et étaient oubliés au démarrage suivant, jusqu'au redémarrage du programme.
- **Tests :** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests :** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests :** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### Modifié – Une nouvelle fenêtre bien rangée, avec zoom
- **Chaque tâche a sa propre entrée de menu :** *Temps de jeu*, *Succès* et *Paquets gratuits* sont maintenant côte à côte, rangés sous *Idle*, *Jeux* et *Bilan*. Le menu affiche ses noms et le nombre de jeux en cours.
- **Changer de vue change vraiment :** après un clic sur les succès, l’ancienne liste du temps de jeu ne reste plus affichée pendant que le programme est occupé. Les champs de recherche sont de nouveau au-dessus de leurs colonnes.
- **Zoom :** agrandir ou réduire les listes avec les boutons à côté de la recherche, Ctrl + molette ou Ctrl + et Ctrl − (70–250 %). Toute la fenêtre peut aussi être agrandie (80–200 %, après un redémarrage).
- **Des paramètres comme dans Windows :** compacts, centrés et répartis en cinq domaines au lieu d’être étirés sur tout l’écran. Les mises à jour ont leur propre page.
- **Tests :** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests :** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests :** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### Nouveau – Numéros de ligne dans chaque liste de jeux
- **Des numéros tout à gauche :** les listes *Temps de jeu* et *Succès* comptent désormais leurs lignes, comme Free Packages le faisait déjà : de simples numéros qui indiquent où vous en êtes dans la liste pendant le défilement. Le compte repart de 1 après chaque nouvel ordre, onglet ou recherche.
- **Un simple repère :** les numéros ne trient rien ; l'ordre vient toujours du menu. Un clic sur « # » ne change rien, et le champ de recherche inutile au-dessus, dans Free Packages, a disparu.
- **Désactivable :** nouvelle option dans les réglages des deux fenêtres, enregistrée sous `row_numbers` dans `config.json`.
- **Tests:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

- **Tests :** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### Corrigé – La nouvelle fenêtre est fluide et affiche ses listes
- **Les filtres montrent à nouveau leurs jeux :** *Encore ouverts*, *Terminés* et les autres filtres des succès restaient vides au clic. *Free Packages*, le gestionnaire de stockage et le marché avaient le même défaut. Un changement prend maintenant quelques centièmes de seconde.
- **Défilement refait :** un seul glissement qui suit la molette aussitôt et ne dure pas plus longtemps quand le programme est occupé. Les pavés tactiles et les molettes libres glissent aussi. Les lignes sont dessinées une fois, puis seulement déplacées.
- **Les images sont déjà là :** les images enregistrées de toute la bibliothèque sont chargées en mémoire après le démarrage. Celles qui manquent sont récupérées discrètement chez Steam.
- **Temps de jeu et succès changent aussitôt,** et une réponse lente de Steam après un jeu en échec ne bloque plus la fenêtre.
- **Réglable :** sensation du glissement, lignes dessinées, lecture anticipée, téléchargement anticipé et mémoire pour les images (`qt_scroll_style`, `qt_row_cache`, `qt_pic_*` dans `config.json`).
- **Tests :** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### Corrigé – Petites fenêtres
- **Nouvelle fenêtre :** dans une fenêtre étroite, les rangées de boutons continuent sur une deuxième ligne, le panneau de filtres se replie et les noms de jeux restent lisibles au lieu de se réduire à trois lettres.
- **Fenêtre classique :** la ligne d'état en bas et les boutons de l'import SteamDB étaient poussés hors de l'image ; ils sont de nouveau visibles. Les rangées de boutons continuent sur une deuxième ligne, et les filtres des *Free Packages* se replient sur une ligne dans une fenêtre basse (un clic sur le titre les ouvre).
- **Ligne de commande et serveur :** les réglages de famille et d'objectif modifiés sont aussi pris en compte pendant le chargement de la bibliothèque.
- **Tests :** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### Modifié – Nouvelle fenêtre (Qt)
- **Fluide et moderne :** le programme s'ouvre avec une nouvelle fenêtre. Les listes défilent en douceur et s'arrêtent sur des lignes entières, et l'aspect est le même sous Windows, macOS et Linux. Toutes les pages et toutes les options ont été reprises.
- **Designs et lumière tournante :** designs prêts à l'emploi ou couleurs personnelles, et une lumière colorée qui fait le tour de la fenêtre, des cartes ou du tableau. Tout est réglable et désactivable.
- **Pas d'overlay graphique :** la fenêtre est dessinée sans Direct3D ni OpenGL, MSI Afterburner et RivaTuner n'y apparaissent donc pas.
- **La fenêtre classique reste pour l'instant :** *Fenêtre classique* en bas à gauche redémarre le programme avec elle, *Nouvelle fenêtre (Qt)* dans ses paramètres permet de revenir. Les jeux lancés continuent.
- **Bon à savoir :** le téléchargement est plus gros car Qt est fourni. Là où la nouvelle fenêtre ne peut pas s'ouvrir (par exemple macOS avant 14), la classique s'ouvre d'elle-même.
- **Corrigé – après une pause :** quand le programme s’était mis en pause parce que vous jouiez, qu’un autre appareil était utilisé ou qu’un planning le demandait, les jeux en pause s’arrêtaient juste après leur redémarrage et sortaient de la session. Maintenant, ils continuent.
- **Tests :** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### Corrigé – Redémarrage après une mise à jour
- **La fenêtre est utilisable tout de suite :** le catalogue du magasin et la liste des prix sont lus en arrière-plan. Avant, le programme pouvait afficher « ne répond pas » pendant une dizaine de secondes après le démarrage.
- **Les jeux en cours n'apparaissent plus comme arrêtés :** tant que la nouvelle version ne les a pas repris, le programme l'indique. *Démarrer* reste bloqué pendant ce temps, pour qu'aucun jeu ne tourne deux fois.
- **Bon écran :** une fenêtre agrandie s'ouvre sur l'écran où elle était, pas sur l'écran principal.
- **Tests :** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### Ajouté – Ligne de commande et mode serveur
- **Taper au lieu de cliquer :** `steam-idle status`, `start`, `stop`, `list`, `log`, `config` et d'autres pilotent le programme en cours, avec `--json` et des codes de retour pour les scripts.
- **Mode serveur :** `steam-idle serve` tourne sans aucune fenêtre, avec les mêmes réglages, plannings, pauses, télécommande et accès IA. Il attend Steam, se met en pause quand Steam est absent et s'arrête proprement.
- **Image Docker :** `ghcr.io/rheinwolf/steam-idle-automation:server` avec Steam et une fenêtre de navigateur pour se connecter. Vous vous connectez vous-même. La connexion et le temps de jeu dans le conteneur n'ont pas encore été testés avec un vrai compte.
- **Réglable :** nouveau groupe *Ligne de commande et mode serveur* (`cli_*`, `server_*` dans `config.json`). Les succès exigent `--yes` à chaque fois.
- **Tests :** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### Corrigé – La molette faisait défiler deux fenêtres à la fois
- **Seule la fenêtre sous la souris défile :** avec l'onglet *Paramètres* ouvert, la molette dans une deuxième fenêtre (sauvegardes, succès, listes, toute boîte de dialogue) faisait aussi défiler la page des paramètres derrière. La page écoutait chaque mouvement de molette du programme entier. Elle ne défile désormais que si la souris est au-dessus d'elle ; une zone de texte ou une liste de la page qui peut encore défiler garde la molette, et une liste déroulante ou un champ numérique ne déplace plus la page quand sa valeur change.
- **Tests:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### Corrigé – La fenêtre se figeait sur « Rechercher une mise à jour »
- **Plus de blocage :** quand Windows interdit au programme d'écrire dans son propre dossier (en général une installation pour tous les utilisateurs dans Program Files), *Rechercher une mise à jour* – et la vérification automatique toutes les 6 heures – figeait toute la fenêtre dès qu'une nouvelle version était trouvée. Les jeux continuaient en arrière-plan jusqu'à la fermeture du programme. La cause : le test d'écriture du programme de mise à jour intégré. Windows répond « accès refusé », et la fonction de fichiers temporaires de Python le comprend comme « nom déjà pris » et essaie le nom suivant – jusqu'à environ deux milliards de fois. Le test écrit désormais un seul fichier d'essai et répond aussitôt.
- **Important pour 1.3.8–1.4.3 :** installez 1.4.4 une fois avec le `…-Windows-Setup.exe` de la page des versions ; la fenêtre de mise à jour de l'ancienne version se figerait encore.
- **Tests:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [1.4.1] – 2026-12-21

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### Ajouté – Le programme parle 17 langues
- **15 nouvelles langues :** le français, l'espagnol, l'italien, le portugais (Brésil), le néerlandais, le polonais, le russe, l'ukrainien, le turc, le japonais, le chinois (simplifié), le chinois (traditionnel), le coréen, l'arabe et le hindi rejoignent l'anglais et l'allemand – les quelque 1 530 textes du programme, avec les mêmes paramètres (un test vérifie chacun d'eux).
- **Suit la langue du système :** *Paramètres → Langue* démarre sur *Auto / System* (recommandé). Le programme utilise alors la langue d'affichage de Windows (sous macOS/Linux la locale du système) et revient à l'anglais si cette langue ne fait pas partie des 17. Chaque langue peut aussi être choisie à la main ; `config.json` la garde sous `language` (vide = automatique). Un changement s'applique après un redémarrage, et le programme le signale.
- **Nombres et textes Steam assortis :** les langues qui écrivent 1,5 ont une virgule décimale, et les pages Steam et noms de succès sont demandés dans la langue choisie (le hindi utilise l'anglais, car Steam n'a pas de hindi).
- L'arabe s'affiche de gauche à droite, car Tkinter n'a pas de mise en page de droite à gauche. Le programme Flutter parle toujours anglais et allemand.
- **Tests :** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

Aucun changement propre – voir le [journal commun](CHANGELOG.md).

## [1.3.1] – 2026-12-21

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

Aucun changement propre – voir le [journal commun](CHANGELOG.md).
- **Tests :** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### Ajouté – Mettre en cache tout le catalogue Steam, caches dans leur propre dossier
- **Catalogue Steam complet (facultatif, désactivé par défaut) :** *Paramètres → Mettre en cache tout le catalogue Steam* charge la liste des applications et le nombre de succès de **toutes les applications Steam** (clé Web API + SteamID64) et effectue la vérification du profil Steam (« Steam is learning about this game ») pour chaque jeu avec succès – vos propres jeux en premier. Un nouveau jeu est alors déjà connu à son arrivée. Enregistré, trié de 0 à ∞, dans `steam_catalog.json`.
- **Mettre à jour ou reconstruire :** *Mettre à jour le catalogue* ne demande que les applications nouvelles ou modifiées (aussi automatiquement une fois par jour) ; *Reconstruire le catalogue …* supprime, après confirmation, `steam_catalog.json` et `profile_features_cache.json` et repart de zéro. La première vérification complète du profil dure environ deux jours en arrière-plan (une page du magasin toutes les 2,5 secondes), ensuite seuls les nouveaux jeux s'ajoutent.
- **Free Packages** réutilise le nombre de succès du catalogue et ne le demande plus à Steam.
- **Dossier de cache :** tous les caches se trouvent désormais dans leur propre dossier, séparés des paramètres et de la progression – par défaut `<dossier de données>\cache`, tout autre dossier peut être choisi dans les paramètres. Les caches existants y sont déplacés une fois, rien n'est écrasé ni rechargé ; les mises à jour ne les touchent jamais. Les deux programmes utilisent le même dossier (clé `cache_dir` de `config.json`).
- **Tests :** +6 Python (`tests/test_catalog.py`), +4 Flutter (`test/catalog_test.dart`)

## [1.1.8] – 2026-12-20

### Ajouté – Téléchargements Windows ARM64 natifs
- **Windows ARM64 :** nouveaux téléchargements pour les portables ARM (p. ex. Snapdragon X) : `…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`. La fenêtre tourne en code ARM64 natif au lieu de l'émulation x64 de Windows.
- **La partie Steam reste x64 :** Valve ne fournit la bibliothèque Steam (`steam_api64.dll`) qu'en x64, et un programme ARM64 ne peut pas la charger. Le petit worker par jeu reste donc x64 et tourne dans l'émulation de Windows, comme Steam lui-même sur les portables ARM. Il est inclus dans le téléchargement ARM64 sous le nom `steam_worker_x64.exe`.
- **Les mises à jour restent ARM64 :** la version ARM64 ne se met à jour qu'avec des fichiers ARM64, la version x64 ne les prend jamais.
- **Tests:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), CI builds both programs on a real Windows ARM64 machine

## [1.1.7] – 2026-12-20

### Modifié – Chaque fichier JSON est lisible et trié
- **Trié de A à Z et de 0 à l'infini :** chaque fichier de données écrit par le programme (paramètres, listes de jeux terminés, vérification du profil Steam, caches de la boutique, prix …) range désormais ses entrées dans l'ordre de lecture : noms par ordre alphabétique, AppID par valeur (9 avant 10 avant 100). Un jeu nouvellement vérifié est rangé à sa place au lieu d'être ajouté à la fin.
- **Lisible partout :** tous les fichiers JSON utilisent maintenant la mise en page lisible avec une entrée par ligne, plus aucun n'est une ligne sans fin. Le fichier journal reste tel quel.
- **L'ordre qui a un sens est conservé :** les listes dont l'ordre compte (règles de collections, ordre de recherche, historiques) le gardent. Les listes d'AppID (liste d'exclusion, AppID supplémentaires, exceptions de pause) sont enregistrées triées.
- **Identique dans les deux applications :** Python et Flutter écrivent exactement le même fichier. Les fichiers existants sont triés au prochain enregistrement.
- **Tests:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` extended

## [1.1.6] – 2026-12-20

### Ajouté – Chaque version a un package
- **Packages pour chaque version :** le workflow *Record a deployment* vérifie maintenant aussi que la version a son package sur ghcr.io. S'il manque, il le construit une fois à partir du tag de cette version et le publie. Seule la 0.0.3 en manquait ; toutes les autres versions en avaient déjà un.
- **Déploiements pour chaque version :** les 111 versions, de 0.0.3 à 1.1.4, sont maintenant enregistrées comme déploiements GitHub avec un lien vers leur page de version.
- **Tests:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### Modifié – Les fichiers .exe Windows ne ressemblent plus à un logiciel malveillant pour Microsoft Defender
- **Bootloader maison :** l'apprentissage automatique de Microsoft Defender a pris la version Portable de v1.1.4 pour un « cheval de Troie » – une fausse alerte. La cause est le bootloader PyInstaller tout fait (le petit décompresseur au début du .exe), partagé octet pour octet par des milliers de logiciels malveillants. Chaque version compile désormais son propre bootloader depuis le code source, et un contrôle arrête la publication si celui d'origine revient.
- **Détails du fichier :** chaque .exe Windows indique maintenant l'éditeur (Rheinwolf), le produit, la version et le copyright (clic droit → *Propriétés* → *Détails*).
- **FAQ :** que faire quand Defender ou un autre antivirus signale le programme.
- **Tests:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### Ajouté – Feuille de route complète, chaque version devient un déploiement
- **Feuille de route de nouveau complète :** la feuille de route du README (anglais et les 16 traductions) liste de nouveau chaque version publiée, de 0.0.2 à 1.1.4. Un nouveau test garantit qu'aucune version ne peut sortir sans sa ligne.
- **Déploiements :** chaque version terminée est maintenant enregistrée comme déploiement GitHub (environnement *release*) avec un lien vers sa page de version – seulement une fois tous les fichiers envoyés. Les anciennes versions peuvent être ajoutées avec le nouveau workflow *Record a deployment*.
- **Tests:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### Ajouté – Vérification du profil Steam : expliquée dans les paramètres + recommencer
- **Les paramètres montrent la vérification :** sous *Comme le profil Steam*, une ligne en direct indique où elle en est (p. ex. *1 514 jeux sur 2 600 vérifiés – en cours, environ 45 min au plus*; une fois finie : combien comptent, combien Steam exclut, combien n'ont pas de page de magasin), avec une explication simple de pourquoi le nombre commence par une estimation et devient exact jeu après jeu.
- **Recommencer la vérification …** (demande d'abord) supprime entièrement `profile_features_cache.json`, sauvegarde comprise, et vérifie de nouveau tous les jeux – utile si le nombre semble faux ou si la vérification s'est arrêtée sur des erreurs. Une vérification en cours s'arrête et ne peut pas réécrire l'ancien fichier.
- **Corrigé – nombre du profil Steam trop élevé :** les raccourcis « plus de 100 succès » et « cartes à échanger Steam » valaient « compte pour le profil » – faux pour les anciens jeux (« 18+ » : 5 000 succès, « Deuterium Wars » : cartes, tous deux exclus par Steam). La page du magasin de chaque jeu est maintenant lue ; les anciens caches oublient une fois leurs réponses « compte » et les revérifient.
- **Tests :** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### Ajouté – Continuer près de l'horloge + mémoire de la fenêtre
- **Ce que fait le X :** *Paramètres → Extras → Bouton X de la fenêtre* : toujours demander, continuer près de l'horloge ou quitter. La question propose *Mémoriser mon choix*.
- **Icône près de l'horloge (zone de notification) :** clic gauche = petit aperçu aux couleurs de l'app (Temps de jeu, Succès, Free Packages avec état, barre de progression, chiffres et temps restant), double-clic = ouvrir la fenêtre, clic droit = menu avec l'état, *Ouvrir la fenêtre*, démarrer/arrêter Temps de jeu et Succès, *Quitter*. L'info-bulle affiche un résumé. En option, le bouton Réduire y cache aussi la fenêtre. Parle directement à Windows, sans paquet supplémentaire.
- **Mémoire de la fenêtre :** écran, position, taille et agrandie/plein écran (**F11**) reviennent au prochain démarrage. Si l'écran a disparu, la fenêtre s'ouvre sur l'écran principal au lieu de hors champ.
- **Démarrage auto *réduit*** va près de l'horloge quand l'icône est utilisée.
- **Tests :** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### Corrigé – *Connecter Claude Desktop* avec les versions récentes de Claude Desktop
- **De nouveau le bon fichier :** les versions récentes de Claude Desktop ont déplacé leurs données vers `%LOCALAPPDATA%\Claude-Data\claude_<id>\`. Le bouton écrivait encore dans l'ancien dossier, où il ne reste qu'une note « déménagé » ; Claude ne voyait donc jamais le programme. Il trouve maintenant le nouveau dossier (directement ou via la note) et y écrit ; après le déménagement, les anciens dossiers ne sont plus touchés.
- **« Connecté » dit vrai :** une ancienne entrée dans un dossier que Claude ne lit plus ne compte plus comme connectée.
- 🔒 Toujours uniquement des fichiers nommés `claude_desktop_config.json`, dans un dossier `Claude` ou dans un dossier `claude_<id>` directement dans `Claude-Data`. De la note, seul le nom du dossier est repris, jamais un chemin.
- **Tests :** +8 (`tests/test_mcp.py`).

## [1.1.0] – 2026-12-20

### Ajouté – Assistants IA (MCP)
- **Assistants IA (MCP):** Le programme parle **MCP** (Model Context Protocol), le standard ouvert que comprennent Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio et bien d'autres. Une seule interface pour toutes les IA – aucune n'a besoin de la sienne.
- *Paramètres → Assistants IA (MCP) → Autoriser les assistants IA.* Cliquez sur **Connecter Claude Desktop** – ou **Autres applis IA…**, choisissez votre appli et copiez le texte affiché.
- **Toujours (lecture seule) :** état des trois modes avec temps restant · recherche dans les grandes listes (des milliers de jeux) par nom, état, progression, heures ou succès restants · statistiques d'une liste · trouver un jeu partout · le journal (secrets filtrés) · les événements (fin d'un cycle, objectif atteint, paquets ajoutés) · ce manuel en 17 langues.
- **Seulement avec *Autoriser le contrôle* :** démarrer/arrêter Temps de jeu, Succès et Free Packages · recharger la bibliothèque · jeux en parallèle · démarrer/arrêter un jeu. Les succès demandent en plus votre *oui* dans le chat : l'IA doit d'abord demander.
- 🔒 N'écoute que sur **127.0.0.1** – rien sur votre réseau ni sur Internet ne peut l'atteindre. Exige sa **propre clé** (pas le code du téléphone). 10 clés erronées le bloquent une minute. *Nouvelle clé* coupe les applis qui utilisent l'URL ; celles connectées via `--mcp` lisent la clé elles-mêmes. Ne divulgue jamais la clé Steam Web API, les cookies de connexion, le code du téléphone ni son secret. Les lignes du journal sont filtrées.
- **Tests:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### Ajouté – Comptage des succès comme le profil Steam
- **Deux comptages, chacun activable ou désactivable :** *Toute la bibliothèque* additionne chaque succès de chaque jeu que vous possédez (comme avant). *Comme le profil Steam* exclut les jeux dont la page du magasin indique « Steam is learning about this game » – Steam ne les compte pas dans les chiffres de succès et de jeux terminés du profil, c'est pourquoi le profil en affichait moins. Les deux interrupteurs se trouvent dans les Paramètres à côté de *Déblocage naturel* ; *Pourquoi deux chiffres ?* l'explique en détail.
- **Comment l'application le détermine :** plus de 100 succès ou des cartes à échanger Steam comptent toujours ; sinon la page du magasin est lue une fois (une page toutes les 2 secondes, pour que Steam ne bloque jamais) et mémorisée dans `profile_features_cache.json` (partagé par les deux programmes).
- **Tests :** 9 nouveaux tests (`test_profile_features.py`), 579 au total.

## [1.0.8] – 2026-12-20

### Ajouté – Cible combinée : jeux payants selon le prix, le reste selon le temps de jeu
- **Nouveau mode de cible *Combiné* :** les jeux avec un prix tournent jusqu'à leur objectif de prix par heure (par exemple 0,00 €/h), les jeux gratuits, licences gratuites, applications, outils et jeux sans prix jusqu'au temps de jeu cible fixe – les deux en une seule session.
- **Démarrage sûr :** rien ne démarre tant que les prix se chargent ; avec un temps de jeu cible de 0, seuls les jeux avec un prix tournent.
- **Changer la cible pendant une session :** passer entre temps fixe, sans fin, prix par heure et combiné (ou changer les heures ou l'objectif €/h) pendant que Playtime tourne demande d'abord une confirmation. Après un oui, la file est reconstruite et les jeux en cours dont le temps restant change redémarrent aussitôt avec le nouveau temps restant – le temps déjà écoulé compte.
- **Tests :** 6 nouveaux tests (`test_price_target.py`, `test_live_retarget.py`), 570 au total.

## [1.0.7] – 2026-12-20

### Ajouté – Temps restant total pour les trois modes
- **Une seule heure de fin pour tout :** Un nouveau bandeau *Temps restant total (tous les modes)* en haut de la vue d'ensemble indique combien de temps il faut pour que Free Packages ait tout récupéré, que tous les succès soient débloqués et que chaque jeu ait atteint ses heures cibles. Les modes tournent en parallèle : ce n'est donc pas la somme des trois ETA, mais le moment où le mode le plus lent a fini – le *goulot d'étranglement*, indiqué juste à côté de la date.
- **Calculé en parallèle :** les jeux récupérés arrivent à la vitesse mesurée de Free Packages, un jeu avec succès est d'abord débloqué puis idlé, Succès et Temps de jeu gardent leurs propres limites et se partagent les 32 places de Steam. Ton rythme quotidien transforme le temps de fonctionnement en vraie date. Si rien ne tourne, il montre un aperçu des étapes Free Packages cochées. Survole-le pour voir le calcul étape par étape.
- **Tests :** 13 nouveaux tests (`test_total_eta.py`, cas partagés avec le programme Flutter), 564 au total.

## [1.0.6] – 2026-12-20

### Modifié – la page Paramètres exploite la largeur des grands écrans
- **Jusqu'à trois colonnes :** dans une fenêtre large (à partir d'environ 2100 px, p. ex. un écran 32" en plein écran), l'onglet Paramètres affiche ses groupes sur trois colonnes, à partir d'environ 1300 px sur deux, en dessous sur une seule comme avant. La colonne de chaque groupe est fixe, rien ne saute d'un endroit à l'autre.
- **Les lignes passent à la ligne au lieu d'être coupées :** les rangées de boutons et de champs qui ne tiennent plus dans une colonne plus étroite continuent sur la ligne suivante, et les longs textes d'aide s'adaptent à la largeur de la colonne.
- **Tests :** 3 nouveaux tests (`test_settings_layout.py`), 551 au total.

## [1.0.5] – 2026-12-19

### Corrigé – « session expirée » alors que tu étais connecté
- **Fini les faux « session expirée » :** après environ 30 paquets en quelques minutes, Steam renvoyait les suivants vers sa page de connexion, alors que la connexion était valide (la vérification disait *connecté* à chaque fois). L’app y voyait une session expirée, la renouvelait encore et encore puis réclamait de nouveaux cookies. Désormais elle vérifie la connexion : connecté mais renvoyé vers la page de connexion = limite d’activations de Steam, le délai d’attente normal démarre et la session n’est pas touchée.

### Modifié – Free Packages ne fait plus qu’ajouter des paquets
- **Fini la pipeline automatique :** *Démarrer* dans Free Packages ne fait plus qu’ajouter des paquets – avec le délai d’attente (cooldown) et, s’il est activé, la boucle continue qui récupère les paquets suivants après l’attente. Les interrupteurs *Recharger la bibliothèque*, *Débloquer les succès* et *Accumuler du temps de jeu* disparaissent : Succès et Temps de jeu se lancent dans leurs propres onglets, et Free Packages ne les prend plus en charge. Les anciens réglages sont désactivés automatiquement.
- **Tests :** 7 nouveaux tests (`test_login_redirect_limit.py`, `test_claim_only.py`), 548 au total.

## [1.0.4] – 2026-12-19

### Corrigé – Chaque release contient exactement sa propre version
- **La release construit le bon commit :** chaque étape de build d'une release récupère désormais exactement le commit qui l'a lancée. Avant, elle prenait ce vers quoi `main` pointait au démarrage : une pull request fusionnée pendant un build pouvait se retrouver sous le numéro de version précédent, ou une version était sautée (v1.0.0 n'a ainsi reçu aucun téléchargement).
- **Tests :** 3 nouveaux tests (`test_release_workflow.py`), 541 au total.

## [1.0.3] – 2026-12-19

### Corrigé – les paquets sont ajoutés dans l’ordre affiché par la liste
- **Le haut visible passe en premier :** avec *recherche Store : les plus récents* et la liste triée par succès, l’app prenait les titres les plus récents (souvent sans nombre de succès connu, donc loin en bas) pendant que le haut de la liste ne bougeait pas. Elle prend maintenant les paquets exactement dans l’ordre affiché : le premier titre est vérifié, ajouté et quitte *En attente*, puis le suivant remonte.
- **Tests :** 3 nouveaux tests (`test_claim_follows_view.py`), 538 au total.

## [1.0.2] – 2026-12-19

### Corrigé – Enregistrement à l'épreuve des plantages, les deux programmes en même temps
- **Plus de fichiers perdus ou à moitié écrits :** chaque fichier de données (réglages, jeux terminés, historique des paquets gratuits, caches, certificat de la télécommande …) est écrit dans un fichier temporaire au nom unique, vérifié, puis seulement remplacé. Un plantage, une coupure de courant ou un disque plein conservent la version précédente.
- **Réparation automatique :** la dernière bonne version reste sous `<fichier>.bak`. Un fichier endommagé est restauré au démarrage, l'abîmé est conservé sous `<fichier>.corrupt`, et le programme vous prévient.
- **Python et Flutter en même temps :** l'enregistrement n'écrit que les réglages modifiés et garde ce que l'autre programme a changé entre-temps (même réglage : le dernier enregistrement l'emporte) ; les listes de jeux terminés sont fusionnées.
- **Les échecs d'enregistrement sont signalés :** un disque plein ou l'absence de droits d'écriture affichent désormais un message clair au lieu d'échouer en silence.
- **Plus de secrets masqués dans le journal :** le jeton et le code d'appairage de la télécommande ainsi que la clé IsThereAnyDeal sont masqués aussi.
- **Release seulement avec des tests verts :** une release n'est construite qu'une fois tous les tests Python et Flutter réussis.
- **Docs :** introduction, bannière et titres du README corrigés dans les 17 langues ; la page wiki *Données et confidentialité* explique l'enregistrement sûr.
- **Tests :** 35 nouveaux tests (enregistrement sûr, compatibilité des réglages avec le programme Flutter grâce à des données de test communes, textes de l'interface, AppId des Setups), 535 au total.

## [1.0.1] – 2026-12-19

### Modifié – Design Alpha : liste des fichiers copiés au lieu de l'animation
- **Setup Design Alpha – liste des fichiers en direct :** sur la page d'installation, le Setup Design Alpha affiche désormais chaque fichier qu'il vient de copier, dans une liste qui défile, avec un compteur (*123 fichiers copiés*). La comète qui tournait a disparu. Le Setup normal ne change pas.
- **Tests :** tests du Setup adaptés, 500 au total.

## [1.0.0] – 2026-12-19

### Corrigé – L'accès anticipé n'était pas reconnu, un faux cooldown
- **L'accès anticipé est reconnu :** la 0.9.8 écrivait encore « pas de SubID gratuit » pour Idle Medieval Tavern. La raison : chaque page du magasin Steam contient une règle de style qui mentionne la zone d'achat, même quand la page n'en a pas, et la vérification la prenait pour une. Seule une vraie zone d'achat compte désormais, la liste affiche donc *Accès anticipé sans option d'achat – n'est plus vendu aux nouveaux joueurs*. Quand `/api/appdetails` ne sait rien d'une app (jeux retirés), la page du magasin elle-même est lue au lieu de « pas de page magasin pour ton compte ».
- **Playtests fermés :** Gridiron, NightSpawn et pages similaires ne proposent que *Demander l'accès* – la liste affiche maintenant *playtest fermé – uniquement via « Demander l'accès » sur la page du magasin*.
- **Steam décide de la limite, pas notre compteur :** notre compteur (environ 30 par 90 minutes) ne fait qu'estimer la limite de Steam ; les ajouts manuels et l'autre app peuvent le faire avancer trop vite (il affichait 32/30 alors que l'ajout manuel marchait encore). Quand il dit « plein », le paquet suivant est quand même essayé : si Steam l'accepte, c'est Steam qui décide ensuite jusqu'à ce qu'il signale lui-même la limite – seulement alors le cooldown commence.
- **Tests :** 8 nouveaux tests (`test_store_page_reason_real.py`), 500 au total.

## [0.9.9] – 2026-12-19

### Modifié – Setup plus malin, nouveau look en option
- **Le programme en cours est fermé d'abord :** avant d'installer, le Setup Windows vérifie si le programme tourne depuis son dossier d'installation et demande s'il faut le fermer. Il le ferme d'abord en douceur (comme en cliquant sur le X, pour que l'idle s'arrête proprement), puis de force s'il tourne encore après 6 secondes. Les copies Portable ailleurs continuent de tourner.
- **Raccourci du bureau lors d'une mise à jour :** une mise à jour affiche désormais la case *Conserver le raccourci du bureau*, cochée si le raccourci est sur votre bureau. Décochez-la et le raccourci est supprimé. Le Setup combo fait de même pour les deux programmes.
- **Design Alpha :** un Setup supplémentaire `…-Setup-Design-Alpha.exe` avec un nouveau look sombre (image de fond, page d'accueil, fondu, animation pendant l'installation). Il installe exactement le même programme.
- **Tests :** 5 nouveaux tests du Setup (`test_combo_installer.py`), 492 au total ; l'essai à blanc Windows vérifie aussi la fermeture et le raccourci.

## [0.9.8] – 2026-12-19

### Modifié – Une raison claire pour chaque titre sans licence gratuite
- **Des raisons claires au lieu de « pas de SubID gratuit » :** quand une page du magasin n'offre rien à ajouter, la liste dit maintenant pourquoi : *payant (17,49€, -75%)* pour les jeux seulement en promo ou en week-end gratuit, *Accès anticipé sans option d'achat – n'est plus vendu aux nouveaux joueurs*, *retiré de la vente*, *pas encore sorti (bientôt disponible)*, *free-to-play uniquement via le client Steam* ou *pas d'option d'achat sur la page – retiré ou non vendu dans ta région*. Les titres payants vont dans le groupe *payant* et sont revérifiés après une semaine. Les entrées ignorées auparavant gardent leur ancien texte jusqu'à ce que tu utilises *Réessayer les ignorés*.
- **Tests :** 10 nouveaux tests (`test_no_free_sub_reason.py`), 487 au total.

## [0.9.7] – 2026-12-19

### Corrigé – Compteurs pendant la recherche, fenêtres sur le bon écran
- **Compteurs pendant la recherche :** *Chargés / Total* affiche le total de Steam avec un *~* tant que toutes les pages ne sont pas chargées (Steam ne fait que l'estimer), et *ouverts* ne compte que les titres déjà chargés – le même nombre que l'onglet *Ouverts*, p. ex. *10 530 ouverts · ~13 104 pas encore chargés*. Avant, les titres pas encore chargés comptaient comme ouverts (23 634 au lieu de 10 530). La ligne de progression indique *Chargés : 11 600 / ~24 704*.
- **Les fenêtres s'ouvrent sur le bon écran :** les fenêtres supplémentaires (fenêtre Recharger, historique, nettoyage des licences …) et les messages s'ouvrent centrés sur la fenêtre du programme, sur le même écran. Avant, Windows les plaçait en haut à gauche de l'écran principal – avec le programme en plein écran sur un second écran, on aurait dit un plantage.
- **Tests :** 8 nouveaux tests (`test_dialog_place_and_counts.py`), 477 au total.

## [0.9.6] – 2026-12-19

### Modifié – Réessayer les succès protégés
- **Bouton déplacé :** *Réessayer les protégés* n'est plus placé entre les onglets Succès comme un onglet de plus. Il n'apparaît que dans l'onglet *Vérifié – protégé*, à l'écart et sans nombre : *🔁 Réessayer ▾* ouvre un menu avec *Tous les titres protégés (n)*. Un seul titre retourne dans *Ouverts* par clic droit › *🔁 Réessayer ce titre protégé*.
- **Tests :** 4 nouveaux tests (`test_retry_protected_menu.py`), 469 au total.

## [0.9.5] – 2026-12-19

### Modifié – Le cache des Free Packages est lisible
- **Fichiers de cache lisibles :** `free_cache.json` (recherche Free Packages) et `appdetails_cache.json` (prix, jeux de base) sont maintenant enregistrés comme une liste propre : indentée, une entrée par ligne, au lieu d'une ligne interminable. Vous pouvez les ouvrir dans n'importe quel éditeur de texte et faire défiler. Les fichiers existants deviennent lisibles au prochain enregistrement (toute recherche ou *🔄 Recharger*). Le programme lit les deux formats.
- **Tests :** 3 nouveaux tests (`test_readable_json.py`), 465 au total.

## [0.9.4] – 2026-12-19

### Ajouté – Réessayer les succès protégés, vrai rechargement des Free Packages, surlignage
- **Réessayer les protégés :** les onglets Succès ont un nouveau bouton *🔁 Réessayer les protégés (n)*, comme *Réessayer les ignorés* dans Free Packages. Il renvoie chaque titre de *Vérifié – protégé* vers *Ouverts*, et le prochain passage Succès le revérifie avec la liste actuelle de Steam. Les succès que Steam marque comme protégés (serveur uniquement) restent impossibles à débloquer par un outil – réessayer aide si un jeu a été mis à jour ou si quelque chose a échoué avant.
- **🔄 Recharger repart vraiment de zéro :** une petite fenêtre demande quoi effacer : cache de recherche (liste, total, nombre de succès), cache des détails d'app (prix, jeux de base), ignorés automatiques (payant, jeu de base manquant, pas de paquet gratuit …) et, si vous voulez, vos propres ignorés. Le choix est mémorisé. Les titres déjà ajoutés restent toujours. Les compteurs repartent de 0 pendant que tout le Store est parcouru. *⚡ Tout charger* garde tout et reprend seulement là où la dernière recherche s'est arrêtée.
- **Le surlignage disparaît :** un clic en dehors d'une liste (au-dessus, sur un bouton, dans une autre liste) ou sur une zone vide de la liste retire maintenant la ligne surlignée. Choisir une entrée du menu clic droit la garde.
- **Erreurs de mise à jour de nouveau affichées :** si le téléchargement d'une mise à jour échoue, la fenêtre affiche le message d'erreur au lieu de planter en silence.
- **Tests :** 12 nouveaux tests (`test_retry_protected_reload.py`), 462 au total.

## [0.9.3] – 2026-12-19

### Corrigé – Free Packages : jeux de base gratuits, jeux payants, bouton Réessayer
- **Jeu de base gratuit d'abord :** quand un DLC exige un jeu de base lui-même gratuit (free-to-play ou offert à -100 %), le programme ajoute d'abord le jeu de base puis le DLC, au lieu d'ignorer le DLC pour toujours. Certains free-to-play (p. ex. *Simutrans*) ne s'ajoutent que dans le client Steam – le DLC l'indique alors, et clic droit › *Ajouter le jeu de base dans Steam (client)* ouvre la fenêtre d'installation de Steam (fermez-la, le jeu reste dans la bibliothèque).
- **Les éléments ignorés reviennent d'eux-mêmes :** les DLC qui attendent un jeu de base repassent dans *Ouverts* dès que vous possédez le jeu de base.
- **Les jeux payants ne sont plus tentés :** la recherche « gratuit » de Steam liste aussi des jeux en week-end gratuit ou en essai (p. ex. *Battlefield 6* à 17,49 €). Ils sont désormais ignorés comme *Payant* avant même la recherche d'une licence.
- **Bouton Réessayer réparé :** *Réessayer les ignorés ▾* ouvre un menu : tous les paquets ignorés (sauf ceux déjà possédés et ignorés à la main) ou un type de motif, chacun avec son nombre. Avant, il ne reprenait que les paquets « refusés » et semblait ne rien faire. Les « payants » sont revérifiés après une semaine.
- **Tests :** 13 nouveaux tests (`test_free_base_and_paid.py`).

## [0.9.2] – 2026-12-19

### Corrigé – DLC et mods sans leur jeu de base
- **Jeu de base bien détecté :** les mods communautaires (p. ex. *Turok 2: Rok Match*) sont maintenant vérifiés aussi – les données de la boutique Steam n'indiquent pas de jeu de base pour eux, le programme le lit donc sur la page de la boutique. Quand le service app-details de Steam est saturé (environ 200 requêtes par 5 minutes), la page de la boutique est consultée à la place : un DLC ne passe plus entre les mailles.
- **Un simple HTTP 500 n'est plus un « cooldown possible » :** Steam refuse un DLC sans jeu de base avec un HTTP 500 vide. Le programme vérifie alors aussitôt la boutique ; s'il manque le jeu de base, le paquet est ignoré définitivement (*needs the base game … – Steam refused the claim*) et ne compte pas pour la détection du cooldown. Si Steam envoie sa propre phrase, elle est affichée mot pour mot.
- **Ignoré reste ignoré :** les paquets enregistrés comme ignorés ne réapparaissent plus en haut de l'onglet *Ouverts* avec une ancienne étiquette *Erreur* après *Réessayer tous les refusés*. L'ajout manuel d'un seul paquet utilise les mêmes vérifications.
- **Tests :** 13 nouveaux tests (`test_dlc_base_game.py`), 437 au total.

## [0.9.1] – 2026-12-19

### Ajouté – Démarrer avec le PC et reprendre après un redémarrage
- **Démarrage automatique :** *Paramètres › Démarrer avec le PC* ajoute une entrée de connexion pour cette édition (registre Windows *Run*, dossier autostart Linux, LaunchAgent macOS ; sans droits administrateur). Options : *puis continuer l'idle* (activé) attend que Steam tourne plus un délai de grâce (60 s, réglable) et relance Temps de jeu et/ou Succès s'ils tournaient avant le redémarrage ; *réduit* (activé). Le bouton Arrêter efface la note (`resume.json`, partagé par les deux éditions) ; fermer la fenêtre non – une coupure de courant ou un redémarrage de Windows Update n'interrompt donc plus une longue session.
- **Tests :** 13 nouveaux tests (`test_autostart.py`), 424 au total.

## [0.9.0] – 2026-12-19

### Docs – Wiki complet
- **12 pages de wiki en 17 langues :** installation, premiers pas, temps de jeu, succès, Free Packages, outils supplémentaires, télécommande mobile, référence des réglages (chaque réglage avec sa valeur par défaut), données et confidentialité, FAQ et dépannage, guide du développeur.
- **Toujours à jour :** chaque modification d'une fonction ou d'un réglage met à jour le wiki dans la même pull request ; un nouveau test (`tests/test_wiki.py`) vérifie que chaque page existe dans toutes les langues et que les liens du wiki fonctionnent.
- **Rien ne change dans le programme lui-même.**

## [0.8.9] – 2026-12-19

### Corrigé – Free Packages continue après une coupure d'Internet
- **Plus de fausses erreurs :** quand Internet tombe, les paquets ne sont plus marqués en échec (« store page network error »). Le programme voit que Steam est injoignable, affiche « 📡 Pas d'Internet 0:12:34 » et attend.
- **Reprend tout seul :** il vérifie toutes les 10 à 60 secondes et reprend le même paquet dès que la connexion revient ; le journal indique quand elle a disparu et quand elle est revenue. Une coupure ne compte plus comme un refus de Steam : elle ne peut ni simuler un cooldown ni ignorer automatiquement de bons paquets.
- **Analyse du Store :** une coupure n'épuise plus les tentatives de l'analyse – elle se met en pause et reprend là où elle s'était arrêtée.
- **Tests :** 10 nouveaux tests (`test_offline_resume.py`), 406 au total.

## [0.8.8] – 2026-12-19

### Docs – Wiki retiré pour l'instant
- **Arrivé trop tôt :** le wiki de la v0.8.7 est provisoirement retiré pour que la v0.8.9 puisse passer d'abord. Il revient au complet dans la v0.9.0.
- **Rien ne change dans le programme lui-même.**

## [0.8.7] – 2026-12-19

### Docs – Wiki complet
- **12 pages de wiki en 17 langues :** installation, premiers pas, temps de jeu, succès, Free Packages, outils supplémentaires, télécommande mobile, référence des réglages (chaque réglage avec sa valeur par défaut), données et confidentialité, FAQ et dépannage, guide du développeur.
- **Toujours à jour :** chaque modification d'une fonction ou d'un réglage met à jour le wiki dans la même pull request ; un nouveau test (`tests/test_wiki.py`) vérifie que chaque page existe dans toutes les langues et que les liens du wiki fonctionnent.
- **Rien ne change dans le programme lui-même.**

## [0.8.6] – 2026-12-19

### Docs – Standards communautaires et wiki
- **Fichiers communautaires :** nouveau code de conduite, guide de contribution, politique de sécurité (comment signaler une faille en privé), déclaration d'accessibilité et page d'assistance – tous en 17 langues.
- **Modèles GitHub :** formulaires pour les bugs et les demandes de fonctions, un lien pour les signalements de sécurité privés et une checklist de pull request.
- **Wiki :** accueil, installation et FAQ en 17 langues ; les pages sont dans `docs/wiki/` et sont copiées automatiquement dans le wiki GitHub à chaque push.
- **Rien ne change dans le programme lui-même.**

## [0.8.5] – 2026-12-19

### Ajouté – Tableau de bord des statistiques
- **Nouvelle page Statistiques :** titres, joués vs. jamais lancés, temps de jeu total, moyenne et médiane par jeu joué, un graphique de répartition du temps de jeu et vos jeux les plus joués. Succès : débloqués sur le total, jeux parfaits, jeux commencés et progression moyenne.
- **Valeur du compte comme SteamDB :** valeur de votre bibliothèque au prix normal, au prix actuel et au prix le plus bas de tous les temps (clé IsThereAnyDeal), valeur des jeux jamais joués, votre prix par heure global, le nombre de jeux déjà arrondis à 0,00 €/h et deux listes : heures les plus chères et jeux presque à 0,00 €/h. *Charger les prix* récupère les prix du magasin sans clé API ; les prix personnels l'emportent toujours.
- **Tests :** 6 nouveaux tests (`test_stats_dashboard.py`), 396 au total.

## [0.8.4] – 2026-12-19

### Sécurité – Mises à jour et télécommande plus sûres
- **Mises à jour vérifiées :** le système de mise à jour intégré ne télécharge plus que depuis GitHub en HTTPS, vérifie la somme de contrôle SHA-256 publiée par GitHub pour chaque fichier et refuse un fichier qui ne correspond pas – avant que le Setup ne démarre avec les droits administrateur. Les téléchargements vont dans un dossier temporaire neuf et privé, et un nom de fichier ne peut plus pointer en dehors.
- **Télécommande mobile :** les réponses d'erreur ne contiennent plus de texte d'erreur interne (il pouvait révéler des noms de dossiers du PC), et la liste des tentatives de code erronées est limitée pour que de nombreuses adresses ne remplissent pas la mémoire.
- **Analyse de code vérifiée :** les 118 alertes du code scanning de GitHub (CodeQL) ont été examinées. Ce sont de fausses alertes : les chemins « non contrôlés » viennent de vos propres réglages, variables d'environnement, tests et scripts de build, et les programmes sont toujours lancés sans shell. Le seul point utile à renforcer est corrigé : l'emplacement de l'AppImage Linux n'est accepté que s'il désigne vraiment un fichier `.AppImage`.
- **Tests :** 6 nouveaux tests pour le téléchargement des mises à jour (mauvaise somme de contrôle, hôtes étrangers, redirections, noms de fichier dangereux).

## [0.8.3] – 2026-12-19

### Ajouté – Objectif d'idle « prix par heure »
- **Nouvel objectif par jeu :** au lieu d'un temps de jeu cible fixe, chaque jeu peut tourner jusqu'à ce que son prix par heure atteigne un objectif (Paramètres › Objectif). Par défaut 0,00 € : le jeu tourne jusqu'à ce que prix ÷ heures s'arrondisse à 0,00 € (moins de 0,005 €), p. ex. 0,49 € → 98 h, 1,79 € → 358 h. Une limite haute facultative évite que les jeux chers demandent des milliers d'heures. Les jeux gratuits et sans prix sont exclus.
- **Quatre sources de prix :** prix Steam normal (par défaut), prix actuel avec promo, prix Steam le plus bas de tous les temps (IsThereAnyDeal, nécessite votre propre clé gratuite ; sans elle, le prix normal est utilisé) ou uniquement vos propres prix. Les prix du magasin s'obtiennent sans clé API et sont mis en cache un jour dans `prices_cache.json`.
- **Prix personnels :** clic droit sur un jeu › *Saisir mon prix* ou import CSV (`AppID;prix` ou `nom;prix`). Un prix personnel l'emporte toujours et est enregistré dans `own_prices.json`, partagé par les deux applications. L'aperçu affiche l'objectif propre à chaque jeu (p. ex. 12,3 / 98).
- **Tests :** 8 nouveaux tests (`test_price_target.py`), 384 au total.

## [0.8.2] – 2026-12-19

### Sécurité – Certificats issus de bibliothèques éprouvées
- **Plus de cryptographie maison :** la clé et le certificat de la télécommande mobile sont désormais créés par le paquet `cryptography` (OpenSSL) au lieu de nos propres calculs de courbe.
- **Rien ne change pour vous :** mêmes fichiers, les téléphones appairés continuent de fonctionner, l'empreinte ne change que lorsqu'un nouveau certificat est de toute façon prévu.
- **Lancement depuis les sources :** `start.bat` / `start.sh` installent `cryptography` s'il manque ; sans lui, la télécommande fonctionne sans chiffrement et le signale dans le journal.
- **Tests :** tests de certificat réécrits (vérifiés avec OpenSSL), 376 au total.

## [0.8.1] – 2026-12-19

### Modifié – Estimation du temps plus intelligente (ETA)
- **Free Packages par étapes :** l'estimation sépare la liste ouverte en réclamations attendues et en sauts rapides (appris de vos exécutions) et part de la vraie limite de Steam d'environ 30 licences par 90 minutes (≈ 20 par heure) au lieu du réglage du compteur de l'appli. Ensuite, votre vitesse mesurée prend le relais ; les jours récents comptent davantage.
- **Rythme quotidien :** le programme apprend à quelles heures il tourne vraiment. L'heure de fin est désormais une vraie date du calendrier au lieu de « si le PC ne dort jamais ».
- **Expliqué au survol :** pointez une carte ETA pour voir chaque étape : paquets ouverts, réclamations et sauts attendus, vitesse mesurée, temps de fonctionnement pur, votre rythme et une fourchette réaliste.
- **Temps de jeu & succès :** pendant que Free Packages tourne, la carte indique aussi la durée en comptant les jeux encore à venir. Les succès apprennent le temps de démarrage et les secondes par succès (un minuscule modèle linéaire – un neurone artificiel).
- **Fichier d'apprentissage commun :** les deux programmes lisent et écrivent le même `eta_stats.json` (version 2) et conservent les données de l'autre.
- **Tests :** 5 nouveaux tests, 376 au total.

## [0.8.0] – 2026-12-19

### Ajouté – Rangement facultatif de la bibliothèque, nettoyage plus malin des licences gratuites
- **Ranger les collections (facultatif) :** un nouveau bouton dans les Paramètres crée des collections Steam supplémentaires selon les règles cochées : genre principal du magasin, temps de jeu (jamais / moins d'1 h / 1–10 h / plus de 10 h), installé sur ce PC, licences gratuites / applications et succès à 100 %. Rien ne se passe par défaut. Vos propres collections et tris ne sont jamais touchés : l'application n'écrit et ne supprime que les collections qu'elle a créées (repérées par un préfixe). Steam doit être fermé, chaque écriture fait d'abord une sauvegarde et *Restaurer la sauvegarde* la remet en place.
- **Le nettoyage des licences gratuites sait ce que contient un paquet :** nouvelles colonnes *Type* (jeu, démo, DLC, logiciel, autre) et *Succès*, lues dans le magasin Steam et mises en cache 30 jours, plus un filtre par type, p. ex. *Démo* uniquement.
- **Les jeux avec succès sont protégés :** *Protéger les jeux avec succès* est activé par défaut. Ces licences sont grisées, ne peuvent pas être sélectionnées et sont exclues de la suppression : les jeux gratuits avec succès restent, les démos peuvent partir.
- **Tests :** 12 nouveaux tests (`test_collections_tidy.py, test_license_cleanup.py`), 371 au total.

## [0.7.9] – 2026-12-19

### Corrigé – Heures des jeux en cours affichées trop hautes
- **Heures des jeux en cours :** pendant qu'un jeu tournait, l'aperçu ajoutait toute la durée d'exécution au chiffre de Steam. Or la bibliothèque est rechargée toutes les quelques minutes et le chiffre de Steam contient déjà une partie de la session – elle était donc comptée deux fois. Un jeu affichait par ex. 30,8 / 26 h alors qu'il avait en réalité 25,9 h, et l'arrêt à l'objectif semblait ne pas fonctionner. L'arrêt lui-même a toujours été correct (chaque jeu tourne seulement jusqu'à l'objectif + 6 min). La liste affiche maintenant *heures au démarrage + temps écoulé* (le chiffre de Steam l'emporte seulement s'il est plus élevé).
- **Tests :** 3 nouveaux tests (`test_live_hours.py`), 348 au total.

## [0.7.8] – 2026-12-19

### Ajouté – Gestionnaire de sauvegardes
- **Sauvegardes de jeu :** un nouveau bouton dans les Paramètres liste chaque jeu ayant des sauvegardes Steam Cloud sur ce PC (fichiers, taille, dernière modification). Sauvegardez les jeux choisis ou tous en fichiers ZIP dans le dossier de votre choix, gardez les N plus récentes par jeu et restaurez n'importe quelle sauvegarde. Pour changer de PC, copiez le dossier, choisissez-le là-bas et restaurez. Les deux applications utilisent le même format ZIP.
- **Restauration sûre :** avant chaque restauration, les fichiers actuels sont d'abord sauvegardés (ces copies de sécurité ne sont jamais supprimées), les fichiers absents de la sauvegarde restent en place, les chemins dangereux d'un ZIP sont refusés, et l'application avertit si Steam tourne encore.
- **Corrigé :** le bouton *Ouvrir* à côté du dossier de données affichait depuis la v0.7.6 le texte du bouton d'espace disque.
- **Tests :** 12 nouveaux tests (`test_savegames.py`), 345 au total.

## [0.7.7] – 2026-12-19

### Sécurité – Télécommande mobile chiffrée
- **HTTPS avec le certificat du PC :** la télécommande mobile est désormais chiffrée (TLS). Le programme crée son propre certificat au premier démarrage ; les deux programmes le partagent (`remote_tls_cert.pem` à côté de `config.json`).
- **Épinglage :** le QR code contient l'empreinte du certificat. L'app n'accepte que ce certificat : personne sur le même Wi-Fi ne peut écouter ni se faire passer pour votre PC. *Paramètres → Télécommande mobile* affiche l'empreinte.
- **Nouveau certificat – à vous de choisir :** *jamais*, *à chaque démarrage* (par défaut) ou *tous les X jours/semaines*. Les téléphones appairés reprennent le nouveau tout seuls, grâce à un secret du QR code – sans nouveau scan.
- **Navigateur :** la télécommande web avertit une fois par certificat (auto-signé) ; c'est normal. Le chiffrement peut être désactivé.
- **Tests :** 11 nouveaux tests, 344 au total.

## [0.7.6] – 2026-12-19

### Ajouté – Espace disque et installations
- **Espace disque & installations :** un nouveau bouton dans les Paramètres ouvre une fenêtre avec chaque dossier de bibliothèque Steam (espace libre et barre de remplissage), chaque jeu installé par taille avec la date de dernière partie, un bouton *Ouvrir le dossier* et *Désinstaller dans Steam* (c'est Steam qui désinstalle).
- **Restes :** cache de shaders et fichiers Workshop de jeux qui ne sont plus installés, ainsi que téléchargements abandonnés et dossiers temporaires, avec leur taille. Les restes sélectionnés vont uniquement à la corbeille (Windows, macOS, Linux) – jamais supprimés définitivement, et jamais un dossier de jeu.
- **Tests :** 7 nouveaux tests (`test_storage.py`), 333 au total.

## [0.7.5] – 2026-12-19

### Ajouté – Liste de souhaits et alerte promo
- **Liste de souhaits :** un nouveau bouton *Liste de souhaits …* dans l'onglet Free Packages affiche votre liste de souhaits Steam avec les prix du jour, les réductions et la fin de chaque promo – la plus forte réduction en premier. Un double-clic ouvre la page du magasin.
- **Alerte promo :** réglez une réduction minimale (50 % par défaut) et/ou un prix limite, et la fréquence de vérification (heures, 0 = désactivé). Les nouvelles promos sont écrites une fois par prix dans le journal ; quand une promo se termine, le jeu est oublié pour que la suivante soit signalée (`wishlist_alerts.json`). Fonctionne sans la connexion Free Packages – la liste doit être publique, ou une clé Web API saisie.
- **Tests :** 8 nouveaux tests (`test_wishlist.py`), 326 au total.

## [0.7.4] – 2026-12-19

### Ajouté – Activer plusieurs clés Steam d'un coup
- **Activer des clés :** un nouveau bouton *Activer des clés …* dans l'onglet Free Packages ouvre une fenêtre. Collez n'importe quel texte (mail, page de bundle, liste) – l'application y trouve chaque clé Steam et les active une par une sur votre compte, à quelques secondes d'intervalle, avec la connexion Free Packages.
- Chaque clé affiche son résultat (activée, déjà possédée, invalide, déjà utilisée, jeu de base manquant, bloquée par région …). Quand la limite horaire de Steam est atteinte, l'application s'arrête et le reste reste *en attente*. Le fichier d'historique `keys_redeemed.json` ne garde les clés que raccourcies (`ABCDE-*****-*****`).
- **Tests :** 8 nouveaux tests (`test_key_redeem.py`), 318 au total.

## [0.7.3] – 2026-12-19

### Ajouté – La steamclient64.dll de Steam
- **La bibliothèque de Steam :** en plus du `steam_api64.dll` d'un jeu, l'application peut maintenant parler à Steam via le `steamclient64.dll` du client Steam lui-même (comme Steam Achievement Manager). Elle correspond toujours à ta version de Steam et ne demande aucun jeu installé.
- *Automatique* (par défaut) continue d'utiliser le `steam_api64.dll` d'un jeu et ne passe à la bibliothèque de Steam que si aucun n'est trouvé. *Toujours celle de Steam* (Paramètres) l'utilise à chaque fois.
- **Tests :** 8 nouveaux tests (`test_steamclient.py`), 310 au total.

## [0.7.2] – 2026-12-19

### Ajouté – Pause quand tu joues toi-même
- **Pause quand tu joues toi-même :** toutes les 10 secondes, l'application regarde quelles applications Steam tournent (registre Windows, registry.vdf sous Linux). Si un jeu tourne sans avoir été lancé par l'application, Temps de jeu, Succès et le farm de cartes se mettent en pause – leurs jeux s'arrêtent et ceux interrompus repartent en tête de file avec le temps déjà écoulé.
- Une vingtaine de secondes après la fermeture de ton jeu, tout reprend tout seul. Les outils toujours actifs (Wallpaper Engine, SteamVR, redistribuables, runtimes Linux) ne comptent pas ; ajoute d'autres AppID sous *Ne compte pas comme jouer*. Activé par défaut, désactivable dans les paramètres.
- **Tests :** 8 nouveaux tests (`test_play_detect.py`), 302 au total.

## [0.7.1] – 2026-12-19

### Ajouté – Farmer les cartes à collectionner
- **Farmer les cartes à collectionner :** un nouveau bouton *Cartes à collectionner* dans la vue Temps de jeu lit ta page de badges sur steamcommunity.com (avec la connexion de l'onglet Free Packages) et liste chaque jeu qui a encore des cartes à obtenir, ceux qui en ont le moins en premier.
- *Lancer le farm* fait tourner jusqu'à N de ces jeux à la fois (4 par défaut), relit la page de badges toutes les quelques minutes (20 par défaut), arrête les jeux sans cartes restantes et lance les suivants jusqu'à ce qu'il n'en reste plus. Les jeux exclus sont ignorés ; le farm partage la limite Steam de 32 jeux avec les autres modes.
- **Tests :** 10 nouveaux tests (`test_card_farming.py`), 294 au total.

## [0.7.0] – 2026-12-19

### Ajouté – Nettoyer les licences gratuites
- **Nettoyer les licences gratuites :** un nouveau bouton *Nettoyer les licences gratuites …* dans l'onglet Free Packages liste les licences gratuites de ton compte Steam que Steam permet de retirer – la même liste que Steam › Compte › Licences – avec une recherche et un filtre *seulement celles récupérées par cette application*.
- Sélectionne des lignes, confirme, et elles sont retirées une par une avec une courte pause. Rien n'est retiré tout seul. Les paquets retirés ne sont plus récupérés par Free Packages ni par le veilleur ; on ne peut récupérer un paquet que tant qu'il est encore gratuit.
- **Tests :** 6 nouveaux tests (`test_license_cleanup.py`), 289 au total.

## [0.6.9] – 2026-12-19

### Ajouté – Veilleur pour les jeux offerts temporairement
- **Veilleur :** une nouvelle ligne dans l'onglet Free Packages demande au Steam Store toutes les quelques heures (tu choisis la fréquence, 0 = désactivé) quels jeux payants sont à -100 % en ce moment – gratuits à conserver – et récupère seul les nouveaux tant que l'application est ouverte. Les jeux free-to-play sont exclus.
- Il respecte ta limite d'activations, ignore ce que tu possèdes, as déjà récupéré ou ignoré, et se contente de signaler les trouvailles si la récupération automatique est désactivée ou si tu n'es pas connecté. *Vérifier maintenant* le lance tout de suite ; la ligne affiche la prochaine et la dernière vérification. Désactivé par défaut ; les deux applications partagent le fichier free_watch.json.
- **Tests :** 7 nouveaux tests (`test_free_watch.py`), 283 au total.

## [0.6.8] – 2026-12-19

### Ajouté – Déblocage naturel des succès
- **Débloquer naturellement :** un nouvel interrupteur dans les paramètres débloque d'abord les succès les plus courants – triés selon le nombre de joueurs qui les ont dans le monde – pour que ton profil se remplisse comme celui d'un vrai joueur, et non dans l'ordre interne du jeu.
- **Pauses aléatoires :** à côté de *Délai* il y a maintenant un champ *jusqu'à*. S'il est plus grand que le délai, chaque pause entre deux succès a une durée aléatoire entre les deux (p. ex. 5–30 minutes). L'aperçu et la confirmation l'indiquent. Les deux sont désactivés par défaut ; le comportement actuel ne change pas.
- **Tests :** 4 nouveaux tests (`test_natural_unlock.py`), 276 au total.

## [0.6.7] – 2026-12-19

### Ajouté – Vue des succès par jeu (débloquer ou rebloquer des succès précis)
- **Clic droit sur un jeu → Afficher les succès :** une fenêtre liste tous les succès de ce jeu avec leur état, leur description, ta date de déblocage et le nombre de joueurs qui les ont dans le monde. Avec recherche et filtre *Tous / Débloqués / Verrouillés*. Les textes sont dans la langue de ton client Steam.
- **Débloquer ou rebloquer exactement ce que tu sélectionnes** – avec confirmation, enregistré tout de suite sur Steam. Rebloquer (comme Steam Achievement Manager) efface aussi la date de déblocage. Les succès protégés 🔒 (seul le serveur du jeu peut les modifier) sont ignorés. Les exécutions automatiques ne touchent toujours jamais aux succès d'elles-mêmes.
- **Fonctionnement :** le worker a deux nouveaux modes, `--list-achievements` et `--unlock` / `--lock` avec les noms des succès ; Steam affiche le jeu comme lancé quelques secondes pendant la lecture ou l'enregistrement.
- **Tests :** 8 nouveaux tests (`test_achievement_view.py`), 272 au total.

## [0.6.6] – 2026-12-19

### Ajouté – Free Packages : seulement les offres gratuites, démos vraiment exclues
- **Offres gratuites uniquement (−100 %) :** un nouveau filtre exclut les jeux toujours gratuits (free to play) et ne garde que les offres gratuites limitées dans le temps – celles que tu gardes pour toujours une fois activées. L'application interroge le Steam Store juste avant l'activation (réponses gardées une semaine dans `appdetails_cache.json`).
- **Démos vraiment exclues :** avec *Démos* désactivé, les démos qui passent à travers la recherche Steam sont maintenant reconnues grâce à leurs données boutique et exclues aussi. Les deux filtres masquent seulement des paquets sans rien enregistrer comme ignoré ; les désactiver ramène tout.
- **Tests :** 5 nouveaux tests (`test_cost_filter.py`), 264 au total.

## [0.6.4] – 2026-12-19

### Sécurité – Cookies de connexion Steam dans le Gestionnaire d'identification Windows
- **Plus de cookies en clair :** sous Windows, les deux cookies Steam des Free Packages (`sessionid`, `steamLoginSecure`) sont désormais dans le Gestionnaire d'identification Windows (*Panneau de configuration › Gestionnaire d'identification › Informations d'identification Windows*, entrée `SteamIdleAutomation/FreePackagesCookies`), chiffrés avec ta session Windows. `config.json` ne contient plus que des champs vides, un dossier de données copié ou synchronisé n'emporte donc plus ta connexion Steam.
- **Déplacés automatiquement :** les cookies laissés dans `config.json` par une ancienne version y sont déplacés au prochain démarrage et retirés du fichier. Les deux programmes partagent l'entrée, une seule connexion suffit. Désactiver *Enregistrer les cookies* la supprime. macOS et Linux gardent l'ancien comportement pour l'instant.
- **Tests :** 7 nouveaux tests (`test_credstore.py`), 259 au total.

## [0.6.3] – 2026-12-19

### Ajouté – Succès protégés et protection du remboursement
- **Les succès protégés sont ignorés :** certains succès ne peuvent être accordés que par le serveur du jeu (Steam Achievement Manager les appelle *protégés*). L'application les lit dans le cache local de Steam (`appcache/stats/UserGameStatsSchema_<AppID>.bin`), n'essaie plus de les débloquer et considère un jeu comme terminé quand il ne reste que des succès protégés. La liste les affiche sous la forme `🔒 n`.
- **Protection du remboursement :** Steam rembourse un jeu dans les 14 jours suivant l'achat s'il a été joué moins de 2 heures. Les jeux que l'application voit pour la première fois ne sont plus touchés tant que 14 jours ne sont pas passés ou que 2 heures ne sont pas atteintes, l'idle ne mange donc jamais ton droit au remboursement. L'application retient quand elle a vu chaque jeu pour la première fois (`first_seen.json`, partagé par les deux programmes) ; au tout premier démarrage, chaque jeu compte comme ancien, rien n'est donc retenu. Les licences gratuites ne comptent pas, et lancer un jeu à la main fonctionne toujours. Réglage : *Protection du remboursement* (activé), jours et heures réglables.
- **Tests :** 8 nouveaux tests (`test_refund_protected.py`), 252 au total.

## [0.6.2] – 2026-12-19

### Ajouté – Free Packages : vérifications avant l'activation
- **Jeux possédés directement depuis ton compte Steam :** une seule requête à Steam (`/dynamicstore/userdata`) liste toutes les applications et tous les paquets que tu possèdes, ainsi que ta liste de souhaits et ta liste d'ignorés. Ce que tu as déjà n'est plus tenté. Réglage : *Possession depuis le compte Steam* (activé).
- **Vérification préalable :** avant une activation, l'application demande au Steam Store si le paquet est un DLC ou une bande-son dont tu ne possèdes pas le jeu de base, ou s'il n'a pas de page boutique pour ton compte (blocage régional, retiré). Ces paquets sont ignorés tout de suite et enregistrés avec la raison : ils ne coûtent aucune des ~30 activations par 90 minutes. Les réponses sont gardées une semaine (`appdetails_cache.json`). Réglage : *Vérification préalable* (activé).
- **Nouveaux filtres :** *Exclure les jeux ignorés* (activé) et *Liste de souhaits uniquement* (désactivé). Ils masquent seulement des paquets sans rien enregistrer comme ignoré ; les désactiver ramène tout.
- **Tests :** 9 nouveaux tests (`test_store_userdata.py`), 244 au total.

## [0.6.1] – 2026-12-19

### Ajouté – versions portables pour Linux et macOS
- **AppImage Linux :** chaque version contient maintenant `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` et `…-linux-arm64-Portable.AppImage` – un fichier, `chmod +x`, double-clic. Rien n'est installé ; le `.tar.gz` et le `.deb` restent inchangés.
- **ZIP portable macOS :** `…-Python-Tkinter-macos-arm64-Portable.zip` contient la même `SteamIdleAutomation.app` signée ad hoc que le `.dmg`, plus une courte note *First Launch*. Décompressez, placez-la où vous voulez, lancez-la (la première fois : clic droit → *Ouvrir*).
- **Dossier de données à côté de l'AppImage :** une AppImage s'exécute depuis un dossier temporaire qui change à chaque lancement. Le programme utilise désormais le dossier contenant le fichier `.AppImage` comme son propre dossier : *Dossier de données → À côté du programme* et une `libsteam_api.so` placée à côté fonctionnent.
- **Vérifié à chaque pull request :** un nouveau contrôle construit et teste l'AppImage (x86_64 + ARM64) et le ZIP macOS. 4 nouveaux tests (`test_portable_builds.py`).

## [0.6.0] – 2026-12-19

### Corrigé – Free Packages : la vraie limite de Steam et des messages d'erreur clairs
- **Fin de la boucle de reconnexion :** un HTTP 403 de Steam signifie désormais *ce paquet est bloqué pour votre compte* (blocage régional ou retiré), et non *déconnecté*. Avant, un seul paquet de ce type (p. ex. SubID 105502) faisait renouveler la connexion des milliers de fois. Un frein d'urgence arrête aussi le pipeline après 3 renouvellements de session en 10 minutes.
- **La vraie limite de Steam :** environ 30 licences gratuites par 90 minutes, et non 50 par heure. L'application compte ses propres activations (partagées par les deux programmes) et se met en pause d'elle-même avant que Steam ne refuse. Réglages : *Limite Steam : activations max.* et *par (min)*, 0 = désactivé, librement réglable. Les nouvelles installations démarrent avec 30 / 90 ; les installations existantes gardent 50 / 60 jusqu'à ce que vous le changiez.
- **Les 84 codes de résultat de Steam :** chaque réponse est d'abord classée selon son numéro (possédé, limite, jeu de base manquant, indisponible, temporaire, compte), et la colonne Remarque affiche le message de Steam dans la langue de l'application – mot pour mot quand Steam envoie une page d'erreur. Les paquets qui exigent un jeu de base ou sont bloqués par région sont ignorés aussitôt au lieu d'être retentés.
- **Journal plus petit :** au-delà de 10 Mo, le fichier journal est renommé en `.1` (3 anciens fichiers au plus sont conservés).
- **Limites du journal au choix (onglet Journal) :** découper le journal à la taille voulue ou jamais, garder autant d'anciennes parties que souhaité (0 = toutes, la plus ancienne part en premier). Une note explique que sans découpage rien n'est supprimé automatiquement et que seul « Vider le fichier » libère de la place. « Vider le fichier » supprime aussi les anciennes parties ; le niveau de journal passe des Paramètres à l'onglet Journal.
- **Tests :** 21 nouveaux tests (`test_claim_limits.py`), 231 au total.

## [0.5.9] – 2026-12-18

### Ajouté – un champ de recherche dans chaque colonne
- **Recherche par colonne :** chaque tableau a maintenant une rangée de champs de recherche juste aux en-têtes de colonne – tapez dans *Nom*, *AppID*, *Temps de jeu*, *Statut* … et seules les lignes correspondantes restent. Plusieurs champs se combinent.
- **Petit langage de recherche :** texte simple (casse et ordre des mots sans importance), `!demo` masque les correspondances, `>20`, `<5`, `>=`, `<=`, `=` et `5..10` comparent le premier nombre de la cellule (heures, %, succès), `a | b` trouve l'un ou l'autre. *Échap* vide un champ ; les champs actifs sont mis en évidence.
- **Où :** le tableau de la bibliothèque (⏱ Temps de jeu / 🏆 Succès) et le tableau 🎁 Free Packages. Les jeux en cours continuent de se mettre à jour avec un filtre actif ; la colonne *#* garde la position dans la liste complète.
- **Tests :** 10 nouveaux tests (`test_column_filter.py`), 209 au total.

## [0.5.8] – 2026-12-18

### Ajouté – Setup combiné pour Windows
- **Un Setup pour les deux programmes :** le nouveau `SteamIdleAutomation-v…-Combo-Setup.exe` installe Python/Tkinter et Flutter/Dart en une fois. Chaque programme garde son nom, son dossier, son entrée du menu Démarrer, son désinstalleur et sa vérification des mises à jour – le Setup combiné lance simplement les deux Setups normaux l'un après l'autre, en silence.
- **Aussi le programme de mise à jour :** relancé, il met à jour les programmes déjà installés, dans leur dossier actuel et pour le(s) même(s) utilisateur(s). La page *Prêt* indique ce qui va se passer, p. ex. *mise à jour 0.5.7 → 0.5.8* ou *nouvelle installation*.
- **Au choix :** les deux sont cochés ; décochez celui que vous ne voulez pas. Icônes de bureau et *Lancer après l'installation* sont facultatifs.
- **Chaque Setup est aussi le programme de mise à jour :** les Setups Python/Tkinter et Flutter/Dart détectent maintenant une installation existante et ne demandent que l'essentiel – plus de pages licence, dossier, menu Démarrer ou tâches. Ils gardent le dossier, les raccourcis et le mode d'installation, ferment le programme en cours et affichent *Mise à jour 0.5.7 → 0.5.8* avant de mettre à jour sur place. Paramètres et progression sont conservés.
- **Vérifié à chaque pull request :** un test Windows construit le Setup combiné avec des Setups factices, l'exécute deux fois (installation, mise à jour) et vérifie deux programmes séparés dans deux dossiers.

## [0.5.7] – 2026-12-18

### Ajouté – Télécommande mobile
- **Pilotage depuis le téléphone :** *Paramètres → Télécommande mobile*. Activez-la, scannez le QR code et le navigateur du téléphone affiche la vue d'ensemble : progression, temps restant, jeux en cours et démarrer/arrêter pour ⏱ Temps de jeu, 🏆 Succès et 🎁 Free Packages.
- **Comme une app sur l'écran d'accueil :** iPhone *Partager → Sur l'écran d'accueil*, Android *Installer l'application*. Look Steam sombre, anglais et allemand.
- **Listes et jeux individuels :** Temps de jeu, Succès et Free Packages avec recherche et filtres ; démarrer ou arrêter un jeu d'un tap ; changer le nombre de jeux en parallèle ; lire le journal.
- **Notifications :** exécution démarrée, terminée ou arrêtée, jeu à l'objectif, paquets ajoutés.
- **Sûr :** désactivé par défaut. Chaque requête exige le code d'appairage de 8 caractères ; 10 codes faux bloquent l'adresse une minute ; *Nouveau code* déconnecte tous les téléphones. Les succès ne démarrent qu'après confirmation sur le téléphone. En déplacement : Tailscale.
- **Une télécommande pour les deux programmes :** Python/Tkinter et Flutter/Dart servent la même page et la même API.
- **Prêt pour une app native :** API documentée et versionnée (`docs/REMOTE_API.md`) avec liste des capacités, flux d'événements pour les notifications push et un format de QR lisible par une app.
- **Tests :** 13 nouveaux tests (`test_remote_server.py`), 191 au total.

## [0.5.6] – 2026-12-18

### Corrigé – Une seule liste dans l'ordre de démarrage, et onglets pour les succès
- **Plus de jeux cachés au démarrage :** avec un objectif de temps de jeu, seules les vraies heures de Steam décident de ce qui est terminé. Les jeux listés dans `done.json` d'une exécution précédente apparaissaient ouverts mais étaient ignorés en silence au démarrage (par ex. 30 jeux à 25,x h sur 26 h).
- **Une seule liste, traitée de haut en bas :** dans ⏱ Temps de jeu, les jeux en cours, en attente et ouverts partagent une liste dans l'ordre choisi. Un jeu en cours ne saute plus dans un bloc en haut ; il se place selon ses heures et monte en direct.
- **Onglets Succès :** *Tous / Ouverts / Terminés / Vérifiés – protégés / Ignorés* au-dessus du tableau, comme pour les Free Packages. Ils remplacent la fenêtre séparée *Afficher la liste*.
- **Free Packages :** le lien *Ignorés* ouvre l'onglet *Ignorés* au lieu d'une fenêtre séparée ; *Réessayer les refusés* est à côté des onglets.
- **Tests :** 178 au total.

## [0.5.5] – 2026-12-18

### Ajouté & corrigé – Ordre du temps de jeu et arrêt fiable à l'objectif
- **Ordre pour ⏱ Temps de jeu :** nouveau champ *Ordre* au-dessus du tableau : *moins de temps restant d'abord* (par défaut – les jeux les plus proches de l'objectif démarrent en premier), *plus de temps restant d'abord*, *nom A → Z / Z → A* et *aléatoire* (avec *Remélanger*). Il trie le tableau et la file de démarrage de la même façon et est enregistré sous `playtime_order`.
- **Jeux en attente dans le vrai ordre de démarrage :** le tableau les classait par nom, les jeux suivants semblaient donc aléatoires. Le prochain jeu à démarrer est maintenant toujours en haut.
- **Les nouveaux jeux gardent l'ordre :** les jeux trouvés par l'actualisation automatique s'insèrent dans l'ordre choisi au lieu d'être ajoutés à la fin.
- **Jamais au-delà de l'objectif :** les jeux en attente reçoivent leur temps de jeu à jour à chaque actualisation ; un jeu qui a gagné du temps ailleurs ne redémarre plus avec son ancien temps restant, trop long. Les jeux ayant déjà atteint l'objectif sont retirés et jamais démarrés.
- **Tests :** 12 nouveaux tests (`test_playtime_order.py`), 175 au total.

## [0.5.4] – 2026-12-18

### Corrigé – toute la bibliothèque est de nouveau trouvée (plus de 1 500 titres au lieu d'environ 600)
- **Nouveau format du cache Steam :** les clients Steam récents ne gardent plus la liste locale des applications dans un seul fichier (`appcache/appinfo.vdf`), mais dans 256 petits fichiers (`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`). L'application ne connaissait pas ce format, ne trouvait aucun titre local et n'affichait que ce que renvoie la Steam Web API (environ 600 jeux achetés et joués). Les licences gratuites, les free-to-play jamais lancés, les outils et logiciels du client Steam local sont de retour.
- Les anciens clients Steam avec le fichier unique fonctionnent toujours.
- **Tests :** 2 nouveaux tests, 163 au total.

## [0.5.3] – 2026-12-18

### Ajouté – programme autonome avec son propre nom, son journal et sa vérification des mises à jour
- **Nom clair partout :** titre de la fenêtre, *Applications et fonctionnalités* de Windows, menu Démarrer et raccourci du bureau affichent *Steam Idle Automation v0.5.3 (Python/Tkinter)*. Les anciens raccourcis « (Python) » sont remplacés lors de la mise à jour.
- **Journal propre :** ce fichier. Le programme Flutter/Dart a le sien (`CHANGELOG-Flutter.md`).
- **Vérification des mises à jour :** au démarrage, l'application cherche une version plus récente et n'affiche que les changements de ce programme. *Mettre à jour* télécharge et lance son propre Setup ; les copies portables ouvrent la page de téléchargement. Paramètres : *Rechercher une nouvelle version au démarrage* et *Rechercher les mises à jour*.
- **Nouveaux noms de fichiers :** `…-Python-Tkinter-Setup.exe`, `…-Python-Tkinter-Portable.exe`, `…-Python-Tkinter-macos-arm64.dmg`, `…-Python-Tkinter-linux-….tar.gz/.deb`.
- **Tests :** 7 nouveaux tests (`test_updater.py`), 161 au total.

## [0.5.2] – 2026-12-16

### Corrigé – paquets Windows propres, vrais nombres de succès et bon numéro de version
- **Python et Flutter ne s'écrasent plus :** les deux installeurs Windows utilisaient le même AppId, le même dossier et le même nom de raccourci ; installer l'un remplaçait l'autre et le raccourci pouvait lancer la mauvaise app. L'édition Python a désormais son propre AppId, dossier et raccourci *Steam Idle Automation (Python)* ; l'édition Flutter s'installe en *Steam Idle Automation (Flutter)* et supprime les restes Python de son dossier.
- **Noms de fichiers clairs :** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` et `…-Python-Portable.exe`.
- **Les nombres de succès se chargent pour toute la bibliothèque :** l'app Flutter interrogeait Steam jeu par jeu (environ 1 800 requêtes à la fois) ; Steam en limitait la plupart et ces jeux restaient *ouvert (?)*. Elle demande maintenant 100 jeux par requête comme l'app Python, réessaie les requêtes limitées avec pause, et reconnaît les jeux sans succès (serveurs dédiés, outils).
- **Bonne version partout :** le titre de la fenêtre et la barre latérale affichaient *v2.2* / *v2.3* en dur ; la version vient désormais d'une seule constante.
- **Tests :** 2 nouveaux tests Flutter (`ach_counts_test.dart`), 43 au total.

## [0.5.0] – 2026-12-15

### Ajouté – App Python : ordre de la liste, onglets d'état et tuiles cliquables pour les Free Packages
- **Ordre de la liste** avec les mêmes 8 choix que l'app Flutter : succès (le plus/le moins d'abord), nom A–Z / Z–A, AppID (plus récent/plus ancien d'abord), état et aléatoire. Il ne trie que ce qui est déjà chargé – aucun nouveau scan du Store.
- **Onglets d'état** au-dessus du tableau Free Packages : *Tous*, *Ouverts*, *Ajoutés* et *Ignorés*, chacun avec son nombre.
- **Tuiles cliquables :** *Résultats* affiche tout, *Ajoutés* va aux paquets ajoutés, *Temps restant* aux paquets ouverts.
- **Ordre de scan du Store séparé** (pertinence, plus récents, meilleures évaluations), enregistré sous `free_store_sort_by`. Les anciens réglages sont repris automatiquement, les deux apps lisent donc `free_sort_by` de la même façon (ordre de la liste).
- **L'enregistrement conserve les réglages de l'autre app :** l'app Python ne supprime plus les clés que seule l'app Flutter connaît en enregistrant `config.json`.
- **Tests :** 8 nouveaux tests (`test_free_view.py`), 154 tests Python au total.

## [0.4.1] – 2026-12-14

### Corrections
- **Clic traversant sur la fenêtre maximisée derrière lors de la fermeture (X) sous Windows 10/11 HiDPI et multi-écrans (`src/steam_idle/app.py`) :**
  - Activation de **Per-Monitor V2 DPI Awareness** natif de Windows avant `tk.Tk()` et mise à l'échelle de la géométrie et des hauteurs de lignes (`get_ui_scale()`), corrigeant le bug de hit-test Windows 10/11 en coin supérieur droit où le clic sur **X** pouvait fermer la fenêtre maximisée derrière (ex. le navigateur), tout en rendant l'interface nette en 4K.
  - Garde de réentrance (`_closing`) et `root.destroy()` différé de 50 ms dans `on_close()` afin que Windows termine proprement `WM_NCLBUTTONUP` avant de fermer la fenêtre.

## [0.4.0] – 2026-12-14

### Ajouts et améliorations
- **Transmission en temps réel des Paquets gratuits vers Temps de jeu et Succès (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`) :**
  - Chaque paquet réclamé avec succès par le thread **🎁 Free Packages** (pipeline continu, sonde de fin de cooldown anticipée ou ajout individuel par clic droit) est poussé **immédiatement en temps réel (0 ms)** dans les listes, compteurs et ETA de **⏱ Playtime** et **🏆 Achievements**, même à l'arrêt et sans attendre le cache de l'API Web Steam.
  - Les planificateurs actifs reçoivent le jeu directement dans leurs files en direct (en respectant l'ordre actif des Succès), tandis que les planificateurs en **⏸ Standby** se réveillent automatiquement après un court délai de 2,5 s pour laisser le client Steam local enregistrer la licence.
  - `_merge_live_library()` préserve les jeux ajoutés en temps réel face aux retards de l'API Web Steam, et les imports par SubID uniquement planifient une synchronisation en arrière-plan.

## [0.3.9] – 2026-12-14

### Ajouté & Amélioré
- **Barre de titre Windows 10/11 sombre même sans focus (`src/steam_idle/app.py`) :** Attributs DWM natifs (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`) sur la fenêtre principale et tous les dialogues.
- **Menus déroulants propres sans surlignage bleu persistant (`src/steam_idle/app.py`) :** Couleurs de sélection `TCombobox` harmonisées et désélection automatique après choix.
- **Démarrage / ajout individuel par clic droit dans les 3 modes (`app.py`, `scheduler.py`) :** **⏱ Temps de jeu** (*Lancer ce jeu maintenant*), **🏆 Succès** (*Débloquer les succès de ce jeu maintenant*) et **🎁 Free Packages** (*Ajouter ce paquet maintenant*).

## [0.3.8] – 2026-12-14

### Ajouté – Première version stable multiplateforme (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 & ARM64)
- **Prise en charge complète de macOS Apple Silicon (ARM64) et Linux (x86_64 + ARM64) :**
  - **Détection Steamworks multiplateforme (`steamworks.py`) :** détecte et valide automatiquement `steam_api64.dll` (Windows PE64), `libsteam_api.dylib` (macOS Mach-O `arm64` / Universal2, y compris dans les bundles `.app`/`.bundle`) et `libsteam_api.so` (Linux ELF64 `x86_64` & `aarch64`).
  - **Dossiers Steam, configuration, nettoyage et connexion (`library.py`, `config.py`, `cleanup.py`, `steam_login.py`) :** détection automatique de Steam sur macOS (`~/Library/Application Support/Steam`) et Linux (natif, Flatpak et Snap), redémarrage de Steam sur macOS/Linux et nettoyage POSIX du mini-navigateur.
  - **Finition UI macOS & Linux (`virtual_table.py`, `app.py`, `start.sh`) :** clic droit macOS (`<Button-2>` / `Ctrl+Clic`), défilement trackpad macOS & X11 Linux, icône PNG et lanceur `start.sh`.
- **Empaquetage multiplateforme & CI 4 OS :** génération d'icônes `.ico`/`.png`/`.icns` et publication automatique de **8 fichiers** : Windows (`.exe` portable & installateur), macOS ARM64 (`.dmg`), Linux x86_64 & ARM64 (`.tar.gz` + `install.sh` et `.deb`), archive source et paquet GHCR.

## [0.3.7] – 2026-12-14

### Corrigé
- **Synchronisation exacte 1:1 entre le tableau Succès et la file de démarrage (plus de saut au lancement) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`) :**
  - Auparavant, les jeux déjà présents dans `achievements_done.json` mais ayant encore des succès protégés/DLC apparaissaient en haut comme **`○ ouvert`** avant le démarrage, puis étaient ignorés au lancement, faisant brusquement basculer la liste.
  - Ces titres disposent désormais de leur propre statut **`✔ vérifié (protégé)`** (`ROW_CHECKED`) sous les vrais jeux ouverts, afin que l'ordre affiché corresponde exactement à la file de démarrage.
- **Menu contextuel clic droit dans le tableau (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`) :**
  - Un clic droit sur un jeu vérifié/terminé dans **🏆 Succès** propose **↻ Revérifier les succès** (avec remise en file en direct), en plus d'ouvrir la page Steam et de copier l'AppID.

## [0.3.6] – 2026-12-14

### Ajouté
- **Ordre configurable pour l'aperçu et le déblocage des succès (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`) :**
  - Nouveau menu déroulant **Ordre** juste au-dessus du tableau **🏆 Succès** (synchronisé dans **Paramètres → Extras**), enregistré sous `achievements_order` dans `config.json`, avec **7 modes de tri** :
    - **📈 Progression (les plus proches de 100 %)** *(par défaut)*
    - **🏆 Plus grand nombre de succès d'abord (du plus grand au plus petit)**
    - **🏆 Plus petit nombre de succès d'abord (du plus petit au plus grand)**
    - **🎯 Plus grand nombre de succès restants d'abord**
    - **🔤 Nom (A → Z)** et **🔤 Nom (Z → A)**
    - **🎲 Aléatoire** – ordre stable lors des rafraîchissements avec bouton **🔀 Remélanger**
  - **Réorganisation en direct et synchronisation exacte :** Changer l'ordre met immédiatement à jour le tableau, l'aperçu et toute file de succès **en cours d'exécution** (`Scheduler.reorder_pending`) sans interrompre les jeux actifs.

## [0.3.5] – 2026-12-14

### Corrigé
- **Les sondes aléatoires et de cooldown échouées retournent immédiatement à leur position d'origine (plus de lignes vertes bloquées) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`) :**
  - Auparavant, les sondes aléatoires de `run_deep_sanity_probe()` passaient en `CLAIM_CLAIMING` (épinglées en haut en vert) sans réinitialiser leur état en cas d'échec, accumulant des lignes bloquées en haut de la liste.
  - Les sondes aléatoires échouées (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) et les sondes de cooldown en arrière-plan réémettent désormais immédiatement `waiting`, renvoyant chaque paquet à son rang trié d'origine (`○ En attente`).
  - Suppression d'une condition de concurrence entre le thread worker et l'interface dans `_upsert_free_row(..., update_state=False)`, et nettoyage automatique des états `CLAIM_CHECKING` / `CLAIM_CLAIMING` restants au redémarrage après cooldown ou à l'arrêt.
- **Couleurs d'état plus claires dans le tableau Free Packages (`src/steam_idle/app.py`) :**
  - **Ambre (`#f0b429`)** indique désormais les requêtes en cours (`⏳ Vérification…` / `▶ Ajout…`), tandis que le **Vert (`#a4d007`)** est réservé exclusivement aux paquets **réellement ajoutés** (`✔ Ajouté`).

## [0.3.4] – 2026-12-14

### Amélioré
- **Test aléatoire sur tout le catalogue contre les blocs de 3+ paquets bloqués (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`) :**
  - Avant de déclarer un cooldown après 3 rejets `HTTP 500` consécutifs, teste jusqu’à **2 nouveaux paquets tirés au hasard dans tout le catalogue** (si l’un réussit, aucun cooldown n’est actif et les 3 paquets bloqués avancent vers leur exclusion auto 3×) ; les sondes de cooldown piochent aussi au hasard.

## [0.3.3] – 2026-12-14

### Ajouté
- **Menu contextuel clic droit pour ignorer manuellement un paquet (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`) :**
  - Clic droit sur n’importe quelle ligne de **🎁 Free Packages** pour **⏭ Ignorer le paquet** (ou annuler), ouvrir la page Steam ou copier AppID/SubID ; prend effet en direct même pendant un cooldown et s’affiche sous **👤 Ignoré manuellement** dans **`X ignorés ↗`**.

## [0.3.2] – 2026-12-14

### Amélioré
- **Barres de défilement toujours visibles, plus grandes et très contrastées (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`) :**
  - Hauteur minimale de 10 % pour le curseur même sur 25 000–100 000+ lignes, largeur permanente d’environ 19 px bleu acier avec stries de préhension, ancrage prioritaire à droite sans rognage et remplacement de la barre masquable de l’onglet **📜 Journal**.

## [0.3.1] – 2026-12-14

### Ajouté
- **Ignorer automatiquement les paquets gratuits bloqués après 3 rejets confirmés (`src/steam_idle/freepackages.py`) :**
  - Si un paquet individuel échoue 3 fois hors cooldown réel (confirmé par un autre ajout réussi, ex. restriction régionale `HTTP 500`, réglable dans **Paramètres → Free Packages**), il est automatiquement ignoré et les sondes de cooldown tournent pour éviter tout blocage.
- **Lien cliquable « X ignorés ↗ » sous « Ajoutés » (`src/steam_idle/app.py`) :**
  - Ouvre la liste détaillée de tous les paquets ignorés avec raison, catégorie, recherche, double-clic vers Steam et boutons **↻ Réessayer**.

## [0.3.0] – 2026-12-14

### Ajouté
- **Journal de débogage continu configurable (`src/steam_idle/debug_log.py`) :**
  - **Trois niveaux de journalisation** réglables dans **Paramètres → Extras** et directement dans l’onglet **📜 Journal** (`off` aucun fichier, `important` par défaut pour les événements importants/erreurs, et `all` pour une trace complète de tous les sous-systèmes incluant `worker --debug`, HTTP, CDP, pool 32 emplacements et exceptions non capturées).
  - **Fichier unique continu avec lignes vides à chaque redémarrage :** Chaque lancement ajoute **3 lignes vides** suivies d’une bannière de session dans `steam_idle.log` sans jamais écraser l’historique.
  - **Masquage automatique des secrets** (clé API, `sessionid`, `steamLoginSecure`) et barre d’outils enrichie dans **📜 Journal** (ouvrir le fichier/dossier, afficher les détails debug en direct, taille du fichier, effacer).

## [0.2.9] – 2026-12-14

### Corrigé
- **Capture des cookies du Mini-Navigateur avec Microsoft Edge sous Windows 11 (`src/steam_idle/steam_login.py`) :**
  - Corrige l’annulation prématurée causée par le relanceur compat-layer d’Edge (`--edge-skip-compat-layer-relaunch`), suit l’état via CDP, ferme proprement avec `Browser.close` (zéro processus orphelin) et redirige vers l’accueil Steam Store plutôt que `/account/licenses/`.

## [0.2.8] – 2026-12-14

### Ajouté
- **Mini-navigateur de connexion Steam intégré & renouvellement auto 24 h (`src/steam_idle/steam_login.py`) :**
  - **Bouton en un clic `🌐 Steam Login`** dans **🎁 Free Packages** et **Paramètres** – plus besoin de copier `sessionid` et `steamLoginSecure` manuellement via F12 !
  - Ouvre une fenêtre mini-navigateur sans barre d’outils (Edge/Chrome/Brave) sur `store.steampowered.com/login/` avec profil isolé (`steam_login_profile`), récupère et vérifie automatiquement les deux cookies puis ferme la fenêtre.
  - **Renouvellement automatique nocturne 24 h :** Avec « Se souvenir de moi » coché, la pipeline renouvelle silencieusement les cookies expirés en arrière-plan (`--headless=new`). Bouton **✖ Supprimer le profil de connexion** inclus.

## [0.2.7] – 2026-12-14

### Ajouté
- **Surlignage de ligne au clic et double-clic vers la page Steam (`VirtualTable`) :**
  - Cliquer sur une ligne dans **🎁 Free Packages**, **⏱ Temps de jeu** ou **🏆 Succès** la surligne de gauche à droite (`#2e5c8a`) tout en suivant l’élément lors du défilement ou du tri en direct.
  - Double-cliquer (ou `Entrée`) ouvre directement la page Steam Store correspondante (`/app/<appid>/` ou `/sub/<subid>/`).

### Corrigé
- **Crash `UnicodeEncodeError: 'charmap'` du worker dans l’`.exe` (`entry.py` & `worker.py`) :** Force UTF-8 (`errors="replace"`) sur `stdout`/`stderr` pour que les succès avec caractères Unicode/émojis ne fassent plus planter le worker.
- **Couverture complète à 100 % du scan Free Packages :** Utilise le tri déterministe `Released_DESC` pour éviter les 15–35 % de doublons de pagination du tri Pertinence et met à niveau les anciens caches incomplets automatiquement.
- **Expiration de session non bloquante la nuit & renouvellement auto de `sessionid` :** Re-vérifie `verify_session()` avant d’abandonner et affiche un avertissement intégré sans figer l’interface.

## [0.2.6] – 2026-12-14

### Corrigé
- **Le scan Free Packages ne s’arrête plus après quelques milliers d’éléments (`src/steam_idle/freepackages.py`) :**
  - **Reprise automatique après `HTTP 429` avec compte à rebours :** Sauvegarde immédiate du cache, cadence adaptative (`0,4 s` de base), attente patiente de la limite Steam (`15 s → 30 s → 60 s …`) avec compte à rebours en direct et reprise automatique jusqu’à 100 %.
  - **Récupération des erreurs `5xx`, `IncompleteRead` et pages vides :** Capture `http.client.HTTPException`, réessaie automatiquement les erreurs réseau/JSON transitoires ainsi que les pages vides en milieu de catalogue, sans jamais couper le scan silencieusement.

## [0.2.5] – 2026-12-14

### Ajouté
- **Actualisation automatique (au démarrage et en cours) + Mode Veille / Pause pour nouveaux jeux :**
  - **Bibliothèque fraîche au démarrage :** Cliquer sur **▶ Démarrer** dans **⏱ Temps de jeu** ou **🏆 Succès** recharge toujours votre bibliothèque Steam (y compris l’avancement exact des succès).
  - **Actualisation périodique en direct (`auto_refresh_minutes`, défaut `3 min`, `0 = désactivé`) :** Pendant l’exécution ou en veille, la bibliothèque s’actualise en arrière-plan et ajoute immédiatement les nouveaux jeux aux files actives.
  - **Réveil instantané via Free Packages :** Lorsque **🎁 Free Packages** réclame de nouveaux jeux, une actualisation automatique réveille aussitôt **🏆 Succès** et **⏱ Temps de jeu**.
  - **Mode Veille / Pause (`watch_for_new_games`, activé par défaut) :** Une fois les jeux ouverts terminés, le mode passe en **⏸ Veille** (badge ambre + compte à rebours) en attendant de nouveaux jeux jusqu’à un **■ Stop** manuel. **Recharger** fonctionne aussi en direct.

## [0.2.4] – 2026-12-14

### Ajouté
- **Tableaux virtualisés complets (`src/steam_idle/virtual_table.py`) – TOUS les paquets défilables à 60 FPS :**
  - **🎁 Free Packages :** Suppression totale de l’ancienne limite d’affichage de 450 lignes. Chaque paquet chargé et importé (10 000–66 000+ entrées) figure désormais dans la liste défilable – Actifs → tous En attente → tous Ajoutés/Ignorés → tous Déjà possédés – avec une nouvelle colonne de rang **`#`** et un indicateur de plage visible en direct.
  - **⏱ Temps de jeu & 🏆 Succès :** Le tableau principal de la bibliothèque utilise également `VirtualTable` pour rester fluide même au-delà de 10 000 titres.
  - **Mise en cache de la propriété locale :** La lecture de `packageinfo.vdf` est mise en cache 30 s afin que le streaming en direct de 66 000+ paquets ne bloque jamais l’interface.

## [0.2.3] – 2026-12-14

### Ajouté
- **ETA adaptative dans les 3 modes (`eta.py` + `eta_stats.json`) :**
  - **⏱ Temps de jeu :** Durée restante et date/heure de fin estimée avant et pendant l'exécution, en tenant compte du pool de 32 emplacements (ou `∞` en mode infini).
  - **🏆 Succès :** Calcule l'ETA à partir des succès restants, du délai configuré et du temps réel appris par jeu (`approx.` → `apprentissage` → `précis`).
  - **🎁 Free Packages :** Carte **ETA** dédiée avec estimation initiale, protection contre le pic des 90 premières secondes et apprentissage du rythme sur plusieurs jours enregistré dans `eta_stats.json` + ETA de scan en direct.

## [0.2.2] – 2026-12-13

### Ajouté
- **Pool partagé de 32 emplacements (`SteamSlotPool`) et démarrage/arrêt indépendants :** **⏱ Temps de jeu**, **🏆 Succès** et **🎁 Free Packages** se pilotent séparément, avec avertissement en direct à `32 / 32` indiquant que les jeux réels supplémentaires n'enregistreront plus de temps de jeu.
- **Heures max par session `0 = désactivé` et mode infini (`∞`) :** À `0`, seul l'objectif d'heures s'applique ; avec les deux à `0`, l'exécution continue indéfiniment jusqu'à l'arrêt manuel (avec avertissement clair).
- **Flux en direct de TOUS les Free Packages + cache disque (`free_cache.json`) :** Plus de limite à 250 ni de `x/50` : charge et trie en temps réel tous les paquets dans le tableau tout en les mettant en cache dans Documents.

### Modifié
- **Suppression de l'ancienne case « Débloquer les succès » dans Extras :** Temps de jeu et Succès sont désormais totalement indépendants.

## [0.2.1] – 2026-12-13

### Ajouté
- **Test automatique de fin de cooldown (`free_cooldown_probe_enabled`, toutes les 60 s par défaut) :**
  - Teste régulièrement le premier paquet refusé pendant la fenêtre glissante de 50/heure de Steam afin de reprendre dès qu'un créneau se libère, sans attendre inutilement 61 minutes.
- **Reprise depuis le début sans perte après cooldown :** Tous les jeux refusés à cause du cooldown sont conservés et relancés depuis le haut de la liste par ordre décroissant de succès.

### Modifié
- **🎁 Free Packages intégré dans Vue d'ensemble (`⏱` / `🏆` / `🎁`) :** Vue globale et filtres plus compacts ; la session web et les réglages du pipeline sont déplacés dans **Paramètres** (avec raccourci **⚙ Session & Pipeline**).

## [0.2.0] – 2026-12-13

### Ajouté
- **Vue en direct détaillée dans 🎁 Free Packages :** tableau coloré de 6 colonnes avec raison/détail par jeu, barre de progression et bandeau de cooldown.
- **Tri `🏆 Plus de succès d'abord` :** récupère le nombre exact de succès des jeux gratuits et les classe par ordre décroissant.
- **Bouton ✔ Tester la session :** vérifie `sessionid` et `steamLoginSecure` sur `store.steampowered.com/account/licenses/`.

### Corrigé
- **Session réelle avec `CookieJar` :** corrige la boucle de redirection 302 empêchant de résoudre `AddFreeLicense(subid)`.
- **Détection fiable du cooldown (50/h) :** reconnaît HTTP 429, codes 53/84, messages de limite et 3 refus consécutifs sans bloquer les jeux dans `claimed_free.json`.

## [0.1.9] – 2026-12-13

### Ajouté
- **Onglet 🎁 Free Packages & Pipeline auto (tourne en arrière-plan sans jamais se mettre en pause comme un onglet navigateur) :**
  - Recherche détaillée sur le magasin Steam avec préréglages (**TOUS**, **Tous sans démos**, **Sans démos + succès**, **Jeux + succès**), filtres par type, succès/cartes, mot-clé et aperçu en direct.
  - Import de listes/scripts **SteamDB** (`steamdb.info/freepackages/`) en ignorant instantanément les paquets déjà possédés via `packageinfo.vdf`.
  - Enchaîne **1. Ajout des Free Packages (limite 50/h + cooldown auto) → 2. Rechargement de la bibliothèque → 3. Succès → 4. Temps de jeu** avec boucle continue optionnelle ; cookies conservés uniquement en RAM par défaut.

## [0.1.8] – 2026-12-13

### Ajouté
- **Nettoyage automatique des résidus Steam (`cleanup_steam_leftovers`, activé par défaut) :** supprime après chaque jeu non installé le dossier vide `steamapps/shadercache/<appid>` (0 fichier) et la clé de registre orpheline `HKCU\Software\Valve\Steam\Apps\<appid>`, sans jamais toucher aux jeux réellement installés.
- **Boutons de maintenance dans les Paramètres :** **🧹 Nettoyer les résidus Steam maintenant** et **🔄 Redémarrer Steam** (redémarrage propre sans déconnexion pour réinitialiser l'affichage temporaire « installé »).
- Info-bulle claire dans l'interface et le journal expliquant que ces jeux occupent 0 octet et redeviennent « non installés » dès le redémarrage de Steam.

### Modifié
- Les workers ne définissent plus `SteamOverlayGameId` afin d'éviter le déclenchement inutile de l'overlay Steam.

## [0.1.7] – 2026-12-13

### Ajouté
- **Clé API et SteamID64 optionnels (prêt à l'emploi sans configuration) :**
  - Sans clé Steam Web API, l'application détecte automatiquement le compte actif dans `config/loginusers.vdf` (ou `userdata/`), charge la bibliothèque depuis le client Steam local et lit les succès en cache dans `appcache/stats/*.bin` en moins d'une seconde.
  - Avec une clé API, le **mode hybride** (Web API + cache local) reste actif pour les temps de jeu cloud multi-appareils et le décompte complet des succès.
- Indicateur de **Mode actif**, fenêtre **ℹ️ Avantages et inconvénients** dans les Paramètres et tableau comparatif dans `README.md`.

### Modifié
- Le premier lancement ne force plus l'onglet Paramètres en l'absence de clé API : la bibliothèque locale se charge immédiatement.

## [0.1.6] – 2026-12-13

### Ajouté
- Réglage distinct **Jeux simultanés (1–32)** pour le mode succès (`achievements_max_parallel`, par défaut : **1**), totalement indépendant de la limite du mode temps de jeu.
- L'aperçu en direct, la boîte de confirmation et la carte **En cours** reflètent désormais cette limite dédiée aux succès.

## [0.1.5] – 2026-12-13

### Corrigé
- Cliquer sur **Démarrer (Start)** dans la vue **🏆 Succès** lance désormais directement le mode succès (au lieu de revenir au temps de jeu) et le libellé du bouton s'adapte automatiquement.
- Ajout d'un aperçu en direct sous **Paramètres → Cadence des succès** pour distinguer clairement `Max. par jeu (0 = tous)` et `Délai (sec.)`.
- Le mode temps de jeu avec succès activés ignore désormais les jeux sans succès restants et les succès protégés côté serveur ne bloquent plus indéfiniment la complétion.

## [0.1.4] – 2026-12-13

### Ajouté
- **Vue d'ensemble complète des succès** aux côtés du temps de jeu, avec bascule directe (**⏱ Temps de jeu** | **🏆 Succès**) :
  - Affiche toute votre bibliothèque (en cours, succès restants, terminés à 100 %, sans succès, exclus et filtrés) avec `débloqués / total`, barre de progression par jeu et statut.
  - Barre de progression globale des succès chargée en arrière-plan via l'API par lots de Steam (`GetTopAchievementsForGames`), avec mise à jour en direct à chaque déblocage.
- **Afficher la liste** s'adapte désormais au mode actif (file d'attente de temps de jeu ou jeux avec succès restants).

### Modifié
- **🏆 Succès uniquement** ignore automatiquement les jeux déjà à 100 % (et ceux avec 0 succès) sans lancer de processus inutiles et bascule la vue sur **🏆 Succès**.

## [0.1.3] – 2026-12-13

### Ajouté
- Cadence réglable des succès (en mode **Succès uniquement** comme en mode temps de jeu) :
  - **Max. par jeu** (`--achievements-max`, `0 = tous`) : limite le nombre de succès débloqués par jeu lors d'une session ; un jeu avec des succès restants n'est pas marqué terminé dans `achievements_done.json`.
  - **Délai (sec.)** (`--achievements-delay`, `0 = immédiat`) : attend le nombre de secondes choisi entre chaque succès et appelle `StoreStats()` après chaque déblocage pour des horodatages distincts, tout en réagissant immédiatement à l'arrêt.
- **Dossier de données** partagé et sélectionnable dans les Paramètres (par défaut : `Documents\Steam Idle Automation`, commun à l'installateur, au `.exe` portable et aux sources), avec les options **Documents (partagé)**, **À côté du programme (portable)**, **AppData** et **Dossier personnalisé…** (boutons **Parcourir** et **Ouvrir**) ainsi que l'importation automatique au premier lancement.

### Modifié
- L'onglet Paramètres est désormais défilable afin que les boutons Enregistrer et Réinitialiser restent accessibles sur petit écran ou fort DPI.

## [0.1.2] – 2026-12-13

### Corrigé
- Les succès fonctionnent désormais aussi avec les `steam_api64.dll` du SDK 1.35–1.49 qui n'exportent ni `SteamAPI_SteamUserStats_v011` ni `SteamUserStats()` : le wrapper récupère `ISteamUserStats` via `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` avec la version d'ABI exacte déduite des exports de la DLL.
- `load_stats()` attend désormais que l'état réel des succès de l'utilisateur soit reçu de Steam (et pas seulement le nombre), réessaie `StoreStats()` une fois si nécessaire et ignore les très anciennes DLL sans API plate lors de la détection automatique.

## [0.1.1] – 2026-12-13

### Corrigé
- Le workflow de publication Windows exécute désormais le test rapide des exécutables via `python packaging/build.py --smoke-test` (`subprocess.run`) au lieu de PowerShell, garantissant le téléversement fiable du `.exe` portable et de l'installateur `Setup.exe` dans les releases GitHub.

## [0.1.0] – 2026-12-13

### Ajouté
- Lecteur local du cache du client Steam (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` et `userdata/<id>/config/localconfig.vdf`) : détecte les licences gratuites, les jeux jamais lancés ou peu joués et les applications/outils possédés que l'API Web Steam omet, avec leur vrai temps de jeu local et leurs infos de succès.
- Exécutables Windows prêts à l'emploi – plus besoin d'installer Python :
  - **Portable** (`SteamIdleAutomation-v0.1.0-portable.exe`) : un seul `.exe` autonome qui enregistre réglages, progression et journal juste à côté de lui.
  - **Installateur** (`SteamIdleAutomation-v0.1.0-setup.exe`) : installateur Inno Setup avec raccourci dans le menu Démarrer, icône Bureau optionnelle, désinstallateur et données utilisateur stockées dans `%APPDATA%\Steam Idle Automation`.
- Détection automatique de `steam_api64.dll` dans vos jeux Steam installés (en privilégiant une DLL 64 bits moderne avec prise en charge des succès ; une DLL placée manuellement à côté du programme reste prioritaire).
- Icône d'application (`assets/icon.ico`), script de compilation local (`packaging/build.py`) et builds Windows automatiques dans GitHub Actions.

### Modifié
- Les exécutables empaquetés lancent les processus d'arrière-plan via `--worker` au lieu de `python -m steam_idle.worker`.
- Le résumé de la bibliothèque dans le journal compte désormais toutes les applications et outils détectés localement, pas uniquement ceux installés.

## [0.0.9] – 2026-12-13

### Ajouté
- Plus de sources : licences gratuites (`include_free_sub`), titres non encore vérifiés par Valve, toutes les applis/outils/logiciels installés dans un dossier de bibliothèque Steam et vos propres AppID.
- Filtres dans la vue d'ensemble : Jeux, Gratuit, Applis & outils, AppID perso, plus une recherche par nom. Seuls les titres qui passent les filtres sont lancés.
- Bouton 🔄 Recharger ; la bibliothèque se charge automatiquement à l'ouverture de la fenêtre.

### Modifié
- La vue d'ensemble affiche toujours toute la bibliothèque : type, heures (jouées / cible), progression en pourcentage et statut (en cours, en attente, ouvert, terminé, exclu, filtré) pour chaque titre. Les titres en cours sont en tête.
- La barre de progression globale couvre désormais toute la bibliothèque (les titres exclus et filtrés ne comptent pas).

### Corrigé
- Un message d'erreur lors du chargement de la bibliothèque pouvait faire planter la fenêtre au lieu de s'afficher.

## [0.0.8] – 2026-12-13

### Ajouté
- Bouton « 🏆 Succès uniquement » : débloque tous les succès de chaque jeu qui en possède, sans accumuler de temps de jeu. Chaque jeu n'est ouvert que quelques secondes, jusqu'au nombre choisi en parallèle. La liste d'exclusion reste active ; les jeux sans succès sont ignorés.
- Fichier de progression séparé `achievements_done.json` ; la liste des jeux terminés affiche les succès débloqués par jeu et le journal le total de la session.
- Option du worker `--achievements-only`.

## [0.0.7] – 2026-12-13

### Modifié
- « Ignorer au-delà de » devient le **temps de jeu cible** : chaque jeu ne tourne que jusqu'à dépasser légèrement la cible (+6 minutes de marge), p. ex. 12,5 h jouées et cible 13 h → 0,6 h. « Heures par jeu » est désormais la limite pour une session.
- La file commence par les jeux les plus proches de la cible. La liste affiche la durée de chaque jeu, et l'estimation du temps restant utilise la durée propre à chaque jeu.
- Un jeu interrompu par la limite n'est pas marqué comme terminé et reprend à la session suivante.

## [0.0.6] – 2026-12-13

### Ajouté
- Vue d'ensemble en direct : tableau des jeux en cours avec statut, durée écoulée, temps restant et barre de progression ; cartes pour en cours, en attente, terminés et temps restant total ; barre de progression globale ; listes « À suivre » et « Terminés pendant cette session ».
- Design sombre moderne avec onglets (Vue d'ensemble, Paramètres, Journal).

### Modifié
- Les paramètres sont regroupés et expliqués ; le champ AppID de test est clairement réservé au bouton Test, et la vue d'ensemble indique que Démarrer charge automatiquement toute la bibliothèque.

## [0.0.5] – 2026-12-13

### Ajouté
- Interface graphique (`start.bat`) : champs pour la clé API (masquée), le SteamID64, les heures par jeu, les jeux simultanés, la limite de temps de jeu, la liste d'exclusion, les succès et la langue ; boutons Test, Afficher la liste, Démarrer, Arrêter et Réinitialiser la liste des jeux terminés ; journal en direct et ligne d'état.
- Chargement de la bibliothèque via `IPlayerService/GetOwnedGames`, y compris les jeux free-to-play lancés, avec des messages clairs en cas de clé erronée ou de profil privé.
- File d'attente jusqu'à 32 jeux simultanés, qui ignore les jeux terminés, exclus et très joués ; progression enregistrée dans `done.json`, paramètres dans `config.json`.
- Durée totale estimée dans la vue en liste.
- Arrêt propre de tous les jeux lors de l'arrêt et de la fermeture de la fenêtre.
- Fichiers journaux `steam_idle.log` (interface) et `test_worker.log` (script de test).

## [0.0.4] – 2026-12-13

### Ajouté
- Processus d'arrière-plan `steam_idle.worker` : s'enregistre auprès de Steam avec l'AppID d'un jeu via `steam_api64.dll` (ctypes), tourne pendant une durée définie et s'arrête proprement.
- Prise en charge de plusieurs versions du SDK (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init` ; ISteamUserStats v010–v013 et l'ancien accesseur ; `RequestCurrentStats` optionnel).
- Déblocage optionnel de tous les succès (`--achievements`, désactivé par défaut).
- Arrêt via un fichier d'arrêt, la surveillance du processus parent ou Ctrl+C.
- `test_worker.bat` : test par double-clic avec l'AppID 480 (Spacewar) pendant 2 minutes.
- Tests automatisés avec de fausses bibliothèques Steam et un workflow de tests.

## [0.0.3] – 2026-12-13

### Corrigé
- Le workflow de publication récupère désormais le code avec git directement, car `actions/checkout` ne prend pas en charge les dépôts SHA-256.

## [0.0.2] – 2026-12-13

### Ajouté
- Structure du projet : README, licence MIT, `.gitignore`, journal des modifications.
- Workflow automatique de publication et de paquet (GitHub Actions).
- Guide d'installation et feuille de route.
- Traductions du README et du journal des modifications en 16 langues (`docs/i18n/`).

## [0.0.1] – 2026-12-13

### Ajouté
- Premier commit : le dépôt avec son README.
