# Cúntóirí AI (MCP) 🤖

Cuir ceist ar AI faoi d’idláil in ionad cliceáil trí liostaí: *“Cé chomh fada is atá mo leabharlann?”*, *“Cé na 10 gcluiche is gaire do bheith déanta?”*, *“Cén fáth a bhfuil Pacáistí saor in aisce ar sos?”*, *“Conas a oibríonn an sprioc phraghais?”* – agus, má cheadaíonn tú é, *“Stop Am imeartha”*.

Labhraíonn an clár **MCP** (Model Context Protocol), an caighdeán oscailte a thuigeann Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio agus go leor eile. Comhéadan amháin do gach AI – ní theastaíonn a cheann féin ó cheann ar bith acu.

Smaoinigh ar MCP mar shoicéad cumhachta uilíoch: is é an clár an soicéad, tugann gach aip AI an phlocóid chéanna léi.

> Ó 1.1.0.

## Cas air é (2 chliceáil)

1. *Socruithe → Cúntóirí AI (MCP) → Ceadaigh cúntóirí AI.*
2. Cliceáil **Ceangail Claude** → **Oscail an eisínteacht in Claude** agus deimhnigh *Suiteáil* in Claude. Aip AI eile: **Aipeanna AI eile…**, roghnaigh í agus cóipeáil an téacs a thaispeánann sé.
3. Taispeánann an fhuinneog trí lampa; éiríonn an tríú ceann glas a luaithe a bhí Claude ann. Cuir ceist ar Claude: *“Cé chomh fada is atá mo leabharlann Steam?”*

Coinnigh an clár ag rith: labhraíonn an AI leis fad atá sé oscailte. Má tá sé dúnta, faigheann an AI freagra soiléir “tosaigh an clár, le do thoil”.

Ó 1.5.6 ceanglaíonn Claude trína eisínteacht bheag féin. Ní thosaíonn sí an clár ná ní chuireann sí glas air riamh, mar sin ní féidir léi bac a chur ar nuashonrú. Tá an comhad is nuaí i ngach eisiúint (*Claude extension*, `.mcpb`).

**Bealach eile: mar bhreiseán (Claude Code, cluaisín Code):** In Claude: + → Plugins → Add marketplace, greamaigh `Rheinwolf/steam-idle-automation`, ansin Install. Nó i dteirminéal: `claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

### Líne stádais agus `/sia-reload`

- **Líne stádais** (Claude Code agus cluaisín *Code* na haipe Claude): os cionn an leid léann tú *Steam Idle Automation lódáilte agus ag rith* agus forbhreathnú beag, i dteanga an chláir. Liostaíonn `/sia-bar` gach rogha: dlúth nó iomlán, cé na huimhreacha, cé chomh minic a fhéachann sé, teanga. Ní féidir le gnáthfhuinneog chomhrá Claude líne den sórt sin a thaispeáint.
- Cuireann **`/sia-reload`** ping ar an gclár, agus insíonn Claude duit beo, i do theanga, cad a oibríonn agus cad nach n-oibríonn. Sa ghnáthchomhrá níl le déanamh ach fiafraí: *“Seiceáil an nasc le Steam Idle Automation.”*
- **Nuashonruithe:** leanann an breiseán agus an eisínteacht ag rith fad atá an clár dúnta nó á nuashonrú agus aimsíonn siad arís leo féin é. Faigheann Claude nár chuala trácht riamh ar an gclár próifíl ghearr de, fiú fad atá sé dúnta.

## Cén aip AI, cén bealach?

| Aip AI | Conas | Cén áit |
|---|---|---|
| Claude Desktop | cnaipe *Ceangail Claude* | eisínteacht, gan aon rud le clóscríobh |
| Claude Code | líne amháin i dteirminéal (`claude mcp add …`) | *Aipeanna AI eile…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | greamaigh JSON ina `mcp.json`/`settings.json` | *Aipeanna AI eile…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *Aipeanna AI eile…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *Aipeanna AI eile…* |
| aipeanna nach nglacann ach le URL | `http://127.0.0.1:8766/mcp` + ceanntásc `Authorization: Bearer <key>` | *Aipeanna AI eile… → Aipeanna eile* |

Ní féidir le suíomhanna gréasáin sa scamall (chatgpt.com, gemini.google.com) teacht ar do ríomhaire go díreach. Úsáid na haipeanna deisce nó líne na n-orduithe thuas.

## Cad is féidir leis an AI a dhéanamh

**I gcónaí (léamh amháin):** stádas na dtrí mhód le ham fágtha · cuardaigh na liostaí móra (na mílte cluiche) de réir ainm, staide, dul chun cinn, uaireanta nó éachtaí oscailte · staitisticí liosta · aimsigh cluiche amháin i ngach áit · an loga (rúin scagtha amach) · imeachtaí (rith críochnaithe, sprioc sroichte, pacáistí curtha leis) · an lámhleabhar seo i 41 theanga.

**Le rialú ceadaithe amháin:** tosaigh/stop Am imeartha, Éachtaí agus Pacáistí saor in aisce · athlódáil an leabharlann · cluichí ag an am céanna · tosaigh/stop cluiche amháin. Ina theannta sin teastaíonn *tá* uaitse sa chomhrá d’éachtaí: caithfidh an AI fiafraí ar dtús.

## Slándáil

- **Múchta de réir réamhshocraithe.** Is lasc eile ar leith é an rialú (fiafraíonn sé uair amháin).
- Éisteann sé ar **127.0.0.1 amháin** – ní féidir le haon rud ar do líonra ná ar an idirlíon teacht air.
- Teastaíonn a **eochair féin** uaidh (ní cód an fhóin). Cuireann 10 n-eochair mhícheart glas air ar feadh nóiméid. Gearrann *Eochair nua* aipeanna a úsáideann an URL amach; léann aipeanna atá ceangailte trí `--mcp` an eochair ón gclár leo féin.
- Ní thugann sé eochair Steam Web API, fianáin logála isteach, cód an fhóin ná a rún amach riamh. Scagtar línte loga.
- Ní féidir le leathanaigh ghréasáin mí-úsáid a bhaint as (diúltaítear d’iarratais ó fhoinsí coimhthíocha).

## Dóibh siúd atá fiosrach

| | |
|---|---|
| Críochphointe | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, freagraí JSON), port sna *Socruithe* |
| stdio | `SteamIdleAutomation.exe --mcp` (ón bhfoinse: `python -m steam_idle.mcp_stdio`) |
| Uirlisí | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · rialú: `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Acmhainní | `sia://status`, `sia://help/<lang>/<page>` |
| Leideanna | `status_report`, `what_next` |
| Breiseán Claude | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

Sonraí d’fhorbróirí: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
