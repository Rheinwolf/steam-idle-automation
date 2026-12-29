# 更新日誌 – Steam Idle Automation (桌面應用程式)

> 🌍 [English](../../../CHANGELOG-Python.md) · 繁體中文

此處缺少的版本表示該程式在該版本中沒有變更。

## [3.6.0] – 2026-12-30

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### 修正 – 筆記不再被覆寫，啟動器也不會遺失遊戲
- **沒有人會覆寫你的筆記：** 「遊戲筆記」在儲存之前，會先看看檔案裡現在是什麼。如果另一台電腦或你的手機在此期間改過這則筆記，程式會告訴你，你的文字會留在視窗裡。
- **關閉就是已儲存：** 只有筆記真正存好之後，視窗才會關閉。檔案暫時被占用或換了 Steam 帳戶，都不會再讓你遺失文字，文字也絕不會存到錯誤的帳戶裡。
- **提醒計時準確：** 睡眠和調整過的時鐘不再影響遊戲時間，改寫過的筆記會再次顯示。
- **一個壞檔案擋不住別人：** 如果某個啟動器有一個檔案讀不出來，「其他商店的遊戲」仍會顯示其他檔案裡的全部內容，其餘的沿用上次的結果。以前，該啟動器的所有遊戲都可能消失。
- **只有新的才算新消息：** 第一次讀取的啟動器、換一種比較方式，或共用同一資料夾的第二台電腦，都不會再為你擁有多年的遊戲發送訊息。
- **隱藏的始終隱藏：** 隱藏的遊戲如果只來自家庭收藏庫，或者你的收藏庫還在載入，也不會再出現在「其他商店的遊戲」裡。時數現在帶一位小數，半小時不再是「0 小時」。

- **Tests:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### 修正 – Steam 雲端真正得到複製，玩家人數知道什麼是平常水準
- **副本真的會自動到來：** 每隔幾天打開一次「Steam 雲端中的存檔」，自動複製就會一再延後。出錯、停止或結束程式後，現在會在幾小時後或下次啟動時繼續，而不是幾天以後。
- **一個壞頁面不會拖住其他遊戲：** 如果 Steam 無法顯示某個遊戲的檔案，其他遊戲照樣會被複製。如果 Steam 改版頁面，程式也不再聲稱副本是完整的。
- **兩個帳戶，兩個資料夾：** 如果一台電腦上的兩個帳戶擁有同一款遊戲，各自會得到自己的資料夾。以前一個帳戶可能把另一個帳戶的存檔擠出舊版本。
- **奇怪的名稱，很深的資料夾：** 位址中帶有特殊字元或空格的檔案可以儲存，Windows 上很長的路徑也可以。
- **不再無止盡地等待：** 從不回應的網路磁碟機不再讓電腦一直開著。在仍在詢問 Steam 時打開的遊戲，現在會顯示檔案而不是空清單。
- **「玩家人數」很少查看也能學會：** 每五天或更久查看一次時，平常人數一直未知。沒有回應的遊戲不再拖住其他遊戲，從零甦醒的遊戲排在最上面。
- **關就是關：** 在查看過程中關閉「玩家人數」，會立即結束。大型遊戲庫儲存時不再卡住視窗，結束時也不會遺失任何內容。

- **Tests:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### 修正 – 啟動選項保持完整，密碼保持隱藏，DLC 一個不漏
- **密碼留在電腦上：** 單引號內、分號後或網址中的密碼，「啟動選項」現在也會對手機隱藏。
- **只加入缺少的內容：** 含 `-novid -nojoy` 的範本不會再把 `-novid` 寫兩遍。`PROTON_LOG=1` 這類變數始終留在最前面，否則遊戲無法啟動。
- **不會誤刪：** 同時編輯啟動選項不同的多款遊戲時，在空白行按下「確定」，一切保持原樣。移除某項時，不再更動從未有過該項的遊戲。
- **立即可用：** 遊戲庫載入之前也能開啟啟動選項。即使還有別的修改在等待，你在 Steam 裡做的更動也會被發現。
- **伺服器上的「你的遊戲的 DLC」：** 沒有視窗時，頁面總是顯示無法連線到 Steam。現在那裡也會顯示你的 DLC。
- **每個 DLC 都算：** 超過 500 個 DLC 的遊戲會被截斷，而 Train Simulator 有將近 900 個。即使有數千個特價，視窗也不再卡住好幾秒。
- **沒有誤報：** 更換商店國家後，不再把每個 DLC 都通知成新特價。檢查期間修改的選項也不會再遺失。

- **Tests:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### 修正 – 下載後掛機總會恢復，「全部停止」能停止向 Steam 的每一個查詢
- **讓路總會結束：** 如果某個 Steam 資料夾不再回應，例如已關閉的網路磁碟機，掛機可能會一直暫停。現在你設定的最長時間在任何情況下都有效。
- **「Steam 下載」遺漏更少：** 在兩次查看之間開始並完成的小更新現在也會出現在清單中。判斷 Steam 是否忙碌時，被忽略的遊戲仍然計入；時鐘被調回也不再打亂速度。
- **選項立即生效：** 關閉監看後，讓路也會結束，電腦不再因此保持喚醒。清單的保存時間立即生效，即使監看已關閉，手動查看也會顯示結果。
- **「全部停止」管到所有查詢：** 「已停售」的查詢現在也會停止。變更其他選項不再重新開始查詢你的 Steam 等級。切換帳戶或離線時不會打擾商店。
- **「已停售」查詢更少：** 如果商店的回答中缺少某個遊戲，最早一小時後才會再次查詢，而不是每 30 秒一次。只認識你少數遊戲的商店不再被當成已改版。
- **記錄會保留：** 如果某個遊戲暫時不在你的遊戲庫中，它從商店消失的日期會保留 90 天。

- **Tests:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### 修正 – 「獎盃櫃」無需成就模式也會填滿，「積灰遊戲堆」了解你的真實進度
- **「獎盃櫃」不再是空的：** 以前它只知道成就模式統計過的遊戲。現在它會查詢每個遊戲，最近玩過的遊戲每次查看都會重新查詢。
- **第一個也算：** 遊戲的第一個成就，以及剛開始玩的遊戲裡的所有成就，現在都會出現在最新清單和通知中。以前只有已經有成就的遊戲才會。
- **更少誤報：** 只有一個遊戲 Steam 沒有回應時，不再把你的個人檔案當成私人。空的遊戲庫不再清空獎盃櫃，有五十個 0.0 % 成就的遊戲也不再擋住其他成就。
- **「全部停止」有效：** 變更選項不再重新開始向 Steam 查詢。停止之前讀到的內容仍會通知。
- **「積灰遊戲堆」區分帳戶：** 如果在讀取清單時更換 SteamID，一個帳戶的時數不會再進入另一個帳戶的記錄。
- **更真實的進度：** 你在 Steam Deck 或另一台電腦上玩的時間現在也計入「積灰遊戲堆」。新加入的遊戲會立即獲得通關時數，讀取時輸入的時數也不再遺失。

- **Tests:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### 修正 – 「騰出空間」和「遊戲日記」說法一致，不經詢問什麼都不會刪除
- **各處的真實時數都相同：** 「騰出空間」、「遊戲日記」和「今天玩什麼？」現在用同樣的方式扣除掛機時間。以前，載入遊戲庫之後又掛過機的遊戲真實時數會偏少，或看起來像剛玩過。
- **先玩過、後掛機：** Steam 只保留最後的日期。「騰出空間」現在會向日記查詢你真正玩的時間，這樣的遊戲不再被當作早已遺忘的來推薦。
- **總是先詢問：** 兩個已安裝遊戲清單在把任何東西交給 Steam 之前都會先詢問，即使已有備份。不完整的存檔備份不再算作備份。之後 Steam 仍會自己詢問。
- **「全部停止」有效：** 手機上開啟的頁面不會再馬上重新開始讀取。超過十分鐘的清單會在查看時重新讀取，Steam 以兩個名稱記錄的同一個庫只算一次。
- **日記** 即使稍後才知道你的帳戶也能找到它，會立即去掉過舊的記錄，並在遊戲庫載入後自動填好。
- **手機：** 不允許查看某個頁面的手機，現在也不能再按它的按鈕。這適用於「騰出空間」、「遊戲日記」、存檔、擷圖、Steam 等級、Steam 檢查、價格和願望清單。

- **Tests:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### 修正 – 更安全的擷圖副本和更克制的 Steam 檢查
- **絕不取代任何檔案：** 副本先寫在目標位置旁邊，與原圖比對後才得到名稱。如果另一個程式剛好在同一時刻放入同名檔案，兩個都會保留。
- **一張壞圖不會拖住其他圖片：** 無法讀取的擷圖，或資料夾拒絕寫入的遊戲，不再耽誤其他遊戲的圖片。磁碟已滿現在會作為原因說明。
- **資料夾：** 「重新複製缺少的」會先確認資料夾可以存取，然後才清除紀錄。位於 Steam 自己資料夾內的資料夾，即使透過連結等方式換了名稱，也能認出來。
- **Steam 檢查更克制：** 任何兩次請求之間都有停頓。如果 Steam 表示請求太多，該位址會停用 15 分鐘，即使你手動開始檢查也一樣。
- **第二次查看** 只詢問有疑問的內容，不再全部重來。中途停止的問題不再算作「Steam 改了什麼」。
- **「全部停止」** 之後，即使你馬上變更 Steam 檢查的某個選項，它也會保持停止。

- **Tests:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### 修正 – 存檔始終安全
- **先檢查，再算數：** 每個完成的備份在保留之前都會再讀一遍。空的或損壞的不再被當作備份，無法讀取的檔案會被列出。
- **還原要麼全部，要麼不動：** 先檢查備份，等每個檔案都準備好才取代你的存檔。磁碟已滿時不會再留下半個存檔。
- **清理：** 剛做好的備份一定會保留，不完整的備份不再擠掉完整的，同一台電腦上的兩個 Steam 帳號也不再互相擠掉備份。
- **關機和移動：** 剛玩過的遊戲備份好之後，電腦才會睡眠或關機。備份資料夾正在移動時，新的備份會等待。
- **「全部停止」**現在也會結束手動開始的備份，在處理完目前的遊戲之後。被停止的 Steam 等級查詢不再在半分鐘後重新開始。
- **心願價格：** 免費贈送的遊戲會通知你，在知道第一個價格之前設定的心願會保留數值，更換國家後你會重新收到優惠訊息。很長的願望清單也能為每個遊戲查到最低價。
- **Steam 等級：** 如果 Steam 網站上登入的是另一個帳號，它的卡片不再與你的等級混在一起。

- **Tests:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### 修正 – 停下的就保持停下
- **卡片看守：** 手動或用「全部停止」停下的遊戲，現在會真正休息，直到有新的卡片。以前看守可能會馬上重新啟動它們。
- **「全部停止」和結束程式**現在也會停止對失去的 100 % 的檢查和實付價格的讀取。被中斷的一輪會稍後補上，而不是算作完成，退款期限的訊息也不會再遺失。
- **切換 Steam 帳號：** 一個帳號的實付價格和卡片不再出現在另一個帳號裡，你在好友那裡的狀態會在 Steam 關閉之前恢復。
- **退款保護：** 如果看守在切換帳號後繼續，它仍然不會碰還能退款的遊戲。
- **誠實的訊息：** 如果看守略過了一些遊戲，就不會再說所有卡片都已收集。

- **Tests:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### 修正 – 出售不再中途被打斷
- **出售物品庫：** 物品上架期間，電腦保持開機，更新會等待，結束前會先詢問。切換 Steam 帳號之前，會先妥善結束出售。
- **出售的剩餘時間：** 暫停出售或需要先確認上架時，時間會停住。以前它會繼續減少。
- **隱藏的遊戲不會出現在訊息裡：** 新聞和失去的 100 % 不再提到它們，按鈕上的數字也與清單一致。
- **好友的成就：** 隱藏時數的好友會重新完整讀取，因此新成就會顯示出來。Steam 的空回覆不再被當作「沒有成就」。
- **新聞：** 即使有幾千篇文章，也能把舊文章重新標為未讀。

- **Tests:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### 修正 – 更新日誌重新顯示正確的文字
- **從舊的 5.x 換過來之後：** 視窗顯示的是過去使用相同編號的舊版本文字。現在程式會自行辨識這些殘留，並載入正確的文字。自動更新也不會再因為一則舊紀錄而一直關閉。
- **「以英文顯示」的提示**只會出現在確實有英文內容的版本上。
- 版本清單下方的**新按鈕「刪除並重新建立」：** 只刪除已儲存的更新日誌文字並重新載入。不會碰到設定和遊戲時數，沒有網路時會保留舊文字。
- **Tests:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### 新增 – 瀏覽器擴充功能：商店頁面顯示價格和歷史最低價
- **價格和歷史最低價：** 在你尚未擁有的遊戲的商店頁面上，方框會顯示今天的價格、歷史最低價及其日期，以及兩者的差價。處於最低價時方框變為綠色。這需要在程式的價格設定中填寫你自己的免費 IsThereAnyDeal 金鑰。
- **沒有金鑰：** 方框顯示程式自己見過的最低價，以及從何時開始觀察。它不會聲稱這是歷史最低價。
- **可以調整：** 在程式或擴充功能中關閉，也為已擁有的遊戲顯示，並選擇接近最低價到什麼程度時變綠。
- **貨幣：** 茲羅提、法郎、加元等多種貨幣的價格現在能正確辨識，不再被當作歐元或美元。
- **Tests:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### 修正 – 遊戲時間計畫不再卡住
- **使用「按播放清單的設定」的區塊：** 如果播放清單的目標是每小時價格或通關時間，區塊會一直等待，什麼都不啟動。現在可以正常執行，設定中也會顯示相應選項。
- **新目標適用於每款遊戲：** 增加小時數、切換計畫或重新擲骰子後，已經完成的遊戲仍顯示「完成」。現在它們會繼續執行到新目標。
- **舊版手機應用程式和命令列：** 修改小時數只會改變小時數。以前區塊可能會變成另一種類型。
- **無視窗（伺服器）：** 從手機傳來、以價格為目標的計畫現在會立即載入價格。
- **追趕計算器：** 可以使用含有「=」的 Steam 連結。

- **Tests:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### 安全性 – 已檢查安全性警示並修補漏洞
- **資料夾（Linux）：** 依照標準，`XDG_CONFIG_HOME` 或 `XDG_DATA_HOME` 中的相對路徑現在會被忽略。以前，設定和金鑰可能會存到啟動程式時所在的資料夾。
- **來自外部的路徑：** 系統變數中的資料夾、Steam 資料夾和 Steam 程式庫檔案現在都要通過同一項檢查，只接受完整路徑。你的資料仍在原處。
- **登入瀏覽器（Linux、macOS）：** 登入前只會關閉本程式遺留的登入瀏覽器。以前，命令中含有相似路徑的其他程式也可能被關閉。
- **AppImage：** 命令列只會從真正的 `.AppImage` 檔案重新啟動自己。
- **Steam Deck 外掛：** 修補了建置工具中回報的兩個漏洞。外掛本身沒有變更。

- **Tests:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +21 (`tests`)

## [3.0.9] – 2026-12-27

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +31 (`tests`)

## [3.0.7] – 2026-12-27

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +52 (`tests`)

## [3.0.6] – 2026-12-27

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### 新增 – 每種模式的清單大小相同，而且只顯示整列
- **統一大小：** 遊戲時間、成就和免費套件的清單現在高度完全相同，切換時不再跳動。需要時也可用於所有含大型清單的頁面。
- **對齊的縮放：** 每一級正好多顯示或少顯示一列，而且列會填滿清單。無論視窗多大，底部都不再有被切掉一半的列。
- **逐列捲動：** 捲動總是停在整列上，現在拖曳捲軸之後也是如此。清單末尾同樣是整列。
- **一處設定：** *設定 → 外觀 → 清單大小與整列顯示*。在那裡還可以選擇所有模式的固定列數、每級縮放的列數和滾輪每格的列數。
- **Tests:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +35 (`tests`)

## [3.0.2] – 2026-12-27

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### 變更 – 排名獵人:名次和小時合併到一個清單,數字卡片移到最上方
- **兩個清單合成一個:** 後續名次和小時目標現在在同一個清單裡,按小時排序。每一列都並排顯示名次和小時。像 20,000 h 這樣的目標還會顯示能到第幾名(≈ = 估算)。
- **橫向閱讀更輕鬆:** 每隔一列著色,滑鼠所在的列會突出顯示。*設定 → 排名獵人 → 名次與目標清單交替著色* 可選列、欄、兩者或不著色。
- **先看總覽:** 遊戲數、總時數、帳戶價值和成就的卡片現在位於排名獵人上方。可以關閉(*在排名獵人上方顯示數字卡片*)。
- **估算更準:** 上升過快或過慢不再使接近前 100 名的名次失真,每一列都使用清單上方顯示的速度。
- **Tests:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +11 (`tests`)

## [2.9.8] – 2026-12-27

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### 新增 – 設定助理：一步一步完成最重要的設定
- **首次啟動時**，它用九個簡短的步驟逐一提問：語言、Steam 帳戶、遊戲時間、外觀、手機、AI、圖片，以及關閉視窗時做什麼。合適的建議已經選好，或標有「建議」。
- **沒有必填項目：** 按「略過」隨時可以關閉，所有內容以後都能在設定裡更改。已經在使用本程式的人不會被打擾。你隨時可以在設定的「一般」中再次找到它。
- **阿拉伯文：** 選項的圓圈現在位於右側，文字不再被截斷。
- **Tests:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### 變更 – 手機遙控：全部集中在一個清楚的頁面，只有一個 QR 碼
- **從上到下三步：** 開啟，選擇在哪裡使用手機，配對。已配對的手機就在下方。很少用到的內容都整理在「進階」中。
- **「僅在家中」或「在家和外出」：** Cloudflare 不再是 Wi-Fi 之外的另一個世界，而是在它之上的補充。在家時一切仍透過 Wi-Fi 執行。
- **一個 QR 碼代替兩個：** 頁面始終顯示與您的選擇相符的那一個。選擇「在家和外出」時只需掃描一次，之後手機會在 Wi-Fi 和信箱之間自動切換。

