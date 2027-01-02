# 程式碼簽章政策

> 🌍 [English](../../CODE_SIGNING.md) · [Deutsch](../de/CODE_SIGNING.md) · [Français](../fr/CODE_SIGNING.md) · [Español](../es/CODE_SIGNING.md) · [Italiano](../it/CODE_SIGNING.md) · [Português (BR)](../pt-BR/CODE_SIGNING.md) · [Nederlands](../nl/CODE_SIGNING.md) · [Polski](../pl/CODE_SIGNING.md) · [Русский](../ru/CODE_SIGNING.md) · [Українська](../uk/CODE_SIGNING.md) · [Türkçe](../tr/CODE_SIGNING.md) · [日本語](../ja/CODE_SIGNING.md) · [简体中文](../zh-CN/CODE_SIGNING.md) · **繁體中文** · [한국어](../ko/CODE_SIGNING.md) · [العربية](../ar/CODE_SIGNING.md) · [हिन्दी](../hi/CODE_SIGNING.md) · [Bahasa Indonesia](../id/CODE_SIGNING.md) · [Tiếng Việt](../vi/CODE_SIGNING.md) · [ไทย](../th/CODE_SIGNING.md) · [বাংলা](../bn/CODE_SIGNING.md) · [اردو](../ur/CODE_SIGNING.md) · [Español (Latinoamérica)](../es-419/CODE_SIGNING.md) · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · [Čeština](../cs/CODE_SIGNING.md) · [Magyar](../hu/CODE_SIGNING.md) · [Română](../ro/CODE_SIGNING.md) · [Svenska](../sv/CODE_SIGNING.md) · [Ελληνικά](../el/CODE_SIGNING.md) · [Български](../bg/CODE_SIGNING.md) · [Dansk](../da/CODE_SIGNING.md) · [Suomi](../fi/CODE_SIGNING.md) · [Norsk bokmål](../nb/CODE_SIGNING.md) · [Hrvatski](../hr/CODE_SIGNING.md) · [Slovenčina](../sk/CODE_SIGNING.md) · [Lietuvių](../lt/CODE_SIGNING.md) · [Slovenščina](../sl/CODE_SIGNING.md) · [Latviešu](../lv/CODE_SIGNING.md) · [Eesti](../et/CODE_SIGNING.md) · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ 這是譯文，以英文版為準。

**Free code signing provided by [SignPath.io](https://about.signpath.io/), certificate by [SignPath Foundation](https://signpath.org/).**

**狀態：** 正在向 SignPath Foundation 申請。核准之前，Windows 檔案尚未簽章。

## 簽章範圍

只簽章 GitHub Actions 以本儲存庫自身原始碼建置的 Windows 檔案：Python 的可攜版 `.exe` 與安裝程式，以及組合安裝程式。在個人電腦上建置的任何東西都不簽章，本專案也絕不為他人的檔案簽章。

## 團隊角色

- **提交者與審查者：** [Rheinwolf](https://github.com/Rheinwolf)（擁有者）。他人的變更在合併前都會審查。
- **核准者：** [Rheinwolf](https://github.com/Rheinwolf)。每個簽章請求都手動核准。
- 所有具存取權的人在 GitHub 與 SignPath 上都使用多重要素驗證。

## 隱私

除非使用者或安裝、操作本程式的人明確要求，本程式不會向其他連網系統傳送任何資訊。它因功能需要與 Steam（商店、社群、Web API）通訊，只有在你開啟時才會與 IsThereAnyDeal（價格）和 GitHub（檢查更新）通訊。沒有遙測。

## 回報問題

發現已簽章的檔案做了不該做的事？請依照[安全政策](SECURITY.md)處理。
