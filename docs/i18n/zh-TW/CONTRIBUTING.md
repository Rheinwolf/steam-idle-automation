# 貢獻指南

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · **繁體中文** · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ 這是翻譯版本，以英文版本為準。

感謝你願意幫忙！歡迎每一份錯誤回報、想法和翻譯。

## 回報錯誤或請求功能
1. 請填寫表單：[回報錯誤](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml)或[提出想法](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml)。沒有 GitHub 帳號？請寫信至 [support@rheinwolf.net](mailto:support@rheinwolf.net)。
2. 說明程式（Python 或手機 App）、版本和你的系統。
3. 如果可以，請附上 `文件/Steam Idle Automation` 中的 `steam_idle.log` – **先刪除 API 金鑰、Cookie 和密碼。**

安全問題絕不要寫在一般訊息或公開的貼文 中：見 [SECURITY.md](SECURITY.md)。

## 提交修改
在這個儲存庫中，只有維護者可以開啟拉取請求，因為每個拉取請求的編號就是一個版本號。你仍然可以在自己的副本中修改程式碼並展示出來：
1. Fork 儲存庫並從 `main` 建立分支。
2. 執行測試：
   - Python：`python -m unittest discover -s tests`（新測試寫成 `unittest.TestCase`）。
   - 手機 App：`cd mobile/android-native && ./gradlew :app:testDebugUnitTest`。
3. 張貼你的分支連結：[發起討論](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general)。

## 專案規則
- **語言：** 程式碼、註解和文件使用英文。文字和文件另有 40 種翻譯（`docs/i18n/<語言>/`）；請更新它們，或在貼文中註明仍需翻譯。
- **版本號：** `main` 上的每次變更就是一個版本，編號就是它的序號：第 306 個是 3.0.6，第 1648 個是 16.4.8。Pull request 使用相同的編號，所以維護者會在輪到它時才開啟。
- **只限自己的帳號：** 不做用於他人帳號、多人遊戲作弊或繞過反作弊的功能。
- **成就預設保持關閉。**
- **儲存庫中不放任何機密：** 絕不提交金鑰、Cookie、密碼或簽章檔案。

## 行為準則
參與即表示你同意[行為準則](CODE_OF_CONDUCT.md)。
