# 安全政策

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · **繁體中文** · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ 這是翻譯版本，以英文版本為準。

## 支援的版本
只有**最新版本**會獲得安全修正。回報前請先更新 – 電腦程式和手機 App 都會自動檢查更新。

| 版本 | 支援 |
|---|---|
| 最新的 3.x 版本 | ✅ |
| 舊版本 | ❌ |

## 回報漏洞
**請不要為安全問題建立公開 issue。**

1. 開啟 [Security 分頁](https://github.com/Rheinwolf/steam-idle-automation/security)，點選 **Report a vulnerability**（私密回報，只有維護者看得到）。
2. 描述受影響的內容（程式、版本、系統）、重現方式以及攻擊者能做什麼。
3. 絕不要附上你真實的 API 金鑰、Steam Cookie 或密碼。

## 之後的流程
- 你會在 **7 天**內收到第一次回覆。
- 已確認的問題會盡快在新版本中修正，嚴重的優先。
- 如果你願意，會在更新紀錄中致謝。
- 在公開討論之前，請給我們合理的修正時間。

## 特別敏感的部分
- 用於 Free Packages 的 **Steam 登入 Cookie**（儲存在 Windows 認證管理員中）。
- `config.json` 中的 **Steam Web API 金鑰**。
- **手機遙控：** 本機網頁伺服器、配對碼、TLS 憑證和憑證綁定。
- 載入 `steam_api64.dll` / `steamclient64.dll` 的 **worker 行程**。
- **更新檢查和安裝程式。**

## 不在範圍內
- 需要有人已經控制你的電腦或 Windows 帳戶才能利用的問題。
- Steam 本身的規則或限制（例如免費授權數量上限）。
- 我們不散布的 Steam、Windows 或其他軟體中的錯誤。
