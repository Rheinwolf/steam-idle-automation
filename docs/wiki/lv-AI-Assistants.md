# MI asistenti (MCP) 🤖

Pajautājiet MI par savu idlošanu, nevis klikšķiniet cauri sarakstiem: *“Cik tālu ir mana bibliotēka?”*, *“Kuras 10 spēles ir vistuvāk beigām?”*, *“Kāpēc bezmaksas pakotnes pauzē?”*, *“Kā darbojas cenas mērķis?”* – un, ja atļaujat, *“Apturi spēles laiku”*.

Programma runā **MCP** (Model Context Protocol) – atvērtajā standartā, ko saprot Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio un daudzi citi. Viena saskarne visiem MI – nevienam nevajag savu.

Iztēlojieties MCP kā universālu kontaktligzdu: programma ir ligzda, katra MI lietotne atnes vienu un to pašu kontaktdakšu.

> Kopš 1.1.0.

## Ieslēgšana (2 klikšķi)

1. *Iestatījumi → MI asistenti (MCP) → Atļaut MI asistentus.*
2. Noklikšķiniet uz **Savienot Claude** → **Atvērt paplašinājumu programmā Claude** un programmā Claude apstipriniet *Instalēt*. Cita MI lietotne: **Citas MI lietotnes…**, izvēlieties to un nokopējiet parādīto tekstu.
3. Logs rāda trīs lampiņas; trešā kļūst zaļa, tiklīdz Claude ir bijis klāt. Pajautājiet Claude: *“Cik tālu ir mana Steam bibliotēka?”*

Turiet programmu ieslēgtu: MI ar to runā, kamēr tā ir atvērta. Ja tā ir aizvērta, MI saņem skaidru atbildi, ka programma vispirms jāpalaiž.

Kopš 1.5.6 Claude savienojas ar savu mazo paplašinājumu. Tas programmu nekad nepalaiž un nebloķē, tāpēc nevar aizkavēt atjauninājumu. Jaunākais fails ir katrā laidienā (*Claude extension*, `.mcpb`).

**Cits ceļš: kā spraudnis (Claude Code, cilne Code):** programmā Claude: + → Plugins → Add marketplace, ielīmējiet `Rheinwolf/steam-idle-automation`, tad Install. Vai terminālī: `claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

### Statusa rinda un `/sia-reload`

- **Statusa rinda** (Claude Code un Claude lietotnes cilne *Code*): virs ievades lasāms, ka Steam Idle Automation ir ielādēta un darbojas, un mazs pārskats programmas valodā. `/sia-bar` uzskaita visas opcijas: kompakti vai pilni, kuri skaitļi, cik bieži tā skatās, valoda. Claude parastais sarakstes logs tādu rindu parādīt nevar.
- **`/sia-reload`** uzrunā programmu, un Claude tiešraidē jūsu valodā pasaka, kas darbojas un kas ne. Parastajā sarakstē vienkārši palūdziet: *“Pārbaudi savienojumu ar Steam Idle Automation.”*
- **Atjauninājumi:** spraudnis un paplašinājums darbojas tālāk, kamēr programma ir aizvērta vai tiek atjaunināta, un paši to atkal atrod. Claude, kas par programmu nekad nav dzirdējis, saņem īsu tās aprakstu, arī kamēr tā ir aizvērta.

## Kurai MI lietotnei kurš ceļš?

| MI lietotne | Kā | No kurienes |
|---|---|---|
| Claude Desktop | poga *Savienot Claude* | paplašinājums, nekas nav jāraksta |
| Claude Code | viena rinda terminālī (`claude mcp add …`) | *Citas MI lietotnes…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | ielīmēt JSON to failā `mcp.json`/`settings.json` | *Citas MI lietotnes…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *Citas MI lietotnes…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *Citas MI lietotnes…* |
| lietotnes, kas pieņem tikai URL | `http://127.0.0.1:8766/mcp` + galvene `Authorization: Bearer <key>` | *Citas MI lietotnes… → citas lietotnes* |

Vietnes mākonī (chatgpt.com, gemini.google.com) jūsu datoru tieši sasniegt nevar. Lietojiet iepriekš minētās datora vai komandrindas programmas.

## Ko MI prot

**Vienmēr (tikai lasīt):** visu trīs režīmu statuss ar atlikušo laiku · meklēšana lielajos sarakstos (tūkstošiem spēļu) pēc nosaukuma, stāvokļa, progresa, stundām vai atlikušajiem sasniegumiem · saraksta statistika · vienas spēles atrašana visur · žurnāls (noslēpumi izfiltrēti) · notikumi (izpilde pabeigta, mērķis sasniegts, pakotnes pievienotas) · šī rokasgrāmata 39 valodās.

**Tikai ar *Atļaut vadību*:** sākt/apturēt spēles laiku, sasniegumus un bezmaksas pakotnes · pārlādēt bibliotēku · spēļu skaits reizē · sākt/apturēt vienu spēli. Sasniegumiem papildus vajag jūsu *jā* sarakstē: MI vispirms ir jāpajautā.

## Drošība

- **Pēc noklusējuma izslēgts.** Vadība ir otrs, atsevišķs slēdzis (pajautā vienreiz).
- Klausās **tikai 127.0.0.1** – nekas jūsu tīklā vai internetā to nevar sasniegt.
- Vajag **savu atslēgu** (ne tālruņa kodu). 10 nepareizas atslēgas to bloķē uz minūti. *Jauna atslēga* atvieno lietotnes, kas lieto URL; ar `--mcp` savienotās lietotnes atslēgu no programmas nolasa pašas.
- Nekad neizsniedz Steam Web API atslēgu, pierakstīšanās sīkfailus, tālruņa kodu vai tā noslēpumu. Žurnāla rindas tiek filtrētas.
- Tīmekļa lapas to nevar izmantot ļaunprātīgi (pieprasījumi no svešām izcelsmēm tiek noraidīti).

## Zinātkārajiem

| | |
|---|---|
| Galapunkts | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, JSON atbildes), ports sadaļā *Iestatījumi* |
| stdio | `SteamIdleAutomation.exe --mcp` (no pirmkoda: `python -m steam_idle.mcp_stdio`) |
| Rīki | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · vadība: `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Resursi | `sia://status`, `sia://help/<lang>/<page>` |
| Uzvednes | `status_report`, `what_next` |
| Claude spraudnis | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

Sīkāk izstrādātājiem: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
