# KI-Assistenten (MCP) 🤖

Frag eine KI nach deinem Idlen, statt dich durch Listen zu klicken: *„Wie weit ist meine Bibliothek?“*, *„Welche 10 Spiele sind fast fertig?“*, *„Warum pausiert Free Packages?“*, *„Wie funktioniert das Preis-Ziel?“* – und, wenn du es erlaubst, *„Stopp die Spielzeit“*.

Das Programm spricht **MCP** (Model Context Protocol), den offenen Standard, den Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio und viele mehr verstehen. Eine Schnittstelle für jede KI – keine braucht eine eigene.

Stell dir MCP wie eine Universal-Steckdose vor: Das Programm ist die Steckdose, jede KI-App bringt denselben Stecker mit.

> In beiden Programmen: Python seit 3.5.3, Flutter seit 3.9.9.

## Einschalten (2 Klicks)

1. *Einstellungen → KI-Assistenten (MCP) → KI-Assistenten erlauben.*
2. Auf **Claude verbinden** → **Erweiterung in Claude öffnen** klicken und in Claude *Installieren* bestätigen. Andere KI-App: **Andere KI-Apps…**, App wählen und den angezeigten Text kopieren.
3. Das Fenster zeigt drei Lampen; die dritte wird grün, sobald Claude da war. Frag Claude: *„Wie weit ist meine Steam-Bibliothek?“*

Lass das Programm laufen: Die KI redet mit ihm, solange es offen ist. Ist es zu, bekommt die KI eine klare Antwort „bitte das Programm starten“.

Seit 3.9.9 verbindet sich Claude über eine eigene kleine Erweiterung. Sie startet oder sperrt das Programm nie und kann deshalb kein Update blockieren. Die neueste Datei liegt in jedem Release (*Claude extension*, `.mcpb`).

**Anderer Weg: als Plugin (Claude Code, Reiter „Code“):** In Claude: + → Plugins → Marketplace hinzufügen, `Rheinwolf/steam-idle-automation` einfügen, dann Installieren. Oder im Terminal: `claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

### Statuszeile und `/sia-reload`

- **Statuszeile** (Claude Code und der Bereich *Code* der Claude-App): Über der Eingabe steht *Steam Idle Automation geladen und läuft* und eine kleine Übersicht, in der Sprache des Programms. `/sia-bar` zeigt alle Optionen: kompakt oder ausführlich, welche Zahlen, wie oft nachgesehen wird, Sprache. Im normalen Chatfenster kann Claude so eine Zeile nicht anzeigen.
- **`/sia-reload`** pingt das Programm an, und Claude sagt dir live in deiner Sprache, was funktioniert und was nicht. Im normalen Chat einfach fragen: *„Prüf die Verbindung zu Steam Idle Automation.“*
- **Updates:** Plugin und Erweiterung laufen weiter, während das Programm zu ist oder aktualisiert wird, und finden es danach von selbst wieder. Ein Claude, der das Programm noch nie gesehen hat, bekommt einen kurzen Steckbrief, auch wenn es gerade zu ist.

## Welche KI-App, welcher Weg?

| KI-App | Wie | Wo |
|---|---|---|
| Claude Desktop | Knopf *Claude verbinden* | Erweiterung, nichts einzutippen |
| Claude Code | eine Zeile im Terminal (`claude mcp add …`) | *Andere KI-Apps…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | JSON in deren `mcp.json`/`settings.json` einfügen | *Andere KI-Apps…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *Andere KI-Apps…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *Andere KI-Apps…* |
| Apps, die nur eine URL nehmen | `http://127.0.0.1:8766/mcp` + header `Authorization: Bearer <key>` | *Andere KI-Apps…* |

Webseiten in der Cloud (chatgpt.com, gemini.google.com) erreichen deinen PC nicht direkt. Nimm die Desktop- oder Kommandozeilen-Apps oben.

## Was die KI kann

**Immer (nur lesen):** Stand aller drei Modi mit Restzeit · die großen Listen (Tausende Spiele) nach Name, Status, Fortschritt, Stunden oder offenen Achievements durchsuchen · Statistik einer Liste · ein Spiel überall finden · das Protokoll (Geheimnisse gefiltert) · Ereignisse (Lauf fertig, Ziel erreicht, Pakete dazu) · dieses Handbuch in 17 Sprachen.

**Nur mit *Steuern erlauben*:** Spielzeit, Achievements und Free Packages starten/stoppen · Bibliothek neu laden · Spiele gleichzeitig · ein Spiel starten/stoppen. Achievements brauchen zusätzlich dein *Ja* im Chat: Die KI muss vorher fragen.

## Sicherheit

- **Standardmäßig aus.** Steuern ist ein zweiter, eigener Schalter (fragt einmal nach).
- Lauscht **nur auf 127.0.0.1** – nichts in deinem Netzwerk oder im Internet kommt heran.
- Braucht einen **eigenen Schlüssel** (nicht den Handy-Code). 10 falsche Schlüssel sperren für eine Minute. *Neuer Schlüssel* trennt Apps, die die URL nutzen; über `--mcp` verbundene Apps holen sich den Schlüssel selbst aus dem Programm.
- Gibt nie den Steam-Web-API-Schlüssel, Login-Cookies, den Handy-Code oder dessen Geheimnis heraus. Protokollzeilen werden gefiltert.
- Webseiten können es nicht missbrauchen (Anfragen fremder Herkunft werden abgelehnt).

## Für Neugierige

| | |
|---|---|
| Endpoint | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, JSON) |
| stdio | `SteamIdleAutomation.exe --mcp` (`python -m steam_idle.mcp_stdio`) |
| Tools | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Resources | `sia://status`, `sia://help/<lang>/<page>` |
| Prompts | `status_report`, `what_next` |
| Claude plugin | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

Details für Entwickler: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
