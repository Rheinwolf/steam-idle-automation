# 資料與隱私

## 我的資料在哪裡？

預設在 **`文件/Steam Idle Automation`** ——由兩個程式和所有版本共享。*設定 → 資料資料夾* 可以切換到：程式旁邊（便攜）、系統的應用資料資料夾，或任意你選擇的資料夾。現有檔案會被複制過去，不會刪除任何東西。

## 檔案

| 檔案 | 內容 |
|---|---|
| `config.json` | 所有設定 |
| `done.json` / `achievements_done.json` | 已完成的遊戲（以便停止後繼續） |
| `claimed_free.json` | 已領取和已跳過的免費包、啟用計數器 |
| `free_cache.json`、`appdetails_cache.json`、`license_kinds_cache.json`、`store_tags_cache.json`、`prices_cache.json` | Steam 商店資料快取;`free_cache.json` 和 `appdetails_cache.json` 以易讀格式儲存,每行一筆(3.3.8) |
| `eta_stats.json` | 時間估算學到的內容 |
| `first_seen.json` | 遊戲首次出現的時間（退款保護） |
| `own_prices.json` | 你自己的價格（每小時價格目標） |
| `free_watch.json`、`wishlist_alerts.json` | 監視器和折扣提醒的記錄 |
| `keys_redeemed.json` | 已啟用的金鑰，**已打碼** |
| `remote_tls_cert.pem`、`remote_tls_key.pem`、`remote_tls.json` | 手機遙控證書 |
| `steam_idle.log`（+ 分段） | 日誌檔案 |
| `savegames/`、`collections_backup/` | 備份 |
| `location.json`（每個使用者） | 當前使用哪個資料資料夾 |

## 資料流向

- 程式**只**與 Steam（商店、社群、Web API）通訊，以及——如果你使用的話——IsThereAnyDeal 和 GitHub（檢查更新）。
- 沒有遙測，沒有我們這邊的賬戶，沒有云端。
- 手機遙控：手機 ↔ 電腦直連，加密。

## 機密資訊

- **Steam 密碼：** 從不需要，從不儲存。
- **商店 Cookie：** Windows 上儲存在憑據管理器中；其他系統上只有開啟 *記住我* 時才儲存在 `config.json` 中。
- **API 金鑰：** 在 `config.json` 中。日誌會自動隱藏金鑰、Cookie 和程式碼。
- 不要分享 `config.json` 或設定頁面的截圖。

## 刪除一切

解除安裝程式，然後刪除 `文件/Steam Idle Automation`。在 Windows 上，刪除憑據管理器中的條目 `SteamIdleAutomation/FreePackagesCookies`。
