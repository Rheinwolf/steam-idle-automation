# KI-assistenter (MCP) 🤖

Spør en KI om idlingen din i stedet for å klikke deg gjennom lister: *«Hvor langt er biblioteket mitt kommet?»*, *«Hvilke 10 spill er nærmest ferdige?»*, *«Hvorfor er Gratispakker på pause?»*, *«Hvordan virker prismålet?»* – og, hvis du tillater det, *«Stopp Spilletid»*.

Programmet snakker **MCP** (Model Context Protocol), den åpne standarden som Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio og mange flere forstår. Ett grensesnitt for hver KI – ingen av dem trenger sitt eget.

Tenk på MCP som en universell stikkontakt: programmet er kontakten, og hver KI-app har med seg det samme støpselet.

> Siden 1.1.0.

## Slå det på (2 klikk)

1. *Innstillinger → KI-assistenter (MCP) → Tillat KI-assistenter.*
2. Klikk **Koble til Claude** → **Åpne utvidelsen i Claude** og bekreft *Installer* i Claude. En annen KI-app: **Andre KI-apper…**, velg den og kopier teksten den viser.
3. Vinduet viser tre lamper; den tredje blir grønn så snart Claude har vært der. Spør Claude: *«Hvor langt er Steam-biblioteket mitt kommet?»*

La programmet kjøre: KI-en snakker med det mens det er åpent. Er det lukket, får KI-en et tydelig «start programmet, er du snill»-svar.

Siden 1.5.6 kobler Claude seg til gjennom sin egen lille utvidelse. Den starter eller låser aldri programmet, så den kan ikke blokkere en oppdatering. Den nyeste filen ligger i hver utgivelse (*Claude-utvidelsen*, `.mcpb`).

**En annen vei: som plugin (Claude Code, fanen Code):** i Claude: + → Plugins → Add marketplace, lim inn `Rheinwolf/steam-idle-automation`, og så Install. Eller i en terminal: `claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

### Statuslinje og `/sia-reload`

- **Statuslinje** (Claude Code og fanen *Code* i Claude-appen): over skrivefeltet leser du *Steam Idle Automation er lastet inn og kjører* og en liten oversikt, på språket til programmet. `/sia-bar` viser alle valg: kompakt eller full, hvilke tall, hvor ofte den ser etter, språk. Det vanlige chattevinduet i Claude kan ikke vise en slik linje.
- **`/sia-reload`** pinger programmet, og Claude forteller deg i sanntid, på språket ditt, hva som virker og hva som ikke gjør det. I den vanlige chatten spør du bare: *«Kontroller forbindelsen til Steam Idle Automation.»*
- **Oppdateringer:** pluginen og utvidelsen fortsetter å kjøre mens programmet er lukket eller oppdateres, og finner det igjen av seg selv. En Claude som aldri har hørt om programmet, får en kort profil av det, også mens det er lukket.

## Hvilken KI-app, hvilken vei?

| KI-app | Hvordan | Hvor |
|---|---|---|
| Claude Desktop | knappen *Koble til Claude* | utvidelse, ingenting å skrive |
| Claude Code | én linje i en terminal (`claude mcp add …`) | *Andre KI-apper…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | lim inn JSON i `mcp.json`/`settings.json` deres | *Andre KI-apper…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *Andre KI-apper…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *Andre KI-apper…* |
| apper som bare tar en adresse | `http://127.0.0.1:8766/mcp` + hodet `Authorization: Bearer <nøkkel>` | *Andre KI-apper… → Andre apper* |

Nettsteder i skyen (chatgpt.com, gemini.google.com) kan ikke nå PC-en din direkte. Bruk appene for PC eller kommandolinje ovenfor.

## Hva KI-en kan gjøre

**Alltid (bare lesing):** status for alle tre modusene med gjenværende tid · søk i de store listene (tusenvis av spill) etter navn, tilstand, fremdrift, timer eller åpne prestasjoner · statistikk for en liste · finn ett spill overalt · loggen (hemmeligheter filtrert bort) · hendelser (kjøring ferdig, mål nådd, pakker lagt til) · denne håndboken på 37 språk.

**Bare med *Tillat styring*:** start/stopp Spilletid, Prestasjoner og Gratispakker · last inn biblioteket på nytt · spill samtidig · start/stopp ett spill. Prestasjoner trenger i tillegg et *ja* fra deg i chatten: KI-en må spørre først.

## Sikkerhet

- **Av som standard.** Styring er en egen, andre bryter (spør én gang).
- Lytter **bare på 127.0.0.1** – ingenting på nettverket ditt eller internett kan nå den.
- Trenger sin **egen nøkkel** (ikke telefonkoden). 10 feil nøkler låser den i ett minutt. *Ny nøkkel* stenger ute apper som bruker adressen; apper koblet til gjennom `--mcp` leser nøkkelen fra programmet av seg selv.
- Gir aldri fra seg Steam Web API-nøkkelen, informasjonskapslene fra innloggingen, telefonkoden eller hemmeligheten dens. Logglinjer filtreres.
- Nettsider kan ikke misbruke den (forespørsler fra fremmed opphav avvises).

## For de nysgjerrige

| | |
|---|---|
| Endepunkt | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, svar i JSON), porten under *Innstillinger* |
| stdio | `SteamIdleAutomation.exe --mcp` (fra kildekoden: `python -m steam_idle.mcp_stdio`) |
| Verktøy | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · styring: `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Ressurser | `sia://status`, `sia://help/<lang>/<page>` |
| Ledetekster | `status_report`, `what_next` |
| Claude-plugin | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

Detaljer for utviklere: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
