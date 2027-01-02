# 代码签名政策

> 🌍 [English](../../CODE_SIGNING.md) · [Deutsch](../de/CODE_SIGNING.md) · [Français](../fr/CODE_SIGNING.md) · [Español](../es/CODE_SIGNING.md) · [Italiano](../it/CODE_SIGNING.md) · [Português (BR)](../pt-BR/CODE_SIGNING.md) · [Nederlands](../nl/CODE_SIGNING.md) · [Polski](../pl/CODE_SIGNING.md) · [Русский](../ru/CODE_SIGNING.md) · [Українська](../uk/CODE_SIGNING.md) · [Türkçe](../tr/CODE_SIGNING.md) · [日本語](../ja/CODE_SIGNING.md) · **简体中文** · [繁體中文](../zh-TW/CODE_SIGNING.md) · [한국어](../ko/CODE_SIGNING.md) · [العربية](../ar/CODE_SIGNING.md) · [हिन्दी](../hi/CODE_SIGNING.md) · [Bahasa Indonesia](../id/CODE_SIGNING.md) · [Tiếng Việt](../vi/CODE_SIGNING.md) · [ไทย](../th/CODE_SIGNING.md) · [বাংলা](../bn/CODE_SIGNING.md) · [اردو](../ur/CODE_SIGNING.md) · [Español (Latinoamérica)](../es-419/CODE_SIGNING.md) · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · [Čeština](../cs/CODE_SIGNING.md) · [Magyar](../hu/CODE_SIGNING.md) · [Română](../ro/CODE_SIGNING.md) · [Svenska](../sv/CODE_SIGNING.md) · [Ελληνικά](../el/CODE_SIGNING.md) · [Български](../bg/CODE_SIGNING.md) · [Dansk](../da/CODE_SIGNING.md) · [Suomi](../fi/CODE_SIGNING.md) · [Norsk bokmål](../nb/CODE_SIGNING.md) · [Hrvatski](../hr/CODE_SIGNING.md) · [Slovenčina](../sk/CODE_SIGNING.md) · [Lietuvių](../lt/CODE_SIGNING.md) · [Slovenščina](../sl/CODE_SIGNING.md) · [Latviešu](../lv/CODE_SIGNING.md) · [Eesti](../et/CODE_SIGNING.md) · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ 这是译文，以英文版为准。

**Free code signing provided by [SignPath.io](https://about.signpath.io/), certificate by [SignPath Foundation](https://signpath.org/).**

**状态：** 正在向 SignPath Foundation 申请。获批之前，Windows 文件尚未签名。

## 签名范围

只签名 GitHub Actions 用本仓库自身源码构建的 Windows 文件：Python 的便携版 `.exe` 与安装程序，以及组合安装程序。在个人电脑上构建的任何东西都不签名，本项目也绝不为他人的文件签名。

## 团队角色

- **提交者和审查者：** [Rheinwolf](https://github.com/Rheinwolf)（所有者）。他人的更改在合并前都会审查。
- **批准者：** [Rheinwolf](https://github.com/Rheinwolf)。每个签名请求都手动批准。
- 所有有权限的人在 GitHub 和 SignPath 上都使用多重身份验证。

## 隐私

除非用户或安装、操作本程序的人明确要求，本程序不会向其他联网系统传输任何信息。它因功能需要与 Steam（商店、社区、Web API）通信，只有在你开启时才会与 IsThereAnyDeal（价格）和 GitHub（检查更新）通信。没有遥测。

## 报告问题

发现已签名的文件做了不该做的事？请按照[安全策略](SECURITY.md)处理。
