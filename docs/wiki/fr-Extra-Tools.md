# Outils supplémentaires

En plus de l'idle, le programme offre une petite boîte à outils, surtout dans **⚙ Réglages** ou l'onglet **🎁 Free Packages**.

## 🃏 Cartes à collectionner (0.7.1)
Fait tourner les jeux qui ont encore des cartes à obtenir et consulte votre page de badges toutes les 20 minutes (`cards_check_minutes`). 4 jeux simultanés par défaut (`cards_parallel`). Nécessite la connexion Free Packages.

1.6.1: **Obtenir les cartes dans l'ordre de votre choix :** sept ordres (moins de cartes restantes, moins joué, aléatoire …) et un échauffement facultatif qui lance d'abord beaucoup de jeux côte à côte jusqu'à ce que leurs cartes puissent tomber.

### Toutes les cartes restantes d'une traite, avec un message dès qu'une carte arrive (3.0.4)

- **L'un après l'autre :** le bouton « Cartes à échanger » à côté de la liste du temps de jeu parcourt tous les jeux qui ont encore des cartes. Les jeux de moins de 3 heures chauffent d'abord ensemble, puis chacun tourne seul jusqu'à sa dernière carte, est fermé, et le suivant démarre. Avec plusieurs jeux à la fois, Steam ne donne presque pas de cartes.
- **Vous voyez quand une carte est là :** chaque jeu indique combien de cartes il reste et quand la prochaine arrive à peu près. Une liste garde ce qui est arrivé, avec nom et heure, et votre téléphone reçoit un message : à chaque carte, à chaque jeu terminé, seulement à la fin, ou jamais. L'application mobile a une page pour cela, qui lance et arrête aussi.
- **Le temps de jeu et les succès attendent pendant ce temps**, puis reprennent d'eux-mêmes ; ils n'accumulent donc pas d'heures. Si vous ne le voulez pas, désactivez « Mettre Temps de jeu et Succès en pause pendant ce temps » ; les cartes arrivent alors plus lentement.
- **Vos propres chiffres restent :** si vous aviez déjà modifié le nombre de jeux ou l'échauffement, « Mes propres valeurs » est choisi. Tous les autres passent à « D'une traite (recommandé) » au lieu de quatre jeux à la fois.

### Veille des cartes (3.3.1)

- Un nouveau jeu apporte souvent des cartes, et personne ne les récupère tant qu'on n'appuie pas sur démarrer. La veille lit votre page de badges toutes les quelques heures et lance la collecte elle-même. Il faut la connexion web (sessionid et steamLoginSecure). Si vous l'arrêtez à la main, ces jeux restent tranquilles jusqu'à l'arrivée d'autres cartes.
- **Désactivée tant que vous ne la voulez pas :** choisissez la fréquence, si elle récupère ou prévient seulement, si toutes les cartes comptent ou seulement les nouvelles, combien il en faut et si le temps de jeu en cours passe d'abord.
- Les cartes demandent souvent plus de deux heures de jeu, ce qui met fin au droit au remboursement. Si la protection est active, la veille attend ; un démarrage à la main prend toujours tous les jeux.
- **Aussi sur Android et iPhone :** la page des cartes indique quand le PC a regardé, quand il regardera de nouveau et ce qu'il attend. Tous les réglages y sont aussi.

## 🛒 Inventaire et marché (1.6.1)
- **Inventaire et marché** (à côté des cartes à échanger) : tous vos objets Steam avec l'offre la moins chère, ce que vous recevez après les frais de Steam, leur valeur en gemmes et ce qui rapporte le plus, la vente ou les gemmes. Les badges montrent quelles cartes manquent et leur prix. Vos propres annonces sont comparées à l'offre la moins chère.
- **Cartes manquantes chez le bot d'échange :** la liste des badges montre quelles cartes manquantes le bot de SteamCardExchange a en stock. Ouvrez un jeu de cartes et chaque carte manquante affiche son stock et son prix en crédits. C'est seulement un affichage avec un lien, le programme n'envoie jamais d'offre d'échange. une seule requête couvre tous les jeux et reste valable 6 heures. Elle ne part que si vous le demandez, sans connexion ni données de compte. Filtre, limites et consultation automatique sont réglables (`market_trade_*`). (1.9.1)
- **Vente uniquement après votre accord :** elle est désactivée tant que vous ne l'autorisez pas. Vous voyez ensuite la liste exacte avec les prix et la confirmez, puis Steam redemande dans sa propre application mobile. Un exemplaire de chaque objet et toutes les cartes brillantes restent, les objets chers ne sont proposés qu'un par un, il y a une limite par jour, et une vente restée sans réponse n'est jamais répétée.
- **Réglable :** règle de prix, prix minimum, pauses, limites et plus (`market_*`, `cards_order`, `cards_warmup_*` dans `config.json`). Testé avec des données d'exemple, pas encore avec une vraie vente sur Steam.

### Plus pour les cartes et le marché (1.8.9)
- **Meilleur ordre d'achat :** l'inventaire montre ce que quelqu'un paierait tout de suite pour un objet. *Vendre aux offres d’achat* vend aussitôt à ce prix, mais seulement à partir d'une part de l'offre la moins chère que vous fixez (70 % par défaut).
- **Nouveaux prix pour vos annonces :** le programme calcule de nouveaux prix selon votre règle et montre l'ancien et le nouveau côte à côte. Seul ce que vous confirmez est modifié. Vous fixez de combien un prix peut baisser, et à partir de quel âge et de quel écart il est touché.
- **Boosters :** un nouvel onglet montre pour quels jeux vous pouvez créer des boosters, combien de gemmes ils coûtent et si cela vaut la peine. Vous les créez et les ouvrez sur place, après un aperçu et votre accord. Comme rien de cela n'est réversible, tout est désactivé tant que vous ne l'autorisez pas.
- **Testé uniquement avec des données d'exemple :** rien de cela n'a encore été essayé sur un vrai compte Steam. Commencez par un objet bon marché.
- **« Non connecté » alors que vous l'êtes :** Steam délivre une connexion distincte pour ses pages de communauté. Le programme la récupère maintenant lui-même par sa fenêtre de connexion ; avant, il envoyait celle du magasin, que Steam y refuse. L'obtention de cartes et le compte des objets de soldes dans l'assistant d'événements avaient la même cause. Si le programme n'a pas encore de fenêtre de connexion enregistrée, connectez-vous une nouvelle fois.

### L'inventaire a sa propre page (1.9.3)
- **Tout dans une seule liste :** la nouvelle page *Inventaire* de la fenêtre principale réunit tous vos inventaires Steam : cartes, fonds, émoticônes, packs de cartes et objets de vos jeux. Avec la valeur après les frais de Steam, en liste ou additionnée par jeu, et des filtres par jeu, type, état et prix.
- **Faire place nette :** *Vendre tout ce qui est affiché* propose tout ce que votre filtre laisse. Vous voyez d'abord chaque objet, le nombre de pièces et ce que vous touchez après les frais ; sans votre accord, rien n'est vendu. Selon le compte, Steam demande ensuite de confirmer chaque offre dans son application mobile. Le programme vous le dit, mais ne peut pas le faire à votre place.
- **Vos favoris restent :** *Protéger / libérer* empêche qu'un objet soit vendu, changé en gemmes ou ouvert. *Ne jamais vendre les objets de ce jeu* exclut un jeu entier. Au-dessus d'un prix que vous fixez (2 par défaut), les objets ne sont proposés qu'un par un.
- **Ses propres règles :** prix minimal, exemplaires à garder, types, limites par jour, pauses, colonnes et double-clic se règlent directement sur la page. La fenêtre du marché garde ses propres règles, plus prudentes. La liste peut être enregistrée en fichier CSV.
- **Testé uniquement avec des données d'exemple :** rien de cela n'a encore été essayé sur un vrai compte Steam. Commencez par un objet bon marché.

### L’historique des prix de tout le marché (2.4.4)
- **« Historique des prix de tout le marché » (désactivé par défaut) :** charge ce que chacun des quelque 460 000 objets a coûté depuis qu’il existe : les tiens d’abord, lentement et sans ta connexion. Cela demande environ six à sept semaines de fonctionnement et un demi-gigaoctet ; le programme calcule les deux avant de démarrer. Il reprend après chaque redémarrage, peut être suspendu et attend pendant que ton inventaire ou la liste du marché se charge. Étendue, ordre, durée, rythme et taille se règlent.
- **« Fréquence des mises à jour » :** tes objets (chaque jour) et tout le marché (tous les 7 jours, 30 auparavant) ont chacun leur intervalle, de chaque jour à chaque année ou seulement à la main. Avant de charger tout le marché chaque jour, le programme avertit avec des chiffres : environ 14 Go par mois.
- **Chargé une fois, prolongé sans frais :** ensuite, chaque mise à jour de la liste du marché ajoute le nouveau prix. La vue du marché a une colonne sur 30 jours, et un graphique s’ouvre sans redemander à Steam.

### Échanger des cartes en double avec des amis (2.6.5)
- **« Échange de cartes » dans l’inventaire :** l’application compare tes cartes en double avec les inventaires publics de tes amis et liste des échanges un contre un, toujours même jeu et même type. Tu peux ajouter d’autres personnes avec leur lien d’échange.
- **Elle ne fait que regarder :** l’application n’envoie, n’accepte et ne confirme jamais d’offre. Elle montre la liste exacte et ouvre la page d’échange de Steam dans ton navigateur ; tu composes l’offre, l’envoies et la confirmes toi-même. Un message pour le chat est prêt à copier.
- **« Échanger des cartes » dans les réglages :** ce que chacun peut recevoir, les exemplaires à garder, cartes brillantes, badges terminés, limite de prix, jeux ignorés et pause entre deux inventaires. Dans une fenêtre étroite, l’inventaire montre désormais une liste au lieu d’onglets coupés.

### Une liste de suivi avec alerte de prix pour le marché Steam (2.6.1)
- **« Liste de suivi » dans l’inventaire :** ajoute des objets d’un clic droit, depuis ton inventaire ou tout le marché, ou par le lien d’une page du marché. Pour chacun, tu choisis un prix souhaité minimal et maximal, une variation en pour cent, la période et un intervalle propre.
- **Elle ne fait que prévenir :** l’alerte n’achète et ne vend jamais rien et interroge Steam sans ta connexion. Elle se déclenche une fois, est prête à nouveau quand le prix est revenu, et arrive sur le PC et le téléphone. Pendant les heures calmes, elle attend leur fin.
- **« Alerte de prix » dans les réglages :** fréquence, prix pris en compte, nombre de vérifications de suite, rappels, heures calmes et pause entre deux questions. Si c’est trop pour Steam, elle ralentit d’elle-même.