## [2.8.8] – 2026-12-26

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### 變更 – 排行榜獵人：簡潔的倒數、第二個目標和以天計的總時間
- **沒有方塊的倒數：** 距離下一階段的時間現在與總遊玩時間的寫法相同，只有簡潔的一行：3 天 · 21 h · 47 min · 49 s。整個區域也更緊湊。
- **同時顯示兩個目標：** 在下一階段旁邊，第二個倒數指向一個較遠的目標，預設為 100,000 小時（*設定 → 排名獵人 → 旁邊的第二個目標（小時）*，0 = 關閉）。視窗較窄時兩者上下排列。
- **以天計的總時間：** 總遊玩時間下方顯示「= 共 730.4 天」。這是同一段時間的換算，不需要相加。也可以拆分為天、小時、分鐘和秒，或者關閉（*在下方將總遊玩時間換算為天*）。
- **Tests:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### 新增 – 瀏覽器擴充功能：在 Steam 頁面上顯示遊戲在這裡的進度
- **遊戲頁面上的方框：** 在商店、社群和交換卡片頁面上，可以看到時數、目標、成就以及遊戲是否正在執行。點一下即可啟動或停止。如果它在你的免費清單中，方框也會說明。
- **圖片上的小標記：** 在搜尋、清單和首頁中，你收藏庫裡的每個遊戲都會顯示時數。▶ = 執行中，✓ = 已達目標。
- **瀏覽器中的圖示：** 顯示有多少遊戲正在執行。點擊可查看它們、單獨停止某一個，或啟動和停止遊戲時間。
- **如何取得：** 設定 → 瀏覽器擴充功能 → 「設定擴充功能」會顯示三個步驟。適用於 Chrome、Edge、Brave、Opera、Vivaldi 和 Firefox。它尚未在瀏覽器商店上架，因此需要從資料夾載入；程式更新後它會自動更新。Firefox 關閉後會忘記它。
- **隱私：** 它只與同一台電腦上的程式通訊，並使用專用金鑰。它看不到密碼和你的 Steam 登入資訊，也無法解鎖成就。你也可以讓它只能查看。
- **Tests:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### 修正 – 安裝程式不再因早已結束的程式而放棄
- **殘留不再阻擋安裝程式：** 有時 Windows 會把已結束的程式保留在清單中，直到下次重新啟動。安裝程式想關閉它卻做不到，於是什麼都沒改就中止了。現在它會發現該程式已經結束並繼續。
- **失敗就顯示為失敗：** 最後一頁現在顯示叉號，寫的是「失敗」而不是「完成」，並說明原因和解決辦法。
- **檔名更短：** 下載檔案的名稱中不再有「Python-Tkinter」。只有兩個更新檔保留它，因為舊版本要靠它尋找。發行頁面上顯示時不帶這個詞。
- **新安裝**會放在「Steam Idle Automation」資料夾中。既有的安裝保持原位。
- **Tests:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### 修正 – Windows 工作列和開始功能表中只有一個項目
- **工作列設定中不再有殘留：** 「SteamIdleAutomation.exe.sia-old7」這類項目會被移除。它們來自舊視窗的更新。其他程式的項目不受影響。
- **圖示保持開啟：** 如果您在工作列設定中開啟了它而 Windows 忘記了，程式會重新開啟。您自己關閉後則保持關閉。新設定：「讓圖示在工作列設定中保持開啟」。
- **只有一個名為「Steam Idle Automation」的捷徑：** 開始功能表、桌面和「已安裝的應用程式」中不再出現「Python/Tkinter」。已安裝的程式會自行改名。解除安裝請透過「已安裝的應用程式」。
- **Tests:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### 修正 – Mac 上的自毀模式
- **現在看得到 Mac 的記憶體：** 紅色警告和記錄檔在 Mac 上也會顯示可用記憶體、總記憶體和處理器負載。以前只有一條橫線，「緊急煞車」的限制也從未生效。
- **當機之後：** 應用程式在 Mac 上也能分辨是整台電腦重新啟動，還是只有應用程式當掉。
- **Tests:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### 新增 – 年度回顧中的 Steam Replay
- **第六頁「Steam Replay」：** 年度回顧現在也顯示 Steam 自己統計的內容：小時數、遊戲、成就、連續天數、每月小時數和玩得最多的遊戲，與本應用程式的記錄並排顯示。
- **不做估算：** Steam 統計 1 月 1 日至 12 月 14 日您所有裝置上的資料，本應用程式只統計它在這台電腦上啟動的內容，頁面上也有說明。如果 Steam 不提供數字，頁面會說明原因，並可用按鈕在 Steam 的頁面上開啟 Replay。
- **坦誠說明：** 讀取功能已用真實的公開 Replay 測試。私人的 Replay 需要您的 Steam 登入或 Web API 金鑰，這一點目前只用模擬的 Steam 測試過。
- **Tests:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### 修正 – 設定中的標題錯誤
- **正確的名稱回來了：** 「已配對的手機」曾顯示為「價格走勢」，「用手機登入 Steam」曾顯示為「播放清單」，說明文字也不對。應用程式的兩個部分為不同的文字使用了同一個內部名稱。
- **不會再發生：** 新的測試會找出重複使用的內部名稱。
- **自毀模式：** 關閉紅色警告後，其啟動金鑰立即失效。先前要等視窗淡出後才會失效。
- **Tests:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### 新增 – 與好友交換多餘的交換卡片
- **物品庫中的「卡片交換」：** 程式將您多餘的卡片與好友的公開物品庫比較，列出一換一的交換，始終是同一款遊戲、同一種類。其他人可以用他們的交易連結新增。
- **只查看：** 程式絕不傳送、接受或確認提案。它顯示準確的清單，並在瀏覽器中開啟 Steam 的交易頁面；提案由您自己組合、送出和確認。聊天用的訊息可直接複製。
- **設定中的「交換卡片」：** 雙方可以得到什麼、保留多少張、閃亮卡片、已完成的徽章、價格上限、略過的遊戲以及讀取兩個物品庫之間的停頓。視窗較窄時，物品庫頁現在顯示下拉清單，而不是被截斷的分頁。
- **Tests:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### 修正 – 視窗開啟或關閉時偶爾當機
- **始終在正確的地方清理記憶體：** 從 2.2.8 起，視窗開啟期間只由繪製視窗的執行緒清理記憶體。但在啟動和關閉時，仍可能由其他執行緒清理，並拆掉不屬於它的視窗。現在這條規則從第一個視窗一直維持到最後。
- **為什麼這對更新很重要：** 舊版本關閉時會把工作交給新版本。如果此刻當機，交接可能會失敗。
- **Tests:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### 新增 – 附價格提醒的 Steam 市集關注清單
- **物品庫中的「關注清單」：** 可在物品庫或整個市集中以右鍵加入物品，也可使用市集頁面的連結。每件物品都可設定期望的最低價和最高價、百分比變動、時間範圍以及單獨的間隔。
- **只負責通知：** 提醒絕不買入或賣出任何東西，詢問 Steam 時不使用您的登入。它只提醒一次，價格回調後重新待命，並傳送到電腦和手機。安靜時段內會等到時段結束。
- **設定中的「價格提醒」：** 檢查頻率、以哪個價格為準、需要連續檢查多少次、重複提醒、安靜時段以及兩次詢問之間的停頓。如果 Steam 應付不來，它會自動放慢。
- **Tests:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### 帶目標的成就組別
- **「組別」分頁：** 右鍵點擊遊戲 → 成就 → 「組別」。Steam 列為一組的每次更新、每個 DLC 或職業都有自己的一列，顯示進度條、還差多少以及無法達成的數量。
- **每組一個目標：** 50%、一個數字，或 0 表示不解鎖。「解鎖到目標」正好解鎖這麼多，預設先解鎖最常見的。
- **自動執行也遵守：** 所有組別達到目標後，該遊戲即打勾，位置讓給下一個。設定新目標會重新開啟它。
- **手動也一樣：** 缺少的 DLC 的成就和已封存的成就帶有 🧩 標記，手動解鎖時會略過，與自動執行一致。
- **如實的結果：** 儲存後程式會再查看一次，並告訴你 Steam 略過、拒絕或撤回了多少個。
- **Tests:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### 新增 – 非 Steam 遊戲的存檔，更安全的登錄檔存檔
- **非 Steam 遊戲：** 存檔分頁現在也能找到你自己加入 Steam 的遊戲，以及你指定資料夾中的遊戲的存檔。它會在 Ludusavi 資料庫中尋找（約 2,700 款不在 Steam 上的遊戲，以及其他平台也有的遊戲）。
- **自訂遊戲：** 對於任何清單都沒有的遊戲，輸入名稱並選擇資料夾或檔案即可。備份和還原與其他遊戲相同。整個磁碟以及「文件」之類的資料夾會被拒絕。
- **安全還原登錄檔：** 還原之前，現在也會備份目前的登錄機碼，並在詢問時列出這些機碼。只寫入資料庫歸於該遊戲的機碼，備份中的其他內容一律不寫。如果備份的某一部分已損壞，則不會做任何變更。
- **不再截斷數值：** Unity 遊戲以一種特殊形式儲存某些數字，過去的備份會把它們截掉一半。現在會逐位元組完整保留。新選項：適用於所有使用者的機碼、保留較新的值或完全還原、大小上限。在 Linux 上透過 Proton 執行的遊戲，其登錄檔存檔暫不支援。
- **Tests:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### 修正 – 只有背景在忙，視窗卻停住不動
- **Free Packages：** 該頁面一直在視窗內反覆讀取 Steam 很長的套件清單。現在改為在背景讀取，而且只在 Steam 變更清單時才讀取。
- **物品庫和統計：** 扣除手續費後的價格按每個價格計算一次，而不是每行計算一次。統計在視窗之外進行。
- **更新時不遺失遊戲：** 如果 Windows 或清理工具清空了暫存資料夾，個別遊戲就無法交接給新版本。現在會直接重新建立該資料夾。
- **記錄指出原因：** 如果視窗超過 1.5 秒沒有回應，記錄還會寫下當時程式的哪個其他部分正在忙。
- **Tests:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### 修正 – 明明全部都在，卻顯示「19 個尚未載入」
- **計數正確：** 即時資料流發現的套件和免費 DLC 已在清單中，卻沒有計入 *已載入* 的數量，於是頁面一直要求載入點多少次也載不到的套件。現在清單中的所有內容都會計入，只有搜尋確實未完成時才會顯示缺少。
- ***全部載入* 有回應了：** 在新增套件或等待 Steam 期間，點選它以前沒有任何反應。現在會用一則簡短訊息告知結果。
- **Tests:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### 新功能 – 每款遊戲都會帶上它的免費 DLC
- **先是遊戲，緊跟著是 DLC：** 每新增一款遊戲，程式就會詢問 Steam 它的哪些 DLC 免費，並把它們排在下一位。此時主程式已在帳戶中，因此它們不再出現「需要主程式」。
- **你已擁有的遊戲：** 會在背景逐一檢查，14 天後再次檢查。找到的內容連同成就數量顯示在清單中。付費的會被排除。
- **免費但僅限 Steam：** 有些免費 DLC 在網頁上沒有套件，只有 Steam 本身能新增。它們留在已略過中，按右鍵即可在 Steam 中開啟；如有需要，程式也可自動開啟。
- **由你決定：** 新的「你的遊戲的免費 DLC」欄中有九個選項：哪些遊戲、什麼排在前面、什麼無需開始即可新增、通知以及多久再查一次。
- **Tests:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### 修正 – 卡在 1001 個中的 244 個：其餘屬於 DLC
- **執行繼續前進：** 對於帳戶中沒有的 DLC，Steam 不會解鎖其成就，而程式之前仍逐個嘗試。現在它會先詢問 Steam，略過這些成就，其他成就全部完成後將遊戲標為已檢查，並把位置讓給下一個。開發者已封存的成就也會略過。
- **「缺少的 DLC」：** 成就清單上方的按鈕會列出每個此類 DLC 及其遊戲、成就數量和價格。免費的可一鍵在 Steam 中開啟；程式絕不會自動購買或新增任何內容。
- **自動回來：** DLC 進入帳戶後、在 Steam 中開啟 10 分鐘後或 7 天後，遊戲會重新變為未完成。一切均可調整或關閉。
- **被拒絕後不再等待：** 如果 Steam 拒絕某個成就，程式不會再等待才嘗試下一個。
- **Tests:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### 新增 – 整個市集的價格歷史
- **「整個市場的價格歷史」（預設關閉）：** 載入約 460,000 件物品中每一件自出現以來的價格：先載入您自己的，速度很慢，而且不使用您的登入。大約需要六到七週的執行時間和半個 GB；程式會在開始前算出這兩項。每次重新啟動後都會繼續，可以暫停，並會在載入物品庫或市集清單時等待。範圍、順序、期間、速度和大小都可以設定。
- **「更新頻率」：** 您自己的物品（每天）和整個市集（每 7 天，以前是 30 天）現在各有自己的間隔，從每天到每年，或僅手動。在每天載入整個市集之前，程式會用數字提醒您：每月約下載 14 GB。
- **載入一次，之後免費續寫：** 此後每次更新市集清單都會加上新的價格。市集檢視有 30 天變化欄，開啟圖表也無需再次詢問 Steam。
- **Tests:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### 變更 – 所有快取設定集中在一處
- **全部位於「設定」→「快取與 Steam 目錄」：** 物品庫、歷史、市場價格、遊戲組合包、ProtonDB、通關時長、成就達成率、家庭、排行榜、Ping 和圖片的選項以前分散在其他頁面和視窗中。現在它們依主題排序集中在這裡；你的所有設定值保持不變。
- **快速找到：** 頂部的按鈕可跳至每個主題。搜尋也能找到物品的歷史，點選結果可直接到達對應位置。
- **更容易載入歷史：** 選項旁邊有按鈕可檢視歷史、立即讀取物品庫和載入價格歷史。原來的位置保留一個通往快取設定的按鈕。
- **Tests:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### 修正 – 載入物品庫時的卡頓
- **不再停住：** 物品庫很大時，在載入價格或價格歷史期間，視窗可能一次又一次停住數秒。在我們用 1,137 列進行的測量中，清單填入速度現在約為原來的 14 倍，而且開啟其他頁面時不做任何計算。
- **Steam 市場會說明為何等待：** 您的物品庫向 Steam 查詢時它會暫停，但以前只顯示正在詢問哪些遊戲有市場。現在會寫明它在等待，而且不會遺失任何內容。
- **重新啟動後立即繼續：** 它會馬上從儲存的位置繼續，不再重新查詢遊戲清單。
- **Tests:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **更清楚的設定：** 「自動重新載入全部」現在叫「自動更新」，用於 Steam 市集和組合包。Steam 市集的更新不會刪除任何內容。市集卡片還會顯示正在讀取哪款遊戲：從 Steam 本身開始。
- **Tests:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### 新增 – 物品庫日誌
- **每件物品都有歷史（預設關閉）：** 開啟後，每次讀取物品庫都會依日期和時間記下哪些新增、沒了、變多、變少、漲價或降價。如果 Steam 沒有給出某個遊戲的物品庫，不會算作沒了。開啟之前的情況無法補上。
- **「歷史」：** 新檢視列出所有變化；「某一天有什麼」顯示您在任意一天擁有什麼，以及當時值多少錢。在物品上按右鍵並選擇「數量和價格的變化」，可查看圖表、清單並匯出為 CSV。
- **保存多久由您決定：** 3、7、14 或 30 天，3 或 6 個月，1 年，全部，或自訂天數；可用於所有物品，也可只用於一件。改為更短的時間時，刪除舊記錄前會先詢問。物品庫可以每 24 小時自動讀取一次，這樣不會漏掉任何一天。
- **圖表**（價格和價值）現在也提供 3、7、14 天和 6 個月。

### 修正 – 罕見的當機
- **尋找卡頓可能導致當機：** 自 v2.3.9 起，記錄檔會記下視窗卡在何處。檢查時，視窗中繪製到一半的部分可能存留過久，導致程式當機。現在只進行讀取。
- **Tests:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### 修正 – 視窗在等待快取
- **更新日誌無需等待：** 它本來就在快取中，但開啟時視窗必須等程式的另一部分儲存完一個大清單，剛啟動後可能要好幾秒。現在它在視窗之外讀取。
- **讀取不再排在儲存後面：** 這適用於快取中的所有清單，例如價格、套件和遊戲庫。
- **記錄會說明卡在哪裡：** 如果視窗超過 1.5 秒沒有回應，記錄會寫下它當時在做什麼。
- **Tests:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### 新增 – 物品庫會記住一切
- **內容和價格都會保留：** 物品庫頁面會立即顯示最後已知的狀態，沒有網路或未登入時也一樣。舊價格會變灰，而不是消失。絕不會按舊價格出售；出售前會重新詢問 Steam。
- **「價格走勢」：** 在物品上按右鍵可查看附有售出數量的圖表，另有 30 天變化欄，並可匯出為 CSV。「價值走勢」顯示您的物品庫每天值多少錢。
- **「整個市集」（預設關閉）：** 把約 460,000 件物品連同價格和上架數量放進快取，並可搜尋。詢問得很慢，而且不使用您的登入；會記住進度，也可以暫停。所有限制都可以設定。
- **Tests:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### 修正 – 在日常使用的記錄中發現
- **被占用的檔案不再視為損毀：** 防毒軟體或同步程式短暫占用設定檔時，程式會改用較舊的備份。現在它會稍等片刻，再重新讀取該檔案。
- **被 Steam 拒絕的遊戲：** 帳戶中沒有授權的遊戲每次執行都會出錯。如果 Steam 在線上卻兩次拒絕某個遊戲，現在會暫時略過它，稍後再詢問。
- **物品庫和市集：** 如果 Steam 社群不認得你的登入，物品庫頁面現在會顯示前往登入的按鈕。程式也不再一次又一次地等待最多 20 秒。
- **活動助手：** 看完清單中的最後一個遊戲後，會給 Steam 一點時間發放特賣物品，然後才結束當天的工作。
- **Tests:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

## [2.2.8] – 2026-12-24

### 變更 – 只有一個視窗
- **經典視窗已移除：** 它以 Tkinter 繪製，會卡頓。先前使用它的人更新後不必做任何事就會得到新視窗（Qt）；設定和正在執行的遊戲都會保留。可以透過更新視窗中的舊版本或告別版本返回。
- **新視窗現在也有：** 取得免費 IsThereAnyDeal 金鑰的按鈕、頂端的「32/32 已滿」、API 金鑰長度不對時的提示、儲存失敗時的訊息，以及記錄中更多的項目。
- **啟動後偶爾當機：** 現在只在繪製視窗的執行緒中清理記憶體，絕不在繪製過程中清理。這是最可能的原因。
- **Tests:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

