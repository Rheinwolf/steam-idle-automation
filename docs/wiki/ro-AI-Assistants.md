# Asistenți AI (MCP) 🤖

Întreabă un AI despre idle-ul tău în loc să dai clic prin liste: *„Cât de departe este biblioteca mea?”*, *„Care 10 jocuri sunt cel mai aproape de final?”*, *„De ce sunt Pachetele gratuite în pauză?”*, *„Cum funcționează ținta de preț?”* – și, dacă îi permiți, *„Oprește Timp de joc”*.

Programul vorbește **MCP** (Model Context Protocol), standardul deschis pe care îl înțeleg Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio și multe altele. O singură interfață pentru orice AI – niciunul nu are nevoie de una a lui.

Gândește-te la MCP ca la o priză universală: programul este priza, iar fiecare aplicație AI vine cu același ștecher.

> Din 1.1.0.

## Pornește-l (2 clicuri)

1. *Setări → Asistenți AI (MCP) → Permite asistenți AI.*
2. Dă clic pe **Conectează Claude** → **Deschide extensia în Claude** și confirmă *Instalează* în Claude. Altă aplicație AI: **Alte aplicații AI…**, alege-o și copiază textul pe care îl arată.
3. Fereastra arată trei beculețe; al treilea devine verde de îndată ce Claude a fost acolo. Întreabă-l pe Claude: *„Cât de departe este biblioteca mea Steam?”*

Lasă programul să ruleze: AI-ul vorbește cu el cât timp este deschis. Dacă este închis, AI-ul primește răspunsul clar „pornește programul, te rog”.

Din 1.5.6, Claude se conectează prin propria lui extensie mică. Ea nu pornește și nu blochează niciodată programul, așa că nu poate încurca o actualizare. Cel mai nou fișier este în fiecare lansare (*Claude extension*, `.mcpb`).

**Altă cale: ca plugin (Claude Code, fila Code):** în Claude: + → Plugins → Add marketplace, lipește `Rheinwolf/steam-idle-automation`, apoi Install. Sau într-un terminal: `claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

### Rândul de stare și `/sia-reload`

- **Rândul de stare** (Claude Code și fila *Code* din aplicația Claude): deasupra locului unde scrii citești *Steam Idle Automation încărcat și pornit* și o mică prezentare, în limba programului. `/sia-bar` listează toate opțiunile: compact sau complet, ce numere, cât de des se uită, limba. Fereastra obișnuită de chat Claude nu poate arăta un asemenea rând.
- **`/sia-reload`** dă un ping programului, iar Claude îți spune live, în limba ta, ce funcționează și ce nu. În chatul obișnuit întreabă pur și simplu: *„Verifică legătura cu Steam Idle Automation.”*
- **Actualizări:** pluginul și extensia rulează mai departe cât timp programul este închis sau se actualizează și îl regăsesc singure. Un Claude care nu a auzit niciodată de program primește o scurtă prezentare a lui, chiar și când este închis.

## Ce aplicație AI, pe ce cale?

| Aplicație AI | Cum | De unde |
|---|---|---|
| Claude Desktop | butonul *Conectează Claude* | extensie, nimic de scris |
| Claude Code | un rând într-un terminal (`claude mcp add …`) | *Alte aplicații AI…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | lipește JSON în `mcp.json`/`settings.json` al lor | *Alte aplicații AI…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *Alte aplicații AI…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *Alte aplicații AI…* |
| aplicații care primesc doar un URL | `http://127.0.0.1:8766/mcp` + antetul `Authorization: Bearer <key>` | *Alte aplicații AI… → Alte aplicații* |

Site-urile din cloud (chatgpt.com, gemini.google.com) nu pot ajunge direct la PC-ul tău. Folosește aplicațiile pentru PC sau din linia de comandă de mai sus.

## Ce poate face AI-ul

**Mereu (doar citire):** starea tuturor celor trei moduri cu timpul rămas · căutare în listele mari (mii de jocuri) după nume, stare, progres, ore sau realizări rămase · statistica unei liste · găsirea unui joc peste tot · jurnalul (secretele filtrate) · evenimente (rulare terminată, țintă atinsă, pachete adăugate) · acest manual în 33 de limbi.

**Doar cu *Permite controlul*:** pornește/oprește Timp de joc, Realizări și Pachete gratuite · reîncarcă biblioteca · jocuri simultane · pornește/oprește un singur joc. Realizările cer în plus un *da* de la tine în chat: AI-ul trebuie să întrebe întâi.

## Securitate

- **Oprit implicit.** Controlul este un al doilea comutator, separat (întreabă o dată).
- Ascultă **doar pe 127.0.0.1** – nimic din rețeaua ta sau de pe internet nu ajunge la el.
- Are nevoie de **propria cheie** (nu codul telefonului). 10 chei greșite îl blochează un minut. *Cheie nouă* deconectează aplicațiile care folosesc URL-ul; cele legate prin `--mcp` citesc singure cheia din program.
- Nu dă niciodată cheia Steam Web API, cookie-urile de autentificare, codul telefonului sau secretul lui. Rândurile din jurnal sunt filtrate.
- Paginile web nu îl pot folosi abuziv (cererile din origini străine sunt refuzate).

## Pentru curioși

| | |
|---|---|
| Punct de acces | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, răspunsuri JSON), portul în *Setări* |
| stdio | `SteamIdleAutomation.exe --mcp` (din sursă: `python -m steam_idle.mcp_stdio`) |
| Instrumente | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · control: `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Resurse | `sia://status`, `sia://help/<lang>/<page>` |
| Prompturi | `status_report`, `what_next` |
| Plugin Claude | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

Detalii pentru dezvoltatori: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
