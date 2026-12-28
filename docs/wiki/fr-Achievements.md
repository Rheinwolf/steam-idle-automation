# Succès 🏆

> Les succès sont **désactivés par défaut**. Les débloquer est votre décision – beaucoup de joueurs y voient de la triche sur leur propre profil, et certains jeux réagissent.

## Modes

- **Succès uniquement :** le programme parcourt les jeux avec succès et les débloque, sans accumuler de temps de jeu (session de 5 secondes par jeu).
- **Vue des succès par jeu** (0.6.7) : clic droit sur un jeu › *Succès …* affiche chaque succès avec son taux de déblocage. Débloquez ou **reverrouillez** des succès individuels.
- **Déblocage naturel** (0.6.8) : les succès les plus courants d'abord (taux mondial), avec une pause aléatoire – ressemble à du vrai jeu plutôt qu'à 50 trophées en une seconde.

## Réglages

| Réglage | Signification |
|---|---|
| Jeux simultanés (`achievements_max_parallel`) | séparé du temps de jeu, par défaut 1 |
| Maximum par jeu (`achievements_max`) | `0` = tous |
| Pause entre deux (`achievements_delay_seconds`) | secondes entre deux succès |
| Aléatoire jusqu'à (`achievements_delay_max_seconds`) | en déblocage naturel : pause aléatoire entre les deux valeurs |
| Ordre naturel (`achievements_natural`) | les courants d'abord |
| Ordre (`achievements_order`) | progression, plus/moins de succès, plus d'ouverts, nom, aléatoire |

## Rythme de déblocage comme une vraie partie (1.5.4)

Pour le mode Succès : l'ordre et les pauses suivent une vraie partie au lieu d'un nombre fixe de secondes. Chaque jeu reste ouvert tout ce temps et occupe sa place. Prévu pour les succès solo de ton propre compte ; la liste d'exclusion (jeux multijoueur et anti-triche) reste valable.

- **Ordre et pauses d'après les taux de déblocage mondiaux :** les succès courants d'abord, et plus le suivant est rare, plus la pause est longue. Tu choisis les heures par jeu ou les minutes moyennes par succès.
- **Ou comme le profil public d'un ami :** le même ordre et les mêmes pauses que ses dates de déblocage, plus vite si tu veux. Les succès que l'ami n'a pas et les jeux que le profil ne montre pas suivent les taux mondiaux ou restent verrouillés – à toi de choisir.
- **Désactivé par défaut, chaque valeur réglable :** nouveau groupe *Rythme de déblocage (comme une vraie partie)* dans les réglages avec variation aléatoire, pause minimale et maximale et aperçu en direct (`ach_pace_*` dans `config.json`). La liste d'exclusion s'applique toujours, une exécution arrêtée reprend plus tard et Steam affiche comme toujours la vraie date de déblocage.

## Rythme de déblocage d'après de vrais profils (2.5.4)

- **Plusieurs profils :** Jusqu'à cinq profils publics peuvent servir de modèle. L'application prend le premier qui convient ou celui qui a le plus de succès. Elle ignore les profils privés, ceux qui ont trop peu de succès datés et ceux qui ont reçu la plupart des succès au même moment.
- **Adapté à votre temps :** Reprenez l'ordre et les pauses ou seulement l'ordre, et étirez ou réduisez tout le modèle aux heures voulues. Les succès absents du profil peuvent se placer entre les autres, là où leur taux mondial convient. Sur demande, rien n'est débloqué la nuit.
- **Aperçu par jeu :** « Modèle de rythme » dans les succès d'un jeu montre l'ordre, la pause et l'heure prévue avant que quoi que ce soit n'arrive. Chaque jeu peut avoir son propre profil.
- **Peu de données gardées :** Seulement les noms des succès et les secondes entre eux, ni nom, ni SteamID, ni date. Un jeu en pause continue avec le même modèle, même hors ligne (30 jours, réglable, effaçable sur la page du cache).

## 100 % perdus : des jeux terminés qui ont reçu de nouveaux succès (3.2.0)

Un développeur ajoute des succès à un jeu terminé depuis longtemps, et le jeu passe discrètement sous les 100 %. Le programme retient vos jeux parfaits, les compare avec Steam et vous prévient. Avec une clé Web API, Steam est interrogé directement ; sans clé, seuls les fichiers du client Steam sur ce PC sont lus, et certains changements apparaissent tard.

- **Le programme surveille vos jeux parfaits :** quand un développeur ajoute des succès à un jeu terminé depuis longtemps, ou en réinitialise, le jeu passe discrètement sous les 100 %. Vous recevez maintenant un message, et une liste montre quel jeu, quand et combien de succès manquent.
- **Retour à 100 % :** vous choisissez si le mode Succès prend ces jeux tout de suite, attend quelques jours ou vous les laisse. Un bouton de la liste lui confie un jeu ou tous, après une question.
- **Corrigé :** le mode Succès ne regardait plus jamais un jeu terminé une fois, les succès ajoutés ensuite restaient donc verrouillés pour toujours.
- **Tout est réglable :** la fréquence, ce qui est signalé et à partir de combien de nouveaux succès, les jeux de la famille Steam, les messages sur le PC et le téléphone.
- **Android et iPhone :** la même liste avec les mêmes boutons, sur la page Succès et sur la première page dès qu'un jeu est ouvert.