### L’inventaire se souvient de tout (2.3.8)
- **Contenu et prix restent :** la page Inventaire s’ouvre aussitôt avec le dernier état connu, même hors ligne ou sans connexion au compte. Les anciens prix deviennent gris au lieu de disparaître. Rien n’est jamais vendu d’après un ancien prix ; Steam est d’abord interrogé à nouveau.
- **« Historique des prix » :** un clic droit sur un objet montre son graphique avec les quantités vendues ; s’y ajoutent une colonne de tendance sur 30 jours et l’export en CSV. « Valeur dans le temps » montre ce que ton inventaire valait jour après jour.
- **« Tout le marché » (désactivé par défaut) :** met environ 460 000 objets avec prix et offres dans le cache et permet d’y chercher. Les questions sont lentes et sans ta connexion, la position est retenue et la pause est possible. Toutes les limites se règlent.

### Un journal de bord pour l’inventaire (2.4.0)
- **Chaque objet a un historique (désactivé par défaut) :** une fois activé, chaque lecture de l’inventaire note avec date et heure ce qui est nouveau, parti, en plus, en moins, plus cher ou moins cher. Si Steam ne donne pas l’inventaire d’un jeu, celui-ci ne compte pas comme parti. La période d’avant ne peut pas être rattrapée.
- **« Historique » :** une nouvelle vue liste tous les changements ; « Ce qu'il y avait un jour donné » montre ce que vous aviez n’importe quel jour et ce que cela valait alors. Un clic droit sur un objet puis « Quantité et prix dans le temps » montre son graphique, sa liste et l’export en CSV.
- **Vous choisissez la durée :** 3, 7, 14 ou 30 jours, 3 ou 6 mois, 1 an, tout, ou un nombre de jours au choix ; pour tous les objets ou pour un seul. Une durée plus courte demande avant de supprimer les entrées plus anciennes. L’inventaire peut être lu tout seul toutes les 24 heures, pour qu’aucun jour ne manque.
- **Les graphiques** des prix et de la valeur proposent aussi 3, 7 et 14 jours et 6 mois.

### Vendre tout l'inventaire à votre rythme (3.2.5)

- **Vous réglez le rythme :** avant une vente, l'aperçu demande à quelle fréquence un objet est mis en vente : toutes les 5, 10, 15, 30 ou 60 secondes, ou n'importe quel nombre de 2 secondes à 1 heure (10 par défaut). Il indique aussitôt la durée totale et l'heure de fin.
- **Pour que Steam Guard suive :** si vous le souhaitez, une pause plus longue après un certain nombre d'objets, une attente tant que trop d'offres ne sont pas confirmées, et l'ordre au choix (comme dans la liste, les plus chers ou les moins chers d'abord, jeu par jeu). C'est toujours vous qui confirmez, dans l'application Steam.
- **Pause à tout moment :** une barre montre ce qui est mis en vente, quand vient l'objet suivant et le temps restant. Vous pouvez faire une pause, reprendre, arrêter ou changer le rythme en cours de route. Ce qui est déjà en vente le reste.
- **Android et iPhone :** pendant que le PC vend, la page d'accueil montre la même chose avec pause, arrêt et rythme. Le téléphone ne lance jamais une vente et n'en confirme aucune.

## 🧩 Acheter les cartes manquantes (3.2.7)
Calcule combien d'exemplaires de chaque carte il vous manque jusqu'au niveau de badge choisi et ouvre la page de Steam avec les bonnes quantités. C'est vous qui appuyez sur le bouton là-bas ; le programme n'achète jamais rien.

- **Le bon nombre de chaque carte :** un badge de niveau 5 demande cinq exemplaires de chaque carte. Avec 5 cartes sur 10, il en faut cinq de chaque carte manquante et quatre de chaque carte que vous avez déjà. Les doubles et les niveaux déjà atteints sont déduits.
- **Un set ou plusieurs à la fois :** choisissez les sets à la main ou prenez la suggestion, par exemple seulement les sets commencés, les jeux avec un certain nombre d'heures, un nombre limité de sets ou un budget. Les sets avec une carte très chère peuvent être écartés.
- Chez Steam, vérifiez les prix puis appuyez sur le bouton. Steam place des ordres d'achat et il faut assez d'argent dans votre porte-monnaie Steam. Les cartes achetées ne peuvent être ni vendues ni échangées pendant une semaine. Les ordres d'achat encore ouverts ne sont pas comptés ici.
- **Où le trouver :** le bouton « Acheter les cartes manquantes » dans l'inventaire, parmi les outils gratuits et dans la fenêtre *Inventaire, badges et marché*. « Dans le panier chez Steam » ouvre la page de Steam déjà remplie ; si tout ne tient pas sur une page, les pages se suivent.
- **Aussi sur Android et iPhone :** « Acheter les cartes manquantes » dans les statistiques et sur la page des cartes. Le PC calcule, le téléphone ouvre la page de Steam dans son navigateur, où vous devez être connecté.
- **Toutes, pas seulement les dix premières :** le PC lit désormais peu à peu les prix de toutes les séries qui conviennent, que le téléphone soit ouvert ou non. Il interroge Steam assez lentement, donc une longue liste prend quelques heures. Après un redémarrage, il reprend là où il s’était arrêté. (3.9.8)
- **Un ancien prix reste visible, avec sa date :** avant, il disparaissait au bout de six heures et redevenait « prix inconnu ». Le panier n’est toujours jamais rempli avec d’anciens prix : le PC redemande d’abord à Steam. (3.9.8)
- **Vous voyez où il en est :** le PC et le téléphone affichent par exemple « 120 sur 507 » et disent pourquoi un prix manque encore. (3.9.8)
- **Terminer d’abord ce qui est commencé :** la liste ne montre plus que ce qui manque au prochain badge de chaque série. De 22 cartes par série, il n’en reste qu’une poignée. Le calcul jusqu’au niveau de badge choisi reste à portée d’un geste. (4.0.1)
- **Trier à votre façon :** le moins de cartes manquantes, le moins cher, le plus joué ou par nom, maintenant aussi sur le téléphone. (4.0.1)
- **Ce que cela apporte :** la page indique combien de badges, et environ combien d’argent, demande le prochain niveau Steam, et combien d’XP donnent toutes les séries ouvertes ensemble. Les séries complètes et les cartes encore gratuites sont comptées à part. (4.0.1)

## 🏅 Votre niveau Steam et le chemin le moins cher pour monter (3.3.5)

- **Où vous en êtes :** la fenêtre « Niveau Steam » de l'onglet Free Packages montre votre niveau, vos XP et combien il en manque. Elle dit aussi d'où viennent vos XP et ce qu'apporte un niveau plus élevé : plus de place dans la liste d'amis, une nouvelle vitrine tous les dix niveaux et des paquets de cartes plus souvent.
- **Le chemin le moins cher :** choisissez le niveau suivant, la prochaine dizaine ou un niveau à vous. Le programme choisit les badges dont les cartes manquantes coûtent le moins, commence par ceux que vous pouvez fabriquer gratuitement avec vos cartes, et additionne le prix.
- **Vos règles :** une limite de prix par niveau de badge et une pour l'ensemble, le niveau maximal d'un badge, avec ou sans cartes brillantes. Les jeux qui vous donnent encore des cartes sont laissés de côté, sauf si vous les voulez.
- **Rien ne s'achète tout seul :** la page de Steam s'ouvre avec les cartes manquantes, et c'est vous qui appuyez sur le bouton. Avant l'achat suivant, cette série est relue, pour ne rien acheter deux fois.
- **Aussi sur Android et iPhone :** la page « Niveau Steam » dans la bibliothèque montre le niveau, l'objectif et la liste. Les téléphones autorisés à piloter le PC peuvent lui faire réinterroger Steam et chercher des séries moins chères. Sur le PC, vous choisissez quels téléphones la voient.
- Il faut votre clé Steam Web API et un profil public, et pour le chemin par les cartes votre connexion au site de Steam. Si vous le souhaitez, le programme vérifie régulièrement et annonce chaque nouveau niveau ; c'est désactivé au départ.
- **Plus de liste vide sans un mot (3.7.5):** si le chemin vers le niveau suivant n’offre rien, l’application de bureau et l’application mobile disent maintenant pourquoi et ce qui aide, par exemple parce que vos badges sont terminés ou que des jeux donnent encore des cartes gratuites. Si Steam refait encore la page, elles le disent aussi.

## 🩺 Le contrôle Steam remarque quand Steam change quelque chose (3.3.7)

- **Ce qu'il fait :** Steam refait parfois ses pages sans rien dire, et une liste de ce programme reste alors vide. La fenêtre « Contrôle de Steam » de l'onglet Free Packages pose à Steam les 26 questions que le programme pose aussi d'habitude, et montre pour chacune si la réponse est celle attendue et ce qui en a besoin.
- **Il dit d'où vient vraiment le problème :** Steam a-t-il changé quelque chose, votre connexion a-t-elle expiré, votre clé Web API est-elle refusée, votre profil est-il privé, ou Steam est-il en panne un moment ? Chaque ligne a une explication simple et ce que vous pouvez faire.
- **Un rapport à copier :** un bouton copie le résultat en texte, pour qu'une réparation commence au bon endroit. Il ne contient ni clé, ni nom de compte, ni rien de vos réponses.
- **Tout seul, si vous le souhaitez :** le programme vérifie régulièrement et prévient quand Steam répond autrement, puis quand tout remarche. Il ne parle que si une deuxième vérification trouve la même chose ; un petit raté reste silencieux. C'est désactivé au départ.
- **Aussi sur Android et iPhone :** la page « Contrôle de Steam » dans la bibliothèque montre chaque ligne, avec d'abord ce qui mérite un coup d'œil. Les téléphones autorisés à piloter le PC peuvent lancer un contrôle. Sur le PC, vous choisissez quels téléphones la voient.
- Il ne fait que lire : rien n'est acheté, vendu ou modifié. Les questions qui demandent votre clé ou votre connexion sont laissées de côté quand elles manquent, et chacune peut être décochée.

## 💖 Liste de souhaits et alerte promo (0.7.5)
*Liste de souhaits …* dans l'onglet Free Packages : votre liste avec prix du jour, remises et fin des promotions. L'**alerte promo** vérifie toutes les N heures (`wishlist_check_hours`) et écrit une ligne de journal quand un jeu atteint votre remise minimale (`wishlist_min_discount`, 50 % par défaut) ou votre prix limite (`wishlist_max_price`). Chaque prix n'est signalé qu'une fois.