## [2.2.4] – 2026-12-24

### 修正 – 組合包搜尋
- **舊組合包會消失：** 組合包目錄首次完整後，搜尋可能仍會顯示過時的組合包。現在它們會立即消失。
- **Tests:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

## [2.2.2] – 2026-12-24

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

## [2.2.1] – 2026-12-24

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### 修正
- **新視窗中的設定：** 收合的 *進階* 區塊下方的選項會隨之消失，例如快取表。現在它們重新可見。

- **Tests:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### 新增 – 篩選遊戲時間清單
- **遊戲時間清單上方的選項卡：** *全部*、*未完成*、*已完成* 和 *已跳過*，各自顯示遊戲數量，與成就和 Free Packages 一樣。經典視窗和新視窗都有。
- **始終即時：** 達到目標的遊戲會自動從 *未完成* 移到 *已完成*。所選順序保持不變，遊戲時間和成就各自記住自己的選項卡。
- **Tests:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### 新增 – 電腦燈光與視窗同色
- **鍵盤、滑鼠、風扇和記憶體一起參與：** 它們以相同節奏顯示與視窗環繞燈光相同的流動顏色。慢速彗星會在燈珠之間平滑滑過，而不是跳動。
- **兩種方式，無需安裝：** 如果你已在使用 OpenRGB，就透過它（在其中開啟「SDK Server」），否則透過 Windows 動態照明，後者只在視窗位於最前面時有效。
- **原來的燈光會恢復：** 關閉選項時、結束程式時，以及當機後的下次啟動時。顏色絕不會寫入裝置的記憶體。
- **預設關閉，選項豐富：** 效果、顏色、方向、速度、亮度、一道光穿過所有裝置或每個裝置完整一圈、僅當有遊戲執行時，以及每個裝置一個核取方塊。兩種視窗都有。
- 實驗性功能：尚未用真實的 RGB 裝置測試。無論是否能用，請透過 GitHub Issue 告訴我們。
- **Tests:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### 改進 – 新視窗運作流暢
- **主題和頁面：** 更換主題不再讓視窗卡住。可見部分立即變化，其餘隨後跟上。頁面和選單開啟時沒有緩慢的動畫，較大的設定群組會逐步顯示。
- **流動光效：** 慢速彗星現在等速滑動，不再一頓一頓。
- **清單：** 所有執行中的遊戲都顯示為綠色。點一下空白處會取消選取；清單變短或變長時，選取項目仍停留在原本的遊戲上。按 Enter 開啟選取的遊戲，遊戲選單會提示缺少授權，複製 AppID 後會有確認訊息。
- **Tests:** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### 改進 – 先顯示視窗，其餘隨後
- **啟動後視窗不再卡住：** 以前每次啟動都會建立看不見的設定頁面，在讀取遊戲庫期間一直卡住視窗。現在只在開啟該頁面時才建立。在讀取遊戲庫需 8 秒的測試中，最長卡頓從 8 秒降到半秒（Linux）。
- **依序進行：** 先處理執行中的遊戲和總覽，Steam 登入、Steam 目錄和個人檔案檢查隨後逐一進行。遊戲庫也不再為更新登入的隱形瀏覽器等待最多 20 秒。在一般設定中可以選擇 *全部同時載入* 並調整間隔。
- **已修正 – 更新前一刻的啟動會遺失：** 如果按下開始後，遊戲庫仍在讀取時程式因更新而重新啟動，新版本並不知道這件事。現在由新版本啟動遊戲。更新後遊戲庫也只讀取一次，而不是兩次。
- **修正 – 關閉的視窗現在真正結束:** 在一台電腦上，經典視窗的程式關閉後仍隱形殘留，數小時佔著 2 GB 保留記憶體。現在它和新視窗一樣，儲存後立即結束。
- **Tests:** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### 改進 – 記憶體降到四分之一
- **記憶體大幅減少：** 使用整個 Steam 目錄（317,000 個應用程式）時，視窗原本佔用 1,393 MB，現在是 331 MB（在 Linux 上測量）。
- **由你決定：** 「快取與 Steam 目錄」下有*自動*、*全部放在記憶體中*和*僅使用中的部分*（同一測試中為 210 MB）。*自動*在記憶體達到 24 GB 時保留全部；這個界限和保留的應用程式數都可以設定。選擇*僅使用中的部分*時，帶篩選的商店搜尋需要幾秒。
- **遊戲處理程序更輕：** 每個遊戲的小處理程序不再載入設定。同時執行 32 個遊戲時很可觀。
- **Tests:** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### 修正
- **新視窗與伺服器模式：** 對執行中的伺服器模式選擇「是」來結束時，以前只顯示已結束，實際並未結束。現在會真正結束。

## [2.0.1] – 2026-12-23

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### 修正 – Qt
- **新視窗（Qt）卡住的次數大幅減少：** 視窗繪製時，背景工作會讓路。
- **Tests:** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### 新增 – 年度回顧
- **你電腦的人事檔案:** 統計頁面上的 *年度回顧* 按鈕會開啟一份五頁的檔案：打卡單、班次、任務、表揚、推薦信。每一頁都可以儲存為圖片。
- **只呈現有憑有據的內容:** 只統計已記錄的執行和 Steam 的成就解鎖時間，不做任何估算，並註明資料從哪一天開始。首次啟動時，會從程式自己的記錄檔讀取更早的執行。如果有多個 Steam 帳戶則略過，因為記錄檔沒有寫明執行屬於誰。
- **六個選項:** 例如清單中的遊戲數量、隱藏遊戲名稱，或以平實的句子取代幽默。
- **Tests:** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### 修正 – 快取清單
- 在快取清單中點擊標籤名稱或工作坊名稱時，會重新顯示該快取的用途，而不是一片空白。
- **Tests:** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### 修正 – 視窗留在原來的螢幕上
- **最小化時更新之後：** 小視窗之後可能會在主螢幕上開啟。現在會先放回原位，再最小化。
- **移動或隱藏：** 用 Win + Shift + 方向鍵移到另一個螢幕的最大化視窗，下次會在那裡開啟；隱藏到時鐘旁邊的視窗也會保留最後的位置。
- **Tests:** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### 修正 – 遊戲時間只計算一次
- **停止或暫停之後：** 執行時間不再疊加到 Steam 已經更新的時數上。以前，這類遊戲會被當作已完成，在下次啟動時被略過，直到重新啟動程式。
- **Tests:** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### 變更 – 整齊的新視窗，支援縮放
- **每項功能都有自己的選單項目：** 遊戲時長、成就和 *免費包* 現在並列顯示，歸類在「掛機」「遊戲」和「結果」下。選單會顯示名稱以及正在執行的遊戲數量。
- **切換真正生效：** 點擊成就後，即使程式忙碌，也不再停留在舊的遊戲時長清單。搜尋欄重新對齊到各自的欄位上方。
- **縮放：** 用搜尋欄旁的按鈕、Ctrl + 滑鼠滾輪或 Ctrl + 和 Ctrl − 放大或縮小清單（70–250 %）。整個視窗也可以放大（80–200 %，重新啟動後生效）。
- **像 Windows 一樣的設定：** 緊湊、置中，分為五個區域，不再橫跨整個螢幕。更新有了自己的頁面。
- **Tests:** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### 新增 – 每個遊戲清單都有列號
- **最左側的數字:** *遊戲時長* 和 *成就* 清單現在也會像 Free Packages 一樣為列計數：簡單的數字，捲動時可看出自己在清單中的位置。每次更換排序、分頁或搜尋後，都會重新從 1 開始。
- **僅供參考:** 數字不會排序任何內容，順序仍由選單決定。點擊「#」不會有任何變化，Free Packages 中它上方那個沒有用處的搜尋欄也已移除。
- **可以關閉:** 兩個視窗的設定中都有新選項，以 `row_numbers` 儲存在 `config.json` 中。
- **Tests:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

- **Tests:** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### 修正 – 新視窗流暢並能顯示清單
- **篩選重新顯示遊戲：** 成就中的*未完成*、*已完成*等篩選點擊後一直是空的。*Free Packages*、儲存空間管理和市集也有同樣的錯誤。現在切換只需百分之幾秒。
- **捲動重新實作：** 只有一個滑動動作，立即跟隨滾輪，程式忙碌時也不會變長。觸控板和自由旋轉的滾輪同樣平滑。每列只繪製一次，之後只移動。
- **圖片提前就緒：** 啟動後，整個收藏庫已儲存的圖片會讀入記憶體。缺少的圖片在背景從 Steam 取得。
- **遊戲時間與成就立即切換，** 遊戲失敗後 Steam 回應緩慢也不再拖住視窗。
- **可調整：** 滑動手感、已繪製的列、預讀、預先取得和圖片記憶體（`config.json` 中的 `qt_scroll_style`、`qt_row_cache`、`qt_pic_*`）。
- **Tests:** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### 修正 – 小視窗
- **新視窗：** 視窗較窄時，按鈕列會延續到第二行，篩選面板會收起，遊戲名稱保持可讀，不再縮成三個字母。
- **經典視窗：** 底部狀態列和 SteamDB 匯入的按鈕曾被擠出畫面，現在重新可見。按鈕列會延續到第二行，視窗較矮時 *Free Packages* 的篩選會收成一行（點擊標題即可展開）。
- **命令列和伺服器：** 載入收藏庫時更改的家庭和目標設定也會生效。
- **Tests:** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### 變更 – 新視窗 (Qt)
- **流暢且現代：** 程式現在以新視窗開啟。清單捲動流暢並停在整列上，在 Windows、macOS 和 Linux 上外觀一致。所有頁面和所有選項都已移轉。
- **設計與環繞光：** 可選現成設計或自訂顏色，還有彩色光環繞視窗、卡片或表格。一切皆可調整，也可關閉。
- **無圖形覆蓋層：** 視窗繪製不使用 Direct3D 和 OpenGL，因此 MSI Afterburner 和 RivaTuner 不會出現在其中。
- **經典視窗暫時保留：** 左下角的「經典視窗」會以該視窗重新啟動程式，其設定中的「新視窗 (Qt)」可切換回來。執行中的遊戲會繼續執行。
- **須知：** 由於附帶 Qt，下載檔案較大。在新視窗無法開啟的系統上（例如 14 之前的 macOS），會自動開啟經典視窗。
- **修正 – 暫停之後：** 當程式因您正在玩遊戲、其他裝置正在使用或排程要求而暫停時，被暫停的遊戲在重新啟動後會立即結束並退出本次執行。現在它們會繼續執行。
- **Tests:** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### 修正 – 更新後重新啟動
- **視窗立即可用：** 商店目錄和價格清單在背景讀取。以前啟動後程式可能會顯示約十秒「沒有回應」。
- **執行中的遊戲不再顯示為已停止：** 在新版本接管之前，程式會顯示正在接管。在此期間*開始*保持鎖定，避免同一遊戲執行兩次。
- **正確的螢幕：** 最大化的視窗會在原來的螢幕上開啟，而不是主螢幕。
- **Tests:** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### 新增 – 命令列與伺服器模式
- **輸入代替點選：** `steam-idle status`、`start`、`stop`、`list`、`log`、`config` 等命令可控制正在執行的程式，並為指令碼提供 `--json` 和結束代碼。
- **伺服器模式：** `steam-idle serve` 完全無視窗執行，設定、排程、暫停、手機遙控和 AI 存取都相同。它會等待 Steam，Steam 不在時暫停，並能乾淨地結束。
- **Docker 映像檔：** `ghcr.io/rheinwolf/steam-idle-automation:server` 含 Steam 和用於登入的瀏覽器視窗。登入由你自己完成。容器內的登入和掛機尚未用真實帳戶測試。
- **可調整：** 新設定群組 *命令列與伺服器模式*（`config.json` 中的 `cli_*`、`server_*`）。成就每次都需要 `--yes`。
- **Tests:** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### 修正 – 滑鼠滾輪同時捲動兩個視窗
- **只捲動滑鼠下方的視窗：** 開啟 *設定* 分頁時，在第二個視窗（存檔、成就、清單或任何對話方塊）中轉動滾輪，後方的設定頁面也會跟著捲動。原因是設定頁面接收了整個程式的所有滾輪事件。現在只有滑鼠位於頁面上方時才會捲動；頁面內仍可捲動的文字方塊或清單會自己使用滾輪，下拉清單或數字欄位變更數值時也不再移動頁面。
- **Tests:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### 已修正 – 按下「檢查更新」時視窗凍結
- **不再凍結：** 當 Windows 不允許程式寫入自己的資料夾時（通常是為所有使用者安裝在 Program Files 中），一旦找到新版本，*檢查更新*（以及每 6 小時的自動檢查）就會讓整個視窗凍結。遊戲會在背景繼續執行，直到程式被關閉。原因是內建更新程式的寫入測試：Windows 回答「存取被拒」，而 Python 的暫存檔函式把它當成「名稱已被使用」，接著嘗試下一個名稱——最多約二十億次。現在測試只寫一個試探檔案並立即回答。
- **1.3.8–1.4.3 使用者注意：** 請用發布頁面上的 `…-Windows-Setup.exe` 安裝一次 1.4.4；舊版本的更新視窗仍會凍結。
- **測試:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

## [1.4.1] – 2026-12-21

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### 新增 – 程式支援 17 種語言
- **15 種新語言：** 法語、西班牙語、義大利語、葡萄牙語（巴西）、荷蘭語、波蘭語、俄語、烏克蘭語、土耳其語、日語、中文（簡體）、中文（繁體）、韓語、阿拉伯語和印地語加入英語和德語之列——程式約 1,530 條文字全部翻譯，預留位置保持一致（有測試逐條檢查）。
- **跟隨系統語言：** *設定 → 語言* 預設為 *Auto / System*（建議）。程式會使用 Windows 的顯示語言（macOS/Linux 上為系統地區設定），如果該語言不在 17 種之內則使用英語。也可以手動選擇任何語言；`config.json` 中儲存為 `language`（留空 = 自動）。變更在重新啟動後生效，程式會提示。
- **數字和 Steam 文字相符：** 寫作 1,5 的語言使用小數逗號，Steam 頁面和成就名稱依所選語言取得（Steam 沒有印地語，因此印地語使用英語）。
- 由於 Tkinter 沒有由右至左的版面，阿拉伯語由左至右顯示。Flutter 程式仍只支援英語和德語。
- **Tests:** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。

## [1.3.1] – 2026-12-21

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **Tests:** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **測試：** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

沒有個別的變更 – 請看[共同更新日誌](CHANGELOG.md)。
- **測試：** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### 新增 – 快取整個 Steam 目錄，快取放在獨立資料夾
- **整個 Steam 目錄（選用，預設關閉）：** *設定 → 快取整個 Steam 目錄* 會載入 **Steam 上所有應用程式** 的清單與成就數量（Web API 金鑰 + SteamID64），並對每個有成就的遊戲進行 Steam 個人檔案檢查（「Steam is learning about this game」）——優先檢查你自己的遊戲。新遊戲到來時就已經是已知的。依 0 到 ∞ 排序儲存在 `steam_catalog.json`。
- **更新或重建：** *更新目錄* 只查詢新增與變更的應用程式（每天也會自動執行一次）；*重建目錄 …* 在確認後刪除 `steam_catalog.json` 與 `profile_features_cache.json` 並從零開始。第一次完整的個人檔案檢查在背景大約需要兩天（每 2.5 秒一個商店頁面），之後只新增新遊戲。
- **Free Packages** 重複使用目錄中的成就數量，不再向 Steam 查詢。
- **快取資料夾：** 所有快取現在都放在獨立資料夾，與設定和進度分開——預設 `<資料資料夾>\cache`，可在設定中選擇任何其他資料夾。現有快取只會搬移一次，不會覆寫也不會重新下載；更新永遠不會動到它們。兩個程式使用同一個資料夾（`config.json` 鍵 `cache_dir`）。
- **測試：** Python +6（`tests/test_catalog.py`），Flutter +4（`test/catalog_test.dart`）

## [1.1.8] – 2026-12-20

### 新增 – 原生 Windows ARM64 下載
- **Windows ARM64：** 適用於 ARM 筆電（如 Snapdragon X）的新下載：`…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`。視窗以原生 ARM64 程式碼執行，而不是在 Windows 的 x64 模擬中。
- **Steam 部分仍為 x64：** Valve 只提供 x64 版的 Steam 函式庫（`steam_api64.dll`），ARM64 程式無法載入它。因此每個遊戲的小型工作程序仍是 x64，在 Windows 的模擬中執行，就像 ARM 筆電上的 Steam 本身一樣。它以 `steam_worker_x64.exe` 的形式包含在 ARM64 下載中。
- **更新維持 ARM64：** ARM64 版只會更新為 ARM64 檔案，x64 版永遠不會選用它們。
- **Tests:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), CI builds both programs on a real Windows ARM64 machine

## [1.1.7] – 2026-12-20

