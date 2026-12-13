# 更新日誌

> 🌍 [English](../../../CHANGELOG.md) · 繁體中文

本專案的所有重要變更都記錄在此檔案中。格式遵循 [Keep a Changelog](https://keepachangelog.com/zh-TW/1.1.0/)，專案採用[語意化版本](https://semver.org/lang/zh-TW/)。

## [0.4.0] – 2026-12-13

### 新增
- 即時概覽：顯示執行中遊戲的狀態、已執行時間、剩餘時間和進度條的表格；執行中、等待中、已完成和總剩餘時間卡片；整體進度條；「接下來」和「本輪已完成」清單。
- 具分頁（概覽、設定、記錄）的現代深色設計。

### 變更
- 設定已分組並附說明；測試 AppID 欄位明確標示僅供測試按鈕使用，概覽頁說明「開始」會自動載入整個遊戲庫。

## [0.3.0] – 2026-12-13

### 新增
- 圖形介面（`start.bat`）：API 金鑰（隱藏）、SteamID64、每款遊戲時數、同時執行數量、時數上限、排除清單、成就和語言等欄位；測試、顯示清單、開始、停止和重設已完成清單等按鈕；即時記錄和狀態列。
- 透過 `IPlayerService/GetOwnedGames` 載入遊戲庫（包含玩過的免費遊戲），金鑰錯誤或個人檔案不公開時提供清楚的訊息。
- 最多同時執行 32 款遊戲的佇列，略過已完成、已排除及遊玩時數過長的遊戲；進度儲存於 `done.json`，設定儲存於 `config.json`。
- 清單檢視中顯示預估總時數。
- 按下停止或關閉視窗時正常結束所有遊戲。
- 記錄檔 `steam_idle.log`（介面）和 `test_worker.log`（測試指令碼）。

## [0.2.0] – 2026-12-13

### 新增
- 背景工作程序 `steam_idle.worker`：透過 `steam_api64.dll`（ctypes）以遊戲的 AppID 向 Steam 註冊，執行設定時間後正常關閉。
- 支援不同的 SDK 版本（`SteamAPI_InitFlat`、`SteamAPI_Init`、`SteamInternal_SteamAPI_Init`；ISteamUserStats v010–v013 及舊版存取方式；選用的 `RequestCurrentStats`）。
- 選用解鎖所有成就（`--achievements`，預設關閉）。
- 可透過停止檔案、父程序監控或 Ctrl+C 停止。
- `test_worker.bat`：按兩下即可用 AppID 480（Spacewar）測試 2 分鐘。
- 使用模擬 Steam 函式庫的自動化測試及測試工作流程。

## [0.1.1] – 2026-12-13

### 修正
- 由於 `actions/checkout` 不支援 SHA-256 儲存庫，發布工作流程現改為直接使用 git 取得程式碼。

## [0.1.0] – 2026-12-13

### 新增
- 專案架構：README、MIT 授權條款、`.gitignore`、更新日誌。
- 自動發布與封裝工作流程（GitHub Actions）。
- 安裝指南和路線圖。
- README 和更新日誌的 16 種語言翻譯（`docs/i18n/`）。
