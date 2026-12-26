# <img src="../../../assets/icon.png" alt="" width="64" align="center"> Steam Idle Automation

<!-- badges:start -->
[![Build](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/release.yml?branch=main&label=Build&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/release.yml?query=branch%3Amain)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/tests.yml?branch=main&label=Tests&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/tests.yml?query=branch%3Amain)
[![Updated](https://img.shields.io/github/last-commit/Rheinwolf/steam-idle-automation/main?label=Updated&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/commits/main)
[![Downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![License](https://img.shields.io/github/license/Rheinwolf/steam-idle-automation?label=License&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/blob/main/LICENSE)

[![Languages](https://img.shields.io/badge/Languages-17-blue?logo=googletranslate&logoColor=white)](https://github.com/Rheinwolf/steam-idle-automation/tree/main/docs/i18n)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20Android%20%7C%20iOS-8a2be2)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Wiki](https://img.shields.io/badge/Read-wiki-ff69b4?logo=github)](https://github.com/Rheinwolf/steam-idle-automation/wiki)

[![Stable](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?label=Stable&logo=github&color=blue)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: released](https://img.shields.io/github/release-date/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/latest/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)

[![Newest build](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?include_prereleases&sort=semver&label=Newest%20build&logo=github&color=orange)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: released](https://img.shields.io/github/release-date-pre/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: downloads](https://img.shields.io/github/downloads-pre/Rheinwolf/steam-idle-automation/latest/total?sort=semver&label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
<!-- badges:end -->

> 🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · **繁體中文** · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md)

> ℹ️ 這是翻譯版本，以英文版本為準。

一個具有圖形介面、針對**你自己的** Steam 遊戲庫的一體化工具箱：累計遊戲時數、依你選擇的節奏解鎖成就（可選，預設關閉）、領取免費 Steam 套件，並提供更多 Steam 輔助功能——無需真正啟動遊戲，無需終端機，也無需手動編輯設定檔。它是適用於 Windows、macOS（Apple Silicon）與 Linux 的一個程式，另有可選的手機遙控（Android/iOS）。

> ✅ **最新版本 ([GitHub Releases](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)) – Windows x64、macOS Apple Silicon (ARM64)、Linux x86_64 與 Linux ARM64。** 提供全 4 平台開箱即用安裝包（Windows `.exe`、macOS ARM64 `.dmg`、Linux `.tar.gz` + `.deb`），支援本機/API 收藏庫、遊戲時數、成就（7 種排序）、內建登入的 Free Packages 以及共用資料夾 `Documents/Steam Idle Automation`。

<!-- tour:start -->
## 📸 看看裡面

<a href="../../../docs/screenshots/zh-TW/playtime.webp"><img src="../../../docs/screenshots/zh-TW/playtime.webp" alt="遊戲時數" width="100%"></a>

**遊戲時數:** 最多同時執行 30 款遊戲。綠色列表示正在執行，進度條顯示離目標還有多遠，頂部的卡片告訴你何時全部完成。

<table>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/zh-TW/achievements.webp"><img src="../../../docs/screenshots/zh-TW/achievements.webp" alt="成就" width="100%"></a><br>
<b>成就</b><br>
查看每款遊戲還差多少成就。解鎖預設為關閉；速度和順序由你決定。
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/zh-TW/free-packages.webp"><img src="../../../docs/screenshots/zh-TW/free-packages.webp" alt="免費套件" width="100%"></a><br>
<b>免費套件</b><br>
尋找免費的 Steam 套件，並在 Steam 的限額內於背景領取。右側的篩選器決定你會得到什麼。
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/zh-TW/statistics.webp"><img src="../../../docs/screenshots/zh-TW/statistics.webp" alt="統計" width="100%"></a><br>
<b>統計</b><br>
你的總遊戲時數、距離下一個里程碑的倒數、你的等級以及預計達成日期。
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/zh-TW/designs.webp"><img src="../../../docs/screenshots/zh-TW/designs.webp" alt="外觀設計" width="100%"></a><br>
<b>外觀設計</b><br>
十種現成設計，或使用你自己的顏色。點一下，視窗立即改變。
</td>
</tr>
</table>

<sub>點擊圖片可查看大圖。圖片中的遊戲和數字皆為虛構。</sub>
<!-- tour:end -->

## 電腦上只有一個程式

Steam Idle Automation 是適用於 Windows、macOS 與 Linux 的 **一個程式**，各處視窗相同。

| | 🐍 **Steam Idle Automation** |
|---|---|
| Windows | `…-Setup.exe` / `…-Portable.exe` |
| Windows ARM64 | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` |
| macOS | `…-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` |
| Linux | `…-linux-….tar.gz` / `.deb` / `-Portable.AppImage` |
| 更新日誌 | [CHANGELOG.md](CHANGELOG.md) · [CHANGELOG-Python.md](CHANGELOG-Python.md) |

只有兩個更新檔 `…-Python-Tkinter-…-Update.zip` 仍保留舊名稱，讓 5.0.8 及更早版本能找到更新。Tkinter 本身自 4.7.0 起已移除。

**🧩 每個系統一個安裝程式：** Windows `…-Windows-Setup.exe`（有動畫，自動選擇 x64 或 ARM64）、Linux `…-Linux-Setup.run`（有動畫，自動選擇 x86_64 或 ARM64，用 `sh <檔案>` 啟動）與 macOS `…-macOS-Setup.dmg`。上表中的所有個別檔案（安裝程式、可攜版、套件）都在發行頁面的 `…-All-Files.zip` 中。

**🎒 Linux 與 Mac 可攜版:** `…-linux-x86_64-Portable.AppImage`(或 `-arm64-`)只有一個檔案——設為可執行(`chmod +x`,或 *內容 → 允許執行*)後按兩下即可,不需安裝。在 Mac 上解壓 `…-macos-arm64-Portable.zip` 並啟動 `SteamIdleAutomation.app`(第一次:右鍵 → **打開**,因為它沒有 Apple 簽署)。

程式會自行檢查更新。從 3.6.8 起無需安裝程式，幾秒即可更新：在背景下載 `…-Update.zip`，點擊 **⟳ Update now** 即可替換，執行中的遊戲不會中斷。

**電腦版 Flutter 程式已停止：** 它的最後版本是 v4.7.0，仍可在[單獨的頁面](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/last-flutter-pc-app)取得。已安裝的副本可以繼續使用，但不再收到更新。設定與進度是共用的：安裝此版本中的程式即可繼續。手機應用程式會保留，並隨每個版本提供。

## 功能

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

## 本機模式（無需 API 金鑰）vs Steam Web API 金鑰

| 比較項目 | ⚡ 僅本機 Steam 用戶端（無需金鑰） | ✔ Steam Web API 金鑰 + 本機快取 *（推薦）* |
|---|---|---|
| **設定** | 零設定——立即啟動，自動從 `loginusers.vdf` 偵測帳號 | 於 <https://steamcommunity.com/dev/apikey> 免費申請 |
| **私人 Steam 個人檔案** | ✅ 即使遊戲詳情設為私人也能正常使用 | ❌ 需要將 *遊戲詳情 → 公開* |
| **遊戲庫完整性** | 所有本機快取的已購/免費遊戲、應用程式與工具（`packageinfo.vdf` / `appinfo.vdf`） | 完整 Web API + 本機快取合併（不遺漏任何項目） |
| **遊玩時間準確度** | 同步至**本機**的本機遊玩時間（`localconfig.vdf`） | ✅ 跨所有 PC / Steam Deck 的精準**雲端時間** |
| **預先顯示成就數量** | 僅限已快取於 `appcache/stats/*.bin` 的遊戲（其餘顯示 `?`） | ✅ 預先取得**每款**遊戲的精準 `已解鎖 / 總數`（約 3 秒），自動跳過 100% 完成的遊戲 |
| **掛時數與解鎖成就** | ✅ 100% 相同（透過執行中的 Steam 用戶端 + `steam_api64.dll`） | ✅ 100% 相同（透過執行中的 Steam 用戶端 + `steam_api64.dll`） |

## 安裝（逐步說明）

1. **下載：**在專案頁面點選綠色的 **Code** 按鈕 → **Download ZIP**，或從 [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) 下載最新的 ZIP，解壓縮到你選擇的資料夾。
2. **取得 `steam_api64.dll`：**開啟你的 Steam 遊戲庫資料夾（例如 `C:\Program Files (x86)\Steam\steamapps\common`），在任一已安裝遊戲的資料夾中搜尋 `steam_api64.dll`，並將其**複製**到工具資料夾（與 `start.bat` 放在一起）。
3. **取得 API 金鑰：**開啟 <https://steamcommunity.com/dev/apikey>，登入後在網域名稱欄位填入 `localhost`，接受條款並點選**註冊**。請妥善保管金鑰。
4. **查詢你的 SteamID64：**在 Steam 用戶端點選右上角的使用者名稱 → **帳戶明細**。以 `7656119…` 開頭的 17 位數字就是你的 SteamID64。
5. **啟動：**按兩下 `start.bat`。輸入 API 金鑰和 SteamID64，點選 **Test (2 min)** 檢查 Steam 是否顯示遊戲正在執行，接著點選 **Show list** 查看將處理哪些遊戲以及需要多久，最後點選 **Start**。你可以隨時關閉視窗——執行中的遊戲會正常停止，下次啟動時會從上次中斷處繼續。`test_worker.bat` 仍可用於無介面的快速測試。

## 📱 手機遙控（3.0.0 新增）

用手機瀏覽器控制程式——不需要應用程式商店、不需要帳號、不經過雲端。

1. **在電腦上：** *設定 → 手機遙控 → 開啟*。會顯示一個 QR 碼和 8 位配對碼。
2. **在手機上（同一個 Wi-Fi）：** 用相機掃描 QR 碼。第一次啟動時 Windows 會詢問防火牆——點選 *允許存取*。
3. **像 App 一樣：** iPhone：*分享 → 加入主畫面*；Android：*安裝應用程式*。

你可以看到含進度與剩餘時間的總覽，啟動/停止 ⏱ 遊戲時數、🏆 成就和 🎁 Free Packages，含搜尋的清單，一鍵操作單一遊戲，並行遊戲數量，記錄以及通知（遊戲達到目標、已加入套件、執行完成）。

- **在外面：** 在電腦和手機上安裝 [Tailscale](https://tailscale.com/)，使用標示為 *Tailscale* 的位址（100.x.x.x）。
- **安全：** 預設關閉。每個請求都需要配對碼，輸錯 10 次會將該位址鎖定一分鐘，*新配對碼* 會中斷所有手機。成就只有在手機上確認後才會開始。
- **加密（3.2.1 新增）：** 連線使用 PC 自己建立憑證的 HTTPS；App 透過 QR 碼檢查其指紋，中間的任何人都無法竊聽或冒充 PC。*新憑證*：*永不*、*每次啟動* 或 *每 X 天/週*——已配對手機會自動接受。瀏覽器對每個憑證提醒一次（自簽），這是正常的。
- **開發者：** 未來原生 App 使用的 API 請見 [docs/REMOTE_API.md](../../REMOTE_API.md)。

### 📱 Android 與 iPhone 手機 App（3.0.8 新增）

用真正的 App 取代瀏覽器頁面——功能相同，另有 QR 掃描器、多台電腦和背景通知。每種手機都有原生 App：Android 用 Kotlin 和 Google 的 Material 3 Expressive，iPhone 用 SwiftUI 和 Liquid Glass（`mobile/`）；每個版本都會以與電腦程式相同的版本號發佈它。

- **Android：** 從發佈頁下載 `SteamIdleAutomation-vX.Y.Z-Android.apk`，開啟並允許一次 *安裝不明應用程式*。更新會直接覆蓋舊版本安裝。
- **iPhone：** 下載 `SteamIdleAutomation-vX.Y.Z-iOS-unsigned.ipa`，用 [Sideloadly](https://sideloadly.io/) 和你自己的 Apple ID（免費）安裝。Apple 允許此類 App 執行 7 天；只要 Sideloadly 在電腦上執行，就會自動續期。
- **配對：** 在電腦上開啟 *設定 → 手機遙控*，在 App 中點 *新增電腦 → 掃描 QR 碼*。
- **通知 – 直接來自手機應用程式 (4.7.5):** 手機應用程式與電腦保持自己的連線，在家直接連線，外出時透過您自己的信箱。為此 Android 會顯示一則小的靜音通知，可以隱藏。您可以選擇要通知的內容。 真正的推播需要付費的 Apple 開發者帳號，以及放在您自己的 Cloudflare 信箱中的金鑰。在此之前由 iOS 決定應用程式何時可以查看，因此訊息可能會晚到。
- **推播訊息到手機 (4.3.1):** 遊戲達到目標、全部完成、有工作停止、新增免費套件。現在出門在外也能收到訊息，手機應用程式無須執行。 Apple 不允許用 Sideloadly 安裝的應用程式接收推播，因此由免費應用程式 *ntfy*（iPhone 和 Android）接收訊息。開啟後，在 ntfy 中輸入一次私人頻道，再傳送測試即可。

## 🤖 AI 助理（MCP） （3.5.3 新增）

不必在清單裡翻來翻去，直接問 AI：「我的收藏庫進度如何？」、「哪 10 款遊戲快完成了？」、「Free Packages 為什麼暫停了？」、「價格目標是怎麼算的？」——如果你允許，還可以說「停止遊戲時數」。

本程式使用 **MCP**（Model Context Protocol），這是 Claude、ChatGPT/Codex、Gemini CLI、Cursor、VS Code、Windsurf、LM Studio 等眾多應用程式都能理解的開放標準。一個介面適用所有 AI——沒有哪個需要專屬介面。

1. *設定 → AI 助理（MCP）→ 允許 AI 助理。*
2. 點選 **連線 Claude** → **在 Claude 中開啟擴充功能**，並在 Claude 中確認 *安裝*。其他 AI 應用：**其他 AI 應用…**，選擇應用並複製顯示的文字。
3. 視窗顯示三盞燈；Claude 連線後第三盞燈變綠。問 Claude：*「我的 Steam 收藏庫進展如何？」*

- **隨時可用（唯讀）：** 三種模式的狀態與剩餘時間 · 依名稱、狀態、進度、時數或未解鎖成就搜尋大型清單（數千款遊戲）· 清單統計 · 在所有清單中尋找某款遊戲 · 記錄（已過濾機密）· 事件（執行結束、達到目標、新增遊戲包）· 17 種語言的本手冊。
- **僅在 *允許控制* 時：** 啟動/停止遊戲時數、成就與 Free Packages · 重新載入收藏庫 · 同時執行的遊戲數 · 啟動/停止單一遊戲。成就還需要你在聊天中說 *可以*：AI 必須先詢問。
- **預設關閉。** 控制是第二個獨立開關（會確認一次）。
- **只監聽 127.0.0.1**——你的網路和網際網路上的任何東西都連不到它。
- 絕不洩漏 Steam Web API 金鑰、登入 Cookie、手機配對碼或其密鑰。記錄行會被過濾。
- 📖 [Wiki: AI 助理（MCP）](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-TW-AI-Assistants) · [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md) · [Claude plugin](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin)

## ⌨️ 命令列與伺服器模式 （3.9.8 新增）

可以用文字命令啟動、停止和查看一切，也可以讓程式不開視窗執行，例如在家用伺服器上。那裡的 Steam 必須正在執行並已登入。只有這台電腦上你的使用者帳戶可以使用。

```bash
steam-idle status
steam-idle start playtime
steam-idle serve playtime
```

- **Docker 映像檔：** `ghcr.io/rheinwolf/steam-idle-automation:server` 含 Steam 和用於登入的瀏覽器視窗。登入由你自己完成。容器內的登入和掛機尚未用真實帳戶測試。
- 📖 [Wiki: 命令列與伺服器模式](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-TW-Command-Line-and-Server)

## 路線圖

| 版本 | 內容 | 狀態 |
|---|---|---|
| 0.1.0 | 專案架構、授權條款、文件、翻譯 | ✅ |
| 0.1.1 | 修正：SHA-256 儲存庫的發布流程 | ✅ |
| 0.2.0 | 背景工作程序（經由 `ctypes` 呼叫 `steam_api64.dll`、支援多個 SDK 版本、選用成就解鎖） | ✅ |
| 0.3.0 | Tkinter 介面、載入遊戲庫、篩選、佇列、進度檔案、`start.bat` | ✅ |
| 0.4.0 | 具即時概覽的現代深色介面：執行中的遊戲、剩餘時間、進度條 | ✅ |
| 0.5.0 | 目標遊戲時數：每款遊戲只執行到略超目標，最短的優先 | ✅ |
| 0.6.0 | 「僅成就」模式：不刷遊戲時數即可解鎖成就 | ✅ |
| 0.7.0 | 整個遊戲庫：免費授權、已安裝應用程式/工具、自訂 AppID、篩選、全庫進度 | ✅ |
| 0.8.0 | 完整本機 Steam 收藏庫（`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`）、自動尋找 `steam_api64.dll`、可攜版與安裝版 `.exe` | ✅ |
| 0.8.1 | 修正：GitHub Actions 中的 Windows 發布冒煙測試 | ✅ |
| 0.8.2 | 修正：Steam SDK 1.35–1.49 DLL 的成就（透過 ISteamClient） | ✅ |
| 0.9.0 | 成就解鎖節奏（每款上限與秒數間隔）及可選共用資料夾（`Documents\Steam Idle Automation`） | ✅ |
| 0.10.0 | 完整成就總覽（`已解鎖 / 總數`、進度條、未完成與已完成遊戲、即時更新） | ✅ |
| 0.10.1 | 開始按鈕識別目前模式，成就節奏預覽 | ✅ |
| 0.11.0 | 成就模式獨立的同時執行遊戲數設定（預設 1），與掛時數分離 | ✅ |
| 0.12.0 | 選填 API 金鑰（免設定本機 Steam 模式 + 優缺點比較，填入金鑰自動啟用混合模式） | ✅ |
| 0.13.0 | 自動清理未安裝遊戲的 Steam 殘留（空 `shadercache` 資料夾與登錄檔項目）、介面提示與一鍵重啟 Steam | ✅ |
| 0.14.0 | **🎁 免費套件與自動流程：** 詳細搜尋與篩選（全部 / 排除試玩 / 含成就 / SteamDB 匯入）→ 背景新增（50/小時循環）→ 重新載入 → 解鎖成就 → 掛時數 | ✅ |
| 0.15.0 | **🎁 免費套件即時總覽與成就數降序排序：** 6 欄即時表格（含原因詳情）、`🏆 最多成就優先`、CookieJar 修正、工作階段測試與可靠的 50/小時 冷卻偵測 | ✅ |
| 0.16.0 | **🎁 概覽內整合 Free Packages、設定整理與冷卻自動檢測：** 概覽內精簡檢視（`⏱` / `🏆` / `🎁`），工作階段與流程設定移至設定頁，可調 60 秒自動冷卻檢測並從頭重試不遺漏任何遊戲 | ✅ |
| 0.17.0 | **共享 32 槽位池、獨立啟停、`0 = 關閉`/無限模式及全部 Free Packages 即時串流載入 + 快取：** 遊戲時數、成就與 Free Packages 獨立啟停並附 `32/32` 警告，移除額外選項中的舊成就開關，取消 `x/50` 限制並即時排序寫入 `free_cache.json` | ✅ |
| 0.18.0 | **全 3 種模式的自適應學習 ETA（`eta_stats.json`）：** 遊戲時數、成就與 Free Packages 皆顯示剩餘耗時與預計完成日期/時間（跨小時與多日持續學習真實節奏，越跑越準）+ 即時掃描 ETA | ✅ |
| 0.19.0 | **虛擬化完整目錄表格（`VirtualTable`，66,000+ 列 60 FPS）：** 移除 450 列上限，所有 Free Packages 皆可捲動瀏覽（含 `#` 欄與即時範圍）+ 虛擬化遊戲庫表與 `packageinfo.vdf` 快取 | ✅ |
| 0.20.0 | **自動重新整理（啟動與執行中）+ 待機模式：** 啟動必更新、執行中定期更新（預設3分鐘）及 Free Packages 領取後自動喚醒，完成後保持 **⏸ 待機** 等待新遊戲直至手動停止 | ✅ |
| 0.21.0 | **穩定 100% Free Packages 掃描器：** 附即時倒數的 `HTTP 429` 自動續掃與動態調速，以及 `5xx` / `IncompleteRead` / 中途空頁自動重試，10,000–66,000+ 套件全程不中斷 | ✅ |
| 0.22.0 | **整列高亮 + 雙擊開啟 Steam、Worker UTF-8 修正與 100 % 掃描：** 單擊整列高亮、雙擊開啟商店頁；修正 `cp1252` 當機；確定性 `Released_DESC` 無重複掃描 + 夜間過期非阻斷警告 | ✅ |
| 0.23.0 | **內建 Steam 迷你瀏覽器登入與 24 小時自動續期（`steam_login.py`）：** 一鍵 `🌐 Steam Login` 免 F12 自動擷取並驗證 `sessionid` + `steamLoginSecure` + 背景靜默 24 小時續期 | ✅ |
| 0.23.1 | **迷你瀏覽器 Windows 11 Edge 修正：** 解決相容層重啟導致的提早取消（`--edge-skip-compat-layer-relaunch`），CDP 追蹤 + `Browser.close` 乾淨關閉 + 導向 Steam 首頁 | ✅ |
| 0.24.0 | **可設定連續除錯日誌 (`debug_log.py`)：** 3 級可選（**關閉**／**僅重要**／**全部詳細**，含 `worker --debug`、HTTP/CDP/槽位池/例外擷取），單檔 `steam_idle.log` 每次重啟自動留空行附加、自動遮罩與 **📜 日誌** 工具列 | ✅ |
| 0.25.0 | **防誤判 3 次拒絕自動略過與可點擊「已略過 ↗」詳細視窗：** 鎖區/異常免費包於非冷卻期間連續 3 次確認拒絕後自動略過（探測自動輪換），原因儲存至 `claimed_free.json`，點擊**已新增**下方 **`X 已略過 ↗`** 可篩選、搜尋、開啟 Steam 並一鍵 **↻ 重試** | ✅ |
| 0.25.1 | **常駐、更大、高對比捲軸：** 25,000–100,000+ 列維持最小 10% 滑塊高度（`virtual_table.py`），約 19 px 鋼藍色常駐設計並取代**📜 日誌**自動隱藏捲軸 | ✅ |
| 0.26.0 | **右鍵手動略過選單：** 在 **🎁 Free Packages** 右鍵任一列即可略過/復原、開啟 Steam 或複製 ID——冷卻中即時生效，並於 **`X 已略過 ↗`** 歸類為 **👤 手動略過** | ✅ |
| 0.26.1 | **防連續 3+ 鎖區包卡死的全清單隨機抽測：** 連續 3 次 `HTTP 500` 進入冷卻前自全清單隨機抽取最多 2 個新包驗證（10+ 連續鎖區包亦能自動略過不卡死，冷卻探測同步隨機化） | ✅ |
| 0.26.2 | 失敗的隨機測試回到原來的位置（不再有卡住的綠色行），表格顏色更清晰 | ✅ |
| 0.27.0 | 可選擇的成就順序（7 種模式 + 實時重新打亂） | ✅ |
| 0.27.1 | 成就表與啟動佇列 1:1 對應，右鍵「重新檢查」 | ✅ |
| 1.0.0 | 跨平臺穩定版：Windows x64、macOS Apple Silicon、Linux x86_64 和 ARM64 | ✅ |
| 1.1.0 | 深色 Windows 標題欄、整潔的下拉選單、右鍵啟動/領取單個專案 | ✅ |
| 1.2.0 | Free Packages 把新遊戲實時推送到遊戲時間和成就 | ✅ |
| 1.2.1 | 修復：關閉最大化視窗不再點選到後面的視窗 | ✅ |
| 2.0.0 | 新版本：原生 Flutter/Dart 桌面應用 | ✅ |
| 2.1.0 | Flutter 版：擁有 Python 應用的全部功能，另有迴歸測試 | ✅ |
| 2.2.0 | Flutter 版：全部設定、封面快取、完整除錯日誌和 Windows 安裝程式 | ✅ |
| 2.3.0 | Free Packages：實時統計、就地掃描設定、8 種排序 | ✅ |
| 2.3.1 | 修復 Free Packages 列表：成就、排序、暫停原因、名稱、AppID 和選擇 | ✅ |
| 2.4.0 | Flutter：之前只被儲存的設定現在真正生效，安全確認，「顯示列表」和「測試會話」 | ✅ |
| 2.5.0 | Flutter：右鍵選單、完整的跳過列表、說明文字、獨立資料資料夾、商店掃描順序 | ✅ |
| 2.6.0 | Flutter 應用支援英語和德語，可切換語言 | ✅ |
| 2.7.0 | Python 應用：Free Packages 列表順序、狀態標籤頁和可點選的磁貼 | ✅ |
| 2.7.1 | 成就執行中跳過 Steam 拒絕的遊戲 | ✅ |
| 2.7.2 | Python 和 Flutter 使用各自的安裝程式，版本號正確 | ✅ |
| 2.8.0 | Python/Tkinter 和 Flutter/Dart 成為兩個獨立的程式 | ✅ |
| 2.8.1 | 重新找到整個遊戲收藏庫（Steam 新的分片 appinfo 快取） | ✅ |
| 2.9.0 | 遊戲時間順序（剩餘時間最少的優先）並在目標處可靠停止 | ✅ |
| 2.9.1 | 按啟動順序的單一列表、成就標籤頁、Flutter Portable 為單個 EXE | ✅ |
| 3.0.0 | 📱 兩個程式都支援手機遙控 | ✅ |
| 3.0.1 | 兩個程式的組合 Setup；每個 Setup 也是更新程式 | ✅ |
| 3.0.2 | 每個表格列都有搜尋框 | ✅ |
| 3.0.3 | Steam 真實的免費許可上限、HTTP 403 修復、全部 84 個結果程式碼 | ✅ |
| 3.0.4 | Linux（AppImage）和 macOS（ZIP）便攜版 | ✅ |
| 3.0.5 | 來自 Steam 賬戶的已擁有遊戲、領取前預檢查、忽略/願望單篩選 | ✅ |
| 3.0.6 | 跳過受保護的成就，退款保護 | ✅ |
| 3.0.7 | Steam 登入 Cookie 儲存在 Windows 憑據管理器中 | ✅ |
| 3.0.8 | 📱 適用於 Android 和 iPhone 的手機應用 | ✅ |
| 3.0.9 | Free Packages：只要贈送，試玩版真正關閉 | ✅ |
| 3.1.0 | 每個遊戲的成就檢視：解鎖或鎖定單個成就 | ✅ |
| 3.1.1 | 自然解鎖：最常見的先解鎖，隨機暫停 | ✅ |
| 3.1.2 | 守望模式：自動領取限時贈送 | ✅ |
| 3.1.3 | 清理免費許可 | ✅ |
| 3.1.5 | 掛交換卡牌 | ✅ |
| 3.1.6 | 你自己玩遊戲時暫停掛機 | ✅ |
| 3.1.7 | 使用 Steam 自帶的 steamclient64.dll | ✅ |
| 3.1.8 | 一次兌換大量 Steam 啟用碼 | ✅ |
| 3.1.9 | 願望單和優惠提醒 | ✅ |
| 3.2.0 | 磁碟空間和安裝 | ✅ |
| 3.2.1 | 加密的手機遙控（帶證書固定的 TLS） | ✅ |
| 3.2.2 | 存檔管理器 | ✅ |
| 3.2.3 | 執行中的遊戲不再重複顯示當前執行 | ✅ |
| 3.2.4 | 可選的遊戲收藏庫整理，更聰明的免費許可清理 | ✅ |
| 3.2.5 | 會學習你節奏的多階段剩餘時間估算 | ✅ |
| 3.2.6 | 來自成熟函式庫的憑證（不自製加密） | ✅ |
| 3.2.7 | 掛機目標「每小時價格」 | ✅ |
| 3.2.8 | 經過驗證的更新、更安全的手機遙控、已審查程式碼掃描 | ✅ |
| 3.2.9 | 帶賬戶價值的統計面板 | ✅ |
| 3.3.0 | 社群規範、模板和 17 種語言的 Wiki | ✅ |
| 3.3.1 | Free Packages 在斷網後繼續執行 | ✅ |
| 3.3.3 | 完整 Wiki：17 種語言共 12 頁 | ✅ |
| 3.3.4 | 隨電腦自動啟動、重啟後繼續、手機離線提醒 | ✅ |
| 3.3.5 | 識別沒有本體遊戲的 DLC 和模組 | ✅ |
| 3.3.6 | 免費本體遊戲優先，跳過付費遊戲，修復「重試已跳過」 | ✅ |
| 3.3.7 | 重試受保護的成就，Free Packages 重新載入對話方塊 | ✅ |
| 3.3.8 | Free Packages 快取以可讀方式儲存（每行一條） | ✅ |
| 3.3.9 | 從獨立標籤頁的選單重試受保護的成就 | ✅ |
| 3.4.0 | 搜尋時計數如實，對話方塊在應用視窗上方開啟 | ✅ |
| 3.4.1 | 每個沒有免費許可的商店頁面都有明確原因 | ✅ |
| 3.4.2 | Setup 先關閉正在執行的程式，保留桌面快捷方式，Design Alpha 外觀 | ✅ |
| 3.4.3 | 識別搶先體驗，啟用上限由 Steam 決定 | ✅ |
| 3.4.4 | Design Alpha Setup 實時顯示已複製檔案的列表 | ✅ |
| 3.4.5 | 兩個應用都能防崩潰儲存，釋出閘門 | ✅ |
| 3.4.6 | 按列表顯示的順序領取軟體包 | ✅ |
| 3.4.7 | 每次釋出都精確構建啟動它的那個提交 | ✅ |
| 3.4.8 | 在 Steam 上限處不再誤報「會話已過期」 | ✅ |
| 3.4.9 | 寬屏上設定頁面最多分三列 | ✅ |
| 3.5.0 | 三種模式的總剩餘時間 | ✅ |
| 3.5.1 | 組合目標，執行中實時更改目標 | ✅ |
| 3.5.2 | 與 Steam 個人資料一致的成就計數（可關閉） | ✅ |
| 3.5.3 | 🤖 AI 助手（MCP）：Claude、ChatGPT/Codex、Gemini CLI、Cursor … 可以讀取並（可選）控制程式 | ✅ |
| 3.5.4 | 「連線 Claude Desktop」能找到新的 Claude 資料資料夾 | ✅ |
| 3.5.5 | 在時鐘旁繼續執行（帶概覽的托盤圖示），記住視窗 | ✅ |
| 3.5.6 | 在設定中說明 Steam 個人資料檢查並可重新開始；修正個人資料數字 | ✅ |
| 3.5.7 | 路線圖重新完整，每次釋出都成為 GitHub 部署 | ✅ |
| 3.5.8 | Windows .exe 使用自建開機載入程式並附檔案資訊（發行者 Rheinwolf），減少 Defender 誤報 | ✅ |
| 3.5.9 | 每次釋出也都有自己的套件；舊版本已補記為部署 | ✅ |
| 3.6.0 | 每個 JSON 檔案易讀並依 A–Z / 0–∞ 排序，新項目插入正確位置 | ✅ |
| 3.6.1 | 兩個程式都提供原生 Windows ARM64 下載（Steam 工作程序仍為 x64） | ✅ |
| 3.6.2 | 快取整個 Steam 目錄（更新 / 重建）及獨立快取資料夾 | ✅ |
| 3.6.3 | 目錄收錄每個應用（試玩版、DLC、模組 …），附商店資訊和統計視窗 | ✅ |
| 3.6.4 | 一份共同的更新日誌：共同的變更只寫一次 | ✅ |
| 3.6.5 | 用 Windows 加密的配對、一次性驗證碼、重新找到電腦、自訂 TOTP 密碼、App 啟動畫面 | ✅ |
| 3.6.6 | Flutter 修正：加密舊設定不再佔用 config.json | ✅ |
| 3.6.7 | 兩個程式共用一個動畫 Windows 安裝程式 (x64/ARM64)，個別檔案放在一個 ZIP 中 | ✅ |
| 3.6.8 | 不需安裝程式幾秒內更新：背景下載、一鍵、遊戲不中斷 | ✅ |
| 3.6.9 | Flutter 程式支援 Linux 與 macOS，Linux（.run）與 macOS（.dmg）各一個安裝程式 | ✅ |
| 3.7.0 | Steam 登入在更新後保留，關閉登入視窗不再卡住按鈕 | ✅ |
| 3.7.1 | Steam 個人檔案檢查再次涵蓋整個目錄（先取數量，429 減速） | ✅ |
| 3.7.2 | 各處預設使用 Steam 自己的 steamclient64.dll（遊戲 DLL = 除錯選項） | ✅ |
| 3.7.3 | 每個部署都顯示自己的版本，不再缺漏 | ✅ |
| 3.7.4 | 所有快取合併為一個 SQLite 檔案 (steam_cache.db)，設定中的快取管理 | ✅ |
| 3.7.5 | 3.7.4 的完整 Windows 版本(Flutter 測試也在 Windows 上執行) | ✅ |
| 3.7.6 | 兩個程式一律使用最新 SQLite,快取管理中顯示版本 | ✅ |
| 3.7.7 | 快取管理即時且正確，Free Packages 快取包含所有類型 | ✅ |
| 3.7.8 | 每個拉取請求的預覽版 Windows 安裝程式（發布前試用） | ✅ |
| 3.7.9 | 在每個系統上以 AES-256 加密所有機密 + 搬家套件（Argon2id） | ✅ |
| 3.8.0 | 統計與成就編輯器（像 SAM/SGI 一樣修改數值、備份、20 個選項） | ✅ |
| 3.8.1 | 掛機排程：每個功能何時執行（規則、依功能、日期範圍） | ✅ |
| 3.8.2 | 來自 Ludusavi 資料庫的 Steam Cloud 之外存檔位置 | ✅ |
| 3.8.3 | Python 介面支援 17 種語言，跟隨系統語言 | ✅ |
| 3.8.4 | 存檔編輯器（JSON/INI/XML/plist/SQLite/登錄檔/十六進位，每次修改前備份，22 個選項） | ✅ |
| 3.8.5 | 支援 Liquid Glass（iOS 26）的原生 iPhone App，新圖示，26 項外觀選項 | ✅ |
| 3.8.6 | Flutter 介面支援 17 種語言，跟隨系統語言 | ✅ |
| 3.8.7 | 修正：Python 版按下「檢查更新」時視窗凍結 | ✅ |
| 3.8.8 | 修正：Free Packages 不再列出尚未發行（「即將推出」）的遊戲 | ✅ |
| 3.8.9 | 快取和 Steam 目錄集中到一處，個人檔案檢查不再從收藏庫重新開始 | ✅ |
| 3.9.0 | 獨立的存檔分頁：搜尋整個收藏庫，一鍵編輯、備份或開啟存檔；右鍵 → 編輯存檔 | ✅ |
| 3.9.1 | 修正：滑鼠滾輪也會捲動對話方塊後方的視窗 | ✅ |
| 3.9.2 | 商店搜尋分頁：整個 Steam 目錄、篩選、預設組合、隱藏已擁有的遊戲 | ✅ |
| 3.9.3 | 更新視窗顯示共同變更；所有使用者安裝也能一鍵更新 | ✅ |
| 3.9.4 | Free Packages：依評價、標籤和語言精細篩選，Playtest，玩遊戲時暫停 | ✅ |
| 3.9.5 | 在其他裝置（如 Steam Deck）上玩遊戲時暫停掛機 | ✅ |
| 3.9.6 | 收藏夾依規則自動填滿（試玩版、100 %、類型、標籤、評價……），附預覽和備份 | ✅ |
| 3.9.7 | 像真實通關一樣的解鎖節奏：順序和間隔來自全球解鎖率或好友的公開個人檔案 | ✅ |
| 3.9.8 | 命令列與無視窗伺服器模式，另有內含 Steam 的 Docker 映像檔 | ✅ |
| 3.9.9 | Flutter 程式也有 AI 助理；每個版本附真正的 Claude 外掛；帶指示燈的連線視窗 | ✅ |
| 4.0.0 | 明文存檔、20 款遊戲的作弊選單、來自獨立 GitHub 儲存庫的模組(僅限離線遊戲) | ✅ |
| 4.0.1 | 新的 Python 視窗 (Qt)，具備設計、環繞光和流暢捲動；經典視窗仍可使用 | ✅ |
| 4.0.2 | 不需密碼即可切換自己的 Steam 帳戶；每個帳戶都有自己的清單和設定 | ✅ |
| 4.0.3 | Linux 只需一個有動畫的安裝程式：兩個程式、x86_64 與 ARM64 都在一個檔案裡 | ✅ |
| 4.0.4 | 交換卡片、物品庫和社群市集合併到一個視窗:價格、寶石價值、缺少的卡片,只有你同意後才會出售 | ✅ |
| 4.0.5 | Steam 活動助手：特賣免費送什麼、還差什麼、日期和提醒；可依需求瀏覽探索佇列 | ✅ |
| 4.0.6 | 管理螢幕擷圖（備份、還原、匯出、新增）和工作坊檔案，包括已解除安裝遊戲的殘留 | ✅ |
| 4.0.7 | 掛機目標「破關所需的時間」（IGDB 或自己的時間），收藏庫新增一欄 | ✅ |
| 4.0.8 | 收藏庫中最快 100 %、為每個成就搜尋指南、解鎖走勢圖 | ✅ |
| 4.0.9 | 將空閒的成就位置用於遊戲時間 | ✅ |
| 4.1.0 | Flutter 程式：更新後立即可用，執行中的遊戲保持可見，視窗在正確的螢幕上開啟 | ✅ |
| 4.1.1 | 用 Steam 和 SteamGridDB 補齊缺少的遊戲圖片，Python 收藏庫清單顯示圖片 | ✅ |
| 4.1.2 | Steam 家庭：顯示借用遊戲及其擁有者，並以謹慎的規則掛機 | ✅ |
| 4.1.3 | 所有新功能一起測試：修正共用位置、小視窗和殘留的德語文字 | ✅ |
| 4.1.4 | 用你的語言顯示完整更新日誌的更新視窗；略過未完成的版本 | ✅ |
| 4.1.5 | 新視窗：捲動流暢、篩選無需等待、圖片提前載入；切換視窗時遊戲繼續執行 | ✅ |
| 4.1.6 | 安裝程式可在遊戲執行時更新 | ✅ |
| 4.1.7 | 可選擇提前載入整個 Steam 商店的圖片：先測量大小，可暫停和繼續 | ✅ |
| 4.1.8 | 沒有授權的遊戲算作已檢查，不再一直停在未完成 | ✅ |
| 4.1.9 | 每個遊戲清單最左側顯示列號，僅供捲動時參考 | ✅ |
| 4.2.0 | 自動更新：關閉、僅下載或自動安裝，可自訂檢查時間，且沒有 Windows 詢問 | ✅ |
| 4.2.1 | Steam 圖片伺服器遷移後，商店圖片可以重新載入，錯誤訊息會說明真正的原因 | ✅ |
| 4.2.2 | 新視窗整齊緊湊：獨立選單項目、置中的設定、清單和視窗縮放 | ✅ |
| 4.2.3 | 自動更新不再等待 Free Packages，後者隨後從原處繼續 | ✅ |
| 4.2.4 | 即使未儲存 Steam 登入，更新後 Free Packages 也會繼續 | ✅ |
| 4.2.5 | 遊戲時間只計算一次：更新、停止和暫停後時數正確 | ✅ |
| 4.2.6 | 所有資料夾集中在一個總覽中：各自移動到自己的位置，安全複製並比較 | ✅ |
| 4.2.7 | 新的免費套件從 Steam 的變更清單即時送達，並排到佇列最前面 | ✅ |
| 4.2.8 | 更新可以透過推播通知，而不必反覆尋找；固定尋找時間已移除 | ✅ |
| 4.2.9 | 更新後，即使視窗曾被最小化，也會以最大化狀態回到原來的螢幕 | ✅ |
| 4.3.0 | 只要程式在執行，時鐘旁的圖示就一直在 | ✅ |
| 4.3.1 | 手機應用程式關閉時也能收到推播訊息，電腦失聯時還會發出警報 | ✅ |
| 4.3.2 | 卡片市集:最高求購單、為自己的上架物品重新定價、製作和打開補充包、修復社群登入 | ✅ |
| 4.3.3 | 商店搜尋和收藏規則支援破關時間、Steam Deck 和 ProtonDB，新增範本「已精通」和「已棄坑」 | ✅ |
| 4.3.4 | 徽章會顯示 SteamCardExchange 的機器人有哪些缺少的卡片，並附連結（不會傳送交易提案） | ✅ |
| 4.3.5 | Steam Deck：Decky 外掛在遊戲模式中顯示掛機狀態，並可啟動或停止電腦 | ✅ |
| 4.3.6 | 物品庫成為主頁面：篩選、保護，並賣掉所有從不使用的物品 | ✅ |
| 4.3.7 | 絆線：當 Steam 沒有增加遊戲時間或顯示的時數不同時，應用程式會自動發現 | ✅ |
| 4.3.8 | 統計頁面新增排名獵人:總遊戲時間、距下一目標的即時倒數、專屬頭銜 | ✅ |
| 4.3.9 | 每天早上手機收到一份報告：自昨天以來的時數、新的免費遊戲、成就和錯誤 | ✅ |
| 4.4.0 | 一個按鈕全部停止，另一個還會真正關閉程式 | ✅ |
| 4.4.1 | 年度回顧：你電腦的人事檔案，包含時數、班次和工作證明，僅使用已記錄的資料 | ✅ |
| 4.4.2 | 您自己啟動第 33 個遊戲時發出通知；掛機遊戲可以讓出位置 | ✅ |
| 4.4.3 | Steam 登入會及時自動續期；如果過期，只有 Free Packages 等待 | ✅ |
| 4.4.4 | 經典視窗也有排行獵手，總遊戲時間處處一致，用你的語言說明 Steam 上限 | ✅ |
| 4.4.5 | 記憶體用量大幅減少：Steam 目錄在記憶體中只保留一份，也可以只保留使用中的部分 | ✅ |
| 4.4.6 | 用手機登入 Steam：點一下開啟 Steam 應用程式，Free Packages 繼續執行 | ✅ |
| 4.4.7 | Python 程式啟動更快：先視窗、總覽和執行中的遊戲，其餘逐一載入 | ✅ |
| 4.4.8 | iPhone App：每張卡片和每款遊戲都能打開頁面，iOS 27 設計、即時動態、小工具、Siri；Android 上有相同的頁面 | ✅ |
| 4.4.9 | iPhone App 現名 *Idle Remote*，無需電腦的示範，已為 TestFlight 和 AltStore PAL 做好準備 | ✅ |
| 4.5.0 | Python 程式的新視窗更流暢：主題、頁面和清單立即回應，執行中的遊戲顯示為綠色 | ✅ |
| 4.5.1 | 最多 32 個喜歡的遊戲的播放清單，一直執行到您停止，以及僅付費遊戲模式 | ✅ |
| 4.5.2 | 電腦燈光（RGB）：鍵盤、滑鼠和風扇顯示視窗的環繞燈光 | ✅ |
| 4.5.3 | 遊戲時間清單新增「全部」「未完成」「已完成」「已跳過」選項卡，始終即時更新 | ✅ |
| 4.5.4 | 依每個新遊戲的價格搜尋便宜的遊戲包，勾選的遊戲一起放入 Steam 購物車 | ✅ |
| 4.5.5 | 排行獵手支援 Steam Ladder:你在世界、地區和國家的排名,以及接下來會超過誰 | ✅ |
| 4.5.6 | 移動資料夾：進度列持續前進；視窗在程式所在處開啟；完整更新日誌可離線查看 | ✅ |
| 4.5.7 | 所有視窗共用一個圖片庫；遊戲清單、願望清單、物品庫和價格啟動後立即可見；所有快取在一張表中 | ✅ |
| 4.5.8 | 重裝 Windows 後連接舊的資料夾：自動辨識並合併，不覆蓋任何內容 | ✅ |
| 4.5.9 | 外出時無需 VPN 的手機遙控：透過你自己的免費 Cloudflare 帳戶中的信箱；Tailscale 仍可選用，並附逐步說明 | ✅ |
| 4.6.0 | 您啟動遊戲時掛機遊戲自動讓位，始終維持 32 個；更新後不再出現 33 個遊戲 | ✅ |
| 4.6.1 | 執行期間成就只計算一次；遊戲時間和狀態列與開啟的檢視一致；經典視窗重繪不再卡頓 | ✅ |
| 4.6.2 | 套件目錄：Steam 上的每一個套件都存入快取資料庫，並透過 Steam 的變更清單保持最新 | ✅ |
| 4.6.3 | 更新日誌：未完成的版本帶有標記，任何舊版本都可以找回 | ✅ |
| 4.6.4 | 成就分頁中的表格：遊戲庫、免費套件和 Steam 上的所有遊戲，並列出 Steam 個人檔案計入的部分 | ✅ |
| 4.6.5 | 手機遙控：位址清單說明 Cloudflare 的作用以及是否已設定 | ✅ |
| 4.6.6 | 手機遙控：在家和外出合為一張卡片，位址固定，並顯示目前路徑 | ✅ |
| 4.6.7 | 手機應用程式：直接開啟主要電腦，可關閉清單，顯示連線方式 | ✅ |
| 4.6.8 | 手機應用程式：Ping 按鈕顯示到電腦往返的毫秒數，點按應用程式版本查看更新內容 | ✅ |
| 4.6.9 | 共用位置：離目標最遠的遊戲暫停，快完成的遊戲在重新啟動後不再等待 | ✅ |
| 4.7.0 | 電腦程式只保留一個視窗，即 Qt 視窗；經典視窗和電腦版 Flutter 程式各發布一個告別版本 | ✅ |
| 4.7.1 | 電腦上只有一個程式：不再包含 Flutter 程式，手機應用程式保留 | ✅ |
| 4.7.2 | Ping 歷史：每次測量都雙向儲存在電腦上，並顯示在手機應用程式中 | ✅ |
| 4.7.3 | 更新一目了然：標題列按鈕、附倒數的 Windows 通知，以及視窗消失期間的卡片 | ✅ |
| 4.7.4 | 日常使用中發現的問題：被占用的檔案、被 Steam 拒絕的遊戲以及市集登入 | ✅ |
| 4.7.5 | 通知直接來自手機應用程式，不需 ntfy：Android 立即送達，iPhone 已準備好 | ✅ |
| 4.7.6 | 物品庫永久保存：內容、價格、價格走勢，還可選擇保存整個 Steam 市集 | ✅ |
| 4.7.7 | 開啟更新日誌時視窗不再卡住 | ✅ |
| 4.7.8 | 物品庫中每件物品的歷史：有多少、值多少、什麼時候 | ✅ |
| 4.7.9 | 只剩兩個名稱：桌面應用程式和手機應用程式 | ✅ |
| 4.8.0 | 載入物品庫時視窗不再卡住；Steam 市場會說明它在等什麼 | ✅ |
| 4.8.1 | 整個應用程式的所有快取設定現已整齊地集中在設定中的一處 | ✅ |
| 4.8.2 | 可選保存 Steam 市集上每件物品的價格歷史，並為自己的物品和整個市集分別設定更新間隔 | ✅ |
| 4.8.3 | 缺少 DLC 的成就不再拖住執行，程式會顯示其餘成就在哪個 DLC 中以及價格 | ✅ |
| 4.8.4 | Free Packages 會尋找每款遊戲的免費 DLC，並緊接著新增 | ✅ |
| 4.8.5 | Free Packages 計數恢復正確：已在清單中的套件不再顯示為「尚未載入」 | ✅ |
| 4.8.6 | 手機應用程式：記錄變成迷你終端機 | ✅ |
| 4.8.7 | 排行榜獵手：僅比較付費遊戲，iPhone 上即時顯示時數 | ✅ |
| 4.8.8 | Android App：以 Pixel 風格從零重做 | ✅ |
| 4.8.9 | 網路中斷：遊戲繼續執行，恢復後應用程式與 Steam 核對，手機上的資訊板顯示結果 | ✅ |
| 4.9.0 | Android 應用程式可自行更新，就在更新日誌旁邊；iPhone 應用程式會提示新版本 | ✅ |
| 4.9.1 | 減少卡頓：Free Packages、物品庫和統計不再拖住視窗 | ✅ |
| 4.9.2 | 依真實個人檔案的解鎖節奏：多個個人檔案、每個遊戲的預覽和專用個人檔案、安靜的夜晚 | ✅ |
| 4.9.3 | 非 Steam 遊戲的存檔，以及更安全的 Windows 登錄檔存檔備份 | ✅ |
| 4.9.4 | 閃電啟動：總覽一準備好視窗就開啟，其他頁面在空閒時跟上 | ✅ |
| 4.9.5 | 管理手機：列出所有已配對的手機，每支單獨設定權限（僅檢視、控制、管理員），可單獨登出 | ✅ |
| 4.9.6 | 電腦與手機之間的訊息：單人聊天和群組聊天，端對端加密 | ✅ |
| 4.9.7 | 成就組別帶進度條和各自的目標；手動解鎖會略過無法達成的成就 | ✅ |
| 4.9.8 | 將訊息傳送到 Discord、Telegram、Home Assistant 或自己的位址，各自選擇訊息類型並附測試按鈕 | ✅ |
| 4.9.9 | Steam 市集物品關注清單，電腦和手機均有價格提醒 | ✅ |
| 5.0.0 | 視窗開啟或關閉時不再偶爾當機 | ✅ |
| 5.0.1 | iPhone 應用程式：示範中可以使用訊息功能，鑰匙圈關閉時會提示 | ✅ |
| 5.0.2 | 顯示並通知 Epic、GOG 和 Prime Gaming 的免費遊戲，附結束日期和商店頁面連結 | ✅ |
| 5.0.3 | 與好友一換一交換多餘的交換卡片 | ✅ |
| 5.0.4 | 自毀模式：整個收藏庫同時執行 | ✅ |
| 5.0.5 | 修正: 設定中的標題錯誤 | ✅ |
| 5.0.6 | 年度回顧新增 Steam Replay 頁面：Steam 自己的數字與本應用程式的數字並排顯示 | ✅ |
| 5.0.7 | 修正: Mac 上的自毀模式 | ✅ |
| 5.0.8 | 修正: Windows 工作列和開始功能表中只有一個項目 | ✅ |
| 5.0.9 | 修正: 安裝程式不再因早已結束的程式而放棄 | ✅ |
| 5.1.0 | 從任何地方配對手機：使用行動數據、開著 VPN 也可以 | ✅ |
| 5.1.1 | iPhone 顯示自己的名稱，所選的小數位數處處生效 | ✅ |
| 5.1.2 | 手機上的記錄即時更新，長度隨你決定 | ✅ |
| 5.1.3 | Android App：返回舊版本，以及新名稱 | ✅ |
| 5.1.4 | 總遊戲時數最多 20 位小數，可拆分到阿秒 | ✅ |
| 5.1.5 | 年度回顧現在也能在手機上看 | ✅ |
| 5.1.6 | 瀏覽器擴充功能：在 Steam 頁面上顯示遊戲在這裡的進度 | ✅ |
| 5.1.7 | 掛機時電腦保持喚醒，全部完成後可以進入睡眠 | ✅ |
| 5.1.8 | 骰子從您自己的遊戲庫裡挑出今天玩什麼 | ✅ |
| 5.1.9 | 發售日曆顯示願望單裡的遊戲何時推出 | ✅ |
| 5.2.0 | 手機 App：Android 7.0 重新連上 GitHub | ✅ |
| 5.2.1 | 手機 App：記錄載入時不再中斷 | ✅ |
| 5.2.2 | 排行榜獵人：簡潔的倒數、第二個目標和以天計的總時間 | ✅ |
| 5.2.3 | 勾掉網際網路中斷、隨時查看歷史，並顯示所有 IP 位址 | ✅ |
| 5.2.4 | 絆線：少了多少、為什麼、怎麼修復 | ✅ |
| 5.2.5 | 手機 App：Android 手機顯示自己的型號 | ✅ |
| 5.2.6 | 手機可以配對另一支手機 | ✅ |
| 5.2.7 | 手機遙控：全部集中在一個清楚的頁面，只有一個 QR 碼 | ✅ |
| 5.2.8 | Android App：不需電腦的示範，已為 Google Play 準備就緒 | ✅ |
| 5.2.9 | 設定助理：一步一步完成最重要的設定 | ✅ |

## 社群

[行為準則](CODE_OF_CONDUCT.md) · [貢獻指南](CONTRIBUTING.md) · [安全政策](SECURITY.md) · [程式碼簽章](CODE_SIGNING.md) · [無障礙](ACCESSIBILITY.md) · [支援](SUPPORT.md) · [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-TW-Home)

## 免責聲明

本專案僅供在**你自己的** Steam 帳戶上使用。掛機累計遊戲時數和解鎖成就可能違背 Steam 訂戶協議的精神以及部分遊戲的規則。切勿在具有反作弊保護的遊戲中使用。使用風險自負。本專案與 Valve Corporation 無關。Steam 及 Steam 標誌是 Valve Corporation 的商標。

## 授權條款

[MIT](../../../LICENSE)——僅英文授權條款具有法律效力。

封裝好的 Python 程式還包含 PySide6 (LGPLv3) 和 PySide6-Fluent-Widgets (GPLv3)，因此依 GPLv3 條款散布。本儲存庫中的原始碼仍為 MIT。 QR: [qrcodegen](../../../third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
