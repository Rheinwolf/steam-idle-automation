# 安全策略

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · **简体中文** · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ 这是翻译版本，以英文版本为准。

## 支持的版本
只有**最新版本**会获得安全修复。报告前请先更新 – 电脑程序和手机应用都会自动检查更新。

| 版本 | 支持 |
|---|---|
| 最新的 3.x 版本 | ✅ |
| 旧版本 | ❌ |

## 报告漏洞
**请不要为安全问题创建公开 issue。**

1. 打开 [Security 标签页](https://github.com/Rheinwolf/steam-idle-automation/security)，点击 **Report a vulnerability**（私密报告，只有维护者能看到）。
2. 描述受影响的内容（程序、版本、系统）、复现方法以及攻击者能做什么。
3. 绝不要附上你真实的 API 密钥、Steam Cookie 或密码。

## 之后的流程
- 你会在 **7 天**内收到首次答复。
- 已确认的问题会尽快在新版本中修复，严重的优先。
- 如果你愿意，会在更新日志中致谢。
- 在公开讨论之前，请给我们合理的修复时间。

## 特别敏感的部分
- 用于 Free Packages 的 **Steam 登录 Cookie**（保存在 Windows 凭据管理器中）。
- `config.json` 中的 **Steam Web API 密钥**。
- **手机遥控：** 本地 Web 服务器、配对码、TLS 证书和证书固定。
- 加载 `steam_api64.dll` / `steamclient64.dll` 的 **worker 进程**。
- **更新检查和安装程序。**

## 不在范围内
- 需要有人已经控制你的电脑或 Windows 账户才能利用的问题。
- Steam 自身的规则或限制（例如免费许可数量限制）。
- 我们不分发的 Steam、Windows 或其他软件中的错误。
