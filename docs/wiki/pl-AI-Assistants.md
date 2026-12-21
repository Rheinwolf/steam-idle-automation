# Asystenci AI (MCP) 🤖

Zapytaj AI zamiast przeklikiwać listy: *„Jak daleko jest moja biblioteka?”*, *„Które 10 gier jest prawie gotowych?”*, *„Dlaczego Free Packages ma przerwę?”*, *„Jak działa cel cenowy?”* – a jeśli pozwolisz, *„Zatrzymaj czas gry”*.

Program mówi **MCP** (Model Context Protocol) – otwartym standardem, który rozumieją Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio i wiele innych. Jeden interfejs dla każdej AI – żadna nie potrzebuje własnego.

Pomyśl o MCP jak o uniwersalnym gniazdku: program jest gniazdkiem, każda aplikacja AI przynosi tę samą wtyczkę.

> W obu programach: Python od 3.5.3, Flutter od 3.9.9.

## Włączanie (2 kliknięcia)

1. *Ustawienia → Asystenci AI (MCP) → Zezwól asystentom AI.*
2. Kliknij **Połącz Claude** → **Otwórz rozszerzenie w Claude** i potwierdź *Zainstaluj* w Claude. Inna aplikacja AI: **Inne aplikacje AI…**, wybierz ją i skopiuj pokazany tekst.
3. Okno pokazuje trzy lampki; trzecia robi się zielona, gdy Claude się zgłosi. Zapytaj Claude: *„Jak daleko jest moja biblioteka Steam?”*

Zostaw program włączony: AI rozmawia z nim, dopóki działa. Gdy jest zamknięty, AI dostaje jasną odpowiedź „uruchom program”.

Od 3.9.9 Claude łączy się przez własne małe rozszerzenie. Nigdy nie uruchamia ani nie blokuje programu, więc nie może przeszkodzić w aktualizacji. Najnowszy plik jest w każdym wydaniu (*Claude extension*, `.mcpb`).

**Inny sposób: jako wtyczka (Claude Code, karta Code):** W Claude: + → Plugins → Add marketplace, wklej `Rheinwolf/steam-idle-automation`, potem Install. Albo w terminalu: `claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

### Wiersz stanu i `/sia-reload`

- **Wiersz stanu** (Claude Code i karta *Code* w aplikacji Claude): nad polem wpisywania widzisz *Steam Idle Automation wczytany i działa* i mały przegląd, w języku programu. `/sia-bar` pokazuje wszystkie opcje: zwięzły lub pełny, które liczby, jak często sprawdza, język. Zwykłe okno czatu Claude nie może pokazać takiego wiersza.
- **`/sia-reload`** odzywa się do programu, a Claude na żywo, w Twoim języku, mówi, co działa, a co nie. W zwykłym czacie po prostu poproś: *„Sprawdź połączenie ze Steam Idle Automation.”*
- **Aktualizacje:** wtyczka i rozszerzenie działają dalej, gdy program jest zamknięty lub aktualizowany, i potem same go odnajdują. Claude, który nigdy nie słyszał o programie, dostaje jego krótki opis, nawet gdy jest zamknięty.

## Która aplikacja, który sposób?

| Aplikacja AI | Jak | Gdzie |
|---|---|---|
| Claude Desktop | przycisk *Połącz Claude* | rozszerzenie, nic do wpisywania |
| Claude Code | jedna linia w terminalu (`claude mcp add …`) | *Inne aplikacje AI…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | wklej JSON do ich `mcp.json`/`settings.json` | *Inne aplikacje AI…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *Inne aplikacje AI…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *Inne aplikacje AI…* |
| aplikacje przyjmujące tylko URL | `http://127.0.0.1:8766/mcp` + header `Authorization: Bearer <key>` | *Inne aplikacje AI…* |

Strony w chmurze (chatgpt.com, gemini.google.com) nie dosięgną twojego komputera bezpośrednio. Użyj aplikacji desktopowych lub wiersza poleceń powyżej.

## Co potrafi AI

**Zawsze (tylko odczyt):** stan wszystkich trzech trybów z pozostałym czasem · przeszukiwanie dużych list (tysiące gier) wg nazwy, stanu, postępu, godzin lub otwartych osiągnięć · statystyki listy · znalezienie gry wszędzie · dziennik (sekrety odfiltrowane) · zdarzenia (przebieg zakończony, cel osiągnięty, dodane pakiety) · ta instrukcja w 17 językach.

**Tylko z *Zezwól na sterowanie*:** start/stop Czasu gry, Osiągnięć i Free Packages · ponowne wczytanie biblioteki · gry jednocześnie · start/stop jednej gry. Osiągnięcia wymagają dodatkowo twojego *tak* na czacie: AI musi najpierw zapytać.

## Bezpieczeństwo

- **Domyślnie wyłączone.** Sterowanie to drugi, osobny przełącznik (pyta raz).
- Nasłuchuje **tylko na 127.0.0.1** – nic w twojej sieci ani w internecie go nie dosięgnie.
- Wymaga **własnego klucza** (nie kodu telefonu). 10 złych kluczy blokuje na minutę. *Nowy klucz* odcina aplikacje używające URL; połączone przez `--mcp` same odczytują klucz.
- Nigdy nie wydaje klucza Steam Web API, ciasteczek logowania, kodu telefonu ani jego sekretu. Linie dziennika są filtrowane.
- Strony WWW nie mogą go nadużyć (żądania z obcych źródeł są odrzucane).

## Dla ciekawskich

| | |
|---|---|
| Endpoint | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, JSON) |
| stdio | `SteamIdleAutomation.exe --mcp` (`python -m steam_idle.mcp_stdio`) |
| Tools | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Resources | `sia://status`, `sia://help/<lang>/<page>` |
| Prompts | `status_report`, `what_next` |
| Claude plugin | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

Szczegóły dla programistów: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
