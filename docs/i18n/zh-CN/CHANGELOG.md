# 更新日志

> 🌍 [English](../../../CHANGELOG.md) · 简体中文

本项目的所有重要变更都记录在此文件中。格式遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，项目采用[语义化版本](https://semver.org/lang/zh-CN/)。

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
