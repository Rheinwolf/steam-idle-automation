# Installation

## 1. Choisir le bon fichier

Ouvrez [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) et téléchargez le fichier pour votre système (`X.Y.Z` est la version) :

| Système | Fichier | Ce que c'est |
|---|---|---|
| Windows – les deux programmes | `SteamIdleAutomation-vX.Y.Z-Windows-Setup.exe` | un installateur animé pour les deux programmes et les deux architectures (x64/ARM64), cochez ce que vous voulez |
| Linux – les deux programmes | `…-Linux-Setup.run` | un Setup pour les deux programmes : `sh <fichier>`, choisir Python, Flutter ou les deux ; indique installation ou mise à jour; animé, choisit x86_64 ou ARM64 tout seul |
| macOS – les deux programmes | `…-macOS-Setup.dmg` | les deux apps dans une image disque : glissez celle(s) voulue(s) dans *Applications* |
| Windows – Flutter | `…-Flutter-Dart-Setup.exe` / `…-Flutter-Dart-Portable.exe` | installateur / un seul fichier, sans installation |
| Windows – Python | `…-Python-Tkinter-Setup.exe` / `…-Python-Tkinter-Portable.exe` | installateur / un seul fichier, sans installation |
| Windows ARM64 (p. ex. Snapdragon) | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` | fenêtre native ARM64 ; la partie Steam tourne dans l'émulation x64 de Windows |
| macOS (Apple Silicon) | `…-Python-Tkinter-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` | glisser dans *Applications* / décompresser et lancer |
| Linux x86_64 / Steam Deck | `…-linux-amd64.deb`, `…-linux-x86_64.tar.gz`, `…-linux-x86_64-Portable.AppImage` | paquet / archive avec `install.sh` / un seul fichier |
| Linux arm64 | idem avec `arm64` | |
| Android | `…-Android.apk` | appli mobile, voir [Télécommande mobile](fr-Phone-Remote) |
| iPhone | `…-iOS-unsigned.ipa` | installer avec Sideloadly |
| Code source | `steam-idle-automation-….zip` | lancer avec `start.bat` / `./start.sh` |

**Setup ou Portable ?** Setup = installé comme tout programme, avec entrée dans le menu Démarrer et désinstallation. Portable = un fichier à poser n'importe où (clé USB aussi) ; supprimez-le et il a disparu.

## 2. Installer

- **Setup Windows :** double-cliquez, confirmez la question de Windows (UAC), cliquez *Suivant* jusqu'à *Terminer*. Un Setup plus récent met simplement le programme à jour : il saute les pages licence et dossier et n'affiche que *Conserver le raccourci du bureau* (cochée si le raccourci est sur le bureau – décochez pour le supprimer). Si le programme tourne, le Setup demande d'abord et le ferme (en douceur, de force après 6 secondes).
- **Setup Windows (animé) :** `…-Windows-Setup.exe` indique pour chaque programme s'il est installé à neuf ou mis à jour, ferme d'abord un programme en cours et copie avec une liste de fichiers en direct. Si l'animation ne peut pas démarrer (ou avec `/VERYSILENT`), l'assistant classique s'exécute. Tous les autres fichiers du tableau – Setups séparés, Portables, macOS, Linux – sont dans `…-All-Files.zip` sur la page de release.
- **Page de version plus claire (3.9.4) :** chaque plateforme a une ligne avec une case Setup et une case Portable. Nouveau : un `…-Portable.zip` par plateforme avec les deux programmes. Les fichiers Mac et iPhone suivent après la publication.
- **Setup Linux (.run) :** `sh SteamIdleAutomation-vX.Y.Z-Linux-Setup.run`. Depuis la 4.0.3, un seul fichier pour x86_64 et ARM64 avec la même fenêtre animée que sous Windows. Sans bureau, ou si la fenêtre ne peut pas s'ouvrir, un menu simple pose les questions (`--classic` l'utilise toujours). Il indique pour chaque programme installation ou mise à jour, demande le(s)quel(s) vous voulez (fenêtre ou menu texte), ferme d'abord un programme en cours et installe dans votre dossier personnel (pas de `sudo`). Sans questions : `--yes --all` (ou `--python` / `--flutter`).
- **Portable Windows :** double-cliquez le `.exe`. SmartScreen peut avertir (« éditeur inconnu ») – *Informations complémentaires → Exécuter quand même*.
- **macOS :** ouvrez le `.dmg`, glissez l'app dans *Applications*. Premier lancement : clic droit → **Ouvrir** (l'app n'est pas signée par Apple). Ou dans le Terminal : `xattr -cr /Applications/SteamIdleAutomation.app`.
- **Linux .deb :** `sudo apt install ./SteamIdleAutomation-….deb`
- **Linux .tar.gz :** décompressez, puis `./install.sh` (pas besoin de `sudo`).
- **Linux AppImage :** rendez le fichier exécutable avec `chmod +x` (ou *Propriétés → Autoriser l'exécution*), puis double-cliquez.

## 3. Ce qu'il vous faut en plus

- Le **client Steam**, lancé et connecté (pour le temps de jeu et les succès).
- Facultatif : une **clé Steam Web API** pour des temps de jeu cloud exacts – voir [Premiers pas](fr-Getting-Started).
- Le programme utilise **automatiquement** le `steamclient64.dll` de Steam (`steamclient.so` / `steamclient.dylib`) – aucun jeu n'a besoin d'être installé. Le `steam_api64.dll` d'un jeu n'est plus qu'une option de débogage dans les paramètres.

## Mises à jour

Chaque programme cherche une nouvelle version au démarrage (désactivable : `check_updates`). Il affiche d'abord les changements communs aux deux programmes, puis les siens, et ne télécharge que ses propres fichiers.

**Depuis 3.6.8 – mise à jour en quelques secondes, sans installateur :** une mise à jour trouvée est téléchargée en arrière-plan (`…-Update.zip`, réglage `update_mode`). Ensuite **⟳ Update now** apparaît ; un clic remplace les fichiers du programme et redémarre l'application en quelques secondes. Les jeux Temps de jeu et Succès en cours continuent et sont repris par la nouvelle version. Une copie portable passe dans un dossier `Steam Idle Automation (Python)` / `(Flutter)` à côté lors de sa première mise à jour.

**Depuis 3.9.3 – aussi pour une installation pour tous les utilisateurs (Program Files) :** Windows demande une fois si le programme peut apporter des modifications ; après *Oui*, la mise à jour se déroule de la même façon, sans Setup et sans arrêter les jeux. Une copie avec ses données juste à côté du programme et une copie lancée depuis les sources utilisent toujours le Setup ou la page de téléchargement.

**4.2.0 – Mises à jour automatiques, comme sur un téléphone:** **Trois niveaux :** désactivées, télécharger seulement et vous prévenir (comme avant), ou installer tout seul. Les jeux en cours continuent ; la fenêtre disparaît quelques secondes et revient au même endroit, ou reste cachée si elle l'était. **Le bon moment :** l'installation automatique attend que vous n'ayez pas utilisé le programme depuis un moment. Vous pouvez aussi choisir : personne devant le PC, aucun jeu en cours, seulement juste après le démarrage ou tout de suite, et seulement à certaines heures. Un avis avec *Plus tard* s'affiche avant, et une version qui a échoué n'est jamais réessayée toute seule. **Quand et à quelle fréquence chercher :** de chaque minute à tous les quelques mois, ou à une heure et un jour fixes. Avec des intervalles courts, seul le numéro de la dernière version est lu, pour ne pas atteindre la limite de GitHub. **Plus de question de Windows :** si le programme est installé pour tous les utilisateurs, vous pouvez autoriser les mises à jour une fois pour toutes dans les réglages. Une tâche du Planificateur de tâches Windows ne fait alors qu'une chose : télécharger la dernière version terminée de ce programme depuis GitHub, la vérifier et la mettre en place. Vous pouvez retirer l'autorisation à tout moment, et le programme lui-même tourne toujours sans droits d'administrateur. **Un dernier clic :** le passage à la 4.2.0 a encore besoin de vous. Toutes les options sont dans `config.json` (`update_mode`, `update_check_*`, `update_install_when` et d'autres).

**4.2.3 – Mises à jour automatiques et Free Packages:** **Free Packages ne bloque plus les mises à jour :** un Free Packages en cours comptait comme occupé même quand il attendait seulement la fin de la pause de Steam, ce qui dure souvent des heures. Une mise à jour automatique n'avait donc jamais son tour. Elle s'installe maintenant pendant cette pause ; si des paquets sont en train d'être récupérés, elle attend dix minutes au plus. **Il reprend là où il en était :** après la mise à jour, Free Packages continue tout seul, avec le reste de la pause et le nombre de paquets déjà récupérés.

**4.2.4 – Free Packages après une mise à jour:** **Continue aussi sans connexion enregistrée :** si l'option pour retenir la connexion Steam était désactivée, Free Packages pouvait rester arrêté après une mise à jour, car deux parties du programme lisaient la connexion dans le mini-navigateur au même moment et se gênaient. Désormais, l'une attend l'autre. **Un démarrage lent ne gêne plus :** l'application Flutter attend que la bibliothèque et la connexion soient là au lieu d'oublier Free Packages en silence.

**4.2.5 – Le temps de jeu n'est compté qu'une fois:** **Après une mise à jour :** les jeux qui continuent pendant une mise à jour affichent de nouveau les bonnes heures. Avant, le temps déjà joué pouvait être compté deux fois : un jeu affichait 29,5 heures alors qu'il n'en avait que 22. Les jeux se sont toujours arrêtés au bon moment, seul l'affichage était faux. Dans l'application Flutter, cela ne concernait que les jeux lancés à 0 heure. **Après un arrêt ou une pause :** une session n'est plus ajoutée à des heures que Steam a déjà mises à jour. Avant, ces jeux passaient pour terminés et étaient oubliés au démarrage suivant, jusqu'au redémarrage du programme.

**4.2.6 – Un seul endroit pour tous les dossiers :** **Chaque dossier à sa place :** paramètres et progression, caches, images du magasin, copies des sauvegardes, captures d'écran et journaux figurent dans une seule vue d'ensemble. Chacun peut avoir son propre emplacement, ou tout va dans un seul dossier. *Par défaut* ramène chacun d'eux à tout moment. **Copier, comparer, et seulement ensuite supprimer :** choisissez les nouveaux emplacements et confirmez. Le programme copie chaque fichier, compare la copie à l'original et ne supprime l'original qu'ensuite. En cas de problème, tout reste à sa place. Pour les paramètres et les caches, le programme redémarre une fois ; les jeux en cours continuent. **Prêt pour une réinstallation :** si le dossier choisi contient déjà des paramètres ou des caches du programme, il demande s'il faut les utiliser ou les mettre de côté. Des caches sur un autre lecteur restent ainsi utilisables après une réinstallation de Windows.

**4.2.9 – La fenêtre revient comme elle était:** **Après une mise à jour, fenêtre réduite :** si la fenêtre était réduite lorsqu'une mise à jour s'installait, elle revenait petite au lieu d'agrandie. Le programme retient maintenant son aspect d'avant la réduction. **Déplacée ou masquée :** une fenêtre agrandie déplacée vers un autre écran avec Win + Maj + flèche s'y ouvre la fois suivante, et une fenêtre masquée à côté de l'horloge garde sa dernière place.

**4.3.1 – Messages push vers le téléphone:** **Arrive même quand l'application est fermée :** un jeu a atteint son objectif, tout est terminé, quelque chose s'est arrêté, de nouveaux paquets gratuits ont été ajoutés. Le message vous parvient désormais aussi en déplacement, sans que l'application du téléphone tourne. **Comment ça marche :** Apple n'autorise pas le push pour les applications installées avec Sideloadly, c'est donc l'application gratuite *ntfy* (iPhone et Android) qui reçoit les messages. Activez, saisissez une fois le canal privé dans ntfy, envoyez un test. **Alarme quand le PC ne répond plus :** si le PC se bloque ou perd le courant ou Internet, le téléphone sonne après 30 minutes (réglable). L'alarme attend sur le serveur, et le PC la repousse sans cesse tant qu'il est en vie. **Depuis le téléphone aussi :** les applications mobiles ont une nouvelle section qui active le push, affiche et copie le canal et envoie un test. **À vous de choisir :** désactivé par défaut, car les messages passent par le serveur ntfy. Ce qui est signalé, les heures calmes, le regroupement, l'importance, une limite par jour, votre propre serveur et d'autres points sont réglables, aussi en mode serveur sans fenêtre.

**4.1.6 – Le Setup met à jour pendant que les jeux tournent:** **Les jeux continuent :** vous pouvez lancer un nouveau Setup Windows ou Linux pendant que des jeux tournent. Le programme cède ses jeux et ne ferme que sa fenêtre, le Setup remplace les fichiers, puis le programme revient tout seul dans la nouvelle version et reprend les jeux. **Retour sûr :** si le programme ne répond pas ou si deux fenêtres sont ouvertes, le Setup demande et ferme d'abord le programme, comme avant. Si le Setup est annulé ou plante, le programme revient quand même. **À partir de la prochaine mise à jour :** le programme en cours doit être en version 4.1.6 ou plus récente. Le passage à la 4.1.6 par le Setup le ferme une dernière fois.

**4.1.4 – Fenêtre de mise à jour avec tout le journal des modifications:** Plus de mise à jour vide : une nouvelle version est sur GitHub 10 à 30 minutes avant ses fichiers Windows. Pendant ce temps, le programme ne pouvait proposer que la page de téléchargement. Il prend maintenant la dernière version terminée, indique qu’une plus récente est en préparation et revérifie tout seul. Grande fenêtre avec toutes les versions : d’abord toutes les versions depuis la vôtre, puis les plus anciennes, avec une recherche. Elle s’ouvre aussi sans mise à jour (Paramètres, « Journal des modifications »). Dans votre langue : le texte vient des journaux traduits sur GitHub, en anglais là où une traduction manque. Il est gardé dans le dossier de cache et reste lisible hors ligne.

## Désinstaller

Windows : *Paramètres → Applications → Steam Idle Automation (…) → Désinstaller*. Vos réglages et votre progression dans `Documents/Steam Idle Automation` restent ; supprimez ce dossier à la main pour tout effacer.