### 變更 – 每個 JSON 檔案都易讀且已排序
- **依 A 到 Z、0 到無限排序:** 程式寫入的每個資料檔（設定、已完成遊戲清單、Steam 個人檔案檢查、商店快取、價格……）現在都依閱讀順序列出項目：名稱依字母順序，AppID 依數值大小（9 在 10 之前，10 在 100 之前）。新檢查的遊戲會插入到它的位置，而不是附加在最後。
- **處處易讀:** 所有 JSON 檔案現在都使用每行一個項目的易讀格式，不再有無止盡的一整行。記錄檔維持不變。
- **有意義的順序保持不變:** 順序有意義的清單（收藏分類規則、搜尋順序、時間軸）保持原有順序。AppID 清單（排除清單、額外 AppID、暫停例外）會排序後儲存。
- **兩個應用程式完全一致:** Python 版與 Flutter 版寫出完全相同的檔案。現有檔案會在下次儲存時排序。
- **Tests:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` extended

## [1.1.6] – 2026-12-20

### 新增 – 每次釋出都有套件
- **每次釋出都有套件：** *Record a deployment* 工作流程現在還會檢查該版本在 ghcr.io 上是否有套件。如果缺少，就從該版本的標籤建置一次並發布。只有 0.0.3 缺少，其他所有版本都已有套件。
- **每次釋出都有部署：** 從 0.0.3 到 1.1.4 的全部 111 次釋出現已記錄為 GitHub 部署，並連結到各自的釋出頁面。
- **Tests:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### 變更 – Windows .exe 不再被 Microsoft Defender 誤認為惡意軟體
- **自建開機載入程式：** Microsoft Defender 的機器學習把 v1.1.4 可攜版當成了「木馬」——這是誤報。原因是現成的 PyInstaller 開機載入程式（.exe 開頭的小型解包器），成千上萬的惡意軟體與它逐位元組相同。現在每個版本都從原始碼編譯自己的開機載入程式，若現成的又混進來，檢查會阻止發布。
- **檔案資訊：** 每個 Windows .exe 現在都寫明發行者（Rheinwolf）、產品、版本與著作權（按右鍵 → *內容* → *詳細資料*）。
- **常見問題：** Defender 或其他防毒軟體警告時該怎麼辦。
- **Tests:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### 新增 – 完整路線圖，每次發布都成為部署
- **路線圖重新完整：** README 中的路線圖（英文和全部 16 種翻譯）重新列出從 0.0.2 到 1.1.4 的每個已發布版本。新的測試確保沒有對應列的版本無法發布。
- **部署：** 每次完成的發布現在都會在所有檔案上傳後，作為附有發布頁面連結的 GitHub 部署（環境 *release*）記錄下來。舊版本可以用新的 *Record a deployment* 工作流程補記。
- **Tests:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### 新增 – Steam 個人檔案檢查：在設定中說明 + 重新開始
- **設定中顯示檢查進度：** 在 *像 Steam 個人檔案一樣* 下方，一行即時文字顯示進度（例如 *已檢查 2,600 款遊戲中的 1,514 款 – 進行中，最多約剩 45 分鐘*；完成後：多少款計入、多少款被 Steam 排除、多少款沒有商店頁面），並簡單說明為什麼數字一開始是估計值、隨每款遊戲逐漸精確。
- **重新開始檢查 …**（會先詢問）會徹底刪除 `profile_features_cache.json` 及其備份，並重新檢查所有遊戲——適用於數字看起來不對或檢查因錯誤中斷時。仍在進行的檢查會停止，且無法寫回舊檔案。
- **修正 – Steam 個人檔案數字偏高：**「超過 100 個成就」與「Steam 交換卡片」這兩條捷徑曾被當作「計入個人檔案」，這對舊遊戲是錯的（「18+」：5,000 個成就，「Deuterium Wars」：有卡片，兩者皆被 Steam 排除）。現在會讀取每款遊戲的商店頁面；舊快取會一次性捨棄「計入」的結果並重新檢查。
- **測試：** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### 新增 – 在時鐘旁繼續執行 + 記住視窗位置
- **X 的作用：** *設定 → 附加 → 視窗 X 按鈕*：每次詢問、在時鐘旁繼續執行或結束。詢問對話框有 *記住我的選擇*。
- **時鐘旁的圖示（通知區域）：** 左鍵 = 應用程式配色的小概覽（遊戲時間、成就、Free Packages 的狀態、進度列、數字和剩餘時間），按兩下 = 開啟視窗，右鍵 = 選單，包含狀態、*開啟視窗*、開始/停止遊戲時間和成就以及 *結束*。提示顯示一行摘要。可選：最小化按鈕也隱藏到那裡。直接與 Windows 溝通，無需額外套件。
- **記住視窗位置：** 螢幕、位置、大小以及最大化/全螢幕（**F11**）會在下次啟動時還原。若該螢幕不在，視窗會在主螢幕開啟，而不是跑到畫面外。
- **自動啟動 *最小化*** 在使用圖示時會進入時鐘旁。
- **測試：** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### 修正 – 新版 Claude Desktop 下的 *連接 Claude Desktop*
- **重新寫入正確的檔案：** 新版 Claude Desktop 把資料搬到了 `%LOCALAPPDATA%\Claude-Data\claude_<id>\`。按鈕仍寫入舊資料夾，那裡只剩一張「已搬走」的便條，所以 Claude 一直看不到本程式。現在它會（直接或透過便條）找到新資料夾並寫入那裡；搬家之後不再改動舊資料夾。
- **「已連接」名副其實：** Claude 不再讀取的資料夾裡的舊項目不再算作已連接。
- 🔒 仍然只處理名為 `claude_desktop_config.json` 的檔案，位於 `Claude` 資料夾或 `Claude-Data` 下的 `claude_<id>` 資料夾中。便條中只取資料夾名稱，絕不取路徑。
- **測試：** +8（`tests/test_mcp.py`）。

## [1.1.0] – 2026-12-20

### 新增 – AI 助理（MCP）
- **AI 助理（MCP）:** 本程式使用 **MCP**（Model Context Protocol），這是 Claude、ChatGPT/Codex、Gemini CLI、Cursor、VS Code、Windsurf、LM Studio 等眾多應用程式都能理解的開放標準。一個介面適用所有 AI——沒有哪個需要專屬介面。
- *設定 → AI 助理（MCP）→ 允許 AI 助理。* 點擊 **連接 Claude Desktop**——或點 **其他 AI 應用程式…**，選擇你的應用程式並複製顯示的文字。
- **隨時可用（唯讀）：** 三種模式的狀態與剩餘時間 · 依名稱、狀態、進度、時數或未解鎖成就搜尋大型清單（數千款遊戲）· 清單統計 · 在所有清單中尋找某款遊戲 · 記錄（已過濾機密）· 事件（執行結束、達到目標、新增遊戲包）· 17 種語言的本手冊。
- **僅在 *允許控制* 時：** 啟動/停止遊戲時數、成就與 Free Packages · 重新載入收藏庫 · 同時執行的遊戲數 · 啟動/停止單一遊戲。成就還需要你在聊天中說 *可以*：AI 必須先詢問。
- 🔒 **只監聽 127.0.0.1**——你的網路和網際網路上的任何東西都連不到它。 需要**專屬金鑰**（不是手機配對碼）。輸錯 10 次鎖定一分鐘。*新金鑰* 會中斷使用 URL 的應用程式；透過 `--mcp` 連接的應用程式會自動讀取金鑰。 絕不洩漏 Steam Web API 金鑰、登入 Cookie、手機配對碼或其密鑰。記錄行會被過濾。
- **Tests:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### 新增 – 依 Steam 個人檔案的方式統計成就
- **兩種統計，皆可單獨開關：** *整個收藏庫* 統計你擁有的每款遊戲的每個成就（與以前相同）。*與 Steam 個人檔案一致* 會排除商店頁面顯示「Steam is learning about this game」的遊戲——Steam 不會把它們計入個人檔案的成就數與已完成遊戲數，這就是個人檔案顯示較少的原因。兩個開關都在設定中 *自然解鎖* 旁邊；*為什麼有兩個數字？* 有詳細說明。
- **應用程式如何判斷：** 成就超過 100 個或有 Steam 交換卡片的遊戲一律計入；否則讀取一次商店頁面（每 2 秒一頁，避免被 Steam 封鎖），結果記錄在 `profile_features_cache.json`（兩個程式共用）。
- **測試：** 新增 9 個測試（`test_profile_features.py`），共 579 個。

## [1.0.8] – 2026-12-20

### 新增 – 組合目標：付費遊戲依價格，其餘依遊戲時數
- **新目標模式「組合」：** 有價格的遊戲執行到每小時價格目標（例如 0.00 €/小時），免費遊戲、免費授權、應用程式、工具和沒有價格的遊戲執行到固定目標時數——兩者在同一次執行中完成。
- **安全啟動：** 價格載入期間不會啟動任何項目；目標時數為 0 時只執行有價格的遊戲。
- **執行中變更目標：** 在 Playtime 執行時切換固定時數、無限、每小時價格和組合（或修改時數或 €/小時 目標）現在會先詢問確認。確認後佇列會重建，剩餘時間有變化的執行中遊戲會立即以新的剩餘時間重新啟動——已執行的時間照樣計入。
- **測試：** 新增 6 個測試（`test_price_target.py`, `test_live_retarget.py`），共 570 個。

## [1.0.7] – 2026-12-20

### 新增 – 三種模式的總剩餘時間
- **一切只看一個完成時間：**概覽頂部新增的「總剩餘時間（所有模式）」橫條會告訴你，要多久 Free Packages 才能領取完所有內容、所有成就解鎖完畢、每個遊戲達到目標時數。各模式同時執行，所以它不是三個 ETA 的總和，而是最慢的模式完成的時刻——也就是日期旁標出的*瓶頸*。
- **刻意按並行計算：**領取到的遊戲依實測的 Free Packages 速度到達，有成就的遊戲先解鎖再掛機，成就和遊戲時數各自保留上限並共用 Steam 的 32 個位置。你的日常作息把執行時間換算成真實日期。沒有任何模式執行時，它會預覽已勾選的 Free Packages 步驟。滑鼠停留可查看逐步計算過程。
- **測試：**新增 13 個測試（`test_total_eta.py`，與 Flutter 程式共用案例），共 564 個。

## [1.0.6] – 2026-12-20

### 變更 – 設定頁面充分利用大螢幕的寬度
- **最多三欄：** 在寬視窗中（約 2100 px 起，例如全螢幕的 32 吋顯示器），設定分頁會把各群組排成三欄，約 1300 px 起為兩欄，更窄時仍像以前一樣為一欄。每個群組所在的欄位是固定的，不會跳來跳去。
- **列會換行而不是被截斷：** 在較窄的欄中放不下的按鈕和輸入框會接到下一行，較長的提示文字也會依欄寬換行。
- **測試：** 新增 3 項測試（`test_settings_layout.py`），共 551 項。

## [1.0.5] – 2026-12-19

### 修正 – 明明已登入卻顯示「工作階段已過期」
- **不再誤報「工作階段已過期」:** 幾分鐘內領取約 30 個後,Steam 會把後續請求轉到登入頁,但登入本身沒有問題(每次檢查都顯示*已登入*)。程式誤以為工作階段過期,一再續期,最後要求新的 Cookie。現在它會先檢查登入:已登入卻被轉到登入頁 = Steam 的啟用上限,於是開始正常冷卻,工作階段保持不動。

### 變更 – Free Packages 只負責領取套件
- **取消自動流程:** Free Packages 的*開始*現在只領取套件——保留冷卻,以及(若開啟)冷卻後自動領取下一批的連續循環。*重新載入收藏庫*、*解鎖成就*、*掛機時數*這幾個開關已移除:成就和遊戲時數在各自的分頁裡單獨啟動,Free Packages 不再接手。舊設定會自動關閉。
- **測試:** 新增 7 個測試（`test_login_redirect_limit.py`, `test_claim_only.py`），共 548 個。

## [1.0.4] – 2026-12-19

### 修正 – 每個發行版本只包含它自己的版本
- **發行建置正確的提交：** 發行的每個建置步驟現在都會準確取得觸發它的那個提交。以前它會使用開始時 `main` 所指向的內容，因此建置期間合併的拉取請求可能以上一個版本號發行，或者某個版本被跳過（v1.0.0 因此沒有下載檔案）。
- **測試：** 新增 3 個測試（`test_release_workflow.py`），共 541 個。

## [1.0.3] – 2026-12-19

### 修正 – 依清單顯示的順序加入套件
- **先領可見的最上面:** 在「商店搜尋:最新」且清單依成就數排序時,程式領取的是最新的遊戲(往往成就數未知,因此在清單很下面),而清單頂端一動也不動。現在嚴格依清單顯示的順序領取:最上面的遊戲會被檢查、加入並離開「待處理」,下一個隨即往上補。
- **測試:** 新增 3 個測試（`test_claim_follows_view.py`），共 538 個。

## [1.0.2] – 2026-12-19

### 修正 – 防當機儲存，兩個程式可同時使用
- **不再遺失或寫壞檔案：** 每個資料檔（設定、已完成遊戲、免費套件紀錄、快取、手機遙控憑證……）都會先寫入名稱唯一的暫存檔，檢查後才取代。當機、停電或磁碟已滿都會保留之前的版本。
- **自動修復：** 上一個完好的版本保留為 `<檔案>.bak`。啟動時損壞的檔案會從中復原，損壞的檔案保留為 `<檔案>.corrupt`，程式會通知你。
- **Python 與 Flutter 同時執行：** 儲存時只寫入你修改過的設定，並保留另一個程式在此期間的變更（同一設定以較晚的儲存為準）；已完成遊戲清單會合併。
- **儲存失敗會提示：** 磁碟已滿或沒有寫入權限時，現在會顯示明確的提示，而不是悄悄失敗。
- **記錄中隱藏更多機密：** 手機遙控的權杖和配對碼以及 IsThereAnyDeal 金鑰也會被遮蔽。
- **測試通過才發行：** 只有全部 Python 與 Flutter 測試通過後才會建置發行版本。
- **文件：** 已在全部 17 種語言中修正 README 的簡介、橫幅與標題；wiki 頁面「資料與隱私」說明了安全儲存。
- **測試：** 新增 35 個測試（安全儲存、透過共用測試資料與 Flutter 程式的設定相容性、介面文字、安裝程式 AppId），共 535 個。

## [1.0.1] – 2026-12-19

### 變更 – Design Alpha：以已複製檔案清單取代旋轉動畫
- **Design Alpha 安裝程式 – 即時檔案清單：** 在安裝頁面上，Design Alpha 安裝程式現在會在自動捲動的清單中顯示剛剛複製的每個檔案，並附上計數（*已複製 123 個檔案*）。旋轉的彗星已移除。一般安裝程式不變。
- **測試：** 已更新安裝程式測試，共 500 個。

## [1.0.0] – 2026-12-19

### 修正 – 搶先體驗沒被辨識,錯誤的冷卻
- **現在能辨識搶先體驗:** 0.9.8 對 Idle Medieval Tavern 仍顯示「沒有免費 SubID」。原因:每個 Steam 商店頁面都帶有一條提到購買框的樣式規則,即使頁面根本沒有購買框,檢查也把它當成了購買框。現在只認真正的購買框,所以清單顯示 *沒有購買選項的搶先體驗 – 不再賣給新玩家*。當 `/api/appdetails` 對某個應用程式一無所知(已下架的遊戲)時,也會讀取商店頁面本身,而不是顯示「你的帳號沒有商店頁面」。
- **封閉測試:** Gridiron、NightSpawn 等頁面只提供 *申請存取* – 清單現在顯示 *封閉測試 – 只能透過商店頁面上的「申請存取」*。
- **上限由 Steam 決定,而不是我們的計數器:** 內建計數器(約每 90 分鐘 30 個)只是估算 Steam 的上限;手動新增和另一個應用程式會讓它跑在前面(它顯示 32/30,而手動新增仍然可以)。當它顯示「已滿」時,仍會嘗試下一個套件:如果 Steam 接受,此後由 Steam 決定,直到它自己回報達到上限——那時才開始冷卻。
- **測試:** 新增 8 個測試（`test_store_page_reason_real.py`），共 500 個。

## [0.9.9] – 2026-12-19

### 變更 – 更聰明的安裝程式，可選新外觀
- **先關閉正在執行的程式：** 安裝前，Windows 安裝程式會檢查程式是否正從其安裝資料夾執行，並詢問是否關閉。它先溫和地關閉（就像點選 X，讓掛機乾淨地停止），6 秒後仍在執行則強制關閉。其他位置的可攜版會繼續執行。
- **更新時的桌面捷徑：** 更新時會顯示核取方塊 *保留桌面捷徑*，如果捷徑在桌面上則已勾選。取消勾選即會刪除捷徑。組合安裝程式對兩個程式都這樣處理。
- **Design Alpha：** 額外的安裝程式 `…-Setup-Design-Alpha.exe`，採用全新深色外觀（背景圖、歡迎頁、淡入效果、安裝時的動畫）。安裝的程式完全相同。
- **測試：** 新增 5 個安裝程式測試（`test_combo_installer.py`），共 492 個；Windows 演練現在也會檢查關閉和捷徑。

## [0.9.8] – 2026-12-19

### 變更 – 每個沒有免費授權的遊戲都有明確原因
- **用明確原因取代「沒有免費 SubID」:** 商店頁面上沒有可新增的內容時,清單現在會說明原因:只是特價或有免費週末的遊戲顯示 *需付費 (17,49€, -75%)*,還有 *沒有購買選項的搶先體驗 – 不再賣給新玩家*、*已下架*、*尚未發售 (即將推出)*、*只能透過 Steam 用戶端免費遊玩* 或 *商店頁面沒有購買選項 – 已移除或在你的地區不販售*。付費遊戲歸入 *需付費* 組,一週後重新檢查。 先前已略過的項目保留舊文字,直到你使用 *重試已略過*。
- **測試:** 新增 10 個測試（`test_no_free_sub_reason.py`），共 487 個。

## [0.9.7] – 2026-12-19

### 修正 – 搜尋時的計數,視窗在正確的螢幕上開啟
- **搜尋時的計數:** 在所有頁面載入完之前,*已載入 / 總數* 用 *~* 標出 Steam 的總數(Steam 只是估算),*未完成* 只計算已經載入的遊戲——和 *未完成* 分頁的數字一樣,例如 *10,530 未完成 · ~13,104 尚未載入*。以前尚未載入的遊戲也算作未完成(23,634 而不是 10,530)。進度列顯示 *已載入: 11,600 / ~24,704*。
- **視窗在正確的螢幕上開啟:** 額外視窗(重新載入對話框、歷史、授權清理 …)和訊息框會在程式視窗中央、同一個螢幕上開啟。以前 Windows 把它們放在主螢幕左上角——程式在第二個螢幕上全螢幕時,看起來就像當機了。
- **測試:** 新增 8 個測試（`test_dialog_place_and_counts.py`），共 477 個。

## [0.9.6] – 2026-12-19

### 變更 – 重試受保護的成就
- **按鈕換了位置:** *重試受保護的* 不再夾在成就分頁中間,看起來像多了一個分頁。它現在只在 *已檢查 – 受保護* 分頁中出現,隔開一點且不帶數字:*🔁 重試 ▾* 會開啟一個選單,其中有 *所有受保護的遊戲 (n)*。單一遊戲可以按右鍵 › *🔁 重試這個受保護的遊戲* 送回 *未完成*。
- **測試:** 新增 4 個測試（`test_retry_protected_menu.py`），共 469 個。

## [0.9.5] – 2026-12-19

### 變更 – Free Packages 快取變得易讀
- **易讀的快取檔案:** `free_cache.json`(Free Packages 搜尋)和 `appdetails_cache.json`(價格、本體遊戲)現在儲存為整齊的清單:有縮排,每行一筆,而不是一整行沒完沒了。可以用任何文字編輯器開啟並向下捲動。現有檔案會在下次儲存時(任何搜尋或 *🔄 重新載入*)變得易讀。程式兩種格式都能讀取。
- **測試:** 新增 3 個測試（`test_readable_json.py`），共 465 個。

## [0.9.4] – 2026-12-19

### 新增 – 重試受保護成就、真正重新載入 Free Packages、列醒目提示
- **重試受保護:** 成就分頁新增按鈕 *🔁 重試受保護 (n)*，與 Free Packages 中的 *重試已略過* 相同。它把 *已檢查 – 受保護* 中的每個遊戲送回 *未完成*，下一次成就執行會依照 Steam 目前的清單重新檢查。Steam 標為受保護（僅伺服器）的成就仍然沒有任何工具能解鎖——重試只在遊戲更新過或之前出錯時有用。
- **🔄 重新載入真正從零開始:** 一個小對話方塊會詢問要清除什麼：搜尋快取（清單、總數、成就數）、應用程式詳細資料快取（價格、本體遊戲）、自動略過的項目（需付費、缺少本體遊戲、沒有免費套件 …），以及可選的你自己手動略過的項目。選擇會被記住。已新增的遊戲始終保留。在搜尋整個商店時，計數器從 0 重新增加。而 *⚡ 全部載入* 則保留一切，只從上次搜尋停下的地方繼續。
- **醒目提示會消失:** 在清單之外任意位置（上方、按鈕、另一個清單）或清單空白處點擊，現在會取消醒目提示的列。從右鍵選單中選擇項目時會保留。
- **更新錯誤重新顯示:** 下載更新失敗時，視窗會顯示錯誤訊息，而不是悄悄當掉。
- **測試:** 新增 12 個測試（`test_retry_protected_reload.py`），共 462 個。

## [0.9.3] – 2026-12-19

### 修正 – Free Packages：免費本體、付費遊戲、重試按鈕
- **先領取免費本體：** 當 DLC 需要的本體遊戲本身免費（免費遊玩或 -100 % 限時贈送）時，程式會先加入本體，再加入 DLC，而不是永久略過該 DLC。部分免費遊戲（如 *Simutrans*）只能在 Steam 用戶端中加入——此時 DLC 會註明，按右鍵 › *在 Steam 中加入本體（用戶端）* 會開啟 Steam 的安裝視窗（直接關閉即可，遊戲會留在收藏庫中）。
- **略過項目會自動恢復：** 等待本體的 DLC 會在你擁有本體後自動回到 *待處理*。
- **不再嘗試付費遊戲：** Steam 的「免費」搜尋也會列出免費週末或試玩中的遊戲（如售價 17,49 € 的 *Battlefield 6*）。現在它們會在尋找授權之前就被標為 *需付費* 並略過。
- **修正重試按鈕：** *重試已略過 ▾* 會開啟選單：全部已略過的套件（已擁有與手動略過的除外）或某一類略過原因，皆顯示數量。以前它只恢復「被拒絕」的套件，看起來像沒反應。「需付費」的項目一週後重新檢查。
- **測試：** 新增 13 個測試（`test_free_base_and_paid.py`）。

## [0.9.2] – 2026-12-19

### 修正 – 缺少本體遊戲的 DLC 與模組
- **正確辨識本體遊戲：** 現在也會檢查社群模組（例如 *Turok 2: Rok Match*）——Steam 商店資料沒有為它們列出本體遊戲，因此程式從商店頁面讀取。當 Steam 的 app-details 服務忙碌時（每 5 分鐘約 200 次請求），改為查詢商店頁面，DLC 不會再漏網。
- **空的 HTTP 500 不再被當作「可能的冷卻」：** Steam 會用空的 HTTP 500 拒絕缺少本體遊戲的 DLC。程式現在會立即檢查商店；若缺少本體遊戲，該套件會被永久略過（*needs the base game … – Steam refused the claim*），且不計入冷卻判斷。如果 Steam 回傳了自己的提示語，會原樣顯示。
- **已略過的保持略過：** 點選 *重試所有被拒絕的* 後，已儲存為略過的套件不會再帶著舊的 *錯誤* 標籤出現在 *待處理* 分頁頂端。手動領取單一套件也使用相同的檢查。
- **測試：** 新增 13 個測試（`test_dlc_base_game.py`），共 437 個。

## [0.9.1] – 2026-12-19

### 新增 – 隨電腦啟動並在重新開機後繼續
- **開機自動啟動：** *設定 › 隨電腦啟動* 會為此版本新增登入項目（Windows 登錄 *Run*、Linux 自動啟動資料夾、macOS LaunchAgent；不需系統管理員權限）。選項：*然後繼續掛機*（開）會等待 Steam 執行再加一段緩衝時間（60 秒，可調），並在重新開機前正在執行時重新啟動遊戲時數和/或成就；*最小化*（開）。停止按鈕會清除記錄（`resume.json`，兩個版本共用）；關閉視窗不會，因此停電或 Windows Update 重新開機不再中斷長時間掛機。
- **測試：** 新增 13 個測試（`test_autostart.py`），共 424 個。

## [0.9.0] – 2026-12-19

### 文件 – 完整 Wiki
- **17 種語言的 12 個 Wiki 頁面：** 安裝、入門、遊戲時間、成就、Free Packages、附加工具、手機遙控、設定參考（每個設定及其預設值）、資料與隱私、常見問題與疑難排解、開發者指南。
- **隨時更新：** 每次修改功能或設定都會在同一個 pull request 中更新 Wiki；新測試（`tests/test_wiki.py`）檢查每個頁面都存在於所有語言中，且 Wiki 連結有效。
- **程式本身沒有任何變化。**

## [0.8.9] – 2026-12-19

### 修正 – 斷網後 Free Packages 會繼續執行
- **不再誤報錯誤:** 斷網時，套件不再被標記為失敗（「store page network error」）。程式發現完全連不上 Steam，會顯示「📡 無網路 0:12:34」並等待。
- **自動繼續:** 每 10–60 秒檢查一次，網路恢復後立即從同一個套件繼續；日誌會記錄何時斷線、何時恢復。斷網不再算作 Steam 拒絕，因此既不會誤觸冷卻，也不會自動跳過正常的套件。
- **商店掃描:** 斷網不再耗盡掃描的重試次數——掃描會暫停，並從中斷處繼續。
- **測試:** 新增 10 個測試（`test_offline_resume.py`），共 406 個。

## [0.8.8] – 2026-12-19

### 文件 – Wiki 暫時撤回
- **發布得太早：** 為了讓 v0.8.9 先發布，v0.8.7 的 Wiki 暫時撤回。它會在 v0.9.0 中完整回歸。
- **程式本身沒有任何變化。**

## [0.8.7] – 2026-12-19

### 文件 – 完整 Wiki
- **17 種語言的 12 個 Wiki 頁面：** 安裝、入門、遊戲時間、成就、Free Packages、附加工具、手機遙控、設定參考（每個設定及其預設值）、資料與隱私、常見問題與疑難排解、開發者指南。
- **隨時更新：** 每次修改功能或設定都會在同一個 pull request 中更新 Wiki；新測試（`tests/test_wiki.py`）檢查每個頁面都存在於所有語言中，且 Wiki 連結有效。
- **程式本身沒有任何變化。**

## [0.8.6] – 2026-12-19

### 文件 – 社群標準和 Wiki
- **社群檔案：** 新的行為準則、貢獻指南、安全政策（如何私下回報漏洞）、無障礙聲明和支援頁面 – 全部提供 17 種語言。
- **GitHub 範本：** 錯誤回報和功能請求表單、私密安全回報連結以及拉取請求檢查清單。
- **Wiki：** 首頁、安裝和常見問題，共 17 種語言；頁面位於 `docs/wiki/`，每次推送都會自動複製到 GitHub Wiki。
- **程式本身沒有任何變化。**

## [0.8.5] – 2026-12-19

### 新增 – 統計儀表板
- **新的「統計」頁面：** 遊戲數量、已玩與從未啟動、總遊戲時數、每款已玩遊戲的平均值與中位數、遊戲時數分佈圖以及你玩最多的遊戲。成就：已解鎖/總數、完美遊戲、已開始的遊戲與平均完成度。
- **像 SteamDB 一樣的帳號價值：** 以原價、現價與史低價（IsThereAnyDeal 金鑰）計算的收藏庫價值、從未玩過的遊戲價值、整體每小時價格、已四捨五入到 0.00 €/小時的遊戲數量，以及兩個清單：最貴的小時與接近 0.00 €/小時的遊戲。「載入價格」無需 API 金鑰即可取得商店價格；自訂價格永遠優先。
- **測試：** 新增 6 個測試（`test_stats_dashboard.py`），共 396 個。

## [0.8.4] – 2026-12-19

### 安全 – 更安全的更新與手機遙控
- **經過驗證的更新：** 內建更新程式只透過 HTTPS 從 GitHub 下載，核對 GitHub 為每個發佈檔案公布的 SHA-256 校驗碼，不相符的檔案會被拒絕——這一切都在安裝程式以系統管理員權限啟動之前完成。下載內容現在放進全新的專用暫存資料夾，檔名也無法再指向資料夾之外。
- **手機遙控：** 錯誤回應不再包含內部錯誤文字（它可能洩露電腦上的資料夾名稱），錯誤代碼嘗試的紀錄也設了上限，大量位址猜測不會塞滿記憶體。
- **已核查程式碼掃描：** GitHub 程式碼掃描（CodeQL）的全部 118 筆結果都已逐一檢視，皆為誤報：所謂「不受控」的路徑來自你自己的設定、環境變數、測試與建置腳本，而且程式一律不經 shell 啟動。唯一值得強化的一處已修正：Linux AppImage 的位置只有在確實指向 `.AppImage` 檔案時才會採用。
- **測試：** 新增 6 個更新下載測試（校驗碼錯誤、外部主機、重新導向、不安全的檔名）。

## [0.8.3] – 2026-12-19

### 新增 – 掛機目標「每小時價格」
- **每款遊戲的新目標：**不再只用一個固定目標時數，每款遊戲可以持續執行，直到每小時價格達到目標（設定 › 目標）。預設 0.00 €：遊戲執行到 價格 ÷ 時數 四捨五入為 0.00 €（低於 0.005 €），例如 0.49 € → 98 小時，1.79 € → 358 小時。可選的上限可避免昂貴遊戲需要數千小時。免費遊戲與沒有價格的遊戲不參與。
- **四種價格來源：**Steam 原價（預設）、含折扣的目前價格、Steam 史低價（IsThereAnyDeal，需要你自己的免費金鑰；沒有則使用原價）或只用你自己的價格。商店價格不需 API 金鑰，並在 `prices_cache.json` 中快取一天。
- **自訂價格：**右鍵點遊戲 › 「填寫我的價格」或匯入 CSV（`AppID;價格` 或 `名稱;價格`）。自訂價格永遠優先，儲存在兩個應用程式共用的 `own_prices.json`。總覽會顯示每款遊戲自己的目標（例如 12.3 / 98）。
- **測試：** 新增 8 個測試（`test_price_target.py`），共 384 個。

## [0.8.2] – 2026-12-19

### 安全 – 憑證改由成熟的函式庫產生
- **不再使用自製密碼學：** 手機遙控的金鑰和憑證現在由 `cryptography` 套件（OpenSSL）產生，不再使用我們自己的橢圓曲線計算。
- **對你沒有任何改變：** 檔案相同，已配對的手機繼續可用，只有本來就該換新憑證時指紋才會改變。
- **從原始碼執行：** `start.bat` / `start.sh` 缺少 `cryptography` 時會自動安裝；沒有它時遙控以不加密方式執行，並在記錄中說明。
- **測試：** 重寫了憑證測試（以 OpenSSL 檢查），共 376 個。

## [0.8.1] – 2026-12-19

### 變更 – 更聰明的剩餘時間估算（ETA）
- **分階段計算 Free Packages：** 估算會把待處理清單分成預計領取和快速略過（從你的執行中學習），起點不再是應用程式自己的計數器設定，而是 Steam 的真實上限：約每 90 分鐘 30 個授權（≈ 每小時 20 個）。之後改用你實測的速度；最近幾天的權重更高。
- **每日節奏：** 程式會學習它實際在哪些時段執行。完成時間現在是真實的日曆日期，而不是「假如電腦從不休眠」。
- **懸停查看說明：** 把滑鼠指向 ETA 卡片即可看到每個階段：待處理套件、預計領取和略過、實測速度、純執行時間、你的節奏以及實際的範圍。
- **遊戲時數與成就：** Free Packages 執行時，卡片也會顯示包含之後還會加入的遊戲在內的時間。成就會從已完成的遊戲學習啟動時間和每個成就的秒數（一個極小的線性模型——一個人工神經元）。
- **共用學習檔案：** 兩個程式讀寫同一個 `eta_stats.json`（版本 2），並保留彼此的資料。
- **測試：** 新增 5 個，共 376 個。

## [0.8.0] – 2026-12-19

### 新增 – 可選的收藏庫整理、更聰明的免費授權清理
- **整理收藏（可選）：**設定中的新按鈕會依你勾選的規則額外建立 Steam 收藏：商店主類型、遊戲時數（從未 / 不到 1 小時 / 1–10 小時 / 超過 10 小時）、已安裝在本機、免費授權 / 應用程式、成就 100 %。預設不做任何事。你自己的收藏和排序絕不會被更動：應用程式只寫入和刪除它自己建立的收藏（以名稱前綴標示）。Steam 必須關閉，每次寫入前都會先備份，「還原備份」可復原。
- **免費授權清理能辨識套件內容：**新增從 Steam 商店讀取並快取 30 天的「類型」（遊戲、試玩版、DLC、軟體、其他）與「成就」欄位，也可依類型篩選，例如只看「試玩版」。
- **有成就的遊戲受保護：**「保護有成就的遊戲」預設開啟。這類授權會變灰、無法勾選，刪除時會被略過：有成就的免費遊戲保留，試玩版可以刪掉。
- **測試：** 新增 12 個測試（`test_collections_tidy.py, test_license_cleanup.py`），共 371 個。

## [0.7.9] – 2026-12-19

### 修正 – 執行中遊戲的時數顯示過高
- **執行中遊戲的時數:** 遊戲掛機時,總覽會把整段執行時間加到 Steam 的數字上。但收藏庫每隔幾分鐘就會重新載入,而 Steam 的數字已經包含部分執行時間——於是被重複計算。例如某個遊戲顯示 30.8 / 26 小時,實際只有 25.9 小時,看起來像是目標停止沒有生效。停止本身一直是正確的(每個遊戲只執行到目標 + 6 分鐘)。現在清單顯示 *開始時的時數 + 已執行時間*(只有 Steam 的數字較高時才採用)。
- **測試:** 新增 3 個測試(`test_live_hours.py`),共 348 個。

## [0.7.8] – 2026-12-19

### 新增 – 存檔管理
- **存檔：**設定中的新按鈕會列出本機上有 Steam 雲端存檔的每個遊戲（檔案數、大小、最後修改）。可將所選或全部遊戲以 ZIP 檔備份到你選擇的資料夾，每個遊戲保留最新 N 份，並可還原任何備份。要搬到另一台電腦，複製該資料夾，在那邊選取後還原。兩個應用程式使用相同的 ZIP 格式。
- **安全還原：**每次還原前都會先備份目前的檔案（這些安全副本永不清理），不在備份中的檔案保持不動，ZIP 中的不安全路徑會被拒絕，Steam 仍在執行時應用程式會提醒。
- **修正：**自 v0.7.6 起，資料資料夾旁的「開啟」按鈕顯示的是磁碟空間按鈕的文字。
- **測試：** 新增 12 個測試（`test_savegames.py`），共 345 個。

## [0.7.7] – 2026-12-19

### 安全 – 加密的手機遙控
- **使用 PC 自有憑證的 HTTPS：** 手機遙控現已加密（TLS）。程式首次啟動時建立自己的憑證，兩個程式共用（`config.json` 旁的 `remote_tls_cert.pem`）。
- **憑證綁定：** QR 碼包含憑證指紋。App 只接受該憑證，因此同一 Wi-Fi 中的任何人都無法竊聽或冒充你的 PC。*設定 → 手機遙控* 會顯示指紋。
- **新憑證由你決定：** *永不*、*每次啟動*（預設）或 *每 X 天/週*。已配對的手機會憑 QR 碼中的密鑰自動接受新憑證——不必重新掃描。
- **瀏覽器：** 網頁遙控對每個憑證提醒一次（自簽），這是正常的。加密可以關閉。
- **測試：** 新增 11 個，共 344 個。

## [0.7.6] – 2026-12-19

### 新增 – 磁碟空間與安裝
- **磁碟空間與安裝：**設定中的新按鈕會開啟一個視窗，顯示每個 Steam 收藏庫資料夾（剩餘空間和占用條）、依大小排列的已安裝遊戲及最後遊玩日期，以及「開啟資料夾」和「在 Steam 中解除安裝」按鈕（解除安裝由 Steam 完成）。
- **殘留：**已不再安裝的遊戲的著色器快取和工作坊檔案，以及中斷的下載和暫存資料夾，並顯示大小。選取的殘留只會移到資源回收筒（Windows、macOS、Linux），絕不會永久刪除，也絕不會是遊戲資料夾。
- **測試：** 新增 7 個測試（`test_storage.py`），共 333 個。

## [0.7.5] – 2026-12-19

### 新增 – 願望清單與特價提醒
- **願望清單：**Free Packages 分頁中新的「願望清單 …」按鈕會顯示你的 Steam 願望清單，包括今日價格、折扣和每個特價的結束時間，折扣最大的排在最前。按兩下開啟商店頁面。
- **特價提醒：**可設定最低折扣（預設 50 %）和/或價格上限，以及檢查間隔（小時，0 = 關閉）。新的特價在每個價格下只寫入記錄一次；特價結束後該遊戲會被遺忘，下次特價會再次提醒（`wishlist_alerts.json`）。不需要 Free Packages 登入，但願望清單必須公開或填寫 Web API 金鑰。
- **測試：** 新增 8 個測試（`test_wishlist.py`），共 326 個。

## [0.7.4] – 2026-12-19

### 新增 – 一次啟用多個 Steam 序號
- **啟用序號：**Free Packages 分頁中新的「啟用序號 …」按鈕會開啟一個視窗。貼上任意文字（郵件、組合包頁面、清單），應用程式會找出其中所有 Steam 序號，並使用 Free Packages 登入，每隔幾秒依序在你的帳號中啟用。
- 每個序號都會顯示結果（已啟用、已擁有、無效、已被使用、缺少主程式、鎖區 …）。達到 Steam 每小時上限時應用程式會停止，其餘保持「等待中」。歷史檔案 `keys_redeemed.json` 只儲存縮短後的序號（`ABCDE-*****-*****`）。
- **測試：** 新增 8 個測試（`test_key_redeem.py`），共 318 個。

## [0.7.3] – 2026-12-19

### 新增 – Steam 內建的 steamclient64.dll
- **Steam 內建的函式庫：** 除了遊戲附帶的 `steam_api64.dll`，應用程式現在也能透過 Steam 用戶端本身的 `steamclient64.dll` 與 Steam 溝通（與 Steam Achievement Manager 相同）。它永遠與你的 Steam 版本相符，完全不需要安裝任何遊戲。
- *自動*（預設）繼續使用遊戲的 `steam_api64.dll`，只有找不到時才改用 Steam 內建的函式庫。*一律使用 Steam 內建*（設定）每次都使用它。
- **測試：** 新增 8 個測試（`test_steamclient.py`），共 310 個。

## [0.7.2] – 2026-12-19

### 新增 – 你自己玩時暫停
- **你自己玩時暫停：** 應用程式每 10 秒檢查哪些 Steam 應用程式正在執行（Windows 登錄檔，Linux 上為 registry.vdf）。若有一個不是本程式啟動的遊戲在執行，遊戲時數、成就與掛卡都會暫停——它們的遊戲停止，被中斷的遊戲帶著已執行的時間回到佇列最前面。
- 你的遊戲關閉約 20 秒後，一切自動繼續。一直在執行的工具（Wallpaper Engine、SteamVR、可轉散發套件、Linux 執行環境）不算在內；可在 *不算作在玩* 中加入更多 AppID。預設開啟，可在設定中關閉。
- **測試：** 新增 8 個測試（`test_play_detect.py`），共 302 個。

## [0.7.1] – 2026-12-19

### 新增 – 掛卡（交換卡片）
- **掛卡：** 遊戲時數檢視中的新按鈕 *交換卡片* 會（以 Free Packages 分頁的登入）讀取你在 steamcommunity.com 上的徽章頁面，列出所有仍有卡片掉落的遊戲，剩餘最少的排在前面。
- *開始掛卡* 會同時執行最多 N 個這些遊戲（預設 4 個），每隔幾分鐘（預設 20 分鐘）重新讀取徽章頁面，停止已無掉落的遊戲並啟動下一個，直到沒有剩餘掉落。已排除的遊戲會被略過；掛卡與其他模式共用 Steam 的 32 個遊戲上限。
- **測試：** 新增 10 個測試（`test_card_farming.py`），共 294 個。

## [0.7.0] – 2026-12-19

### 新增 – 清理免費授權
- **清理免費授權：** Free Packages 分頁中的新按鈕 *清理免費授權 …* 會列出 Steam 允許你移除的免費授權（與 Steam › 帳戶 › 授權 中的清單相同），並提供搜尋與 *僅限本應用程式領取的* 篩選。
- 勾選若干列並確認後，它們會逐一移除，中間稍作停頓。不會自動移除任何內容。已移除的套件不會再被 Free Packages 或守望模式領取；只有在仍免費時才能重新領取。
- **測試：** 新增 6 個測試（`test_license_cleanup.py`），共 289 個。

## [0.6.9] – 2026-12-19

### 新增 – 限時免費領取的守望模式
- **守望模式：** Free Packages 分頁中新增的一列會每隔幾小時（間隔由你設定，0 = 關閉）詢問 Steam 商店目前哪些付費遊戲正以 100 % 折扣贈送（領取後永久保留），並在應用程式開啟期間自動領取新的。免費遊玩（F2P）遊戲不在其列。
- 它遵守你的啟用上限，略過你已擁有、已領取或已略過的遊戲；如果自動領取已關閉或你尚未登入，則只回報找到的內容。*立即檢查* 可馬上執行；這一列會顯示下次與上次檢查時間。預設關閉；兩個應用程式共用 free_watch.json 檔案。
- **測試：** 新增 7 個測試（`test_free_watch.py`），共 283 個。

## [0.6.8] – 2026-12-19

### 新增 – 自然地解鎖成就
- **自然解鎖:** 設定中的新開關會先解鎖最常見的成就——依全球擁有該成就的玩家比例排序——讓你的個人檔案像真實玩家一樣逐步填滿,而不是照遊戲內部順序。
- **隨機間隔:** 「間隔」旁新增「至」欄位。若它大於間隔,兩次解鎖之間的每次停頓都會在兩者之間隨機(例如 5–30 分鐘)。預覽與確認提示都會說明。兩項預設關閉,原本的行為不變。
- **測試：** 新增 4 個測試（`test_natural_unlock.py`），共 276 個。

## [0.6.7] – 2026-12-19

### 新增 – 每個遊戲的成就檢視(單獨解鎖或重新鎖定成就)
- **在遊戲上按右鍵 → 顯示成就:** 視窗列出該遊戲的所有成就,包含狀態、說明、你的解鎖時間,以及全球擁有該成就的玩家比例。附搜尋與「全部 / 已解鎖 / 未解鎖」篩選。文字使用你的 Steam 用戶端語言。
- **只解鎖或重新鎖定你選取的成就** —— 有確認提示,立即儲存到 Steam。重新鎖定(與 Steam Achievement Manager 相同)也會清除解鎖時間。受保護的 🔒 成就(只有遊戲伺服器能修改)會被略過。自動執行仍然永遠不會自行更動成就。
- **運作方式:** worker 新增兩種模式:`--list-achievements` 以及帶成就名稱的 `--unlock` / `--lock`;讀取或儲存時,Steam 會顯示遊戲執行幾秒鐘。
- **測試：** 新增 8 個測試（`test_achievement_view.py`），共 272 個。

## [0.6.6] – 2026-12-19

### 新增 – Free Packages：僅限免費贈送，真正排除試玩版
- **僅限免費贈送（−100 %）：** 新篩選器會排除本來就永久免費的遊戲（Free to Play），只保留限時免費贈送——領取後永久歸你。程式在領取前會先詢問 Steam 商店（回覆在 `appdetails_cache.json` 中保存一週）。
- **真正排除試玩版：** 關閉*試玩版*後，從 Steam 搜尋中漏網的試玩版現在也會依商店資訊辨識並排除。兩個篩選器都只是隱藏套件，不會儲存為已略過；關閉即可全部恢復。
- **測試：** 新增 5 個測試（`test_cost_filter.py`），共 264 個。

## [0.6.4] – 2026-12-19

### 安全 – Steam 登入 Cookie 存入 Windows 認證管理員
- **不再以明文保存 Cookie：** 在 Windows 上，Free Packages 所需的兩個 Steam Cookie（`sessionid`、`steamLoginSecure`）現在保存在 Windows 認證管理員中（*控制台 › 認證管理員 › Windows 認證*，項目 `SteamIdleAutomation/FreePackagesCookies`），並以你的 Windows 登入加密。`config.json` 只剩空欄位，因此複製或同步的資料夾不再帶著你的 Steam 登入。
- **自動搬移：** 舊版本留在 `config.json` 的 Cookie 會在下次啟動時搬過去並從檔案刪除。兩個程式共用這個項目，登入一次就夠。關閉*儲存 Cookie* 會刪除該項目。macOS 與 Linux 暫時維持原本行為。
- **測試：** 新增 7 個測試（`test_credstore.py`），共 259 個。

## [0.6.3] – 2026-12-19

### 新增 – 受保護成就與退款保護
- **略過受保護成就：** 有些成就只能由遊戲本身的伺服器授予（Steam Achievement Manager 稱之為*受保護*）。程式從 Steam 的本機快取（`appcache/stats/UserGameStatsSchema_<AppID>.bin`）讀取它們，不再嘗試解鎖，並在只剩受保護成就時把遊戲算作完成。清單中顯示為 `🔒 n`。
- **退款保護：** Steam 會為購買後 14 天內且遊玩不足 2 小時的遊戲退款。程式首次看到的遊戲現在會保持不動，直到過了 14 天或達到 2 小時，因此掛機永遠不會吃掉你的退款機會。程式會記住首次看到每款遊戲的時間（`first_seen.json`，兩個程式共用）；第一次啟動時所有遊戲都算舊遊戲，所以不會扣留任何遊戲。免費授權不計入，手動啟動遊戲仍然可行。設定：*退款保護*（開），天數和小時可調。
- **測試：** 新增 8 個測試（`test_refund_protected.py`），共 252 個。

## [0.6.2] – 2026-12-19

### 新增 – Free Packages：領取前檢查
- **直接從 Steam 帳戶取得已擁有內容：** 向 Steam 發送一次請求（`/dynamicstore/userdata`）即可取得你擁有的所有應用程式與組合包，以及願望清單和忽略清單。已擁有的內容不再嘗試領取。設定：*從 Steam 帳戶取得擁有情況*（開）。
- **事先檢查：** 領取前程式會詢問 Steam 商店：該組合包是否是你沒有本體的 DLC 或原聲帶，或者你的帳戶是否根本沒有它的商店頁面（鎖區、已下架）。這類組合包會立即略過並連同原因儲存，因此不會佔用每 90 分鐘約 30 次的啟用額度。結果快取一週（`appdetails_cache.json`）。設定：*事先檢查*（開）。
- **新篩選：** *排除已忽略的遊戲*（開）和 *僅願望清單*（關）。它們只會隱藏組合包，不會儲存為已略過；關閉後全部恢復。
- **測試：** 新增 9 個測試（`test_store_userdata.py`），共 244 個。

## [0.6.1] – 2026-12-19

### 新增 – Linux 與 macOS 可攜版
- **Linux AppImage:** 每個版本現在都附有 `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` 與 `…-linux-arm64-Portable.AppImage`——一個檔案,`chmod +x`,按兩下。不會安裝任何東西;`.tar.gz` 與 `.deb` 維持不變。
- **macOS 可攜 ZIP:** `…-Python-Tkinter-macos-arm64-Portable.zip` 內含與 `.dmg` 相同的臨時簽署 `SteamIdleAutomation.app`,外加一份簡短的 *First Launch* 說明。解壓後放在任何地方並啟動(第一次:右鍵 → *打開*)。
- **資料夾位於 AppImage 旁邊:** AppImage 從每次啟動都會改變的暫存資料夾執行。程式現在把 `.AppImage` 檔案所在的資料夾當作自己的資料夾,因此 *資料夾 → 程式旁邊* 以及放在旁邊的 `libsteam_api.so` 都能正常運作。
- **每個提取要求都會檢查:** 新的檢查會建置並測試 AppImage(x86_64 + ARM64)與 macOS ZIP。新增 4 個測試(`test_portable_builds.py`)。

## [0.6.0] – 2026-12-19

### 修正 – Free Packages：Steam 的真實上限與清楚的錯誤訊息
- **不再循環重新登入：** Steam 回傳的 HTTP 403 現在代表*此套件對你的帳號不可用*（區域鎖定或已下架），而不是*已登出*。以前只要有一個這樣的套件（例如 SubID 105502），應用程式就會重新登入成千上萬次。此外，若 10 分鐘內工作階段更新 3 次，緊急煞車會停止流程。
- **Steam 的真實上限：** 每 90 分鐘約 30 個免費授權，而不是每小時 50 個。應用程式會自行計算啟用次數（兩個程式共用），並在 Steam 拒絕之前自動暫停。設定：*Steam 上限：最多啟用數* 與 *每（分鐘）*，0 = 關閉，可自由調整。新安裝從 30 / 90 開始；既有安裝保持 50 / 60，直到你修改。
- **全部 84 個 Steam 結果代碼：** 每個回應先依編號分類（已擁有、上限、缺少本體遊戲、無法取得、暫時、帳號），備註欄以應用程式語言顯示 Steam 的訊息；若 Steam 回傳錯誤頁面，則逐字顯示。需要本體遊戲或有區域鎖定的套件會立即跳過，而不是反覆重試。
- **更小的記錄檔：** 超過 10 MB 時，記錄檔會改名為 `.1`（最多保留 3 個舊檔案）。
- **記錄檔上限可自選（記錄分頁）：** 可依任意大小分割記錄檔或永不分割，保留任意數量的舊分段（0 = 全部保留，最舊的先刪除）。提示說明：不分割就不會自動刪除任何內容，只有「清空檔案」才能騰出空間。「清空檔案」現在也會刪除舊分段；記錄等級已從設定移到記錄分頁。
- **測試：** 新增 21 個測試（`test_claim_limits.py`），共 231 個。

## [0.5.9] – 2026-12-18

### 新增 – 每一欄都有搜尋框
- **依欄搜尋：** 每個表格現在在欄標題旁都有一排搜尋框——在 *名稱*、*AppID*、*遊戲時間*、*狀態* … 中輸入，只保留符合的列。多個框可同時使用。
- **簡單的搜尋規則：** 一般文字（不分大小寫和詞序），`!demo` 隱藏符合項，`>20`、`<5`、`>=`、`<=`、`=` 和 `5..10` 比較儲存格中的第一個數字（小時、%、成就），`a | b` 符合任一項。*Esc* 清空搜尋框；啟用的搜尋框會醒目顯示。
- **位置：** 收藏庫表格（⏱ 遊戲時間 / 🏆 成就）和 🎁 Free Packages 表格。設定篩選時執行中的遊戲仍會即時更新；*#* 欄保留在完整清單中的位置。
- **測試：** 新增 10 個測試（`test_column_filter.py`），共 209 個。

## [0.5.8] – 2026-12-18

### 新增 – Windows 組合安裝程式
- **一個安裝程式裝兩個程式：** 新的 `SteamIdleAutomation-v…-Combo-Setup.exe` 一次安裝 Python/Tkinter 和 Flutter/Dart。每個程式保留各自的名稱、資料夾、開始功能表項目、解除安裝程式和更新檢查——組合安裝程式只是依序靜默執行兩個一般安裝程式。
- **同時也是更新程式：** 再次執行時，會在原資料夾、為相同使用者更新已安裝的程式。*準備安裝* 頁面顯示將要發生的操作，例如 *更新 0.5.7 → 0.5.8* 或 *全新安裝*。
- **可選擇：** 預設兩個都勾選；取消不需要的那個。桌面圖示和 *安裝後啟動* 為選用項目。
- **每個安裝程式也是更新程式：** Python/Tkinter 和 Flutter/Dart 安裝程式現在會辨識既有安裝，只詢問必要內容——不再顯示授權、資料夾、開始功能表或工作頁面。它們保留資料夾、捷徑和安裝模式，關閉正在執行的程式，並在原地更新前顯示 *更新 0.5.7 → 0.5.8*。設定和進度保持不變。
- **每個 pull request 都會檢查：** Windows 測試用替身安裝程式建置組合安裝程式，執行兩次（安裝、更新），並檢查兩個資料夾中的兩個獨立程式。

## [0.5.7] – 2026-12-18

### 新增 – 手機遙控
- **用手機控制：** *設定 → 手機遙控*。開啟後掃描 QR 碼，手機瀏覽器即顯示總覽：進度、剩餘時間、執行中的遊戲，以及 ⏱ 遊戲時數、🏆 成就和 🎁 Free Packages 的啟動/停止。
- **像 App 一樣放在主畫面：** iPhone *分享 → 加入主畫面*，Android *安裝應用程式*。深色 Steam 風格，英文和德文。
- **清單與單一遊戲：** 含搜尋與篩選的遊戲時數、成就和 Free Packages；一鍵啟動或停止單一遊戲；修改並行遊戲數量；查看記錄。
- **通知：** 執行開始、完成或停止，遊戲達到目標，已加入套件。
- **安全：** 預設關閉。每個請求都需要 8 位配對碼；輸錯 10 次鎖定該位址一分鐘；*新配對碼* 中斷所有手機。成就僅在手機上確認後開始。在外面：Tailscale。
- **兩個程式共用一個遙控：** Python/Tkinter 和 Flutter/Dart 提供相同的頁面和相同的 API。
- **為原生 App 做好準備：** 有文件、帶版本的 API（`docs/REMOTE_API.md`），包含功能清單、用於推播通知的事件串流，以及 App 可讀取的 QR 碼格式。
- **測試：** 新增 13 個測試（`test_remote_server.py`），共 191 個。

## [0.5.6] – 2026-12-18

### 修正 – 依啟動順序的單一清單，以及成就的分頁
- **啟動時不再隱藏遊戲：** 設定目標遊戲時數時，只有 Steam 的實際時數決定是否完成。先前執行留在 `done.json` 的遊戲顯示為未完成，啟動時卻被悄悄略過（例如 30 款遊戲停在 26 小時中的 25.x 小時）。
- **一個清單，由上而下處理：** 在 ⏱ 遊戲時數中，執行中、等待中與未完成的遊戲依所選順序共用一個清單。執行中的遊戲不再跳到頂端的獨立區塊，而是依時數排在對應位置並即時上移。
- **成就分頁：** 表格上方有 *全部 / 未完成 / 已完成 / 已檢查 – 受保護 / 已略過*，與 Free Packages 相同。取代獨立的「顯示清單」視窗。
- **Free Packages：** 「已略過」連結開啟「已略過」分頁，而非獨立視窗；「重試被拒絕的」位於分頁旁。
- **測試：** 共 178 個。

## [0.5.5] – 2026-12-18

### 新增與修正 – 遊戲時數排序，並在目標處可靠停止
- **⏱ 遊戲時數的排序：** 表格上方新增「排序」欄：*剩餘時間最少優先*（預設 – 最接近目標的遊戲先開始）、*剩餘時間最多優先*、*名稱 A → Z / Z → A* 及 *隨機*（可*重新洗牌*）。表格與啟動佇列依同一順序排列，並儲存為 `playtime_order`。
- **等待中的遊戲依實際啟動順序顯示：** 以前表格依名稱排列，接下來的遊戲看起來像隨機。現在下一個要啟動的遊戲一律在最上方。
- **新遊戲維持順序：** 自動重新整理找到的遊戲會插入所選順序，而不是加在最後。
- **絕不超過目標：** 等待中的遊戲每次重新整理都會取得最新遊戲時數，在別處獲得時數的遊戲不會再以舊的、過長的剩餘時間重新啟動。已達目標的遊戲會被移出，永不啟動。
- **測試：** 新增 12 個測試（`test_playtime_order.py`），共 175 個。

## [0.5.4] – 2026-12-18

### 修正 – 重新辨識整個遊戲庫（1500+ 款而非約 600 款）
- **新的 Steam 快取格式：** 新版 Steam 用戶端不再把本機應用程式清單存在單一檔案（`appcache/appinfo.vdf`），而是拆成 256 個小檔案（`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`）。應用程式不認得這種格式，找不到任何本機遊戲，只顯示 Steam Web API 傳回的內容（約 600 款已購買和玩過的遊戲）。免費授權、從未玩過的免費遊戲、本機 Steam 用戶端中的工具與軟體現已恢復。
- 使用單一檔案的舊版 Steam 用戶端仍可正常使用。
- **測試：** 新增 2 個，共 163 個。

## [0.5.3] – 2026-12-18

### 新增 – 擁有獨立名稱、更新日誌與更新檢查的獨立程式
- **處處清楚的名稱：** 視窗標題、Windows「應用程式與功能」、開始功能表與桌面捷徑現在顯示 *Steam Idle Automation v0.5.3 (Python/Tkinter)*。更新時會取代舊的「(Python)」捷徑。
- **獨立更新日誌：** 即本檔案。Flutter/Dart 程式有自己的日誌（`CHANGELOG-Flutter.md`）。
- **更新檢查：** 啟動時尋找較新的發佈，只顯示本程式的變更。*立即更新* 會下載並啟動本程式自己的 Setup；可攜版會開啟下載頁面。設定：*啟動時檢查新版本* 與 *立即檢查更新*。
- **新檔名：** `…-Python-Tkinter-Setup.exe`、`…-Python-Tkinter-Portable.exe`、`…-Python-Tkinter-macos-arm64.dmg`、`…-Python-Tkinter-linux-….tar.gz/.deb`。
- **測試：** 新增 7 個測試（`test_updater.py`），共 161 個。

## [0.5.2] – 2026-12-16

### 修正 – 乾淨的 Windows 安裝包、真實的成就數量與正確的版本號
- **Python 版與 Flutter 版不再互相覆蓋：** 兩個 Windows 安裝程式使用相同的 AppId、資料夾與捷徑名稱，安裝其中一個會取代另一個，捷徑可能開啟錯誤的應用程式。Python 版現在有自己的 AppId、資料夾與捷徑 *Steam Idle Automation (Python)*；Flutter 版安裝為 *Steam Idle Automation (Flutter)*，並清除其資料夾中舊的 Python 殘留。
- **清楚的檔名：** `…-Flutter-Setup.exe`、`…-Flutter-Portable.zip`、`…-Python-Setup.exe` 與 `…-Python-Portable.exe`。
- **為整個遊戲庫載入成就數量：** Flutter 應用程式過去逐款遊戲向 Steam 查詢（約 1,800 個請求同時送出），Steam 限制了大部分請求，這些遊戲一直顯示 *待處理 (?)*。現在像 Python 應用程式一樣每次請求 100 款遊戲，被限流的請求會間隔重試，沒有成就的遊戲（專用伺服器、工具）也能正確辨識。
- **到處都是正確的版本：** 視窗標題與側邊欄曾固定顯示 *v2.2* / *v2.3*，現在版本只來自一個常數。
- **測試：** 2 個新的 Flutter 測試（`ach_counts_test.dart`），共 43 個。

## [0.5.0] – 2026-12-15

### 新增 – Python 應用程式：Free Packages 的清單排序、狀態分頁與可點擊卡片
- **清單排序**提供與 Flutter 應用程式相同的 8 種選項：成就（多/少優先）、名稱 A–Z / Z–A、AppID（最新/最舊優先）、狀態與隨機。只重新排列已載入的內容——不會重新掃描商店。
- **狀態分頁**位於 Free Packages 表格上方：*全部*、*待處理*、*已加入* 與 *已略過*，各附數量。
- **可點擊卡片：** *符合* 顯示全部，*已加入* 跳到已加入的，*剩餘時間* 跳到待處理的。
- **獨立的商店掃描順序**（相關性、最新、最佳評價），儲存為 `free_store_sort_by`。舊設定會自動移轉，兩個應用程式對 `free_sort_by` 的理解從此一致（清單排序）。
- **儲存時保留另一個應用程式的設定：** Python 應用程式儲存 `config.json` 時不再丟棄只有 Flutter 應用程式使用的鍵。
- **測試：** 8 個新測試（`test_free_view.py`），Python 測試共 154 個。

## [0.4.1] – 2026-12-14

### 修正
- **修正 Windows 10/11 HiDPI 與多螢幕最大化時點擊右上角關閉 (X) 穿透關閉後方視窗的問題 (`src/steam_idle/app.py`)：**
  - 在建立 `tk.Tk()` 前啟用原生 Windows **Per-Monitor V2 DPI Awareness**，並透過 `get_ui_scale()` 縮放視窗尺寸與表格列高，消除混合縮放下最大化右上角命中偏差導致誤關後方瀏覽器視窗的問題，同時讓 4K 顯示更清晰。
  - 在 `on_close()` 中加入防重入保護（`_closing`）與 50 ms 延遲 `root.destroy()`，確保 Windows 在銷毀視窗前完整結束 `WM_NCLBUTTONUP` 事件週期。

## [0.4.0] – 2026-12-14

### 新增與改進
- **免費禮包至遊戲時數與成就的即時推送 (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`)：**
  - **🎁 Free Packages** 執行緒成功領取的每個禮包（持續流水線、冷卻提前偵測或右鍵單獨領取）現在都會**立即即時（0 ms）**同步到 **⏱ Playtime** 與 **🏆 Achievements** 的清單、統計計數與預估完成時間（ETA）——即使處於閒置狀態，也無需等待手動重新載入或 Steam Web API 快取。
  - 執行中的排程器會直接將新遊戲加入即時佇列（維持目前成就排序），而處於 **⏸ Standby** 的排程器會在 2.5 秒的短暫本機授權同步延遲後自動喚醒。
  - `_merge_live_library()` 會在 Steam Web API 延遲回應時保留剛即時推送的遊戲，僅含 SubID 的匯入則會自動排程背景資料庫同步。

