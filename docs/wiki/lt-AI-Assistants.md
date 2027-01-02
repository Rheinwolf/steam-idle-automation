# DI asistentai (MCP) 🤖

Užuot naršę sąrašus, apie savo idlinimą paklauskite DI: *„Kiek pažengusi mano biblioteka?“*, *„Kurie 10 žaidimų arčiausiai pabaigos?“*, *„Kodėl stovi nemokami paketai?“*, *„Kaip veikia pageidaujama kaina?“* – ir, jei leisite, *„Sustabdyk žaidimo laiką“*.

Programa kalba **MCP** (Model Context Protocol) – atviru standartu, kurį supranta Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio ir daugelis kitų. Viena sąsaja kiekvienam DI – nė vienam nereikia savos.

Įsivaizduokite MCP kaip universalų elektros lizdą: programa yra lizdas, o kiekviena DI programa atsineša tokį patį kištuką.

> Nuo 1.1.0.

## Įjungimas (2 spustelėjimai)

1. *Nustatymai → DI asistentai (MCP) → Leisti DI asistentus.*
2. Spustelėkite **Prijungti Claude** → **Atidaryti plėtinį programoje Claude** ir programoje Claude patvirtinkite *Install*. Kita DI programa: **Kitos DI programos…**, pasirinkite ją ir nukopijuokite rodomą tekstą.
3. Lange yra trys lemputės; trečioji tampa žalia, kai tik Claude apsilanko. Paklauskite Claude: *„Kiek pažengusi mano Steam biblioteka?“*

Programa turi veikti: DI su ja kalbasi, kol ji atidaryta. Jei uždaryta, DI gauna aiškų atsakymą „prašome paleisti programą“.

Nuo 1.5.6 Claude jungiasi per savo mažą plėtinį. Jis niekada nepaleidžia ir neužrakina programos, todėl negali sutrukdyti naujinimui. Naujausias failas yra kiekviename leidime (*Claude extension*, `.mcpb`).

**Kitas būdas: kaip įskiepis (Claude Code, kortelė „Code“):** programoje Claude: + → Plugins → Add marketplace, įklijuokite `Rheinwolf/steam-idle-automation`, tada Install. Arba terminale: `claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

### Būsenos eilutė ir `/sia-reload`

- **Būsenos eilutė** (Claude Code ir Claude programos kortelė *Code*): virš įvesties lauko matote *Steam Idle Automation įkelta ir veikia* bei mažą apžvalgą programos kalba. `/sia-bar` išvardija visas parinktis: glausta ar pilna, kurie skaičiai, kaip dažnai tikrinti, kalba. Įprastas Claude pokalbių langas tokios eilutės parodyti negali.
- **`/sia-reload`** kreipiasi į programą, o Claude gyvai, jūsų kalba, pasako, kas veikia ir kas ne. Įprastame pokalbyje tiesiog paprašykite: *„Patikrink ryšį su Steam Idle Automation.“*
- **Naujinimai:** įskiepis ir plėtinys veikia toliau, kol programa uždaryta ar naujinama, ir patys ją vėl suranda. Claude, niekada negirdėjęs apie programą, gauna trumpą jos aprašą, net kai ji uždaryta.

## Kuri DI programa, kuris būdas?

| DI programa | Kaip | Iš kur |
|---|---|---|
| Claude Desktop | mygtukas *Prijungti Claude* | plėtinys, nieko nereikia rašyti |
| Claude Code | viena eilutė terminale (`claude mcp add …`) | *Kitos DI programos…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | įklijuokite JSON į jų `mcp.json`/`settings.json` | *Kitos DI programos…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *Kitos DI programos…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *Kitos DI programos…* |
| programos, kurios priima tik URL | `http://127.0.0.1:8766/mcp` + header `Authorization: Bearer <key>` | *Kitos DI programos… → Kitos programos* |

Svetainės debesyje (chatgpt.com, gemini.google.com) tiesiogiai pasiekti jūsų kompiuterio negali. Naudokite aukščiau nurodytas kompiuterio ar komandų eilutės programas.

## Ką gali DI

**Visada (tik skaityti):** visų trijų režimų būsena su likusiu laiku · paieška dideliuose sąrašuose (tūkstančiai žaidimų) pagal pavadinimą, būseną, pažangą, valandas ar atvirus pasiekimus · sąrašo statistika · vieno žaidimo paieška visur · žurnalas (paslaptys išfiltruotos) · įvykiai (eiga baigta, tikslas pasiektas, paketai pridėti) · šis vadovas 37 kalbomis.

**Tik su *Leisti valdyti*:** paleisti ar sustabdyti žaidimo laiką, pasiekimus ir nemokamus paketus · įkelti biblioteką iš naujo · žaidimų skaičius vienu metu · paleisti ar sustabdyti vieną žaidimą. Pasiekimams dar reikia jūsų *taip* pokalbyje: DI pirma turi paklausti.

## Saugumas

- **Iš pradžių išjungta.** Valdymas yra antras, atskiras jungiklis (paklausia vieną kartą).
- Klausosi **tik 127.0.0.1** – niekas iš jūsų tinklo ar interneto pasiekti negali.
- Reikia **atskiro rakto** (ne telefono kodo). 10 neteisingų raktų užrakina minutei. *Naujas raktas* atkerta programas, naudojančias URL; per `--mcp` prijungtos programos raktą iš programos nuskaito pačios.
- Niekada neišduoda Steam Web API rakto, prisijungimo slapukų, telefono kodo ar jo paslapties. Žurnalo eilutės filtruojamos.
- Tinklalapiai tuo piktnaudžiauti negali (užklausos iš svetimų svetainių atmetamos).

## Smalsiems

| | |
|---|---|
| Adresas | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, JSON atsakymai), prievadas – *Nustatymuose* |
| stdio | `SteamIdleAutomation.exe --mcp` (iš pirminio kodo: `python -m steam_idle.mcp_stdio`) |
| Įrankiai | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · valdymas: `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Ištekliai | `sia://status`, `sia://help/<lang>/<page>` |
| Užklausų šablonai | `status_report`, `what_next` |
| Claude įskiepis | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

Smulkmenos kūrėjams: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
