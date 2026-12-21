# Assistants IA (MCP) 🤖

Interrogez une IA au lieu de parcourir des listes : *« Où en est ma bibliothèque ? »*, *« Quels sont les 10 jeux presque terminés ? »*, *« Pourquoi Free Packages est-il en pause ? »*, *« Comment marche l'objectif de prix ? »* – et, si vous l'autorisez, *« Arrête le temps de jeu »*.

Le programme parle **MCP** (Model Context Protocol), le standard ouvert que comprennent Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio et bien d'autres. Une seule interface pour toutes les IA – aucune n'a besoin de la sienne.

Voyez MCP comme une prise universelle : le programme est la prise, chaque application d'IA apporte la même fiche.

> Dans les deux programmes : Python depuis 3.5.3, Flutter depuis 3.9.9.

## Activer (2 clics)

1. *Paramètres → Assistants IA (MCP) → Autoriser les assistants IA.*
2. Clique sur **Connecter Claude** → **Ouvrir l'extension dans Claude** et confirme *Installer* dans Claude. Autre app d'IA : **Autres apps d'IA…**, choisis-la et copie le texte affiché.
3. La fenêtre montre trois voyants ; le troisième passe au vert dès que Claude est venu. Demande à Claude : *« Où en est ma bibliothèque Steam ? »*

Laissez le programme ouvert : l'IA lui parle tant qu'il tourne. S'il est fermé, l'IA reçoit une réponse claire « veuillez démarrer le programme ».

Depuis 3.9.9, Claude se connecte par sa propre petite extension. Elle ne démarre ni ne bloque jamais le programme et ne peut donc pas gêner une mise à jour. Le fichier le plus récent est dans chaque version (*Claude extension*, `.mcpb`).

**Autre méthode : comme plugin (Claude Code, onglet Code):** Dans Claude : + → Plugins → Ajouter une marketplace, colle `Rheinwolf/steam-idle-automation`, puis Installer. Ou dans un terminal : `claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

### Ligne d'état et `/sia-reload`

- **Ligne d'état** (Claude Code et l'onglet *Code* de l'app Claude) : au-dessus de la saisie, tu lis *Steam Idle Automation chargé et actif* et un petit aperçu, dans la langue du programme. `/sia-bar` affiche toutes les options : compact ou complet, quels chiffres, fréquence, langue. La fenêtre de chat normale de Claude ne peut pas afficher une telle ligne.
- **`/sia-reload`** contacte le programme, et Claude te dit en direct, dans ta langue, ce qui marche et ce qui ne marche pas. Dans le chat normal, demande simplement : *« Vérifie la connexion à Steam Idle Automation. »*
- **Mises à jour :** le plugin et l'extension continuent de tourner pendant que le programme est fermé ou mis à jour, puis le retrouvent tout seuls. Un Claude qui ne connaît pas le programme en reçoit une courte présentation, même s'il est fermé.

## Quelle appli, quelle méthode ?

| Appli IA | Comment | Où |
|---|---|---|
| Claude Desktop | bouton *Connecter Claude* | extension, rien à taper |
| Claude Code | une ligne dans un terminal (`claude mcp add …`) | *Autres applis IA…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | coller le JSON dans leur `mcp.json`/`settings.json` | *Autres applis IA…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *Autres applis IA…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *Autres applis IA…* |
| applis qui n'acceptent qu'une URL | `http://127.0.0.1:8766/mcp` + header `Authorization: Bearer <key>` | *Autres applis IA…* |

Les sites dans le cloud (chatgpt.com, gemini.google.com) ne peuvent pas joindre votre PC directement. Utilisez les applis de bureau ou en ligne de commande ci-dessus.

## Ce que l'IA peut faire

**Toujours (lecture seule) :** état des trois modes avec temps restant · recherche dans les grandes listes (des milliers de jeux) par nom, état, progression, heures ou succès restants · statistiques d'une liste · trouver un jeu partout · le journal (secrets filtrés) · les événements (fin d'un cycle, objectif atteint, paquets ajoutés) · ce manuel en 17 langues.

**Seulement avec *Autoriser le contrôle* :** démarrer/arrêter Temps de jeu, Succès et Free Packages · recharger la bibliothèque · jeux en parallèle · démarrer/arrêter un jeu. Les succès demandent en plus votre *oui* dans le chat : l'IA doit d'abord demander.

## Sécurité

- **Désactivé par défaut.** Le contrôle est un second interrupteur séparé (demande une confirmation).
- N'écoute que sur **127.0.0.1** – rien sur votre réseau ni sur Internet ne peut l'atteindre.
- Exige sa **propre clé** (pas le code du téléphone). 10 clés erronées le bloquent une minute. *Nouvelle clé* coupe les applis qui utilisent l'URL ; celles connectées via `--mcp` lisent la clé elles-mêmes.
- Ne divulgue jamais la clé Steam Web API, les cookies de connexion, le code du téléphone ni son secret. Les lignes du journal sont filtrées.
- Les pages web ne peuvent pas en abuser (les requêtes d'origine étrangère sont refusées).

## Pour les curieux

| | |
|---|---|
| Endpoint | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, JSON) |
| stdio | `SteamIdleAutomation.exe --mcp` (`python -m steam_idle.mcp_stdio`) |
| Tools | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Resources | `sia://status`, `sia://help/<lang>/<page>` |
| Prompts | `status_report`, `what_next` |
| Claude plugin | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

Détails pour les développeurs: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
