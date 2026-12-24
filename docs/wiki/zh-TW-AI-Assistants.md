# AI 助理（MCP） 🤖

不必在清單裡翻來翻去，直接問 AI：「我的收藏庫進度如何？」、「哪 10 款遊戲快完成了？」、「Free Packages 為什麼暫停了？」、「價格目標是怎麼算的？」——如果你允許，還可以說「停止遊戲時數」。

本程式使用 **MCP**（Model Context Protocol），這是 Claude、ChatGPT/Codex、Gemini CLI、Cursor、VS Code、Windsurf、LM Studio 等眾多應用程式都能理解的開放標準。一個介面適用所有 AI——沒有哪個需要專屬介面。

把 MCP 想像成萬用插座：程式是插座，每個 AI 應用程式都帶著同一種插頭。

> 兩個程式均支援：Python 版自 3.5.3 起，Flutter 版自 3.9.9 起。

## 開啟（2 次點擊）

1. *設定 → AI 助理（MCP）→ 允許 AI 助理。*
2. 點選 **連線 Claude** → **在 Claude 中開啟擴充功能**，並在 Claude 中確認 *安裝*。其他 AI 應用：**其他 AI 應用…**，選擇應用並複製顯示的文字。
3. 視窗顯示三盞燈；Claude 連線後第三盞燈變綠。問 Claude：*「我的 Steam 收藏庫進展如何？」*

請保持程式執行：程式開著時 AI 才能和它對話。如果程式關閉，AI 會收到明確的「請啟動程式」回覆。

自 3.9.9 起，Claude 透過自己的小擴充功能連線。它從不啟動或鎖定本程式，因此不會妨礙更新。每個版本都附上最新檔案（*Claude extension*，`.mcpb`）。

**另一種方式：作為外掛（Claude Code、Code 分頁）:** 在 Claude 中：+ → Plugins → Add marketplace，貼上 `Rheinwolf/steam-idle-automation`，然後 Install。或在終端機中：`claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

### 狀態列和 `/sia-reload`

- **狀態列**（Claude Code 和 Claude 應用程式的 *Code* 分頁）：輸入框上方會以程式的語言顯示 *Steam Idle Automation 已載入並正在執行* 和一個小總覽。`/sia-bar` 列出所有選項：精簡或完整、顯示哪些數字、多久檢視一次、語言。Claude 的一般聊天視窗無法顯示這樣的狀態列。
- **`/sia-reload`** 會呼叫程式，Claude 會用你的語言即時告訴你哪些正常、哪些不正常。在一般聊天中直接說：*「檢查與 Steam Idle Automation 的連線。」*
- **更新：** 程式關閉或更新期間，外掛和擴充功能會繼續執行，之後自動重新找到程式。從未聽過本程式的 Claude 也會得到一份簡介，即使程式已關閉。

## 哪個應用程式，用哪種方式？

| AI 應用程式 | 方式 | 位置 |
|---|---|---|
| Claude Desktop | 按鈕 *連線 Claude* | 擴充功能，無需輸入 |
| Claude Code | 終端機中一行指令（`claude mcp add …`） | *其他 AI 應用程式…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | 把 JSON 貼到它們的 `mcp.json`/`settings.json` | *其他 AI 應用程式…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *其他 AI 應用程式…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *其他 AI 應用程式…* |
| 只接受 URL 的應用程式 | `http://127.0.0.1:8766/mcp` + header `Authorization: Bearer <key>` | *其他 AI 應用程式…* |

雲端網站（chatgpt.com、gemini.google.com）無法直接連到你的電腦。請使用上方的桌面版或命令列版應用程式。

## AI 能做什麼

**隨時可用（唯讀）：** 三種模式的狀態與剩餘時間 · 依名稱、狀態、進度、時數或未解鎖成就搜尋大型清單（數千款遊戲）· 清單統計 · 在所有清單中尋找某款遊戲 · 記錄（已過濾機密）· 事件（執行結束、達到目標、新增遊戲包）· 17 種語言的本手冊。

**僅在 *允許控制* 時：** 啟動/停止遊戲時數、成就與 Free Packages · 重新載入收藏庫 · 同時執行的遊戲數 · 啟動/停止單一遊戲。成就還需要你在聊天中說 *可以*：AI 必須先詢問。

## 安全

- **預設關閉。** 控制是第二個獨立開關（會確認一次）。
- **只監聽 127.0.0.1**——你的網路和網際網路上的任何東西都連不到它。
- 需要**專屬金鑰**（不是手機配對碼）。輸錯 10 次鎖定一分鐘。*新金鑰* 會中斷使用 URL 的應用程式；透過 `--mcp` 連接的應用程式會自動讀取金鑰。
- 絕不洩漏 Steam Web API 金鑰、登入 Cookie、手機配對碼或其密鑰。記錄行會被過濾。
- 網頁無法濫用它（來自外部來源的請求會被拒絕）。

## 給好奇的你

| | |
|---|---|
| Endpoint | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, JSON) |
| stdio | `SteamIdleAutomation.exe --mcp` (`python -m steam_idle.mcp_stdio`) |
| Tools | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Resources | `sia://status`, `sia://help/<lang>/<page>` |
| Prompts | `status_report`, `what_next` |
| Claude plugin | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

開發者詳情: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
