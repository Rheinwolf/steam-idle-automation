<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 同时 32 款游戏，零负担。" width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · **简体中文** · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## 不用玩，也能积累游戏时间

这个程序为你的 Steam 游戏积累游戏时间，**最多同时 32 款，而且一款都不用启动**。你点一下开始，去倒杯咖啡，游戏库就会自己慢慢完成。

此外还有成就、免费游戏、集换式卡牌、统计和手机应用。一切都在一个像样的窗口里：没有终端，没有配置文件，也不需要计算机学位。

**[⬇️ 下载](#下载)** · **[🚀 入门](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-CN-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-CN-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **开始之前请先读一遍**
>
> **这是谁做的。** 所有代码都由 AI（Claude）编写，没有一行出自我手。创意、功能、设计和测试来自我。我不会编程，但仍然乐在其中。我坦白说出来，好让你自己决定是否信任这个程序。全部源代码都在这里，任何人都可以检查。
>
> **为什么会有它。** 很多类似的工具主要由文字、终端和配置文件组成。我想要一个人人一看就懂的界面，还能用手机遥控，该有的都有。
>
> **Steam 怎么看。** 不怎么高兴。[Steam 订户协议](https://store.steampowered.com/subscriber_agreement/)第 4 节禁止自动化程序，并把虚假的游戏时间列为例子。因此 Valve 可以限制或关闭账户，甚至不事先警告。个别游戏也可能有自己的规则。所以请只用**你自己的**账户，并且**绝不要用于带有反作弊保护的游戏**：那里可能导致封禁。解锁成就默认是关闭的。
>
> **责任与许可证。** 使用本程序风险自负，不提供任何担保。源代码采用 [MIT 许可证](../../../LICENSE)：只要保留许可证文本，你就可以使用、修改和分享。由于内含的窗口库，成品电脑程序适用 GPLv3。本项目与 Valve Corporation 没有关联。Steam 和 Steam 标志是 Valve Corporation 的商标。
>
> **非常欢迎帮忙。** 因为我不会编程，每条提示都加倍珍贵：一个错误、一个想法，或者一句别扭的话，毕竟翻译也是 AI 写的。所有途径都在 [社区](#社区)。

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

## 下载

| 你的设备 | [发布页面](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)上的这个文件 |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

然后启动 Steam，打开程序，点击 **测试（2 分钟）**。如果 Steam 显示有游戏正在运行，就说明一切正常，剩下的交给 **▶ 开始**。程序从不询问你的 Steam 密码。

📖 [安装](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-CN-Installation)

# 它能做什么

<sub>所有图片中的游戏、名字和数字都是虚构的。</sub>

## ⏱ 游戏时间

你定目标，程序按列表完成：固定小时数、通常的通关时间，或者玩到值回票价为止。如果你自己启动游戏，它会让出位置。

<img src="../../../docs/screenshots/zh-CN/playtime.webp" alt="游戏时间" width="100%">

📖 [游戏时间](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-CN-Playtime)

## 🏆 成就

看看每款游戏还差什么，想要的话就解锁。速度和顺序由你决定，也可以像真实玩家一样慢慢来，而不是一秒全开。

<img src="../../../docs/screenshots/zh-CN/achievements.webp" alt="成就" width="100%">

📖 [成就](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-CN-Achievements)

## 🎁 免费游戏和集换式卡牌

找到免费的 Steam 礼包，并在后台按 Steam 的限额领取。Epic、GOG 和 Prime 的免费游戏会通知你，需要的话还能顺便收集集换式卡牌。

<img src="../../../docs/screenshots/zh-CN/free-packages.webp" alt="免费游戏和集换式卡牌" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-CN-Free-Packages)

## 📚 吃灰游戏堆

所有你买了却从没碰过的游戏，以及通关所需的时间。只计算真实的小时数，挂机时间已扣除。自己骗自己也没什么意思。

<img src="../../../docs/screenshots/zh-CN/library.webp" alt="吃灰游戏堆" width="100%">

## 🎲 游戏之夜

勾选今晚谁来玩，就能看到哪些游戏大家都有、谁缺什么、要花多少钱。如果商量不出结果，程序来抽签。

<img src="../../../docs/screenshots/zh-CN/friends.webp" alt="游戏之夜" width="100%">

## 📊 统计

你的总游戏时间、排名，以及到达下一个里程碑的日期。从这里还能打开年度回顾、游戏日记、缺少的 DLC 和另外十几个工具。

<img src="../../../docs/screenshots/zh-CN/statistics.webp" alt="统计" width="100%">

📖 [附加工具](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-CN-Extra-Tools)

## 📱 Android 应用

坐在沙发上查看和控制一切，在家或在外都行，全程加密，无需账户。带有小组件、通知和年度回顾，还能自己更新。

<img src="../../../docs/screenshots/zh-CN/android.webp" alt="Android 应用" width="100%">

📖 [手机遥控](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-CN-Phone-Remote)

## 🍏 iPhone、iPad 和 Mac

**iPhone 和 iPad：** 一款采用 Apple 玻璃风格的专用应用，Android 应用能看到的它都有，另外还支持 Siri 和实时活动。它不在 App Store 中。你可以用 [Sideloadly](https://sideloadly.io/) 和免费的 Apple 账户安装；Apple 每次允许它运行 7 天，Sideloadly 会从电脑上为它续期。使用免费的 Apple 账户时，小组件和真正的推送通知通常无法使用。

<img src="../../../docs/screenshots/zh-CN/iphone.webp" alt="iPhone、iPad 和 Mac" width="100%">

**Mac：** 与 Windows 上相同的程序，适用于 Apple Silicon 的 Mac。第一次启动时请右键点击并选择**打开**，因为 Apple 不认识这个应用。在 Mac 上，Steam 不会透露你自己正在玩哪款游戏，所以依赖这一点的功能在那里没有。

## 🧭 浏览器扩展

直接在 Steam 页面上显示游戏的进度、价值以及是否正在运行。也可以在那里开始和停止。

<img src="../../../docs/screenshots/zh-CN/browser.webp" alt="浏览器扩展" width="100%">

## 🤖 AI 助手

问问 Claude、ChatGPT 或其他助手：“我的游戏库进展如何？”只有你开启后它们才能读取，要控制还需要你再同意一次。

<img src="../../../docs/screenshots/zh-CN/assistants.webp" alt="AI 助手" width="100%">

📖 [AI 助手（MCP）](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-CN-AI-Assistants) · [命令行与服务器模式](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-CN-Command-Line-and-Server)

## 🎨 外观

十种设计或你自己的颜色，1800 多种字体，41 种语言和 3 种方言。连低地德语都有，因为做得到。

<img src="../../../docs/screenshots/zh-CN/designs.webp" alt="外观" width="100%">

## 🔑 我需要 API 密钥吗？

不需要。没有密钥时，程序直接从 Steam 读取你的游戏库。有了[免费密钥](https://steamcommunity.com/dev/apikey)，并且你的游戏详情是公开的，它还能知道你在其他设备上的时间。

📖 [有没有 API 密钥？](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-CN-Getting-Started#有没有-api-密钥) · [数据与隐私](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-CN-Data-and-Privacy)

# 一切的开始

第一个版本只有一行文字。那是 2026 年 12 月 13 日。

**0.0.6 · 第一个真正的窗口** · 2026年12月13日

<img src="../../../docs/history/v0.0.6.webp" alt="第一个真正的窗口" width="100%">

**0.6.5 · 手机应用** · 2026年12月19日

<img src="../../../docs/history/v0.6.5.webp" alt="手机应用" width="100%">

**1.5.8 · 新窗口** · 2026年12月22日

<img src="../../../docs/history/v1.5.8.webp" alt="新窗口" width="100%">

**3.6.8 · Discord 服务器也来讲述** · 2026年12月31日

<img src="../../../docs/history/v3.6.8.webp" alt="Discord 服务器也来讲述" width="100%">

**📜 [完整的故事，包含所有重大更新和图片](HISTORY.md)** · [路线图](ROADMAP.md) · [更新日志](CHANGELOG.md)

# 社区

**[💬 来 Discord 服务器](https://discord.gg/tMVYPW7TgJ)**: 提问、报错和许愿的论坛，还有用你的语言发布的每次更新。

| 🐞 [报告错误](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [提出想法](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [改进翻译](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [发起讨论](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [常见问题与故障排除](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-CN-FAQ) | 🆘 [帮助与联系](SUPPORT.md) |

适用[行为准则](CODE_OF_CONDUCT.md)。简而言之：友善待人。

# 致开发者

| 🛠️ [贡献指南](CONTRIBUTING.md) | 📘 [开发者指南](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-CN-Developer-Guide) | 🔌 [Remote API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [安全策略](SECURITY.md) |
| ✍️ [代码签名政策](CODE_SIGNING.md) | ♿ [无障碍](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-CN-Home) |

# 许可证

[MIT](../../../LICENSE)——仅英文许可证文本具有法律效力。

打包好的 Python 程序还包含 PySide6 (LGPLv3) 和 PySide6-Fluent-Widgets (GPLv3)，因此按 GPLv3 条款分发。本仓库中的源代码仍为 MIT。 QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).

<sub>这是译文，以英文版为准。</sub>
