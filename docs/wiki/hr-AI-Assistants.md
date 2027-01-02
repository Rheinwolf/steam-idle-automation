# AI pomoćnici (MCP) 🤖

Pitaj AI o svojem idlanju umjesto klikanja kroz popise: *„Dokle je stigla moja biblioteka?”*, *„Kojih je 10 igara najbliže kraju?”*, *„Zašto su Besplatni paketi pauzirani?”*, *„Kako radi ciljna cijena?”* – i, ako to dopustiš, *„Zaustavi vrijeme igranja”*.

Program govori **MCP** (Model Context Protocol), otvoreni standard koji razumiju Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio i mnogi drugi. Jedno sučelje za svaki AI – nijednom ne treba vlastito.

Zamisli MCP kao univerzalnu utičnicu: program je utičnica, a svaka AI aplikacija donosi isti utikač.

> Od verzije 1.1.0.

## Uključivanje (2 klika)

1. *Postavke → AI pomoćnici (MCP) → dopusti AI pomoćnike.*
2. Klikni **Poveži Claude** → **Otvori proširenje u Claudeu** i u Claudeu potvrdi *Instaliraj*. Druga AI aplikacija: **Druge AI aplikacije…**, odaberi je i kopiraj prikazani tekst.
3. Prozor pokazuje tri lampice; treća pozeleni čim se Claude javi. Pitaj Claude: *„Dokle je stigla moja Steam biblioteka?”*

Ostavi program uključen: AI razgovara s njim dok je otvoren. Ako je zatvoren, AI dobiva jasan odgovor da najprije treba pokrenuti program.

Od verzije 1.5.6 Claude se povezuje putem vlastitog malog proširenja. Ono nikad ne pokreće ni ne zaključava program, pa ne može blokirati ažuriranje. Najnovija datoteka nalazi se u svakom izdanju (*Claude extension*, `.mcpb`).

**Drugi način: kao dodatak (Claude Code, kartica Code):** u Claudeu: + → Plugins → Add marketplace, zalijepi `Rheinwolf/steam-idle-automation`, zatim Install. Ili u terminalu: `claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

### Redak stanja i `/sia-reload`

- **Redak stanja** (Claude Code i kartica *Code* aplikacije Claude): iznad polja za unos piše da je Steam Idle Automation učitan i radi, uz mali pregled na jeziku programa. `/sia-bar` navodi sve opcije: zbijeno ili potpuno, koji brojevi, koliko često gleda, jezik. Claudeov obični prozor za razgovor takav redak ne može prikazati.
- **`/sia-reload`** proziva program, a Claude ti uživo i na tvojem jeziku kaže što radi, a što ne. U običnom razgovoru samo pitaj: *„Provjeri vezu sa Steam Idle Automation.”*
- **Ažuriranja:** dodatak i proširenje rade i dok je program zatvoren ili se ažurira i sami ga ponovno pronalaze. Claude koji za program nikad nije čuo dobiva njegov kratak opis, čak i dok je zatvoren.

## Koja AI aplikacija, koji način?

| AI aplikacija | Kako | Gdje |
|---|---|---|
| Claude Desktop | gumb *Poveži Claude* | proširenje, bez tipkanja |
| Claude Code | jedan redak u terminalu (`claude mcp add …`) | *Druge AI aplikacije…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | zalijepi JSON u njihov `mcp.json`/`settings.json` | *Druge AI aplikacije…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *Druge AI aplikacije…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *Druge AI aplikacije…* |
| aplikacije koje primaju samo URL | `http://127.0.0.1:8766/mcp` + zaglavlje `Authorization: Bearer <key>` | *Druge AI aplikacije…*, posljednji unos na popisu |

Web-stranice u oblaku (chatgpt.com, gemini.google.com) ne mogu izravno doći do tvojeg računala. Koristi gornje aplikacije za računalo ili naredbeni redak.

## Što AI može

**Uvijek (samo čitanje):** stanje svih triju načina s preostalim vremenom · pretraga velikih popisa (tisuće igara) po nazivu, stanju, napretku, satima ili otvorenim postignućima · statistika popisa · pronalaženje jedne igre svugdje · zapisnik (bez tajni) · događaji (prolaz gotov, cilj dosegnut, paketi dodani) · ovaj priručnik na 40 jezika.

**Samo uz dopušteno upravljanje:** pokretanje/zaustavljanje vremena igranja, postignuća i besplatnih paketa · ponovno učitavanje biblioteke · broj igara istodobno · pokretanje/zaustavljanje jedne igre. Postignuća uz to trebaju tvoje *Da* u razgovoru: AI mora najprije pitati.

## Sigurnost

- **Zadano isključeno.** Upravljanje je drugi, zaseban prekidač (pita jednom).
- Sluša **samo na 127.0.0.1** – do njega ne može ništa iz tvoje mreže ni s interneta.
- Treba **vlastiti ključ** (ne kod za telefon). 10 pogrešnih ključeva zaključava ga na minutu. *Novi ključ* odsijeca aplikacije koje koriste URL; aplikacije povezane putem `--mcp` same čitaju ključ iz programa.
- Nikad ne odaje Steam Web API ključ, kolačiće prijave, kod za telefon ni njegovu tajnu. Redci zapisnika filtriraju se.
- Web-stranice ga ne mogu zloupotrijebiti (upiti s tuđih stranica odbijaju se).

## Za znatiželjne

| | |
|---|---|
| Krajnja točka | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, odgovori u JSON-u), port pod *Postavke* |
| stdio | `SteamIdleAutomation.exe --mcp` (iz izvornog koda: `python -m steam_idle.mcp_stdio`) |
| Alati | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · upravljanje: `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Resursi | `sia://status`, `sia://help/<lang>/<page>` |
| Upiti | `status_report`, `what_next` |
| Dodatak za Claude | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

Pojedinosti za razvojne programere: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
