# AI-assistenter (MCP) 🤖

Fråga en AI om ditt idlande i stället för att klicka dig igenom listor: *”Hur långt har mitt bibliotek kommit?”*, *”Vilka 10 spel är närmast klara?”*, *”Varför är Free Packages pausat?”*, *”Hur fungerar prisgränsen?”* – och, om du tillåter det, *”Stoppa Speltid”*.

Programmet talar **MCP** (Model Context Protocol), den öppna standard som Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio och många fler förstår. Ett gränssnitt för varje AI – ingen av dem behöver ett eget.

Tänk på MCP som ett universellt eluttag: programmet är uttaget, varje AI-app har med sig samma stickpropp.

> Sedan 1.1.0.

## Slå på det (2 klick)

1. *Inställningar → AI-assistenter (MCP) → Tillåt AI-assistenter.*
2. Klicka på **Anslut Claude** → **Öppna tillägget i Claude** och bekräfta *Installera* i Claude. En annan AI-app: **Andra AI-appar …**, välj den och kopiera texten som visas.
3. Fönstret visar tre lampor; den tredje blir grön så snart Claude har varit där. Fråga Claude: *”Hur långt har mitt Steam-bibliotek kommit?”*

Låt programmet vara igång: AI:n talar med det medan det är öppet. Om det är stängt får AI:n ett tydligt svar: ”starta programmet”.

Sedan 1.5.6 ansluter Claude genom ett eget litet tillägg. Det startar eller låser aldrig programmet, så det kan inte blockera en uppdatering. Den nyaste filen finns i varje release (*Claude extension*, `.mcpb`).

**Ett annat sätt: som insticksprogram (Claude Code, fliken Kod):** I Claude: + → Plugins → Add marketplace, klistra in `Rheinwolf/steam-idle-automation`, sedan Install. Eller i en terminal: `claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

### Statusrad och `/sia-reload`

- **Statusrad** (Claude Code och fliken *Kod* i Claude-appen): ovanför inmatningen läser du *Steam Idle Automation är laddat och körs* och en liten översikt, på programmets språk. `/sia-bar` listar alla val: kompakt eller full, vilka siffror, hur ofta den tittar, språk. Claudes vanliga chattfönster kan inte visa en sådan rad.
- **`/sia-reload`** knackar på hos programmet, och Claude säger i realtid, på ditt språk, vad som fungerar och vad som inte gör det. I den vanliga chatten frågar du bara: *”Kontrollera anslutningen till Steam Idle Automation.”*
- **Uppdateringar:** insticksprogram och tillägg fortsätter köras medan programmet är stängt eller uppdateras och hittar det själva igen. En Claude som aldrig hört talas om programmet får en kort profil av det, även medan det är stängt.

## Vilken AI-app, vilket sätt?

| AI-app | Hur | Var |
|---|---|---|
| Claude Desktop | knappen *Anslut Claude* | tillägg, inget att skriva |
| Claude Code | en rad i en terminal (`claude mcp add …`) | *Andra AI-appar …* |
| Cursor · Windsurf · LM Studio · Gemini CLI | klistra in JSON i deras `mcp.json`/`settings.json` | *Andra AI-appar …* |
| VS Code (Copilot) | `.vscode/mcp.json` | *Andra AI-appar …* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *Andra AI-appar …* |
| appar som bara tar en adress | `http://127.0.0.1:8766/mcp` + rubriken `Authorization: Bearer <key>` | *Andra AI-appar … → Andra appar* |

Webbplatser i molnet (chatgpt.com, gemini.google.com) kan inte nå din dator direkt. Använd apparna för skrivbord eller kommandorad ovan.

## Vad AI:n kan göra

**Alltid (bara läsning):** läget för alla tre lägena med tid kvar · sök i de stora listorna (tusentals spel) efter namn, läge, framsteg, timmar eller öppna prestationer · statistik för en lista · hitta ett spel överallt · loggen (hemligheter filtrerade) · händelser (körning klar, mål nått, paket tillagda) · den här handboken på 30 språk.

**Bara med *Tillåt styrning*:** starta/stoppa Speltid, Prestationer och Free Packages · läs in biblioteket igen · spel samtidigt · starta/stoppa ett spel. Prestationer behöver dessutom ett *ja* från dig i chatten: AI:n måste fråga först.

## Säkerhet

- **Av som standard.** Styrning är en andra, separat brytare (frågar en gång).
- Lyssnar **bara på 127.0.0.1** – inget i ditt nätverk eller på internet kan nå den.
- Behöver sin **egen nyckel** (inte telefonkoden). 10 fel nycklar låser den i en minut. *Ny nyckel* stänger ute appar som använder adressen; appar som är anslutna via `--mcp` läser själva nyckeln från programmet.
- Lämnar aldrig ut nyckeln till Steam Web API, inloggningskakor, telefonkoden eller dess hemlighet. Loggrader filtreras.
- Webbsidor kan inte missbruka den (förfrågningar från främmande ursprung avvisas).

## För den nyfikna

| | |
|---|---|
| Ändpunkt | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, svar i JSON), port i *Inställningar* |
| stdio | `SteamIdleAutomation.exe --mcp` (från källkod: `python -m steam_idle.mcp_stdio`) |
| Verktyg | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · styrning: `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Resurser | `sia://status`, `sia://help/<lang>/<page>` |
| Promptar | `status_report`, `what_next` |
| Claude-insticksprogram | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

Detaljer för utvecklare: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
