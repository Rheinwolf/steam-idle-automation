# MI-asszisztensek (MCP) 🤖

Kérdezz meg egy MI-t a pörgetésedről ahelyett, hogy listákon kattintgatnál végig: *„Hogy áll a könyvtáram?”*, *„Melyik 10 játék van a legközelebb a célhoz?”*, *„Miért szünetel a Free Packages?”*, *„Hogyan működik az ár szerinti cél?”*, és ha engeded, azt is: *„Állítsd le a játékidőt”*.

A program **MCP**-t (Model Context Protocol) beszél, azt a nyílt szabványt, amelyet a Claude, a ChatGPT/Codex, a Gemini CLI, a Cursor, a VS Code, a Windsurf, az LM Studio és sok más is ért. Egy felület minden MI-hez, egyiknek sem kell saját.

Gondolj az MCP-re úgy, mint egy univerzális konnektorra: a program az aljzat, és minden MI-alkalmazás ugyanazt a dugót hozza.

> Az 1.1.0 óta.

## Bekapcsolás (2 kattintás)

1. *Beállítások → MI-asszisztensek (MCP)*, és engedélyezd az MI-asszisztenseket.
2. Kattints: **Claude csatlakoztatása** → **Bővítmény megnyitása Claude-ban**, majd Claude-ban erősítsd meg: *Telepítés*. Más MI-alkalmazás: **Más MI-alkalmazások…**, válaszd ki, és másold ki a megjelenő szöveget.
3. Az ablak három lámpát mutat; a harmadik zöldre vált, amint Claude járt ott. Kérdezd meg Claude-ot: *„Hogy áll a Steam-könyvtáram?”*

Hagyd futni a programot: az MI addig beszél vele, amíg nyitva van. Ha be van zárva, az MI egyértelmű választ kap, hogy indítsd el a programot.

Az 1.5.6 óta Claude a saját kis bővítményével csatlakozik. Soha nem indítja el és nem zárolja a programot, így frissítést sem akadályozhat. A legújabb fájl minden kiadásban benne van (*Claude extension*, `.mcpb`).

**Másik út: bővítményként (Claude Code, Code lap):** Claude-ban: + → Plugins → Add marketplace, illeszd be: `Rheinwolf/steam-idle-automation`, majd Install. Vagy terminálban: `claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

### Állapotsor és `/sia-reload`

- **Állapotsor** (Claude Code és a Claude alkalmazás *Code* lapja): a beviteli sor fölött azt olvasod, hogy a Steam Idle Automation betöltve és fut, mellette kis áttekintést, a program nyelvén. A `/sia-bar` felsorolja a lehetőségeket: tömör vagy teljes, mely számok, milyen gyakran nézze meg, nyelv. Claude szokásos csevegőablaka nem tud ilyen sort mutatni.
- A **`/sia-reload`** megszólítja a programot, és Claude élőben, a te nyelveden elmondja, mi működik és mi nem. A szokásos csevegésben csak kérd meg: *„Ellenőrizd a kapcsolatot a Steam Idle Automationnel.”*
- **Frissítések:** a bővítmények tovább futnak, amíg a program be van zárva vagy frissül, és maguktól újra megtalálják. Az a Claude, amely még soha nem hallott a programról, rövid bemutatást kap róla, akkor is, ha a program be van zárva.

## Melyik MI-alkalmazás, melyik út?

| MI-alkalmazás | Hogyan | Honnan |
|---|---|---|
| Claude Desktop | *Claude csatlakoztatása* gomb | bővítmény, semmit sem kell beírni |
| Claude Code | egy sor a terminálban (`claude mcp add …`) | *Más MI-alkalmazások…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | JSON beillesztése a `mcp.json`/`settings.json` fájljukba | *Más MI-alkalmazások…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *Más MI-alkalmazások…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *Más MI-alkalmazások…* |
| csak URL-t elfogadó alkalmazások | `http://127.0.0.1:8766/mcp` + `Authorization: Bearer <key>` fejléc | *Más MI-alkalmazások…*, azon belül az egyéb alkalmazások |

A felhőben futó weboldalak (chatgpt.com, gemini.google.com) nem érik el közvetlenül a PC-det. Használd a fenti asztali vagy parancssoros alkalmazásokat.

## Mit tud az MI

**Mindig (csak olvasás):** mindhárom mód állapota a hátralévő idővel · keresés a nagy listákban (több ezer játék) név, állapot, készültség, órák vagy nyitott teljesítmények szerint · egy lista statisztikája · egy játék megkeresése mindenütt · a napló (titkok kiszűrve) · események (futás befejezve, cél elérve, csomagok hozzáadva) · ez a kézikönyv 35 nyelven.

**Csak ha az irányítást is engedélyezed:** a Játékidő, a Teljesítmények és a Free Packages indítása/leállítása · a könyvtár újratöltése · az egyidejű játékok száma · egyetlen játék indítása/leállítása. A teljesítményekhez ezenfelül kell egy *igen* tőled a csevegésben: az MI-nek előbb meg kell kérdeznie.

## Biztonság

- **Alapból ki van kapcsolva.** Az irányítás egy második, külön kapcsoló (egyszer rákérdez).
- **Csak a 127.0.0.1** címen figyel: sem a hálózatodról, sem az internetről nem érhető el.
- **Saját kulcs** kell hozzá (nem a telefon kódja). 10 hibás kulcs egy percre zárolja. Az *Új kulcs* leválasztja az URL-t használó alkalmazásokat; a `--mcp` útján csatlakozók maguktól kiolvassák a kulcsot a programból.
- Soha nem adja ki a Steam webes API-kulcsát, a bejelentkezési sütiket, a telefon kódját és annak titkát. A naplósorok szűrve vannak.
- Weboldalak nem élhetnek vissza vele (az idegen eredetű kéréseket visszautasítja).

## Kíváncsiaknak

| | |
|---|---|
| Végpont | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, JSON-válaszok), a port a *Beállításokban* |
| stdio | `SteamIdleAutomation.exe --mcp` (forráskódból: `python -m steam_idle.mcp_stdio`) |
| Eszközök | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · irányítás: `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Erőforrások | `sia://status`, `sia://help/<lang>/<page>` |
| Promptok | `status_report`, `what_next` |
| Claude-bővítmény | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

Részletek fejlesztőknek: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
