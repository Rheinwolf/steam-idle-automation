# 常見問題與故障排除

## 問題

**我會被封號嗎？**
對 Steam 來說，掛機本身就和遊戲在後臺執行一樣。Valve 的 VAC 針對的是多人遊戲中的作弊——所以反作弊遊戲預設被排除。解鎖成就可能違反個別遊戲的規則。只用於你自己的賬戶，風險自負。

**遊戲必須安裝嗎？**
不必。只有*一款*已安裝的遊戲有用，因為要借用它的 `steam_api64.dll`——而自 0.7.3 起連這也不需要了（Steam 自己的 `steamclient64.dll`）。

**期間我能正常玩遊戲嗎？**
能。自 0.7.2 起，你自己玩的時候掛機會暫停。好友可能會看到掛機的遊戲顯示為「正在玩」。自 1.5.2 起，你在其他裝置（例如 Steam Deck）上玩時也會暫停。

**可以使用多個 Steam 帳戶嗎？**
可以，從 1.5.9 起：*設定 → Steam 帳戶* 可以在 Steam 已經記住的帳戶之間不需密碼切換。同一時間只能登入一個帳戶，所以也只有一個帳戶在掛機。

**為什麼是 30 款而不是更多？**
Steam 每個賬戶最多同時 32 款。30 款給你留出餘地。

**電腦必須一直開著嗎？**
是的，只有程式執行時才計算遊戲時間。隨時停止、隨時繼續——進度會儲存。

**電腦版 Flutter 程式已停止**
它的最後版本是 v2.2.8，仍可在[單獨的頁面](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8)取得。已安裝的副本可以繼續使用，但不再收到更新。設定與進度是共用的：安裝此版本中的程式即可繼續。手機應用程式會保留，並隨每個版本提供。

**我關閉後程式去哪了？**
選擇 *視窗 X 按鈕：在時鐘旁繼續執行* 時，它會繼續掛機，並以小圖示留在工作列右下角的通知區域（可能在 ^ 箭頭裡）。點擊查看概覽；透過選單重新開啟視窗或 *結束*。在 *設定 → 附加* 中變更。

**我發現了一個錯誤 / 安全問題。**
錯誤：請寫信告訴我們，見[協助與聯絡](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/zh-TW/SUPPORT.md)。安全問題請私下回報，見[安全政策](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/zh-TW/SECURITY.md)。

**可以問 Claude、ChatGPT 或其他 AI 目前進度嗎？**
可以：*設定 → AI 助理（MCP）*，見 [AI 助理](zh-TW-AI-Assistants)。

**程式支援哪些語言？**
Python 程式支援 17 種：英語、德語、法語、西班牙語、義大利語、葡萄牙語（巴西）、荷蘭語、波蘭語、俄語、烏克蘭語、土耳其語、日語、中文（簡體和繁體）、韓語、阿拉伯語和印地語 (1.4.0)。選擇 *設定 → 語言：Auto / System* 時跟隨 Windows 顯示語言，若沒有該語言則使用英語。變更在重新啟動後生效。 **隨時可以改變主意：** 在「設定 → 語言 → 管理語言」中按一下就能取得更多語言，或移除不需要的語言，不必重新安裝，也不必有系統管理員權限。已選擇但缺少的語言會自動取得，此功能可以關閉。 (3.6.0) **從 17 種語言到 29 種：** 程式現在也支援 Bahasa Indonesia、Tiếng Việt、ไทย、বাংলা、اردو。Android 和 iPhone 應用程式以及瀏覽器擴充功能同樣支援，每種語言還有自己的 README。 (3.6.3)**放進去就有：** 把語言檔案放進 `languages`，或把字型放進 `fonts`，下次啟動後就能選用。刪掉就沒了。其他什麼都不用改。 (3.6.5)

## 問題排查

| 問題 | 解決辦法 |
|---|---|
| 視窗蓋住了整個螢幕 | **離開全螢幕** – 返回視窗：點此按鈕、按 F11 或 Esc、按兩下標題列，或拖曳標題列。 (3.7.7) |
| 測試時 Steam 裡什麼都沒顯示 | Steam 在執行並已登入嗎？是同一個 Windows 使用者嗎？檢視 📜 日誌 選項卡。 |
| 「Steam init failed」（退出程式碼 3） | Steam 沒執行，或這款遊戲拒絕（部分遊戲）。會被跳過。 |
| 「DLL 問題」（退出程式碼 2） | 找不到 Steam 的 `steamclient64.dll` → 在設定中檢查 Steam 資料夾，或把 `steam_library` 設為 `game` 並隨便安裝一款小型 Steam 遊戲。 |
| 只有約 600 款而不是全部 | 更新到 0.5.4+（Steam 新的 appinfo 分片）。新增 API 金鑰以獲得完全準確的結果。 |
| 遊戲時間看起來太高 | 只是顯示問題——已在 0.7.9 修復。Steam 自己的數字是對的。 |
| Free Packages：「rate limited」 | Steam 的限制（約 90 分鐘 30 次）。程式會自動等待。 |
| Free Packages：HTTP 403 | 該包對你的賬戶/地區被封鎖；會被跳過。如果*全部*失敗：重新登入。 |
| 登入視窗立刻關閉 | Edge/Chrome 更新；再試一次，或換個瀏覽器。 |
| 按下 *檢查更新* 時視窗凍結（Python，1.2.5–1.4.3） | 已在 1.4.4 修正。請用發布頁面上的 Windows Setup 安裝一次 1.4.4（不要透過更新視窗）。 |
| Steam 個人檔案檢查一次又一次從我的收藏庫重新開始 | 已在 1.4.6 修正: 答案至少 7 天內保持新鮮。*主題與設定 → 快取和 Steam 目錄* ③ 顯示兩個階段。 |
| 執行期間成就數量過高（Python，2.1.7 及更早） | 已在 2.1.8 修正。只是顯示的數字有誤，沒有多解鎖任何成就。 |
| 「應用程式詳細資料」快取只有幾十個項目 | 正常: 它只在領取免費套件時視需要填入，針對 Steam 目錄無法回答的應用程式。 |
| 手機連不上 | 同一 Wi-Fi？防火牆已允許？遙控已開啟？地址正確（不是 127.0.0.1）？在外面：*外出時：經由 Cloudflare（無需 VPN）* / Tailscale。 |
| 瀏覽器警告證書 | 正常（自簽名證書）。繼續一次即可。 |
| Defender / SmartScreen / 防毒軟體警告（「Trojan」「Wacatac」） | 誤報：程式沒有程式碼簽章，並以 PyInstaller 打包。只從官方 Releases 頁面下載，並核對頁面顯示的 SHA-256。然後在 Windows 安全性中按 *允許*，並到 [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) 回報（*Incorrectly detected*）。 |
| macOS：「應用已損壞」 | `xattr -cr /Applications/SteamIdleAutomation.app` |

## 日誌

📜 日誌 選項卡 → *開啟日誌檔案*。把級別設為 *全部*（`debug_log_level: all`）即可看到每一步。機密資訊會自動隱藏，所以你可以附上日誌片段，見[協助與聯絡](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/zh-TW/SUPPORT.md)。
