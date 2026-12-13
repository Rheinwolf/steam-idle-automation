# Steam Idle Automation

> 🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · **繁體中文** · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md)

> ℹ️ 這是翻譯版本，以英文版本為準。

一個具有圖形介面的小型 Windows 工具（Python + Tkinter），它會逐一處理**你自己的** Steam 遊戲庫，讓 Steam 為每款遊戲累計遊戲時數——而無需真正啟動遊戲。

> ⚠️ **狀態：測試版（v0.11.0）。** Windows 安裝版與可攜版 `.exe`、完整本機收藏庫、時數與成就雙總覽、成就節奏及共用資料夾皆已完成。細節打磨與完整手冊將在 v1.0.0 推出——請參閱[路線圖](#路線圖)。

## 它將具備的功能

- 透過 Steam Web API（`IPlayerService/GetOwnedGames`，包含玩過的免費遊戲）載入你的完整 Steam 遊戲庫。
- 為每款遊戲啟動一個不可見的背景處理程序。該程序透過 `steam_api64.dll`（經由 `ctypes` 呼叫 Steamworks Flat API）以遊戲的 AppID 向 Steam 註冊，因此 Steam 會將遊戲顯示為「執行中」並累計遊戲時數。
- **選用：**解鎖遊戲的所有成就（**預設關閉**）。
- 讓每款遊戲執行一段可調整的時間（預設：12 小時），然後正常關閉。
- 最多同時執行 30 款遊戲（Steam 上限為 32），可調整。
- 略過已完成的遊戲（進度會被儲存，因此可以中斷後繼續）、超過時數上限的遊戲以及排除清單中的遊戲（預設包含 CS2、Dota 2、TF2、PUBG、Apex 英雄、Rust、虹彩六號：圍攻行動和 GTA V 等多人／反作弊遊戲）。
- 即時記錄視窗、狀態列、設定儲存在 `config.json` 中，按兩下 `start.bat` 即可啟動。

## 系統需求

- Windows 10 或 11
- [Python 3.10 或更新版本](https://www.python.org/downloads/)（安裝時勾選 **「Add python.exe to PATH」**）
- 已啟動並登入的 Steam 用戶端
- 一組 Steam Web API 金鑰和你的 SteamID64（見下文）
- 一份 `steam_api64.dll`（見下文——它屬於 Valve，因此**不**包含在本儲存庫中）

## 安裝（逐步說明）

1. **下載：**在專案頁面點選綠色的 **Code** 按鈕 → **Download ZIP**，或從 [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) 下載最新的 ZIP，解壓縮到你選擇的資料夾。
2. **取得 `steam_api64.dll`：**開啟你的 Steam 遊戲庫資料夾（例如 `C:\Program Files (x86)\Steam\steamapps\common`），在任一已安裝遊戲的資料夾中搜尋 `steam_api64.dll`，並將其**複製**到工具資料夾（與 `start.bat` 放在一起）。
3. **取得 API 金鑰：**開啟 <https://steamcommunity.com/dev/apikey>，登入後在網域名稱欄位填入 `localhost`，接受條款並點選**註冊**。請妥善保管金鑰。
4. **查詢你的 SteamID64：**在 Steam 用戶端點選右上角的使用者名稱 → **帳戶明細**。以 `7656119…` 開頭的 17 位數字就是你的 SteamID64。
5. **啟動：**按兩下 `start.bat`。輸入 API 金鑰和 SteamID64，點選 **Test (2 min)** 檢查 Steam 是否顯示遊戲正在執行，接著點選 **Show list** 查看將處理哪些遊戲以及需要多久，最後點選 **Start**。你可以隨時關閉視窗——執行中的遊戲會正常停止，下次啟動時會從上次中斷處繼續。`test_worker.bat` 仍可用於無介面的快速測試。

## 路線圖

| 版本 | 內容 | 狀態 |
|---|---|---|
| 0.1.0 | 專案架構、授權條款、文件、翻譯 | ✅ |
| 0.2.0 | 背景工作程序（經由 `ctypes` 呼叫 `steam_api64.dll`、支援多個 SDK 版本、選用成就解鎖） | ✅ |
| 0.3.0 | Tkinter 介面、載入遊戲庫、篩選、佇列、進度檔案、`start.bat` | ✅ |
| 0.4.0 | 具即時概覽的現代深色介面：執行中的遊戲、剩餘時間、進度條 | ✅ |
| 0.5.0 | 目標遊戲時數：每款遊戲只執行到略超目標，最短的優先 | ✅ |
| 0.6.0 | 「僅成就」模式：不刷遊戲時數即可解鎖成就 | ✅ |
| 0.7.0 | 整個遊戲庫：免費授權、已安裝應用程式/工具、自訂 AppID、篩選、全庫進度 | ✅ |
| 0.8.0 | 完整本機 Steam 收藏庫（`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`）、自動尋找 `steam_api64.dll`、可攜版與安裝版 `.exe` | ✅ |
| 0.9.0 | 成就解鎖節奏（每款上限與秒數間隔）及可選共用資料夾（`Documents\Steam Idle Automation`） | ✅ |
| 0.10.0 | 完整成就總覽（`已解鎖 / 總數`、進度條、未完成與已完成遊戲、即時更新） | ✅ |
| 0.11.0 | 成就模式獨立的同時執行遊戲數設定（預設 1），與掛時數分離 | ✅ |
| 1.0.0 | 細節打磨與完整手冊 | ⏳ |

## 免責聲明

本專案僅供在**你自己的** Steam 帳戶上使用。掛機累計遊戲時數和解鎖成就可能違背 Steam 訂戶協議的精神以及部分遊戲的規則。切勿在具有反作弊保護的遊戲中使用。使用風險自負。本專案與 Valve Corporation 無關。Steam 及 Steam 標誌是 Valve Corporation 的商標。

## 授權條款

[MIT](../../../LICENSE)——僅英文授權條款具有法律效力。
