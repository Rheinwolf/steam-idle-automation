# 資料與隱私

## 我的資料在哪裡？

預設在 **`文件/Steam Idle Automation`** ——由所有版本共享。*設定 → 資料資料夾* 可以切換到：程式旁邊（便攜）、系統的應用資料資料夾，或任意你選擇的資料夾。現有檔案會被複制過去，不會刪除任何東西。

## 檔案

| 檔案 | 內容 |
|---|---|
| `config.json` | 所有設定 |
| `done.json` / `achievements_done.json` | 已完成的遊戲（以便停止後繼續） |
| `claimed_free.json` | 已領取和已跳過的免費包、啟用計數器 |
| `free_cache.json`、`appdetails_cache.json`、`license_kinds_cache.json`、`store_tags_cache.json`、`prices_cache.json` | Steam 商店資料快取;`free_cache.json` 和 `appdetails_cache.json` 以易讀格式儲存,每行一筆(0.9.5) |
| `steam_catalog.json` (1.1.9) | 所有快取，放在獨立資料夾（預設 `<資料資料夾>\cache`，可在設定中變更）；1.1.9 新增：`steam_catalog.json` = Steam 上每個應用程式及其成就數量 |
| `steam_cache.db` (1.3.1) | 快取資料夾中的一個 SQLite 檔案包含所有快取（目錄、個人檔案檢查、Free Packages 搜尋、商店詳細資料、價格、標籤、授權類型）；上面的 JSON 快取會被接手一次，然後刪除。*設定 → 快取管理*：重新整理、刪除、匯出為 JSON、僅記憶體 |
| `store_pictures.db` (2.1.4) | 遊戲圖片 (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | 遊戲清單, Steam 家庭, 願望清單, 物品庫, 市集價格, 交換機器人的庫存, 模組最新版本 |
| `ping_history` / `steam_cache.db` (2.3.3) | Ping 歷史. 手機和電腦互相回應所用的時間。手機應用程式會顯示它。它只存在於此：「重新整理」不會改變任何內容，刪除後無法復原。 |
| `net_history` / `steam_cache.db` (2.8.5) | 網際網路中斷：開始、結束、時長以及與 Steam 比對的結果。只儲存在這裡，因此刪除後無法復原。 |
| `store_pictures.db` (1.7.4) | 整個 Steam 商店的圖片，僅在你開啟後 |
| `family.json` (1.6.9) | Steam 家庭：成員、分享的遊戲、最近遊玩時間 |
| `changelog_cache` / `steam_cache.db` (2.1.3) | 更新日誌, 從 GitHub 載入 |
| `steam_packages` / `steam_cache.db` (2.1.9) | 套件目錄: Steam 的每一個套件：名稱、價格、內容，也包括商店之外的。更新只詢問價格和變更，不刪除任何內容。 |
| `price_history` / `steam_cache.db` (2.3.8) | 價格走勢: 物品以前的價格以及您的物品庫曾值多少。重新整理會把它們標為舊的，下次查看時重新詢問 Steam；不會遺失任何東西。 |
| `inventory_log` / `steam_cache.db` (2.4.0) | 物品庫歷史: 每件物品在什麼時候有多少，以及價格。它只存在於這裡：「重新整理」不會改變任何內容，刪除後無法復原。 |
| `market_catalog` / `steam_cache.db` (2.3.8) | Steam 市集: Steam 市集的每件物品，帶價格和上架數量。重新整理會重新走一遍市集，不刪除任何東西。 |
| `market_history.db` (2.4.4) | 市場的價格歷史: Steam 市場上每件物品過去的價格，儲存在單獨的檔案中（market_history.db）。重新整理會繼續載入缺少的部分。 |
| `card_swaps` / `steam_cache.db` (2.6.5) | 你的好友清單，以及你比較過的使用者的交換卡片。 |
| `friend_hours` / `steam_cache.db` (3.1.2) | 你的好友名單以及好友在各自遊戲中的時數，僅限 Steam 對所有人公開的內容。 這樣，好友的名字和時數會從這台電腦傳到手機，一律透過加密線路。手機不會儲存任何內容。 (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | 好友在各自遊戲中的成就數量，即 Steam 對所有人公開的內容。 這樣，好友的名字和成就會從這台電腦傳到手機，一律透過加密線路。這兩樣 Steam 本來就向所有人公開，手機也不會儲存任何內容。 |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | 你為遊戲之夜儲存的小組：名稱和其中好友的 SteamID，以及上次勾選了誰。商店提供的遊戲資訊會保留幾個小時。全部留在這台電腦上。 好友的名字和他們擁有的遊戲會從這台電腦傳到手機，一律走加密線路。Steam 本來就向所有人公開這兩項，手機不會儲存。 |
| `purchases.json` (3.3.0) | 你在 Steam 的購買紀錄：日期、名稱、價格和交易編號，以及你為某個名稱選擇的遊戲。不含付款資訊。只保存在這台電腦上。 |
| `card_watch.json` (3.3.1) | 每個 Steam 帳戶：上次查看的時間、哪些遊戲還有卡片，以及你手動停止了哪些。只保存在這台電腦上。 |
| `wish_prices.json` (3.3.3) | 每個 Steam 帳戶：你的心願價格、願望清單中遊戲的最低價，以及已經通知過的優惠。只保存在這台電腦上。 |
| `steam_level.json` (3.3.5) | 每個 Steam 帳戶：你的等級、每天的 XP 以及你的徽章數量。只儲存在這台電腦上。 |
| `steam_check.json` (3.3.7) | 每個向 Steam 提出的問題的結果、回答花了多久、上次正常是什麼時候，以及屬於哪個 Steam 帳戶。絕不儲存回答的內容。只儲存在這台電腦上。 |
| `shot_guard.json` (3.3.8) | 複製了哪些擷圖、用了什麼名稱，以及每款遊戲的資料夾。不含圖片。僅保存在這台電腦上。 |
| `room_guard.json` (3.4.0) | 哪些硬碟被提醒快滿了，以及時間。只保存在這台電腦上。 |
| `play_diary.json` (3.4.1) | 你自己玩了哪些遊戲，從何時到何時。只保存在這台電腦上；除非你關閉，已配對的手機可以查看。 |
| `trophies.json` (3.4.3) | 你已解鎖的成就及其名稱和稀有度，每個 Steam 帳戶一個清單。它保存在這台電腦上；只要你不關閉，已配對的手機就能查看。 |
| `shame_pile.json` (3.4.4) | 你手動設定的狀態和每天的堆高，按 Steam 帳號分開。檔案留在這台電腦上；除非你關閉，已配對的手機可以查看。 |
| `gone_games.json` (3.4.7) | Steam 商店最近一次對你每個遊戲的說法、遊戲從何時起消失以及最近的變化，依 Steam 帳號分別儲存。檔案留在這台電腦上；除非你關閉，已配對的手機可以查看清單。 |
| `addons.json` (3.4.9) | 你的遊戲的 DLC、最近已知的價格、哪些已擁有、哪些是新的，依 Steam 帳號分別儲存。資料只留在這台電腦上；除非你關閉，已配對的手機可以查看這些清單。 |
| `launch_options.json` (3.5.0) | 程式最近一次讀到的 Steam 啟動選項、等待寫入的內容以及最近一年的變更，依 Steam 帳戶分開。旁邊的資料夾 `launch_backups` 保存每次寫入前 Steam 檔案的副本。如果你在啟動選項裡寫過密碼，兩處都可能包含。它們只留在這台電腦上。 |
| `players_now.json` (3.5.2) | 你的每款遊戲有多少人在玩：最近的人數、每天的最高人數、見過的最高值以及相關通知。只向 Steam 詢問遊戲編號，絕不使用你的帳戶。 |
| `cloud_saves.json` (3.5.3) | 你的哪些遊戲在 Steam 雲端中有檔案、有多少個、有多大，以及哪些在何時被複製過。副本本身在你選擇的資料夾中。程式用你的網頁登入查詢 Steam 自己的頁面，其他人不會知道。 |
| `jotter.json` (3.5.5) | 你為每個遊戲寫的內容、評分、是否置頂以及最後修改時間。刪除的筆記只留下時間，以免舊副本把它帶回來。這些都不會傳送給 Steam 或其他任何地方。 |
| `other_shops.json` (3.5.6) | 上次讀取到的其他商店的遊戲：名稱、商店、是否已安裝、你在那裡的時數，以及已經通知過的相符項目。不含資料夾，也不含登入資料。這些都不會傳送給 Steam、各商店或其他任何地方。 |
| `companions.json` (3.5.8) | 你加入的程式：名稱、檔案、啟動選項、資料夾、遊戲以及結束時的動作，還有啟動和關閉的歷史記錄。只保存在這台電腦上；手機只會收到名稱和狀態。 |
| `mod_watch.json` (3.5.9) | 你的工作坊模組：編號、名稱、遊戲、大小、最後變更時間、何時消失以及哪些有副本。只保存在這台電腦上；查詢時只向 Steam 傳送模組編號。副本位於你選擇的資料夾中。 |
| `languages/` (3.6.0) | 後來取得的語言。程式從 GitHub 載入。你也可以把自己的語言檔案放在這裡，更新不會動它們（3.6.5）。 |
| `downloads.json` (3.4.6) | Steam 下載過哪些遊戲，以及大小、用時和速度；如果你不另選，保存一年。它留在這台電腦上；除非你關閉，配對的手機可以查看。 |
| `friend_status.json` (3.2.9) | 每個 Steam 帳戶在執行前的 Steam 狀態，這樣即使當機後也能恢復。只保存在這台電腦上。 |
| `card_buy` / `steam_cache.db` (3.2.7) | 你的徽章、其中的卡片以及缺少的卡片在市場上的價格。 |
| `game_news` / `steam_cache.db` (3.2.4) | 你的遊戲最新文章的標題和開頭。清空後會自動重新填入；已讀標記和星號會保留。 |
| `market_watch.json` (2.6.1) | 關注清單 / 價格提醒 |
| `own_games.json` (1.7.2) | 最近幾分鐘你自己的遊戲，避免下一個程式誤認為是其他裝置 |
| `eta_stats.json` | 時間估算學到的內容 |
| `window_python.json` | 視窗上次的位置（螢幕、位置、大小、最大化/全螢幕） |
| `first_seen.json` | 遊戲首次出現的時間（退款保護） |
| `own_prices.json` | 你自己的價格（每小時價格目標） |
| `own_times.json` (1.6.4) | 你自己填寫的破關時間 |
| `rank_hunter.json` (1.9.5) | 測得的總遊戲時間與 Steam Ladder 的最後一次回覆; 每次查看時的名次 (2.9.2) |
| `free_watch.json`、`wishlist_alerts.json` | 監視器和折扣提醒的記錄 |
| `release_calendar.json` (2.8.1) | 發售日曆的日期、已通知的內容、已靜音的遊戲 |
| `news_marks.json` (3.2.4) | 你的遊戲的新聞: 你讀過哪些文章、有星號的遊戲和隱藏的遊戲 |
| `perfect_games.json` (3.2.0) | 達到 100 % 的遊戲及其成就數量，以及哪些遊戲失去了 100 % |
| `free_live.json` (1.8.4) | 即時發現和尚未發行的免費套件（Steam 的變更清單） |
| `phone_push.json` (1.8.8) | 待傳送的推播訊息、今日計數和離線警報的時間 |
| `morning_report.json` (1.9.6) | 用於早安報告的遊戲庫快照，以及上一份報告 |
| `messenger.json`, `messenger_post.json` (2.5.8) | 訊息: 這台電腦的鑰匙和聊天（已加密），以及還在等收件人的密封信件 |
| `rgb_restore.json` (2.0.9) | 原來的電腦燈光，以便恢復；僅在程式控制燈光期間存在 |
| `steam_login_profile/phone_login.json` (2.0.3) | 用手機登入 Steam： 加密保存此登入並自動續期 |
| `keys_redeemed.json` | 已啟用的金鑰，**已打碼** |
| `remote_tls_cert.pem`、`remote_tls_key.pem`、`remote_tls.json` | 手機遙控證書 |
| `steam_idle.log`（+ 分段） | 日誌檔案 |
| `self_destruct_….log` (2.6.6) | 自毀模式：當機記錄，每次執行一份 |
| `self_destruct_backup/` (2.6.6) | 自毀模式：最近三次啟動之前的設定、清單和資料庫副本 |
| `accounts/` (1.5.9) | 目前未使用的帳戶的清單和設定，每個帳戶一個資料夾，機密資訊已加密；`steam_backup/` 中是 Steam 設定的備份。轉移套件只包含目前使用帳戶的登入資料 |
| `version_backups/`, `version_back_*.json` (2.2.0) | 降級: 降級前複製設定和清單 |
| `screenshots/` (1.6.3) | 已刪除螢幕擷圖的備份（`shots_backup_dir` 可變更資料夾）。工作坊物品的名稱在不使用你帳戶的情況下向 Steam 查詢並快取 |
| `control_….json` (1.5.5) | 命令列如何找到正在執行的程式（連接埠和一次性金鑰，只有你能讀取，程式結束時刪除） |
| `savegames/`、`collections_backup/` | 備份，包括自動備份 (3.3.4) |
| `location.json`（每個使用者） | 當前使用哪個資料資料夾 |

## 易讀且已排序的檔案 (1.1.7)

所有 JSON 檔案都以每行一個項目的易讀格式儲存，並依 A 到 Z、0 到無限排序（AppID 依數值：9、10、100）。新項目（例如新檢查的遊戲）會放到它的位置，而不是最後。順序有意義的清單（收藏分類規則、搜尋結果、時間軸）保持原有順序。記錄檔不會變更。

## 安全儲存與復原 (1.0.2)

- 每個檔案都會先寫入一個名稱唯一的暫存檔，經過檢查後才取代原檔。程式當機、停電或磁碟已滿都不會影響之前的版本。
- 每次儲存前，上一個完好的版本會保留為 `<檔案>.bak`（每個檔案一份）。如果啟動時發現檔案損壞，程式會自動從 `.bak` 復原，把損壞的檔案保留為 `<檔案>.corrupt`，並通知你。
- 如果儲存失敗（磁碟已滿、沒有寫入權限），會顯示明確的提示——絕不會顯示為已儲存。

## 資料流向

- 程式**只**與 Steam（商店、社群、Web API）通訊，以及——如果你使用的話——IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder 和 GitHub（檢查更新）。
- 如果你為更新選擇推播（1.8.5），還會與 ntfy.sh 通訊：它會看到你的 IP 位址和程式版本。程式不會向它傳送其他任何內容。
- 沒有遙測，沒有我們這邊的賬戶，沒有云端。
- 手機遙控：手機 ↔ 電腦直連，加密。
- 外出時的手機遙控（2.1.6，僅在你設定後）：封好的訊息經過你自己的 Cloudflare 帳戶。Cloudflare 看得到網際網路位址、時間和大小，但看不到內容。
- 網路和 IP 位址 (2.8.5): 向 Cloudflare 詢問這台電腦來自哪個位址，僅在有人在電腦或手機上查看概覽時進行。不會傳送其他內容。
- 通知 – 直接來自手機應用程式 (2.3.7): 通知為選用功能。App 會自行向您的電腦詢問新消息。只有當您把 Apple 推播金鑰放入自己的 Cloudflare 信箱時，該信箱才會儲存此 iPhone 的推播位址，並由 Apple 送達一則不含遊戲名稱的簡短通用訊息。獨立的 ntfy App 是另一種方式，適用其規則。
- 訊息 (2.5.8): 每則訊息都在傳送裝置上加封，只能在接收裝置上開啟（採用 X25519 和 AES-256 的 HPKE，並以 Ed25519 簽章）。Cloudflare 無法讀取，兩支手機之間的電腦也無法讀取。 電腦能看到誰在何時傳訊息給誰以及大致的長度。Cloudflare 只能看到有東西經過。
- 在手機上更改程式設定 (2.9.8): **目前仍只能在電腦上：** 表格、登入、按鈕、外觀，以及少數可能把自己鎖在外面的項目。密碼和金鑰絕不會傳輸，手機只能看到是否已儲存。其餘內容將逐步加入。
- 訊息 (2.9.5): 使用相同設定時，已加入的裝置會互相告知設定，並像每則訊息一樣加密封存。未在裝置本身上同意，任何裝置都不會加入。但已加入的裝置也能更改其他裝置的設定，例如何時刪除舊訊息。
- 傳送到 Discord、Telegram、Home Assistant 或自己位址的訊息（2.6.0，僅在你設定後）：訊息直接從你的電腦發出。Discord 和 Telegram 可以讀取內容並看到你的 IP 位址。可以不包含遊戲名稱。
- Epic、GOG 和 Prime Gaming 的免費遊戲（2.6.4，可關閉）：應用程式讀取 Epic、GOG 和 Amazon 的公開頁面，不登入，也不使用 Cookie。商店能看到你的 IP 位址；Epic 和 GOG 還會收到你所在國家的兩位字母代碼。
- Steam Replay（2.6.8，可關閉）：開啟年度回顧時，本應用程式使用您的 Steam 登入或 Web API 金鑰向 Steam 要求您的 Replay。要求只傳送給 Steam，回應內容不會儲存。
- 載入字型 (3.6.1)：只有按下「下載」時，程式才會向 Google（fonts.gstatic.com，檔案搬家時還有 fonts.google.com）取得檔案。這時 Google 會看到你的 IP 位址以及是哪款字型。不按就不會詢問任何人。

## 機密資訊

- **Steam 密碼：** 從不需要，從不儲存。
- **其他所有機密**（API 金鑰、手機配對、AI 金鑰、IsThereAnyDeal/SteamGridDB 金鑰、記住的 Steam 登入）：存放在 `config.json`，以 AES-256-GCM 加密（`sia1:…`）。主金鑰位於系統保險庫（Windows DPAPI、macOS 鑰匙圈、Linux Secret Service），沒有保險庫時位於只有你可讀的金鑰檔（`master_key.json`）。記錄會自動隱藏金鑰、Cookie 與代碼。
- **新電腦或新帳戶（1.3.6）：** *設定 → 加密與搬家 → 建立搬家套件*，選擇密碼，複製資料夾與套件，然後在新電腦上 *匯入搬家套件*。
- 不要分享 `config.json` 或設定的截圖。

## 刪除一切

解除安裝程式，然後刪除 `Documents/Steam Idle Automation` 與主金鑰資料夾：Windows `%LOCALAPPDATA%\SteamIdleAutomation`，macOS `~/Library/Application Support/SteamIdleAutomation`（以及鑰匙圈項目 `SteamIdleAutomation`），Linux `~/.config/SteamIdleAutomation`。

## 查看 steam_cache.db 的內容 (1.3.1)

`steam_cache.db` 是一般的 SQLite 檔案，任何 SQLite 檢視器都能開啟。推薦免費的 [DB Browser for SQLite](https://sqlitebrowser.org)：

1. 安裝 DB Browser for SQLite，選擇 *檔案 → 以唯讀方式開啟資料庫…*，然後選取快取資料夾裡的 `steam_cache.db`（*設定 → 快取資料夾 → 開啟*）。唯讀方式在程式執行時也很安全。
2. *瀏覽資料* 分頁，資料表 `docs`：`doc` 是快取（例如 `steam_catalog`），`key` 是項目（通常是 AppID），`value` 是 JSON 格式的項目。在欄位上方的篩選列輸入即可搜尋，例如在 `doc` 下輸入 `steam_catalog`，在 `key` 下輸入 `620`。
3. 資料表 `doc_info` 顯示每個快取最後修改的時間，資料表 `meta` 顯示格式版本與每個快取最後一次更新的時間。
4. *執行 SQL* 分頁可以回答問題，例如 `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`。
5. 比較喜歡一般檔案？*設定 → 快取管理 → 匯出為 JSON* 會把選取的快取寫入 `<快取資料夾>\export\<快取>.json`。程式執行時請不要編輯資料庫。
