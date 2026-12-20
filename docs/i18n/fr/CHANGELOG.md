# Journal des modifications

> 🌍 [English](../../../CHANGELOG.md) · Français

Les changements qui concernent les deux programmes sont listés ici **une seule fois**, du plus récent au plus ancien. Les deux journaux des programmes ne listent que ce qui a changé dans ce programme seul.

Steam Idle Automation se compose de deux programmes indépendants, chacun avec son propre journal :

- 🐍 [Steam Idle Automation (Python/Tkinter)](CHANGELOG-Python.md)
- 🎯 [Steam Idle Automation (Flutter/Dart)](CHANGELOG-Flutter.md)

## [3.6.4] – 2026-12-20

### Modifié – Un seul journal commun
- Les changements qui concernent les deux programmes sont désormais écrits **une seule fois** dans `CHANGELOG.md` et en tête des notes de version (*Nouveautés dans les deux programmes*). Les journaux Python et Flutter ne listent que leurs propres changements, sinon *Aucun changement propre*.

## [3.6.3] – 2026-12-20

### Ajouté – Le catalogue indexe tout Steam, avec une fenêtre de statistiques
- **Chaque application, chaque type :** le catalogue Steam liste désormais jeux, démos, DLC, mods, logiciels, bandes-son, vidéos et matériel et conserve les données du magasin de chacun – type, gratuit ou non, prix, réduction, paquet, jeu de base, démo, succès et cartes à échanger (`IStoreBrowseService/GetItems`, sans clé, 200 applications par requête). Les données de plus d'un jour sont rechargées ; les démos trouvées sur la page d'un jeu sont ajoutées au catalogue.
- **Succès :** le nombre de succès et la vérification du profil Steam ne sont demandés que pour les applications qui ont vraiment des succès, le passage complet est donc bien plus court.
- **Free Packages** lit d'abord le jeu de base et le test payant/gratuit dans le catalogue et ajoute à sa liste les candidats gratuits du catalogue que vous ne possédez pas encore (0 € avec un paquet, free to play).
- **Statistiques du catalogue … :** une nouvelle fenêtre montre combien d'applications de chaque type compte Steam, combien sont gratuites en ce moment, free to play, offertes (100 % de réduction) ou en promotion, combien ont des succès et des cartes, combien vous en possédez et où en est la vérification du profil.
- **Potentiel de succès :** l'onglet Succès indique aussi combien de succès vous auriez si chaque free package était activé et chaque succès débloqué (*Potentiel …* : vos succès, les free packages que vous n'avez pas encore, leurs succès, le total, ce qui reste ouvert et les free packages avec le plus de succès). Les applications déjà possédées ne comptent qu'une fois.
- **Tests :** +6 Python (`tests/test_catalog.py`, `tests/test_ach_potential.py`), +2 Flutter (`test/catalog_test.dart`, `test/ach_potential_test.dart`)
