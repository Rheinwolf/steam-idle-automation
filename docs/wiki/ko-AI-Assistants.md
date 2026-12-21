# AI 어시스턴트 (MCP) 🤖

목록을 클릭하며 다니는 대신 AI에게 물어보세요: *“내 라이브러리는 얼마나 진행됐어?”*, *“거의 끝난 게임 10개는?”*, *“Free Packages가 왜 일시 정지됐어?”*, *“가격 목표는 어떻게 작동해?”* – 허용하면 *“플레이 시간 멈춰”*도 됩니다.

이 프로그램은 **MCP**(Model Context Protocol)를 사용합니다. Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio 등 많은 앱이 이해하는 개방형 표준입니다. 모든 AI에 인터페이스 하나 – 따로 만들 필요가 없습니다.

MCP를 만능 콘센트라고 생각하세요: 프로그램이 콘센트이고, 모든 AI 앱이 같은 플러그를 가져옵니다.

> 두 프로그램 모두 지원: Python은 3.5.3부터, Flutter는 3.9.9부터.

## 켜기 (클릭 2번)

1. *설정 → AI 어시스턴트(MCP) → AI 어시스턴트 허용.*
2. **Claude 연결** → **Claude에서 확장 프로그램 열기**을(를) 클릭하고 Claude에서 *설치*를 확인하세요. 다른 AI 앱: **다른 AI 앱…**에서 앱을 고르고 표시된 텍스트를 복사하세요.
3. 창에 램프 세 개가 있으며, Claude가 연결되면 세 번째가 초록색이 됩니다. Claude에게 물어보세요: *"내 Steam 라이브러리는 얼마나 진행됐어?"*

프로그램을 켜 두세요: AI는 프로그램이 실행 중일 때 대화합니다. 꺼져 있으면 AI는 “프로그램을 시작하세요”라는 명확한 답을 받습니다.

3.9.9부터 Claude는 자체 작은 확장 프로그램으로 연결됩니다. 프로그램을 시작하거나 잠그지 않으므로 업데이트를 막지 않습니다. 최신 파일은 모든 릴리스에 있습니다(*Claude extension*, `.mcpb`).

**다른 방법: 플러그인으로(Claude Code, Code 탭):** Claude에서 + → Plugins → Add marketplace, `Rheinwolf/steam-idle-automation` 붙여넣기, 그다음 Install. 또는 터미널에서: `claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

### 상태 줄과 `/sia-reload`

- **상태 줄**(Claude Code와 Claude 앱의 *Code* 탭): 입력란 위에 프로그램의 언어로 *Steam Idle Automation 로드됨, 실행 중* 과 간단한 개요가 표시됩니다. `/sia-bar` 는 모든 옵션을 보여 줍니다: 간단히 또는 전체, 표시할 숫자, 확인 주기, 언어. Claude의 일반 채팅 창에는 이런 줄을 표시할 수 없습니다.
- **`/sia-reload`** 는 프로그램을 호출하고, Claude가 무엇이 되고 무엇이 안 되는지 실시간으로 사용자의 언어로 알려 줍니다. 일반 채팅에서는 이렇게 요청하면 됩니다: *“Steam Idle Automation 연결을 확인해 줘.”*
- **업데이트:** 프로그램이 닫혀 있거나 업데이트되는 동안에도 플러그인과 확장 프로그램은 계속 실행되고, 이후 스스로 프로그램을 다시 찾습니다. 프로그램을 전혀 모르는 Claude도 프로그램이 닫혀 있을 때조차 짧은 소개를 받습니다.

## 어떤 앱, 어떤 방법?

| AI 앱 | 방법 | 위치 |
|---|---|---|
| Claude Desktop | *Claude 연결* 버튼 | 확장 프로그램, 입력할 것 없음 |
| Claude Code | 터미널에서 한 줄 (`claude mcp add …`) | *다른 AI 앱…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | JSON을 각 앱의 `mcp.json`/`settings.json`에 붙여 넣기 | *다른 AI 앱…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *다른 AI 앱…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *다른 AI 앱…* |
| URL만 받는 앱 | `http://127.0.0.1:8766/mcp` + header `Authorization: Bearer <key>` | *다른 AI 앱…* |

클라우드 웹사이트(chatgpt.com, gemini.google.com)는 PC에 직접 접근할 수 없습니다. 위의 데스크톱 앱이나 명령줄 앱을 사용하세요.

## AI가 할 수 있는 일

**항상 (읽기 전용):** 세 모드의 상태와 남은 시간 · 큰 목록(수천 개 게임)을 이름·상태·진행률·시간·남은 도전 과제로 검색 · 목록 통계 · 모든 목록에서 게임 찾기 · 로그(비밀 정보 제거) · 이벤트(실행 완료, 목표 도달, 패키지 추가) · 17개 언어로 된 이 설명서.

**「제어 허용」 시에만:** 플레이 시간·도전 과제·Free Packages 시작/중지 · 라이브러리 다시 불러오기 · 동시 게임 수 · 게임 하나 시작/중지. 도전 과제는 채팅에서 당신의 *예*가 추가로 필요합니다: AI가 먼저 물어봐야 합니다.

## 보안

- **기본값은 꺼짐.** 제어는 별도의 두 번째 스위치입니다(한 번 확인).
- **127.0.0.1에서만** 대기 – 네트워크나 인터넷에서는 접근할 수 없습니다.
- **전용 키**가 필요합니다(휴대폰 코드 아님). 10번 틀리면 1분간 잠금. *새 키*는 URL을 쓰는 앱을 끊고, `--mcp`로 연결된 앱은 키를 스스로 읽습니다.
- Steam Web API 키, 로그인 쿠키, 휴대폰 코드나 그 비밀 값은 절대 넘기지 않습니다. 로그 줄은 필터링됩니다.
- 웹 페이지가 악용할 수 없습니다(외부 출처의 요청은 거부).

## 궁금한 분들을 위해

| | |
|---|---|
| Endpoint | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, JSON) |
| stdio | `SteamIdleAutomation.exe --mcp` (`python -m steam_idle.mcp_stdio`) |
| Tools | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Resources | `sia://status`, `sia://help/<lang>/<page>` |
| Prompts | `status_report`, `what_next` |
| Claude plugin | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

개발자용 자세한 내용: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
