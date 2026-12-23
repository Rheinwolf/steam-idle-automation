# 安裝

## 1. 選擇正確的檔案

開啟 [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases)，下載適合你係統的檔案（`X.Y.Z` 為版本號）：

| 系統 | 檔案 | 說明 |
|---|---|---|
| Windows – 兩個程式 | `SteamIdleAutomation-vX.Y.Z-Windows-Setup.exe` | 適用於兩個程式和兩種架構 (x64/ARM64) 的一個動畫安裝程式，勾選你想要的 |
| Linux – 兩個程式 | `…-Linux-Setup.run` | 兩個程式共用一個安裝程式：`sh <檔案>`，選擇 Python、Flutter 或兩者；顯示全新安裝或更新；有動畫，自動選擇 x86_64 或 ARM64 |
| macOS – 兩個程式 | `…-macOS-Setup.dmg` | 兩個 App 放在一個磁碟映像中：把需要的拖到*應用程式* |
| Windows – Flutter | `…-Flutter-Dart-Setup.exe` / `…-Flutter-Dart-Portable.exe` | 安裝程式 / 單檔案，免安裝 |
| Windows – Python | `…-Python-Tkinter-Setup.exe` / `…-Python-Tkinter-Portable.exe` | 安裝程式 / 單檔案，免安裝 |
| Windows ARM64（如 Snapdragon） | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` | 視窗為原生 ARM64；Steam 部分在 Windows 的 x64 模擬中執行 |
| macOS（Apple Silicon） | `…-Python-Tkinter-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` | 拖到*應用程式* / 解壓後啟動 |
| Linux x86_64 / Steam Deck | `…-linux-amd64.deb`、`…-linux-x86_64.tar.gz`、`…-linux-x86_64-Portable.AppImage` | 軟體包 / 帶 `install.sh` 的壓縮包 / 單檔案 |
| Linux arm64 | 同上，帶 `arm64` | |
| Android | `…-Android.apk` | 手機應用，見[手機遙控](zh-TW-Phone-Remote) |
| iPhone | `…-iOS-unsigned.ipa` | 用 Sideloadly 安裝 |
| 原始碼 | `steam-idle-automation-….zip` | 用 `start.bat` / `./start.sh` 啟動 |

**Setup 還是 Portable？** Setup = 像普通程式一樣安裝，帶開始選單項和解除安裝程式。Portable = 一個可以放在任何地方（包括 U 盤）的檔案；刪掉就沒了。

## 2. 安裝

- **Windows 安裝程式：** 按兩下，確認 Windows 的提問（UAC），一直點選 *下一步* 直到 *完成*。之後執行較新的安裝程式會直接更新程式：略過授權和資料夾頁面，只顯示 *保留桌面捷徑*（如果捷徑現在在桌面上則已勾選——取消勾選即刪除）。如果程式正在執行，安裝程式會先詢問並將其關閉（先溫和，6 秒後強制）。
- **Windows 安裝程式（動畫）：** `…-Windows-Setup.exe` 為每個程式顯示是全新安裝還是更新，先關閉正在執行的程式，並在複製時即時顯示檔案清單。如果動畫無法啟動（或使用 `/VERYSILENT`），則執行傳統精靈。表中的所有其他檔案——個別安裝程式、可攜版、macOS、Linux——都在發行頁面的 `…-All-Files.zip` 中。
- **更整潔的發行頁面 (3.9.4)：** 每個平台一列，分別有 Setup 和 Portable 兩個框。新增：每個平台一個包含兩個程式的 `…-Portable.zip`。Mac 和 iPhone 檔案會在發行後補上。
- **Linux 安裝程式（.run）：** `sh SteamIdleAutomation-vX.Y.Z-Linux-Setup.run`。從 4.0.3 起，x86_64 與 ARM64 共用一個檔案，並使用與 Windows 相同的動畫視窗。沒有桌面或視窗無法開啟時，會由簡單選單詢問（`--classic` 一律使用該選單）。為每個程式顯示全新安裝或更新，詢問要安裝哪個（視窗或文字選單），先關閉正在執行的程式，並安裝到你的家目錄（不需 `sudo`）。不詢問：`--yes --all`（或 `--python` / `--flutter`）。
- **Windows Portable：** 雙擊 `.exe`。SmartScreen 可能會警告（「未知釋出者」）——*更多資訊 → 仍要執行*。
- **macOS：** 開啟 `.dmg`，把應用拖進*應用程式*。首次啟動：右鍵 → **開啟**（應用未經 Apple 簽名）。或在終端中：`xattr -cr /Applications/SteamIdleAutomation.app`。
- **Linux .deb：** `sudo apt install ./SteamIdleAutomation-….deb`
- **Linux .tar.gz：** 解壓後執行 `./install.sh`（無需 `sudo`）。
- **Linux AppImage：** 對檔案執行 `chmod +x`（或*屬性 → 允許執行*），然後雙擊。

## 3. 其他需要的東西

- **Steam 客戶端**，已執行並登入（用於掛機和成就）。
- 可選：用於精確雲端遊戲時間的 **Steam Web API 金鑰**——見[入門](zh-TW-Getting-Started)。
- 程式會**自動**使用 Steam 自己的 `steamclient64.dll`（`steamclient.so` / `steamclient.dylib`），無需安裝任何遊戲。某款遊戲的 `steam_api64.dll` 只是設定中的除錯選項。

## 更新

每個程式啟動時都會檢查新版本（可關閉：`check_updates`）。它先顯示兩個程式的共同變更，再顯示自己的變更，並且只下載自己的檔案。

**自 3.6.8 起 – 不需安裝程式，幾秒內更新：** 找到的更新會在背景下載（`…-Update.zip`，設定 `update_mode`）。接著出現 **⟳ Update now**；點一下即可替換程式檔案，並在幾秒內重新啟動應用程式。正在執行的遊戲時數和成就遊戲不會中斷，由新版本接手。可攜版會在第一次更新時移入旁邊的 `Steam Idle Automation (Python)` / `(Flutter)` 資料夾。

**自 3.9.3 起——為所有使用者安裝（Program Files）時也可以：** Windows 會詢問一次是否允許程式進行變更；選擇*是*後更新方式相同，不需要 Setup，遊戲繼續執行。資料就放在程式旁邊的副本以及從原始碼執行的副本仍使用 Setup 或下載頁面。

**4.2.0 – 像手機一樣的自動更新:** **三個等級：** 關閉、僅下載並通知（與以前相同），或自動安裝。正在執行的遊戲繼續執行；視窗消失幾秒後回到原來的位置，如果原本是隱藏的則保持隱藏。 **合適的時機：** 自動安裝會等到你有一段時間沒有使用程式。也可以選擇：電腦前沒有人、沒有遊戲在執行、僅在啟動後不久，或立即安裝，還可以限定時段。安裝前會先出現帶有「*稍後*」的提示，失敗過的版本絕不會自動重試。 **何時以及多久檢查一次：** 從每分鐘到每隔幾個月，或在固定的日期和時間。間隔較短時只讀取最新版本的編號，因此不會達到 GitHub 的限制。 **不再有 Windows 詢問：** 如果程式是為所有使用者安裝的，可以在設定中一次性允許更新。之後 Windows 工作排程器中的一個工作只做一件事：從 GitHub 下載本程式最新的完成版本，檢查並替換。你可以隨時收回許可，程式本身仍然不使用系統管理員權限執行。 **最後一次點擊：** 升級到 4.2.0 這一步仍需要你操作。所有選項都在 `config.json` 中（`update_mode`、`update_check_*`、`update_install_when` 等）。

**4.2.3 – 自動更新與 Free Packages:** **Free Packages 不再阻礙更新：** 執行中的 Free Packages 即使只是在等待 Steam 的暫停結束，也被視為忙碌，而這往往要好幾個小時，所以自動更新一直輪不到。現在更新會在這段暫停期間安裝；如果正在領取禮包，最多等待十分鐘。 **從原處繼續：** 更新後，Free Packages 會帶著剩餘的暫停時間和已領取的禮包數量自動繼續。

**4.2.4 – 更新後的 Free Packages:** **未儲存登入也會繼續：** 如果沒有開啟記住 Steam 登入，更新後 Free Packages 可能一直處於關閉狀態，因為程式的兩個部分會同時從迷你瀏覽器讀取登入資訊並互相干擾。現在一個會等待另一個。 **啟動慢也沒關係：** Flutter 應用程式會等到遊戲庫和登入都就緒，而不是悄悄略過 Free Packages。

**4.2.5 – 遊戲時間只計算一次:** **更新之後：** 更新期間繼續執行的遊戲重新顯示正確的時數。以前，已經玩過的時間可能被計算兩次，實際只有 22 小時的遊戲會顯示 29.5 小時。遊戲始終在正確的時間結束，只是顯示有誤。在 Flutter 應用程式中，只有從 0 小時開始的遊戲受影響。 **停止或暫停之後：** 執行時間不再疊加到 Steam 已經更新的時數上。以前，這類遊戲會被當作已完成，在下次啟動時被略過，直到重新啟動程式。

**4.3.7 – 應用程式監視自己的遊戲時間:** **自動發現：** 應用程式每 10 分鐘向 Steam 查詢其記錄的時數。如果遊戲在執行卻兩小時沒有增加時間、個別遊戲沒有計時，或與 Steam 相差超過 3 小時，就會提醒你。訊息會出現在記錄、電腦和手機上，恢復後也會通知。 **幾乎沒有誤報：** Steam 經常延遲更新。因此只計算真正的執行時間，需要連續多次檢查異常才會提醒；暫停、電腦睡眠或 Steam 沒有回應後會重新開始等待，應用程式還會學習 Steam 平時的延遲。 **由你決定：** 所有限制都在設定的「絆線」中。如果願意，應用程式可以把沒有計時的遊戲重新啟動一次。需要 Steam Web API 金鑰；從家庭借來的遊戲無法檢查。

**4.1.6 – 安裝程式可在遊戲執行時更新:** **遊戲繼續執行：** 遊戲執行時也可以啟動新的 Windows 或 Linux 安裝程式。程式交出正在執行的遊戲，只關閉自己的視窗；安裝程式替換檔案後，程式會自動以新版本回來並重新接手遊戲。 **安全的退路：** 如果程式沒有回應或開啟了兩個視窗，安裝程式會像以前一樣先詢問並關閉程式。即使安裝被取消或當掉，程式也會回來。 **從下一次更新開始：** 正在執行的程式必須是 4.1.6 或更新版本。用安裝程式升級到 4.1.6 時，程式會最後一次被關閉。

**4.1.4 – 可查看完整更新日誌的更新視窗:** 不再有空的更新： 新版本出現在 GitHub 上的時間比其 Windows 檔案早 10 到 30 分鐘。在這段時間裡，程式只能提供下載頁面。現在它會選擇最新的已完成版本，說明還有更新的版本正在建置，並自動再次檢查。 顯示所有版本的大視窗： 先列出你的版本之後的所有版本，下面是更早的版本，並可搜尋。沒有更新時也能開啟（設定中的「更新日誌」）。 使用你的語言： 文字來自 GitHub 上已翻譯的更新日誌，缺少翻譯的部分顯示英文。內容儲存在快取資料夾中，離線也能閱讀。

## 解除安裝

Windows：*設定 → 應用 → Steam Idle Automation (…) → 解除安裝*。`文件/Steam Idle Automation` 中的設定和進度會保留；想全部刪除就手動刪掉該資料夾。
