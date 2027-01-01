# AI-assistenter (MCP) 🤖

Spørg en AI om din idling i stedet for at klikke dig gennem lister: *»Hvor langt er mit bibliotek?«*, *»Hvilke 10 spil er tættest på at være færdige?«*, *»Hvorfor holder Gratispakker pause?«*, *»Hvordan virker prismålet?«* – og, hvis du tillader det, *»Stop Spilletid«*.

Programmet taler **MCP** (Model Context Protocol), den åbne standard, som Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio og mange flere forstår. Én grænseflade til enhver AI – ingen af dem har brug for sin egen.

Tænk på MCP som en universel stikkontakt: Programmet er kontakten, og hver AI-app har det samme stik med.

> Siden 1.1.0.

## Slå det til (2 klik)

1. *Indstillinger → AI-assistenter (MCP) → Tillad AI-assistenter.*
2. Klik på **Forbind Claude** → **Åbn udvidelsen i Claude**, og bekræft *Installer* i Claude. En anden AI-app: **Andre AI-apps…**, vælg den, og kopiér den tekst, den viser.
3. Vinduet viser tre lamper; den tredje bliver grøn, så snart Claude har været der. Spørg Claude: *»Hvor langt er mit Steam-bibliotek?«*

Lad programmet køre: AI'en taler med det, mens det er åbent. Er det lukket, får AI'en et tydeligt svar om at starte programmet først.

Siden 1.5.6 forbinder Claude via sin egen lille udvidelse. Den starter eller låser aldrig programmet, så den kan ikke blokere en opdatering. Den nyeste fil er i hver udgivelse (*Claude-udvidelse*, `.mcpb`).

**En anden vej: som plugin (Claude Code, fanen Kode):** I Claude: + → Plugins → Add marketplace, indsæt `Rheinwolf/steam-idle-automation`, og vælg så Install. Eller i en terminal: `claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

### Statuslinje og `/sia-reload`

- **Statuslinje** (Claude Code og fanen *Kode* i Claude-appen): Over indtastningsfeltet læser du *Steam Idle Automation er indlæst og kører* og en lille oversigt på programmets sprog. `/sia-bar` viser alle valgmuligheder: kompakt eller fuld, hvilke tal, hvor ofte den kigger, sprog. Claudes almindelige chatvindue kan ikke vise sådan en linje.
- **`/sia-reload`** sender et ping til programmet, og Claude fortæller dig live, på dit sprog, hvad der virker, og hvad der ikke gør. I den almindelige chat spørger du bare: *»Tjek forbindelsen til Steam Idle Automation.«*
- **Opdateringer:** Plugin og udvidelse kører videre, mens programmet er lukket eller bliver opdateret, og finder det selv igen. En Claude, der aldrig har hørt om programmet, får en kort profil af det, også mens det er lukket.

## Hvilken AI-app, hvilken vej?

| AI-app | Hvordan | Hvor |
|---|---|---|
| Claude Desktop | knappen *Forbind Claude* | udvidelse, intet at skrive |
| Claude Code | én linje i en terminal (`claude mcp add …`) | *Andre AI-apps…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | indsæt JSON i deres `mcp.json`/`settings.json` | *Andre AI-apps…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *Andre AI-apps…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *Andre AI-apps…* |
| apps, der kun tager en URL | `http://127.0.0.1:8766/mcp` + header `Authorization: Bearer <key>` | *Andre AI-apps… → Andre apps* |

Websteder i skyen (chatgpt.com, gemini.google.com) kan ikke nå din pc direkte. Brug pc- eller kommandolinje-appene ovenfor.

## Det kan AI'en

**Altid (kun læsning):** status for alle tre tilstande med resttid · søg i de store lister (tusinder af spil) efter navn, tilstand, fremskridt, timer eller åbne præstationer · statistik for en liste · find ét spil overalt · loggen (hemmeligheder filtreret) · hændelser (kørsel færdig, mål nået, pakker tilføjet) · denne manual på 34 sprog.

**Kun med *Tillad styring*:** start/stop Spilletid, Præstationer og Gratispakker · genindlæs biblioteket · spil på én gang · start/stop ét spil. Præstationer kræver desuden et *ja* fra dig i chatten: AI'en skal spørge først.

## Sikkerhed

- **Slået fra som standard.** Styring er en anden, separat kontakt (spørger én gang).
- Lytter **kun på 127.0.0.1** – intet på dit netværk eller internettet kan nå den.
- Kræver sin **egen nøgle** (ikke telefonkoden). 10 forkerte nøgler låser den i et minut. *Ny nøgle* afbryder apps, der bruger URL'en; apps, der er forbundet via `--mcp`, læser selv nøglen fra programmet.
- Udleverer aldrig Steam Web API-nøglen, logincookies, telefonkoden eller dens hemmelighed. Loglinjer filtreres.
- Websider kan ikke misbruge den (forespørgsler fra fremmede websteder afvises).

## For de nysgerrige

| | |
|---|---|
| Endepunkt | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, JSON-svar), porten i *Indstillinger* |
| stdio | `SteamIdleAutomation.exe --mcp` (fra kildekoden: `python -m steam_idle.mcp_stdio`) |
| Værktøjer | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · styring: `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Ressourcer | `sia://status`, `sia://help/<lang>/<page>` |
| Prompter | `status_report`, `what_next` |
| Claude-plugin | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

Detaljer for udviklere: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
