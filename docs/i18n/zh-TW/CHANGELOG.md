# 更新日誌

> 🌍 [English](../../../CHANGELOG.md) · 繁體中文

本專案的所有重要變更都記錄在此檔案中。格式遵循 [Keep a Changelog](https://keepachangelog.com/zh-TW/1.1.0/)，專案採用[語意化版本](https://semver.org/lang/zh-TW/)。

## [0.9.0] – 2026-12-13

### 新增
- 成就解鎖節奏設定（同時適用於**僅解鎖成就**與掛時數模式）：
  - **每款遊戲上限**（`--achievements-max`，`0 = 全部`）：限制單次執行中每款遊戲最多解鎖的成就數；仍有未解鎖成就的遊戲不會標記為完成於 `achievements_done.json`，下次可接著繼續。
  - **間隔（秒）**（`--achievements-delay`，`0 = 立即`）：每解鎖一項成就後等待指定秒數，並在每次單獨解鎖後立即呼叫 `StoreStats()` 以留下不同時間戳，且按下停止可立即中止。
- 設定中可選擇的共用**資料夾**（預設 `Documents\Steam Idle Automation`，安裝版、可攜版 `.exe` 與原始碼執行共用設定），支援**文件（共用）**、**程式旁（可攜）**、**AppData** 與**自訂資料夾…**，附**瀏覽**與**開啟**按鈕，首次啟動自動匯入既有資料。

### 變更
- 設定分頁現支援捲動，確保在小螢幕或高 DPI 縮放時儲存與重設按鈕始終可點擊。

## [0.8.2] – 2026-12-13

### 修正
- 成就解鎖現已支援未匯出 `SteamAPI_SteamUserStats_v011` 或 `SteamUserStats()` 的 SDK 1.35–1.49 `steam_api64.dll`：封裝層現在會依據 DLL 匯出符號精確判別 ABI 版本，並透過 `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` 取得 `ISteamUserStats`。
- `load_stats()` 現在會等待 Steam 回傳使用者真實的成就狀態（而非僅回傳數量），必要時會在處理回呼後重試一次 `StoreStats()`，且自動尋找 DLL 時會略過缺少扁平 API 的極舊 DLL。

## [0.8.1] – 2026-12-13

### 修正
- Windows 發行工作流程現改以 `python packaging/build.py --smoke-test`（`subprocess.run`）取代 PowerShell 執行 `.exe` 冒煙測試，確保可攜版 `.exe` 與安裝版 `Setup.exe` 可穩定上傳至 GitHub Releases。

## [0.8.0] – 2026-12-13

### 新增
- 本機 Steam 用戶端快取讀取器（`appcache/appinfo.vdf`、`appcache/packageinfo.vdf` 與 `userdata/<id>/config/localconfig.vdf`）：可找出 Steam Web API 遺漏的免費授權、未遊玩或遊玩時間極短的遊戲以及擁有的應用程式/工具，並帶入真實本機遊玩時數與成就資訊。
- 開箱即用的 Windows 執行檔——無需安裝 Python：
  - **可攜版（Portable）**（`SteamIdleAutomation-v0.8.0-portable.exe`）：單一獨立 `.exe`，將設定、進度與日誌直接儲存在同目錄。
  - **安裝版（Installer）**（`SteamIdleAutomation-v0.8.0-setup.exe`）：具備開始功能表捷徑、選用桌面圖示與解除安裝程式的 Inno Setup 安裝檔，使用者資料儲存在 `%APPDATA%\Steam Idle Automation`。
- 從已安裝的 Steam 遊戲中自動尋找 `steam_api64.dll`（優先選用支援成就的現代 64 位元 DLL；手動放在程式旁的 DLL 仍具最優先權）。
- 應用程式圖示（`assets/icon.ico`）、本機建置腳本（`packaging/build.py`）與 GitHub Actions 的自動 Windows 發行建置。

### 變更
- 封裝後的執行檔改以 `--worker` 啟動背景工作程序，而非 `python -m steam_idle.worker`。
- 日誌中的收藏庫摘要現在會統計所有本機找到的應用程式與工具，不再僅限已安裝項目。

## [0.7.0] – 2026-12-13

### 新增
- 更多來源：免費授權（`include_free_sub`）、尚未經 Valve 審核的遊戲、任何 Steam 遊戲庫資料夾中已安裝的所有應用程式/工具/軟體，以及自訂 AppID。
- 概覽中的篩選：遊戲、免費、應用程式與工具、自訂 AppID，以及名稱搜尋。只有通過篩選的項目才會執行。
- 🔄 重新載入按鈕；開啟視窗時自動載入遊戲庫。

### 變更
- 概覽一律顯示整個遊戲庫：每個項目的類型、時數（已玩 / 目標）、百分比進度與狀態（執行中、等待中、未開始、已完成、已排除、已篩除）。執行中的排在最前。
- 整體進度條現在涵蓋整個遊戲庫（已排除與已篩除的項目不計入）。

### 修正
- 載入遊戲庫時的錯誤訊息可能導致視窗當掉而不是顯示出來。

## [0.6.0] – 2026-12-13

### 新增
- 「🏆 僅成就」按鈕：為每款有成就的遊戲解鎖全部成就，不刷遊戲時數。每款遊戲只開啟幾秒，同時執行數不超過設定值。排除清單仍然有效；沒有成就的遊戲會被略過。
- 獨立的進度檔案 `achievements_done.json`；完成清單顯示每款遊戲解鎖的成就，記錄顯示本輪總數。
- Worker 選項 `--achievements-only`。

## [0.5.0] – 2026-12-13

### 變更
- 「超過以下時數則略過」現為 **目標遊戲時數**：每款遊戲只執行到略超目標（+6 分鐘緩衝），例如已玩 12.5 小時、目標 13 小時 → 執行 0.6 小時。「每款遊戲的時數」現為單輪上限。
- 佇列從最接近目標的遊戲開始。清單顯示每款遊戲將執行多久，剩餘時間估算使用每款遊戲各自的時長。
- 被上限截斷的遊戲不會標記為已完成，下一輪繼續執行。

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
