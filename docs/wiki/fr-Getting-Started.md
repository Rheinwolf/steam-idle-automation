# Premiers pas

## Le premier lancement en 4 étapes

1. **Lancez Steam** et connectez-vous.
2. **Lancez Steam Idle Automation.** Votre compte est trouvé automatiquement (`loginusers.vdf`) et votre bibliothèque se charge depuis le cache local de Steam – sans clé API.
3. **Test :** cliquez **Test (2 min)**. Votre liste d'amis Steam doit afficher « Joue à Spacewar » (AppID 480, le jeu de test gratuit de Valve). Si oui, tout fonctionne.
4. **Démarrer :** choisissez ⏱ **Temps de jeu** ou 🏆 **Succès** et cliquez **▶ Démarrer**.

Vous pouvez fermer la fenêtre à tout moment. Les jeux en cours s'arrêtent proprement, et le prochain lancement reprend là où vous vous étiez arrêté.

## Assistant de configuration : les réglages les plus importants, étape par étape (2.9.1)

- **Au premier démarrage**, il pose une question à la fois, en neuf petites étapes : langue, compte Steam, temps de jeu, apparence, téléphone, IA, images et ce qui se passe à la fermeture de la fenêtre. De bonnes suggestions sont déjà choisies ou marquées « recommandé ».
- **Rien n'est obligatoire :** « Passer » le ferme à tout moment, et tout peut être modifié plus tard dans les paramètres. Ceux qui utilisent déjà le programme ne sont pas dérangés. Vous le retrouvez à tout moment dans les paramètres, sous « Général ».

## Les onglets

| Onglet | Contenu |
|---|---|
| 📊 Vue d'ensemble | listes Temps de jeu et Succès, progression, temps restant, démarrer/arrêter |
| 🎁 Free Packages | chercher et récupérer des paquets gratuits, liste de souhaits, clés |
| ⚙ Réglages | tout ce qui est réglable, plus des outils (sauvegardes, espace disque, collections …) |
| 📜 Journal | ce que fait le programme, fichier journal, limites du journal |

## Avec ou sans clé API ?

| | sans clé (local) | avec clé *(recommandé)* |
|---|---|---|
| Configuration | aucune | clé gratuite, 1 minute |
| Profil privé | fonctionne | *Détails des jeux* doivent être publics |
| Temps de jeu | ceux synchronisés sur ce PC | temps cloud exacts de tous les PC |
| Nombre de succès | seulement les jeux en cache Steam | chaque jeu, immédiatement |
| Idle / déblocage | identique | identique |

**Obtenir une clé :** ouvrez <https://steamcommunity.com/dev/apikey>, connectez-vous, saisissez `localhost` comme domaine, cochez la case, cliquez **Enregistrer**. Copiez la clé de 32 caractères dans *Réglages → Clé API*, cliquez **Enregistrer**. Votre SteamID64 à 17 chiffres se remplit tout seul.

> 🔐 Traitez la clé comme un mot de passe : jamais dans un chat ni sur une capture d'écran.

## Bons premiers réglages

- **Temps de jeu cible :** combien d'heures chaque jeu doit atteindre (ex. 26). Les jeux au-delà sont ignorés.
- **Jeux simultanés :** jusqu'à 30 (Steam en autorise 32 par compte ; le programme vous en laisse 2).
- **Liste d'exclusion :** laissez-y les jeux avec anti-triche.

Détails de chaque champ : [Référence des réglages](fr-Settings-Reference).

## Nœud vivant dans la vue d’ensemble (4.0.0)

- **Un regard suffit pour voir ce qui tourne :** chaque jeu en cours est un point lumineux qui voyage le long des fils d’acier, orange pour les heures, bleu pour les succès. Un point vert circule pendant l’ajout de paquets gratuits. Tant que quelque chose tourne, le nœud lui-même se balance dans l’espace ; sinon il reste immobile, en acier froid, et ne demande aucun calcul.
- **Les nouveautés en lumière :** chaque nouveau succès envoie un anneau de lumière bleu à travers tout le nœud, chaque nouveau paquet gratuit un anneau vert.
- **À vous de choisir :** dans les paramètres, sous « Style visuel », le nœud peut bouger, rester immobile ou être désactivé. Dans une petite fenêtre, il se place dans la tuile « En cours », et la liste ne perd aucune ligne.

## La nouvelle fenêtre est fluide (2.0.7)

- **Thèmes et pages :** un nouveau thème ne fige plus la fenêtre. Ce que vous voyez change aussitôt, le reste suit. Les pages et les menus s’ouvrent sans animation lente, et les grands groupes de réglages se construisent peu à peu.
- **Lumière tournante :** une comète lente glisse maintenant régulièrement au lieu d’avancer par à-coups.
- **Listes :** tous les jeux en cours sont en vert. Un clic dans le vide annule la sélection, et celle-ci reste sur son jeu quand la liste raccourcit ou s’allonge. Entrée ouvre le jeu sélectionné, le menu du jeu signale une licence manquante, et la copie d’un AppID est confirmée.