## [0.3.9] – 2026-12-14

### 新增與改進
- **失焦後依然保持深色的 Windows 10/11 標題列 (`src/steam_idle/app.py`)：** 為主視窗與所有對話框套用原生 DWM 屬性（`DWMWA_USE_IMMERSIVE_DARK_MODE`、`DWMWA_CAPTION_COLOR = #171a21`），切換視窗時不再變白。
- **更乾淨的下拉選單顯示（無殘留藍色選取高亮）(`src/steam_idle/app.py`)：** 統一 `TCombobox` 選取顏色並在選擇後自動清除文字選取。
- **全部 3 種模式支援右鍵單獨啟動/領取 (`app.py`, `scheduler.py`)：** **⏱ 遊戲時數**、**🏆 成就**與 **🎁 Free Packages** 皆支援右鍵直接啟動單一遊戲或單獨領取免費套件。

## [0.3.8] – 2026-12-14

### 新增 – 首個跨平台穩定正式版（Windows x64、macOS Apple Silicon ARM64、Linux x86_64 與 ARM64）
- **全面支援 macOS Apple Silicon (ARM64) 與 Linux (x86_64 + ARM64)：**
  - **跨平台 Steamworks 自動偵測（`steamworks.py`）：** 自動搜尋並驗證符合架構的函式庫——Windows PE64 `steam_api64.dll`、macOS Mach-O `arm64` / Universal2 `libsteam_api.dylib`（支援深入 `.app`/`.bundle` 目錄）及 Linux ELF64（`x86_64` / `aarch64`）`libsteam_api.so`。
  - **Steam 路徑、設定、清理與登入（`library.py`, `config.py`, `cleanup.py`, `steam_login.py`）：** 自動偵測 macOS（`~/Library/Application Support/Steam`）與 Linux（原生、Flatpak、Snap）Steam 目錄，支援 macOS/Linux 重新啟動 Steam 及 POSIX 迷你瀏覽器清理。
  - **macOS 與 Linux 介面最佳化（`virtual_table.py`, `app.py`, `start.sh`）：** 支援 macOS 右鍵（`<Button-2>` / `Ctrl+點擊`）、觸控板與 Linux X11 滾輪捲動、PNG 視窗圖示及 `start.sh` 啟動腳本。