## 100 % les plus rapides, recherche de guides et succès au fil du temps (1.6.5)

- **Quel jeu est presque terminé ?** *100 % les plus rapides …* dans l'aperçu et dans les statistiques classe tes jeux inachevés selon ce qui reste à faire, d'après les taux de déblocage mondiaux des succès qui te manquent. L'effort est un nombre de points pour comparer les jeux, pas un nombre d'heures.
- **Un guide pour chaque succès :** *Chercher un guide* ouvre une recherche sur ce succès précis, sur Steam, Google, DuckDuckGo, Bing, YouTube ou à ta propre adresse.
- **Succès au fil du temps :** un graphique en barres dans les statistiques montre tes déblocages par jour, semaine, mois ou année, avec le meilleur jour et les jours d'affilée. Avec une clé API, les dates viennent de Steam ; sans clé, des fichiers du client Steam sur ce PC. Toutes les options sont dans les réglages (`ach_fast_*`, `ach_guide_*`, `ach_chart_*`).

## Listes

Onglets **Tous / Ouverts / Terminés / Vérifiés / Ignorés**. *Vérifiés* = jeux où rien n'a pu être débloqué (ex. succès protégés par le serveur).

- **Réessayer les protégés :** les onglets Succès ont un nouveau bouton *🔁 Réessayer les protégés (n)*, comme *Réessayer les ignorés* dans Free Packages. Il renvoie chaque titre de *Vérifiés* vers *Ouverts*, et le prochain passage Succès le revérifie avec la liste actuelle de Steam. Les succès que Steam marque comme protégés (serveur uniquement) restent impossibles à débloquer par un outil – réessayer aide si un jeu a été mis à jour ou si quelque chose a échoué avant. (0.9.4) Depuis 0.9.6, le bouton *🔁 Réessayer ▾* n'apparaît que dans l'onglet *Vérifiés*, à l'écart et sans nombre ; son menu propose tous les titres protégés, un seul titre se réessaie par clic droit.
- **Pas de licence :** Après un week-end gratuit, un remboursement ou un prêt, le jeu reste dans la liste, mais Steam ne le lance plus. Ces jeux comptent comme vérifiés au lieu d'échouer à chaque session, et reviennent tout seuls dès que vous les possédez. (1.7.5)
- **La session continue :** Steam ne débloque pas les succès d’un DLC absent de ton compte, et le programme frappait pourtant à chaque porte. Il demande maintenant d’abord à Steam, les laisse de côté, coche le jeu dès que tout le reste est débloqué et donne sa place au suivant. Les succès archivés par le développeur sont aussi ignorés. (2.4.5)
- **« DLC manquants » :** un bouton au-dessus de la liste des succès montre chaque DLC concerné avec son jeu, le nombre de succès et le prix. Un DLC gratuit s’ouvre dans Steam d’un clic ; le programme n’achète et n’ajoute jamais rien tout seul. (2.4.5)
- **Revient tout seul :** dès que le DLC est sur le compte, 10 minutes après l’avoir ouvert dans Steam ou après 7 jours, le jeu est de nouveau ouvert. Tout se règle ou se désactive. (2.4.5)
- **Pas de pause après un refus :** si Steam refuse un succès, le programme n’attend plus avant le suivant. (2.4.5)
- **Numéros de ligne :** le numéro tout à gauche indique la place dans la liste telle qu'elle est affichée. C'est un simple repère pendant le défilement, il ne trie rien ; l'ordre vient du menu. Désactivable dans les réglages. (1.7.6)

## Succès protégés

