<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 同時 32 款遊戲，零負擔。" width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · **繁體中文** · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## 不用玩，也能積累遊戲時間

這個程式為你的 Steam 遊戲積累遊戲時間，**最多同時 32 款，而且一款都不用啟動**。你點一下開始，去倒杯咖啡，遊戲庫就會自己慢慢完成。

此外還有成就、免費遊戲、集換式卡牌、統計和手機 App。一切都在一個像樣的視窗裡：沒有終端，沒有設定檔，也不需要電腦學位。

**[⬇️ 下載](#下載)** · **[🚀 入門](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-TW-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-TW-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **開始之前請先讀一遍**
>
> **這是誰做的。** 所有程式碼都由 AI（Claude）編寫，沒有一行出自我手。創意、功能、設計和測試來自我。我不會程式設計，但仍然樂在其中。我坦白說出來，好讓你自己決定是否信任這個程式。全部原始碼都在這裡，任何人都可以檢查。
>
> **為什麼會有它。** 很多類似的工具主要由文字、終端和設定檔組成。我想要一個人人一看就懂的介面，還能用手機遙控，該有的都有。
>
> **Steam 怎麼看。** 不怎麼高興。[Steam 訂戶協議](https://store.steampowered.com/subscriber_agreement/)第 4 節禁止自動化程式，並把虛假的遊戲時間列為例子。因此 Valve 可以限制或關閉帳戶，甚至不事先警告。個別遊戲也可能有自己的規則。所以請只用**你自己的**帳戶，並且**絕不要用於帶有反作弊保護的遊戲**：那裡可能導致封禁。解鎖成就預設是關閉的。
>
> **責任與授權條款。** 使用本程式風險自負，不提供任何擔保。原始碼採用 [MIT 授權條款](../../../LICENSE)：只要保留授權條款文字，你就可以使用、修改和分享。由於內含的視窗庫，成品電腦程式適用 GPLv3。本專案與 Valve Corporation 沒有關聯。Steam 和 Steam 標誌是 Valve Corporation 的商標。
>
> **非常歡迎幫忙。** 因為我不會程式設計，每條提示都加倍珍貴：一個錯誤、一個想法，或者一句彆扭的話，畢竟翻譯也是 AI 寫的。所有途徑都在 [社群](#社群)。

<!-- badges:start -->
[![Build](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/release.yml?branch=main&label=Build&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/release.yml?query=branch%3Amain)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/tests.yml?branch=main&label=Tests&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/tests.yml?query=branch%3Amain)
[![Updated](https://img.shields.io/github/last-commit/Rheinwolf/steam-idle-automation/main?label=Updated&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/commits/main)
[![Downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![License](https://img.shields.io/github/license/Rheinwolf/steam-idle-automation?label=License&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/blob/main/LICENSE)

[![Languages](https://img.shields.io/badge/Languages-41-blue?logo=googletranslate&logoColor=white)](https://github.com/Rheinwolf/steam-idle-automation/tree/main/docs/i18n)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20Android%20%7C%20iOS-8a2be2)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Wiki](https://img.shields.io/badge/Read-wiki-ff69b4?logo=github)](https://github.com/Rheinwolf/steam-idle-automation/wiki)

[![Stable](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?label=Stable&logo=github&color=blue)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: released](https://img.shields.io/github/release-date/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/latest/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)

[![Newest build](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?include_prereleases&sort=semver&label=Newest%20build&logo=github&color=orange)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: released](https://img.shields.io/github/release-date-pre/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: downloads](https://img.shields.io/github/downloads-pre/Rheinwolf/steam-idle-automation/latest/total?sort=semver&label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
<!-- badges:end -->

## 下載

| 你的裝置 | [發行頁面](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)上的這個檔案 |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

然後啟動 Steam，開啟程式，點選 **測試（2 分鐘）**。如果 Steam 顯示有遊戲正在執行，就說明一切正常，剩下的交給 **▶ 開始**。程式從不詢問你的 Steam 密碼。

📖 [安裝](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-TW-Installation)

# 它能做什麼

<sub>所有圖片中的遊戲、名字和數字都是虛構的。</sub>

## ⏱ 遊戲時間

你定目標，程式按列表完成：固定小時數、通常的通關時間，或者玩到值回票價為止。如果你自己啟動遊戲，它會讓出位置。

<img src="../../../docs/screenshots/zh-TW/playtime.webp" alt="遊戲時間" width="100%">

📖 [遊戲時間](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-TW-Playtime)

## 🏆 成就

看看每款遊戲還差什麼，想要的話就解鎖。速度和順序由你決定，也可以像真實玩家一樣慢慢來，而不是一秒全開。

<img src="../../../docs/screenshots/zh-TW/achievements.webp" alt="成就" width="100%">

📖 [成就](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-TW-Achievements)

## 🎁 免費遊戲和集換式卡牌

找到免費的 Steam 禮包，並在背景按 Steam 的限額領取。Epic、GOG 和 Prime 的免費遊戲會通知你，需要的話還能順便收集集換式卡牌。

<img src="../../../docs/screenshots/zh-TW/free-packages.webp" alt="免費遊戲和集換式卡牌" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-TW-Free-Packages)

## 📚 積灰遊戲堆

所有你買了卻從沒碰過的遊戲，以及通關所需的時間。只計算真實的小時數，掛機時間已扣除。自己騙自己也沒什麼意思。

<img src="../../../docs/screenshots/zh-TW/library.webp" alt="積灰遊戲堆" width="100%">

## 🎲 遊戲之夜

勾選今晚誰來玩，就能看到哪些遊戲大家都有、誰缺什麼、要花多少錢。如果商量不出結果，程式來抽籤。

<img src="../../../docs/screenshots/zh-TW/friends.webp" alt="遊戲之夜" width="100%">

## 📊 統計

你的總遊戲時間、排名，以及到達下一個里程碑的日期。從這裡還能開啟年度回顧、遊戲日記、缺少的 DLC 和另外十幾個工具。

<img src="../../../docs/screenshots/zh-TW/statistics.webp" alt="統計" width="100%">

📖 [附加工具](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-TW-Extra-Tools)

## 📱 Android 應用

坐在沙發上檢視和控制一切，在家或在外都行，全程加密，無需帳戶。帶有小工具、通知和年度回顧，還能自己更新。

<img src="../../../docs/screenshots/zh-TW/android.webp" alt="Android 應用" width="100%">

📖 [手機遙控](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-TW-Phone-Remote)

## 🍏 iPhone、iPad 和 Mac

**iPhone 和 iPad：** 一款採用 Apple 玻璃風格的專用應用，Android 應用能看到的它都有，另外還支援 Siri 和即時動態。它不在 App Store 中。你可以用 [Sideloadly](https://sideloadly.io/) 和免費的 Apple 帳戶安裝；Apple 每次允許它執行 7 天，Sideloadly 會從電腦上為它續期。使用免費的 Apple 帳戶時，小工具和真正的推播通知通常無法使用。

<img src="../../../docs/screenshots/zh-TW/iphone.webp" alt="iPhone、iPad 和 Mac" width="100%">

**Mac：** 與 Windows 上相同的程式，適用於 Apple Silicon 的 Mac。第一次啟動時請右鍵點選並選擇**開啟**，因為 Apple 不認識這個應用。在 Mac 上，Steam 不會透露你自己正在玩哪款遊戲，所以依賴這一點的功能在那裡沒有。

## 🧭 瀏覽器擴充功能

直接在 Steam 頁面上顯示遊戲的進度、價值以及是否正在執行。也可以在那裡開始和停止。

<img src="../../../docs/screenshots/zh-TW/browser.webp" alt="瀏覽器擴充功能" width="100%">

## 🤖 AI 助理

問問 Claude、ChatGPT 或其他助理：「我的遊戲庫進展如何？」只有你開啟後它們才能讀取，要控制還需要你再同意一次。

<img src="../../../docs/screenshots/zh-TW/assistants.webp" alt="AI 助理" width="100%">

📖 [AI 助理（MCP）](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-TW-AI-Assistants) · [命令列與伺服器模式](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-TW-Command-Line-and-Server)

## 🎨 外觀

十種設計或你自己的顏色，1800 多種字型，41 種語言和 3 種方言。連低地德語都有，因為做得到。

<img src="../../../docs/screenshots/zh-TW/designs.webp" alt="外觀" width="100%">

## 🔑 我需要 API 金鑰嗎？

不需要。沒有金鑰時，程式直接從 Steam 讀取你的遊戲庫。有了[免費金鑰](https://steamcommunity.com/dev/apikey)，並且你的遊戲詳情是公開的，它還能知道你在其他裝置上的時間。

📖 [有沒有 API 金鑰？](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-TW-Getting-Started#有沒有-api-金鑰) · [資料與隱私](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-TW-Data-and-Privacy)

# 一切的開始

第一個版本只有一行文字。那是 2026 年 12 月 13 日。

**0.0.6 · 第一個真正的視窗** · 2026年12月13日

<img src="../../../docs/history/v0.0.6.webp" alt="第一個真正的視窗" width="100%">

**0.6.5 · 手機 App** · 2026年12月19日

<img src="../../../docs/history/v0.6.5.webp" alt="手機 App" width="100%">

**1.5.8 · 新視窗** · 2026年12月22日

<img src="../../../docs/history/v1.5.8.webp" alt="新視窗" width="100%">

**3.6.8 · Discord 伺服器也來講述** · 2026年12月31日

<img src="../../../docs/history/v3.6.8.webp" alt="Discord 伺服器也來講述" width="100%">

**📜 [完整的故事，包含所有重大更新和圖片](HISTORY.md)** · [路線圖](ROADMAP.md) · [更新日誌](CHANGELOG.md)

# 社群

**[💬 來 Discord 伺服器](https://discord.gg/tMVYPW7TgJ)**: 提問、報錯和許願的論壇，還有用你的語言發布的每次更新。

| 🐞 [回報錯誤](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [提出想法](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [改進翻譯](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [發起討論](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [常見問題與故障排除](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-TW-FAQ) | 🆘 [協助與聯絡](SUPPORT.md) |

適用[行為準則](CODE_OF_CONDUCT.md)。簡而言之：友善待人。

# 致開發者

| 🛠️ [貢獻指南](CONTRIBUTING.md) | 📘 [開發者指南](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-TW-Developer-Guide) | 🔌 [Remote API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [安全政策](SECURITY.md) |
| ✍️ [程式碼簽章政策](CODE_SIGNING.md) | ♿ [無障礙](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-TW-Home) |

# 授權條款

[MIT](../../../LICENSE)——僅英文授權條款具有法律效力。

封裝好的 Python 程式還包含 PySide6 (LGPLv3) 和 PySide6-Fluent-Widgets (GPLv3)，因此依 GPLv3 條款散布。本儲存庫中的原始碼仍為 MIT。 QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).

<sub>這是譯文，以英文版為準。</sub>