- **全平台自動打包與 4 系統 CI：** 自動產生 `.ico`/`.png`/`.icns` 圖示並在每次發佈中建置上傳 **8 個發行資產**：Windows 可攜版/安裝版 `.exe`、macOS ARM64 `.dmg`、Linux x86_64 與 ARM64 `.tar.gz`（含 `install.sh`）與 `.deb`、原始碼 ZIP 及 GHCR 映像。

## [0.3.7] – 2026-12-14

### 修正
- **成就總覽表與啟動佇列現已 1:1 完全一致（點擊開始不再跳動） (`src/steam_idle/progress.py`, `src/steam_idle/app.py`)：**
  - 此前已記錄在 `achievements_done.json` 中但仍有伺服器保護/DLC 成就的遊戲，在開始前仍以 **`○ 未完成`** 排在頂部，點擊開始後被略過導致清單突然跳動。
  - 現在這類遊戲會在真正未完成的遊戲下方顯示專屬狀態 **`✔ 已檢查（受保護）`**（`ROW_CHECKED`），開始前後的排序與統計完全一致。
- **總覽表右鍵選單 (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`)：**
  - 在 **🏆 成就**中右鍵已檢查/已完成的遊戲可選擇 **↻ 重新檢查成就**（支援即時重新加入執行中的佇列），以及開啟 Steam 商店頁與複製 AppID。

## [0.3.6] – 2026-12-14

### 新增
- **可自訂成就清單與解鎖順序 (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`)：**
  - 在 **🏆 成就**表格上方新增**順序**下拉選單（與**設定 → 附加項目**同步，儲存為 `config.json` 中的 `achievements_order`），支援 **7 種排序模式**：
    - **📈 進度（最接近 100 % 優先）** *(預設)*
    - **🏆 成就最多優先（多 → 少）**
    - **🏆 成就最少優先（少 → 多）**
    - **🎯 未解鎖成就最多優先**
    - **🔤 名稱（A → Z）** 與 **🔤 名稱（Z → A）**
    - **🎲 隨機** – 重新整理時順序穩定，並提供專屬**🔀 重新隨機**按鈕
  - **即時重排與精確同步：** 切換順序或重新隨機後，會立即更新總覽表、佇列預覽以及**正在執行**的成就佇列（`Scheduler.reorder_pending`），不會中斷目前執行中的遊戲。

