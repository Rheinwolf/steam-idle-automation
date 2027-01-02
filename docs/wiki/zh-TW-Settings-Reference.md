# 設定參考

所有設定都儲存在資料資料夾中的 `config.json` 裡。`code` 中的名稱就是檔案中的鍵。

在寬螢幕上，設定頁面最多把群組排成三欄：Python 約從 2100 px 視窗寬度起（1300 px 起兩欄）。更窄的視窗維持一欄。

## 常規
| 鍵 | 預設值 | 含義 |
|---|---|---|
| `api_key` | 空 | Steam Web API 金鑰（可選，32 個字元） |
| `steam_id` | 自動 | 你的 17 位 SteamID64 |
| `language` | 自動 | 程式語言：留空 = 系統語言（否則英語），或 `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga` 之一；重新啟動後生效 (1.4.0) |
| `language_autofetch` | 開 | 自動取得缺少的語言. 包括所選語言、更新後過期的語言，以及手機要求的語言。關閉後只在你要求時取得。 (3.6.0) |
| `setup_show` | `first` | 顯示設定助理: `first` (僅第一次), `always` (每次啟動), `never` (永不). 它會一步一步帶你設定最重要的選項。開機自動啟動和更新後絕不會自動開啟。 (2.9.1) |
| `steam_path` | 自動 | Steam 資料夾 |
| `steam_library` | `steamclient` | `steamclient` = Steam 自己的 `steamclient64.dll`（推薦）；`game` = 除錯：某款遊戲的 `steam_api64.dll`，否則用 Steam 自己的。舊值 `auto` 會變為 `steamclient` |
| `check_updates` | 開 | `update_mode` = `off`: 仍然檢查新版本，但只通知我 |
| `update_mode` | `load` | 自動更新: `off` = 關閉, `load` = 僅下載，準備好後通知我（建議）, `auto` = 自動安裝，執行中的遊戲繼續執行 (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | 程式啟動時檢查更新 / 執行期間檢查更新: `every` = 按固定間隔反覆檢查（建議）, `push` = 新版本一發布就通知（推播） (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | 檢查間隔 (1–999) / 單位: `minutes` = 分鐘, `hours` = 小時, `days` = 天, `weeks` = 週, `months` = 個月（30天） (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | 推播：為保險起見仍每隔多久檢查（小時） / 推播：收到訊息後隨機等待，最多（秒） (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | 合適的時機: `unused` = 我有一段時間沒使用本程式時（建議）, `away` = 電腦前沒有人時（無滑鼠和鍵盤操作）, `no_games` = 此處沒有遊戲執行時, `start` = 僅在程式啟動後不久, `now` = 下載完成後立即 / 閒置多久後安裝（分鐘） (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | 僅在一天中的特定時段安裝 / 從（時，0–23） / 到（時，0–23） (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | 提前多久通知（秒，0 = 不通知） / 「稍後」表示：多久後再試（小時） / 安裝後告訴我裝了什麼 (1.7.7) |
| `qt_update_note` | `system` | 更新提示顯示於: `system` = Windows 通知, `window` = 程式視窗內, `both` = 兩者都顯示. 如果 Windows 不顯示通知（已關閉、專注時段），則會顯示在視窗中。 (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | 標題列中的更新按鈕 / 標題列中的更新日誌按鈕 (2.3.5) |
| `qt_title_click` | `now` | 點擊「更新到 v…」時: `now` = 立即更新, `window` = 先顯示新內容 (2.3.5) |
| `qt_update_card` | true | 視窗因更新消失時顯示小卡片. 告訴你正在更新。如果視窗已隱藏或最小化，則不顯示。 (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | 僅安裝已發布至少這麼久的版本（小時） / 兩次自動更新之間至少間隔（小時） (1.7.7) |
| `update_unfinished` | `previous` | 最新版本仍在產生時: `previous` = 使用最新的完整版本（建議）, `wait` = 等待最新版本, `early` = 本機所需檔案一就緒就使用 (1.7.1) |
| `update_pending_minutes` | 15 | 版本產生期間的複查間隔（分鐘） (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | 更新日誌的語言 ("" = 與程式相同) / 更新日誌：同時顯示手機應用程式 / 更新日誌：同時顯示新測試的項目 (1.7.1) |
| `update_back_updates` | "stay" | 降級後的自動更新: `stay` = 關閉，但仍通知新版本 / `quiet` = 關閉，也不尋找新版本 / `keep` = 保持不變（可能馬上又升級回去） (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | 降級前複製設定和清單 / 保留多少份副本, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | 允許你自己啟動的安裝程式在程式執行時更新：遊戲繼續執行，程式自動重新啟動. 關閉：安裝程式會像以前一樣先詢問並關閉程式，遊戲也會隨之停止。 / 最長等待安裝程式的時間（分鐘）, 1–60 (1.7.3) |
| `autostart` | 關 | 隨電腦啟動（每個版本一個登入啟動項目） |
| `autostart_resume` | 開 | 重新啟動後繼續先前執行的模式 |
| `autostart_minimized` | 開 | 隨電腦啟動時最小化 |
| `autostart_delay` | 60 | 登入後繼續前等待的秒數（0–900）；也會等待 Steam |
| `start_order` | `staged` | `staged` = 先視窗和總覽，其餘逐一載入，`together` = 全部同時載入 (2.0.4) |
| `start_wait_seconds` | `3` | `staged`：總覽顯示後等待的秒數 (0–120) |
| `start_pause_seconds` | `2` | `staged`：兩個部分之間的秒數 (0–60) |
| `start_limit_seconds` | `90` | `staged`：超過此秒數後沒有總覽也繼續 (10–600) |
| `start_pages` | `quiet` | 總覽以外的頁面: `quiet` = 啟動後在空閒時準備（建議） · `needed` = 僅在我開啟時（節省記憶體） · `together` = 在視窗出現之前全部準備 (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: 準備下一頁前滑鼠需靜止（秒） (0–30) (2.5.6) |
| `close_action` | 詢問 | 視窗 X 的作用：`ask`（詢問）、`tray`（在時鐘旁繼續執行）或 `quit`（結束） |
| `minimize_to_tray` | 關 | 最小化按鈕也會把視窗隱藏到時鐘旁 |
| `tray_always` | 開 | 程式執行時一律在時鐘旁顯示圖示 (1.8.7) |
| `tray_keep_shown` | 開 | 讓圖示在工作列設定中保持開啟 (2.7.0) |
| `remember_window` | 開 | 像上次一樣在同一螢幕、同一位置和大小開啟，最大化/全螢幕 |
| `stop_all_buttons` | `both` | 視窗中的按鈕 (1.9.7): `both` = 兩個都顯示（建議） / `stop` = 僅「全部停止」 / `quit` = 僅「全部停止並結束」 / `none` = 都不顯示（時鐘旁的選單中仍有） |
| `stop_all_hold` | `manual` | 之後的自動啟動: `manual` = 暫停，直到我手動啟動（建議） / `minutes` = 暫停固定時間 / `none` = 立即允許（排程可能再次啟動） |
| `stop_all_hold_minutes` | 60 | 暫停分鐘數 |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | 「全部停止」會停止哪些內容: `playtime` = 遊戲時間 / `achievements` = 成就 / `free` = Free Packages / `cards` = 集換式卡牌 / `tools` = 市集、金鑰與授權清理 / `events` = 活動助手 / `pictures` = 載入商店圖片 / `scans` = 搜尋（目錄、免費清單、價格、願望清單） |
| `stop_all_ask` | `never` | 停止前詢問: `never` = 從不，按一下即可（建議） / `running` = 僅在有工作執行時 / `always` = 一律 |
| `stop_quit_ask` | `never` | 停止並結束前詢問: `never` = 從不，按一下即可（建議） / `running` = 僅在有工作執行時 / `always` = 一律 |
| `stop_quit_wait_seconds` | 15 | 留給遊戲正常結束的秒數 |
| `stop_quit_resume` | 開 | 下次自動啟動時繼續之前執行的內容 |
| `stop_quit_server` | 開 | 同時結束背景的伺服器模式 |
| `ui_window` | `qt` | Python（1.5.8 至 2.2.7）：開啟哪個視窗。自 2.2.8 起無效，只有 Qt 視窗 |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8)：設計、自訂顏色和環繞光（位置、樣式、顏色、速度、寬度等） |
| `rgb_sync` (2.0.9) | 關 | Python: 讓電腦燈光與應用程式同步。實驗性功能：尚未用真實的 RGB 裝置測試。無論是否能用，請透過 GitHub Issue 告訴我們。 |
| `rgb_source` | `auto` | 連線方式: `auto` = 自動：OpenRGB，否則 Windows, `openrgb` = 僅 OpenRGB, `windows` = 僅 Windows 動態照明 |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | OpenRGB 伺服器位址 / OpenRGB 伺服器連接埠 |
| `rgb_effect` | `app` | 效果: `app` = 與視窗相同, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | 顏色: `app` = 與視窗相同, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | 燈光如何分布: `device` = 每個裝置顯示完整一圈, `chain` = 一道光穿過所有裝置, `same` = 所有燈珠顏色相同 |
| `rgb_when` | `always` | 電腦何時亮起: `always` = 永遠, `window` = 僅當此視窗位於最前面時, `games` = 僅當有遊戲執行時 |
| `rgb_brightness` | 100 | 亮度（百分比）, 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | 每圈秒數（0 = 與視窗相同） / 每秒畫面數（建議 30） |
| `rgb_reverse` / `rgb_restore` | 關 / 開 | 反方向運行 / 之後恢復原來的燈光 |
| `rgb_skip` | [] | 參與的裝置: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8)：流暢捲動、停在整列、每格滾輪列數、列高、文字大小 |
| `qt_font` | `""` | 字型 – 內文字型 (3.6.1) |
| `qt_font_title` | `""` | 字型 – 標題字型 (3.6.1) |
| `qt_font_list` | `""` | 字型 – 清單字型 (3.6.1) |
| `qt_font_mono` | `""` | 字型 – 程式碼和數字字型 (3.6.1) |
| `font_folders` | `[]` | 字型 – 自己的資料夾 (3.6.1) |
| `font_web` | 開 | 字型 – 顯示可下載的自由字型 (3.6.1) |
| `font_shuffle` | `false` | 字型 – 隨機更換字型 (3.6.6) |
| `font_shuffle_every` | `1` | 字型 – 更換間隔 (3.6.6) |
| `font_shuffle_unit` | `"days"` | 字型 – 單位 (3.6.6) |
| `font_shuffle_from` | `"program"` | 字型 – 從哪些字型中選 (3.6.6) |
| `font_shuffle_parts` | `"one"` | 字型 – 更換哪些部分 (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | 字型 – 哪些類型 (3.6.6) |
| `font_shuffle_start` | `false` | 字型 – 每次啟動程式時也更換 (3.6.6) |
| `font_shuffle_fair` | `true` | 字型 – 全部輪過一遍之前不重複 (3.6.6) |
| `font_shuffle_tell` | `true` | 字型 – 簡短提示目前是哪個字型 (3.6.6) |
| `font_favourites` | `[]` | 字型 – 我的最愛 (3.6.6) |
| `font_sample` | `""` | 字型 – 你的試寫文字 (3.6.6) |
| `font_sample_size` | `22` | 字型 – 你的試寫文字 (px) (3.6.6) |
| `font_sample_list` | `false` | 字型 – 清單中也顯示 (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9)：清單和整個視窗的縮放百分比、帶名稱的選單 |
| `qt_zoom_snap` | `true` | 縮放級距對齊整列（建議） (3.0.5) |
| `qt_zoom_rows` | `1` | 每級縮放增減的列數（建議 1）, 1–5 (3.0.5) |
| `review_top` | 8 | 年度回顧: 任務清單中的遊戲數 (3–12) (Python, 1.9.8) |
| `review_ach_runs` | 開 | 年度回顧: 計入僅解鎖成就的執行 (Python, 1.9.8) |
| `review_names` | 開 | 年度回顧: 顯示遊戲名稱（儲存的圖片中也顯示） (Python, 1.9.8) |
| `review_humor` | 開 | 年度回顧: 帶點幽默的推薦信 (Python, 1.9.8) |
| `review_animate` | 開 | 年度回顧: 頁面和印章有動畫 (Python, 1.9.8) |
| `review_remind` | 開 | 年度回顧: 新年前後提醒 (Python, 1.9.8) |
| `review_steam` | 開 | 年度回顧: 顯示 Steam Replay 數字的頁面. 開啟年度回顧時向 Steam 取得您的 Replay，不會儲存任何內容。 (2.6.8) |
| `review_steam_compare` | 開 | 年度回顧: 並排顯示本應用程式的數字 (2.6.8) |
| `review_steam_months` | 開 | 年度回顧: 每月小時數（Steam 統計） (2.6.8) |
| `review_steam_top` | 5 | 年度回顧: 玩得最多的遊戲（Steam 統計） (0–10) (2.6.8) |
| `review_steam_open` | `browser` | 年度回顧: 開啟 Steam 頁面的位置: `browser` = 在瀏覽器中, `steam` = 在 Steam 中 (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / 開 | Python: 滑動手感: `direct` = 立即開始，柔和停下（建議）, `soft` = 柔和開始，柔和停下 / 保留已繪製的列（捲動更流暢，建議） (1.7.2) |
| `row_numbers` | 開 | Python: 為遊戲清單的列編號（僅供捲動時參考，不影響排序） (1.7.6) |
| `test_appid` | 480 | 測試按鈕使用的遊戲 |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | 開 / 關 / 關 | 切換前詢問 / 顯示登入名稱 / 也允許未記住登入的帳戶（Steam 會詢問密碼） |
| `account_after` | `none` (`same`, `last`) | Steam 帳戶 – 切換之後: `none` = 不啟動任何功能, `same` = 繼續之前執行的功能, `last` = 啟動該帳戶上次執行的功能 |
| `account_parts` | `lists, free, targets, library` | 每個帳戶分開儲存: `lists` = 已完成的遊戲, `free` = Free Packages 歷史, `targets` = 遊戲時數和成就設定, `library` = 排除項目和收藏庫篩選 |
| `account_start_steam` / `account_silent` / `account_go_online` | 開 / 開 / 開 | 之後重新啟動 Steam / 最小化啟動 Steam / 為該帳戶關閉 Steam 離線模式 |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | 關 / 60 / 120 / 10 | Steam 無法關閉時強制結束（雲端存檔可能不完整） / 等待 Steam 關閉的秒數 / 等待登入的秒數 / 保留的備份數（0 = 全部） |
| `shots_show` | `all` | 擷圖: `all` = 所有圖片, `local` = 僅未上傳的, `uploaded` = 僅已上傳的, `unlisted` = 僅 Steam 清單中缺少的 |
| `shots_sort` | `newest` | 擷圖 – 順序: `newest` = 最新的在前, `oldest` = 最舊的在前, `largest` = 最大的在前, `smallest` = 最小的在前 |
| `shots_double` / `workshop_double` | `open` / `web` | 按兩下: `open` = 開啟, `folder` = 開啟資料夾, `steam` = Steam 擷圖管理員 / `web` = 工作坊頁面, `steam` = 在 Steam 中開啟, `folder` = 開啟資料夾 |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / 開 / 關 | 預覽寬度（像素） / 開啟頁面時讀取 / 顯示這台電腦上的所有 Steam 帳戶 |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / 開 / 開 | 匯出: `zip` = 一個 ZIP 檔案, `folder` = 一個資料夾 / 依遊戲和日期命名檔案 / 每款遊戲一個資料夾 |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | 新增圖片: `file` = 使用檔案的日期, `now` = 使用今天的日期 / JPG 品質（百分比） / 最長邊（像素，0 = Steam 允許的最大值） |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | 備份資料夾 / 保留的備份數（0 = 全部） |
| `workshop_show` / `workshop_titles` | `all` / 開 | 工作坊: `all` = 所有物品, `outdated` = 僅等待更新的, `problems` = 僅有問題的, `orphan` = 僅未安裝的遊戲 / 向 Steam 查詢名稱和最新版本 |
| `event_mode` | `remind` (`off`, `auto`) | Steam 活動 – 允許應用程式做什麼: `off` = 什麼都不做, `remind` = 僅提醒（不更改 Steam 上的任何內容）, `auto` = 自動瀏覽佇列並領取免費物品 |
| `event_queue_type` | `new` (`soon`, `releases`) | Steam 活動 – 哪個佇列: `new` = 為您推薦的新品, `soon` = 即將推出, `releases` = 所有新品 |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | 開 / 關 / 開 / 開 / 開 | Steam 活動 – 特賣有獎勵時瀏覽探索佇列 / 沒有特賣時也瀏覽（沒有獎勵） / 如果特賣提供，領取每日免費貼圖 / 在這台電腦上顯示訊息 / 在手機上顯示訊息 |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Steam 活動 – 兩次檢查之間的小時數 [1–48] / 不早於這個鐘點（0–23） [0–23] / 每天最多佇列數 [1–10] / 每款遊戲的停頓秒數 [1–60] / 提前多少天預告（0 = 僅開始時） [0–14] / 結束前多少天提醒（0 = 從不） [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Steam 活動 – 提醒內容: `sale` = 大型特賣開始, `open` = 今天尚未領取的物品, `ending` = 特賣即將結束且仍有物品未領, `awards` = Steam 大獎, `nextfest` = 提供免費試玩的 Next Fest, `fest` = 主題遊戲節 |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | 開 / 開 / 開 / 開 / 開 | 其他商店的免費遊戲 – 查看其他商店的免費遊戲 / 預告的遊戲開始後不久再次查看 / 同時顯示已預告的遊戲 / 在這台電腦上顯示訊息 / 在手機上顯示訊息 |
| `gw_stores` | `epic, gog, prime` | 其他商店的免費遊戲 – 商店: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | 其他商店的免費遊戲 – 通知內容: `new` = 新的免費遊戲, `ending` = 即將結束的贈送, `next` = 已預告的遊戲 |
| `gw_hours` / `gw_end_hours` | 6 / 6 | 其他商店的免費遊戲 – 查看間隔（小時） [1–168] / 「即將結束」的界限（結束前小時數） [1–72] |
| `gw_prime_days` | 34 | 其他商店的免費遊戲 – Prime 遊戲在清單中保留（天） [7–120]. Amazon 只公布遊戲開始的日期，從不公布結束日期。超過這個天數後遊戲會從清單中消失，但可能仍可領取。 |
| `gw_extras` / `gw_hide_done` | 關 / 關 | 其他商店的免費遊戲 – 同時顯示免費附加內容（DLC） / 隱藏已領取的遊戲 |
| `gw_country` | – | 其他商店的免費遊戲 – 商店國家/地區. 兩個字母，決定貨幣（DE = 歐元）。 |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | 開 / 開 / 開 / 開 | 發售日曆 – 關注願望清單的發售日期 / 在計劃發售時間後不久再檢查一次 / 在這台電腦上顯示訊息 / 在手機上顯示訊息 |
| `cal_tell` | `soon, out, moved, dated` | 發售日曆 – 通知內容: `soon` = 即將發售, `out` = 已發售, `moved` = 日期已變更, `dated` = 日期已公布 |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | 發售日曆 – 提前多少天提醒 [1–60] / 額外提醒，提前天數（0 = 無） [0–180] / 提醒不早於（時） [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | 開 / 開 / 開 / 開 | 發售日曆 – 包括 DLC、原聲音樂和軟體 / 包括搶先體驗發售 / 包括只有月份、季度或年份的遊戲 / 包括沒有任何日期的遊戲 |
| `cal_hours` / `cal_past_days` | 12 / 30 | 發售日曆 – 查看間隔（小時） [1–168] / 已發售遊戲繼續顯示（天） [0–365] |
| `cal_view` | `month` | 發售日曆 – 日曆開啟時顯示為: `month` = 月, `list` = 清單 |
| `cal_week` | `auto` | 發售日曆 – 每週開始於: `auto` = 與系統相同, `monday` = 星期一, `sunday` = 星期日 |
| `gn_on` | 開 | 你的遊戲的新聞 – 收集我的遊戲的新聞 (3.2.4) |
| `gn_games` | `all` | 你的遊戲的新聞 – 查看: `all` = 收藏庫中的所有遊戲 / `played` = 我玩過的遊戲 / `recent` = 最近兩週的遊戲 (3.2.4) |
| `gn_notify` | `star` | 你的遊戲的新聞 – 有新聞時通知我: `off` = 不通知 / `star` = 有星號的遊戲 / `recent` = 最近兩週的遊戲和有星號的遊戲 / `played` = 我玩過的所有遊戲 / `all` = 所有遊戲 (3.2.4) |
| `gn_tell` | `patch, news` | 你的遊戲的新聞 – 通知內容: `patch` = 更新說明 / `news` = 新聞 / `press` = 媒體 (3.2.4) |
| `gn_hours_recent` | 6 | 你的遊戲的新聞 – 有星號和最近兩週的遊戲：每隔（小時） [1–168] (3.2.4) |
| `gn_hours_played` | 24 | 你的遊戲的新聞 – 其他玩過的遊戲：每隔（小時） [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | 你的遊戲的新聞 – 其餘所有遊戲：每隔（小時） [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | 你的遊戲的新聞 – 每小時最多詢問 Steam 的次數 [10–1200] (3.2.4) |
| `gn_pause` | 2 | 你的遊戲的新聞 – 兩次詢問之間的間隔（秒） [1–60] (3.2.4) |
| `gn_each` | 5 | 你的遊戲的新聞 – 每款遊戲的最新文章數 [1–20] (3.2.4) |
| `gn_keep_days` | 90 | 你的遊戲的新聞 – 文章在清單中保留（天） [7–730] (3.2.4) |
| `gn_bundle` | 60 | 你的遊戲的新聞 – 把新聞合併為一則訊息（分鐘，0 = 立即） [0–1440] (3.2.4) |
| `gn_press` | 關 | 你的遊戲的新聞 – 也包括媒體文章 (3.2.4) |
| `gn_guess` | 開 | 你的遊戲的新聞 – 「Update 1.2」之類的標題即使沒有 Steam 標記也算更新說明 (3.2.4) |
| `gn_translate` | 開 | 你的遊戲的新聞 – 有譯文時顯示譯文 (3.2.4) |
| `gn_open_reads` | 開 | 你的遊戲的新聞 – 開啟文章即標為已讀 (3.2.4) |
| `gn_unread` | 關 | 你的遊戲的新聞 – 開始時只顯示未讀 (3.2.4) |
| `gn_view` | `all` | 你的遊戲的新聞 – 首先顯示: `all` = 全部 / `patch` = 更新說明 / `news` = 新聞 / `press` = 媒體 (3.2.4) |
| `gn_desktop` | 開 | 你的遊戲的新聞 – 在這台電腦上顯示訊息 (3.2.4) |
| `gn_phone` | 開 | 你的遊戲的新聞 – 在手機上顯示訊息 (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | 開 / 開 / 開 | 絆線 – 監視遊戲時間（建議） / 當 Steam 沒有增加遊戲時間時提醒 / 當應用程式與 Steam 顯示的時數不同時提醒 |
| `tripwire_minutes` | 120 | 絆線 – 提醒前沒有新增時間的分鐘數（30–1440，建議 120） |
| `tripwire_diff_hours` | 3 | 絆線 – 允許的小時差（0.5–100，建議 3） |
| `tripwire_check_minutes` | 10 | 絆線 – 每隔 … 分鐘查詢 Steam（5–120，建議 10） |
| `tripwire_confirm` | 3 | 絆線 – 提醒前連續異常的檢查次數（1–20，建議 3） |
| `tripwire_repeat_hours` | 24 | 絆線 – … 小時後再次提醒同一問題（0 = 從不，建議 24） |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | 開 / 開 / 開 / 開 | 絆線 – 學習 Steam 平時的延遲，必要時等待更久（建議） / 恢復正常時也提醒 / 在這台電腦上顯示訊息 / 在手機上顯示訊息 |
| `tripwire_restart` | 開 | 絆線 – 結束並重新啟動 Steam 不再計時的遊戲 (2.8.6) |
| `tripwire_catch_up` | 開 | 絆線 – 補上 Steam 缺少的時間 (2.8.6) |
| `tripwire_tries` | 2 | 絆線 – 放棄前每個遊戲的嘗試次數 (2.8.6) |
| `tripwire_done_minutes` | 30 | 絆線 – 已結束的遊戲：允許的偏差（分鐘） (2.8.6) |
| `tripwire_ignore` | 空 | 絆線 – 從不檢查這些遊戲（AppID，以逗號分隔） |
| `dice_state` | `any` | 今天玩什麼？ – 哪些遊戲 (2.8.0): `any` = 全部, `new` = 從未真正玩過, `started` = 已開始玩, `forgotten` = 被遺忘的 |
| `dice_players` | `any` | 今天玩什麼？ – 誰來玩: `any` = 無所謂, `solo` = 單人, `coop` = 合作, `couch` = 同螢幕一起, `multi` = 多人 |
| `dice_installed` / `dice_genres` | `any` / `[]` | 今天玩什麼？ – 已安裝: `any`, `yes`, `no` / 遊戲類型 |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | 今天玩什麼？ – 最多 … 小時通關 [0–500] / 至少 … 小時通關 [0–500] / 好評率至少 … % [0–100]; 0 = 無所謂 |
| `dice_count` | 1 | 今天玩什麼？ – 每次擲出的遊戲數 [1–6] |
| `dice_weight` | `equal` | 今天玩什麼？ – 更常出現: `equal` = 一視同仁, `new` = 玩得少的, `reviews` = 評價好的, `short` = 很快通關的, `forgotten` = 很久沒玩的 |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | 今天玩什麼？ – 「從未真正玩過」：不超過 … 小時 [0–100] / 「被遺忘」：… 天沒玩 [1–3650] / 不重複最近 … 個建議 [0–500] |
| `dice_real` / `dice_free` / `dice_family` | 開 / 開 / 開 | 今天玩什麼？ – 只算真正玩過的時間：扣除本程式掛機的時數 / 包括免費遊戲 / 包括 Steam 家庭的遊戲 |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | 關 / 關 / 關 / 關 / 關 / 開 | 今天玩什麼？ – 包括軟體 / 包括工具 / 包括試玩版 / 包括原聲帶和其他附加內容 / 包括資料不全的遊戲 / 顯示骰子滾動動畫 |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | 追趕計算器 – 我每天的時數 (3.0.8): `nonstop` = 全天不停, `weeks` = 與最近兩週相同, `own` = 自訂數值 [1–24] |
| `chase_lead` | 1 | 追趕計算器 – 領先多少小時算超過 |
| `chase_still` / `chase_same` / `chase_nonstop` | 開 / 開 / 開 | 追趕計算器 – 顯示這些情況: 如果對方停下 / 如果對方照舊 / 如果對方全天執行 |
| `chase_sort` | `hours` | 追趕計算器 – 排序: `hours` = 時數最多的在前, `soon` = 最快超過的在前 |
| `chase_refresh_hours` | 12 | 追趕計算器 – … 小時後重新讀取公開的個人檔案（0 = 僅用按鈕） |
| `chase_game` / `chase_rivals` | 0 / `{}` | 追趕計算器 – 尋找遊戲 (AppID) / 玩家 |
| `dice_conds` / `dice_match` | `[]` / `all` | 今天玩什麼？ – 自訂條件 / 遊戲符合的要求：: `all` = 滿足所有條件, `any` = 至少滿足一個條件 |
| `dice_never` / `dice_last` | `[]` / `[]` | 今天玩什麼？ – 永不建議 (AppIDs) / 不重複最近 … 個建議 (AppIDs) |
| `awake_on` | 開 | 電腦睡眠 – 有工作執行時保持電腦喚醒 (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | 電腦睡眠 – 為以下功能保持喚醒: `playtime` = 遊戲時長, `achievements` = 成就, `free` = 免費包, `cards` = 掛卡 |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | 關 / 開 / 關 / 關 | 電腦睡眠 – 同時保持螢幕開啟 / 僅在等待時也保持喚醒（自己的遊戲、排程、網路、Steam） / 只等待新遊戲時也保持喚醒 / 使用電池時也保持 |
| `awake_battery_min` | 30 | 電腦睡眠 – 使用電池時的下限（%） [5–100] |
| `inv_on` | 關 | 對好友隱身 – 掛機時對好友隱藏我 (3.2.9) |
| `inv_status` | `invisible` | 對好友隱身 – 掛機時的狀態: `invisible` = 隱身，聊天仍可用（建議） / `offline` = 離線，無聊天 (3.2.9) |
| `inv_after` | `before` | 對好友隱身 – 之後的狀態: `before` = 和之前一樣（建議） / `online` = 線上 / `away` = 離開 / `busy` = 忙碌 / `nothing` = 保持隱藏 (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | 對好友隱身 – 在以下功能執行時隱藏: `playtime` = 遊戲時長 / `achievements` = 成就 / `cards` = 掛卡 (3.2.9) |
| `inv_paused` | 開 | 對好友隱身 – 暫停期間也保持隱藏 (3.2.9) |
| `inv_own` | 關 | 對好友隱身 – 我自己玩遊戲時顯示我 (3.2.9) |
| `inv_delay` | 60 | 對好友隱身 – 最後一個遊戲結束後恢復（秒） [0–3600] (3.2.9) |
| `inv_respect` | 開 | 對好友隱身 – 如果我中途改過狀態，就不再變更 (3.2.9) |
| `inv_strict` | 關 | 對好友隱身 – 隱藏後才啟動遊戲 (3.2.9) |
| `inv_window` | 關 | 對好友隱身 – 僅在特定時段 (3.2.9) |
| `inv_from` | 8 | 對好友隱身 – 從（點） [0–23] (3.2.9) |
| `inv_to` | 18 | 對好友隱身 – 到（點） [0–23] (3.2.9) |
| `inv_tell` | `trouble` | 對好友隱身 – 電腦和手機上的通知: `trouble` = 僅在出錯時 / `all` = 每次 / `none` = 從不 (3.2.9) |
| `after_action` | `none` | 電腦睡眠 – 全部完成後: `none` = 保持開機, `sleep` = 睡眠, `hibernate` = 休眠, `shutdown` = 關機 |
| `after_parts` | `playtime, achievements, free, cards` | 電腦睡眠 – 以下功能必須完成 |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | 電腦睡眠 – 滑鼠鍵盤無人操作（分鐘，0 = 不檢查） [0–240] / 可取消的倒數（秒） [30–3600] / 「稍後」等待（分鐘） [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | 關 / 開 / 關 | 電腦睡眠 – 排程時段結束視為完成 / 其他程式保持喚醒時等待（影片、下載） / 每次都執行（否則僅一次，之後保持開機） |
| `after_window` / `after_from` / `after_to` | 關 / 22 / 7 | 電腦睡眠 – 僅在特定時段 / 從（點） / 到（點） |
| `after_desktop` / `after_phone` | 開 / 開 | 電腦睡眠 – 在這台電腦上顯示訊息 / 在手機上顯示訊息 |
| `cost_on` | 開 | 電費 – 顯示電費 (3.0.9) |
| `cost_watts` | 60 | 電費 – 掛機時電腦的功耗（瓦） [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | 電費 – 每度電價 [0–10000] / 貨幣 (3.0.9) |
| `cost_anyway` | `never` | 電費 – 電腦本來就會開著嗎？: `never` = 不會，只為掛機而開, `hours` = 會，在特定時段, `always` = 會，一直開著 (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | 電費 – 本來就開著：從（點） / 本來就開著：到（點） (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | 電費 – 在這些日子: `0` = 一, `1` = 二, `2` = 三, `3` = 四, `4` = 五, `5` = 六, `6` = 日 (3.0.9) |
| `cost_extra_watts` | 5 | 電費 – 電腦本來就開著時掛機的額外功耗（瓦） [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | 電費 – 計入內容: `playtime` = 遊戲時長, `achievements` = 成就 (3.0.9) |
| `cost_main` | `month` | 電費 – 大號數字: `today` = 今天, `week` = 最近 7 天, `month` = 本月, `year` = 今年, `all` = 全部記錄 (3.0.9) |
| `cost_night` | 關 | 電費 – 特定時段的第二電價（夜間電價） (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | 電費 – 第二電價（每度） [0–10000] / 第二電價：從（點） / 第二電價：到（點） (3.0.9) |
| `net_watch` | 開 | 網路中斷 – 偵測網路中斷（建議） (2.5.1) |
| `net_check_minutes` | 1 | 網路中斷 – 每隔幾分鐘檢查網路（1–60，建議 1） (2.5.1) |
| `net_compare` | 開 | 網路中斷 – 恢復後與 Steam 核對（建議） (2.5.1) |
| `net_compare_minutes` | 120 | 網路中斷 – 等待 Steam 更新的分鐘數（30–720，建議 120） (2.5.1) |
| `net_catch_up` | 開 | 網路中斷 – 補上缺少的遊戲時間和成就（建議） (2.5.1) |
| `net_min_minutes` | 2 | 網路中斷 – 中斷至少幾分鐘才提醒（0–120，建議 2） (2.5.1) |
| `net_note_back` | 開 | 網路中斷 – 網路恢復時提醒（建議） (2.5.1) |
| `net_note_result` | 開 | 網路中斷 – 通知核對結果（建議） (2.5.1) |
| `net_board` | 開 | 網路中斷 – 在手機應用程式中顯示一次結果（建議） (2.5.1) |
| `net_desktop` | 開 | 網路中斷 – 在這台電腦上顯示訊息 (2.5.1) |
| `net_phone` | 開 | 網路中斷 – 在手機上顯示訊息 (2.5.1) |
| `net_keep` | 開 | 網路中斷 – 儲存網路中斷歷史. 每次中斷都會連同開始、結束、時長以及與 Steam 核對的結果寫入這台電腦的快取資料庫。電腦和手機在「網路和 IP 位址」中顯示。 (2.8.5) |
| `net_keep_days` | 365 | 網路中斷 – 中斷記錄保留（天）. 0 = 永久。最多保留最新的 5,000 次中斷。 (2.8.5) |
| `net_keep_short` | 開 | 網路中斷 – 也記錄沒有提醒的短暫中斷 (2.8.5) |
| `net_public_ip` | 開 | 網路中斷 – 查詢網際網路上的位址. 向 Cloudflare 詢問這台電腦來自哪個位址，僅在有人在電腦或手機上查看概覽時進行。不會傳送其他內容。 (2.8.5) |

## 收藏庫
| 鍵 | 預設值 | 含義 |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | 開 | 哪些算作收藏庫 |
| `include_demos` | 關 | 試玩版. 關閉：無論以何種方式啟動，試玩版都不會獲得遊戲時間。是否為試玩版由 Steam 自己說明，而不是看名稱。 (4.0.6) |
| `include_unclear` | 關 | Steam 未說明類型的項目. Steam 沒有說明這些是否為試玩版。關閉時，它們不會獲得遊戲時間。 (4.0.6) |
| `extra_appids` | 空 | 手動新增的 AppID |
| `excluded` | 反作弊遊戲 | 永不啟動 |
| `hidden_games` | `[]` | 已隱藏的遊戲 (AppIDs) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | 隱藏位置： `library` = 遊戲時數和成就, `tools` = 統計、報告和工具, `files` = 存檔、螢幕擷圖和工作坊, `phone` = 手機應用程式、語音和 AI (3.2.2) |
| `hide_running` | off | 隱藏的遊戲在執行時仍然顯示 (3.2.2) |
| `hide_alone` | off | 不為隱藏的遊戲累積時數，也不解鎖成就 (3.2.2) |
| `hide_sums` | on | 將隱藏的遊戲計入總計和進度 (3.2.2) |
| `hide_note` | on | 在清單下方顯示隱藏了多少遊戲 (3.2.2) |
| `auto_refresh_minutes` | 3 | 執行時重新載入收藏庫，0 = 關 |
| `watch_for_new_games` | 開 | 待機而不是結束 |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | 開 / 開 / 開 | 遊戲圖片 – 在收藏庫清單中顯示圖片 / 在 Steam 查找較新遊戲的圖片 / 用 SteamGridDB 補齊缺少的圖片 (1.6.8) |
| `sgdb_key` | 空 | SteamGridDB 金鑰. 免費：在該網站用 Steam 登入，並從 API 頁面複製金鑰。金鑰會加密儲存。 |
| `pic_sgdb_style` | `any` | SteamGridDB 圖片的風格: `any` = 評分最高，任意風格, `alternate` = 其他美術圖, `blurred` = 模糊背景, `white_logo` = 白色標誌, `material` = 扁平簡潔, `no_logo` = 無標誌 |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | 關 / 關 | 允許搞笑圖片 / 允許標記為成人的圖片 |
| `pic_retry_days` | 14 | 多少天後重新查找缺少的圖片, 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | 開 / 開 / 256 | Python: 啟動後將所有已儲存的圖片讀入記憶體（建議） / 在背景從 Steam 取得整個收藏庫缺少的圖片（建議） / 圖片佔用記憶體（MB，建議 256）, 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | 開 | 在商店搜尋和 Free Packages 中也顯示圖片 (1.7.4) |
| `spic_on` / `spic_paused` | 關 / 關 | 整個 Steam 商店的圖片 / 已由你暫停 (1.7.4) |
| `spic_scope` | `store` | 哪些圖片: `store` = 整個商店（先載入收藏庫和願望清單）, `library` = 僅我的收藏庫, `wishlist` = 僅我的願望清單 (1.7.4) |
| `spic_size` | `normal` | 圖片大小: `small` = 小，231 x 87（每張約 12 KB）, `normal` = 一般，460 x 215（每張約 42 KB，建議）, `large` = 大，920 x 430（每張約 95 KB） (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | 開 / 開 / 開 / 開 / 開 / 開 | 遊戲的圖片 / DLC 的圖片 / 試玩版的圖片 / 軟體的圖片 / 其他一切（原聲帶、影片、模組、硬體） / 包括尚未發行的 (1.7.4) |
| `spic_min_reviews` | 0 | 僅限評論數至少為此值的遊戲（0 = 全部） (1.7.4) |
| `spic_folder` | "" | 這些圖片的儲存位置 (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | 這些圖片最多佔用（GB，0 = 不限） / 磁碟一律保留的可用空間（GB） (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | 同時載入的圖片數（建議 6） / 每秒最多圖片數（建議 20，減輕 Steam 伺服器負擔） / 速度限制（Mbit/s，0 = 無） (1.7.4) |
| `spic_when` | `always` | 何時載入: `always` = 一律在背景（建議）, `idle` = 僅當應用程式沒有其他工作時, `window` = 僅在特定時段 (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | 從（小時，0–23） / 到（小時，0–23） (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | 開 / 90 | 我玩遊戲時暫停（建議） / 多少天後檢查變更的圖片（0 = 從不） (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | 開 / 開 / 開 / 開 / 開 | Steam 家庭（借用的遊戲） (1.6.9) – 讀取 Steam 家庭 / 家庭（借用） / 也列出我從未玩過的可借用遊戲 / 在收藏庫中顯示「擁有者」欄 / 讀取誰在何時玩過什麼 |
| `family_idle` / `family_achievements` | 關 / 關 | 掛機借用的遊戲（遊戲時間） / 在借用的遊戲中解鎖成就 |
| `family_quiet_days` | 14 | 若他人在最近 … 天內玩過，就不碰該遊戲（0 = 關閉） [0–365] |
| `family_min_copies` | 1 | 僅限家庭至少擁有 … 份的遊戲 [1–6] |
| `family_max_parallel` | 0 | 同時執行的借用遊戲（0 = 無單獨限制） [0–32] |
| `family_guard_own_days` | 0 | 若他人在最近 … 天內玩過，也不碰我自己共享的遊戲（0 = 關閉） [0–365] |
| `family_skip_members` | 空 | 絕不掛機這些人的遊戲 (名稱或 SteamID64，以逗號分隔) |
| `family_refresh_hours` | 24 | 每隔 … 小時重新詢問 Steam [1–720] |

## 遊戲時間
| 鍵 | 預設值 | 含義 |
|---|---|---|
| `skip_above_hours` | 100 | 目標遊戲時間，0 = 無目標 |
| `hours_per_game` | 12 | 每次執行的上限，0 = 無 |
| `max_parallel` | 30 | 同時執行的遊戲數（1–32） |
| `slot_share` | 關 | 將空閒的成就位置用於遊戲時間 |
| `slot_share_total` | 32 | 兩種模式合計的位置數（1–32） |
| `slot_share_pick` | `most_left` | 由哪個遊戲讓出位置：`most_left` = 離目標最遠的 / `least_left` = 離目標最近的 / `newest` = 最後啟動的 / `longest_run` = 執行時間最長的 |
| `slot_share_same_game` | 開 | 如果等待的遊戲本身正在掛機，則使用它自己的位置 |
| `playlist_active` | `""` | 執行內容 (2.0.8): `""` = 整個收藏庫 / `@paid` = 僅付費遊戲 / `@free` = 僅免費遊戲 / `@free_first` = 先免費遊戲，後付費遊戲 / `@paid_first` = 先付費遊戲，後免費遊戲 / `@touch` = 每款遊戲執行幾分鐘 (3.0.3) / `id` = 播放清單 |
| `playlists` | `[]` | 播放清單: `name`, `games` (≤ 32), `goal` = `endless` (直到您停止) / `total` (直到每款遊戲達到 X 小時) / `each` (每款遊戲 X 小時後停止) / `app` (設定中的目標), `hours`, `parallel` (同時執行數（0 = 自動）), `order` = `list` (按此清單) / `app` (按收藏庫上方所選), `excluded` (也執行排除清單中的遊戲) |
| `playlist_paid` | `goal: app` | 僅付費遊戲: `goal`, `hours`, `parallel`, `unsold` (也包括 Steam 已下架的遊戲（價格未知）) |
| `playlist_split` | `goal: app` | 先免費遊戲，後付費遊戲 / 先付費遊戲，後免費遊戲 / 僅免費遊戲: `goal`, `hours`, `parallel`, `fill` (下方表格可使用上方表格空出的位置), `unknown` (沒有價格的遊戲), `family` (從家庭借來的遊戲) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | 每款遊戲執行幾分鐘: 每款遊戲的分鐘數, 1–600 (3.0.3) |
| `touch_games` | `all` | 哪些遊戲: `all` = 所有遊戲一起 / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | 額外分鐘數, 0–30. Steam 按整分鐘計算且略有延遲。留一點餘量就能確保達到目標。 (3.0.3) |
| `touch_parallel` | `0` | 每款遊戲執行幾分鐘: 同時執行數（0 = 自動）, 0–32 (3.0.3) |
| `run_save_restart` | `all` | 遊戲執行時儲存: `all` = 停止所有遊戲，然後重新開始 / `needed` = 僅重新啟動時間有變化的遊戲. 適用於帶「儲存」按鈕的設定。無論哪種方式，已執行的時間都會計入。 (3.1.6) |
| `plan_active` | `""` | 執行哪個計畫： `id` (3.1.7) |
| `plans` | `[]` | 計畫由依序執行的區塊組成。每個區塊決定哪些遊戲、執行多久、按什麼順序。 `name`, `blocks`： `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | 檢視的第一個清單: `all` = 全部 / `open` = 未完成 / `done` = 已完成 / `skipped` = 已略過 (3.0.3) |
| `list_start_when` | `switch` | 何時選取: `switch` = 每次切換檢視時 / `start` = 僅在程式啟動時，之後每個檢視記住自己的清單 (3.0.3) |
| `list_start_playtime` | `""` | 檢視的第一個清單 – 遊戲時長: `""` = 與所有檢視相同 (3.0.3) |
| `list_start_achievements` | `""` | 檢視的第一個清單 – 成就: `""` = 與所有檢視相同 / `checked` = 已檢查 (3.0.3) |
| `list_start_free` | `""` | 檢視的第一個清單 – 免費包: `""` = 與所有檢視相同 (3.0.3) |
| `slot_share_resume` | `first` | 暫停的遊戲如何繼續：`first` = 最先，優先於其他遊戲 / `queue` = 依正常順序 |
| `slot_share_batch` | 1 | 等待的遊戲達到此數量時讓出位置 |
| `slot_share_wait_minutes` | 60 | ……或等待這麼多分鐘後（0 = 從不） |
| `slot_share_keep_minutes` | 5 | 不暫停將在此時間內完成的遊戲（分鐘） |
| `slot_share_min_run_minutes` | 0 | 每個遊戲至少執行（分鐘） |
| `slot_share_return_seconds` | 30 | 多久後歸還位置（秒） |
| `slot_share_slow_minutes` | 30 | 解鎖達到此時長即視為緩慢（每個遊戲的分鐘數） |
| `slot_share_slow_max` | 0 | 同時進行的緩慢解鎖數（0 = 無單獨限制） |
| `playtime_order` | `least_left` | 順序 |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / 空 | 每小時價格目標 |
| `paid_on` | 關 | 實付價格 – 自動讀取購買記錄 (3.3.0) |
| `paid_days` | 1 | 實付價格 – 幾天後重新讀取 [1–30] (3.3.0) |
| `paid_else` | `regular` | 實付價格 – 沒有已知購買記錄的遊戲: `regular` = 使用 Steam 原價 / `current` = 使用今天的 Steam 價格 / `none` = 不計入 (3.3.0) |
| `paid_split` | `price` | 實付價格 – 一次購買多個遊戲: `price` = 按原價比例分攤 / `even` = 平均分攤 (3.3.0) |
| `paid_dlc` | 關 | 實付價格 – 將 DLC 和原聲帶計入遊戲價格 (3.3.0) |
| `paid_gifts` | 開 | 實付價格 – 把送給他人的禮物計入支出 (3.3.0) |
| `paid_ingame` | 開 | 實付價格 – 把遊戲內購買計入支出 (3.3.0) |
| `paid_guard` | 開 | 實付價格 – 退款保護從實際購買日算起 (3.3.0) |
| `paid_tell` | `deadline, cheaper` | 實付價格 – 通知內容: `deadline` = 退款期限即將結束 / `cheaper` = 仍可退款的遊戲降價了 (3.3.0) |
| `paid_tell_days` | 2 | 實付價格 – 到期前幾天提醒 [1–13] (3.3.0) |
| `paid_cheaper` | 20 | 實付價格 – 便宜多少百分比時提醒 [1–90] (3.3.0) |
| `paid_desktop` | 開 | 實付價格 – 在這台電腦上顯示訊息 (3.3.0) |
| `paid_phone` | 開 | 實付價格 – 在手機上顯示訊息 (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | 以破關時間為目標 (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | IGDB 存取、收藏庫中的欄位、多少天後重新詢問 IGDB (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | 開 / 14 / 2.0 | 退款保護 |
| `licence_check` / `licence_retry_days` | 開 / 7 | 略過沒有授權的遊戲 / 多少天後再次詢問 Steam [1–365] (1.7.5) |
| `dlc_check` | 開 | 略過帳戶中沒有的 DLC 的成就 (2.4.5) |
| `dlc_archived` | 開 | 也略過已封存的成就 (2.4.5) |
| `dlc_button` | 開 | 在清單上方顯示「缺少的 DLC」 (2.4.5) |
| `dlc_prices` | 開 | 查詢缺少的 DLC 的價格 (2.4.5) |
| `dlc_retry_days` | 7 | 多少天後重新檢查此類遊戲 (2.4.5) |
| `dlc_click_minutes` | 10 | 在 Steam 中開啟 DLC 後多久重新檢查（分鐘） (2.4.5) |
| `dlc_price_hours` | 24 | 缺少的 DLC 價格保留（小時） (2.4.5) |
| `achs_on` | 開 | 成就視窗中的「組別」頁面 (2.5.9) |
| `achs_run` | 開 | 自動執行遵守目標 (2.5.9) |
| `achs_goal` | 100 | 每組目標（%） (2.5.9) |
| `achs_goal_dlc` | 100 | 每個 DLC 組的目標（%） (2.5.9) |
| `achs_pick` | common | 低於 100 % 時先解鎖哪些: `common` = 先解鎖最常見的（建議）, `rare` = 先解鎖最稀有的, `order` = 依遊戲中的順序, `random` = 隨機 (2.5.9) |
| `achs_sort` | steam | 組別的順序: `steam` = 與 Steam 相同, `name` = 依名稱, `least` = 進度最少的在前, `most` = 進度最多的在前, `size` = 最大的組在前 (2.5.9) |
| `achs_show` | all | 開啟時顯示的組別: `all` = 所有組別, `open` = 未完成, `done` = 已達目標, `closed` = 無法達成 (2.5.9) |
| `achs_single` | 開 | 只有一組的遊戲也顯示 (2.5.9) |
| `achs_column` | 開 | 成就清單中的「組別」欄 (2.5.9) |
| `achs_english` | 關 | 組別名稱使用英文 (2.5.9) |
| `pause_when_playing` / `pause_ignore` | 開 / 空 | 你玩時暫停 |
| `limit_watch` | 開 | 當我自己啟動遊戲而 Steam 位置已滿時通知我 (1.9.9) |
| `limit_watch_action` | `room` | 此時的處理: `tell` = 僅通知 / `room` = 通知，並由一個掛機遊戲讓出位置 |
| `limit_watch_pick` | `most_left` | 由哪個遊戲讓出位置: `most_left` = 離目標最遠的 / `least_left` = 離目標最近的 / `newest` = 最後啟動的 / `longest_run` = 執行時間最長的 |
| `limit_watch_total` | 32 | 超過此遊戲數即視為已滿（1–32） |
| `limit_watch_seconds` | 5 | 檢查間隔（秒） |
| `limit_watch_after_seconds` | 0 | 僅當我的遊戲已執行（秒） |
| `limit_watch_repeat_minutes` | 0 | 再次提醒間隔（分鐘，0 = 每個遊戲一次） |
| `limit_watch_desktop` | 開 | 在此電腦上通知 |
| `limit_watch_phone` | 開 | 在手機應用程式中通知 |
| `limit_watch_room_default` | 開 | 一次性切換到 `room`（2.1.7）已完成 |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | 開 / `pause` (`notify`) / `playtime, achievements, cards` | 在其他裝置上玩遊戲 |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | 兩次檢查的間隔（秒） / 遊戲結束後的等待時間（分鐘） / 沒有回應多少分鐘後繼續（0 = 一直等待） |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | 開 / 開 / 關 / 空 | 查詢我已登入的 Steam 裝置（Steam 登入） / 查詢 Steam 個人檔案（Web API 金鑰） / 也計入非 Steam 遊戲（僅裝置清單） / 不計入的裝置 |
| `rank_card` | 開 | 在統計頁面顯示排名獵人 (1.9.5) |
| `rank_cards_first` | 開 | 在排名獵人上方顯示數字卡片 (3.0.1) |
| `rank_view` | `all` | 倒數與目標對象: `all` = 全部 / `paid` = 僅付費遊戲 / `known` = Steam 計入 (2.4.9) |
| `rank_table` | 開 | 顯示「全部 / 僅付費遊戲」表格 (2.4.9) |
| `rank_goal_mode` | `list` | 目標: `list` = 來自清單 / `step` = 每隔若干小時 |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | 目標清單. 用分號分隔,也可以寫 50k。加上名字就成了對手:Friend = 40k。對手在兩種方式中都有效。 |
| `rank_step_hours` | 2000 | 每 … 小時一個目標 |
| `rank_step_rows` | 5 | 顯示幾個 |
| `rank_far_goal` | 100000 | 旁邊的第二個目標（小時） (0–100000000). 一個較遠的目標，有自己的倒數，顯示在下一階段的倒數旁邊。0 為關閉；達到後自動消失。 |
| `rank_stripes` | `rows` | 名次與目標清單交替著色: `rows` = 隔列 / `columns` = 隔欄 / `both` = 列和欄 / `off` = 不著色 (3.0.1) |
| `rank_clock` | `seconds` | 倒數: `seconds` = 精確到秒 / `minutes` = 精確到分鐘 / `days` = 以天計 |
| `rank_titles` | 開 | 顯示我的稱號 |
| `rank_decimals` | 3 | 總遊戲時數的小數位數 (0–20). 用於統計頁面和手機 App 中的大數字；小卡片保持簡短。Steam 本身只按分鐘計算，更細的部分由程式即時累加。程式的時鐘只到奈秒：再往下的 ps、fs 和 as 純屬表演。 |
| `rank_split` | 開 | 從 4 位小數起拆分為小時、分鐘、秒、毫秒等 |
| `rank_live_rate` | 10 | 拆分時每秒更新次數 (1–30) |
| `rank_days` | `total` | 在下方將總遊玩時間換算為天: `total` = 帶一位小數的天數（730.4 天） / `split` = 天、小時、分鐘和秒 / `off` = 關閉 |
| `rank_pace` | `auto` | 速度: `auto` = 自動 / `measured` = 由應用程式測量 / `two_weeks` = Steam 的最近兩週 / `plan` = 最佳情況(所有位置全天執行) |
| `rank_window_days` | 7 | 測量最近 … 天 |
| `rank_min_hours` | 12 | … 小時後信任測量 |
| `rank_history_days` | 0 | 測量歷史保留 … 天. 0 = 永久。歷史是每小時一個數字,之後每天一個。 |
| `rank_count_free` | 開 | 計入免費遊戲 |
| `rank_count_apps` | 開 | 計入軟體 |
| `rank_count_tools` | 開 | 計入工具 (4.0.6) |
| `rank_count_family` | 關 | 計入從家庭借來的遊戲 |
| `rank_paid_unsold` | 關 | 將已停售的遊戲算作付費遊戲 (2.4.9) |
| `rank_ladder` | 關 | 向 Steam Ladder 詢問我的名次. 只把你的 Steam ID 和金鑰傳送給 steamladder.com。以上所有功能不用它也能運作。 (2.1.2) |
| `ladder_key` | `""` | Steam Ladder 金鑰. 來自你在 steamladder.com 的帳號。加密儲存。 |
| `rank_ladder_area` | `country` | 對手來自:`country` = 我的國家 / `region` = 我的地區 (3.0.0) / `world` = 全世界 |
| `rank_ladder_minutes` | 10 | 每 … 分鐘重新載入 Steam Ladder 的資料. 0 = 僅用按鈕。 (3.0.0) |
| `rank_ladder_rows` | 5 | 顯示幾個對手 |
| `rank_ladder_patron` | 關 | 我是 Steam Ladder 的 Patreon 贊助者。此時 Steam Ladder 每小時會自動更新你的個人檔案。應用程式不再觸發更新，只載入資料。 (4.0.7) |
| `rank_ladder_refresh` | 開 | 查詢前讓 Steam Ladder 重新讀取我的個人檔案. 否則你的名次可能依據舊的時數。最多每 4 小時一次。 (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | 每 … 小時讓它重新讀取我的時數. 在固定時刻進行，從午夜算起。4 = 0、4、8、12、16 和 20 點。如果 Steam Ladder 拒絕，應用程式會每分鐘重試一次。 (3.0.0) |
| `rank_places` | 開 | 顯示接下來的名次，即使遠在前 100 名之外 (2.9.2) |
| `rank_place_rows` | 5 | 顯示多少個接下來的名次 (2.9.2) |
| `rank_place_step` | 0 | 名次之間的間隔. 1 = 每一個名次。0 = 自動：適合你名次的整數。 (2.9.2) |
| `rank_place_since` | `day` | 將我的名次與以下時間比較: `day` = 前一天, `week` = 一週前, `month` = 一個月前, `start` = 第一次查詢時 (2.9.2) |
| `party_on` | 開 | 總遊戲時間達到目標時慶祝 (3.0.7) |
| `party_goals` | `20000` | 要慶祝的目標. 用 ; 分隔，也可以取名字：20k; 半程 = 50000 (3.0.7) |
| `party_source` | `own` | 慶祝: `own` = 僅這些目標 / `countdown` = 倒數計時的目標 / `both` = 兩者都要 (3.0.7) |
| `party_view` | `all` | 計入的總時間: `all` = 全部 / `paid` = 僅付費遊戲 / `known` = Steam 計入 (3.0.7) |
| `party_late_days` | 7 | 最多可在 … 天內補辦慶祝. 適用於應用程式還來不及慶祝就已達成的目標。0 = 從不。 (3.0.7) |
| `party_show` | `note` | 在電腦上: `note` = 帶按鈕的小提示 / `open` = 視窗在最前面時直接顯示圖片 / `off` = 不提示，只在統計中顯示一行 (3.0.7) |
| `party_animate` | 開 | 撒一點彩紙 (3.0.7) |
| `party_wait_play` | 開 | 我自己在玩時先等等 (3.0.7) |
| `party_quiet` | 開 | 安靜時段內先等等 (3.0.7) |
| `party_quiet_from` | 22 | 安靜開始（點） (3.0.7) |
| `party_quiet_to` | 8 | 安靜結束（點） (3.0.7) |
| `party_phone` | 開 | 同時通知手機應用程式 (3.0.7) |
| `party_humor` | 開 | 數字下方加一句冷幽默 (3.0.7) |
| `party_pic_form` | `wide` | 格式: `wide` = 寬幅 (1920 × 1080) / `square` = 方形 (1080 × 1080) / `story` = 直幅 (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | 顏色: `auto` = 與視窗相同 / `dark` = 深色 / `light` = 淺色 (3.0.7) |
| `party_pic_name` | – | 圖片上的名字. 留空則圖片上沒有名字。 (3.0.7) |
| `party_pic_date` | 開 | 圖片上顯示日期 (3.0.7) |
| `party_pic_days` | 開 | 圖片上顯示不間斷的天數 (3.0.7) |
| `party_pic_games` | 開 | 圖片上顯示遊戲數量 (3.0.7) |

## 成就
| 鍵 | 預設值 | 含義 |
|---|---|---|
| `achievements_max_parallel` | 1 | 同時執行的遊戲數 |
| `achievements_max` | 0 | 每款遊戲最多，0 = 全部 |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | 成就之間的停頓 |
| `achievements_natural` | 關 | 常見的優先 |
| `ach_pace_mode` | `manual` | 順序和間隔: `manual` = 手動（自訂秒數） / `global` = 依全球解鎖率 / `friend` = 參照好友的公開個人檔案 |
| `ach_pace_basis` | `game` | 時間設定方式 `game` = 每個遊戲的小時數 / `achievement` = 每個成就的平均分鐘數 |
| `ach_pace_hours` | 10 | 一個遊戲全部成就的小時數 |
| `ach_pace_minutes` | 15 | 每個成就的分鐘數（平均） |
| `ach_pace_even_share` | 25 | 平均分配的時間比例（%） |
| `ach_pace_jitter` | 30 | 每次間隔的隨機浮動（± %） |
| `ach_pace_min_gap_seconds` | 20 | 最短間隔（秒） |
| `ach_pace_max_gap_minutes` | 180 | 最長間隔（分鐘，0 = 不限） |
| `ach_pace_first_delay_minutes` | 5 | 第一個成就之前的等待時間（分鐘） |
| `ach_pace_friend` | – | 好友（SteamID64、個人檔案連結或自訂名稱） |
| `ach_pace_friend_speed` | 1 | 速度（2 = 比好友快一倍） |
| `ach_pace_missing` | `global` | 好友沒有的成就: `global` = 之後依全球解鎖率解鎖 / `blend` = 插在中間，放到全球解鎖率合適的位置 / `skip` = 保持鎖定 |
| `ach_pace_fallback` | `global` | 個人檔案中沒有某個遊戲的資料時: `global` = 使用全球解鎖率 / `skip` = 不處理該遊戲 |
| `ach_pace_more` | – | 更多個人檔案（以逗號分隔） (2.5.4) |
| `ach_pace_pick` | `first` | 有多個個人檔案時：: `first` = 使用第一個合適的 / `most` = 使用成就最多的 (2.5.4) |
| `ach_pace_take` | `both` | 從個人檔案採用：: `both` = 順序和間隔 / `order` = 僅順序 (2.5.4) |
| `ach_pace_stretch` | `speed` | 每個遊戲的時長：: `speed` = 與個人檔案相同，依速度調整 / `total` = 拉長或縮短到下方設定的時間 (2.5.4) |
| `ach_pace_min_cover` | 20 | 個人檔案中至少要有解鎖時間的成就（%，0 = 不限） (2.5.4) |
| `ach_pace_max_bulk` | 50 | 同一時刻解鎖的超過此比例則略過該個人檔案（%，100 = 從不） (2.5.4) |
| `ach_pace_keep_days` | 30 | 保留範本（天，0 = 每次都詢問 Steam） (2.5.4) |
| `ach_pace_night` | 關 | 夜間不解鎖 (2.5.4) |
| `ach_pace_night_from` | 23 | 安靜開始（點） (2.5.4) |
| `ach_pace_night_to` | 7 | 安靜結束（點） (2.5.4) |
| `ach_pace_night_spread` | 45 | 夜間結束後隨機延後最多 … 分鐘再繼續 (2.5.4) |
| `ach_pace_games` | – | 此遊戲專用的個人檔案 (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | 最快 100 %：排序（`effort`、`rarest`、`open`、`progress`、`hours`）、未解鎖成就上限、最低解鎖率、最低進度、排除哪些遊戲、稀有成就的權重 |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | 全球解鎖率的有效期、同時讀取的遊戲數、兩次請求之間的間隔 |
| `ach_guide_*` | `steam` | 指南搜尋：網站（`steam`、`google`、`duckduckgo`、`bing`、`youtube`、`custom`）、自訂網址、附加詞語、精確片語、Steam 上的排序 |
| `ach_chart_*` | 90, `day`, `auto` | 圖表：期間天數（0 = 全部）、每條為 `day`/`week`/`month`/`year`、來源、對數刻度、累計總數 |
| `ach_count_library` | 開 | 統計收藏庫中所有成就 |
| `ach_count_steam` | 開 | 依 Steam 個人檔案統計 (1.0.9) |
| `ach_table_on` | 開 | 在成就分頁顯示「遊戲庫、免費套件、整個 Steam」表格 (2.2.1) |
| `ach_table_games` | 開 | 顯示遊戲數量欄 (2.2.1) |
| `ach_table_have` | 開 | 顯示已獲得欄 (2.2.1) |
| `ach_table_gone` | 關 | 也計算已停售的遊戲 (2.2.1) |
| `ach_table_only_games` | 關 | 「Steam 上的所有遊戲」：只算真正的遊戲，不含試玩版和軟體 (2.2.1) |
| `perfect_on` | `true` | 關注已達 100 % 的遊戲 (3.2.0) |
| `perfect_hours` | `12` | 查看間隔（小時） (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | 通知內容： `new` 新增了成就 / `gone` 成就被重設 / `back` 遊戲重新達到 100 % (3.2.0) |
| `perfect_min` | `1` | 新成就達到此數量才通知 (1–100) (3.2.0) |
| `perfect_again` | `"run"` | 成就模式何時解鎖新成就： `run` 下次執行時 / `wait` 幾天之後 / `hand` 僅在我指定時 (3.2.0) |
| `perfect_wait_days` | `7` | 等待天數 (1–90) (3.2.0) |
| `perfect_family` | `false` | 也包括從 Steam 家庭借用的遊戲 (3.2.0) |
| `perfect_keep_days` | `365` | 重新達到 100 % 的遊戲保留在清單中（天） (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | 在這台電腦上顯示訊息 (3.2.0) |
| `perfect_phone` | `true` | 在手機上顯示訊息 (3.2.0) |
| `catalog_cache` | 關 | 為 Steam 上的每個應用程式快取結果，而不只你的收藏庫 (1.1.9) |
| `cache_dir` | 空白 | 所有快取的獨立資料夾；空白 = `<資料資料夾>\cache` (1.1.9) |
| `log_dir` | 空白 | 記錄檔的專用資料夾；空白 = 資料資料夾 (1.8.3) |
| `move_compare` | `content` | 移動後的副本如何比較：`content`（內容）或 `size`（大小） (1.8.3) |
| `move_originals` | `delete` | 移動後的原始檔案：`delete`（刪除）或 `keep`（保留） (1.8.3) |
| `connect_settings` | `old` | 連接舊資料夾時以哪一方的設定為準：`old`（資料夾中的）或 `new`（這台電腦的） (2.1.5) |
| `achievements_order` | `progress` | 順序 |

## Free Packages
| 鍵 | 預設值 | 含義 |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | 開/關/開/開/關/關 | 型別 |
| `free_only_achievements` / `free_only_trading_cards` | 開 / 關 | 特性 |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | 開 | 領取前檢查 |
| `free_only_wishlist` / `free_only_promos` | 關 | 縮小範圍 |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | 開 / 開 / 開 / 關 | 🔄 重新載入對話方塊：要清除的內容（記住上次的選擇） |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | Steam 的啟用限制 |
| `free_random_checks` | 2 | 被拒絕後用來判斷的隨機套件數，0 = 直到有一個成功 |
| `free_request_delay` | 1.5 | 請求之間的秒數 |
| `free_include_playtests` / `free_playtest_request` | 關 / 關 | Playtest 作為類型；申請封閉 Playtest 的存取 |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / 關 / 開 | 最低評價（%）、最少評論數、保留沒有評論的項目、使用主程式遊戲的評價 |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / any | 想要 / 不想要的 Steam 標籤 ID；`any`（任一）或 `all`（全部） |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / any / 關 / 開 | Steam 語言編號；`any` 或 `all`、僅完整語音、保留沒有資訊的項目 |
| `free_pause_when_playing` / `free_pause_resume_minutes` | 開 / 0 | 你玩遊戲時暫停領取；關閉遊戲後額外等待的分鐘數 |
| `free_watch_hours` / `free_watch_claim` | 0 / 開 | 監視器 |
| `free_live` / `free_live_minutes` | 開 / 5 | 讀取 Steam 的變更清單；兩次查看之間的分鐘數（1–1440） |
| `free_live_first` / `free_live_tell` | all / all | 哪些排到最前 / 哪些要通知：`all`、`timed`（僅有截止日期的）、`off` |
| `free_live_claim` | 關 | 即使 Free Packages 未執行，也立即新增新發現 |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | 開 / 6 / 30 | 記住尚未發行的套件；每 … 小時重新查看；… 天後忘記 |
| `free_live_catalog` | 開 | 把有變更的遊戲寫入 Steam 目錄（需要 `catalog_cache`） |
| `free_dlc` | 開 | 為每款遊戲尋找免費 DLC (2.4.6) |
| `free_dlc_own` | 開 | 也包括已擁有的遊戲 (2.4.6) |
| `free_dlc_first` | new | 排到佇列最前面: `new` = 剛新增的遊戲的 DLC, `all` = 所有免費 DLC, `off` = 無，保持清單順序 (2.4.6) |
| `free_dlc_claim` | new | 無需「開始」即新增: `new` = 在其遊戲新增後立即, `all` = 全部, `off` = 從不，僅在 Free Packages 執行時 (2.4.6) |
| `free_dlc_always` | 開 | 即使上方未勾選 DLC (2.4.6) |
| `free_dlc_steam` | 關 | 在 Steam 中開啟只能由 Steam 本身新增的 DLC (2.4.6) |
| `free_dlc_tell` | 開 | 找到時通知我 (2.4.6) |
| `free_dlc_days` | 14 | 多少天後再次檢查遊戲 (2.4.6) |
| `free_dlc_pause_ms` | 1000 | 兩次查詢間隔（毫秒） (2.4.6) |
| `pipeline_loop` | 開 | 連續循環:冷卻後領取下一批(其餘流程步驟已在 1.0.5 中移除) |

## 工具
| 鍵 | 預設值 | 含義 |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | 集換式卡牌 |
| `cards_order` | fewest_drops | 順序: `fewest_drops` 剩餘掉落最少的優先, `most_drops` 剩餘掉落最多的優先, `least_played` 遊玩最少的優先, `most_played` 遊玩最多的優先, `name` 依名稱, `appid` 依 AppID, `random` 隨機 (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | 預熱：先一起執行低於此小時數的遊戲（0 = 關閉） / 預熱時同時執行的遊戲數 (1.6.1) |
| `cards_mode` | `sweep` | 集換式卡牌 – 方式: `sweep` = 一口氣完成（建議） / `all` = 全部同時 / `own` = 自訂數值 (3.0.4) |
| `cards_sweep_hours` | 3.0 | 集換式卡牌 – 遊戲需先達到的小時數 (3.0.4) |
| `cards_quick_minutes` | 5 | 集換式卡牌 – 每隔多久查看新卡片（分鐘） (3.0.4) |
| `cards_skip_hours` | 6.0 | 集換式卡牌 – 多少小時沒有卡片就先換其他遊戲 (3.0.4) |
| `cards_hold_others` | 開 | 集換式卡牌 – 期間暫停遊戲時數和成就 (3.0.4) |
| `cards_tell` | `card` | 集換式卡牌 – 手機通知: `card` = 每張卡片 / `game` = 每個完成的遊戲 / `end` = 僅在全部完成時 / `off` = 從不 (3.0.4) |
| `cw_on` | 關 | 卡片看守 – 自動尋找剩餘卡片 (3.3.1) |
| `cw_hours` | 12 | 卡片看守 – 查看間隔（小時） [1–168] (3.3.1) |
| `cw_do` | `start` | 卡片看守 – 有剩餘卡片時: `start` = 收集 / `tell` = 僅通知我 (3.3.1) |
| `cw_which` | `all` | 卡片看守 – 計入哪些卡片: `all` = 所有剩餘卡片 / `new` = 僅上次查看後新增的 (3.3.1) |
| `cw_only` | 關 | 卡片看守 – 只收集有新卡片的遊戲 (3.3.1) |
| `cw_min` | 1 | 卡片看守 – 達到這麼多張卡片才開始 [1–100] (3.3.1) |
| `cw_busy` | `now` | 卡片看守 – 正在掛時數或成就時: `now` = 仍然開始收集卡片 / `wait` = 等它們結束 (3.3.1) |
| `cw_refund` | 開 | 卡片看守 – 不動仍可退款的遊戲 (3.3.1) |
| `cw_desktop` | 開 | 卡片看守 – 在這台電腦上顯示訊息 (3.3.1) |
| `cw_phone` | 開 | 卡片看守 – 在手機上顯示訊息 (3.3.1) |
| `market_sell_enabled` | off | 允許出售（一律有預覽和確認） (1.6.1) |
| `market_strategy` | lowest | 價格規則: `lowest` 與最低報價相同, `undercut` 略低於最低報價, `median` 近期成交的中位數, `higher` 報價與中位數中較高者 (1.6.1) |
| `market_undercut` | 1 | 低於最低價（百分之一單位） (1.6.1) |
| `market_adjust_percent` | 0 | 提高或降低價格（%） (1.6.1) |
| `market_min_price` | 0.05 | 買家支付的最低價格 (1.6.1) |
| `market_review_above` | 2 | 高於此價格只能逐件出售（0 = 關閉） (1.6.1) |
| `market_keep_copies` | 1 | 每種物品保留的數量 (1.6.1) |
| `market_keep_foil` | on | 永不出售閃亮卡片 (1.6.1) |
| `market_kinds` | card | 「推薦選取」包括: `card` 卡片, `foil` 閃亮卡片, `booster` 擴充包, `background` 背景, `emoticon` 表情符號, `gems` 寶石, `other` 其他 (1.6.1) |
| `market_exclude` | "" | 永不出售這些遊戲的物品（AppID） (1.6.1) |
| `market_daily_items` | 50 | 每天最多件數（0 = 不限） (1.6.1) |
| `market_daily_value` | 0 | 每天最多金額（0 = 不限） (1.6.1) |
| `market_price_pause` | 4 | 價格查詢間隔（秒） (1.6.1) |
| `market_sell_pause` | 10 | 出售間隔（秒） (1.6.1) |
| `market_sell_block` | 0 | 每出售多少件後休息較長時間（0 = 從不） (3.2.5) |
| `market_sell_rest` | 5 | 該休息的時長（分鐘） (3.2.5) |
| `market_sell_waiting` | 0 | 未確認的上架達到此數量時等待（0 = 不檢查） (3.2.5) |
| `market_sell_order` | `list` | 出售順序： `list` = 依清單順序, `dear` = 最貴的優先, `cheap` = 最便宜的優先, `game` = 依遊戲 (3.2.5) |
| `market_backoff_minutes` | 5 | 「請求過多」後的等待時間（分鐘） (1.6.1) |
| `market_price_hours` | 12 | 價格有效時間（小時） (1.6.1) |
| `market_currency` | 3 | 錢包未知時使用的貨幣 (1.6.1) |
| `market_destroy_enabled` | off | 允許寶石、徽章和補充包操作（無法復原） (1.6.1) |
| `market_orders_with_prices` | off | 「取得價格」時也查詢最高求購價 (1.8.9) |
| `market_order_min_percent` | 70 | 僅當求購價達到最低售價的此比例時才賣（%，0 = 一律） (1.8.9) |
| `market_order_levels` | 1 | 使用多少檔求購價格 (1.8.9) |
| `market_reprice_raise` | on | 新價格也可以更高 (1.8.9) |
| `market_reprice_max_drop` | 50 | 降價幅度絕不超過（%） (1.8.9) |
| `market_reprice_min_change` | 1 | 忽略更小的價格變動（分） (1.8.9) |
| `market_reprice_min_days` | 0 | 僅限上架至少這麼多天的物品 (1.8.9) |
| `market_booster_keep` | 0 | 每款遊戲保留不開啟的補充包 (1.8.9) |
| `market_booster_gems_keep` | 0 | 保留的寶石 (1.8.9) |
| `market_booster_untradable` | off | 也使用會產生不可交易補充包的寶石 (1.8.9) |
| `market_booster_max` | 10 | 單次最多製作的補充包（0 = 不限） (1.8.9) |
| `market_trade_bot` | on | 顯示交換機器人處的缺少卡片（SteamCardExchange） (1.9.1) |
| `market_trade_filter` | all | 徽章清單顯示: `all` 所有徽章, `some` 僅機器人有卡片的徽章, `complete` 僅機器人有全部缺少卡片的徽章 (1.9.1) |
| `market_trade_max_missing` | 0 | 使用此篩選時：最多缺少卡片數（0 = 不限） (1.9.1) |
| `market_trade_max_credits` | 0 | 使用此篩選時：每張卡片最多點數（0 = 不限） (1.9.1) |
| `market_trade_auto` | off | 每次載入徽章時也查詢交換機器人 (1.9.1) |
| `market_trade_details` | on | 「缺少的卡片」同時讀取機器人的遊戲頁面 (1.9.1) |
| `market_trade_hours` | 6 | 機器人庫存有效時間（小時） (1.9.1) |
| `inventory_filter` | {} | 篩選 (1.9.3) |
| `inventory_protect` | [] | 保護 / 取消保護 (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | 「全部出售」包括 (1.9.3) |
| `inventory_keep_copies` | 0 | 每種物品保留的數量 (1.9.3) |
| `inventory_keep_foil` | off | 永不出售閃亮卡片 (1.9.3) |
| `inventory_min_price` | 0.03 | 買家支付的最低價格 (1.9.3) |
| `inventory_review_above` | 2.0 | 高於此價格只能逐件出售（0 = 關閉） (1.9.3) |
| `inventory_daily_items` | 0 | 每天最多件數（0 = 不限） (1.9.3) |
| `inventory_daily_value` | 0.0 | 每天最多金額（0 = 不限） (1.9.3) |
| `inventory_fresh_hours` | 6 | 出售前重新查詢早於以下時間的價格（小時） (1.9.3) |
| `inventory_autoload` | on | 開啟此頁面時載入物品庫 (1.9.3) |
| `inventory_autoprice` | off | 載入後立即查詢價格 (1.9.3) |
| `inventory_skip_games` | "" | 不載入這些遊戲的物品庫（AppID） (1.9.3) |
| `inventory_load_pause` | 3.0 | 兩個物品庫之間的間隔（秒） (1.9.3) |
| `inventory_double` | market | 按兩下 (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | 欄位 (1.9.3) |
| `inventory_old_prices` | on | 在有新價格之前繼續顯示舊價格（灰色） (2.3.8) |
| `inventory_worth` | on | 每天記錄一次物品庫的價值 (2.3.8) |
| `inventory_history_auto` | off | 與價格一起載入走勢（每件物品多問一次） (2.3.8) |
| `inventory_update_days` | 1 | 我的物品（內容和價格） (2.4.4) |
| `inventory_history_hours` | 168 | 多少小時後重新詢問走勢 (2.3.8) |
| `inventory_history_days` | 0 | 每件物品保留的走勢天數（0 = 全部） (2.3.8) |
| `inventory_log_keep` | off | 保存多久 (2.4.0) |
| `inventory_log_own_days` | 60 | 自訂天數（更早的記錄會被刪除） (2.4.0) |
| `inventory_log_counts` | on | 數量變化時記錄 (2.4.0) |
| `inventory_log_prices` | on | 價格變化時記錄 (2.4.0) |
| `inventory_log_step` | change | 價格追蹤的細緻程度 (2.4.0) |
| `inventory_log_auto_hours` | 24 | 每隔多少小時自動讀取物品庫（0 = 僅在按「載入」時） (2.4.0) |
| `inventory_log_auto_prices` | off | 同時也詢問價格（每件物品詢問一次） (2.4.0) |
| `inventory_log_items` | {} | 保存此物品 (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / 自動 | 折扣提醒 |
| `wp_scope` | `all` | 願望單和打折提醒 – 提醒範圍: `all` = 願望單中的所有遊戲 / `own` = 僅設定了心願價的遊戲 (3.3.3) |
| `wp_low` | `off` | 願望單和打折提醒 – 所有遊戲：達到最低價時也提醒: `off` = 否 / `match` = 達到時 / `new` = 僅在創新低時 (3.3.3) |
| `wp_ends` | 0 | 願望單和打折提醒 – 優惠結束前 … 小時提醒（0 = 否） [0–168] (3.3.3) |
| `wp_desktop` | 開 | 願望單和打折提醒 – 在這台電腦上顯示訊息 (3.3.3) |
| `wp_phone` | 開 | 願望單和打折提醒 – 在手機上顯示訊息 (3.3.3) |
| `savegame_dir` / `savegame_keep` | 資料資料夾 / 10 | 存檔 |
| `asv_on` | 關 | 自動備份存檔 – 遊戲結束後備份 (3.3.4) |
| `asv_keep` | 5 | 自動備份存檔 – 每個遊戲的自動備份數（0 = 全部） [0–999] (3.3.4) |
| `asv_scope` | `all` | 自動備份存檔 – 哪些遊戲: `all` = 我玩的所有遊戲 / `only` = 僅清單中的遊戲 / `except` = 除清單外的所有遊戲 (3.3.4) |
| `asv_games` | `[]` | 自動備份存檔 – 遊戲清單（AppID） (3.3.4) |
| `asv_wait` | 20 | 自動備份存檔 – 遊戲結束後等待的秒數 [5–600] (3.3.4) |
| `asv_start` | 關 | 自動備份存檔 – 遊戲啟動時也備份 (3.3.4) |
| `asv_every` | 0 | 自動備份存檔 – 遊戲過程中也每隔 … 分鐘（0 = 否） [0–240] (3.3.4) |
| `asv_min` | 0 | 自動備份存檔 – 僅在至少玩了 … 分鐘後 [0–120] (3.3.4) |
| `asv_days` | 0 | 自動備份存檔 – … 天後刪除自動備份（0 = 從不） [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | 自動備份存檔 – 略過存檔超過 … MB 的遊戲 [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | 自動備份存檔 – 所有自動備份的總空間，MB（0 = 不限） [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | 自動備份存檔 – 關於自動備份的訊息: `trouble` = 僅在出錯時 / `all` = 每次備份後 / `none` = 從不 (3.3.4) |
| `asv_desktop` | 開 | 自動備份存檔 – 在這台電腦上顯示訊息 (3.3.4) |
| `asv_phone` | 開 | 自動備份存檔 – 在手機上顯示訊息 (3.3.4) |
| `lv_on` | 關 | Steam 等級 – 定期查看我的等級 (3.3.5) |
| `lv_hours` | 12 | Steam 等級 – 查看間隔（小時） [1–168] (3.3.5) |
| `lv_goal` | `next` | Steam 等級 – 目標: `next` = 下一級 / `ten` = 下一個整十級（新展示櫃） / `own` = 自訂等級 (3.3.5) |
| `lv_own` | 100 | Steam 等級 – 我的目標等級 [1–5000] (3.3.5) |
| `lv_badge` | 5 | Steam 等級 – 徽章最多升到此級 [1–5] (3.3.5) |
| `lv_foil` | 關 | Steam 等級 – 也包括閃亮徽章（較貴） (3.3.5) |
| `lv_skip_drops` | 開 | Steam 等級 – 排除仍會免費掉落卡片的遊戲 (3.3.5) |
| `lv_step` | 0 | Steam 等級 – 每級徽章最多花費（0 = 不限） [0–1000] (3.3.5) |
| `lv_budget` | 0 | Steam 等級 – 總共最多花費（0 = 不限） [0–100000] (3.3.5) |
| `lv_sets` | 10 | Steam 等級 – 一次計算多少套 [1–200] (3.3.5) |
| `lv_tell` | `up` | Steam 等級 – 提醒我: `up` = 每次升級時 / `goal` = 僅在達到我的目標時 / `none` = 從不 (3.3.5) |
| `lv_desktop` | 開 | Steam 等級 – 在這台電腦上顯示訊息 (3.3.5) |
| `lv_phone` | 開 | Steam 等級 – 在手機上顯示訊息 (3.3.5) |
| `sc_on` | 關 | Steam 檢查 – 定期檢查 Steam (3.3.7) |
| `sc_tell` | `changed` | Steam 檢查 – 通知內容: `changed` = 僅當 Steam 有改動時 / `all` = 登入過期、金鑰錯誤或故障時也通知 / `none` = 從不 (3.3.7) |
| `sc_hours` | 24 | Steam 檢查 – 查看間隔（小時） [1–336] (3.3.7) |
| `sc_sure` | 2 | Steam 檢查 – 連續多少次後才通知 [1–5] (3.3.7) |
| `sc_well` | 開 | Steam 檢查 – 恢復正常時也通知 (3.3.7) |
| `sc_pause` | 1 | Steam 檢查 – 兩個問題之間的間隔（秒） [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Steam 檢查 – 回答超過多少秒算慢（0 = 從不） [0–60] (3.3.7) |
| `sc_probes` | `all` | Steam 檢查 – 向 Steam 詢問的內容: `price` = 商店價格 / `dlcs` = 遊戲的 DLC (3.4.9) / `details` = 遊戲詳情 / `page` = 遊戲商店頁面 / `search` = 免費遊戲搜尋 / `tags` = 標籤名稱 / `rare` = 成就稀有度 / `sets` = 成就清單及分組 / `news` = 遊戲新聞 / `players` = 有多少人在玩某款遊戲 (3.5.2) / `mods` = 工作坊模組的版本 (3.5.9) / `servers` = Steam 伺服器清單 / `market` = 市集價格 / `library` = 您的遊戲和時數 / `counts` = 每個遊戲的成就 / `trophies` = 您的成就有多稀有 (3.4.3) / `level` = 您的等級和徽章 / `profile` = 您的個人檔案 / `wishes` = 您的願望清單 / `friends` = 您的好友名單 / `owned` = 您的帳戶擁有的內容 / `licences` = 您的授權 / `history` = 您的購買紀錄 / `cloud` = Steam 雲端中的檔案 (3.5.3) / `badges` = 您的徽章頁面和卡片 / `inventory` = 您的物品庫 / `wallet` = 您錢包的貨幣和手續費 / `listings` = 您在市集上的出售 / `boosters` = 補充包製作頁面 / `family` = 您的 Steam 家庭 / `devices` = 已登入 Steam 的裝置 (3.3.7) |
| `sc_desktop` | 開 | Steam 檢查 – 在這台電腦上顯示訊息 (3.3.7) |
| `sc_phone` | 開 | Steam 檢查 – 在手機上顯示訊息 (3.3.7) |
| `ssg_on` | 關 | 自動複製螢幕擷圖 – 自動複製新的螢幕擷圖 (3.3.8) |
| `ssg_dir` | `""` | 自動複製螢幕擷圖 – 副本資料夾. 留空 = 圖片資料夾中的「Steam-Screenshots」。如果選擇由雲端同步的資料夾（例如 Proton Drive 或 OneDrive），圖片會自動同步過去。 (3.3.8) |
| `ssg_layout` | `game` | 自動複製螢幕擷圖 – 副本的分類方式: `game` = 每款遊戲一個資料夾 / `game_year` = 遊戲，其下依年份 / `year_game` = 年份，其下依遊戲 / `month` = 每月一個資料夾 / `flat` = 全部放在一個資料夾 (3.3.8) |
| `ssg_scope` | `all` | 自動複製螢幕擷圖 – 哪些遊戲: `all` = 我玩的所有遊戲 / `only` = 僅清單中的遊戲 / `except` = 除清單外的所有遊戲 (3.3.8) |
| `ssg_games` | `[]` | 自動複製螢幕擷圖 – 遊戲清單（AppID） (3.3.8) |
| `ssg_play` | 開 | 自動複製螢幕擷圖 – 我結束遊戲時檢查 (3.3.8) |
| `ssg_wait` | 10 | 自動複製螢幕擷圖 – 遊戲結束後等待的秒數 [5–600] (3.3.8) |
| `ssg_every` | 60 | 自動複製螢幕擷圖 – 另外每隔 … 分鐘檢查一次（0 = 否） [0–1440] (3.3.8) |
| `ssg_start` | 開 | 自動複製螢幕擷圖 – 程式啟動後也檢查 (3.3.8) |
| `ssg_past` | 開 | 自動複製螢幕擷圖 – 也複製較早的圖片 (3.3.8) |
| `ssg_readable` | 開 | 自動複製螢幕擷圖 – 依遊戲和日期命名檔案 (3.3.8) |
| `ssg_hidden` | 關 | 自動複製螢幕擷圖 – 也複製已隱藏遊戲的圖片 (3.3.8) |
| `ssg_accounts` | 關 | 自動複製螢幕擷圖 – 這台電腦上所有 Steam 帳戶的圖片 (3.3.8) |
| `ssg_free_mb` | 1000 | 自動複製螢幕擷圖 – 磁碟機至少保留 … MB 可用空間（0 = 不檢查） [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | 自動複製螢幕擷圖 – 關於已複製擷圖的訊息: `trouble` = 僅在出錯時 / `all` = 每次複製後 / `none` = 從不 (3.3.8) |
| `ssg_desktop` | 開 | 自動複製螢幕擷圖 – 在這台電腦上顯示訊息 (3.3.8) |
| `ssg_phone` | 開 | 自動複製螢幕擷圖 – 在手機上顯示訊息 (3.3.8) |
| `room_on` | 關 | 為快滿的硬碟騰出空間 – 監看硬碟，快滿時通知我 (3.4.0) |
| `room_mode` | `gb` | 為快滿的硬碟騰出空間 – 硬碟何時算快滿: `gb` = 低於指定的 GB / `percent` = 低於硬碟的一定比例 (3.4.0) |
| `room_gb` | 50 | 為快滿的硬碟騰出空間 – 剩餘少於 … GB 時通知 [1–100000] (3.4.0) |
| `room_percent` | 10 | 為快滿的硬碟騰出空間 – 剩餘少於百分之 … 時通知 [1–90] (3.4.0) |
| `room_goal` | 100 | 為快滿的硬碟騰出空間 – 最終應空出的 GB [1–100000]. 程式只標記達到目標所需的遊戲。對於小硬碟，最多要求 90%。 (3.4.0) |
| `room_order` | `mix` | 為快滿的硬碟騰出空間 – 優先建議: `mix` = 體積大且久未玩 / `old` = 最久未玩 / `size` = 體積最大 / `hours` = 自己遊玩時間最少 (3.4.0) |
| `room_real` | 開 | 為快滿的硬碟騰出空間 – 先扣除我的掛機時間. 只能扣除本程式記錄過的執行。關閉後，昨天掛機的遊戲會算作昨天玩過。 (3.4.0) |
| `room_rest` | 90 | 為快滿的硬碟騰出空間 – 保留最近 … 天真正玩過的遊戲（0 = 不限） [0–3650] (3.4.0) |
| `room_fresh` | 14 | 為快滿的硬碟騰出空間 – 從未玩過的遊戲在安裝或更新後保留 … 天 [0–365] (3.4.0) |
| `room_hours` | 0 | 為快滿的硬碟騰出空間 – 保留自己玩了 … 小時以上的遊戲（0 = 不限） [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | 為快滿的硬碟騰出空間 – 不建議小於 … MB 的遊戲 [0–1000000] (3.4.0) |
| `room_leftovers` | 開 | 為快滿的硬碟騰出空間 – 先計算 Steam 遺忘的檔案. 已解除安裝遊戲的著色器快取、工作坊檔案和下載。可在殘留分頁中移到資源回收筒，這樣需要刪除的遊戲就更少。 (3.4.0) |
| `room_never` | `[]` | 為快滿的硬碟騰出空間 – 從不建議這些遊戲. 以逗號分隔的 AppID。視窗中的清單和手機應用程式裡都有對應的按鈕。 (3.4.0) |
| `room_skip` | `""` | 為快滿的硬碟騰出空間 – 忽略這些硬碟. 例如 D: 或 /media/games，多個以分號分隔。 (3.4.0) |
| `room_every` | 60 | 為快滿的硬碟騰出空間 – 每隔 … 分鐘檢查一次 [5–1440] (3.4.0) |
| `room_again` | 7 | 為快滿的硬碟騰出空間 – … 天後再次提醒（0 = 僅一次） [0–365] (3.4.0) |
| `room_desktop` | 開 | 為快滿的硬碟騰出空間 – 在這台電腦上顯示訊息 (3.4.0) |
| `room_phone` | 開 | 為快滿的硬碟騰出空間 – 在手機上顯示訊息 (3.4.0) |
| `diary_on` | 開 | 遊戲日記 – 寫日記 (3.4.1) |
| `diary_min` | 3 | 遊戲日記 – 短於此時長的不計（分鐘） [0–120] (3.4.1) |
| `diary_gap` | 10 | 遊戲日記 – 休息不超過 … 分鐘仍算同一次 [0–240]. 用於重新啟動或當機。休息本身不計入遊玩時間。 (3.4.1) |
| `diary_break` | 0 | 遊戲日記 – … 分鐘後提醒休息（0 = 從不） [0–1440] (3.4.1) |
| `diary_limit` | 0 | 遊戲日記 – 一天玩滿 … 分鐘時告訴我（0 = 從不） [0–1440] (3.4.1) |
| `diary_report` | `none` | 遊戲日記 – 傳送總結: `none` = 從不 / `week` = 每週一 / `month` = 每月一號 (3.4.1) |
| `diary_max` | 24 | 遊戲日記 – 長於此時長的不計（小時） [0–168]. 有人忘了關遊戲。0 = 全部計入。 (3.4.1) |
| `diary_day` | 0 | 遊戲日記 – 一天從 … 點開始 [0–12]. 設為 5 時，玩到凌晨四點仍算前一晚。 (3.4.1) |
| `diary_never` | `[]` | 遊戲日記 – 不寫入日記. AppID，用逗號分隔：例如整天執行的 Steam 軟體。 (3.4.1) |
| `diary_keep` | 0 | 遊戲日記 – … 天後忘記記錄 [0–36500]. 0 = 永久保留。忘記的內容無法復原。 (3.4.1) |
| `diary_break_again` | 30 | 遊戲日記 – … 之後每 … 分鐘再提醒（0 = 只一次） [0–1440] (3.4.1) |
| `diary_hour` | 9 | 遊戲日記 – 總結不早於 … 點 [0–23] (3.4.1) |
| `diary_desktop` | 開 | 遊戲日記 – 在這台電腦上顯示訊息 (3.4.1) |
| `diary_phone` | 開 | 遊戲日記 – 在手機上顯示訊息 (3.4.1) |
| `trophy_own` | 關 | 獎盃櫃 – 僅限未借助本程式的遊戲. 排除成就模式曾執行過或已完成的所有遊戲，以本程式的記錄為準。 (3.4.3) |
| `trophy_on` | 關 | 獎盃櫃 – 自動尋找新的成就 (3.4.3) |
| `trophy_hours` | 24 | 獎盃櫃 – 每隔 … 小時查看 [1–336] (3.4.3) |
| `trophy_tell` | `none` | 獎盃櫃 – 獲得稀有成就時通知: `none` = 從不 / `own` = 僅限未借助本程式的遊戲 / `all` = 所有遊戲 (3.4.3) |
| `trophy_rare` | 5 | 獎盃櫃 – 通知的稀有標準：至多 … % 的玩家 [0.1–50] (3.4.3) |
| `trophy_secret` | 開 | 獎盃櫃 – 顯示隱藏成就的說明 (3.4.3) |
| `trophy_zero` | 開 | 獎盃櫃 – 計入 0.0 % 的成就. 成就剛推出或數據有誤時，Steam 也會顯示 0.0 %。 (3.4.3) |
| `trophy_per_game` | 0 | 獎盃櫃 – 清單中每款遊戲最多 … 個 [0–50]. 0 = 每款遊戲最稀有的 50 個。總數一律計入全部。 (3.4.3) |
| `trophy_most` | 0 | 獎盃櫃 – 排除成就超過 … 個的遊戲 [0–10000]. 0 = 不限制。有些遊戲會白送上千個成就。 (3.4.3) |
| `trophy_skip` | `[]` | 獎盃櫃 – 排除這些遊戲. AppID，以逗號分隔。不計入清單，也不計入總數。 (3.4.3) |
| `trophy_days` | 30 | 獎盃櫃 – … 天後重新讀取百分比 [1–365]. 期間只查詢有新成就的遊戲。遊戲庫很大時可省去大量等待。 (3.4.3) |
| `trophy_batch` | 50 | 獎盃櫃 – 每次向 Steam 查詢的遊戲數 [5–100] (3.4.3) |
| `trophy_pause` | 1 | 獎盃櫃 – 兩次查詢的間隔（秒） [0.5–30] (3.4.3) |
| `trophy_desktop` | 開 | 獎盃櫃 – 在這台電腦上顯示訊息 (3.4.3) |
| `trophy_phone` | 開 | 獎盃櫃 – 在手機上顯示訊息 (3.4.3) |
| `pile_on` | 開 | 積灰遊戲堆 – 關注這堆遊戲. 每天查看幾次，並每天記錄一次堆有多高，供圖表和訊息使用。不會為此向 Steam 查詢。 (3.4.4) |
| `pile_touch` | 15 | 積灰遊戲堆 – 真正玩過不到 … 分鐘 = 從沒碰過 [0–600] (3.4.4) |
| `pile_rest` | 60 | 積灰遊戲堆 – … 天沒玩就算擱置 [1–3650] (3.4.4) |
| `pile_time` | `main` | 積灰遊戲堆 – 採用哪種破關時數: `main` = 主線（建議） / `extra` = 主線加支線 / `full` = 全部（100 %）. 如果沒有，就用最接近的另一種。你自己填寫的時數一律優先。 (3.4.4) |
| `pile_done` | 100 | 積灰遊戲堆 – 達到破關時數的 … % 即算破關 [10–500]. Steam 不會說明你是否看過片尾名單，所以只能看時數。如果某款遊戲不對，請在清單中手動設定。 (3.4.4) |
| `pile_full` | 開 | 積灰遊戲堆 – 全部成就 = 精通. 僅限你自己解鎖的。由本程式解鎖過成就的遊戲不算，從沒玩過的遊戲也不算。 (3.4.4) |
| `pile_guess` | 0 | 積灰遊戲堆 – 沒有已知時數的遊戲：以 … 小時計（0 = 保持未知） [0–1000]. 用於剩餘時間和「已破關」。這類時數帶有 ~。 (3.4.4) |
| `pile_igdb` | 開 | 積灰遊戲堆 – 向 IGDB 查詢缺少的時數. 僅在你有自己的免費 IGDB 金鑰時，與遊戲庫破關時數用的是同一個。沒有時只用已儲存的和你自己的時數。 (3.4.4) |
| `pile_going` | 開 | 積灰遊戲堆 – 我正在玩的遊戲也算在堆裡 (3.4.4) |
| `pile_free` | 關 | 積灰遊戲堆 – 計入免費遊戲 (3.4.4) |
| `pile_family` | 關 | 積灰遊戲堆 – 計入從 Steam 家庭借來的遊戲 (3.4.4) |
| `pile_never` | `[]` | 積灰遊戲堆 – 不放進堆裡. AppID，以逗號分隔：例如跑分軟體和工具。 (3.4.4) |
| `pile_order` | `near` | 積灰遊戲堆 – 接下來破關什麼: `near` = 進度最高的優先 / `short` = 最快能破關的優先 / `old` = 等得最久的優先 / `long` = 剩餘最長的優先 (3.4.4) |
| `pile_next_max` | 0 | 積灰遊戲堆 – 只推薦剩餘不超過 … 小時的遊戲（0 = 不限） [0–10000] (3.4.4) |
| `pile_pace` | 0 | 積灰遊戲堆 – 我每週玩 … 小時（0 = 自動計算） [0–168]. 根據你的遊戲日記計算；日記還不夠久時，用 Steam 最近兩週的資料。掛機不算玩。 (3.4.4) |
| `pile_pace_days` | 30 | 積灰遊戲堆 – 根據最近 … 天計算 [7–365] (3.4.4) |
| `pile_cheer` | 關 | 積灰遊戲堆 – 我破關時通知我 (3.4.4) |
| `pile_report` | `none` | 積灰遊戲堆 – 傳送總結: `none` = 從不 / `week` = 每週一 / `month` = 每月一號 (3.4.4) |
| `pile_hour` | 9 | 積灰遊戲堆 – 總結不早於 … 點 [0–23] (3.4.4) |
| `pile_desktop` | 開 | 積灰遊戲堆 – 在這台電腦上顯示訊息 (3.4.4) |
| `pile_phone` | 開 | 積灰遊戲堆 – 在手機上顯示訊息 (3.4.4) |
| `gone_on` | 開 | 已停售 – 自動留意商店. 只有這樣才能知道遊戲消失的日期。每 200 個遊戲向 Steam 詢問一次，無需金鑰或登入。 (3.4.7) |
| `gone_tell` | `none` | 已停售 – 傳送訊息: `none` = 從不 / `gone` = 遊戲消失時 / `both` = 遊戲消失或回歸時 (3.4.7) |
| `gone_order` | `newest` | 已停售 – 清單順序: `newest` = 最近消失的在前 / `name` = 依名稱 / `hours` = 遊玩最多的在前 (3.4.7) |
| `gone_wishes` | 關 | 已停售 – 也留意我的願望清單. 從那裡消失的遊戲，你在 Steam 上就再也買不到了。清單中會用愛心標記。 (3.4.7) |
| `gone_elsewhere` | 開 | 已停售 – 檢查其他國家是否仍在販售. 向美國商店（在美國則向英國商店）查詢缺少的遊戲。那裡仍在販售的會標為"你所在國家不售"。國家以願望清單的設定為準。 (3.4.7) |
| `gone_apps` / `gone_tools` | 關 / 關 | 已停售 – 包括軟體 / 包括工具 (4.0.6) |
| `gone_demos` | 關 | 已停售 – 包括試玩版和測試版. 它們從未單獨販售。商店頁面消失後，只能從名稱判斷，例如"Playtest"或"Demo"。 (4.0.6) |
| `gone_family` | 關 | 已停售 – 計入從 Steam 家庭借來的遊戲 (3.4.7) |
| `gone_sure` | 12 | 已停售 – … 小時後再次確認才算數 [0–72]. Steam 商店偶爾會出狀況。0 = 第一次查看就算數。 (3.4.7) |
| `gone_hours` | 24 | 已停售 – 每隔 … 小時查看 [6–336] (3.4.7) |
| `gone_batch` | 200 | 已停售 – 每次向 Steam 查詢的遊戲數 [20–200] (3.4.7) |
| `gone_pause` | 2 | 已停售 – 兩次查詢的間隔（秒） [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | 已停售 – 排除這些遊戲. AppID，以逗號分隔。不計入清單，也不計入總數。 (3.4.7) |
| `gone_desktop` | 開 | 已停售 – 在這台電腦上顯示訊息 (3.4.7) |
| `gone_phone` | 開 | 已停售 – 在手機上顯示訊息 (3.4.7) |
| `addon_on` | 開 | 你的遊戲的 DLC – 自動更新價格. 每 200 個遊戲和每 200 個 DLC 向 Steam 查詢一次，無需金鑰或登入。 (3.4.9) |
| `addon_tell` | `none` | 你的遊戲的 DLC – 傳送訊息: `none` = 從不 / `sale` = 缺少的 DLC 特價時 / `new` = 有新 DLC 時 / `both` = 兩者都通知 (3.4.9) |
| `addon_cut` | 50 | 你的遊戲的 DLC – 折扣達到此百分比起 [1–100] (3.4.9) |
| `addon_max` | 0 | 你的遊戲的 DLC – 僅限此價格以內（0 = 不限） [0–1000]. 以你的商店貨幣計。僅影響通知，清單始終顯示全部。 (3.4.9) |
| `addon_order` | `cut` | 你的遊戲的 DLC – 清單順序: `cut` = 折扣最大的在前 / `price` = 最便宜的在前 / `name` = 依名稱 / `game` = 依遊戲 / `newest` = 最新發行在前 (3.4.9) |
| `addon_games_order` | `near` | 你的遊戲的 DLC – 遊戲排序: `near` = 缺得最少的在前 / `cost` = 補齊花費最少的在前 / `name` = 依名稱 / `hours` = 遊玩最多的在前 (3.4.9) |
| `addon_music` | 開 | 你的遊戲的 DLC – 計入原聲音樂 (3.4.9) |
| `addon_soon` | 關 | 你的遊戲的 DLC – 也顯示已公布的 DLC (3.4.9) |
| `addon_off` | 關 | 你的遊戲的 DLC – 也顯示無法購買的 DLC. 它們從不算作缺少，否則沒人能補齊一個遊戲。 (3.4.9) |
| `addon_family` | 關 | 你的遊戲的 DLC – 計入從 Steam 家庭借來的遊戲 (3.4.9) |
| `addon_played` | 0 | 你的遊戲的 DLC – 僅限至少玩了 … 小時的遊戲 [0–10000] (3.4.9) |
| `addon_hours` | 24 | 你的遊戲的 DLC – 每隔 … 小時查看 [6–336] (3.4.9) |
| `addon_days` | 7 | 你的遊戲的 DLC – 每隔 … 天尋找新 DLC [1–90] (3.4.9) |
| `addon_batch` | 200 | 你的遊戲的 DLC – 每次向 Steam 查詢的遊戲數 [20–200] (3.4.9) |
| `addon_pause` | 2 | 你的遊戲的 DLC – 兩次查詢的間隔（秒） [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | 你的遊戲的 DLC – 排除這些遊戲. 遊戲或單個 DLC 的 AppID，以逗號分隔。它們既不出現在清單中，也不計入總和。 (3.4.9) |
| `addon_desktop` | 開 | 你的遊戲的 DLC – 在這台電腦上顯示訊息 (3.4.9) |
| `addon_phone` | 開 | 你的遊戲的 DLC – 在手機上顯示訊息 (3.4.9) |
| `lo_on` | 開 | 啟動選項 – 自動查看. 只讀取這台電腦上的一個檔案，不向 Steam 查詢。 (3.5.0) |
| `lo_auto` | 開 | 啟動選項 – Steam 一關閉就寫入修改. 關閉時，會等到你按下「立即寫入」。絕不會為此關閉 Steam。 (3.5.0) |
| `lo_notice` | 開 | 啟動選項 – 記錄在本程式之外的修改. 關閉後，Steam 忘掉的內容就無法找回。 (3.5.0) |
| `lo_order` | `name` | 啟動選項 – 清單順序: `name` = 依名稱 / `hours` = 遊玩最多的在前 / `changed` = 最近修改的在前 (3.5.0) |
| `lo_minutes` | 60 | 啟動選項 – 每 … 分鐘查看一次 [5–1440] (3.5.0) |
| `lo_wait` | 10 | 啟動選項 – Steam 關閉後等待 … 秒 [0–120] (3.5.0) |
| `lo_hints` | 開 | 啟動選項 – 提示看起來像筆誤的內容. 引號沒閉合、字詞重複、缺少 %command%。僅供參考：遊戲能辨識什麼，只有它自己知道。 (3.5.0) |
| `lo_tools` | 關 | 啟動選項 – 也包括不在收藏庫中的內容. 退款的遊戲和工具常會留下啟動選項。Steam 在這裡只給出編號。 (3.5.0) |
| `lo_keep` | 365 | 啟動選項 – 修改記錄保留 … 天（0 = 永久） [0–3650] (3.5.0) |
| `lo_backups` | 10 | 啟動選項 – Steam 檔案的副本數 [1–50]. 每次寫入前都會做一份。超過數量時刪除最舊的。 (3.5.0) |
| `lo_desktop` | 開 | 啟動選項 – 在這台電腦上顯示訊息 (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | 啟動選項 – 儲存為範本 (3.5.0) |
| `players_on` | 開 | 玩家人數 – 自動查看. Steam 每次提問只回答一款遊戲。因此較大的收藏庫會分成小批、分散在一天內查詢，無需金鑰或登入。 (3.5.2) |
| `players_hours` | 24 | 玩家人數 – 每隔 … 小時查看 [3–336] (3.5.2) |
| `players_tell` | `none` | 玩家人數 – 傳送訊息: `none` = 從不 / `wake` = 有遊戲甦醒時 / `fall` = 有遊戲沉寂時 / `both` = 兩者都要 (3.5.2) |
| `players_order` | `most` | 玩家人數 – 清單順序: `most` = 人數最多的在前 / `least` = 人數最少的在前 / `change` = 差別最大的在前 / `name` = 依名稱 / `hours` = 遊玩最多的在前 (3.5.2) |
| `players_tiny` | 20 | 玩家人數 – 寥寥無幾：少於 … 人 [2–1000] (3.5.2) |
| `players_big` | 10000 | 玩家人數 – 人山人海：… 人起 [100–1000000] (3.5.2) |
| `players_rise` | 200 | 玩家人數 – 甦醒：比平常至少多 … % [20–5000] (3.5.2) |
| `players_fall` | 70 | 玩家人數 – 沉寂：比平常至少少 … % [20–95] (3.5.2) |
| `players_least` | 50 | 玩家人數 – … 且至少相差這麼多人 [1–100000]. 否則從一個人變成四個人就算是 300 % 的熱潮了。 (3.5.2) |
| `players_days` | 14 | 玩家人數 – 平常人數取最近 … 天的中位數 [3–60]. 程式需要先累積三天自己的記錄，才能說出一款遊戲的平常人數。 (3.5.2) |
| `players_sure` | 3 | 玩家人數 – … 小時後仍如此才算數 [0–72]. 凌晨四點每款遊戲都很安靜。0 = 第一次查看就算數。 (3.5.2) |
| `players_played` | 關 | 玩家人數 – 只看我玩過的遊戲 (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | 關 / 關 / 關 | 玩家人數 – 包括軟體 / 包括工具 / 包括試玩版 (4.0.6) |
| `players_family` | 開 | 玩家人數 – 計入從 Steam 家庭借來的遊戲 (3.5.2) |
| `players_skip` | `[]` | 玩家人數 – 排除這些遊戲. AppID，以逗號分隔。不計入清單，也不計入總數。 (3.5.2) |
| `players_batch` | 200 | 玩家人數 – 每次查看的遊戲數 [20–2000]. 自動查看每次詢問這麼多遊戲，其餘的 15 分鐘後繼續。按鈕會詢問全部遊戲。 (3.5.2) |
| `players_pause` | 1.5 | 玩家人數 – 兩次查詢的間隔（秒） [0.5–30] (3.5.2) |
| `players_keep` | 60 | 玩家人數 – 每日人數保留 … 天 [7–365] (3.5.2) |
| `players_desktop` | 開 | 玩家人數 – 在這台電腦上顯示訊息 (3.5.2) |
| `players_phone` | 開 | 玩家人數 – 在手機上顯示訊息 (3.5.2) |
| `cl_on` | 開 | Steam 雲端中的存檔 – 保持清單最新. 需要免費套件所用的網頁登入，每次只向 Steam 查詢一次。 (3.5.3) |
| `cl_days` | 3 | Steam 雲端中的存檔 – 每 … 天查看一次 [1–90] (3.5.3) |
| `cl_copy` | 關 | Steam 雲端中的存檔 – 自動複製新的和變更過的檔案. 第一次可能需要一些時間：每個遊戲查詢一次，每個檔案下載一次。 (3.5.3) |
| `cl_dir` | `""` | Steam 雲端中的存檔 – 副本資料夾. 留空 = 文件中的「Steam-Cloud」。每個遊戲都有自己的資料夾。 (3.5.3) |
| `cl_scope` | `all` | Steam 雲端中的存檔 – 哪些遊戲: `all` = 所有在雲端有檔案的遊戲 / `only` = 僅清單中的遊戲 / `except` = 除清單外的所有遊戲 / `absent` = 僅限未安裝在這台電腦上的遊戲 (3.5.3) |
| `cl_games` | `[]` | Steam 雲端中的存檔 – 遊戲清單（AppID）. 以逗號分隔的數字，例如 620, 440。AppID 在商店頁面的網址中。 (3.5.3) |
| `cl_hidden` | 關 | Steam 雲端中的存檔 – 也複製隱藏遊戲的檔案. 這樣它們的名稱會顯示在資料夾上，任何人都看得到。 (3.5.3) |
| `cl_keep` | 3 | Steam 雲端中的存檔 – 每個檔案保留的舊版本數 [0–50]. 它們在該遊戲的「_old」資料夾中。0 = 新版本取代舊版本。 (3.5.3) |
| `cl_recheck` | 14 | Steam 雲端中的存檔 – … 天後重新查看每個遊戲 [1–365]. Steam 的清單只顯示數量和取整後的大小。這樣也能發現大小沒變但內容已變更的檔案。 (3.5.3) |
| `cl_file_mb` | 500 | Steam 雲端中的存檔 – 忽略大於 … MB 的檔案 [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Steam 雲端中的存檔 – 磁碟機至少保留 … MB 可用空間（0 = 不檢查） [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Steam 雲端中的存檔 – 兩次查詢的間隔（秒） [0.5–30] (3.5.3) |
| `cl_order` | `size` | Steam 雲端中的存檔 – 清單順序: `size` = 最大的在前 / `name` = 依名稱 / `files` = 檔案最多的在前 / `copied` = 最近複製的在前 (3.5.3) |
| `cl_tell` | `trouble` | Steam 雲端中的存檔 – 關於已複製檔案的訊息: `trouble` = 僅在出錯時 / `all` = 每次複製後 / `none` = 從不 (3.5.3) |
| `cl_desktop` | 開 | Steam 雲端中的存檔 – 在這台電腦上顯示訊息 (3.5.3) |
| `cl_phone` | 開 | Steam 雲端中的存檔 – 在手機上顯示訊息 (3.5.3) |
| `jot_tell` | `none` | 遊戲筆記 – 提醒我: `none` = 從不 / `start` = 遊戲開始時 / `stop` = 遊戲結束時 / `both` = 兩者都要. 遊戲開始時會顯示它的筆記，結束時會問你玩到哪裡。由本程式掛機的遊戲不算。 (3.5.5) |
| `jot_scale` | `stars` | 遊戲筆記 – 評分方式: `stars` = 五星（可半星） / `ten` = 1 到 10 / `hundred` = 1 到 100 (3.5.5) |
| `jot_order` | `changed` | 遊戲筆記 – 清單順序: `changed` = 最近修改的在前 / `name` = 依名稱 / `rating` = 評分最高的在前 / `hours` = 遊玩最多的在前 (3.5.5) |
| `jot_pinned` | 關 | 遊戲筆記 – 只提醒釘選的遊戲 (3.5.5) |
| `jot_known` | 關 | 遊戲筆記 – 結束時只在遊戲已有筆記時詢問 (3.5.5) |
| `jot_after` | 10 | 遊戲筆記 – 玩滿多少分鐘後才詢問 [0–600] (3.5.5) |
| `jot_again` | 60 | 遊戲筆記 – 同一則筆記至少隔多少分鐘再顯示 [0–1440] (3.5.5) |
| `jot_show` | 300 | 遊戲筆記 – 通知中顯示的筆記字數 [20–1000] (3.5.5) |
| `jot_never` | `[]` | 遊戲筆記 – 從不提醒這些遊戲（AppID，用逗號分隔） (3.5.5) |
| `jot_desktop` | 開 | 遊戲筆記 – 在這台電腦上顯示訊息 (3.5.5) |
| `jot_phone` | 關 | 遊戲筆記 – 在手機上顯示訊息. 通知只寫遊戲名稱和有筆記這件事，不包含你寫的內容。 (3.5.5) |
| `shops_on` | 關 | 其他商店的遊戲 – 自動讀取清單. 只有需要通知時才用得上。關閉時，打開頁面才會讀取檔案。 (3.5.6) |
| `shops_hours` | 24 | 其他商店的遊戲 – 每隔 … 小時查看 [1–336] (3.5.6) |
| `shops_tell` | `none` | 其他商店的遊戲 – 傳送訊息: `none` = 從不 / `double` = 當我重複擁有一款遊戲時 / `wish` = 當我在別處已擁有願望清單中的遊戲時 / `both` = 兩者都要 (3.5.6) |
| `shops_order` | `name` | 其他商店的遊戲 – 清單順序: `name` = 依名稱 / `shop` = 依商店 / `hours` = 遊玩最多的在前 (3.5.6) |
| `shops_epic` | 開 | 其他商店的遊戲 – Epic Games Launcher. 知道你已安裝的遊戲，通常也知道 Epic 收藏庫中的其餘遊戲。 (3.5.6) |
| `shops_galaxy` | 開 | 其他商店的遊戲 – GOG Galaxy (3.5.6) |
| `shops_linked` | 開 | 其他商店的遊戲 – 也包括與 GOG Galaxy 連結的. 如果你在 Galaxy 中連結了 Epic、Xbox、Ubisoft 等，它們的遊戲也會列出。Steam 除外。 (3.5.6) |
| `shops_heroic` | 開 | 其他商店的遊戲 – Heroic Games Launcher. 支援 Epic、GOG 和 Amazon，在 Linux 和 Mac 上也可用。 (3.5.6) |
| `shops_amazon` | 開 | 其他商店的遊戲 – Amazon Games (3.5.6) |
| `shops_loose` | 開 | 其他商店的遊戲 – 比較時忽略版本名稱. 名稱後的「Ultimate Edition」或「GOTY」不計入。這類相符項目會標註「可能」。重製版仍算作獨立的遊戲。 (3.5.6) |
| `shops_family` | 關 | 其他商店的遊戲 – 計入從 Steam 家庭借來的遊戲 (3.5.6) |
| `shops_wishes` | 開 | 其他商店的遊戲 – 與我的 Steam 願望清單比較. 使用本程式上次讀取的願望清單，不會為此詢問 Steam。 (3.5.6) |
| `shops_apart` | `[]` | 其他商店的遊戲 – 從不比較這些遊戲. 用逗號分隔的名稱，適用於只是碰巧同名的遊戲。在清單中按右鍵效果相同。 (3.5.6) |
| `shops_desktop` | 開 | 其他商店的遊戲 – 在這台電腦上顯示訊息 (3.5.6) |
| `shops_phone` | 開 | 其他商店的遊戲 – 在手機上顯示訊息 (3.5.6) |
| `comp_on` | 開 | 隨遊戲啟動的程式 – 自動啟動和關閉程式. 關閉：不再啟動任何程式。已開啟的仍會在遊戲後關閉。 (3.5.8) |
| `comp_linger` | 15 | 隨遊戲啟動的程式 – 遊戲結束後等待（秒） [0–600]. 若遊戲在此時間內當機或重啟，程式保持開啟。 (3.5.8) |
| `comp_grace` | 10 | 隨遊戲啟動的程式 – 關閉等待時間（秒） [1–120]. 逾時即視為未關閉。只有為該程式選擇了強制時才會強制。 (3.5.8) |
| `comp_keep` | 100 | 隨遊戲啟動的程式 – 歷史紀錄筆數（0 = 不保留） [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | 隨遊戲啟動的程式 – 傳送訊息: `none` = 從不 / `trouble` = 僅在出錯時 / `all` = 每次啟動和關閉 (3.5.8) |
| `comp_never` | `[]` | 隨遊戲啟動的程式 – 從不啟動程式的遊戲（AppID，以逗號分隔） (3.5.8) |
| `comp_desktop` | 開 | 隨遊戲啟動的程式 – 在這台電腦上顯示訊息 (3.5.8) |
| `comp_phone` | 關 | 隨遊戲啟動的程式 – 在手機上顯示訊息 (3.5.8) |
| `mods_on` | 開 | 工作坊模組 – 關注我的模組. 每 100 個模組向 Steam 查詢一次，不需要金鑰也不需要登入。 (3.5.9) |
| `mods_hours` | 12 | 工作坊模組 – 每 … 小時查看一次 [1–336] (3.5.9) |
| `mods_fresh` | 14 | 工作坊模組 – 更新後 … 天內算作最近更新 [1–365] (3.5.9) |
| `mods_sure` | 6 | 工作坊模組 – 模組消失 … 小時後才通知 [0–72]. 屆時第二次查看必須得出同樣的結果。有些作者只是在修改時暫時隱藏模組。 (3.5.9) |
| `mods_skip` | `[]` | 工作坊模組 – 忽略這些遊戲的模組. 以逗號分隔的數字，例如 620, 440。AppID 在商店頁面的網址中。 (3.5.9) |
| `mods_copy` | 關 | 工作坊模組 – 自動複製新的和有變化的模組. 需要再占用與模組本身一樣多的空間。具體多少見清單。 (3.5.9) |
| `mods_dir` | `` | 工作坊模組 – 副本資料夾. 留空 = 文件中的「Steam-Workshop」。其中每個遊戲一個資料夾，裡面每個模組一個資料夾。 (3.5.9) |
| `mods_scope` | `all` | 工作坊模組 – 複製哪些遊戲的模組: `all` = 所有有模組的遊戲 / `only` = 僅清單中的遊戲 / `except` = 除清單外的所有遊戲 (3.5.9) |
| `mods_games` | `[]` | 工作坊模組 – 遊戲清單（AppID）. 以逗號分隔的數字，例如 620, 440。AppID 在商店頁面的網址中。 (3.5.9) |
| `mods_gone_only` | 關 | 工作坊模組 – 只複製已消失的模組. 能省下很多空間，但 Steam 可能更快，在程式發現之前就把檔案刪掉。 (3.5.9) |
| `mods_hidden` | 關 | 工作坊模組 – 也複製已隱藏遊戲的模組. 這樣它們的名稱會顯示在資料夾上，任何人都看得到。 (3.5.9) |
| `mods_keep` | 1 | 工作坊模組 – 每個模組保留的舊版本數 [0–20]. 它們在該遊戲的「_old」資料夾裡：更新弄壞存檔時的退路。0 = 新版本取代舊版本。 (3.5.9) |
| `mods_item_mb` | 5000 | 工作坊模組 – 忽略超過 … MB 的模組 [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | 工作坊模組 – 磁碟機至少保留 … MB 可用空間（0 = 不檢查） [0–1000000] (3.5.9) |
| `mods_order` | `state` | 工作坊模組 – 清單順序: `state` = 需要留意的在前 / `changed` = 最近變更的在前 / `name` = 依名稱 / `game` = 依遊戲 / `size` = 最大的在前 (3.5.9) |
| `mods_tell` | `none` | 工作坊模組 – 關於模組的通知: `none` = 從不 / `gone` = 僅在有模組消失時 / `update` = 僅在有更新時 / `both` = 兩者都通知 (3.5.9) |
| `mods_desktop` | 開 | 工作坊模組 – 在這台電腦上顯示訊息 (3.5.9) |
| `mods_phone` | 開 | 工作坊模組 – 在手機上顯示訊息 (3.5.9) |
| `dl_on` | 開 | Steam 下載 – 關注 Steam 的下載. 讀取 Steam 本來就寫在這台電腦上的內容，並保存一份已完成的清單。不會為此連線詢問 Steam。 (3.4.6) |
| `dl_yield` | 關 | Steam 下載 – 掛機為下載讓路. 僅當 Steam 因掛機而擱置下載時。遊戲時數、成就和交換卡片會暫停，直到全部下載完，然後自動繼續。如果你在 Steam 中允許遊戲時下載，就不需要它。 (3.4.6) |
| `dl_power` | `wait` | Steam 下載 – 下載與電腦睡眠: `off` = 互不相關 / `wait` = 電腦保持喚醒，直到全部下載完（建議） / `alone` = ……僅有下載時，之後也可以關機. 結束後怎麼做由你在「電腦睡眠」中決定；那裡沒有選擇時，電腦只是保持喚醒。你暫停的或 Steam 計劃稍後進行的下載不算在內。 (3.4.6) |
| `dl_tell` | `none` | Steam 下載 – 完成時通知我: `none` = 從不 / `each` = 每個遊戲 / `all` = 全部完成時通知一次 (3.4.6) |
| `dl_held` | 關 | Steam 下載 – Steam 擱置下載時通知我 (3.4.6) |
| `dl_unit` | `bytes` | Steam 下載 – 速度單位: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Steam 下載 – 被擱置 … 分鐘後處理 [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Steam 下載 – 最多讓路 … 分鐘 [5–1440]. 之後掛機繼續，只有出現其他下載時才會再次讓路。如果讓路後仍沒有下載，15 分鐘後繼續。 (3.4.6) |
| `dl_yield_from` | 0 | Steam 下載 – 僅從 … 點起讓路 [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Steam 下載 – ……到 … 點 [0–23]. 兩個相同的鐘點表示全天。 (3.4.6) |
| `dl_every` | 15 | Steam 下載 – 有未完成項時：每 … 秒查看一次 [5–600] (3.4.6) |
| `dl_calm` | 60 | Steam 下載 – 其他時候：每 … 秒查看一次 [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Steam 下載 – 僅在達到 … MB 時通知 [0–1000000] (3.4.6) |
| `dl_tools` | 關 | Steam 下載 – 計入 Steam 內建工具（Proton、可轉散發套件） (3.4.6) |
| `dl_never` | `[]` | Steam 下載 – 忽略這些遊戲. AppID，用逗號分隔。既不顯示也不通知，掛機也不為它們讓路。 (3.4.6) |
| `dl_keep` | 365 | Steam 下載 – 清單保留 … 天（0 = 永久） [0–3650] (3.4.6) |
| `dl_desktop` | 開 | Steam 下載 – 在這台電腦上顯示訊息 (3.4.6) |
| `dl_phone` | 開 | Steam 下載 – 在手機上顯示訊息 (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | 存檔 (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | 同時尋找它們的存檔（建議） (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | 你自己加入 Steam 的遊戲 (2.5.5) |
| `savegame_nonsteam_hidden` | true | 包括在 Steam 中隱藏的 (2.5.5) |
| `savegame_nonsteam_unknown` | true | 即使存檔位置未知也列出 (2.5.5) |
| `savegame_nonsteam_match` | folder | 在資料庫中尋找方式 (2.5.5) |
| `savegame_nonsteam_steam_places` | false | 同時檢查僅適用於 Steam 版的位置 (2.5.5) |
| `savegame_nonsteam_folders` | [] | 其他遊戲的資料夾（以 ; 分隔） (2.5.5) |
| `savegame_own_games` | [] | 自訂遊戲 (2.5.5) |
| `savegame_registry_machine` | true | 包括適用於所有使用者的機碼（還原需要系統管理員權限） (2.5.5) |
| `savegame_registry_mode` | merge | 還原時 (2.5.5) |
| `savegame_registry_max_kb` | 10240 | 安全限制 – 每個遊戲最多 KB (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | 存檔編輯器 (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 存檔 (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | 明文存檔、作弊選單和模組 (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | 整理收藏夾 |
| `collections_auto_rules` | [] | 收藏夾的自訂自動規則（1.5.3） |
| `collections_min_size` | 2 | 內建規則的最小收藏夾（1.5.3） |
| `store_search_facts_limit` | 200 | 在商店搜尋中點擊一次「載入破關時間和 ProtonDB」查詢的遊戲數 (1.9.0) |
| `proton_cache_days` | 30 | 再次向 ProtonDB 查詢同一遊戲前的天數 (1.9.0) |
| `proton_pause_ms` | 300 | 兩次查詢 ProtonDB 之間的停頓（毫秒） (1.9.0) |
| `bundles_auto` | 開 | 清單過舊時自動更新 (2.1.1) |
| `bundles_cache_hours` | 24 | 多少小時後算過舊 (2.1.1) |
| `bundles_full_days` | 14 | 多少天後重新走遍全部編號 (2.1.1) |
| `bundles_pause_ms` | 500 | 兩次詢問的間隔（毫秒） (2.1.1) |
| `bundles_limit` | 5000 | 最多顯示行數（0 = 全部，推薦 5000） (2.1.1) |
| `bundles_double` | store | 雙擊 (2.1.1) |
| `cart_max_items` | 50 | 每次點擊最多 (2.1.1) |
| `cart_batch` | 10 | 一起傳送 (2.1.1) |
| `cart_pause_ms` | 1000 | 兩批之間的間隔（毫秒） (2.1.1) |
| `cart_confirm` | 開 | 先顯示今天價格的清單 (2.1.1) |
| `cart_warn_total` | 50 | 超過此金額再次詢問（€，0 = 從不） (2.1.1) |
| `cart_unmark` | 開 | 之後清除標記 (2.1.1) |
| `cart_open` | browser | 之後 (2.1.1) |
| `pkgs_on` | off | 快取整個套件目錄 (2.1.9) |
| `pkgs_scope` | hidden | 範圍 (2.1.9) |
| `pkgs_stream` | 開 | 依 Steam 的變更清單更新有變動的套件 (2.1.9) |
| `pkgs_minutes` | 5 | 查看變更清單的間隔（分鐘） (2.1.9) |
| `pkgs_full_days` | 30 | 全部重新查一遍的間隔（天） (2.1.9) |
| `pkgs_recent` | 100000 | 短輪次中最新的套件編號數量 (2.1.9) |
| `pkgs_pause_ms` | 500 | 兩次詢問的間隔（毫秒） (2.1.9) |
| `pkgs_single` | off | 在套件搜尋中也顯示只含一款遊戲的套件 (2.1.9) |
| `mkt_on` | off | 在快取中保存整個 Steam 市集 (2.3.8) |
| `mkt_scope` | all | 載入什麼 (2.3.8) |
| `mkt_auto` | on | 自動更新 (2.3.8) |
| `mkt_days` | 7 | 更新間隔（天） (2.3.8) |
| `mkt_pause` | 5 | 兩次詢問之間的間隔（秒） (2.3.8) |
| `mkt_rest_minutes` | 5 | 「請求過多」後的休息（分鐘，每次加倍） (2.3.8) |
| `mkt_only` | "" | 僅這些遊戲（AppID） (2.3.8) |
| `mkt_skip` | "" | 略過這些遊戲（AppID） (2.3.8) |
| `mkt_points` | 60 | 每件物品保留的先前價格數 (2.3.8) |
| `mkt_results` | 1000 | 搜尋最多顯示的結果數 (2.3.8) |
| `mkt_convert` | on | 把價格換算成我的貨幣 (2.3.8) |
| `mh_on` | off | 載入所有物品的價格歷史 (2.4.4) |
| `mh_scope` | all | 載入什麼 (2.4.4) |
| `mh_own_first` | on | 我自己的物品優先於其他一切 (2.4.4) |
| `mh_order` | offers | 優先順序 (2.4.4) |
| `mh_days` | 0 | 再次向 Steam 查詢歷史 (2.4.4) |
| `mh_keep_days` | 0 | 保留多少歷史 (2.4.4) |
| `mh_min_offers` | 0 | 僅限至少有這麼多報價的物品 (2.4.4) |
| `mh_min_price` | 0.0 | 僅限不低於此價格的物品（美元） (2.4.4) |
| `mh_only` | "" | 僅這些遊戲（AppID） (2.4.4) |
| `mh_skip` | "" | 略過這些遊戲（AppID） (2.4.4) |
| `mh_pause` | 8 | 兩次詢問之間的間隔（秒） (2.4.4) |
| `mh_adapt` | on | 出現「請求過多」後自動放慢 (2.4.4) |
| `mh_rest_minutes` | 5 | 「請求過多」後的休息（分鐘，每次加倍） (2.4.4) |
| `mh_cap_gb` | 10 | 此檔案的最大大小（GB） (2.4.4) |
| `mh_min_free_gb` | 5 | 磁碟一律保留的可用空間（GB） (2.4.4) |
| `swap_need` | missing | 交換卡片 – 你得到 (2.6.5) |
| `swap_fair` | missing | 交換卡片 – 對方得到 (2.6.5) |
| `swap_keep` | 1 | 交換卡片 – 每種卡片你保留的張數 (2.6.5) |
| `swap_max` | 20 | 交換卡片 – 每個提案最多交換數（0 = 全部） (2.6.5) |
| `swap_foil` | on | 交換卡片 – 也交換閃亮卡片（僅閃亮換閃亮） (2.6.5) |
| `swap_skip_full` | on | 交換卡片 – 略過已達最高等級的徽章 (2.6.5) |
| `swap_keep_theirs` | 1 | 交換卡片 – 每種卡片對方保留的張數 (2.6.5) |
| `swap_max_loss` | 0.0 | 交換卡片 – 你的卡片最多可以貴多少（0 = 不限） (2.6.5) |
| `swap_skip_games` | – | 交換卡片 – 略過這些遊戲（AppID） (2.6.5) |
| `swap_remember_days` | 3 | 交換卡片 – 已開啟提案中的卡片保留天數（0 = 否） (2.6.5) |
| `swap_most` | 50 | 交換卡片 – 每次尋找最多人數（0 = 全部） (2.6.5) |
| `swap_pause` | 8 | 交換卡片 – 兩次詢問之間的間隔（秒） (2.6.5) |
| `swap_login` | off | 交換卡片 – 使用你的登入讀取（也顯示僅好友可見的物品庫） (2.6.5) |
| `swap_fill` | on | 交換卡片 – 在交易頁面連結中寫明卡片 (2.6.5) |
| `swap_only` | off | 交換卡片 – 僅顯示有相符交換的人 (2.6.5) |
| `swap_hours` | 12 | 交換卡片 – 好友卡片在多少小時內視為最新 (2.6.5) |
| `swap_people` | [] | 交換卡片 – 新增使用者 (2.6.5) |
| `swap_hidden` | [] | 交換卡片 – 永不詢問此人 (2.6.5) |
| `buy_goal` | `set` | 購買缺少的卡片 – 目標: `set` = 每套各完成一次 / `level` = 直到所選徽章等級 (4.0.1) |
| `buy_level` | 5 | 購買缺少的卡片 – 收集卡片到此徽章等級 [1–5] (3.2.7) |
| `buy_foil` | 關 | 購買缺少的卡片 – 也包括閃亮徽章（較貴） (3.2.7) |
| `buy_min_have` | 1 | 購買缺少的卡片 – 僅限至少有這麼多種卡片的套組（0 = 也包括從未開始的） [0–20] (3.2.7) |
| `buy_min_share` | 0 | 購買缺少的卡片 – 僅限完成度至少達到此百分比的套組 [0–100] (3.2.7) |
| `buy_min_hours` | 0 | 購買缺少的卡片 – 僅限至少玩過這麼多小時的遊戲 [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | 購買缺少的卡片 – 一次處理的套組數（0 = 全部） [0–500] (3.2.7) |
| `buy_order` | `fewest` | 購買缺少的卡片 – 優先選擇的套組: `fewest` = 缺少的卡片最少 / `cheap` = 最便宜 / `played` = 遊玩最多的優先 / `name` = 依名稱 (3.2.7) |
| `buy_max_card` | 0 | 購買缺少的卡片 – 排除含有單價高於此值的卡片的套組（0 = 不限） [0–1000] (3.2.7) |
| `buy_max_set` | 0 | 購買缺少的卡片 – 排除總價高於此值的套組（0 = 不限） [0–10000] (3.2.7) |
| `buy_budget` | 0 | 購買缺少的卡片 – 一次花費不超過（0 = 不限） [0–100000] (3.2.7) |
| `buy_skip_drops` | 關 | 購買缺少的卡片 – 排除仍會免費掉落卡片的遊戲 (3.2.7) |
| `buy_skip_games` | – | 購買缺少的卡片 – 略過這些遊戲（AppID） (3.2.7) |
| `buy_again_days` | 1 | 購買缺少的卡片 – 在 Steam 開啟過的套組在這麼多天內不再推薦 [0–60] (3.2.7) |
| `buy_per_page` | 15 | 購買缺少的卡片 – 每個 Steam 頁面上的卡片種類數 [1–100] (3.2.7) |
| `buy_open` | 開 | 購買缺少的卡片 – 開啟頁面時讀取已過期的內容 (3.2.7) |
| `buy_pause` | 3 | 購買缺少的卡片 – 兩次詢問之間的間隔（秒） [1–60] (3.2.7) |
| `buy_hours` | 6 | 購買缺少的卡片 – 卡片和價格在這麼多小時內視為最新 [1–720] (3.2.7) |
| `buy_all` | 開 | 購買缺少的卡片 – 在背景逐步讀取所有符合的套組的價格 (3.9.8) |
| `buy_all_pause` | 8 | 購買缺少的卡片 – 背景兩次詢問之間的間隔（秒） [3–120] (3.9.8) |
| `buy_all_days` | 7 | 購買缺少的卡片 – 多少天後在背景重新讀取價格 [1–90] (3.9.8) |
| `fc_by` | `total` | 與好友比較 – 名次依據：: `total` = 全部時數 / `recent` = 最近兩週 (3.1.2) |
| `fc_view` | `friends` | 與好友比較 – 首先顯示：: `friends` = 好友 / `together` = 單一好友 / `games` = 逐款遊戲 (3.1.2) |
| `fc_open` | 開 | 與好友比較 – 開啟頁面時讀取已過期的內容 (3.1.2) |
| `fc_free` | 開 | 與好友比較 – 計入玩過的免費遊戲 (3.1.2) |
| `fc_private` | 開 | 與好友比較 – 同時列出看不到時數的好友 (3.1.2) |
| `fc_played` | 關 | 與好友比較 – 僅雙方都玩過的遊戲 (3.1.2) |
| `fc_min_hours` | 0 | 與好友比較 – 遊戲：僅顯示達到此時數的（0 = 全部）： [0–10000] (3.1.2) |
| `fc_skip_games` | – | 與好友比較 – 略過這些遊戲（AppID）： (3.1.2) |
| `fc_most` | 0 | 與好友比較 – 一次最多讀取的好友數（0 = 全部）： [0–2000] (3.1.2) |
| `fc_pause` | 1 | 與好友比較 – 兩次詢問之間的間隔（秒）： [0–60] (3.1.2) |
| `fc_hours` | 24 | 與好友比較 – 好友時數在多少小時內視為最新： [1–720] (3.1.2) |
| `fc_hidden` | [] | 與好友比較 – 永不詢問此人 (3.1.2) |
| `ng_kind` | `any` | 遊戲之夜 – 玩法: `any` = 所有多人遊戲 / `online` = 線上 / `coop` = 合作 / `versus` = 對戰 / `couch` = 同一張沙發 / `lan` = 區域網路 (3.6.7) |
| `ng_show` | `any` | 遊戲之夜 – 誰有: `any` = 所有可行的 / `all` = 所有人都有 / `share` = 一份就夠 / `buy` = 有人沒有 (3.6.7) |
| `ng_sort` | `played` | 遊戲之夜 – 排序: `played` = 共同時數最多 / `fresh` = 玩得最少的在前 / `liked` = 評價最好的在前 / `name` = 依名稱 / `price` = 最便宜的在前 (3.6.7) |
| `ng_played` | `any` | 遊戲之夜 – 玩過沒有: `any` = 新的和玩過的 / `new` = 對所有人都是新的 / `known` = 所有人都玩過 (3.6.7) |
| `ng_missing` | 1 | 遊戲之夜 – 最多這麼多人缺少時建議購買（0 = 從不） [0–10] (3.6.7) |
| `ng_price` | 0 | 遊戲之夜 – 每人不超過此價格時建議購買（0 = 不限） [0–500] (3.6.7) |
| `ng_reviews` | 0 | 遊戲之夜 – 評價：好評至少占這個百分比（0 = 不限） [0–100] (3.6.7) |
| `ng_share` | 開 | 遊戲之夜 – 計入支援 Remote Play Together、一份就夠的遊戲 (3.6.7) |
| `ng_free` | 開 | 遊戲之夜 – 顯示有人還需要新增的免費遊戲 (3.6.7) |
| `ng_most` | 2000 | 遊戲之夜 – 最多向商店詢問這麼多款遊戲 [100–20000] (3.6.7) |
| `ng_open` | 開 | 遊戲之夜 – 群組一變就讀取缺少的內容 (3.6.7) |
| `ng_names` | 開 | 遊戲之夜 – 在複製的文字中寫明誰缺少遊戲 (3.6.7) |
| `ng_skip` | – | 遊戲之夜 – 略過這些遊戲（AppID） (3.6.7) |
| `ng_hours` | 24 | 遊戲之夜 – 商店資訊的有效時數 [1–168] (3.6.7) |
| `fa_by` | `unlocked` | 比較成就 – 名次依據：: `unlocked` = 已解鎖的成就 / `perfect` = 達到 100 % 的遊戲 / `average` = 平均完成度 (3.2.6) |
| `fa_view` | `friends` | 比較成就 – 首先顯示：: `friends` = 好友 / `together` = 單一好友 / `games` = 逐款遊戲 (3.2.6) |
| `fa_show` | `all` | 比較成就 – 單一好友顯示：: `all` = 所有遊戲 / `theirs` = 好友較多 / `mine` = 你較多 (3.2.6) |
| `fa_open` | 開 | 比較成就 – 開啟頁面時讀取已過期的內容 (3.2.6) |
| `fa_secret` | 關 | 比較成就 – 顯示隱藏成就的說明 (3.2.6) |
| `fa_started` | 關 | 比較成就 – 只顯示雙方都已開始的遊戲 (3.2.6) |
| `fa_min_total` | 0 | 比較成就 – 遊戲：至少有這麼多成就（0 = 全部）： [0–5000] (3.2.6) |
| `fa_unplayed` | 關 | 比較成就 – 也查詢沒有遊戲時數的遊戲（會向 Steam 送出更多請求） (3.2.6) |
| `fa_most` | 0 | 比較成就 – 一次最多讀取的好友數（0 = 全部）： [0–2000] (3.2.6) |
| `fa_pause` | 1 | 比較成就 – 兩次詢問之間的間隔（秒）： [0–60] (3.2.6) |
| `fa_single` | 50 | 比較成就 – 如果 Steam 只能逐款遊戲回答：每位好友最多查詢的遊戲數（0 = 不查詢）： [0–500] (3.2.6) |
| `fa_hours` | 72 | 比較成就 – 好友成就在多少小時內視為最新： [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | 自毀模式 – 安全倒數（秒，至少 120） (2.6.6) |
| `boom_what` | `idle` | 自毀模式 – 自毀方式. 「真正啟動」是指 Steam 像您點擊「開始遊戲」那樣啟動遊戲。軟體、工具、需要更新的遊戲以及被保護規則排除的內容不會啟動。透過其他啟動器執行的遊戲可能需要您自行關閉。 `idle` = 整個收藏庫掛機 / `real` = 真正啟動所有已安裝的遊戲 / `both` = 兩者：已安裝的真正啟動，其餘掛機 (3.0.2) |
| `boom_phone` | off | 自毀模式 – 允許手機啟動此模式. 關閉（建議）：任何手機都不能啟動，管理員手機也不行。停止始終可用。此開關只能在這台電腦上變更。 (3.0.2) |
| `boom_real_pause` | 5.0 | 自毀模式 – 真正的遊戲：啟動間隔（秒） (3.0.2) |
| `boom_real_max` | 0 | 自毀模式 – 真正的遊戲：最多（0 = 全部） (3.0.2) |
| `boom_real_grace` | 10 | 自毀模式 – 真正的遊戲：自行關閉的時間（秒） (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | 自毀模式 – 啟動哪些 (2.6.6) |
| `boom_excluded` | off | 自毀模式 – 也啟動已排除的遊戲 (2.6.6) |
| `boom_wave` | 10 | 自毀模式 – 每波遊戲數 (2.6.6) |
| `boom_wave_pause` | 1.0 | 自毀模式 – 兩波之間的間隔（秒） (2.6.6) |
| `boom_minutes` | 0 | 自毀模式 – 多久後結束（分鐘，0 = 直到手動停止） (2.6.6) |
| `boom_min_free_mb` | 0 | 自毀模式 – 緊急煞車：可用記憶體低於此值時結束（MB，0 = 關） (2.6.6) |
| `boom_low_priority` | on | 自毀模式 – 處理器優先留給 Windows 和記錄 (2.6.6) |
| `boom_resume` | on | 自毀模式 – 結束後繼續之前執行的內容 (2.6.6) |
| `boom_backup` | on | 自毀模式 – 啟動前備份設定和資料庫 (2.6.6) |
| `boom_beat_seconds` | 1.0 | 自毀模式 – 記錄：記下狀態的間隔（秒） (2.6.6) |
| `boom_keep_logs` | 10 | 自毀模式 – 保留的記錄數量 (2.6.6) |
| `mw_on` | on | 價格提醒 – 檢查關注清單的價格（建議） (2.6.1) |
| `mw_minutes` | 30 | 價格提醒 – 檢查間隔（分鐘） (2.6.1) |
| `mw_desktop` | on | 價格提醒 – 在這台電腦上顯示訊息 (2.6.1) |
| `mw_phone` | on | 價格提醒 – 在手機上顯示訊息 (2.6.1) |
| `mw_quiet` | off | 價格提醒 – 安靜時段：此期間不提醒 (2.6.1) |
| `mw_quiet_from` | 22 | 價格提醒 – 安靜開始（點） (2.6.1) |
| `mw_quiet_to` | 8 | 價格提醒 – 安靜結束（點） (2.6.1) |
| `mw_quiet_do` | later | 價格提醒 – 安靜時段內的提醒 (2.6.1) |
| `mw_new_drop` | 10 | 價格提醒 – 下跌多少 % 時通知（0 = 否） (2.6.1) |
| `mw_new_rise` | 0 | 價格提醒 – 上漲多少 % 時通知（0 = 否） (2.6.1) |
| `mw_new_days` | 7 | 價格提醒 – 變動的計算範圍 (2.6.1) |
| `mw_new_once` | off | 價格提醒 – 只提醒一次，然後關閉 (2.6.1) |
| `mw_source` | lowest | 價格提醒 – 以哪個價格為準 (2.6.1) |
| `mw_confirm` | 1 | 價格提醒 – 連續檢查到多少次才提醒 (2.6.1) |
| `mw_rearm` | 3 | 價格提醒 – 價格回調多少 % 後重新待命 (2.6.1) |
| `mw_more` | 10 | 價格提醒 – 價格再變動多少 % 時再次提醒（0 = 否） (2.6.1) |
| `mw_repeat_hours` | 0 | 價格提醒 – 持續期間每隔幾小時提醒一次（0 = 否） (2.6.1) |
| `mw_min_sold` | 0 | 價格提醒 – 僅在 24 小時內至少售出這麼多件時提醒 (2.6.1) |
| `mw_pause` | 8 | 價格提醒 – 兩次詢問之間的間隔（秒） (2.6.1) |
| `mw_adapt` | on | 價格提醒 – 出現「請求過多」後自動放慢 (2.6.1) |
| `mw_rest_minutes` | 5 | 價格提醒 – 「請求過多」後的休息（分鐘，每次加倍） (2.6.1) |
| `mw_log_most` | 200 | 價格提醒 – 保留多少筆以往提醒 (2.6.1) |
| `cleanup_steam_leftovers` | 開 | Steam 殘留 |

## 手機遙控
| 鍵 | 預設值 | 含義 |
|---|---|---|
| `remote_enabled` | 關 | 開/關 |
| `remote_port` | 8765 | 埠 |
| `remote_address` (2.2.3) | – | QR 碼中的位址；空 = 第一個（家庭網路） |
| `remote_tls` | 開 | 加密 |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | 證書更新 |
| `remote_relay` (2.1.6) | off | 在家和外出 |
| `remote_relay_url` | – | 信箱位址 |
| `remote_relay_access` / `remote_relay_key` | – | 信箱的兩把金鑰，加密儲存 |
| `remote_relay_actions` | on | 外出時也可控制（關閉：僅查看） |
| `remote_relay_login` | on | 外出時也可登入 Steam |
| `remote_relay_log` | on | 外出時也顯示記錄 |
| `remote_phones` (2.5.7) | – | 已配對的手機及其鑰匙和權限，加密儲存 |
| `remote_new_role` | `control` | 新配對手機的權限 (`read`, `control`) |
| `remote_relay_admin` | 開 | 管理員手機外出時也可以管理手機 |
| `remote_control_login` | 開 | 擁有「控制」權限的手機也可以登入 Steam |
| `remote_control_settings` (2.9.8) | 開 | 擁有「控制」權限的手機可以更改程式設定. 有關存取、登入和其他服務的頁面一律需要管理員手機。 |
| `remote_sync_phones` (3.1.5) | 開 | 可以更改設定的已配對手機與此電腦共用設定 |
| `remote_friends` (3.2.1) | `all` | 手機可以查看與好友的比較: `all` = 所有已配對的手機 / `control` = 僅擁有「控制」或「管理員」權限的手機 / `admin` = 僅管理員手機 / `off` = 不允許手機，僅這台電腦. 這樣，好友的名字和時數會從這台電腦傳到手機，一律透過加密線路。手機不會儲存任何內容。 |
| `remote_friend_achievements` (3.2.6) | `same` | 手機可以查看成就比較: `same` = 與時數比較相同 / `all` = 所有已配對的手機 / `control` = 僅擁有「控制」或「管理員」權限的手機 / `admin` = 僅管理員手機 / `off` = 不允許手機，僅這台電腦. 這樣，好友的名字和成就會從這台電腦傳到手機，一律透過加密線路。這兩樣 Steam 本來就向所有人公開，手機也不會儲存任何內容。 |
| `remote_night` (3.6.7) | `same` | 手機可以查看遊戲之夜: `same` = 與時數比較相同 / `all` = 所有已配對的手機 / `control` = 僅擁有「控制」或「管理員」權限的手機 / `admin` = 僅管理員手機 / `off` = 不允許手機，僅這台電腦. 好友的名字和他們擁有的遊戲會從這台電腦傳到手機，一律走加密線路。Steam 本來就向所有人公開這兩項，手機不會儲存。 |
| `remote_paid` (3.3.0) | `admin` | 哪些手機可以查看實付價格: `all` = 所有已配對的手機 / `control` = 僅擁有「控制」或「管理員」權限的手機 / `admin` = 僅管理員手機 / `off` = 不允許手機，僅這台電腦. 你買了什麼、花了多少錢會從這台電腦傳到這些手機，僅透過加密線路。不會讀取或傳送付款資訊。 |
| `remote_wishes` (3.3.3) | `all` | 哪些手機可以查看願望單: `all` = 所有已配對的手機 / `control` = 僅擁有「控制」或「管理員」權限的手機 / `admin` = 僅管理員手機 / `off` = 不允許手機，僅這台電腦. 清單、價格和您的心願會從這台電腦傳到這些手機，僅透過加密線路。只有可以控制的手機才能修改心願。 |
| `remote_saves` (3.3.4) | `all` | 哪些手機可以查看存檔備份: `all` = 所有已配對的手機 / `control` = 僅擁有「控制」或「管理員」權限的手機 / `admin` = 僅管理員手機 / `off` = 不允許手機，僅這台電腦. 只會向這些手機傳送遊戲名稱以及備份的日期和大小，絕不傳送檔案。可以控制的手機還能啟動備份。 |
| `remote_level` (3.3.5) | `all` | 哪些手機可以查看 Steam 等級: `all` = 所有已配對的手機 / `control` = 僅擁有「控制」或「管理員」權限的手機 / `admin` = 僅管理員手機 / `off` = 不允許手機，僅這台電腦. 會向這些手機傳送您的等級、XP 以及最便宜方案中的徽章。可以控制的手機還能讓電腦重新詢問 Steam。 |
| `remote_steam_check` (3.3.7) | `all` | 手機可以查看 Steam 檢查: `all` = 所有已配對的手機 / `control` = 僅擁有「控制」或「管理員」權限的手機 / `admin` = 僅管理員手機 / `off` = 不允許手機，僅這台電腦. 該頁面只顯示哪些回答符合預期，絕不顯示其中內容。 |
| `remote_shots` (3.3.8) | `all` | 哪些手機可以查看擷圖數量: `all` = 所有已配對的手機 / `control` = 僅擁有「控制」或「管理員」權限的手機 / `admin` = 僅管理員手機 / `off` = 不允許手機，僅這台電腦. 只會向這些手機傳送遊戲名稱、數量、日期和大小。可以控制的手機還能讓電腦複製新圖片。 |
| `remote_shot_pics` (3.3.8) | `off` | 哪些手機可以查看擷圖縮圖: `all` = 所有已配對的手機 / `control` = 僅擁有「控制」或「管理員」權限的手機 / `admin` = 僅管理員手機 / `off` = 不允許手機，僅這台電腦. 預設關閉，因為擷圖裡可能有聊天或姓名。只會傳送 Steam 約 200 像素寬的小預覽圖，透過加密連線，並且僅在你在應用程式中開啟某款遊戲時傳送。手機不會儲存。 |
| `remote_room` (3.4.0) | `all` | 誰能看到硬碟和已安裝的遊戲: `all` = 所有已配對的手機 / `control` = 僅擁有「控制」或「管理員」權限的手機 / `admin` = 僅管理員手機 / `off` = 不允許手機，僅這台電腦. 手機會收到每個硬碟的簡稱和剩餘空間，以及每款遊戲的名稱、大小、自己的小時數、上次遊玩和存檔備份時間。不含資料夾。手機無法解除安裝任何內容。 |
| `remote_diary` (3.4.1) | `all` | 誰能看到遊戲日記: `all` = 所有已配對的手機 / `control` = 僅擁有「控制」或「管理員」權限的手機 / `admin` = 僅管理員手機 / `off` = 不允許手機，僅這台電腦. 手機會收到你何時玩了哪款遊戲、玩了多久，以及遊戲庫的真實時數。無法從手機變更或刪除任何內容。 |
| `remote_trophies` (3.4.3) | `all` | 手機上的獎盃櫃: `all` = 所有已配對的手機 / `control` = 僅擁有「控制」或「管理員」權限的手機 / `admin` = 僅管理員手機 / `off` = 不允許手機，僅這台電腦. 手機會收到你最稀有成就的名稱及其遊戲、分數和總數。隱藏的遊戲不會包含在內。 |
| `remote_pile` (3.4.4) | `all` | 誰能看到積灰遊戲堆: `all` = 所有已配對的手機 / `control` = 僅擁有「控制」或「管理員」權限的手機 / `admin` = 僅管理員手機 / `off` = 不允許手機，僅這台電腦. 手機會收到你的遊戲名稱及其狀態、你自己的時數、破關時數和你上次真正遊玩的時間。它也可以設定遊戲的狀態。 |
| `remote_gone` (3.4.7) | `all` | 在手機上顯示停售遊戲: `all` = 所有已配對的手機 / `control` = 僅擁有「控制」或「管理員」權限的手機 / `admin` = 僅管理員手機 / `off` = 不允許手機，僅這台電腦. 手機會收到這些遊戲的名稱、消失時間和你的遊玩時數，也可選擇包含願望清單中的遊戲。隱藏的遊戲不會傳送。 |
| `remote_addons` (3.4.9) | `all` | 在手機上顯示你的遊戲的 DLC: `all` = 所有已配對的手機 / `control` = 僅擁有「控制」或「管理員」權限的手機 / `admin` = 僅管理員手機 / `off` = 不允許手機，僅這台電腦. 手機會收到缺少的 DLC 的名稱和價格，以及你每個遊戲擁有的 DLC 數量。隱藏的遊戲不會傳送。 |
| `remote_launch` (3.5.0) | `control` | 手機上的啟動選項: `all` = 所有已配對的手機 / `control` = 僅擁有「控制」或「管理員」權限的手機 / `admin` = 僅管理員手機 / `off` = 不允許手機，僅這台電腦. 僅供檢視：啟動選項可以啟動任何程式，所以只能在電腦上修改。其中的密碼和金鑰會被塗黑，隱藏的遊戲不會傳送。 |
| `remote_players` (3.5.2) | `all` | 手機上的玩家人數: `all` = 所有已配對的手機 / `control` = 僅擁有「控制」或「管理員」權限的手機 / `admin` = 僅管理員手機 / `off` = 不允許手機，僅這台電腦. 手機會收到你的遊戲名稱、正在玩的人數和你自己的時數。隱藏的遊戲不會傳送。 |
| `remote_cloud` (3.5.3) | `all` | 手機上的 Steam 雲端: `all` = 所有已配對的手機 / `control` = 僅擁有「控制」或「管理員」權限的手機 / `admin` = 僅管理員手機 / `off` = 不允許手機，僅這台電腦. 手機只能看到遊戲及其檔案的數量和大小，看不到檔名或內容。副本始終儲存到電腦。隱藏的遊戲不會傳送。 |
| `remote_jotter` (3.5.5) | `control` | 手機上的遊戲筆記: `all` = 所有已配對的手機 / `control` = 僅擁有「控制」或「管理員」權限的手機 / `admin` = 僅管理員手機 / `off` = 不允許手機，僅這台電腦. 手機會收到你寫的全部內容、評分、狀態和時數，始終加密傳輸，且不會儲存。允許控制的手機也可以寫筆記。隱藏的遊戲不會傳送。 |
| `remote_shops` (3.5.6) | `all` | 手機上的其他商店遊戲: `all` = 所有已配對的手機 / `control` = 僅擁有「控制」或「管理員」權限的手機 / `admin` = 僅管理員手機 / `off` = 不允許手機，僅這台電腦. 手機會收到名稱、商店、是否已安裝、你的時數以及與 Steam 的相符結果，絕不會收到資料夾。隱藏的遊戲不會傳送。 |
| `remote_companions` (3.5.8) | `control` | 手機上的遊戲程式: `all` = 所有已配對的手機 / `control` = 僅擁有「控制」或「管理員」權限的手機 / `admin` = 僅管理員手機 / `off` = 不允許手機，僅這台電腦. 手機能看到程式名稱、是否開啟以及最近發生的事，絕不會看到檔案或資料夾。可控制的手機能開啟或關閉某個程式的自動啟動，但不能加入或啟動程式。 |
| `remote_mods` (3.5.9) | `all` | 手機上的工作坊模組: `all` = 所有已配對的手機 / `control` = 僅擁有「控制」或「管理員」權限的手機 / `admin` = 僅管理員手機 / `off` = 不允許手機，僅這台電腦. 手機能看到模組的狀態和大小，絕不會看到這台電腦的資料夾。副本始終保存在電腦上。已隱藏的遊戲保持隱藏。 |
| `remote_downloads` (3.4.6) | `all` | 誰可以查看 Steam 的下載: `all` = 所有已配對的手機 / `control` = 僅擁有「控制」或「管理員」權限的手機 / `admin` = 僅管理員手機 / `off` = 不允許手機，僅這台電腦. 手機會收到 Steam 正在下載和已下載內容的名稱與大小、速度，以及掛機是否在讓路。不含資料夾。有控制權限的手機可以讓掛機讓路或繼續。 |
| `remote_read_log` | 開 | 「僅檢視」的手機可以查看記錄 |
| `remote_phone_note` | 開 | 有手機配對時在這台電腦上提示 |
| `remote_away_days` | 0 | 登出這麼多天未出現的手機（0 = 永不） |
| `remote_patch_show` (2.9.4) | 開 | 顯示 Android 手機的安全性更新日期 |
| `remote_patch_days` | 90 | 標記早於這麼多天的安全性更新（0 = 永不） |
| `remote_relay_pair` (2.7.2) | 開 | 透過信箱配對新手機 |
| `remote_invite_minutes` | 10 | 從任何地方配對：QR 碼有效分鐘數 |
| `remote_invite_phones` | 1 | 從任何地方配對：一個 QR 碼可配對的手機數 |
| `chat_on` (2.5.8) | 開 | 此電腦與手機之間的訊息功能 |
| `chat_between` | 開 | 手機之間可以互傳訊息 |
| `chat_read_only` | 開 | 僅可檢視的手機也能傳訊息 |
| `chat_road` | 開 | 外出時也可用，透過你的 Cloudflare 信箱 |
| `chat_receipts` | 開 | 向他人顯示已讀 |
| `chat_sound` | 開 | 新訊息提示音 |
| `chat_secret` | 關 | 遮住新訊息（極機密） |
| `chat_enter` | 開 | Enter 傳送，Shift + Enter 換行 |
| `chat_note` | `name` | 新訊息通知 (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | 新訊息閱後即焚 (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | 此裝置上的訊息保留 (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | 未送達訊息保留 (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | 信件金鑰更換間隔 (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | 所有裝置使用相同設定: 共用的訊息設定 (`note` = 新訊息通知, `receipts` = 向他人顯示已讀, `secret` = 遮住新訊息（極機密）, `burn` = 新訊息閱後即焚, `keep` = 此裝置上的訊息保留, `keys` = 信件金鑰更換間隔, `groups` = 可從任一裝置更改群組) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | 所有裝置使用相同設定: 共用的其他設定 (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | on | 儲存 Ping 歷史 |
| `ping_keep_days` | 365 | Ping 儲存天數. 0 = 永久。最多儲存最新的 4,000 次測量。 |
| `nb_way` (2.9.6) | `calm` | 訊息何時送達？ `calm` = 合併，不再有新內容時（建議）, `every` = 合併，按固定間隔, `daily` = 合併，每天一次, `each` = 立即，逐則傳送（訊息很多） |
| `nb_kinds` | `free, game` | 合併哪些內容: `free` = 已新增免費套件, `game` = 某個遊戲達成目標, `other` = 其他所有內容（Steam 活動、價格、斷網等） |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | 無新內容持續（分鐘） / 但最多等待（分鐘） |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | 間隔（分鐘） / 幾點（0–23） |
| `nb_names` | 5 | 列出多少個套件或遊戲的名稱（0 = 只顯示數量） |
| `nb_ver_way` (4.0.2) | `pace` | 本程式的新版本: `pace` = 第一個立即通知，之後的合併通知（推薦）, `daily` = 合併，每天一次, `each` = 立即，逐則傳送（訊息很多） |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | 下一則通知至少間隔（小時） / 幾點（0–23） |
| `push_enabled` (1.8.8) | 關 | 傳送訊息到手機 |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | 通知內容: `game` = 某個遊戲達成目標, `finished` = 全部完成, `stopped` = 尚未完成就停止, `standby` = 等待新遊戲, `free` = 已新增免費套件, `notice` = Steam 活動（特賣、貼紙、日期）, `offline` = 警報：電腦無法連線, `started` = 有工作啟動 |
| `push_topic` | – | 私人頻道（像密碼一樣保密） |
| `push_server` / `push_token` | `https://ntfy.sh` / – | ntfy 伺服器 / 存取權杖（選用） |
| `push_offline_minutes` / `push_offline_running` | 30 / 開 | 離線警報延遲（分鐘） / 僅在有工作執行時發出離線警報 |
| `push_names` / `push_pc_name` | 開 / 關 | 寫出遊戲名稱 / 寫出這台電腦的名稱 |
| `push_collect_minutes` | 5 | 彙整已完成的遊戲（分鐘，0 = 立即通知） |
| `push_priority` | 3 | 重要程度（1 = 無聲音，5 = 緊急） |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | 關 / 22 / 8 | 安靜時段：無聲送達 / 安靜開始（點） / 安靜結束（點） |
| `push_alarm_loud` | 關 | 離線警報在此時段仍可響鈴 |
| `push_day_max` | 100 | 每天最多訊息數 |
| `push_click` | 開 | 點按訊息會開啟我們的手機應用程式 |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | 關 | 傳送訊息到 Discord、Telegram 等 – 將訊息傳送到這裡 (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | 通知內容: `game` = 某個遊戲達成目標, `finished` = 全部完成, `stopped` = 尚未完成就停止, `standby` = 等待新遊戲, `free` = 已新增免費套件, `event` = Steam 活動（特賣、貼紙、日期）, `check` = 絆線：監視遊戲時間, `limit` = Steam 位置已滿, `net` = 網路中斷, `morning` = 早安報告, `price` = 價格提醒, `giveaway` = 其他商店的免費遊戲, `release` = 發售日曆, `news` = 你的遊戲的新聞, `power` = 電腦睡眠, `started` = 有工作啟動, `paid` = 實付價格 (3.3.0), `cards` = 卡片看守 (3.3.1), `wish` = 願望單和打折提醒 (3.3.3), `saves` = 自動備份存檔 (3.3.4), `level` = Steam 等級 (3.3.5), `steam` = Steam 檢查 (3.3.7), `shots` = 自動複製螢幕擷圖 (3.3.8), `room` = 為快滿的硬碟騰出空間 (3.4.0), `diary` = 遊戲日記 (3.4.1), `trophy` = 獎盃櫃 (3.4.3), `pile` = 積灰遊戲堆 (3.4.4), `download` = Steam 下載 (3.4.6), `gone` = 已停售 (3.4.7), `addon` = 你的遊戲的 DLC (3.4.9), `players` = 玩家人數 (3.5.2), `cloud` = Steam 雲端中的存檔 (3.5.3), `mods` = 工作坊模組 (3.5.9), `shops` = 其他商店的遊戲 (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | 開 | 寫出遊戲名稱 |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | 關 | 一律靜音送達 |
| `out_discord_url` / `out_discord_card` | – / 開 | Discord: Webhook 網址（請保密） / 以彩色卡片取代純文字 |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: 你的機器人的權杖 / 聊天編號或 @頻道 / 群組主題（編號，0 = 無） |
| `out_home_way` | `panel` | Home Assistant: 送達形式: `panel` = Home Assistant 內的通知, `notify` = 傳給裝置的訊息（notify）, `event` = 供自動化使用的事件, `webhook` = Webhook（不需權杖） |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Home Assistant 的位址 / 長期存取權杖 / 服務，例如 mobile_app_my_phone / Webhook 的 ID（請保密） |
| `out_web_url` / `out_web_token` | – | 自己的位址（Webhook）: 位址（https://…） / 存取權杖（選填，以 Bearer 傳送） |
| `out_web_form` | `json` | 格式: `json` = 包含全部細節的 JSON, `slack` = Slack（也適用於 Mattermost、Rocket.Chat）, `text` = 純文字 |
| `out_home_alive` / `out_web_alive` | 0 | 存活訊號間隔（分鐘，0 = 無） |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | 關 / 22 / 8 | 安靜時段：無聲送達 / 安靜開始（點） / 安靜結束（點） |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / 關 / 200 | 彙整已完成的遊戲（分鐘，0 = 立即通知） / 寫出這台電腦的名稱 / 每天最多訊息數 |
| `phone_login` (2.0.3) | 開 | 用手機登入 Steam： 允許用手機登入 |
| `phone_login_keep` | 開 | 加密保存此登入並自動續期 |
| `phone_login_notify` | 開 | 需要登入時通知手機 |
| `phone_login_screen` | 開 | 在電腦螢幕上顯示 QR Code |
| `phone_login_warn` | 開 | 登入無法再自動續期時提前提醒 |
| `phone_login_minutes` | 5 | 等待確認（分鐘） (1–30) |
| `phone_login_name` | – | Steam 中顯示的本機名稱（留空 = 自動） |
| `morning_enabled` (1.9.6) | 開 | 早安報告: 傳送報告 |
| `morning_hour` / `morning_minute` | 8 / 0 | 小時（0–23） / 分鐘（0–59） |
| `morning_days` | [0,1,2,3,4,5,6] | 傳送日期 |
| `morning_late_hours` | 6 | 電腦當時關機：最多延後多少小時仍然傳送（0 = 僅準時） |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | 報告內容: `hours` = 遊玩時數, `games` = 時數最多的遊戲, `free` = 新的免費遊戲, `ach` = 新的成就, `errors` = 錯誤, `now` = 目前正在執行的內容, `total` = 總遊玩時數, `joke` = 結尾一句話 |
| `morning_top` | 3 | 每行最多顯示的名稱數 |
| `morning_skip_empty` | 關 | 沒有任何變化時不傳送 |
| `morning_phone` / `morning_desktop` | 開 / 關 | 傳送到手機 / 在這台電腦上顯示 |
| `morning_push_names` | 關 | 也透過外部推播伺服器 (ntfy) 傳送遊戲名稱 |

## AI 助理（MCP）
| 鍵 | 預設值 | 含義 |
|---|---|---|
| `ai_enabled` | 關 | AI 助理 開/關 |
| `ai_control` | 關 | 允許控制（關 = 唯讀） |
| `ai_port` | 8766 | 連接埠（僅 127.0.0.1） |
| `ai_key` | – | 介面金鑰 |
| `ai_blocked_tools` | `[]` | AI 可以使用什麼: 取消勾選後，任何 AI 應用都不再看到它。全部勾選 = 建議。 |
| `ai_max_page` | 200 | 每次回答的最多項目 (10–1000) |
| `ai_lock_tries` | 10 | 鎖定前允許的錯誤金鑰次數 (3–100) |
| `ai_lock_seconds` | 60 | 鎖定時間，秒 (10–3600) |
| `ai_plugin_link` | 關 | 讓 Claude 擴充功能/外掛自動找到位址和金鑰（僅限你的使用者帳戶的檔案） |

## 瀏覽器擴充功能 (2.7.8)

在瀏覽器的 Steam 頁面上顯示遊戲在這裡的進度：時數、目標、成就、是否正在執行。點一下即可啟動或停止。

| 鍵 | 預設值 | 含義 |
|---|---|---|
| `browser_enabled` | 關 | 允許瀏覽器擴充功能連線 |
| `browser_control` | 開 | 擴充功能可以啟動和停止遊戲. 關閉：只能查看。它永遠無法解鎖成就，已排除的遊戲也保持排除。 |
| `browser_port` | 8767 | 連接埠（僅 127.0.0.1） |
| `browser_key` | – | 介面金鑰 |
| `browser_lock_tries` | 10 | 鎖定前允許的錯誤金鑰次數 (3–100) |
| `browser_lock_seconds` | 60 | 鎖定時間，秒 (10–3600) |

## 命令列與伺服器模式 (1.5.5)
| 鍵 | 預設值 | 含義 |
|---|---|---|
| `cli_enabled` | 開 | 此視窗回應命令列（建議） |
| `cli_achievements` | 開 | 命令可以啟動成就解鎖（每次都必須加 --yes） |
| `server_start` | `playtime` | 伺服器模式啟動 `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | 啟動時等待 Steam 及其登入的分鐘數（0 = 一直等） |
| `server_check_seconds` | 60 | 檢查 Steam 是否仍在執行的間隔秒數（0 = 從不） |
| `server_status_minutes` | 30 | 日誌中兩條狀態列之間的分鐘數（0 = 從不） |
| `server_exit_when_done` | 關 | 沒有可做的事時結束伺服器模式 |
| `server_remote` | 開 | 伺服器模式也提供手機遙控（如已開啟） |
| `server_ai` | 開 | 伺服器模式也提供 AI 助手（如已開啟） |

## 快取
**全部位於「設定」→「快取與 Steam 目錄」：** 物品庫、歷史、市場價格、遊戲組合包、ProtonDB、通關時長、成就達成率、家庭、排行榜、Ping 和圖片的選項以前分散在其他頁面和視窗中。現在它們依主題排序集中在這裡；你的所有設定值保持不變。 (2.4.3)

| 鍵 | 預設值 | 含義 |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`，`memory` = 僅記憶體，每次啟動重新建立 (1.3.1) |
| `catalog_memory` | `auto` | Steam 目錄有多少放在記憶體中：`full` = 全部，`part` = 僅使用中的部分，`auto` = 依安裝的記憶體 (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`：記憶體達到此 GB 數時全部放入記憶體 (2–1024) |
| `catalog_memory_entries` | `5000` | `part`：完整資料保留在記憶體中的應用程式數 (500–400000) |
| `cache_refresh` | `{}` | 每個快取的更新規則：`auto`、`never` 或完成後每 N `minutes`/`hours`/`days`；下限 60 分鐘（目錄、個人檔案檢查、Free Packages）或 15 分鐘 (1.3.1) |
| `catalog_prices` | `false` | 儲存目錄中每個付費應用程式的目前價格與歷史最低價，每天最多一次 (1.3.1) |
| `profile_scan_scope` | `catalog` | Steam 個人檔案檢查涵蓋哪些遊戲: `library` = 僅你的收藏庫，`catalog` = 先你的收藏庫，再 Steam 目錄其餘部分（建議）；無論 `cache_refresh` 如何，答案至少 7 天內保持新鮮 (1.4.6) |
| `profile_page_delay` | `2.0` | Steam 個人檔案檢查中兩個商店頁面之間的秒數，1–60 (1.4.6) |

## 掛機排程
| 鍵 | 預設值 | 含義 |
|---|---|---|
| `schedule_enabled` | `false` | 排程開/關（1.3.8） |
| `schedule_rules` | `[]` | 最多 50 條規則：`name`、`enabled`、`action`（`allow`/`block`）、`days`（0 = 星期一）、`start`/`end`（`HH:MM`，結束早於開始 = 跨午夜，相同 = 整天）、`modes`（`playtime`、`achievements`、`cards`、`free`）、`date_from`/`date_until`（`YYYY-MM-DD[ HH:MM]`）、`max_parallel`（0 = 不變） |
| `schedule_modes` | `{}` | 依功能：`outside`（`pause`、`stop`、`ignore`）和 `auto_start` |
| `schedule_log` | `true` | 每次切換寫入日誌 |
| `schedule_apply_parallel` | `true` | 規則可以降低同時執行的遊戲數 |

## 日誌
| 鍵 | 預設值 | 含義 |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | 日誌達到此大小時分割，0 = 從不 |
| `log_keep_files` | 3 | 保留的舊分段數，0 = 全部 |

## 統計與成就編輯器 (1.3.7)
| 鍵 | 預設值 | 含義 |
|---|---|---|
| `stats_editor_enabled` | `true` | 提供統計編輯器（右鍵 → *編輯統計*） |
| `stats_confirm` | `always` | 儲存前詢問：`always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | 遵守遊戲的最小/最大值 |
| `stats_respect_increment_only` | `true` | 遵守「只能增加」（`false` = 只警告） |
| `stats_respect_max_change` | `true` | 對超過遊戲每次儲存允許的變化發出警告 |
| `stats_edit_protected` | `false` | 仍然修改受保護的統計 |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | 顯示受保護的統計 / 平均值 |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | 變化達到此百分比 / 此數值時警告，0 = 永不 |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | 儲存前備份 / 每個遊戲保留的備份數，0 = 全部 |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | 顯示 *全部重設* / 同時重設成就 |
| `stats_save_wait_seconds` | 5 | 等待 Steam 儲存完成的秒數 |
| `stats_float_decimals` | 2 | 顯示的小數位數 |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | 解鎖/鎖定前詢問 / 載入全球百分比 |
| `achv_default_filter` | `all` | 開啟時的篩選：`all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | 仍然修改受保護的成就 |
| `achv_allow_closed` | `false` | 也嘗試缺少的 DLC 和已封存的成就 (2.5.9) |
