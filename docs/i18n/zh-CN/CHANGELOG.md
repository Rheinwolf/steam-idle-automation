# 更新日志

> 🌍 [English](../../../CHANGELOG.md) · 简体中文

本项目的所有重要变更都记录在此文件中。格式遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，项目采用[语义化版本](https://semver.org/lang/zh-CN/)。

## [0.9.0] – 2026-12-13

### 新增
- 成就解锁节奏设置（同时适用于**仅解锁成就**与挂时长模式）：
  - **每款游戏上限**（`--achievements-max`，`0 = 全部`）：限制单次运行中每款游戏最多解锁的成就数量；仍有未解锁成就的游戏不会被写入 `achievements_done.json`，下次运行可继续。
  - **间隔（秒）**（`--achievements-delay`，`0 = 立即`）：每解锁一个成就后等待指定秒数，并在每次单独解锁后立即调用 `StoreStats()` 以记录不同时间戳，同时点击停止可立即响应。
- 设置中可自由切换的共享**数据目录**（默认 `Documents\Steam Idle Automation`，安装版、便携版 `.exe` 和源码运行共用同一套配置），支持**文档（共享）**、**程序旁（便携）**、**AppData** 和**自定义目录…**，附带**浏览**与**打开**按钮，并在首次启动时自动导入已有配置与进度。

### 变更
- 设置页现支持垂直滚动，确保在小屏幕或高 DPI 缩放下保存与重置按钮始终可见。

## [0.8.2] – 2026-12-13

### 修复
- 成就解锁现已支持未导出 `SteamAPI_SteamUserStats_v011` 或 `SteamUserStats()` 的 SDK 1.35–1.49 `steam_api64.dll`：封装层现在会根据 DLL 导出符号精确识别 ABI 版本，并通过 `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` 获取 `ISteamUserStats`。
- `load_stats()` 现在会等待 Steam 返回用户真实的成就状态（而非仅返回数量），必要时会在处理回调后重试一次 `StoreStats()`，且自动查找 DLL 时会跳过缺少扁平 API 的极旧 DLL。

## [0.8.1] – 2026-12-13

### 修复
- Windows 发布工作流现改用 `python packaging/build.py --smoke-test`（`subprocess.run`）替代 PowerShell 运行可执行文件冒烟测试，确保便携版 `.exe` 与安装版 `Setup.exe` 稳定上传至 GitHub Releases。

## [0.8.0] – 2026-12-13

### 新增
- 本地 Steam 客户端缓存读取器（`appcache/appinfo.vdf`、`appcache/packageinfo.vdf` 与 `userdata/<id>/config/localconfig.vdf`）：可发现 Steam Web API 遗漏的免费许可、未游玩或游玩时间很少的游戏以及已拥有的应用/工具，并附带真实本地游玩时长与成就信息。
- 开箱即用的 Windows 可执行文件——无需安装 Python：
  - **便携版（Portable）**（`SteamIdleAutomation-v0.8.0-portable.exe`）：单个独立 `.exe`，将设置、进度和日志直接保存在同目录。
  - **安装版（Installer）**（`SteamIdleAutomation-v0.8.0-setup.exe`）：带开始菜单快捷方式、可选桌面图标与卸载程序的 Inno Setup 安装包，用户数据规范保存在 `%APPDATA%\Steam Idle Automation`。
- 从已安装的 Steam 游戏中自动查找 `steam_api64.dll`（优先选择支持成就的现代 64 位 DLL；手动放在程序旁的 DLL 仍具有最高优先级）。
- 应用图标（`assets/icon.ico`）、本地打包脚本（`packaging/build.py`）以及 GitHub Actions 中的自动 Windows 发布构建。

### 变更
- 打包后的可执行文件使用 `--worker` 启动后台工作进程，而非 `python -m steam_idle.worker`。
- 日志中的游戏库摘要现统计所有本地发现的应用与工具，不再仅限已安装项。

## [0.7.0] – 2026-12-13

### 新增
- 更多来源：免费许可（`include_free_sub`）、尚未经 Valve 审核的游戏、任意 Steam 库文件夹中已安装的所有应用/工具/软件，以及自定义 AppID。
- 概览中的筛选：游戏、免费、应用和工具、自定义 AppID，以及名称搜索。只有通过筛选的条目才会运行。
- 🔄 重新加载按钮；打开窗口时自动加载游戏库。

### 变更
- 概览始终显示整个游戏库：每个条目的类型、小时数（已玩 / 目标）、百分比进度和状态（运行中、等待中、未开始、已完成、已排除、已筛除）。运行中的排在最前。
- 总体进度条现在覆盖整个游戏库（已排除和已筛除的条目不计入）。

### 修复
- 加载游戏库时的错误消息可能导致窗口崩溃而不是显示出来。

## [0.6.0] – 2026-12-13

### 新增
- “🏆 仅成就”按钮：为每个有成就的游戏解锁全部成就，不刷游戏时长。每个游戏只打开几秒，同时运行数不超过设定值。排除列表仍然有效；没有成就的游戏会被跳过。
- 独立的进度文件 `achievements_done.json`；完成列表显示每个游戏解锁的成就，日志显示本轮总数。
- Worker 选项 `--achievements-only`。

## [0.5.0] – 2026-12-13

### 变更
- “超过以下时长则跳过”现为 **目标游戏时长**：每个游戏只运行到略超目标（+6 分钟缓冲），例如已玩 12.5 小时、目标 13 小时 → 运行 0.6 小时。“每个游戏的小时数”现为单轮上限。
- 队列从最接近目标的游戏开始。列表显示每个游戏将运行多久，剩余时间估算使用每个游戏各自的时长。
- 被上限截断的游戏不会标记为已完成，下一轮继续运行。

## [0.4.0] – 2026-12-13

### 新增
- 实时概览：显示运行中游戏的状态、已运行时间、剩余时间和进度条的表格；运行中、等待中、已完成和总剩余时间卡片；总体进度条；“接下来”和“本轮已完成”列表。
- 带标签页（概览、设置、日志）的现代深色设计。

### 变更
- 设置已分组并附说明；测试 AppID 字段明确标注仅用于测试按钮，概览页说明“开始”会自动加载整个游戏库。

## [0.3.0] – 2026-12-13

### 新增
- 图形界面（`start.bat`）：API 密钥（隐藏）、SteamID64、每款游戏时长、同时运行数量、时长上限、排除列表、成就和语言等字段；测试、显示列表、开始、停止和重置已完成列表等按钮；实时日志和状态栏。
- 通过 `IPlayerService/GetOwnedGames` 加载游戏库（包括玩过的免费游戏），密钥错误或资料私密时给出清晰提示。
- 最多同时运行 32 款游戏的队列，跳过已完成、已排除和游玩时长过长的游戏；进度保存在 `done.json`，设置保存在 `config.json`。
- 列表视图中显示预计总时长。
- 点击停止或关闭窗口时正常结束所有游戏。
- 日志文件 `steam_idle.log`（界面）和 `test_worker.log`（测试脚本）。

## [0.2.0] – 2026-12-13

### 新增
- 后台工作进程 `steam_idle.worker`：通过 `steam_api64.dll`（ctypes）以游戏的 AppID 向 Steam 注册，运行设定时间后正常关闭。
- 支持不同的 SDK 版本（`SteamAPI_InitFlat`、`SteamAPI_Init`、`SteamInternal_SteamAPI_Init`；ISteamUserStats v010–v013 及旧版访问方式；可选的 `RequestCurrentStats`）。
- 可选解锁全部成就（`--achievements`，默认关闭）。
- 可通过停止文件、父进程监控或 Ctrl+C 停止。
- `test_worker.bat`：双击即可用 AppID 480（Spacewar）测试 2 分钟。
- 使用模拟 Steam 库的自动化测试及测试工作流。

## [0.1.1] – 2026-12-13

### 修复
- 由于 `actions/checkout` 不支持 SHA-256 仓库，发布工作流现改为直接使用 git 拉取代码。

## [0.1.0] – 2026-12-13

### 新增
- 项目框架：README、MIT 许可证、`.gitignore`、更新日志。
- 自动发布与打包工作流（GitHub Actions）。
- 安装指南和路线图。
- README 和更新日志的 16 种语言翻译（`docs/i18n/`）。
