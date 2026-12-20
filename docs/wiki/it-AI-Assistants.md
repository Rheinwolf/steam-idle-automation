# Assistenti IA (MCP) 🤖

Chiedi a un'IA invece di scorrere liste: *«A che punto è la mia libreria?»*, *«Quali 10 giochi sono quasi finiti?»*, *«Perché Free Packages è in pausa?»*, *«Come funziona l'obiettivo di prezzo?»* – e, se lo permetti, *«Ferma il tempo di gioco»*.

Il programma parla **MCP** (Model Context Protocol), lo standard aperto che capiscono Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio e molti altri. Un'unica interfaccia per ogni IA – nessuna ne ha bisogno di una propria.

Pensa a MCP come a una presa universale: il programma è la presa, ogni app di IA porta la stessa spina.

> Edizione Python (dalla 3.5.3). L'edizione Flutter seguirà.

## Attivarlo (2 clic)

1. *Impostazioni → Assistenti IA (MCP) → Consenti assistenti IA.*
2. Clicca **Collega Claude Desktop** – oppure **Altre app IA…**, scegli la tua app e copia il testo mostrato.
3. Chiudi completamente l'app di IA e riaprila. Chiedi: *«A che punto è Steam Idle Automation?»*

Lascia il programma aperto: l'IA gli parla finché è in esecuzione. Se è chiuso, l'IA riceve una risposta chiara «avvia il programma».

Dalla 3.5.4 il pulsante trova anche le versioni recenti di Claude Desktop, che tengono le impostazioni in `%LOCALAPPDATA%\Claude-Data\claude_<id>\` invece che in `%APPDATA%\Claude\`.

## Quale app, quale via?

| App IA | Come | Dove |
|---|---|---|
| Claude Desktop | pulsante *Collega Claude Desktop* | scritto per te |
| Claude Code | una riga in un terminale (`claude mcp add …`) | *Altre app IA…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | incolla il JSON nel loro `mcp.json`/`settings.json` | *Altre app IA…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *Altre app IA…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *Altre app IA…* |
| app che accettano solo un URL | `http://127.0.0.1:8766/mcp` + header `Authorization: Bearer <key>` | *Altre app IA…* |

I siti nel cloud (chatgpt.com, gemini.google.com) non possono raggiungere direttamente il tuo PC. Usa le app desktop o da riga di comando qui sopra.

## Cosa può fare l'IA

**Sempre (sola lettura):** stato delle tre modalità con tempo residuo · ricerca nelle grandi liste (migliaia di giochi) per nome, stato, avanzamento, ore o obiettivi mancanti · statistiche di una lista · trovare un gioco ovunque · il registro (segreti filtrati) · eventi (ciclo finito, obiettivo raggiunto, pacchetti aggiunti) · questo manuale in 17 lingue.

**Solo con *Consenti controllo*:** avviare/fermare Tempo di gioco, Obiettivi e Free Packages · ricaricare la libreria · giochi in contemporanea · avviare/fermare un gioco. Gli obiettivi richiedono inoltre il tuo *sì* in chat: l'IA deve chiedere prima.

## Sicurezza

- **Disattivato di default.** Il controllo è un secondo interruttore separato (chiede conferma).
- Ascolta **solo su 127.0.0.1** – niente nella tua rete o su Internet può raggiungerlo.
- Richiede una **propria chiave** (non il codice del telefono). 10 chiavi errate lo bloccano per un minuto. *Nuova chiave* scollega le app che usano l'URL; quelle collegate via `--mcp` leggono la chiave da sole.
- Non consegna mai la chiave Steam Web API, i cookie di accesso, il codice del telefono o il suo segreto. Le righe del registro vengono filtrate.
- Le pagine web non possono abusarne (le richieste da origini estranee vengono rifiutate).

## Per i curiosi

| | |
|---|---|
| Endpoint | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, JSON) |
| stdio | `SteamIdleAutomation.exe --mcp` (`python -m steam_idle.mcp_stdio`) |
| Tools | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Resources | `sia://status`, `sia://help/<lang>/<page>` |
| Prompts | `status_report`, `what_next` |
| Claude skill | `integrations/claude-skill/` |

Dettagli per sviluppatori: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