### Prix souhaités pour votre liste de souhaits (3.3.3)

- **Fixez votre prix :** chaque jeu de votre liste de souhaits peut avoir son propre prix, une remise minimale ou « seulement à son prix le plus bas ». Dès que c'est atteint, vous êtes prévenu. Les autres jeux suivent vos règles générales, et vous pouvez rendre certains jeux muets.
- **Est-ce vraiment une affaire ?** La liste montre le prix le plus bas à côté du prix du jour. Avec votre propre clé IsThereAnyDeal gratuite, c'est le prix le plus bas jamais vu sur Steam ; sans elle, le programme utilise les prix qu'il a vus lui-même.
- **Prévenu une fois, et à temps :** un message sur le PC, sur le téléphone et, si vous voulez, sur Discord et autres, une seule fois par offre. Si vous le souhaitez, un rappel arrive quelques heures avant la fin. Jusqu'ici, il n'y avait qu'une ligne dans le journal. Le programme n'achète jamais rien.
- **Aussi sur Android et iPhone :** la page « Liste de souhaits et alerte bonnes affaires » dans la bibliothèque montre les prix, les prix les plus bas et la fin des offres, avec recherche et filtres. Les téléphones autorisés à piloter le PC peuvent y fixer des prix souhaités. Vous choisissez sur le PC quels téléphones voient la liste, et le téléphone ne garde rien.

## 📅 Calendrier des sorties (2.8.1)
Montre quand sortent les jeux de votre liste de souhaits Steam et vous prévient avant. Pour certains jeux, Steam donne le jour exact, pour d'autres seulement le mois, le trimestre ou l'année ; ceux-là figurent sous le mois, car le calendrier n'invente jamais de jour. Aucune connexion n'est nécessaire, mais la liste doit être publique ou une clé Web API saisie.

- **Votre liste de souhaits en calendrier :** *Paquets gratuits → Calendrier des sorties* montre chaque jeu avec son image le jour de sa sortie, mois par mois ou en liste avec compte à rebours. Un clic ouvre la page du magasin.
- **Prévient à temps :** vous recevez un message la veille, quand un jeu est sorti, quand une date est annoncée et quand elle est reportée. Sur le PC, sur le téléphone et, si vous voulez, sur Discord et autres. Certains jeux peuvent être mis en sourdine.
- **N'invente jamais un jour :** si Steam ne donne qu'un mois, un trimestre ou une année, le jeu figure sous le mois et non à une date imaginaire.
- **À emporter :** tous les jours exacts s'enregistrent dans un fichier de calendrier pour Google Agenda, Outlook ou le téléphone. Aucune connexion n'est nécessaire, mais la liste doit être publique ou une clé Web API saisie.

## 📰 Actualités de vos jeux (3.2.4)
Notes de patch et actualités des éditeurs de vos jeux, telles que Steam les publie. Ni connexion ni clé ne sont nécessaires. Steam est interrogé jeu par jeu : souvent pour ceux auxquels vous jouez, rarement pour les autres.

- **Une seule liste pour tous vos jeux :** le bouton « Actualités de vos jeux » de la page *Statistiques* affiche les notes de patch et les annonces des jeux que vous possédez, les plus récentes d'abord. Seulement les notes de patch, seulement les non lus, seulement les jeux avec une étoile, ou une recherche. Le texte se lit directement dans l'app, dans votre langue quand les développeurs l'ont traduit. Un clic droit sur un jeu en cours ouvre ses propres actualités.
- **Vous prévient si vous le souhaitez :** donnez une étoile à vos jeux préférés et vous recevez un message dès qu'il y a du nouveau, sur le PC, sur le téléphone et, si vous voulez, sur Discord et autres. Plusieurs articles sont réunis en un seul message.
- **Ménage Steam :** sans connexion et sans clé. L'app interroge jeu par jeu, au plus 240 fois par heure : souvent pour ce à quoi vous jouez, rarement pour le reste. Avec une grande bibliothèque, il faut un à deux jours pour que chaque jeu soit passé une fois. La fréquence et les jeux concernés se règlent.
- **Android et iPhone :** la même liste s'ouvre depuis la page *Bibliothèque* de l'app, et chaque page de jeu mène à ses propres actualités. Ce que vous lisez sur un appareil est lu sur tous.

## 🔑 Activer des clés (0.7.4)
Collez de nombreuses clés Steam d'un coup ; le programme les active une par une en respectant la limite de Steam. La liste des résultats (`keys_redeemed.json`) ne stocke les clés que **masquées**.

## 💾 Sauvegardes de jeu (0.7.8)
Liste chaque jeu avec sauvegardes Steam Cloud sur ce PC. Sauvegardez certains ou tous les jeux en ZIP, gardez les N plus récentes par jeu (`savegame_keep`), restaurez n'importe quelle sauvegarde. Avant chaque restauration, les fichiers actuels sont d'abord sauvegardés. Vers un autre PC : copiez le dossier de sauvegarde, choisissez-le là-bas, restaurez.

**Sauvegardes hors de Steam Cloud (1.3.9) :** avec la base Ludusavi (manifeste ouvert, téléchargé à la demande, en cache, mis à jour chaque semaine par ETag), la fenêtre trouve aussi les sauvegardes dans AppData, Documents, le dossier du jeu et le registre. Chaque emplacement est stocké de façon portable (`<winAppData>/…`). Options : jeux, emplacements, autres systèmes, Proton, registre, freins de sécurité – vue de base plus « Avancé ». Licence : Ludusavi Manifest MIT, données PCGamingWiki CC BY-NC-SA 3.0.