## [0.3.5] – 2026-12-14

### 修正
- **失敗的隨機探測與冷卻探測立即回到原始排名位置（不再出現卡在頂部的綠色列） (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`)：**
  - 此前 `run_deep_sanity_probe()` 中的隨機探測會發出 `CLAIM_CLAIMING`（綠色置頂）卻在失敗時未重設，導致被拒絕的隨機探測項目不斷堆積在清單頂部。
  - 現在失敗的隨機探測（`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`）以及背景冷卻探測會立即發出 `waiting`，讓該套件立刻回到其原始排序位置（`○ 等待中`）。
  - 修正了 `_upsert_free_row(..., update_state=False)` 中工作執行緒與 UI 執行緒的競態條件，並在冷卻結束重啟或停止流程時自動清除殘留的 `CLAIM_CHECKING` / `CLAIM_CLAIMING` 狀態。
- **Free Packages 表格狀態顏色更清晰 (`src/steam_idle/app.py`)：**
  - **琥珀色（`#f0b429`）**用於表示進行中的請求（`⏳ 檢查中…` / `▶ 新增中…`），**綠色（`#a4d007`）**僅用於**真正已新增**的套件（`✔ 已新增`）。

## [0.3.4] – 2026-12-14

### 改進
- **針對連續 3+ 個鎖區/異常包的全清單隨機抽測 (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`)：**
  - 連續 3 次 `HTTP 500` 後進入冷卻前，先自**整個未領取清單隨機抽取最多 2 個全新套件測試**（每次換新）；成功即證實非冷卻並自動推進 3 次略過，徹底避免 10+ 連續鎖區包卡死（冷卻探測亦同步隨機抽樣）。

## [0.3.3] – 2026-12-14

### 新增
- **Free Packages 右鍵手動略過選單 (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`)：**
  - 在 **🎁 Free Packages** 清單右鍵任一列即可 **⏭ 略過套件**（或復原）、開啟 Steam 商店頁或複製 AppID/SubID；即使冷卻中亦即時生效，並顯示於 **`X 已略過 ↗`** 的 **👤 手動略過** 分類中。

## [0.3.2] – 2026-12-14

### 改進
- **超大清單常駐、更大、高對比捲軸 (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`)：**
  - 即使達 25,000–100,000+ 列，滑塊最小高度仍維持 10%（約 35–45 px），升級為約 19 px 寬鋼藍色高對比常駐捲軸（含握紋），避免被寬欄裁切並取代**📜 日誌**自動隱藏捲軸。

## [0.3.1] – 2026-12-14

### 新增
- **單一無法領取/鎖區免費包連續 3 次確認拒絕後自動略過 (`src/steam_idle/freepackages.py`)：**
  - 若單一免費包於非冷卻期間遭 Steam 拒絕 3 次（由後續成功領取證實非 50/小時冷卻，如鎖區 `HTTP 500`，可於**設定 → Free Packages**調整），將自動略過並寫入 `claimed_free.json`，冷卻探測亦會自動輪換避免卡住。
- **「已新增」下方可點擊的「X 已略過 ↗」詳細視窗 (`src/steam_idle/app.py`)：**
  - 點擊即可檢視所有已略過套件的名稱、分類、詳細原因與時間，支援篩選、搜尋、雙擊開啟 Steam 商店頁及一鍵 **↻ 重試**。

## [0.3.0] – 2026-12-14

### 新增
- **可設定的連續除錯日誌系統 (`src/steam_idle/debug_log.py`)：**
  - **三級日誌層級**可於**設定 → 進階**及**📜 日誌**分頁工具列即時切換並儲存：`off`（不寫入檔案）、`important`（預設，僅記錄重要事件與錯誤）、`all`（完整除錯追蹤，涵蓋 `worker --debug`、HTTP、CDP、32 槽位池與未捕獲例外）。
  - **單檔連續附加並於每次重啟插入空行：** 所有日誌持續附加至 `steam_idle.log`（永不覆寫），每次重啟自動插入 **3 行空行**與清楚的工作階段標頭。
  - **機密資訊自動遮罩**（API 金鑰、`sessionid`、`steamLoginSecure`）與升級版**📜 日誌**工具列（一鍵開啟日誌檔/資料夾、可選於視窗顯示除錯細節、即時檔案大小與清除）。

## [0.2.9] – 2026-12-14

### 修正
- **修正 Windows 11 Microsoft Edge 迷你瀏覽器登入 Cookie 擷取（`src/steam_idle/steam_login.py`）：**
  - 傳入 `--edge-skip-compat-layer-relaunch` 解決 Edge 相容層重啟造成誤判取消的問題，改以 CDP 追蹤視窗並透過 `Browser.close` 乾淨關閉（零殘留程序），登入後導向 Steam 商店首頁而非 `/account/licenses/`。

## [0.2.8] – 2026-12-14

### 新增
- **內建 Steam 迷你瀏覽器登入與 24 小時工作階段自動續期（`src/steam_idle/steam_login.py`）：**
  - 在 **🎁 Free Packages** 與 **設定** 新增一鍵 **`🌐 Steam Login`** 按鈕，再也不必開 F12 手動複製 `sessionid` 與 `steamLoginSecure`！
  - 以獨立設定檔（`steam_login_profile`）透過無邊框迷你瀏覽器（Edge/Chrome/Brave）開啟官方 `store.steampowered.com/login/`，自動擷取並驗證 Cookie 後自動關閉視窗。
  - **夜間 24 小時自動續期：** 勾選「記住我」後，Cookie 過期時系統會在背景靜默（`--headless=new`）自動更新並持續運作，亦提供清除登入設定檔按鈕。

## [0.2.7] – 2026-12-14

### 新增
- **單擊整列高亮與雙擊開啟 Steam 商店頁面（`VirtualTable`）：**
  - 在 **🎁 Free Packages**、**⏱ 遊玩時間** 或 **🏆 成就** 清單中單擊任一列即可整列高亮（`#2e5c8a`），捲動或即時重排時仍鎖定該遊戲。
  - 雙擊列（或按 `Enter`）即可直接開啟對應的 Steam 商店頁面（`/app/<appid>/` 或 `/sub/<subid>/`）。

### 修正
- **修正 `.exe` 背景程式 `UnicodeEncodeError: 'charmap'` 當機（`entry.py`、`worker.py`）：** 強制對 `stdout`/`stderr` 啟用 UTF-8（`errors="replace"`），含中日韓字元或表情符號的成就名稱不再跳出錯誤視窗。
- **Free Packages 100 % 完整目錄掃描：** 改採確定性的 `Released_DESC` 分頁，消除相關性排序造成的 15–35 % 跨頁重複漏抓，並自動補齊舊版不完整快取。
- **夜間工作階段過期非阻斷警告與 `sessionid` 自動重新整理：** 停止前先呼叫 `verify_session()` 驗證，過期時改用內嵌提示，不再彈窗卡住介面。

## [0.2.6] – 2026-12-14

### 修正
- **修正 Free Packages 掃描在數千筆後意外停止的問題（`src/steam_idle/freepackages.py`）：**
  - **附即時倒數的 `HTTP 429` 自動續掃：** 遇到 Steam 商店搜尋限流時立即儲存快取、動態調整翻頁節奏（基準 `0.4 秒`），自動耐心等待限流解除（`15 秒 → 30 秒 → 60 秒 …`）並顯示即時倒數，順暢掃完 100 %。
  - **`5xx`、`IncompleteRead` 與中途空頁自動復原：** 攔截 `http.client.HTTPException`，自動重試暫時性網路/JSON 錯誤與目錄中途空頁，不再靜默中斷掃描。

## [0.2.5] – 2026-12-14

### 新增
- **自動重新整理（啟動時與執行中）+ 等待新遊戲的待機／暫停模式：**
  - **啟動即更新：** 在 **⏱ 遊玩時間** 或 **🏆 成就** 點擊 **▶ 開始** 時，一律先載入最新 Steam 遊戲庫（含成就進度），立即納入新遊戲。
  - **執行中定時自動更新（`auto_refresh_minutes`，預設 `3 分鐘`，`0 = 關閉`）：** 執行或待機期間自動於背景更新遊戲庫並將新遊戲立即排入佇列。
  - **Free Packages 即時喚醒：** 當 **🎁 Free Packages** 領取到新遊戲時，自動觸發背景更新並即時喚醒 **🏆 成就** 與 **⏱ 遊玩時間**。
  - **待機／暫停模式（`watch_for_new_games`，預設開啟）：** 所有待處理遊戲完成後自動進入 **⏸ 待機**（琥珀色徽章 + 下次檢查倒數）等待新遊戲，直到手動點擊 **■ 停止**。執行期間也可直接點擊 **重新載入**。

## [0.2.4] – 2026-12-14

### 新增
- **虛擬化完整目錄表格（`src/steam_idle/virtual_table.py`）– 以 60 FPS 流暢捲動瀏覽所有免費套件：**
  - **🎁 Free Packages：** 徹底移除原有的 450 列顯示上限。所有已載入與匯入的套件（10,000–66,000+ 筆）現全部進入可捲動清單——依「進行中 → 全部待領取 → 全部已新增/略過 → 全部已擁有」排序——並新增 **`#`** 排名欄與即時可見列範圍顯示。
  - **⏱ 遊玩時間與 🏆 成就：** 遊戲庫總覽表同步採用 `VirtualTable`，即使超過 10,000 款遊戲依然滑順。
  - **本機擁有狀態快取：** 將 `packageinfo.vdf` 查詢結果快取 30 秒，即時串流載入 66,000+ 個套件時介面不卡頓。

## [0.2.3] – 2026-12-14

### 新增
- **全 3 種模式的自適應學習 ETA（`eta.py` + 持久化 `eta_stats.json`）：**
  - **⏱ 遊戲時數：** 啟動前與執行中皆顯示剩餘時間及預計完成日期/時間（結合 32 槽位池，無限模式顯示 `∞`）。
  - **🏆 成就：** 結合未解鎖成就數、延遲設定及實測開銷計算，並從`粗略` → `學習中` → `精確`持續收斂。
  - **🎁 Free Packages：** 專屬 **ETA** 卡片，初始提供粗略估算，前 90 秒內建防突刺保護，並將多小時/多日真實節奏持久化至 `eta_stats.json`（重啟不遺失），同時於 `⚡ Load ALL` 期間顯示即時掃描 ETA。

## [0.2.2] – 2026-12-13

### 新增
- **共享 32 槽位池（`SteamSlotPool`）與完全獨立啟停：** **⏱ 遊戲時數**、**🏆 成就** 與 **🎁 Free Packages** 現可分別獨立啟動與停止；當佔用達 `32 / 32` 時，設定與頂部狀態列會即時警告額外開啟的真實遊戲將不再記錄時數。
- **單輪最大時數 `0 = 關閉` 與無限模式（`∞`）：** 設為 `0` 時僅依目標時數執行；兩者皆為 `0` 時進入無限模式直至手動停止（附明確提醒）。
- **即時串流載入全部 Free Packages + 本機磁碟快取（`free_cache.json`）：** 移除 250 筆與 `x/50` 限制，即時載入並動態排序所有符合套件，快取至「文件」資料夾以利秒開。

### 變更
- **移除了 設定 → 額外選項 中舊的「解鎖成就」核取方塊：** 掛時數與解成就徹底分離。

## [0.2.1] – 2026-12-13

### 新增
- **冷卻自動檢測（`free_cooldown_probe_enabled`，預設每 60 秒一次）：**
  - 在 Steam 滾動 50 個/小時冷卻期間定期以首個被拒項目測試是否已恢復，若提前解鎖則立即繼續，無需白等 61 分鐘。
- **冷卻結束後從頭無損重試：** 所有因冷卻或連續 HTTP 500 被拒的遊戲皆會保留，冷卻結束後依成就數降序從清單最開頭重新開始，不遺漏任何遊戲。

### 變更
- **🎁 Free Packages 移入概覽作為第 3 個子檢視（`⏱` / `🏆` / `🎁`）：** 概覽與搜尋篩選區更精簡；Web 工作階段及自動流程/冷卻設定統一移至**設定**頁（附一鍵跳轉按鈕）。

## [0.2.0] – 2026-12-13

### 新增
- **🎁 免費套件詳細即時總覽：** 6 欄彩色即時表格（含原因/詳情）、進度條與冷卻倒數橫幅。
- **`🏆 最多成就優先` 排序：** 快速取得未擁有免費遊戲的精確成就總數並依降序優先領取。
- **✔ 測試工作階段按鈕：** 直接驗證 `store.steampowered.com/account/licenses/` 登入狀態並顯示帳號名稱。

### 修正
- **改用真正的 `CookieJar`：** 修正造成商店頁面全部被略過的 302 重新導向迴圈，準確解析 `AddFreeLicense(subid)`。
- **可靠的 50/小時 冷卻偵測：** 辨識 HTTP 429、代碼 53/84 與連續 3 次拒絕，絕不將限流項目永久寫入 `claimed_free.json`。

## [0.1.9] – 2026-12-13

### 新增
- **🎁 免費套件與自動流程分頁（背景持續執行，絕不會像瀏覽器分頁一樣暫停）：**
  - 詳細 Steam 商店搜尋與一鍵預設（**全部免費套件**、**全部不含試玩**、**不含試玩 + 含成就**、**僅遊戲 + 含成就**），支援類型、成就/交換卡片、關鍵字篩選與即時預覽。
  - 支援貼上 **SteamDB**（`steamdb.info/freepackages/`）腳本或 SubID 清單，透過 `packageinfo.vdf` 立即略過已擁有套件。
  - 遵守每小時 **50 個**上限與自動冷卻，串聯 **1. 新增免費套件 → 2. 重新載入收藏庫 → 3. 解鎖成就 → 4. 掛時數** 與可選連續循環；Cookie 預設僅留存於記憶體。

## [0.1.8] – 2026-12-13

### 新增
- **自動清理 Steam 殘留（`cleanup_steam_leftovers`，預設開啟）：** 未安裝的遊戲結束後，自動刪除空資料夾 `steamapps/shadercache/<appid>`（0 個檔案）與孤立登錄檔項目 `HKCU\Software\Valve\Steam\Apps\<appid>`，絕不更動實際已安裝的遊戲。
- **設定中的一鍵維護按鈕：** **🧹 立即清理 Steam 殘留** 與 **🔄 重新啟動 Steam**（不登出帳號的安全重啟，立即清除 Steam 記憶體中暫時的「已安裝」顯示）。
- 於總覽、設定與日誌加入清楚提示：未安裝遊戲磁碟占用 0 位元組，重新啟動 Steam 即可恢復正常。

### 變更
- 背景 Worker 不再設定 `SteamOverlayGameId`，避免 Steam 內嵌介面不必要地掛載背景程序。

## [0.1.7] – 2026-12-13

### 新增
- **API 金鑰與 SteamID64 改為選填（免設定開箱即用）：**
  - 未輸入 Steam Web API 金鑰時，程式會自動從 `config/loginusers.vdf`（或 `userdata/`）偵測目前帳號，直接從本機 Steam 用戶端快取載入完整收藏庫，並於 1 秒內從 `appcache/stats/*.bin` 讀取本機快取的成就數量。
  - 已填入 API 金鑰時維持**混合模式**（Web API + 本機快取），享有跨裝置雲端時數與完整的成就總覽。
- 設定中新增即時**目前模式**提示與 **ℹ️ 優缺點比較** 視窗，並於 `README.md` 補充比較表。

### 變更
- 未設定 API 金鑰的首次啟動不再強制跳至設定頁，而是立即載入本機 Steam 收藏庫。

## [0.1.6] – 2026-12-13

### 新增
- 為成就模式新增獨立的**同時執行遊戲數（1–32）**設定（`achievements_max_parallel`，預設：**1**），與掛時數模式的並行上限完全分離。
- 即時預覽、確認對話框與**執行中**卡片現在都會顯示成就模式專屬的並行上限。

## [0.1.5] – 2026-12-13

### 修正
- 在 **🏆 成就** 檢視下點擊 **Start** 現在會直接啟動成就解鎖模式（不再跳回時數檢視），按鈕文字也會隨目前檢視自動切換。
- 在 **設定 → 成就解鎖節奏** 下方新增即時預覽說明，一眼看懂 `每款上限（0 = 全部）` 與 `間隔（秒）`。
- 啟用成就的掛時數模式現在會跳過沒有未解鎖成就的遊戲，且受伺服器保護的成就不再讓遊戲永遠無法標記完成。

## [0.1.4] – 2026-12-13

### 新增
- 與時數總覽並列的完整**成就總覽**，可直接在總覽頁一鍵切換（**⏱ 時數** | **🏆 成就**）：
  - 完整呈現收藏庫所有遊戲（執行中、仍有未解鎖成就且接近 100% 優先、已完成 100%、無成就、已排除與已篩選），附帶 `已解鎖 / 總數`、進度條與狀態。
  - 透過 Steam 批次 API（`GetTopAchievementsForGames`）在背景快速載入全庫成就進度，並於每次解鎖時即時更新進度條與表格。
- **顯示清單**現在會依目前檢視模式顯示時數佇列或尚有未解鎖成就的遊戲清單。

### 變更
- **🏆 僅解鎖成就**模式會自動略過已達 100%（及 0 成就）的遊戲，避免啟動多餘工作程序，並自動切換至 **🏆 成就** 檢視。

## [0.1.3] – 2026-12-13

### 新增
- 成就解鎖節奏設定（同時適用於**僅解鎖成就**與掛時數模式）：
  - **每款遊戲上限**（`--achievements-max`，`0 = 全部`）：限制單次執行中每款遊戲最多解鎖的成就數；仍有未解鎖成就的遊戲不會標記為完成於 `achievements_done.json`，下次可接著繼續。
  - **間隔（秒）**（`--achievements-delay`，`0 = 立即`）：每解鎖一項成就後等待指定秒數，並在每次單獨解鎖後立即呼叫 `StoreStats()` 以留下不同時間戳，且按下停止可立即中止。
- 設定中可選擇的共用**資料夾**（預設 `Documents\Steam Idle Automation`，安裝版、可攜版 `.exe` 與原始碼執行共用設定），支援**文件（共用）**、**程式旁（可攜）**、**AppData** 與**自訂資料夾…**，附**瀏覽**與**開啟**按鈕，首次啟動自動匯入既有資料。

### 變更
- 設定分頁現支援捲動，確保在小螢幕或高 DPI 縮放時儲存與重設按鈕始終可點擊。

## [0.1.2] – 2026-12-13

### 修正
- 成就解鎖現已支援未匯出 `SteamAPI_SteamUserStats_v011` 或 `SteamUserStats()` 的 SDK 1.35–1.49 `steam_api64.dll`：封裝層現在會依據 DLL 匯出符號精確判別 ABI 版本，並透過 `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` 取得 `ISteamUserStats`。
- `load_stats()` 現在會等待 Steam 回傳使用者真實的成就狀態（而非僅回傳數量），必要時會在處理回呼後重試一次 `StoreStats()`，且自動尋找 DLL 時會略過缺少扁平 API 的極舊 DLL。

## [0.1.1] – 2026-12-13

### 修正
- Windows 發行工作流程現改以 `python packaging/build.py --smoke-test`（`subprocess.run`）取代 PowerShell 執行 `.exe` 冒煙測試，確保可攜版 `.exe` 與安裝版 `Setup.exe` 可穩定上傳至 GitHub Releases。

## [0.1.0] – 2026-12-13

### 新增
- 本機 Steam 用戶端快取讀取器（`appcache/appinfo.vdf`、`appcache/packageinfo.vdf` 與 `userdata/<id>/config/localconfig.vdf`）：可找出 Steam Web API 遺漏的免費授權、未遊玩或遊玩時間極短的遊戲以及擁有的應用程式/工具，並帶入真實本機遊玩時數與成就資訊。
- 開箱即用的 Windows 執行檔——無需安裝 Python：
  - **可攜版（Portable）**（`SteamIdleAutomation-v0.1.0-portable.exe`）：單一獨立 `.exe`，將設定、進度與日誌直接儲存在同目錄。
  - **安裝版（Installer）**（`SteamIdleAutomation-v0.1.0-setup.exe`）：具備開始功能表捷徑、選用桌面圖示與解除安裝程式的 Inno Setup 安裝檔，使用者資料儲存在 `%APPDATA%\Steam Idle Automation`。
- 從已安裝的 Steam 遊戲中自動尋找 `steam_api64.dll`（優先選用支援成就的現代 64 位元 DLL；手動放在程式旁的 DLL 仍具最優先權）。
- 應用程式圖示（`assets/icon.ico`）、本機建置腳本（`packaging/build.py`）與 GitHub Actions 的自動 Windows 發行建置。

### 變更
- 封裝後的執行檔改以 `--worker` 啟動背景工作程序，而非 `python -m steam_idle.worker`。
- 日誌中的收藏庫摘要現在會統計所有本機找到的應用程式與工具，不再僅限已安裝項目。

## [0.0.9] – 2026-12-13

### 新增
- 更多來源：免費授權（`include_free_sub`）、尚未經 Valve 審核的遊戲、任何 Steam 遊戲庫資料夾中已安裝的所有應用程式/工具/軟體，以及自訂 AppID。
- 概覽中的篩選：遊戲、免費、應用程式與工具、自訂 AppID，以及名稱搜尋。只有通過篩選的項目才會執行。
- 🔄 重新載入按鈕；開啟視窗時自動載入遊戲庫。

### 變更
- 概覽一律顯示整個遊戲庫：每個項目的類型、時數（已玩 / 目標）、百分比進度與狀態（執行中、等待中、未開始、已完成、已排除、已篩除）。執行中的排在最前。
- 整體進度條現在涵蓋整個遊戲庫（已排除與已篩除的項目不計入）。

### 修正
- 載入遊戲庫時的錯誤訊息可能導致視窗當掉而不是顯示出來。

## [0.0.8] – 2026-12-13

### 新增
- 「🏆 僅成就」按鈕：為每款有成就的遊戲解鎖全部成就，不刷遊戲時數。每款遊戲只開啟幾秒，同時執行數不超過設定值。排除清單仍然有效；沒有成就的遊戲會被略過。
- 獨立的進度檔案 `achievements_done.json`；完成清單顯示每款遊戲解鎖的成就，記錄顯示本輪總數。
- Worker 選項 `--achievements-only`。

## [0.0.7] – 2026-12-13

### 變更
- 「超過以下時數則略過」現為 **目標遊戲時數**：每款遊戲只執行到略超目標（+6 分鐘緩衝），例如已玩 12.5 小時、目標 13 小時 → 執行 0.6 小時。「每款遊戲的時數」現為單輪上限。
- 佇列從最接近目標的遊戲開始。清單顯示每款遊戲將執行多久，剩餘時間估算使用每款遊戲各自的時長。
- 被上限截斷的遊戲不會標記為已完成，下一輪繼續執行。

## [0.0.6] – 2026-12-13

### 新增
- 即時概覽：顯示執行中遊戲的狀態、已執行時間、剩餘時間和進度條的表格；執行中、等待中、已完成和總剩餘時間卡片；整體進度條；「接下來」和「本輪已完成」清單。
- 具分頁（概覽、設定、記錄）的現代深色設計。

### 變更
- 設定已分組並附說明；測試 AppID 欄位明確標示僅供測試按鈕使用，概覽頁說明「開始」會自動載入整個遊戲庫。

## [0.0.5] – 2026-12-13

### 新增
- 圖形介面（`start.bat`）：API 金鑰（隱藏）、SteamID64、每款遊戲時數、同時執行數量、時數上限、排除清單、成就和語言等欄位；測試、顯示清單、開始、停止和重設已完成清單等按鈕；即時記錄和狀態列。
- 透過 `IPlayerService/GetOwnedGames` 載入遊戲庫（包含玩過的免費遊戲），金鑰錯誤或個人檔案不公開時提供清楚的訊息。
- 最多同時執行 32 款遊戲的佇列，略過已完成、已排除及遊玩時數過長的遊戲；進度儲存於 `done.json`，設定儲存於 `config.json`。
- 清單檢視中顯示預估總時數。
- 按下停止或關閉視窗時正常結束所有遊戲。
- 記錄檔 `steam_idle.log`（介面）和 `test_worker.log`（測試指令碼）。

## [0.0.4] – 2026-12-13

### 新增
- 背景工作程序 `steam_idle.worker`：透過 `steam_api64.dll`（ctypes）以遊戲的 AppID 向 Steam 註冊，執行設定時間後正常關閉。
- 支援不同的 SDK 版本（`SteamAPI_InitFlat`、`SteamAPI_Init`、`SteamInternal_SteamAPI_Init`；ISteamUserStats v010–v013 及舊版存取方式；選用的 `RequestCurrentStats`）。
- 選用解鎖所有成就（`--achievements`，預設關閉）。
- 可透過停止檔案、父程序監控或 Ctrl+C 停止。
- `test_worker.bat`：按兩下即可用 AppID 480（Spacewar）測試 2 分鐘。
- 使用模擬 Steam 函式庫的自動化測試及測試工作流程。

## [0.0.3] – 2026-12-13

### 修正
- 由於 `actions/checkout` 不支援 SHA-256 儲存庫，發布工作流程現改為直接使用 git 取得程式碼。

## [0.0.2] – 2026-12-13

### 新增
- 專案架構：README、MIT 授權條款、`.gitignore`、更新日誌。
- 自動發布與封裝工作流程（GitHub Actions）。
- 安裝指南和路線圖。
- README 和更新日誌的 16 種語言翻譯（`docs/i18n/`）。

## [0.0.1] – 2026-12-13

### 新增
- 首次提交：包含 README 的儲存庫。
