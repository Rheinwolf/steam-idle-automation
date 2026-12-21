# AI 助手（MCP） 🤖

不用在列表里翻来翻去，直接问 AI：*“我的游戏库进度如何？”*、*“哪 10 款游戏快完成了？”*、*“Free Packages 为什么暂停了？”*、*“价格目标是怎么算的？”*——如果你允许，还可以说 *“停止游戏时长”*。

本程序使用 **MCP**（Model Context Protocol），这是 Claude、ChatGPT/Codex、Gemini CLI、Cursor、VS Code、Windsurf、LM Studio 等众多应用都能理解的开放标准。一个接口适用所有 AI——没有哪个需要单独的接口。

把 MCP 想象成一个万能插座：程序是插座，每个 AI 应用都带着同一种插头。

> 两个程序均支持：Python 版自 3.5.3 起，Flutter 版自 3.9.9 起。

## 开启（2 次点击）

1. *设置 → AI 助手（MCP）→ 允许 AI 助手。*
2. 点击 **连接 Claude** → **在 Claude 中打开扩展**，并在 Claude 中确认 *安装*。其他 AI 应用：**其他 AI 应用…**，选择应用并复制显示的文本。
3. 窗口显示三盏灯；Claude 连接后第三盏灯变绿。问 Claude：*“我的 Steam 库进展如何？”*

请保持程序运行：程序打开时 AI 才能和它对话。如果程序关闭，AI 会收到明确的“请启动程序”答复。

自 3.9.9 起，Claude 通过自己的小扩展连接。它从不启动或锁定本程序，因此不会妨碍更新。每个版本都附带最新文件（*Claude extension*，`.mcpb`）。

**另一种方式：作为插件（Claude Code、Code 标签页）:** 在 Claude 中：+ → Plugins → Add marketplace，粘贴 `Rheinwolf/steam-idle-automation`，然后 Install。或在终端中：`claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

### 状态行和 `/sia-reload`

- **状态行**（Claude Code 和 Claude 应用的 *Code* 标签页）：输入框上方会以程序的语言显示 *Steam Idle Automation 已加载并正在运行* 和一个小概览。`/sia-bar` 列出所有选项：精简或完整、显示哪些数字、多久查看一次、语言。Claude 的普通聊天窗口无法显示这样的状态行。
- **`/sia-reload`** 会呼叫程序，Claude 会用你的语言实时告诉你哪些正常、哪些不正常。在普通聊天中直接说：*“检查与 Steam Idle Automation 的连接。”*
- **更新：** 程序关闭或更新期间，插件和扩展会继续运行，之后自动重新找到程序。从未听说过本程序的 Claude 也会得到一份简介，即使程序已关闭。

## 哪个应用，用哪种方式？

| AI 应用 | 方式 | 位置 |
|---|---|---|
| Claude Desktop | 按钮 *连接 Claude* | 扩展，无需输入 |
| Claude Code | 终端中一行命令（`claude mcp add …`） | *其他 AI 应用…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | 把 JSON 粘贴到它们的 `mcp.json`/`settings.json` | *其他 AI 应用…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *其他 AI 应用…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *其他 AI 应用…* |
| 只接受 URL 的应用 | `http://127.0.0.1:8766/mcp` + header `Authorization: Bearer <key>` | *其他 AI 应用…* |

云端网站（chatgpt.com、gemini.google.com）无法直接访问你的电脑。请使用上面的桌面版或命令行版应用。

## AI 能做什么

**始终可用（只读）：** 三种模式的状态和剩余时间 · 按名称、状态、进度、时长或未解锁成就搜索大列表（数千款游戏）· 列表统计 · 在所有列表中查找某款游戏 · 日志（已过滤机密）· 事件（运行结束、达到目标、新增游戏包）· 17 种语言的本手册。

**仅在 *允许控制* 时：** 启动/停止游戏时长、成就和 Free Packages · 重新加载游戏库 · 同时运行的游戏数 · 启动/停止单个游戏。成就还需要你在聊天中说 *可以*：AI 必须先询问。

## 安全

- **默认关闭。** 控制是第二个独立开关（会确认一次）。
- **只监听 127.0.0.1**——你的网络和互联网上的任何东西都访问不到它。
- 需要**独立的密钥**（不是手机配对码）。输错 10 次锁定一分钟。*新密钥* 会断开使用 URL 的应用；通过 `--mcp` 连接的应用会自动读取密钥。
- 绝不泄露 Steam Web API 密钥、登录 Cookie、手机配对码或其密钥。日志行会被过滤。
- 网页无法滥用它（来自外部来源的请求会被拒绝）。

## 给好奇的你

| | |
|---|---|
| Endpoint | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, JSON) |
| stdio | `SteamIdleAutomation.exe --mcp` (`python -m steam_idle.mcp_stdio`) |
| Tools | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Resources | `sia://status`, `sia://help/<lang>/<page>` |
| Prompts | `status_report`, `what_next` |
| Claude plugin | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

开发者详情: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