**Éditeur de sauvegardes (1.4.1) :** *✏ Modifier la sauvegarde…* ouvre les fichiers de sauvegarde du jeu choisi et modifie des valeurs isolées : JSON, INI/CFG, XML, plist, SQLite, PlayerPrefs Unity du registre et sauvegardes gzip/zlib dans leur format, le reste en hexadécimal (recherche de nombres et de texte, modification d'octets). Seules les valeurs modifiées sont écrites, le reste reste identique octet par octet. Avant chaque enregistrement le fichier est copié dans `savegames/editor/<AppID>/` (*Annuler* le restaure) ; si le jeu a modifié le fichier entre-temps, rien n'est écrit. Fermez le jeu avant. 22 options (`save_editor_*`).

**Nouvel onglet principal *💾 Sauvegardes* (1.4.7):** chaque jeu de votre bibliothèque dans une liste, avec à côté les sauvegardes trouvées sur ce PC (dossiers Steam Cloud et emplacements Ludusavi) : source, fichiers, taille, dernière modification et copies déjà faites. Cherchez par nom ou AppID, affichez tous les jeux, seulement ceux avec ou sans sauvegarde, et triez par nom, dernière modification, taille ou AppID – quoi qu'il tourne en ce moment. *✏ Modifier la sauvegarde…*, *💾 Sauvegarder maintenant*, *📂 Ouvrir le dossier* et *Afficher les emplacements* agissent sur le jeu choisi ; *📄 Ouvrir un fichier…* ouvre une sauvegarde que la recherche n'a pas trouvée. Avant, l'éditeur était caché à quatre clics sous *Paramètres → Extras → Sauvegardes*. *✏ Modifier la sauvegarde…* ouvre directement l'éditeur pour ce jeu, *🗂 Sauvegardes …* ouvre la fenêtre de sauvegarde avec le jeu déjà sélectionné. chercher automatiquement à l'ouverture de l'onglet, lister aussi les sauvegardes de jeux hors bibliothèque, afficher les copies, et l'action du double-clic (modifier, emplacements, dossier, sauvegarder). Enregistré dans `config.json` (`savetab_*`).

**Sauvegardes en clair, menu de triche et mods (1.5.7):**
- **De l'argent, pas du charabia :** argent, expérience, cookies ou orbes s'affichent comme des valeurs simples, avec des boutons rapides (+1 000 000, ×10, Max) et des triches prêtes comme « tout réparer » ou « toutes les compétences ». Premiers jeux : Euro Truck Simulator 2, American Truck Simulator, Cookie Clicker, Geometry Dash, Buckshot Roulette, Farming Simulator 17.
- **🎮 Triches & texte clair :** ce nouveau bouton de l'onglet Sauvegardes montre aussi les codes, commandes de console et options de lancement propres aux jeux (GTA IV, Skyrim, Fallout 4, Half-Life 2 …, 20 jeux en tout) et met en place une sauvegarde terminée (Tomb Raider 2013, Just Cause 2).
- **Mods depuis leur propre dépôt GitHub :** installés, mis à jour et supprimés en un clic, d'abord le Buckshot Mod Menu. Un programme d'installation n'est lancé que si sa somme de contrôle correspond à celle de GitHub.
- **Hors ligne uniquement :** les jeux en ligne ou avec anti-triche restent verrouillés. Chaque sauvegarde est copiée avant une modification et relue ensuite. Les valeurs des camions ont été vérifiées avec de vraies sauvegardes, mais pas encore dans le jeu lancé. Options : `cheats_*` dans `config.json`, y compris vos propres descriptions de jeux.

**Sauvegardes des jeux hors Steam, registre plus sûr (2.5.5):**
- **Jeux hors Steam :** L'onglet *Sauvegardes* trouve maintenant aussi celles des jeux que vous avez ajoutés vous-même à Steam et des jeux situés dans les dossiers que vous indiquez. Il les cherche dans la base Ludusavi (environ 2 700 jeux absents de Steam, plus ceux qui existent aussi ailleurs).
- **Mes propres jeux :** Pour tout ce qu'aucune liste ne connaît, saisissez un nom et choisissez les dossiers ou fichiers. La copie et la restauration fonctionnent comme pour tout autre jeu. Les disques entiers et les dossiers comme Documents sont refusés.
- **Restauration sûre du registre :** Avant une restauration, les clés de registre actuelles sont désormais copiées aussi, et la question affiche les clés. Seules les clés que la base attribue à ce jeu sont écrites ; tout le reste d'une copie est ignoré. Si une partie de la copie est abîmée, rien n'est modifié.
- **Plus de valeurs coupées :** Les jeux Unity stockent certains nombres sous une forme inhabituelle que les copies coupaient en deux. Ils sont maintenant conservés octet par octet. Nouvelles options : clés communes à tous les utilisateurs, garder les valeurs plus récentes ou restaurer à l'identique, limite de taille. Les sauvegardes dans le registre des jeux lancés avec Proton sous Linux ne sont pas encore prises en charge.

### Les sauvegardes de jeu se copient toutes seules (3.3.4)

- **Jouer, arrêter, c'est à l'abri :** quand vous arrêtez un jeu, le programme copie ses sauvegardes. Il les compare d'abord avec la dernière copie, pour ne rien copier deux fois si rien n'a changé.
- **Il fait le ménage :** cinq copies automatiques par jeu sont gardées, ou autant que vous voulez. Vous pouvez aussi fixer un âge maximal et une limite d'espace. La plus récente reste toujours, et les copies faites à la main ne sont jamais supprimées par ce nettoyage.
- **Vos règles :** tous les jeux, seulement certains, ou tous sauf certains. Si vous le souhaitez, une copie se fait aussi au lancement d'un jeu ou toutes les quelques minutes pendant la partie. Le bouton « Sauvegarder ce qui a changé » le fait tout de suite pour tous les jeux. Vous êtes prévenu seulement en cas de problème, après chaque copie, ou jamais.
- **Aussi sur Android et iPhone :** la page « Sauvegardes » dans la bibliothèque montre quels jeux ont des copies, de quand elles datent et leur taille. Les téléphones autorisés à piloter le PC peuvent y lancer une copie. Aucun fichier ne va sur le téléphone, et la restauration se fait seulement sur le PC.
- Cela marche tant que le programme tourne, pour les jeux lancés via Steam. Sur Mac, Steam ne dit pas quel jeu est en cours : seul le bouton y fonctionne. Tout est désactivé au départ ; vous l'activez dans les réglages.

## 💽 Espace disque et installations (0.7.6)
Chaque dossier de bibliothèque Steam avec espace libre, chaque jeu installé par taille et date de dernier jeu, *Ouvrir le dossier*, *Désinstaller dans Steam*. Les **restes** (cache de shaders, fichiers workshop, téléchargements abandonnés de jeux disparus) vont uniquement à la **corbeille** – jamais supprimés définitivement, jamais un dossier de jeu.

### Quels jeux peuvent partir quand un disque est plein (3.4.0)

- **Laisser tourner n'est pas jouer :** Steam note « dernière partie : aujourd'hui » pour chaque jeu laissé en marche. Le programme retire d'abord ses propres heures, et tu vois ce que tu n'as vraiment pas touché depuis des années.
- **Seulement ce qu'il faut :** tu dis combien de Go doivent être libres. Le programme marque juste assez de jeux, d'abord les gros que tu n'as pas joués depuis longtemps, et compte avant cela ce que Steam a oublié d'effacer.
- **C'est Steam qui désinstalle :** tu choisis, Steam redemande pour chaque jeu. La liste montre quels jeux ont une copie de leurs sauvegardes, et un bouton crée d'abord celles qui manquent. Un jeu n'a pas besoin d'être installé pour que le programme le fasse tourner.
- **Tes règles :** alerte sous un nombre de Go ou une part du disque ; d'abord les plus gros, les plus anciens ou les moins joués ; les jeux récents, nouveaux ou beaucoup joués restent ; tu peux exclure des jeux et des disques pour de bon.
- **Aussi sur Android et iPhone :** la page « Faire de la place » de la bibliothèque montre chaque disque et la même liste. Les téléphones autorisés à commander le PC peuvent protéger un jeu. Rien ne peut être désinstallé depuis le téléphone.
- La liste se trouve dans la fenêtre « Installation et espace disque », onglet « Faire de la place ». Le message sur un disque presque plein reste désactivé jusqu'à ce que tu l'actives sous « Libérer de la place sur les disques pleins » dans les réglages. Seules les heures notées par ce programme peuvent être retirées.

## 🗂 Ranger les collections (0.8.0, facultatif)
Crée des collections Steam supplémentaires selon les règles cochées : genre, tranches de temps de jeu, installés, licences gratuites, succès à 100 %. **Rien ne se passe par défaut.** Vos propres collections ne sont jamais touchées – le programme n'écrit que des collections avec son préfixe (`SIA · `). Steam doit être fermé ; une sauvegarde est faite avant, *Restaurer la sauvegarde* annule.

### Des collections qui se remplissent selon des règles (1.5.3)
- **« Toutes les démos », « tous les jeux à 100 % de succès », « tout ce qui est noté 90 % ou plus » :** dans *🏷 Ranger les collections*, chaque règle remplit une collection Steam – ou une par genre, tag principal, évaluation, type, année de sortie ou développeur.
- **Modèles et éditeur de règles :** 16 règles prêtes sous *Depuis un modèle*, ou les tiennes à partir de 28 conditions (type, genre, tags, évaluation, succès, temps de jeu, prix, Steam Deck, propres collections …), reliées par « toutes » ou « au moins une ». Taille minimale, « seulement les 20 meilleurs » et exceptions se trouvent sous *Avancé* ; le nombre de jeux concernés s'affiche en direct.
- **Rien sans aperçu ni sauvegarde :** l'aperçu nomme chaque jeu qui entre (＋) ou sort (−), seules les collections modifiées sont écrites et la sauvegarde est d'abord comparée à l'original. Tant que des données du Store manquent, l'écriture est verrouillée. Tes propres collections ne sont jamais touchées.
- **Dans les règles de collections (1.9.0):** la durée pour finir, la part déjà jouée, les jours depuis la dernière partie et ProtonDB sont de nouvelles conditions : « vérifié sur Steam Deck et moins de 10 heures » tient en une règle. Parmi les nouveaux modèles : *Maîtrisés* (100 % des succès et plus de temps joué qu'il n'en faut pour finir) et *Abandonnés* (commencé, pas fini et laissé de côté depuis des mois). ProtonDB est interrogé un jeu à la fois, et seulement pour les jeux qui remplissent toutes les autres conditions. Les réponses sont conservées. Tant qu'une note manque, l'écriture des collections reste bloquée pour qu'aucun jeu n'en sorte par erreur. Les durées viennent d'IGDB avec ta propre clé gratuite ou de tes propres saisies.

## 🧹 Restes de Steam
Supprime les dossiers `shadercache` vides et les clés de registre orphelines de jeux désinstallés (activé par défaut, `cleanup_steam_leftovers`). Boutons *Nettoyer les restes Steam* et *Redémarrer Steam*.

## 👥 Comptes Steam (1.5.9)
- **Un clic au lieu d'une connexion :** *Paramètres → Comptes Steam* affiche les comptes que Steam a déjà mémorisés sur ce PC. Le programme arrête ce qui tourne, ferme Steam, règle l'autre compte et relance Steam. Les mots de passe ne sont jamais lus, demandés ni enregistrés.
- **Chaque compte garde ses données :** jeux terminés, historique des Free Packages, réglages de temps de jeu et de succès, exclusions, clé Web API et connexion au magasin appartiennent à un compte et reviennent avec lui. Vous choisissez ce qui reste séparé. Si un programme change de compte, l'autre suit.
- **Rien ne se perd :** les deux réglages de Steam sont sauvegardés avant chaque changement et remis en place en cas d'erreur, un changement interrompu par un plantage est terminé au démarrage suivant, puis le programme vérifie qui est vraiment connecté.
- **Après le changement**, rien ne démarre par défaut ; au choix, ce qui tournait avant ou ce qui tournait en dernier sur ce compte. Sous *Avancé* : temps d'attente, nombre de sauvegardes, mode hors ligne, Steam réduit au démarrage, noms de connexion (`account_*` dans `config.json`).
- Ajouter un compte : dans Steam, choisissez « Changer de compte » (pas « Se déconnecter »), connectez-vous une fois et cochez « Se souvenir de moi ».

## 🎪 Événements Steam (1.6.2)
- **Ce qui est en cours et ce qui reste :** *Paramètres → Événements Steam* montre les soldes Steam du moment, combien de leurs objets gratuits tu as déjà, ce qui a été fait aujourd'hui et les dates des prochaines soldes, des festivals et du Next Fest.
- **D'abord un simple rappel :** par défaut, le programme te prévient seulement, sur ce PC et sur le téléphone, et chaque message n'arrive qu'une fois. Si tu l'autorises, il parcourt chaque jour ta liste de découvertes, mais seulement tant que les soldes donnent quelque chose pour cela et avec une pause après chaque jeu. Il prend aussi l'autocollant gratuit du jour s'il y en a un.
- **Jamais d'argent, de points ni de votes :** rien n'est acheté, aucun point n'est dépensé, et ton vote aux Steam Awards reste le tien. Les jeux de la liste comptent ensuite comme vus. Si Steam change quelque chose, le programme le dit et s'arrête au lieu de deviner.
- **Beaucoup d'options** sous *Avancé* : quelle liste, combien par jour, pause, heure, quels messages, combien de jours avant (`event_*` dans `config.json`). Les deux programmes partagent la progression, rien n'est fait deux fois. Vérifié avec un Steam simulé ; les étapes avec connexion n'ont pas encore tourné sur un vrai compte.
- Le téléphone a besoin de l'application 1.6.2 et affiche le message dans la langue du programme PC. L'assistant fonctionne dans les fenêtres des deux programmes, pas en mode serveur.

## 📸 Captures d'écran et fichiers du Workshop dans une seule fenêtre (1.6.3)
- **Toutes les captures de ce PC :** triées par jeu, avec aperçu, recherche, filtres et taille. Les noms des jeux viennent de ton PC, cela fonctionne donc aussi hors ligne.
- **Supprimer sans risque :** Steam doit être fermé, le programme demande d'abord, et chaque image va dans une sauvegarde ZIP. Un clic ramène tout, y compris l'entrée dans la liste de Steam.
- **Exporter et ajouter :** enregistre les images en ZIP ou dans un dossier avec des noms lisibles, ou place tes propres images PNG et JPG dans la liste de captures de Steam. Le programme n'envoie et ne publie rien, tu le fais toi-même dans Steam.
- **Workshop :** chaque élément téléchargé avec nom, taille et état : à jour, version plus récente en attente, manquant, retiré du Workshop. Les restes de jeux désinstallés vont à la corbeille après confirmation.
- **Options :** `shots_*` et `workshop_*` dans `config.json`. Testé jusqu'ici seulement avec des dossiers Steam inventés, pas avec un vrai.

### Les captures d'écran se copient toutes seules dans ton dossier (3.3.8)

- **Appuie sur F12, continue à jouer, retrouve l'image :** Steam cache les captures dans des dossiers qui n'ont que des numéros pour noms. Quand tu arrêtes de jouer, le programme place une copie de chaque nouvelle capture dans ton dossier, avec un nom lisible comme « Half-Life 2 2026-12-28 21-04-10.jpg » et un dossier par jeu.
- **Au passage, une sauvegarde dans ton cloud :** choisis un dossier synchronisé par Proton Drive, OneDrive ou un autre service, et les images y arrivent aussi. Le programme lui-même n'envoie rien.
- **Tes originaux restent intacts :** le dossier de Steam est seulement lu, et rien n'est jamais supprimé ni remplacé dans ton dossier. Une image déjà présente n'est pas copiée deux fois, et une copie que tu jettes ne revient pas.
- **Tes règles :** tous les jeux, certains seulement ou tous sauf certains ; classement par jeu, année ou mois ; aussi les images que tu as déjà, ou seulement les nouvelles. Le programme laisse de la place sur le disque, 1000 Mo par défaut, et ne se manifeste qu'en cas de problème.
- **Aussi sur Android et iPhone :** la page « Captures d'écran » de la bibliothèque montre combien d'images a chaque jeu et combien sont copiées. Les téléphones autorisés à commander le PC peuvent faire copier les nouvelles. Les miniatures sur le téléphone restent désactivées tant que tu ne les autorises pas sur le PC, car une capture peut montrer des discussions ou des noms.
- Cela fonctionne tant que le programme tourne et reste désactivé jusqu'à ce que tu l'actives, sous « Copier les captures automatiquement » dans les réglages ou dans la fenêtre « Captures et Workshop ». Les images des jeux masqués sont laissées de côté, sauf si tu les veux.

## 🖼️ Les images de toute la boutique Steam à l'avance (1.7.4)
- **Toute la boutique sur votre disque :** une option des paramètres charge les images de toutes les pages de la boutique Steam dans un seul fichier. La recherche de la boutique et les Free Packages affichent alors leurs images immédiatement, même sans internet. Désactivé par défaut.
- **La taille est connue avant de commencer :** le programme charge quelques vraies images et indique la place et le temps nécessaires pour le reste. Mesuré en décembre 2026 pour toute la boutique : environ 12 Go en taille normale, 3 Go en petit, 25 Go en grand, plusieurs heures en arrière-plan.
- **À vous de choisir :** toute la boutique, seulement votre bibliothèque ou seulement votre liste de souhaits ; jeux, DLC, démos et plus ; taille des images, dossier, limite en Go, vitesse et horaires (`spic_*`). Pause pendant que vous jouez vous-même.
- **Arrêter et reprendre :** mettez en pause à tout moment, après un redémarrage le chargement reprend où il s'était arrêté. Les deux programmes partagent le fichier et ne chargent jamais deux fois la même image. Une question est toujours posée avant de supprimer.
- **Plus de mémoire pour les images :** 256 Mo au lieu de 64, jusqu'à 8 Go (`qt_pic_memory_mb`).

## 🗃️ Bilan de l’année (1.9.8)
- **Le dossier du personnel de votre PC :** le bouton *Bilan de l’année* de la page des statistiques ouvre un dossier de cinq pages : Pointage, Horaires, Missions, Mérites, Certificat. Chaque page peut être enregistrée comme image.
- **Seulement ce qui est prouvé :** il compte les sessions enregistrées et les heures de déblocage de Steam, n'estime rien et indique à partir de quel jour il y a des données. Au premier démarrage, il lit les sessions plus anciennes dans le journal du programme. Avec plusieurs comptes Steam, il s'en abstient, car le journal ne dit pas à qui appartient une session.
- **Les deux programmes prennent note :** quel jeu a tourné et quand, et quand un paquet gratuit a été récupéré : tout est désormais conservé dans un petit fichier par an dans le dossier de données (`play_history_2026.json`). Il reste sur votre ordinateur.
- **Six options :** par exemple le nombre de jeux dans la liste, masquer les noms des jeux ou des phrases sobres au lieu du clin d'œil.

**Steam Replay (2.6.8)**

- **Une sixième page, « Steam Replay » :** le bilan de l’année montre aussi ce que Steam a compté : heures, jeux, succès, jours d’affilée, heures par mois et jeux les plus joués, à côté de ce que l’app a enregistré.
- **Rien d’estimé :** Steam compte du 1er janvier au 14 décembre sur tous vos appareils, l’app seulement ce qu’elle a lancé sur ce PC. La page le précise. Si Steam ne donne aucun chiffre, elle dit pourquoi, et un bouton ouvre le Replay sur le site de Steam.
- **En toute honnêteté :** la lecture a été testée avec de vrais Replays publics. Un Replay privé demande votre connexion Steam ou votre clé Web API ; cela n’a été testé qu’avec un Steam simulé.

## 🏆 Une vitrine avec vos succès les plus rares (3.4.3)

- **Les plus rares d'abord :** Steam ne montre la rareté d'un succès que jeu par jeu. « Vitrine à trophées » réunit les succès débloqués de toute votre bibliothèque dans une liste, avec la part des joueurs qui possèdent chacun d'eux.
- **Des points :** plus c'est rare, plus il y en a : 1 point pour ce que tout le monde a, 100 points à 1 %, 1000 points à 0,1 % et moins. Vous voyez aussi combien vous en avez jusqu'à 1 %, 5 %, 10 %, 25 % et 100 %.
- **Trois listes :** les succès, les jeux avec leurs points et leur succès le plus rare, et les derniers ajouts. Vous pouvez y chercher et les enregistrer en tableau CSV.
- **Sans l'aide de ce programme, si vous voulez :** l'option « Seulement les jeux sans l'aide de ce programme » écarte chaque jeu où le mode succès a tourné. Ce qui reste, vous l'avez vraiment gagné.
- **Un message pour un succès rare, si vous voulez :** vous choisissez à partir de quel pourcentage, et pour tous les jeux ou seulement ceux sans aide. Il est désactivé au départ.
- **Aussi sur Android et iPhone :** la page « Vitrine à trophées » de la bibliothèque montre les mêmes listes et l'option. Le téléphone n'en garde rien.
- Elle s'ouvre avec le bouton « Vitrine à trophées » de la page « Statistiques ». Il faut votre clé Web API, et les « détails de jeu » doivent être publics sur Steam. Une grande bibliothèque est interrogée petit à petit, avec des pauses ; ensuite seulement les jeux avec de nouveaux succès. Vous pouvez écarter certains jeux et ceux qui ont des milliers de succès.

## 📚 Venir à bout de la pile de la honte (3.4.4)

- **Ce qui attend encore :** « Pile de la honte » range toute votre bibliothèque dans ces groupes : Jamais touché, En cours, Laissé de côté, Fini, Maîtrisé, Abandonné, Sans fin.
- **Seul compte ce que vous avez vraiment joué :** l'idling est déduit, et les succès débloqués par ce programme ne comptent pas. Un jeu à 100 % que personne n'a jamais joué reste sur la pile.
- **Quoi finir ensuite :** les jeux dans l'ordre de votre choix, chacun avec le temps restant. Vous voyez aussi combien d'heures demande toute la pile et quand elle aura disparu à votre rythme.
- **Votre parole compte :** vous pouvez fixer vous-même l'état et la durée d'un jeu, laisser des jeux de côté et enregistrer les listes en tableau CSV.
- **Des messages seulement si vous le voulez :** quand vous avez fini un jeu, et une fois par semaine ou par mois où en est la pile. Les deux sont désactivés tant que vous ne les activez pas.
- **Aussi sur Android et iPhone :** la page « Pile de la honte » dans la bibliothèque montre les mêmes listes. Un téléphone autorisé à piloter peut aussi fixer l'état d'un jeu. Le téléphone n'en garde rien.
- Vous l'ouvrez avec le bouton « Pile de la honte » sur la page « Statistiques ». Rien n'est demandé à Steam pour cela. Les durées viennent d'IGDB avec votre propre clé gratuite, ou de vous ; sans elles, vous voyez quand même ce que vous n'avez jamais touché.

## 📥 Les téléchargements de Steam en un coup d'œil (3.4.6)

- **Ce qui se télécharge, ce qui attend et pourquoi :** « Téléchargements Steam » montre chaque jeu qui n'est pas à jour avec sa progression, la vitesse et le temps restant, et garde une liste de ce qui est terminé.
- **L'idle ne bloque plus vos mises à jour :** sauf si vous l'autorisez dans Steam, il ne télécharge pas pendant qu'un jeu tourne, et pour Steam un jeu en idle tourne. Avec « L'idle cède la place aux téléchargements », temps de jeu, succès et cartes se mettent en pause jusqu'à ce que tout soit téléchargé, puis reprennent tout seuls. C'est désactivé tant que vous ne l'activez pas ; le bouton « Céder la place maintenant » le fait une fois.
- **Le PC reste éveillé pour cela :** il ne s'endort pas avant que Steam ait fini. La suite dépend de vous sous « Veille du PC » ; si vous le voulez, des téléchargements seuls peuvent aussi l'éteindre.
- **Des messages seulement si vous le voulez :** pour chaque jeu terminé ou une seule fois quand tout est là, et quand Steam retient un téléchargement.
- **Aussi sur Android et iPhone :** la page « Téléchargements Steam » dans la bibliothèque montre la même chose. Un téléphone autorisé à piloter peut faire céder la place à l'idle ou le faire reprendre. Le téléphone n'en garde rien.
- Vous l'ouvrez avec le bouton « Téléchargements Steam » sur la page « Statistiques ». Les fichiers de Steam sont seulement lus, ses réglages jamais modifiés, et rien n'est demandé en ligne à Steam. La précision dépend de la fréquence à laquelle Steam écrit ces fichiers.

## 🪦 Voir lesquels de vos jeux ne sont plus en vente (3.4.7)

- **Ce qui a disparu du magasin :** « Plus en vente » liste les jeux de votre bibliothèque que Steam ne vend plus, en trois groupes : Plus vendu, Page disparue, Pas dans ton pays. Vous les gardez et pouvez continuer à y jouer.
- **Depuis quand :** Steam ne dit pas quand un jeu a disparu. Le programme regarde donc de lui-même une fois par jour et note le jour. Pour ce qui avait disparu avant le premier passage, la liste indique « avant » ce jour.
- **Pas de fausse alerte :** un jeu ne compte que s'il manque encore lors d'un second passage, 12 heures plus tard. Si le magasin prétend que la plupart de vos jeux ont disparu d'un coup, rien n'est noté.
- **Des messages seulement si vous le voulez :** quand un jeu disparaît, ou aussi quand un jeu revient. Votre liste de souhaits peut être surveillée aussi, car ce qui en disparaît ne peut plus être acheté sur Steam. Les deux sont désactivés tant que vous ne les activez pas.
- **Aussi sur Android et iPhone :** la page « Plus en vente » dans la bibliothèque montre la même liste. Le téléphone n'en garde rien.
- Vous l'ouvrez avec le bouton « Plus en vente » sur la page « Statistiques ». Il faut une question à Steam pour 200 jeux, sans clé ni connexion. Démos, versions de test et outils sont laissés de côté sauf si vous voulez les voir. La liste s'enregistre en tableau CSV.

## 🧩 Voir quels DLC manquent à tes jeux et combien ils coûtent (3.4.9)

- **Ce qui manque :** « DLC de tes jeux » liste les DLC de tes jeux qui ne sont pas sur ton compte, avec le prix du jour, la remise et le jour où la promotion se termine. Tu peux passer de l'une à l'autre de ces listes : Tous les manquants, En promotion, Gratuits, Nouveaux, Jeux.
- **À quel point chaque jeu est complet :** pour chaque jeu, tu vois combien de ses DLC tu as et ce que coûtent ensemble ceux qui manquent, aujourd'hui et sans remise.
- **Rien n'est deviné :** ce que tu possèdes figure dans la liste des licences de Steam sur ce PC. Si elle manque, la page le dit au lieu de tout présenter comme manquant.
- **Des messages seulement si tu veux :** quand un nouveau DLC sort pour un de tes jeux ou quand l'un d'eux est en promotion, à partir d'une remise et jusqu'à un prix que tu choisis. Chaque offre est signalée une seule fois. Désactivé tant que tu ne l'actives pas.
- **Aussi sur Android et iPhone :** la page « DLC de tes jeux » de la bibliothèque montre les mêmes listes. Le téléphone n'en enregistre rien.
- Tu l'ouvres avec le bouton « DLC de tes jeux » de la page « Statistiques ». Il faut une question à Steam par 200 jeux et par 200 DLC, sans clé ni connexion. Le programme n'achète jamais rien : un double clic ouvre seulement la page du magasin. Les listes peuvent être enregistrées en tableau CSV.

## 🚀 Voir, modifier et récupérer les options de lancement de tous vos jeux (3.5.0)

- **Tout dans une liste :** Steam cache les options de lancement comme `-novid` dans les propriétés de chaque jeu. « Options de lancement » les montre pour toute votre bibliothèque, avec une recherche et en tableau CSV.
- **Modifié seulement quand Steam est fermé :** Steam écrit lui-même son fichier en se fermant et annulerait chaque modification. Une modification attend donc et est écrite dès que Steam est fermé. Le programme ne ferme jamais Steam pour cela et fait d'abord une copie du fichier.
- **Plus rien ne se perd :** les options de lancement ne sont pas dans le Steam Cloud. Si elles disparaissent de ce PC, par exemple après une réinstallation de Steam, « Récupérer ce qui est perdu » les remet. Le programme note chaque modification avec son jour.
- **Plusieurs jeux à la fois :** choisissez plusieurs jeux pour ajouter quelque chose, retirer quelque chose ou utiliser un modèle à vous. Ce qui ressemble à une erreur est signalé : un guillemet ouvert, un mot en double, un `%command%` manquant.
- **Sur Android et iPhone, en lecture seule :** une option de lancement peut démarrer n'importe quel programme, donc aucun téléphone ne peut en modifier. Le PC noircit les mots de passe et les clés avant l'envoi.
- Vous l'ouvrez avec le bouton « Options de lancement » sur la page « Statistiques ». Rien n'est demandé à Steam, tout se passe dans un fichier de ce PC.

## 👥 Combien de personnes jouent à tes jeux en ce moment (3.5.2)

- **Un coup d'œil dans chaque salon :** « Nombre de joueurs » montre pour toute ta bibliothèque combien de personnes ont chaque jeu ouvert en ce moment, avec une recherche, un filtre et en tableau CSV.
- **De bondé à désert :** chaque jeu dit à quel point il est vivant. Les jeux sans âme qui vive sont signalés, tout comme ceux où ton PC est toute la communauté. Si Steam ne compte pas un jeu, c'est écrit, au lieu d'un zéro.
- **Ce qui est habituel :** Steam ne donne que le nombre actuel. Le programme note donc le meilleur nombre de chaque jour et montre après trois jours s'il y a plus ou moins de monde que d'habitude, ainsi que le maximum qu'il a vu.
- **Quand un jeu se réveille ou s'endort :** si tu veux, tu reçois un message, sur le PC, le téléphone ou Discord. Il ne compte que si un second contrôle, des heures plus tard, dit la même chose, car à quatre heures du matin tous les jeux sont calmes. Désactivé par défaut.
- **Sur Android et iPhone :** la même liste avec recherche et filtre, aussi dans la démo. Les jeux masqués n'y figurent pas.
- Tu l'ouvres avec le bouton « Nombre de joueurs » sur la page « Statistiques ». Ni clé ni connexion ne sont nécessaires. Steam répond pour un seul jeu par question, donc une grande bibliothèque est interrogée par petites portions réparties sur la journée ; tu choisis à quelle fréquence et à quelle vitesse.

## ☁️ Voir les sauvegardes de ton Steam Cloud et les copier sur ton PC (3.5.3)

- **Un coup d'œil dans le nuage :** « Sauvegardes dans le Steam Cloud » montre pour quels jeux Steam garde des fichiers à toi, combien et de quelle taille, même pour les jeux non installés. Avec une recherche, un filtre et en tableau CSV, et pour chaque jeu la liste de ses fichiers.
- **Des copies à la maison :** un bouton place des copies dans un dossier de ton PC, chaque jeu dans le sien. Ensuite, seuls les fichiers nouveaux ou modifiés sont récupérés. Si tu veux, le programme le fait tout seul ; c'est désactivé par défaut.
- **Les anciennes versions restent :** quand une sauvegarde change, tes copies précédentes sont conservées, trois par fichier par défaut. Ce qui disparaît du cloud reste sur ton PC.
- **Lecture seule :** rien n'est modifié, supprimé ni envoyé dans le cloud. Si le disque devient trop plein, la copie s'arrête à temps et te prévient.
- **Sur Android et iPhone :** la même liste avec recherche et filtre, aussi dans la démo, et un bouton pour que le PC copie un jeu ou tous. Les copies arrivent toujours sur le PC, et le téléphone ne voit aucun nom de fichier.
- Tu l'ouvres avec le bouton « Sauvegardes dans le Steam Cloud » sur la page « Statistiques ». La connexion web déjà configurée pour les paquets gratuits est utilisée. Regarder coûte une demande à Steam, copier en coûte une de plus par jeu où il y a du nouveau.

## 📌 Tes propres notes, évaluations et états pour chaque jeu (3.5.5)

- **Où en étais-je déjà ?** « Notes de jeu » garde une note pour chaque jeu : où tu t'es arrêté, ce qui vient ensuite, quelle porte ne plus jamais ouvrir. Avec une recherche dans les noms et les textes, des filtres, les jeux épinglés en haut et en tableau CSV.
- **Ta note, ton verdict :** cinq étoiles avec demi-étoiles, 1 à 10 ou 1 à 100 ; tu peux changer d'échelle à tout moment sans rien perdre. Au même endroit, tu dis si un jeu est terminé, en pause ou abandonné, et « Pile de la honte » le sait aussitôt. Une liste montre ce que tu as terminé sans jamais l'évaluer.
- **Un rappel au bon moment :** si tu veux, la note apparaît quand tu lances un jeu, et à la fin on te demande où tu t'es arrêté. Les jeux idlés ne comptent pas. Désactivé par défaut.
- **Privé :** les notes restent dans le dossier du programme. Steam ne les voit jamais, elles ne figurent pas dans le journal, et les messages au téléphone disent seulement qu'il y a une note, pas ce qu'elle contient.
- **Sur Android et iPhone :** lire, écrire, évaluer et épingler depuis le canapé, aussi dans la démo. Si la note a été modifiée entre-temps sur le PC, rien n'est écrasé et tu en es informé. Le téléphone ne garde aucune copie, et tu choisis quels téléphones voient les notes.
- Tu l'ouvres avec le bouton « Notes de jeu » sur la page « Statistiques », ou avec « Note et évaluation » dans le menu d'un jeu. Pour les rappels, il faut savoir quel jeu tourne ; là où Steam ne le dit pas, les notes fonctionnent quand même.

## 🛍️ Tes jeux d'autres boutiques, comparés à Steam (3.5.6)

- **Qu'est-ce que je possède, et où ?** « Jeux d'autres boutiques » liste ce que tu as chez Epic, GOG et Amazon, lu dans l'Epic Games Launcher, GOG Galaxy, Heroic et Amazon Games. Si tu as relié Xbox, Ubisoft ou d'autres comptes dans GOG Galaxy, leurs jeux y sont aussi. Avec recherche, filtres, tes heures et un tableau CSV.
- **Ne pas acheter deux fois :** la liste indique ce que tu as aussi sur Steam et ce qui est dans ta liste de souhaits Steam alors que tu l'as déjà ailleurs.
- **Honnête avec les noms :** la comparaison se fait par le nom. Si seule l'édition change, par exemple « Ultimate Edition », il est écrit « sans doute », et les remasters restent des jeux à part. Si deux jeux portent le même nom par hasard, un clic droit arrête la comparaison.
- **Un message si tu veux :** quand tu as un jeu en double, ou quand tu possèdes déjà un souhait ailleurs. Désactivé au départ.
- **Sur Android et iPhone :** la même liste avec recherche et filtres, aussi dans la démo. Aucun dossier n'est envoyé, les jeux masqués n'y sont pas, et tu décides quels téléphones la voient.
- Tu l'ouvres avec le bouton « Jeux d'autres boutiques » sur la page « Statistiques ». Seuls les fichiers que les lanceurs gardent sur ce PC sont lus : pas de connexion à un compte, pas d'internet, et rien n'y est modifié. Un lanceur qui n'est pas installé est simplement ignoré.

## 🤝 Des programmes qui démarrent et se ferment avec tes jeux (3.5.8)

- **Tes assistants suivent :** OBS, Discord, un gestionnaire de mods ou ton propre script démarrent tout seuls quand tu commences à jouer et se referment quand tu as fini. Après le jeu, une courte attente évite qu'un plantage ferme tout.
- **Un plan pour chaque programme :** pour tous les jeux, tous sauf certains ou seulement quelques-uns ; avec le jeu ou après (pratique pour une sauvegarde) ; avec un délai, des options de lancement, son propre dossier et réduit (Windows).
- **Il ferme poliment :** laisser ouvert, demander de fermer ou forcer si nécessaire. Un programme déjà ouvert avant n'est jamais fermé.
- **Seul le vrai jeu compte :** les jeux simplement idlés ne démarrent rien.
- **Sur Android et iPhone :** tu vois quels programmes sont ouverts et ce qui s'est passé en dernier, aussi dans la démo, et tu peux activer ou désactiver chacun. Un téléphone ne peut ni ajouter ni lancer un programme et ne voit jamais de fichier ni de dossier.
- Tu l'ouvres avec le bouton « Programmes pour tes jeux » sur la page « Statistiques » ; « Lancer avec ce jeu » dans le menu d'un jeu en attribue un rapidement. Un programme qui demande les droits d'administrateur n'est pas lancé ; l'historique l'indique.

## 🧩 Surveiller et sauvegarder tes mods du Workshop (3.5.9)

- **Vois ce que deviennent tes mods :** « Mods du Workshop » liste chaque mod du Workshop Steam présent sur ce PC : lequel a une mise à jour, lequel a changé depuis ta dernière partie et lequel a disparu du Workshop. Avec recherche, filtres, taille et en tableau CSV.
- **Garde ce qui serait perdu :** quand un auteur supprime un mod, Steam finit par le retirer aussi de ton PC. Si tu veux, le programme copie d'abord tes mods dans un dossier de ton choix : tous, seulement ceux de certains jeux ou seulement ceux qui viennent de disparaître.
- **Le retour après une mauvaise mise à jour :** garde jusqu'à 20 anciennes versions de chaque mod, pour le jour où une mise à jour casse ta sauvegarde.
- **Pas de fausse alerte :** un mod disparu n'est signalé qu'après un second contrôle, et si Steam prétend que plusieurs mods, donc tous ceux que tu as, ont disparu d'un coup, le programme n'y croit pas. Les messages sur les mods disparus ou les mises à jour sont désactivés tant que tu ne les actives pas.
- **Sur Android et iPhone :** la même liste avec recherche et filtres, aussi dans la démo. Tu peux y lancer un nouveau contrôle ou une copie ; les fichiers restent toujours sur le PC et aucun dossier n'est envoyé.
- Tu l'ouvres avec le bouton « Mods du Workshop » sur la page « Statistiques ». Aucune clé ni connexion n'est nécessaire. Le programme ne copie que ce que Steam a déjà téléchargé et ne change rien dans les dossiers de Steam.

## 📔 Un journal de ce à quoi tu as vraiment joué (3.4.1)

- **Sans l'idle :** Steam additionne le jeu et l'idle, ses heures disent donc peu ici. Le journal note chaque jeu qui tourne sans que ce programme l'ait lancé, avec son début et sa fin.
- **Tes heures réelles, dès le premier jour :** la liste « Heures réelles de la bibliothèque » retire des heures de Steam l'idle connu de ce programme, pour chaque jeu et pour toute ta bibliothèque.
- **Quatre listes et un graphique :** jeux, jours, sessions et heures réelles, pour aujourd'hui, 7 jours, 30 jours, un an ou tout, à côté de la même durée avant. Tu peux y chercher et les enregistrer en tableau CSV.
- **Tes règles :** les sessions trop courtes ne comptent pas, ni celles si longues que tu as dû oublier de fermer le jeu ; les petites pauses font partie de la session ; une nuit de jeu peut appartenir à la veille ; certains jeux restent dehors. Tu peux supprimer des sessions ou laisser les anciennes s'oublier.
- **Des messages, si tu veux :** un rappel de pause, un mot quand ta limite du jour est atteinte, et un résumé chaque semaine ou chaque mois. Ils sont désactivés jusqu'à ce que tu les actives.
- **Aussi sur Android et iPhone :** la page « Journal de jeu » de la bibliothèque montre les mêmes listes. Le téléphone n'en garde rien et ne peut rien supprimer.
- Tu l'ouvres avec le bouton « Journal de jeu » sur la page « Statistiques » ; les options sont sous « Journal de jeu » dans les réglages. Les sessions sont notées sous Windows et Linux tant que le programme tourne. Sur Mac, Steam ne dit pas quel jeu tourne, seules les heures réelles y fonctionnent. L'idle d'avant les notes du programme n'est pas connu et compte comme joué.

## 👥 Comparer avec les amis (3.1.2)
Votre temps de jeu à côté de celui de vos amis Steam : toutes les heures, les deux dernières semaines et chaque jeu en commun. L'application ne voit que ce que Steam montre à tout le monde ; les profils fermés sont indiqués comme privés. Ce qu'elle lit reste sur ce PC.

- **Trois vues :** « Amis » classe tout le monde par heures, avec votre place et les personnes juste devant et derrière vous. « Un ami » vous compare à une personne, jeu par jeu. « Jeu par jeu » montre votre place parmi tous les amis qui possèdent le même jeu.
- **La même règle pour tous :** vos propres heures sont demandées de la même façon que celles de vos amis, personne n'a d'avance. Pendant que des jeux tournent, vos heures continuent d'augmenter dans la liste.
- **Où le trouver :** le bouton « Comparer avec les amis » de la page *Statistiques*. L'application interroge un ami après l'autre, au plus une fois par jour sauf si vous le voulez plus tôt. Des personnes et des jeux peuvent être exclus.

## 🏅 Comparer les succès (3.2.6)
Vos succès à côté de ceux de vos amis Steam : tous ensemble, ami par ami et jeu par jeu, jusqu'à chaque succès. L'application ne voit que ce que Steam montre à tout le monde. Ce qu'elle lit reste sur ce PC ; en dehors de lui, seuls vos téléphones associés peuvent l'afficher.

- **Trois vues :** « Amis » classe tout le monde par succès débloqués, par jeux à 100 % ou par progression moyenne. « Un ami » vous place à côté d'une personne, jeu par jeu, et peut ne montrer que les jeux où l'un de vous en a plus. « Jeu par jeu » montre votre place dans chaque jeu et qui en a le plus.
- **Jusqu'à chaque succès :** un double-clic sur un jeu montre chaque succès, ce qu'il faut faire, sa rareté dans le monde et depuis quand chacun l'a. Ce que seul votre ami possède vient en premier. Le texte des succès cachés reste masqué tant que vous ne le demandez pas.
- **Léger pour Steam :** une requête couvre jusqu'à 100 jeux, et ensuite seuls les jeux avec du nouveau temps de jeu sont redemandés, au plus tous les trois jours sauf si vous le voulez plus tôt. Pause, nombre d'amis et ancienneté sont réglables.
- **Où le trouver :** le bouton « Comparer les succès » sur la page *Statistiques*. Les amis et les jeux écartés de la comparaison des heures le sont ici aussi.
- **Aussi sur Android et iPhone :** « Comparer les succès » sur la page de statistiques de l'application et sur la page de chaque jeu : le classement, un ami et chaque succès d'un jeu avec sa date. Vous décidez sur le PC quels téléphones peuvent le voir (`remote_friend_achievements`) : comme pour les heures, tous, ceux avec « Contrôle », seulement les téléphones administrateurs ou aucun. Le trajet est chiffré et le téléphone n'en enregistre rien.

## 🎲 Une soirée jeux avec vos amis Steam (3.6.7)

- **À quoi pouvons-nous tous jouer ce soir ?** Cochez qui participe, et « Soirée jeux » montre les jeux multijoueurs de tout le groupe : qui les a, vos heures cumulées, les évaluations et le prix. Enregistrez le groupe, et la prochaine fois un clic suffit.
- **Pas seulement ce que tout le monde a :** avec Remote Play Together, un seul exemplaire suffit pour tous. Les jeux gratuits et ceux qui ne manquent qu'à l'un de vous sont aussi dans la liste, avec le nom et le prix. Le programme n'achète jamais rien.
- **À la mesure de votre soirée :** en ligne, en coopération, les uns contre les autres, sur un canapé ou en réseau local ; nouveau pour tous ou connu de tous ; par heures, évaluations, nom ou prix. Et si vous n'êtes toujours pas d'accord, le tirage au sort décide, et la liste part en texte dans votre discussion.
- **Rien n'est deviné :** celui qui cache ses jeux sur Steam est nommé, mais pas compté. La boutique est interrogée sur des jeux, jamais sur des personnes. Steam ne dit pas combien de personnes un jeu accepte ; regardez donc la page de la boutique avant que tout le monde l'installe.
- **Sur Android et iPhone :** les mêmes groupes, filtres et tirage au sort, aussi dans la démo. Vous décidez sur le PC quels téléphones peuvent le voir (`remote_night`) : comme pour les heures, tous, ceux avec « Contrôle », seulement les téléphones administrateurs ou aucun. Les noms voyagent chiffrés et le téléphone n'en enregistre rien.
- Vous l'ouvrez avec le bouton « Soirée jeux » sur la page « Statistiques ». Il utilise votre clé Steam Web API gratuite. Les personnes et les jeux écartés de la comparaison avec les amis le sont ici aussi.

## 🔎 Recherche dans le Store (1.4.9)
Onglet principal après **📊 Statistiques** : parcourt hors ligne tout le catalogue Steam en cache (~200 000 apps). Filtres par type, prix, remise, succès, évaluations, date de sortie, plateformes, Steam Deck, tags, catégories, développeur et éditeur – ou une ligne de recherche comme `trophées>=5000 prix<=2`. **Masquer les jeux possédés** est activé par défaut. Préréglages : *5000+ succès*, *jeux les moins chers pour le nombre de jeux* (vrais jeux payants, pas de free-to-play, triés par prix), *bien notés et bon marché*, etc. ; vous pouvez enregistrer les vôtres. Colonnes, tri et limite dans *Options d'affichage* ; export CSV. La première fois, le catalogue récupère une seule fois les champs supplémentaires (environ 25 minutes en arrière-plan).

**Dans la recherche du magasin (1.9.0):** deux nouvelles colonnes, la durée pour finir un jeu et *ProtonDB* (la qualité d'un jeu sous Linux et sur Steam Deck). Elles se trient, se filtrent dans le formulaire et s'écrivent dans la ligne de recherche, par exemple `deck:verified beat<=10` ou `proton:gold`. Le bouton *Charger les durées et ProtonDB* interroge les jeux de la recherche en cours.

- **Packs à côté de Jeux dans la recherche du magasin :** tous les bundles et packs de Steam (environ 49 500) avec leur nombre de jeux, combien sont nouveaux pour vous, et le prix par nouveau jeu. Avec des recherches toutes prêtes comme *Le moins cher par jeu* ou *Tout jusqu'à 1 €*, des filtres et le tri. Le premier chargement dure environ dix minutes, ensuite la liste est là tout de suite. (2.1.1)
- **Cocher et rassembler :** cochez des jeux et des packs dans les deux listes, par exemple tous ceux à 49 centimes, et *Mettre dans le panier* les met ensemble dans votre panier Steam. Avant cela, vous voyez la liste avec les prix du jour. Ce que vous possédez, ce qui est déjà dans le panier ou dans un pack coché est laissé de côté.
- **Le programme ne paie jamais :** il remplit seulement le panier. Vous terminez l'achat vous-même sur la page de Steam.
- **Note honnête :** le chargement des packs et des prix a été testé avec le vrai Steam. Le remplissage du panier d'un compte connecté n'a été testé jusqu'ici qu'avec un Steam simulé.

- **Catalogue des packages :** les options du cache ont un nouveau bloc sous le catalogue Steam. *Mettre en cache tout le catalogue des packages* interroge Steam sur chaque numéro de pack existant et garde les réponses dans `steam_cache.db` : nom, prix, contenu et remise de tout ce qui est en magasin, plus ce que Steam révèle des packs hors magasin. Pour beaucoup d'entre eux, Steam dit seulement qu'ils existent. (2.1.9)
- **À votre rythme :** vous le lancez, le mettez en pause et l'actualisez séparément du reste. Le premier passage dure environ cinq à six heures ; après une pause ou un redémarrage, il reprend au même endroit. Il est désactivé tant que vous ne l'activez pas, et vous choisissez l'étendue du chargement.
- **Reste à jour tout seul :** les packs cités par la liste des changements de Steam sont redemandés en quelques minutes. S'y ajoutent de courts passages selon la règle du tableau des caches et un passage complet tous les 30 jours. Actualiser ne supprime jamais rien.
- **Recherche de packs comprise :** tant que le catalogue est activé, la recherche de packs utilise sa liste et n'en charge plus une à part.

## 🔎 Recherche dans chaque colonne (0.5.9)
Chaque tableau a un champ de recherche par colonne : texte, `!mot` (sans), `>20`, `<5`, `5..10`, `a | b` (ou).

## Messages vers Discord, Telegram et plus (2.6.0)

Tout est désactivé jusqu'à ce que vous l'activiez, et vous utilisez vos propres accès ; aucun service commun ne s'interpose. Discord et Telegram peuvent lire ce qui y est envoyé. Les adresses et les jetons sont enregistrés chiffrés et n'apparaissent jamais dans le journal.

- **Quatre nouveaux endroits pour les messages :** Discord, Telegram, Home Assistant et tout webhook à vous (n8n, Node-RED, Slack …). Jeux terminés, arrêts, paquets gratuits, événements Steam, pannes d'internet et rapport du matin y arrivent, même sans téléphone.
- **Chacun utilise ses propres accès :** aucun service commun ne s'interpose, et tout est désactivé jusqu'à ce que vous l'activiez. Adresses et jetons sont enregistrés chiffrés et masqués dans le journal.
- **Chaque endroit a ses règles :** quels messages, avec ou sans noms de jeux, silencieux ou non. Les heures de repos, le regroupement et la limite par jour valent pour tous. Home Assistant et votre propre adresse peuvent aussi recevoir un signe de vie régulier.
- **Tester avant de faire confiance :** chaque endroit a un bouton de test et dit clairement ce qui ne va pas. Le chat Telegram se trouve d'une pression. Si un service bloque, les autres et les jeux continuent.

### Discord

1. Dans Discord : clic droit sur votre salon → Modifier le salon → Intégrations → Webhooks → Nouveau webhook.
2. Copiez l'URL du webhook et collez-la ci-dessus.
3. Envoyez un test, puis activez.

### Telegram

1. Dans Telegram, écrivez /newbot à @BotFather, choisissez un nom et collez le jeton ci-dessus.
2. Ouvrez votre nouveau bot, touchez Démarrer et écrivez-lui n'importe quoi.
3. Appuyez sur « Trouver mon chat », envoyez un test, puis activez.

### Home Assistant

1. Dans Home Assistant, ouvrez votre profil → Sécurité → créez un jeton d'accès longue durée et collez-le ci-dessus. La voie « webhook » n'a pas besoin de jeton, seulement de l'ID du déclencheur webhook.
2. Envoyez un test, puis activez.
En tant qu'événement (steam_idle_message) ou webhook, vos automatisations peuvent réagir à kind, title et text.

### Votre propre adresse (webhook)

Pour tout ce qui accepte un webhook, par exemple n8n, Node-RED, Slack, Mattermost ou votre propre script. En dehors de votre réseau domestique, l'adresse doit commencer par https.

## 🌐 Une extension de navigateur montre sur les pages Steam où en est un jeu ici (2.7.8)

- **Un encadré sur la page du jeu :** dans le magasin, la communauté et les cartes à échanger, vous voyez heures, objectif, succès et si le jeu tourne. Un clic le lance ou l’arrête. S’il est dans votre liste gratuite, l’encadré le dit aussi.
- **De petites marques sur les images :** dans la recherche, les listes et la page d’accueil, chaque jeu de votre bibliothèque porte ses heures. ▶ = en cours, ✓ = objectif atteint.
- **Prix et prix le plus bas (3.2.3):** sur la page du magasin d'un jeu que vous n'avez pas encore, l'encadré montre le prix du jour, le prix le plus bas de tous les temps avec sa date et l'écart entre les deux. Au prix le plus bas, il devient vert. Il faut pour cela votre propre clé gratuite IsThereAnyDeal dans les paramètres de prix du programme.
- **Sans clé :** l'encadré montre le prix le plus bas que le programme a vu lui-même, et depuis quand il regarde. Il ne prétend pas que c'est le plus bas de tous les temps.
- **Réglable :** désactivez-le dans le programme ou dans l'extension, affichez-le aussi pour vos propres jeux et choisissez à quelle distance du prix le plus bas l'encadré devient vert.
- **Ce que valent les objets (3.6.4):** dans la recherche du marché et dans votre inventaire, une petite étiquette sur chaque objet indique ce que vous en tireriez après les frais et combien vous en avez. Les valeurs viennent de ce que le programme sait déjà : une page pleine ne coûte aucune requête à Steam. « ≈ » signale une valeur approximative tirée de la liste de tout le marché.
- **L'objet dont la page est ouverte :** prix, ce que vous recevez après les frais, nombre d'exemplaires, évolution sur 30 jours et sur un an, fourchette de la dernière année et ventes des dernières 24 heures.
- **Votre inventaire :** la page de l'inventaire indique combien d'objets vous avez et ce qu'ils rapportent après les frais.
- **Badges :** sur la page d'un badge, un clic récupère le coût des cartes manquantes pour le niveau suivant et pour le niveau maximal. Le bouton suivant ouvre la page d'achat de Steam avec ces cartes.
- **Regarder seulement :** l'extension n'achète, ne vend et ne confirme jamais rien, c'est vous qui le faites sur Steam. Chaque partie peut être désactivée, et vous choisissez le montant affiché sur les étiquettes et à partir de quel montant elles apparaissent.
- **L’icône dans le navigateur :** elle montre combien de jeux tournent. Un clic les affiche, en arrête un seul, et lance ou arrête le temps de jeu.
- **Comment l’obtenir :** Paramètres → Extension de navigateur → « Installer l'extension » montre les trois étapes. Elle fonctionne dans Chrome, Edge, Brave, Opera, Vivaldi et Firefox. Elle n’est pas encore dans les boutiques des navigateurs, vous la chargez donc depuis un dossier ; après une mise à jour du programme, elle se renouvelle seule. Firefox l’oublie à la fermeture.
- **Privé :** elle ne parle qu’au programme du même PC, avec sa propre clé. Elle ne voit ni mots de passe ni connexion Steam et ne peut pas débloquer de succès. Si vous voulez, elle regarde seulement.

## 🔤 La police de ton choix : 60 incluses, plus de 1 800 autres à la demande (3.6.1)

- **À chaque partie sa police :** sous « Apparence » → « Polices », tu choisis avec quoi s'écrivent le texte, les titres, les listes et le code. La fenêtre change aussitôt, et un clic ramène la police habituelle.
- **Une liste qui supporte des milliers de polices :** chaque nom est écrit dans sa propre police, même avant de la charger. Cherche, filtre par type, origine et écriture, et essaie ta propre phrase dans la taille de ton choix.
- **Ne charge que ce qui te plaît :** 60 familles sont incluses. Plus de 1 800 polices libres de Google Fonts se chargent une par une avec « Charger », toujours vérifiées et avec leur licence.
- **Ta propre collection :** avec « Mes dossiers », tu montres tes dossiers de polices au programme. Ils sont seulement lus, rien n'y est modifié ni copié.
- **Pas de cases vides :** ce qu'une police ne sait pas écrire, comme l'arabe, le hindi ou le japonais, est écrit par une autre qui convient. Pour 19 écritures, de petites polices Noto sont incluses au cas où ton système n'en aurait pas.

## 🎲 Le dé à polices : une autre police toutes les quelques minutes, heures, jours, semaines ou mois (3.6.6)

- **Une surprise programmée :** avec « Changer de police au hasard » sous « Polices », la fenêtre tire une nouvelle police toutes les 20 minutes, tous les 3 jours ou une fois par mois, comme tu veux. C'est désactivé au départ.
- **Tes règles :** choisis quelles polices participent (incluses, favorites, celles de ce PC ou toutes), quels genres, et si tout change, seulement les titres ou chaque partie séparément. Aucune ne revient avant que toutes soient passées.
- **Toujours un retour possible :** « Remettre ma police » dans l'avis, dans le menu de la zone de notification ou Ctrl+Maj+F ramène aussitôt ta police. Ces boutons sont toujours écrits dans la police habituelle, même si le dé tombe sur des hiéroglyphes.
- **Sans déranger :** seules participent les polices qui savent écrire ta langue, rien n'est chargé depuis Internet, et un changement attend tant que tu écris, fais défiler ou réponds à une question. L'idling ne remarque rien.
- **Essaie les polices avec ton texte :** sous « Polices », ton texte d'essai peut s'afficher à chaque ligne de la liste (« Aussi dans la liste »), avec des exemples tout prêts pour les lettres et les sosies comme 0 et O. Donne une étoile aux meilleures.
- **Des pages à part :** les paramètres se terminent maintenant par « Polices » puis « Langues ». Tu y ajoutes et retires des langues directement, sans autre fenêtre, et les dialectes auront leur propre liste.
