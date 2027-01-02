# Asistenti AI (MCP) 🤖

Zeptejte se na idlování AI, místo abyste se proklikávali seznamy: *„Jak daleko je moje knihovna?“*, *„Kterých 10 her je nejblíž konci?“*, *„Proč jsou Free Packages pozastavené?“*, *„Jak funguje cíl podle ceny?“* – a pokud to povolíte, i *„Zastav herní dobu“*.

Program mluví **MCP** (Model Context Protocol), otevřeným standardem, kterému rozumí Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio a mnoho dalších. Jedno rozhraní pro každou AI – žádná nepotřebuje vlastní.

Představte si MCP jako univerzální zásuvku: program je zásuvka a každá aplikace AI si přinese stejnou zástrčku.

> Od 1.1.0.

## Zapnout (2 kliknutí)

1. *Nastavení → Asistenti AI (MCP) → Povolit asistenty AI.*
2. Klikněte na **Připojit Claude** → **Otevřít rozšíření v Claude** a v Claude potvrďte *Nainstalovat*. Jiná aplikace AI: **Další aplikace AI…**, vyberte ji a zkopírujte text, který se ukáže.
3. Okno ukazuje tři kontrolky; třetí zezelená, jakmile se Claude ozve. Zeptejte se Claude: *„Jak daleko je moje knihovna na Steamu?“*

Nechte program běžet: AI s ním mluví, dokud je otevřený. Když je zavřený, dostane AI jasnou odpověď „prosím spusťte program“.

Od 1.5.6 se Claude připojuje přes vlastní malé rozšíření. Nikdy program nespouští ani nezamyká, takže nemůže zablokovat aktualizaci. Nejnovější soubor je v každém vydání (*Claude extension*, `.mcpb`).

**Jiná cesta: jako zásuvný modul (Claude Code, záložka Code):** v Claude: + → Plugins → Add marketplace, vložte `Rheinwolf/steam-idle-automation`, potom Install. Nebo v terminálu: `claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

### Stavový řádek a `/sia-reload`

- **Stavový řádek** (Claude Code a záložka *Code* v aplikaci Claude): nad zadávacím polem čtete *Steam Idle Automation načteno a běží* a malý přehled, v jazyce programu. `/sia-bar` vypíše všechny možnosti: úsporně, nebo celé, která čísla, jak často se dívá, jazyk. Obyčejné okno chatu v Claude takový řádek ukázat neumí.
- **`/sia-reload`** program osloví a Claude vám živě a ve vašem jazyce řekne, co funguje a co ne. V obyčejném chatu se prostě zeptejte: *„Zkontroluj spojení se Steam Idle Automation.“*
- **Aktualizace:** zásuvný modul i rozšíření běží dál, zatímco je program zavřený nebo se aktualizuje, a samy ho zase najdou. Claude, který o programu nikdy neslyšel, dostane jeho krátký popis, i když je program zavřený.

## Která aplikace AI, která cesta?

| Aplikace AI | Jak | Odkud |
|---|---|---|
| Claude Desktop | tlačítko *Připojit Claude* | rozšíření, nic se nepíše |
| Claude Code | jeden řádek v terminálu (`claude mcp add …`) | *Další aplikace AI…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | vložit JSON do jejich `mcp.json`/`settings.json` | *Další aplikace AI…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *Další aplikace AI…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *Další aplikace AI…* |
| aplikace, které berou jen adresu URL | `http://127.0.0.1:8766/mcp` + hlavička `Authorization: Bearer <key>` | *Další aplikace AI… → Jiné aplikace* |

Weby v cloudu (chatgpt.com, gemini.google.com) se na vaše PC přímo nedostanou. Použijte aplikace pro PC nebo příkazovou řádku uvedené výše.

## Co AI umí

**Vždy (jen čtení):** stav všech tří režimů se zbývajícím časem · hledání ve velkých seznamech (tisíce her) podle názvu, stavu, postupu, hodin nebo zbývajících achievementů · statistika seznamu · najít jednu hru všude · protokol (tajné údaje odfiltrované) · události (běh dokončen, cíl dosažen, balíčky přidány) · tato příručka v 38 jazycích.

**Jen s *Povolit ovládání*:** spustit a zastavit Herní dobu, Achievementy a Free Packages · znovu načíst knihovnu · hry najednou · spustit a zastavit jednu hru. Achievementy navíc potřebují vaše *ano* v chatu: AI se musí nejdřív zeptat.

## Bezpečnost

- **Ve výchozím stavu vypnuto.** Ovládání je druhý, samostatný přepínač (jednou se zeptá).
- Poslouchá **jen na 127.0.0.1** – nedostane se k ní nic z vaší sítě ani z internetu.
- Potřebuje **vlastní klíč** (ne kód telefonu). 10 špatných klíčů ji na minutu zamkne. *Nový klíč* odřízne aplikace, které používají adresu URL; aplikace připojené přes `--mcp` si klíč čtou z programu samy.
- Nikdy nevydá klíč Steam Web API, přihlašovací cookies, kód telefonu ani jeho tajemství. Řádky protokolu se filtrují.
- Webové stránky ji nemohou zneužít (požadavky z cizího původu se odmítají).

## Pro zvědavé

| | |
|---|---|
| Koncový bod | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, odpovědi v JSON), port v *Nastavení* |
| stdio | `SteamIdleAutomation.exe --mcp` (ze zdrojového kódu: `python -m steam_idle.mcp_stdio`) |
| Nástroje | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · ovládání: `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Zdroje | `sia://status`, `sia://help/<lang>/<page>` |
| Výzvy | `status_report`, `what_next` |
| Zásuvný modul pro Claude | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

Podrobnosti pro vývojáře: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
