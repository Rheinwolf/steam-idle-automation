# 更新日志

> 🌍 [English](../../../CHANGELOG.md) · 简体中文

本项目的所有重要变更都记录在此文件中。格式遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，项目采用[语义化版本](https://semver.org/lang/zh-CN/)。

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
