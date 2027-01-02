# Asistenti AI (MCP) 🤖

Opýtajte sa AI na svoje idlovanie namiesto preklikávania zoznamov: *„Ako ďaleko je moja knižnica?“*, *„Ktorých 10 hier je najbližšie k cieľu?“*, *„Prečo sú bezplatné balíky pozastavené?“*, *„Ako funguje cenový cieľ?“* – a ak to povolíte, aj *„Zastav herný čas“*.

Program hovorí **MCP** (Model Context Protocol), otvoreným štandardom, ktorému rozumejú Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio a mnohé ďalšie. Jedno rozhranie pre každú AI – žiadna nepotrebuje vlastné.

Predstavte si MCP ako univerzálnu zásuvku: program je zásuvka a každá aplikácia AI prinesie rovnakú zástrčku.

> Od verzie 1.1.0.

## Zapnutie (2 kliknutia)

1. *Nastavenia → Asistenti AI (MCP) → Povoliť asistentov AI.*
2. Kliknite na **Pripojiť Claude** → **Otvoriť rozšírenie v Claude** a v Claude potvrďte *Install*. Iná aplikácia AI: **Iné aplikácie AI…**, vyberte ju a skopírujte text, ktorý sa ukáže.
3. Okno ukazuje tri svetlá; tretie sa rozsvieti nazeleno, len čo sa Claude ozval. Opýtajte sa Claude: *„Ako ďaleko je moja knižnica Steam?“*

Nechajte program bežať: AI s ním hovorí, kým je otvorený. Ak je zatvorený, AI dostane jasnú odpoveď „spustite, prosím, program“.

Od verzie 1.5.6 sa Claude pripája cez vlastné malé rozšírenie. Nikdy nespúšťa ani nezamyká program, takže nemôže zablokovať aktualizáciu. Najnovší súbor je v každom vydaní (*rozšírenie pre Claude*, `.mcpb`).

**Iná cesta: ako plugin (Claude Code, karta Code):** V Claude: + → Plugins → Add marketplace, vložte `Rheinwolf/steam-idle-automation`, potom Install. Alebo v termináli: `claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

### Stavový riadok a `/sia-reload`

- **Stavový riadok** (Claude Code a karta *Code* v aplikácii Claude): nad vstupným riadkom čítate *Steam Idle Automation načítané a beží* a malý prehľad v jazyku programu. `/sia-bar` vypíše všetky možnosti: krátky alebo úplný, ktoré čísla, ako často sa pozrie, jazyk. Bežné okno chatu Claude taký riadok ukázať nevie.
- **`/sia-reload`** zaklope na program a Claude vám naživo vo vašom jazyku povie, čo funguje a čo nie. V bežnom chate sa len opýtajte: *„Skontroluj spojenie so Steam Idle Automation.“*
- **Aktualizácie:** plugin aj rozšírenie bežia ďalej, aj keď je program zatvorený alebo sa aktualizuje, a samy ho znova nájdu. Claude, ktorý o programe nikdy nepočul, dostane jeho krátky opis, aj keď je zatvorený.

## Ktorá aplikácia AI, ktorá cesta?

| Aplikácia AI | Ako | Odkiaľ |
|---|---|---|
| Claude Desktop | tlačidlo *Pripojiť Claude* | rozšírenie, netreba nič písať |
| Claude Code | jeden riadok v termináli (`claude mcp add …`) | *Iné aplikácie AI…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | vložte JSON do ich `mcp.json`/`settings.json` | *Iné aplikácie AI…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *Iné aplikácie AI…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *Iné aplikácie AI…* |
| aplikácie, ktoré berú len adresu URL | `http://127.0.0.1:8766/mcp` + hlavička `Authorization: Bearer <key>` | *Iné aplikácie AI… → Ostatné aplikácie* |

Webové stránky v cloude (chatgpt.com, gemini.google.com) sa k vášmu PC priamo nedostanú. Použite aplikácie pre PC alebo príkazový riadok uvedené vyššie.

## Čo AI dokáže

**Vždy (len čítanie):** stav všetkých troch režimov so zostávajúcim časom · hľadanie vo veľkých zoznamoch (tisíce hier) podľa názvu, stavu, postupu, hodín alebo otvorených achievementov · štatistika zoznamu · nájdenie jednej hry všade · protokol (tajomstvá odfiltrované) · udalosti (beh skončil, cieľ dosiahnutý, balíky pridané) · táto príručka v 36 jazykoch.

**Len s *Povoliť ovládanie*:** spustiť a zastaviť herný čas, achievementy a bezplatné balíky · načítať knižnicu znova · počet hier naraz · spustiť a zastaviť jednu hru. Achievementy navyše potrebujú vaše *áno* v čete: AI sa musí najprv opýtať.

## Bezpečnosť

- **Štandardne vypnuté.** Ovládanie je druhý, samostatný prepínač (raz sa opýta).
- Počúva **len na 127.0.0.1** – nič z vašej siete ani z internetu sa k nemu nedostane.
- Potrebuje **vlastný kľúč** (nie kód telefónu). 10 nesprávnych kľúčov ho na minútu zamkne. *Nový kľúč* odpojí aplikácie, ktoré používajú URL; aplikácie pripojené cez `--mcp` si kľúč prečítajú z programu samy.
- Nikdy nevydá kľúč Steam Web API, prihlasovacie cookies, kód telefónu ani jeho tajomstvo. Riadky protokolu sú filtrované.
- Webové stránky ho nemôžu zneužiť (požiadavky z cudzích stránok sa odmietnu).

## Pre zvedavých

| | |
|---|---|
| Koncový bod | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, odpovede JSON), port v *Nastaveniach* |
| stdio | `SteamIdleAutomation.exe --mcp` (zo zdrojového kódu: `python -m steam_idle.mcp_stdio`) |
| Nástroje | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · ovládanie: `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Zdroje | `sia://status`, `sia://help/<lang>/<page>` |
| Výzvy | `status_report`, `what_next` |
| Plugin pre Claude | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

Podrobnosti pre vývojárov: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
