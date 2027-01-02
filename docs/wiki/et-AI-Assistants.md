# AI-abilised (MCP) 🤖

Loendite läbiklõpsamise asemel küsige oma idlemise kohta AI-lt: *„Kui kaugel mu teek on?“*, *„Millised 10 mängu on lõpule kõige lähemal?“*, *„Miks tasuta paketid on pausil?“*, *„Kuidas hinnasiht töötab?“* – ja kui te seda lubate, siis ka *„Peata mänguaeg“*.

Programm räägib **MCP-d** (Model Context Protocol), avatud standardit, mida mõistavad Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio ja paljud teised. Üks liides igale AI-le – ükski ei vaja eraldi oma.

Mõelge MCP-st kui universaalsest pistikupesast: programm on pesa ja iga AI-rakendus toob sama pistiku.

> Alates 1.1.0.

## Sisselülitamine (2 klõpsu)

1. *Sätted → AI-abilised (MCP) → Luba AI-abilised.*
2. Klõpsake **Ühenda Claude** → **Ava laiendus Claude'is** ja kinnitage Claude’is *Installi*. Mõni teine AI-rakendus: **Teised AI-rakendused…**, valige see ja kopeerige näidatud tekst.
3. Aken näitab kolme tuld; kolmas läheb roheliseks kohe, kui Claude on seal käinud. Küsige Claude’ilt: *„Kui kaugel mu Steami teek on?“*

Hoidke programm töös: AI räägib sellega, kuni see on lahti. Kui see on suletud, saab AI selge vastuse, et programm tuleb käivitada.

Alates 1.5.6 ühendub Claude oma väikese laienduse kaudu. See ei käivita ega lukusta programmi kunagi, nii et see ei saa värskendust takistada. Uusim fail on igas väljalaskes (*Claude extension*, `.mcpb`).

**Teine võimalus: pluginana (Claude Code, vahekaart Kood):** Claude’is: + → Plugins → Add marketplace, kleepige `Rheinwolf/steam-idle-automation`, siis Install. Või terminalis: `claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

### Olekurida ja `/sia-reload`

- **Olekurida** (Claude Code ja Claude’i rakenduse vahekaart *Kood*): sisestusvälja kohal on teade, et Steam Idle Automation on laaditud ja töötab, ning väike ülevaade programmi keeles. `/sia-bar` loetleb kõik valikud: kompaktne või täielik, millised arvud, kui sageli vaadatakse, keel. Claude’i tavaline vestlusaken sellist rida näidata ei saa.
- **`/sia-reload`** pingib programmi ja Claude ütleb teile otse, teie keeles, mis töötab ja mis mitte. Tavalises vestluses küsige lihtsalt: *„Kontrolli ühendust programmiga Steam Idle Automation.“*
- **Värskendused:** plugin ja laiendus töötavad edasi, kui programm on suletud või seda värskendatakse, ja leiavad selle ise uuesti üles. Claude, mis pole programmist kunagi kuulnud, saab selle lühitutvustuse, isegi kui programm on suletud.

## Milline AI-rakendus, milline tee?

| AI-rakendus | Kuidas | Kust |
|---|---|---|
| Claude Desktop | nupp *Ühenda Claude* | laiendus, midagi pole vaja tippida |
| Claude Code | üks rida terminalis (`claude mcp add …`) | *Teised AI-rakendused…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | kleepige JSON nende faili `mcp.json`/`settings.json` | *Teised AI-rakendused…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *Teised AI-rakendused…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *Teised AI-rakendused…* |
| rakendused, mis võtavad ainult URL-i | `http://127.0.0.1:8766/mcp` + päis `Authorization: Bearer <key>` | *Teised AI-rakendused… → teised rakendused* |

Pilves olevad veebisaidid (chatgpt.com, gemini.google.com) ei pääse otse teie arvutisse. Kasutage ülal nimetatud arvuti- või käsurearakendusi.

## Mida AI oskab

**Alati (ainult lugemine):** kõigi kolme režiimi olek koos järelejäänud ajaga · otsing suurtes loendites (tuhanded mängud) nime, oleku, edenemise, tundide või avamata saavutuste järgi · loendi statistika · ühe mängu leidmine kõikjalt · logi (saladused välja filtreeritud) · sündmused (käitus lõppes, siht käes, paketid lisatud) · see juhend 40 keeles.

**Ainult valikuga *Luba juhtimine*:** mänguaja, saavutuste ja tasuta pakettide käivitamine/peatamine · teegi uuesti laadimine · mänge korraga · ühe mängu käivitamine/peatamine. Saavutused vajavad lisaks teie *Jah*-sõna vestluses: AI peab enne küsima.

## Turvalisus

- **Vaikimisi väljas.** Juhtimine on teine, eraldi lüliti (küsib ühe korra).
- Kuulab **ainult aadressil 127.0.0.1** – miski teie võrgus ega internetis sellele ligi ei pääse.
- Vajab **oma võtit** (mitte telefoni koodi). 10 valet võtit lukustavad selle minutiks. *Uus võti* lõikab ära URL-i kasutavad rakendused; `--mcp` kaudu ühendatud rakendused loevad võtme programmist ise.
- Ei anna kunagi välja Steam Web API võtit, sisselogimisküpsiseid, telefoni koodi ega selle saladust. Logiread filtreeritakse.
- Veebilehed ei saa seda kuritarvitada (võõrast päritolust tulevatest päringutest keeldutakse).

## Uudishimulikele

| | |
|---|---|
| Otspunkt | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, JSON-vastused), port jaotises *Sätted* |
| stdio | `SteamIdleAutomation.exe --mcp` (lähtekoodist: `python -m steam_idle.mcp_stdio`) |
| Tööriistad | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · juhtimine: `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Ressursid | `sia://status`, `sia://help/<lang>/<page>` |
| Viibad | `status_report`, `what_next` |
| Claude’i plugin | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

Üksikasjad arendajatele: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
