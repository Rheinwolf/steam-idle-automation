# 更新日志

> 🌍 [English](../../../CHANGELOG.md) · 简体中文

本项目的所有重要变更都记录在此文件中。格式遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，项目采用[语义化版本](https://semver.org/lang/zh-CN/)。

## [0.1.1] – 2026-12-13

### 修复
- 由于 `actions/checkout` 不支持 SHA-256 仓库，发布工作流现改为直接使用 git 拉取代码。

## [0.1.0] – 2026-12-13

### 新增
- 项目框架：README、MIT 许可证、`.gitignore`、更新日志。
- 自动发布与打包工作流（GitHub Actions）。
- 安装指南和路线图。
- README 和更新日志的 16 种语言翻译（`docs/i18n/`）。
