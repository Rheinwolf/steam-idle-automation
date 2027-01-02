# Pomočniki UI (MCP) 🤖

O svojem idlanju vprašajte umetno inteligenco, namesto da bi klikali po seznamih: *»Kako daleč je moja knjižnica?«*, *»Katerih 10 iger je najbližje koncu?«*, *»Zakaj so brezplačni paketi začasno ustavljeni?«*, *»Kako deluje ciljna cena?«* – in, če to dovolite, *»Ustavi čas igranja«*.

Program govori **MCP** (Model Context Protocol), odprti standard, ki ga razumejo Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio in številni drugi. En vmesnik za vsako UI – nobena ne potrebuje svojega.

MCP si predstavljajte kot univerzalno vtičnico: program je vtičnica, vsak program UI pa prinese isti vtič.

> Od različice 1.1.0.

## Vklop (2 klika)

1. *Nastavitve → Pomočniki UI (MCP) → Dovoli pomočnike UI.*
2. Kliknite **Poveži Claude** → **Odpri razširitev v Claude** in v Claude potrdite *Install*. Drug program UI: **Drugi programi UI…**, izberite ga in kopirajte besedilo, ki ga pokaže.
3. Okno pokaže tri lučke; tretja postane zelena takoj, ko je Claude bil tu. Vprašajte Claude: *»Kako daleč je moja knjižnica Steam?«*

Program naj ostane odprt: UI govori z njim, dokler je odprt. Če je zaprt, UI dobi jasen odgovor »zaženite program«.

Od različice 1.5.6 se Claude poveže prek svoje majhne razširitve. Programa nikoli ne zažene in ne zaklene, zato ne more ovirati posodobitve. Najnovejša datoteka je v vsaki izdaji (*Claude extension*, `.mcpb`).

**Še en način: kot vtičnik (Claude Code, zavihek Code):** v Claude: + → Plugins → Add marketplace, prilepite `Rheinwolf/steam-idle-automation`, nato Install. Ali v terminalu: `claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

### Vrstica stanja in `/sia-reload`

- **Vrstica stanja** (Claude Code in zavihek *Code* v aplikaciji Claude): nad vnosnim poljem v jeziku programa piše, da je *Steam Idle Automation naložen in teče*, z majhnim pregledom. `/sia-bar` našteje vse možnosti: strnjeno ali polno, katere številke, kako pogosto pogleda, jezik. Običajno okno za pogovor v Claude takšne vrstice ne more pokazati.
- **`/sia-reload`** pokliče program in Claude vam v živo in v vašem jeziku pove, kaj deluje in kaj ne. V običajnem pogovoru samo vprašajte: *»Preveri povezavo s Steam Idle Automation.«*
- **Posodobitve:** vtičnik in razširitev tečeta naprej, medtem ko je program zaprt ali se posodablja, in ga sama spet najdeta. Claude, ki za program še nikoli ni slišal, dobi njegov kratek opis, tudi ko je zaprt.

## Kateri program UI, kateri način?

| Program UI | Kako | Od kod |
|---|---|---|
| Claude Desktop | gumb *Poveži Claude* | razširitev, ničesar ni treba tipkati |
| Claude Code | ena vrstica v terminalu (`claude mcp add …`) | *Drugi programi UI…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | prilepite JSON v njihov `mcp.json`/`settings.json` | *Drugi programi UI…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *Drugi programi UI…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *Drugi programi UI…* |
| programi, ki sprejmejo samo URL | `http://127.0.0.1:8766/mcp` + glava `Authorization: Bearer <key>` | *Drugi programi UI… → Drugi programi* |

Spletne strani v oblaku (chatgpt.com, gemini.google.com) vašega računalnika ne morejo doseči neposredno. Uporabite zgornje namizne programe ali programe za ukazno vrstico.

## Kaj zmore UI

**Vedno (samo branje):** stanje vseh treh načinov s preostalim časom · iskanje po velikih seznamih (na tisoče iger) po imenu, stanju, napredku, urah ali odprtih dosežkih · statistika seznama · iskanje ene igre povsod · dnevnik (skrivnosti so izločene) · dogodki (tek končan, cilj dosežen, paketi dodani) · ta priročnik v 39 jezikih.

**Samo z možnostjo *Dovoli upravljanje*:** zagon/ustavitev časa igranja, dosežkov in brezplačnih paketov · ponovno nalaganje knjižnice · iger hkrati · zagon/ustavitev posamezne igre. Dosežki dodatno potrebujejo vaš *da* v klepetu: UI mora najprej vprašati.

## Varnost

- **Privzeto izklopljeno.** Upravljanje je drugo, ločeno stikalo (vpraša enkrat).
- Posluša **samo na 127.0.0.1** – do njega ne more nič iz vašega omrežja ali interneta.
- Potrebuje **svoj ključ** (ne kode telefona). 10 napačnih ključev ga zaklene za eno minuto. *Nov ključ* odklopi programe, ki uporabljajo URL; programi, povezani prek `--mcp`, ključ sami preberejo iz programa.
- Nikoli ne izda ključa spletnega API-ja Steam, prijavnih piškotkov, kode telefona ali njene skrivnosti. Vrstice dnevnika so filtrirane.
- Spletne strani ga ne morejo zlorabiti (zahteve s tujih izvorov so zavrnjene).

## Za radovedne

| | |
|---|---|
| Končna točka | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, odgovori JSON), vrata v *Nastavitvah* |
| stdio | `SteamIdleAutomation.exe --mcp` (iz izvorne kode: `python -m steam_idle.mcp_stdio`) |
| Orodja | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · upravljanje: `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Viri | `sia://status`, `sia://help/<lang>/<page>` |
| Pozivi | `status_report`, `what_next` |
| Vtičnik za Claude | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

Podrobnosti za razvijalce: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
