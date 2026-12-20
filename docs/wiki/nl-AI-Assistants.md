# AI-assistenten (MCP) 🤖

Vraag een AI in plaats van door lijsten te klikken: *„Hoe ver is mijn bibliotheek?”*, *„Welke 10 games zijn bijna klaar?”*, *„Waarom pauzeert Free Packages?”*, *„Hoe werkt het prijsdoel?”* – en, als je het toestaat, *„Stop de speeltijd”*.

Het programma spreekt **MCP** (Model Context Protocol), de open standaard die Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio en vele andere begrijpen. Eén koppeling voor elke AI – geen enkele heeft een eigen nodig.

Zie MCP als een universeel stopcontact: het programma is het stopcontact, elke AI-app brengt dezelfde stekker mee.

> Python-editie (sinds 3.5.3). De Flutter-editie volgt.

## Inschakelen (2 klikken)

1. *Instellingen → AI-assistenten (MCP) → AI-assistenten toestaan.*
2. Klik op **Claude Desktop koppelen** – of **Andere AI-apps…**, kies je app en kopieer de getoonde tekst.
3. Sluit de AI-app helemaal af en start hem opnieuw. Vraag: *„Hoe ver is Steam Idle Automation?”*

Laat het programma open: de AI praat ermee zolang het draait. Is het dicht, dan krijgt de AI een duidelijk antwoord „start het programma”.

Sinds 3.5.4 vindt de knop ook nieuwere Claude Desktop-versies, die hun instellingen in `%LOCALAPPDATA%\Claude-Data\claude_<id>\` bewaren in plaats van in `%APPDATA%\Claude\`.

## Welke app, welke weg?

| AI-app | Hoe | Waar |
|---|---|---|
| Claude Desktop | knop *Claude Desktop koppelen* | wordt voor je ingevuld |
| Claude Code | één regel in een terminal (`claude mcp add …`) | *Andere AI-apps…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | JSON plakken in hun `mcp.json`/`settings.json` | *Andere AI-apps…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *Andere AI-apps…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *Andere AI-apps…* |
| apps die alleen een URL nemen | `http://127.0.0.1:8766/mcp` + header `Authorization: Bearer <key>` | *Andere AI-apps…* |

Websites in de cloud (chatgpt.com, gemini.google.com) kunnen je pc niet direct bereiken. Gebruik de desktop- of opdrachtregel-apps hierboven.

## Wat de AI kan

**Altijd (alleen lezen):** stand van alle drie de modi met resterende tijd · de grote lijsten (duizenden games) doorzoeken op naam, status, voortgang, uren of open prestaties · statistieken van een lijst · één game overal vinden · het logboek (geheimen gefilterd) · gebeurtenissen (ronde klaar, doel bereikt, pakketten toegevoegd) · deze handleiding in 17 talen.

**Alleen met *Besturen toestaan*:** Speeltijd, Prestaties en Free Packages starten/stoppen · bibliotheek herladen · games tegelijk · één game starten/stoppen. Prestaties vragen bovendien jouw *ja* in de chat: de AI moet eerst vragen.

## Veiligheid

- **Standaard uit.** Besturen is een tweede, aparte schakelaar (vraagt één keer).
- Luistert **alleen op 127.0.0.1** – niets in je netwerk of op internet kan erbij.
- Vereist een **eigen sleutel** (niet de telefooncode). 10 foute sleutels blokkeren een minuut. *Nieuwe sleutel* koppelt apps los die de URL gebruiken; via `--mcp` gekoppelde apps lezen de sleutel zelf.
- Geeft nooit de Steam Web API-sleutel, inlogcookies, de telefooncode of het geheim ervan prijs. Logregels worden gefilterd.
- Webpagina's kunnen het niet misbruiken (verzoeken van vreemde herkomst worden geweigerd).

## Voor nieuwsgierigen

| | |
|---|---|
| Endpoint | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, JSON) |
| stdio | `SteamIdleAutomation.exe --mcp` (`python -m steam_idle.mcp_stdio`) |
| Tools | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Resources | `sia://status`, `sia://help/<lang>/<page>` |
| Prompts | `status_report`, `what_next` |
| Claude skill | `integrations/claude-skill/` |

Details voor ontwikkelaars: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
