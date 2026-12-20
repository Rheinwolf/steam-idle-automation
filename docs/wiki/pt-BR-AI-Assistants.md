# Assistentes de IA (MCP) 🤖

Pergunte a uma IA em vez de percorrer listas: *“Como está minha biblioteca?”*, *“Quais 10 jogos estão quase prontos?”*, *“Por que o Free Packages está pausado?”*, *“Como funciona a meta de preço?”* – e, se você permitir, *“Pare o tempo de jogo”*.

O programa fala **MCP** (Model Context Protocol), o padrão aberto que Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio e muitos outros entendem. Uma interface para todas as IAs – nenhuma precisa da sua própria.

Pense no MCP como uma tomada universal: o programa é a tomada, cada app de IA traz o mesmo plugue.

> Edição Python (desde 3.5.3). A edição Flutter virá depois.

## Ativar (2 cliques)

1. *Configurações → Assistentes de IA (MCP) → Permitir assistentes de IA.*
2. Clique em **Conectar Claude Desktop** – ou **Outros apps de IA…**, escolha seu app e copie o texto exibido.
3. Feche o app de IA por completo e abra de novo. Pergunte: *“Como está o Steam Idle Automation?”*

Deixe o programa aberto: a IA conversa com ele enquanto ele roda. Se estiver fechado, a IA recebe uma resposta clara “inicie o programa”.

Desde a 3.5.4 o botão também encontra versões novas do Claude Desktop, que guardam as configurações em `%LOCALAPPDATA%\Claude-Data\claude_<id>\` em vez de `%APPDATA%\Claude\`.

## Qual app, qual caminho?

| App de IA | Como | Onde |
|---|---|---|
| Claude Desktop | botão *Conectar Claude Desktop* | escrito para você |
| Claude Code | uma linha no terminal (`claude mcp add …`) | *Outros apps de IA…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | colar o JSON no `mcp.json`/`settings.json` deles | *Outros apps de IA…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *Outros apps de IA…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *Outros apps de IA…* |
| apps que só aceitam uma URL | `http://127.0.0.1:8766/mcp` + header `Authorization: Bearer <key>` | *Outros apps de IA…* |

Sites na nuvem (chatgpt.com, gemini.google.com) não alcançam seu PC diretamente. Use os apps de desktop ou de linha de comando acima.

## O que a IA pode fazer

**Sempre (somente leitura):** estado dos três modos com tempo restante · buscar nas listas grandes (milhares de jogos) por nome, estado, progresso, horas ou conquistas abertas · estatísticas de uma lista · achar um jogo em todo lugar · o log (segredos filtrados) · eventos (ciclo terminado, meta atingida, pacotes adicionados) · este manual em 17 idiomas.

**Só com *Permitir controle*:** iniciar/parar Tempo de jogo, Conquistas e Free Packages · recarregar a biblioteca · jogos ao mesmo tempo · iniciar/parar um jogo. Conquistas precisam ainda do seu *sim* no chat: a IA tem de perguntar antes.

## Segurança

- **Desligado por padrão.** O controle é um segundo interruptor separado (pede confirmação).
- Escuta **apenas em 127.0.0.1** – nada na sua rede ou na internet consegue alcançá-lo.
- Exige uma **chave própria** (não o código do celular). 10 chaves erradas bloqueiam por um minuto. *Nova chave* desconecta apps que usam a URL; os conectados via `--mcp` leem a chave sozinhos.
- Nunca entrega a chave da Steam Web API, cookies de login, o código do celular nem seu segredo. Linhas do log são filtradas.
- Páginas web não conseguem abusar dele (pedidos de origens externas são recusados).

## Para curiosos

| | |
|---|---|
| Endpoint | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, JSON) |
| stdio | `SteamIdleAutomation.exe --mcp` (`python -m steam_idle.mcp_stdio`) |
| Tools | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Resources | `sia://status`, `sia://help/<lang>/<page>` |
| Prompts | `status_report`, `what_next` |
| Claude skill | `integrations/claude-skill/` |

Detalhes para desenvolvedores: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