Certains jeux gardent les succès sur leurs serveurs. Le programme lit le schéma de Steam (`appcache/stats/UserGameStatsSchema_<id>.bin`) et les ignore au lieu de réessayer sans fin. Les jeux refusés par Steam (ex. erreur d'init) sont ignorés pour la session en cours.

## Compteurs à l'avance

Avec une clé API vous voyez *débloqués / total* pour chaque jeu immédiatement, et les jeux à 100 % sont ignorés automatiquement. Sans clé, seuls les jeux déjà en cache Steam affichent des compteurs.

**Deux comptages de succès** (1.0.9) : *Toute la bibliothèque* compte chaque succès de chaque jeu possédé. *Comme le profil Steam* exclut les jeux marqués « Steam is learning about this game » dans le magasin – Steam ne les compte pas dans la vitrine de succès ni dans les jeux terminés. Chaque comptage s'active ou se désactive dans les Paramètres à côté de *Déblocage naturel*. La première vérification lit une page du magasin toutes les 2 secondes, puis est mémorisée (`profile_features_cache.json`). Les jeux sans page de magasin ne peuvent pas être vérifiés et sont comptés. Depuis la 1.1.3, les paramètres montrent où en est cette vérification (*x jeux sur y vérifiés*), et *Recommencer la vérification …* supprime entièrement le cache et vérifie de nouveau tous les jeux.

**Catalogue Steam complet** (1.1.9) : avec *Mettre en cache tout le catalogue Steam*, l'application vérifie non seulement votre bibliothèque mais chaque application de Steam – vos jeux d'abord, puis le reste. Les nouveaux jeux sont alors déjà connus à leur arrivée. *Mettre à jour le catalogue* ne demande que les applications nouvelles ou modifiées (aussi seul une fois par jour), *Reconstruire le catalogue …* supprime `steam_catalog.json` et `profile_features_cache.json` et repart de zéro. Le premier passage complet dure environ deux jours en arrière-plan. Nécessite la clé Web API et le SteamID64.

**Tout dans le catalogue** (1.2.0) : le catalogue conserve aussi les données du magasin de chaque application – type (jeu, démo, DLC, mod, logiciel, bande-son …), prix, réduction et présence de succès ou de cartes à échanger. Le nombre de succès et la vérification du profil ne sont demandés que pour les applications avec succès. *Statistiques du catalogue …* affiche les totaux.

**La vérification du profil Steam couvre de nouveau tout le catalogue (nombres d'abord, 429 ralentit)** (1.2.8): les jeux marqués *Succès Steam* dans la boutique sont vérifiés même si leur nombre exact est encore inconnu, et la vérification intègre tout le catalogue dès que les nombres sont là, sans attendre les détails de la boutique.

**Potentiel de succès** (1.2.0) : l'onglet Succès indique aussi combien de succès vous auriez si chaque free package était activé et chaque succès débloqué (*Potentiel …* : vos succès, les free packages que vous n'avez pas encore, leurs succès, le total, ce qui reste ouvert et les free packages avec le plus de succès). Les applications déjà possédées ne comptent qu'une fois.

**Tableau : ce qui est possible sur tout Steam** (2.2.1): **Tout en un coup d'œil :** un petit tableau dans l'onglet Succès a trois lignes : *Bibliothèque*, *Avec tous les paquets gratuits* et *Tous les jeux sur Steam*. Chacune montre les jeux, leurs succès, ce que tu as déjà et, sous *Compte pour Steam*, la part visible sur ton profil. Chaque ligne contient celle du dessus. **Pas de chiffres inventés :** la dernière ligne a besoin du catalogue Steam en cache ; d'ici là, elle le dit au lieu d'afficher zéro. Tant que des jeux ne sont pas vérifiés, *≥* signifie « au moins ». Les jeux qui ne sont plus en vente sont laissés de côté, et une note indique combien de succès cela représente. **Réglable :** le bouton *Tableau* le replie ; les colonnes, les jeux retirés de la vente et les démos se règlent dans les paramètres. Dans une fenêtre basse, la liste passe d'abord, un clic sur le bouton affiche quand même le tableau.

## Éditeur de statistiques et de succès (1.3.7)

Clic droit sur un jeu → *Modifier les statistiques (changer les valeurs) …* ouvre toutes les statistiques du jeu : nom, valeur actuelle, valeur par défaut et limites fixées par le jeu. Touchez une ligne, saisissez une nouvelle valeur (`1 000`, `1,5` et `1.5` fonctionnent) puis *Enregistrer*. Avant tout envoi à Steam, le programme vérifie les règles du jeu : sous le minimum, au-dessus du maximum ou plus bas qu'avant pour une statistique qui ne peut qu'augmenter est bloqué ; un saut plus grand que ce que le jeu autorise ou un très grand changement affiche un avertissement. 🔒 marque les statistiques protégées (seul le serveur du jeu peut les modifier), ⌀ les moyennes (lecture seule).

Avant chaque enregistrement, les anciennes valeurs vont dans `stats_backups/<AppID>/` du dossier de données ; *Sauvegarde …* les remet. *Tout réinitialiser …* (à activer d'abord dans les réglages) remet chaque statistique à zéro, et si on le souhaite chaque succès – Steam ne peut pas l'annuler. Toutes les options sont dans *Réglages → Éditeur de statistiques et de succès* ; voir la [référence des réglages](fr-Settings-Reference).

## Ensembles de succès avec objectifs (2.5.9)

- **Onglet « Ensembles » :** Clic droit sur un jeu → succès → « Ensembles ». Chaque mise à jour, DLC ou classe que Steam présente comme un ensemble a sa ligne avec une barre, ce qui reste et ce qui est hors de portée.
- **Un objectif par ensemble :** 50%, un nombre ou 0 pour ne pas y toucher. « Débloquer jusqu'à l'objectif » débloque exactement cela, par défaut les plus courants d'abord.
- **Le mode automatique le respecte :** Quand tous les ensembles sont à l'objectif, le jeu est coché et sa place passe au suivant. Un nouvel objectif le rouvre.
- **À la main aussi :** Les succès d'un DLC manquant et les succès archivés portent un 🧩 et sont ignorés lors du déblocage manuel, comme le faisait déjà le mode automatique.
- **Un résultat honnête :** Après l'enregistrement, le programme vérifie et dit combien de succès ont été ignorés, refusés ou annulés par Steam.
