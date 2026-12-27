# Ligne de commande et mode serveur ⌨️

Démarre, arrête et surveille tout en tapant des commandes, ou laisse le programme tourner sans fenêtre, par exemple sur un serveur à la maison. Steam doit y tourner et être connecté. Seuls cet ordinateur et ton compte utilisateur peuvent s'en servir.

Voyez la fenêtre comme le tableau de bord d'une voiture. La ligne de commande est la clé à distance, et le mode serveur est le même moteur sans tableau de bord.

> Programme Python uniquement (depuis 1.5.5), Windows, macOS et Linux. Les réglages et la progression sont les mêmes que dans la fenêtre.

## Où se trouve la commande ?

*Paramètres → Ligne de commande et mode serveur* affiche la ligne exacte pour votre ordinateur. En général :

| | Commande |
|---|---|
| Windows (dans le dossier du programme) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (depuis le code source) | `python -m steam_idle.cli status` |

## Commandes

| Commande | Ce qu'elle fait |
|---|---|
| `steam-idle status` | montre ce qui tourne, où cela en est et quand ce sera fini |
| `steam-idle start playtime` | lance le temps de jeu |
| `steam-idle start achievements --yes` | lance le déblocage des succès, seulement avec `--yes` |
| `steam-idle stop` | arrête une fonction ou tout |
| `steam-idle game 220` | lance un seul jeu, ou l'arrête s'il tourne |
| `steam-idle slots 10` | fait tourner 10 jeux en même temps |
| `steam-idle list` | liste les jeux ; aussi `running`, `open`, `done`, `checked` |
| `steam-idle log` | montre les dernières lignes du journal |
| `steam-idle remote on` | active la télécommande du téléphone, montre l'adresse, le code et le QR code |
| `steam-idle relay show` | télécommande en déplacement : aussi `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | QR code qui associe un téléphone de n'importe où (`--no-qr` : seulement le lien) |
| `steam-idle notify-test` | message de test vers Discord, Telegram, Home Assistant ou votre propre adresse (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | liste les téléphones associés ; aussi `role`, `rename` et `remove` pour un seul |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | liste les réglages ou en modifie un |
| `steam-idle check` | vérifie Steam, la connexion et le dossier de données |
| `steam-idle quit` | termine le mode serveur et ferme proprement ses jeux |

`--json` donne la réponse pour les scripts, `--help` explique chaque commande.

## Codes de retour pour les scripts

| Code | Signification |
|---|---|
| 0 | terminé |
| 1 | refusé, ou une erreur s'est produite |
| 2 | commande incorrecte |
| 3 | ni la fenêtre ni le mode serveur ne tournent |
| 4 | Steam est absent ou personne n'est connecté |
| 5 | le programme tourne déjà |

## Mode serveur : sans aucune fenêtre

Steam doit être ouvert et connecté sur cet ordinateur. Ensuite :

```bash
steam-idle serve playtime
```

Tout le reste vient des réglages ; `steam-idle serve --help` liste les options pour une seule exécution. Si Steam se ferme ou se déconnecte, le serveur se met en pause puis reprend tout seul. *Ctrl+C* ou `steam-idle quit` l'arrête proprement.

`steam-idle serve playtime --playlist "Name"` lance une playlist par son nom. `paid` ne prend que les jeux payants, `library` toute la bibliothèque. (2.0.8) `free` ne prend que les jeux gratuits, `free-first` et `paid-first` un type après l'autre. `touch` lance chaque jeu quelques minutes. (3.0.3)

Démarrage automatique sous Linux : enregistrez ceci dans `~/.config/systemd/user/steam-idle.service`, puis lancez `systemctl --user enable --now steam-idle`.

```ini
[Unit]
Description=Steam Idle Automation

[Service]
ExecStart=%h/.local/bin/steam-idle serve playtime
Restart=on-failure
TimeoutStopSec=60

[Install]
WantedBy=default.target
```

## Docker 🐳

1. Téléchargez [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) et démarrez avec `docker compose up -d`.
2. `docker compose logs` affiche le mot de passe de la fenêtre du navigateur.
3. Ouvrez `http://localhost:6080/vnc.html`, acceptez l'installation de Steam et connectez-vous vous-même, avec « Se souvenir de moi ». Le programme ne fait jamais ces étapes à votre place et ne voit jamais votre mot de passe.
4. Ensuite, tout fonctionne seul. Pour regarder : `docker compose exec steam-idle steam-idle status`.
5. Mise à jour : `docker compose pull && docker compose up -d`. Steam, la connexion et la progression restent dans le volume.

## Ce qui ne marche pas

- **Pas testé avec un vrai compte :** le démarrage, la fenêtre Steam, la page de connexion et l'arrêt propre sont testés dans le conteneur. La connexion et le temps de jeu ne le sont pas, car la machine de test des développeurs n'a pas de compte Steam.
- Sans Steam, rien ne marche : Steam doit tourner et être connecté, sur un serveur aussi. Parfois Steam demande une nouvelle connexion ; refaites alors l'étape 3.
- Les Free Packages et les cartes ont besoin de la fenêtre, car ils utilisent une connexion dans le navigateur.
- L'image demande un processeur x86-64. Un Raspberry Pi ne peut pas la faire tourner.
- Steam construit son propre bac à sable, le conteneur a donc besoin de `seccomp=unconfined` (sur Ubuntu 24.04 aussi `apparmor=unconfined`). Les murs du conteneur en deviennent un peu plus minces.

## Sécurité

- Seuls cet ordinateur et votre compte utilisateur peuvent utiliser la ligne de commande.
- Le déblocage des succès exige `--yes` à chaque fois et peut être totalement interdit dans les réglages.
- N'ouvrez jamais le port 6080 à Internet : qui entre se retrouve devant votre compte Steam. Depuis un autre ordinateur, utilisez `ssh -L 6080:localhost:6080 user@server`.
- Les clés et mots de passe ne sont jamais affichés. Saisissez-les avec `steam-idle config set KEY --stdin`, ils ne restent alors pas dans l'historique des commandes.
