# Asistentes de IA (MCP) 🤖

Pregunta a una IA en lugar de recorrer listas: *«¿Cómo va mi biblioteca?»*, *«¿Qué 10 juegos están casi terminados?»*, *«¿Por qué está en pausa Free Packages?»*, *«¿Cómo funciona el objetivo de precio?»* – y, si lo permites, *«Detén el tiempo de juego»*.

El programa habla **MCP** (Model Context Protocol), el estándar abierto que entienden Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio y muchos más. Una sola interfaz para todas las IA – ninguna necesita la suya propia.

Piensa en MCP como un enchufe universal: el programa es el enchufe y cada app de IA trae la misma clavija.

> En ambos programas: Python desde 3.5.3, Flutter desde 3.9.9.

## Activarlo (2 clics)

1. *Ajustes → Asistentes de IA (MCP) → Permitir asistentes de IA.*
2. Haz clic en **Conectar Claude** → **Abrir la extensión en Claude** y confirma *Instalar* en Claude. Otra app de IA: **Otras apps de IA…**, elígela y copia el texto que muestra.
3. La ventana muestra tres luces; la tercera se pone verde en cuanto Claude ha estado allí. Pregunta a Claude: *«¿Cómo va mi biblioteca de Steam?»*

Deja el programa abierto: la IA habla con él mientras está en marcha. Si está cerrado, la IA recibe una respuesta clara «inicia el programa».

Desde 3.9.9 Claude se conecta mediante su propia pequeña extensión. Nunca inicia ni bloquea el programa, así que no puede impedir una actualización. El archivo más reciente está en cada versión (*Claude extension*, `.mcpb`).

**Otra forma: como plugin (Claude Code, pestaña Code):** En Claude: + → Plugins → Añadir marketplace, pega `Rheinwolf/steam-idle-automation` y luego Instalar. O en un terminal: `claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

### Línea de estado y `/sia-reload`

- **Línea de estado** (Claude Code y la pestaña *Code* de la app de Claude): sobre la entrada lees *Steam Idle Automation cargado y en marcha* y un pequeño resumen, en el idioma del programa. `/sia-bar` muestra todas las opciones: compacta o completa, qué cifras, cada cuánto mira, idioma. La ventana de chat normal de Claude no puede mostrar esta línea.
- **`/sia-reload`** contacta con el programa y Claude te cuenta en directo, en tu idioma, qué funciona y qué no. En el chat normal basta con pedir: *«Comprueba la conexión con Steam Idle Automation.»*
- **Actualizaciones:** el plugin y la extensión siguen funcionando mientras el programa está cerrado o se actualiza, y lo vuelven a encontrar solos. Un Claude que nunca ha oído hablar del programa recibe una breve presentación, incluso si está cerrado.

## ¿Qué app, qué método?

| App de IA | Cómo | Dónde |
|---|---|---|
| Claude Desktop | botón *Conectar Claude* | extensión, nada que escribir |
| Claude Code | una línea en una terminal (`claude mcp add …`) | *Otras apps de IA…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | pegar el JSON en su `mcp.json`/`settings.json` | *Otras apps de IA…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *Otras apps de IA…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *Otras apps de IA…* |
| apps que solo aceptan una URL | `http://127.0.0.1:8766/mcp` + header `Authorization: Bearer <key>` | *Otras apps de IA…* |

Las webs en la nube (chatgpt.com, gemini.google.com) no pueden llegar a tu PC directamente. Usa las apps de escritorio o de línea de comandos de arriba.

## Qué puede hacer la IA

**Siempre (solo lectura):** estado de los tres modos con tiempo restante · buscar en las listas grandes (miles de juegos) por nombre, estado, progreso, horas o logros pendientes · estadísticas de una lista · encontrar un juego en todas partes · el registro (secretos filtrados) · eventos (ciclo terminado, objetivo alcanzado, paquetes añadidos) · este manual en 17 idiomas.

**Solo con *Permitir control*:** iniciar/detener Tiempo de juego, Logros y Free Packages · recargar la biblioteca · juegos a la vez · iniciar/detener un juego. Los logros necesitan además tu *sí* en el chat: la IA debe preguntar antes.

## Seguridad

- **Desactivado por defecto.** El control es un segundo interruptor aparte (pide confirmación).
- Escucha **solo en 127.0.0.1** – nada de tu red ni de Internet puede alcanzarlo.
- Necesita su **propia clave** (no el código del móvil). 10 claves erróneas lo bloquean un minuto. *Nueva clave* desconecta las apps que usan la URL; las conectadas con `--mcp` leen la clave solas.
- Nunca entrega la clave de la Steam Web API, las cookies de sesión, el código del móvil ni su secreto. Las líneas del registro se filtran.
- Las páginas web no pueden abusar de él (se rechazan peticiones de orígenes ajenos).

## Para curiosos

| | |
|---|---|
| Endpoint | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, JSON) |
| stdio | `SteamIdleAutomation.exe --mcp` (`python -m steam_idle.mcp_stdio`) |
| Tools | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Resources | `sia://status`, `sia://help/<lang>/<page>` |
| Prompts | `status_report`, `what_next` |
| Claude plugin | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

Detalles para desarrolladores: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
