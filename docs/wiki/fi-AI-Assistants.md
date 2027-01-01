# Tekoälyavustajat (MCP) 🤖

Kysy tekoälyltä idlauksestasi luetteloiden selaamisen sijaan: *”Miten pitkällä kirjastoni on?”*, *”Mitkä 10 peliä ovat lähimpänä valmista?”*, *”Miksi Ilmaispaketit on tauolla?”*, *”Miten hintatavoite toimii?”* – ja jos sallit sen, *”Pysäytä Peliaika”*.

Ohjelma puhuu **MCP:tä** (Model Context Protocol), avointa standardia, jota Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio ja monet muut ymmärtävät. Yksi rajapinta jokaiselle tekoälylle – mikään niistä ei tarvitse omaansa.

Ajattele MCP:tä yleispistorasiana: ohjelma on pistorasia, ja jokainen tekoälysovellus tuo saman pistokkeen.

> Versiosta 1.1.0 alkaen.

## Ota käyttöön (2 napsautusta)

1. *Asetukset → Tekoälyavustajat (MCP) → Salli tekoälyavustajat.*
2. Napsauta **Yhdistä Claude** → **Avaa laajennus Claudessa** ja vahvista *Asenna* Claudessa. Muu tekoälysovellus: **Muut tekoälysovellukset…**, valitse se ja kopioi näytetty teksti.
3. Ikkunassa on kolme merkkivaloa; kolmas muuttuu vihreäksi heti, kun Claude on käynyt siellä. Kysy Claudelta: *”Miten pitkällä Steam-kirjastoni on?”*

Pidä ohjelma käynnissä: tekoäly keskustelee sen kanssa, kun se on auki. Jos se on suljettu, tekoäly saa selkeän vastauksen ”käynnistä ohjelma”.

Versiosta 1.5.6 alkaen Claude yhdistyy oman pienen laajennuksensa kautta. Se ei koskaan käynnistä eikä lukitse ohjelmaa, joten se ei voi estää päivitystä. Uusin tiedosto on jokaisessa julkaisussa (*Claude-laajennus*, `.mcpb`).

**Toinen tapa: liitännäisenä (Claude Code, Koodi-välilehti):** Claudessa: + → Plugins → Add marketplace, liitä `Rheinwolf/steam-idle-automation` ja valitse sitten Install. Tai päätteessä: `claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

### Tilarivi ja `/sia-reload`

- **Tilarivi** (Claude Code ja Claude-sovelluksen *Koodi*-välilehti): syötekentän yläpuolella lukee, että *Steam Idle Automation on ladattu ja käynnissä*, ja näkyy pieni yleiskatsaus ohjelman kielellä. `/sia-bar` luettelee kaikki vaihtoehdot: tiivis tai täysi, mitkä luvut, kuinka usein se katsoo, kieli. Clauden tavallinen keskusteluikkuna ei voi näyttää tällaista riviä.
- **`/sia-reload`** kokeilee yhteyttä ohjelmaan, ja Claude kertoo sinulle elävästi omalla kielelläsi, mikä toimii ja mikä ei. Tavallisessa keskustelussa pyydä vain: *”Tarkista yhteys Steam Idle Automationiin.”*
- **Päivitykset:** liitännäinen ja laajennus pysyvät käynnissä, kun ohjelma on suljettuna tai sitä päivitetään, ja löytävät sen taas itse. Claude, joka ei ole koskaan kuullut ohjelmasta, saa siitä lyhyen kuvauksen, vaikka ohjelma olisi suljettu.

## Mikä tekoälysovellus, mikä tapa?

| Tekoälysovellus | Miten | Mistä |
|---|---|---|
| Claude Desktop | painike *Yhdistä Claude* | laajennus, ei mitään kirjoitettavaa |
| Claude Code | yksi rivi päätteessä (`claude mcp add …`) | *Muut tekoälysovellukset…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | liitä JSON niiden tiedostoon `mcp.json`/`settings.json` | *Muut tekoälysovellukset…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *Muut tekoälysovellukset…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *Muut tekoälysovellukset…* |
| sovellukset, jotka ottavat vain URL-osoitteen | `http://127.0.0.1:8766/mcp` + otsake `Authorization: Bearer <key>` | *Muut tekoälysovellukset… → Muut sovellukset* |

Pilvessä toimivat verkkosivustot (chatgpt.com, gemini.google.com) eivät pääse suoraan tietokoneellesi. Käytä yllä olevia työpöytä- tai komentorivisovelluksia.

## Mitä tekoäly voi tehdä

**Aina (vain luku):** kaikkien kolmen tilan tilanne jäljellä olevine aikoineen · suurten luetteloiden (tuhansia pelejä) haku nimen, tilan, edistymisen, tuntien tai avoimien saavutusten mukaan · luettelon tilastot · yhden pelin etsiminen kaikkialta · loki (salaisuudet suodatettu) · tapahtumat (ajo valmis, tavoite saavutettu, paketteja lisätty) · tämä käyttöohje 33 kielellä.

**Vain valinnalla *Salli ohjaus*:** Peliajan, Saavutusten ja Ilmaispakettien käynnistys/pysäytys · kirjaston uudelleenlataus · pelejä kerralla · yhden pelin käynnistys/pysäytys. Saavutukset vaativat lisäksi sinulta vastauksen *kyllä* keskustelussa: tekoälyn on kysyttävä ensin.

## Turvallisuus

- **Oletuksena pois käytöstä.** Ohjaus on toinen, erillinen kytkin (kysyy kerran).
- Kuuntelee **vain osoitetta 127.0.0.1** – mikään verkossasi tai internetissä ei tavoita sitä.
- Tarvitsee **oman avaimensa** (ei puhelimen koodia). 10 väärää avainta lukitsee sen minuutiksi. *Uusi avain* katkaisee yhteyden sovelluksilta, jotka käyttävät URL-osoitetta; `--mcp`-valitsimella yhdistetyt sovellukset lukevat avaimen ohjelmasta itse.
- Ei koskaan luovuta Steam Web API -avainta, kirjautumisevästeitä, puhelimen koodia tai sen salaisuutta. Lokin rivit suodatetaan.
- Verkkosivut eivät voi käyttää sitä väärin (vieraista lähteistä tulevat pyynnöt torjutaan).

## Uteliaille

| | |
|---|---|
| Päätepiste | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, JSON-vastaukset), portti kohdassa *Asetukset* |
| stdio | `SteamIdleAutomation.exe --mcp` (lähdekoodista: `python -m steam_idle.mcp_stdio`) |
| Työkalut | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · ohjaus: `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Resurssit | `sia://status`, `sia://help/<lang>/<page>` |
| Kehotteet | `status_report`, `what_next` |
| Claude-liitännäinen | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

Yksityiskohdat kehittäjille: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
