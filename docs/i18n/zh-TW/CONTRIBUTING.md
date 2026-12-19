# 貢獻指南

> 🌍 [English](../../../CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · **繁體中文** · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md)

> ℹ️ 這是翻譯版本，以英文版本為準。

感謝你願意幫忙！歡迎每一份錯誤回報、想法、翻譯和拉取請求。

## 回報錯誤或請求功能
1. 先搜尋[現有的 issue](https://github.com/Rheinwolf/steam-idle-automation/issues)。
2. 用 **Bug report** 或 **Feature request** 表單建立新 issue。
3. 說明程式（Python/Tkinter、Flutter/Dart 或手機 App）、版本和你的系統。
4. 如果可以，請附上 `文件/Steam Idle Automation` 中的 `steam_idle.log` – **先刪除 API 金鑰、Cookie 和密碼。**

安全問題絕不要發在公開 issue 中：見 [SECURITY.md](SECURITY.md)。

## 提交修改
1. Fork 儲存庫並從 `main` 建立分支。
2. 讓兩個桌面程式保持一致：`src/steam_idle/` 中的功能通常在 `flutter_preview/lib/` 中也需要。
3. 執行測試：
   - Python：`python -m unittest discover -s tests`（新測試寫成 `unittest.TestCase`）。
   - Flutter：`cd flutter_preview && flutter test`。
   - 手機 App：`cd mobile && flutter test`。
4. 在 `CHANGELOG-Python.md` / `CHANGELOG-Flutter.md` / `CHANGELOG-Mobile.md` 中新增條目。
5. 開啟拉取請求並填寫範本。

## 專案規則
- **語言：** 程式碼、註解和文件使用英文。文字和文件另有 16 種翻譯（`docs/i18n/<語言>/`）；請更新它們，或在拉取請求中註明仍需翻譯。
- **版本號：** 所有程式共用一個版本號，不使用兩位數的部分（3.2.9 之後是 3.3.0）。小修正只增加最後一位。
- **只限自己的帳號：** 不做用於他人帳號、多人遊戲作弊或繞過反作弊的功能。
- **成就預設保持關閉。**
- **儲存庫中不放任何機密：** 絕不提交金鑰、Cookie、密碼或簽章檔案。

## 行為準則
參與即表示你同意[行為準則](CODE_OF_CONDUCT.md)。
