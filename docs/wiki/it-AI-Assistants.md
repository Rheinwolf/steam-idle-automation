# Assistenti IA (MCP) 🤖

Chiedi a un'IA invece di scorrere liste: *«A che punto è la mia libreria?»*, *«Quali 10 giochi sono quasi finiti?»*, *«Perché Free Packages è in pausa?»*, *«Come funziona l'obiettivo di prezzo?»* – e, se lo permetti, *«Ferma il tempo di gioco»*.

Il programma parla **MCP** (Model Context Protocol), lo standard aperto che capiscono Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio e molti altri. Un'unica interfaccia per ogni IA – nessuna ne ha bisogno di una propria.

Pensa a MCP come a una presa universale: il programma è la presa, ogni app di IA porta la stessa spina.

> In entrambi i programmi: Python dalla 3.5.3, Flutter dalla 3.9.9.

## Attivarlo (2 clic)

1. *Impostazioni → Assistenti IA (MCP) → Consenti assistenti IA.*
2. Fai clic su **Connetti Claude** → **Apri l'estensione in Claude** e conferma *Installa* in Claude. Altra app di IA: **Altre app di IA…**, sceglila e copia il testo mostrato.
3. La finestra mostra tre spie; la terza diventa verde appena Claude è passato. Chiedi a Claude: *«A che punto è la mia libreria di Steam?»*

Lascia il programma aperto: l'IA gli parla finché è in esecuzione. Se è chiuso, l'IA riceve una risposta chiara «avvia il programma».

Dalla 3.9.9 Claude si connette con una sua piccola estensione. Non avvia né blocca mai il programma, quindi non può ostacolare un aggiornamento. Il file più recente è in ogni versione (*Claude extension*, `.mcpb`).

**Un altro modo: come plugin (Claude Code, scheda Code):** In Claude: + → Plugin → Aggiungi marketplace, incolla `Rheinwolf/steam-idle-automation`, poi Installa. Oppure in un terminale: `claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

### Riga di stato e `/sia-reload`

- **Riga di stato** (Claude Code e la scheda *Code* dell'app Claude): sopra il campo di testo leggi *Steam Idle Automation caricato e attivo* e un piccolo riepilogo, nella lingua del programma. `/sia-bar` mostra tutte le opzioni: compatta o completa, quali numeri, ogni quanto controlla, lingua. La normale finestra di chat di Claude non può mostrare questa riga.
- **`/sia-reload`** contatta il programma e Claude ti dice in diretta, nella tua lingua, che cosa funziona e che cosa no. Nella chat normale basta chiedere: *«Controlla la connessione a Steam Idle Automation.»*
- **Aggiornamenti:** plugin ed estensione restano attivi mentre il programma è chiuso o viene aggiornato e poi lo ritrovano da soli. Un Claude che non ha mai sentito parlare del programma ne riceve una breve presentazione, anche se è chiuso.

## Quale app, quale via?

| App IA | Come | Dove |
|---|---|---|
| Claude Desktop | pulsante *Connetti Claude* | estensione, niente da digitare |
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
| Claude plugin | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

Dettagli per sviluppatori: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
