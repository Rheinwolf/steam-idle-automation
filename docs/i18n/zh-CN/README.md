# <img src="../../../assets/icon.png" alt="" width="64" align="center"> Steam Idle Automation

> [!IMPORTANT]
> **这个应用是怎么做出来的**
>
> 全部代码都由 AI（Claude）编写，我自己一行也没写。创意、功能和设计都是我的。
>
> 我不会编程，但开发和测试这个应用让我乐在其中。
>
> 为什么会有它？许多类似的工具主要是文字、终端和配置文件。我想要一个人人都能看懂的真正界面，还能用手机远程控制，各种功能一应俱全。
>
> **非常欢迎你的帮助！** 发现了错误、有好点子，或者知道更好的说法？翻译也是 AI 写的，所以用你的语言提出的更正特别有帮助。请在 [Discord 服务器](https://discord.gg/tMVYPW7TgJ)上告诉我，或使用[帮助与联系](SUPPORT.md)中的方式。任何支持我都很高兴。
>
> **🐞 [报告错误](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) · 💡 [提出想法](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) · 🌍 [改进翻译](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) · 💬 [发起讨论](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general)**

<!-- badges:start -->
[![Build](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/release.yml?branch=main&label=Build&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/release.yml?query=branch%3Amain)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/tests.yml?branch=main&label=Tests&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/tests.yml?query=branch%3Amain)
[![Updated](https://img.shields.io/github/last-commit/Rheinwolf/steam-idle-automation/main?label=Updated&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/commits/main)
[![Downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![License](https://img.shields.io/github/license/Rheinwolf/steam-idle-automation?label=License&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/blob/main/LICENSE)

[![Languages](https://img.shields.io/badge/Languages-22-blue?logo=googletranslate&logoColor=white)](https://github.com/Rheinwolf/steam-idle-automation/tree/main/docs/i18n)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20Android%20%7C%20iOS-8a2be2)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Wiki](https://img.shields.io/badge/Read-wiki-ff69b4?logo=github)](https://github.com/Rheinwolf/steam-idle-automation/wiki)

[![Stable](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?label=Stable&logo=github&color=blue)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: released](https://img.shields.io/github/release-date/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/latest/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)

[![Newest build](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?include_prereleases&sort=semver&label=Newest%20build&logo=github&color=orange)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: released](https://img.shields.io/github/release-date-pre/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: downloads](https://img.shields.io/github/downloads-pre/Rheinwolf/steam-idle-automation/latest/total?sort=semver&label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
<!-- badges:end -->

> 🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · **简体中文** · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md)

> ℹ️ 这是翻译版本，以英文版本为准。

一个带图形界面、面向**你自己的** Steam 游戏库的一体化工具箱：累计游戏时长、按你选择的节奏解锁成就（可选，默认关闭）、领取免费 Steam 包，并提供更多 Steam 辅助功能——无需真正启动游戏，无需终端，也无需手动编辑配置文件。它是适用于 Windows、macOS（Apple Silicon）和 Linux 的一个程序，另有可选的手机遥控（Android/iOS）。

> ✅ **最新版本 ([GitHub Releases](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)) – Windows x64、macOS Apple Silicon (ARM64)、Linux x86_64 与 Linux ARM64。** 提供全 4 平台开箱即用安装包（Windows `.exe`、macOS ARM64 `.dmg`、Linux `.tar.gz` + `.deb`），支持本地/API 游戏库、游戏时长、成就（7 种排序）、带内置登录的 Free Packages 以及共享数据目录 `Documents/Steam Idle Automation`。

<!-- tour:start -->
## 📸 看看里面

<a href="../../../docs/screenshots/zh-CN/playtime.webp"><img src="../../../docs/screenshots/zh-CN/playtime.webp" alt="游戏时长" width="100%"></a>

**游戏时长:** 最多同时运行 30 款游戏。绿色行表示正在运行，进度条显示离目标还有多远，顶部的卡片告诉你何时全部完成。

<table>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/zh-CN/achievements.webp"><img src="../../../docs/screenshots/zh-CN/achievements.webp" alt="成就" width="100%"></a><br>
<b>成就</b><br>
查看每款游戏还差多少成就。解锁默认关闭；速度和顺序由你决定。
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/zh-CN/free-packages.webp"><img src="../../../docs/screenshots/zh-CN/free-packages.webp" alt="免费包" width="100%"></a><br>
<b>免费包</b><br>
查找免费的 Steam 包，并在 Steam 的限额内于后台领取。右侧的筛选器决定你会得到什么。
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/zh-CN/statistics.webp"><img src="../../../docs/screenshots/zh-CN/statistics.webp" alt="统计" width="100%"></a><br>
<b>统计</b><br>
你的总游戏时长、距离下一个里程碑的倒计时、你的等级以及预计达成日期。
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/zh-CN/designs.webp"><img src="../../../docs/screenshots/zh-CN/designs.webp" alt="外观设计" width="100%"></a><br>
<b>外观设计</b><br>
十种现成设计，或使用你自己的颜色。点一下，窗口立即改变。
</td>
</tr>
</table>

<sub>点击图片可查看大图。图片中的游戏和数字均为虚构。</sub>
<!-- tour:end -->

## 电脑上只有一个程序

Steam Idle Automation 是适用于 Windows、macOS 和 Linux 的 **一个程序**，各处窗口相同。

| | 🐍 **Steam Idle Automation** |
|---|---|
| Windows | `…-Setup.exe` / `…-Portable.exe` |
| Windows ARM64 | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` |
| macOS | `…-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` |
| Linux | `…-linux-….tar.gz` / `.deb` / `-Portable.AppImage` |
| 更新日志 | [CHANGELOG.md](CHANGELOG.md) · [CHANGELOG-Python.md](CHANGELOG-Python.md) |

只有两个更新文件 `…-Python-Tkinter-…-Update.zip` 仍保留旧名称，以便 2.7.0 及更早版本能找到更新。Tkinter 本身自 2.2.8 起已移除。

**🧩 每个系统一个安装程序：** Windows `…-Windows-Setup.exe`（带动画，自动选择 x64 或 ARM64）、Linux `…-Linux-Setup.run`（带动画，自动选择 x86_64 或 ARM64，用 `sh <文件>` 启动）和 macOS `…-macOS-Setup.dmg`。上表中的所有单独文件（安装程序、便携版、软件包）都在发布页面的 `…-All-Files.zip` 中。

**🎒 Linux 和 Mac 便携版:** `…-linux-x86_64-Portable.AppImage`(或 `-arm64-`)只有一个文件——设为可执行(`chmod +x`,或 *属性 → 允许执行*)后双击即可,无需安装。在 Mac 上解压 `…-macos-arm64-Portable.zip` 并启动 `SteamIdleAutomation.app`(首次:右键 → **打开**,因为它没有 Apple 签名)。

程序会自行检查更新。从 1.2.5 起无需安装程序，几秒即可更新：在后台下载 `…-Update.zip`，点击 **⟳ Update now** 即可替换，正在运行的游戏不会中断。

**电脑版 Flutter 程序已停止：** 它的最后版本是 v2.2.8，仍可在[单独的页面](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8)获取。已安装的副本可以继续使用，但不再收到更新。设置和进度是共用的：安装此版本中的程序即可继续。手机应用会保留，并随每个版本提供。

## 功能

- 通过 Steam Web API（`IPlayerService/GetOwnedGames`，包括玩过的免费游戏）加载你的完整 Steam 游戏库。
- 为每款游戏启动一个不可见的后台进程。该进程通过 `steam_api64.dll`（经由 `ctypes` 调用 Steamworks Flat API）以游戏的 AppID 向 Steam 注册，因此 Steam 会将游戏显示为“正在运行”并累计游戏时长。
- **可选：**解锁游戏的全部成就（**默认关闭**）。
- 让每款游戏运行一段可调节的时间（默认：12 小时），然后正常关闭。
- 最多同时运行 30 款游戏（Steam 上限为 32），可调节。
- 跳过已完成的游戏（进度会被保存，因此可以中断后继续）、超过时长上限的游戏以及排除列表中的游戏（默认包括 CS2、Dota 2、TF2、PUBG、Apex 英雄、Rust、彩虹六号：围攻和 GTA V 等多人/反作弊游戏）。
- 实时日志窗口、状态栏、设置保存在 `config.json` 中，双击 `start.bat` 即可启动。

## 系统要求

- Windows 10 或 11
- [Python 3.10 或更高版本](https://www.python.org/downloads/)（安装时勾选 **“Add python.exe to PATH”**）
- 已启动并登录的 Steam 客户端
- 一个 Steam Web API 密钥和你的 SteamID64（见下文）
- 一份 `steam_api64.dll`（见下文——它属于 Valve，因此**不**包含在本仓库中）

## 本地模式（无需 API 密钥）vs Steam Web API 密钥

| 对比项 | ⚡ 仅本地 Steam 客户端（无需密钥） | ✔ Steam Web API 密钥 + 本地缓存 *（推荐）* |
|---|---|---|
| **配置** | 零配置——立即启动，自动从 `loginusers.vdf` 检测账号 | 在 <https://steamcommunity.com/dev/apikey> 免费申请 |
| **私密 Steam 个人资料** | ✅ 即使游戏详情设为私密也可正常运行 | ❌ 需要将 *游戏详情 → 公开* |
| **游戏库完整性** | 所有本地缓存的已购/免费游戏、应用和工具（`packageinfo.vdf` / `appinfo.vdf`） | 完整 Web API + 本地缓存合并（无遗漏） |
| **游戏时长准确度** | 同步到**本机**的本地游戏时长（`localconfig.vdf`） | ✅ 跨所有 PC / Steam Deck 的精准**云端时长** |
| **预先显示成就数量** | 仅限已缓存于 `appcache/stats/*.bin` 的游戏（其余显示 `?`） | ✅ 预先获取**每款**游戏的精准 `已解锁 / 总数`（约 3 秒），自动跳过 100% 完成的游戏 |
| **挂时长与解锁成就** | ✅ 100% 相同（通过运行中的 Steam 客户端 + `steam_api64.dll`） | ✅ 100% 相同（通过运行中的 Steam 客户端 + `steam_api64.dll`） |

## 安装（分步说明）

1. **下载：**在项目页面点击绿色的 **Code** 按钮 → **Download ZIP**，或从 [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) 下载最新的 ZIP，解压到你选择的文件夹。
2. **获取 `steam_api64.dll`：**打开你的 Steam 游戏库文件夹（例如 `C:\Program Files (x86)\Steam\steamapps\common`），在任意已安装游戏的文件夹中搜索 `steam_api64.dll`，并将其**复制**到工具文件夹（与 `start.bat` 放在一起）。
3. **获取 API 密钥：**打开 <https://steamcommunity.com/dev/apikey>，登录后在域名处填写 `localhost`，接受条款并点击**注册**。请妥善保管密钥。
4. **查找你的 SteamID64：**在 Steam 客户端中点击右上角的用户名 → **账户明细**。以 `7656119…` 开头的 17 位数字就是你的 SteamID64。
5. **启动：**双击 `start.bat`。输入 API 密钥和 SteamID64，点击 **Test (2 min)** 检查 Steam 是否显示游戏正在运行，然后点击 **Show list** 查看将处理哪些游戏以及需要多长时间，最后点击 **Start**。你可以随时关闭窗口——正在运行的游戏会被正常停止，下次启动时会从上次中断处继续。`test_worker.bat` 仍可用于无界面的快速测试。

## 📱 手机遥控（0.5.7 新增）

用手机浏览器控制程序——无需应用商店、无需账号、不经过云端。

1. **在电脑上：** *设置 → 手机遥控 → 开启*。会显示一个二维码和 8 位配对码。
2. **在手机上（同一 Wi-Fi）：** 用相机扫描二维码。首次启动时 Windows 会询问防火墙——点击 *允许访问*。
3. **像应用一样：** iPhone：*分享 → 添加到主屏幕*；Android：*安装应用*。

你可以看到带进度和剩余时间的概览，启动/停止 ⏱ 游戏时长、🏆 成就和 🎁 Free Packages，带搜索的列表，一键操作单个游戏，并行游戏数量，日志以及通知（游戏达到目标、已添加包、运行完成）。

- **在外面：** 在电脑和手机上安装 [Tailscale](https://tailscale.com/)，使用标记为 *Tailscale* 的地址（100.x.x.x）。
- **安全：** 默认关闭。每个请求都需要配对码，输错 10 次会把该地址锁定一分钟，*新配对码* 会断开所有手机。成就只有在手机上确认后才会开始。
- **加密（0.7.7 新增）：** 连接使用 PC 自己生成证书的 HTTPS；应用通过二维码校验其指纹，中间的任何人都无法窃听或冒充 PC。*新证书*：*从不*、*每次启动* 或 *每 X 天/周*——已配对手机会自动接受。浏览器对每个证书提醒一次（自签名），这是正常的。
- **开发者：** 未来原生应用使用的 API 见 [docs/REMOTE_API.md](../../REMOTE_API.md)。

### 📱 Android 和 iPhone 手机应用（0.6.5 新增）

用真正的应用代替浏览器页面——功能相同，另有二维码扫描、多台电脑和后台通知。每种手机都有原生应用：Android 用 Kotlin 和谷歌的 Material 3 Expressive，iPhone 用 SwiftUI 和 Liquid Glass（`mobile/`）；每个版本都会以与电脑程序相同的版本号发布它。

- **Android：** 从发布页下载 `SteamIdleAutomation-vX.Y.Z-Android.apk`，打开并允许一次 *安装未知应用*。更新会直接覆盖旧版本安装。
- **iPhone：** 下载 `SteamIdleAutomation-vX.Y.Z-iOS-unsigned.ipa`，用 [Sideloadly](https://sideloadly.io/) 和你自己的 Apple ID（免费）安装。Apple 允许此类应用运行 7 天；只要 Sideloadly 在电脑上运行，就会自动续期。
- **配对：** 在电脑上打开 *设置 → 手机遥控*，在应用中点 *添加电脑 → 扫描二维码*。
- **通知 – 直接来自手机应用 (2.3.7):** 手机应用与电脑保持自己的连接，在家直接连接，外出时通过您自己的信箱。为此 Android 会显示一条小的静音通知，可以隐藏。您可以选择要通知的内容。 真正的推送需要付费的 Apple 开发者账户，以及放在您自己的 Cloudflare 信箱中的密钥。在此之前由 iOS 决定应用何时可以查看，因此消息可能会晚到。
- **推送消息到手机 (1.8.8):** 游戏达到目标、全部完成、有任务停止、新增免费包。现在出门在外也能收到消息，手机应用无需运行。 Apple 不允许用 Sideloadly 安装的应用接收推送，因此由免费应用 *ntfy*（iPhone 和 Android）接收消息。开启后，在 ntfy 中输入一次私人频道，再发送测试即可。

## 🤖 AI 助手（MCP） （1.1.0 新增）

不用在列表里翻来翻去，直接问 AI：*“我的游戏库进度如何？”*、*“哪 10 款游戏快完成了？”*、*“Free Packages 为什么暂停了？”*、*“价格目标是怎么算的？”*——如果你允许，还可以说 *“停止游戏时长”*。

本程序使用 **MCP**（Model Context Protocol），这是 Claude、ChatGPT/Codex、Gemini CLI、Cursor、VS Code、Windsurf、LM Studio 等众多应用都能理解的开放标准。一个接口适用所有 AI——没有哪个需要单独的接口。

1. *设置 → AI 助手（MCP）→ 允许 AI 助手。*
2. 点击 **连接 Claude** → **在 Claude 中打开扩展**，并在 Claude 中确认 *安装*。其他 AI 应用：**其他 AI 应用…**，选择应用并复制显示的文本。
3. 窗口显示三盏灯；Claude 连接后第三盏灯变绿。问 Claude：*“我的 Steam 库进展如何？”*

- **始终可用（只读）：** 三种模式的状态和剩余时间 · 按名称、状态、进度、时长或未解锁成就搜索大列表（数千款游戏）· 列表统计 · 在所有列表中查找某款游戏 · 日志（已过滤机密）· 事件（运行结束、达到目标、新增游戏包）· 22 种语言的本手册。
- **仅在 *允许控制* 时：** 启动/停止游戏时长、成就和 Free Packages · 重新加载游戏库 · 同时运行的游戏数 · 启动/停止单个游戏。成就还需要你在聊天中说 *可以*：AI 必须先询问。
- **默认关闭。** 控制是第二个独立开关（会确认一次）。
- **只监听 127.0.0.1**——你的网络和互联网上的任何东西都访问不到它。
- 绝不泄露 Steam Web API 密钥、登录 Cookie、手机配对码或其密钥。日志行会被过滤。
- 📖 [Wiki: AI 助手（MCP）](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-CN-AI-Assistants) · [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md) · [Claude plugin](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin)

## ⌨️ 命令行与服务器模式 （1.5.5 新增）

可以用文字命令启动、停止和查看一切，也可以让程序不开窗口运行，例如在家用服务器上。那里的 Steam 必须正在运行并已登录。只有这台电脑上你的用户账户可以使用。

```bash
steam-idle status
steam-idle start playtime
steam-idle serve playtime
```

- **Docker 镜像：** `ghcr.io/rheinwolf/steam-idle-automation:server` 含 Steam 和用于登录的浏览器窗口。登录由你自己完成。容器内的登录和挂机尚未用真实账户测试。
- 📖 [Wiki: 命令行与服务器模式](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-CN-Command-Line-and-Server)

## 路线图

| 版本 | 内容 | 状态 |
|---|---|---|
| 0.0.1 | 首次提交：包含 README 的仓库 | ✅ |
| 0.0.2 | 项目框架、许可证、文档、翻译 | ✅ |
| 0.0.3 | 修复：SHA-256 仓库的发布流程 | ✅ |
| 0.0.4 | 后台工作进程（经由 `ctypes` 调用 `steam_api64.dll`、支持多个 SDK 版本、可选成就解锁） | ✅ |
| 0.0.5 | Tkinter 界面、加载游戏库、筛选、队列、进度文件、`start.bat` | ✅ |
| 0.0.6 | 带实时概览的现代深色界面：运行中的游戏、剩余时间、进度条 | ✅ |
| 0.0.7 | 目标游戏时长：每个游戏只运行到略超目标，最短的优先 | ✅ |
| 0.0.8 | “仅成就”模式：不刷游戏时长即可解锁成就 | ✅ |
| 0.0.9 | 整个游戏库：免费许可、已安装应用/工具、自定义 AppID、筛选、全库进度 | ✅ |
| 0.1.0 | 完整本地 Steam 游戏库（`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`）、自动查找 `steam_api64.dll`、便携版与安装版 `.exe` | ✅ |
| 0.1.1 | 修复：GitHub Actions 中的 Windows 发布冒烟测试 | ✅ |
| 0.1.2 | 修复：Steam SDK 1.35–1.49 DLL 的成就（通过 ISteamClient） | ✅ |
| 0.1.3 | 成就解锁节奏（每款上限与秒级间隔）及可选共享数据目录（`Documents\Steam Idle Automation`） | ✅ |
| 0.1.4 | 完整成就总览（`已解锁 / 总数`、进度条、未完成与已完成游戏、实时更新） | ✅ |
| 0.1.5 | 开始按钮识别当前模式，成就节奏预览 | ✅ |
| 0.1.6 | 成就模式独立的同时运行游戏数设置（默认 1），与挂时长分离 | ✅ |
| 0.1.7 | 可选 API 密钥（免配置本地 Steam 模式 + 优缺点对比，填写密钥自动启用混合模式） | ✅ |
| 0.1.8 | 自动清理未安装游戏的 Steam 残留（空 `shadercache` 目录与注册表项）、界面提示及一键重启 Steam | ✅ |
| 0.1.9 | **🎁 免费包与自动流水线：** 详细搜索与筛选（全部 / 排除试玩 / 含成就 / SteamDB 导入）→ 后台添加（50/小时循环）→ 刷新库 → 解锁成就 → 挂时长 | ✅ |
| 0.2.0 | **🎁 免费包实时总览与成就数降序排序：** 6 列实时表格（含原因详情）、`🏆 最多成就优先`、CookieJar 修复、会话检测与可靠的 50/小时 冷却识别 | ✅ |
| 0.2.1 | **🎁 概览内整合 Free Packages、设置整理与冷却自动检测：** 概览内紧凑视图（`⏱` / `🏆` / `🎁`），会话与流水线设置移至设置页，可调 60 秒自动冷却检测并从头重试不遗漏任何游戏 | ✅ |
| 0.2.2 | **共享 32 槽位池、独立启停、`0 = 关闭`/无限模式及全部 Free Packages 实时流式加载 + 缓存：** 游戏时长、成就与 Free Packages 独立启停并附 `32/32` 警告，移除附加选项中的旧成就开关，取消 `x/50` 限制并实时排序写入 `free_cache.json` | ✅ |
| 0.2.3 | **全 3 种模式的自适应学习 ETA（`eta_stats.json`）：** 游戏时长、成就与 Free Packages 均显示剩余耗时及预计完成日期/时间（跨小时与多日持续学习真实节奏，越跑越准）+ 实时扫描 ETA | ✅ |
| 0.2.4 | **虚拟化完整目录表格（`VirtualTable`，66,000+ 行 60 FPS）：** 移除 450 行上限，全部 Free Packages 均可滚动浏览（含 `#` 列与实时范围）+ 虚拟化游戏库表与 `packageinfo.vdf` 缓存 | ✅ |
| 0.2.5 | **自动刷新（启动与运行中）+ 待机模式：** 启动必刷新、运行中定期刷新（默认3分钟）及 Free Packages 领取后自动唤醒，完成后保持 **⏸ 待机** 等待新游戏直至手动停止 | ✅ |
| 0.2.6 | **稳定 100% Free Packages 扫描器：** 带实时倒计时的 `HTTP 429` 自动续扫与动态调速，以及 `5xx` / `IncompleteRead` / 中途空页自动重试，10,000–66,000+ 包全程不中断 | ✅ |
| 0.2.7 | **整行高亮 + 双击打开 Steam、Worker UTF-8 修复与 100 % 扫描：** 单击整行高亮、双击打开商店页；修复 `cp1252` 崩溃；确定性 `Released_DESC` 无重复扫描 + 夜间会话过期非阻塞提醒 | ✅ |
| 0.2.8 | **内置 Steam 迷你浏览器登录与 24 小时自动续期（`steam_login.py`）：** 一键 `🌐 Steam Login` 免 F12 自动获取并验证 `sessionid` + `steamLoginSecure` + 后台静默 24 小时续期 | ✅ |
| 0.2.9 | **迷你浏览器 Windows 11 Edge 修复：** 解决兼容层重启导致的提前取消（`--edge-skip-compat-layer-relaunch`），CDP 存活监测 + `Browser.close` 干净退出 + 跳转 Steam 主页 | ✅ |
| 0.3.0 | **可配置连续调试日志 (`debug_log.py`)：** 3 级可选（**关闭**／**仅重要**／**全部详细**，含 `worker --debug`、HTTP/CDP/槽位池/崩溃捕获），单文件 `steam_idle.log` 每次重启自动留空行追加、自动脱敏与 **📜 日志** 快捷工具栏 | ✅ |
| 0.3.1 | **防误判 3 次拒绝自动跳过与可点击「已跳过 ↗」详情窗：** 锁区/异常免费包在非冷却期间连续 3 次确认拒绝后自动跳过（探测自动轮换），原因持久化至 `claimed_free.json`，点击**已添加**下方 **`X 已跳过 ↗`** 可筛选、搜索、直达 Steam 并一键 **↻ 重试** | ✅ |
| 0.3.2 | **常驻、更大、高对比度滚动条：** 25,000–100,000+ 行保持最小 10% 滑块高度（`virtual_table.py`），约 19 px 钢蓝色常驻设计并替换**📜 日志**自动隐藏滚动条 | ✅ |
| 0.3.3 | **右键手动跳过菜单：** 在 **🎁 Free Packages** 中右键任意行即可跳过/撤销、打开 Steam 或复制 ID——冷却中即时生效，并在 **`X 已跳过 ↗`** 中归类为 **👤 手动跳过** | ✅ |
| 0.3.4 | **防连续 3+ 锁区包死锁的全列表随机抽检：** 连续 3 次 `HTTP 500` 进入冷却前从全目录随机抽取最多 2 个新包验证（10+ 连续锁区包也能自动跳过不卡死，冷却探测同步随机化） | ✅ |
| 0.3.5 | 失败的随机测试回到原来的位置（不再有卡住的绿色行），表格颜色更清晰 | ✅ |
| 0.3.6 | 可选择的成就顺序（7 种模式 + 实时重新打乱） | ✅ |
| 0.3.7 | 成就表与启动队列 1:1 对应，右键“重新检查” | ✅ |
| 0.3.8 | 跨平台稳定版：Windows x64、macOS Apple Silicon、Linux x86_64 和 ARM64 | ✅ |
| 0.3.9 | 深色 Windows 标题栏、整洁的下拉列表、右键启动/领取单个项目 | ✅ |
| 0.4.0 | Free Packages 把新游戏实时推送到游戏时间和成就 | ✅ |
| 0.4.1 | 修复：关闭最大化窗口不再点击到后面的窗口 | ✅ |
| 0.4.2 | 新版本：原生 Flutter/Dart 桌面应用 | ✅ |
| 0.4.3 | Flutter 版：拥有 Python 应用的全部功能，另有回归测试 | ✅ |
| 0.4.4 | Flutter 版：全部设置、封面缓存、完整调试日志和 Windows 安装程序 | ✅ |
| 0.4.5 | Free Packages：实时统计、就地扫描设置、8 种排序 | ✅ |
| 0.4.6 | 修复 Free Packages 列表：成就、排序、暂停原因、名称、AppID 和选择 | ✅ |
| 0.4.7 | Flutter：之前只被保存的设置现在真正生效，安全确认，“显示列表”和“测试会话” | ✅ |
| 0.4.8 | Flutter：右键菜单、完整的跳过列表、说明文字、独立数据文件夹、商店扫描顺序 | ✅ |
| 0.4.9 | Flutter 应用支持英语和德语，可切换语言 | ✅ |
| 0.5.0 | Python 应用：Free Packages 列表顺序、状态标签页和可点击的磁贴 | ✅ |
| 0.5.1 | 成就运行中跳过 Steam 拒绝的游戏 | ✅ |
| 0.5.2 | Python 和 Flutter 使用各自的安装程序，版本号正确 | ✅ |
| 0.5.3 | Python/Tkinter 和 Flutter/Dart 成为两个独立的程序 | ✅ |
| 0.5.4 | 重新找到整个游戏库（Steam 新的分片 appinfo 缓存） | ✅ |
| 0.5.5 | 游戏时间顺序（剩余时间最少的优先）并在目标处可靠停止 | ✅ |
| 0.5.6 | 按启动顺序的单一列表、成就标签页、Flutter Portable 为单个 EXE | ✅ |
| 0.5.7 | 📱 两个程序都支持手机遥控 | ✅ |
| 0.5.8 | 两个程序的组合 Setup；每个 Setup 也是更新程序 | ✅ |
| 0.5.9 | 每个表格列都有搜索框 | ✅ |
| 0.6.0 | Steam 真实的免费许可上限、HTTP 403 修复、全部 84 个结果代码 | ✅ |
| 0.6.1 | Linux（AppImage）和 macOS（ZIP）便携版 | ✅ |
| 0.6.2 | 来自 Steam 账户的已拥有游戏、领取前预检查、忽略/愿望单筛选 | ✅ |
| 0.6.3 | 跳过受保护的成就，退款保护 | ✅ |
| 0.6.4 | Steam 登录 Cookie 保存在 Windows 凭据管理器中 | ✅ |
| 0.6.5 | 📱 适用于 Android 和 iPhone 的手机应用 | ✅ |
| 0.6.6 | Free Packages：只要赠送，试玩版真正关闭 | ✅ |
| 0.6.7 | 每个游戏的成就视图：解锁或锁定单个成就 | ✅ |
| 0.6.8 | 自然解锁：最常见的先解锁，随机暂停 | ✅ |
| 0.6.9 | 守望模式：自动领取限时赠送 | ✅ |
| 0.7.0 | 清理免费许可 | ✅ |
| 0.7.1 | 挂交换卡牌 | ✅ |
| 0.7.2 | 你自己玩游戏时暂停挂机 | ✅ |
| 0.7.3 | 使用 Steam 自带的 steamclient64.dll | ✅ |
| 0.7.4 | 一次兑换大量 Steam 激活码 | ✅ |
| 0.7.5 | 愿望单和优惠提醒 | ✅ |
| 0.7.6 | 磁盘空间和安装 | ✅ |
| 0.7.7 | 加密的手机遥控（带证书固定的 TLS） | ✅ |
| 0.7.8 | 存档管理器 | ✅ |
| 0.7.9 | 运行中的游戏不再重复显示当前运行 | ✅ |
| 0.8.0 | 可选的游戏库整理，更聪明的免费许可清理 | ✅ |
| 0.8.1 | 会学习你节奏的多阶段剩余时间估算 | ✅ |
| 0.8.2 | 来自成熟库的证书（不自制加密） | ✅ |
| 0.8.3 | 挂机目标“每小时价格” | ✅ |
| 0.8.4 | 经过验证的更新、更安全的手机遥控、已审查代码扫描 | ✅ |
| 0.8.5 | 带账户价值的统计面板 | ✅ |
| 0.8.6 | 社区规范、模板和 17 种语言的 Wiki | ✅ |
| 0.8.7 | 完整 Wiki：17 种语言共 12 页 | ✅ |
| 0.8.8 | Wiki 暂时撤回 | ✅ |
| 0.8.9 | Free Packages 在断网后继续运行 | ✅ |
| 0.9.0 | 完整 Wiki：17 种语言共 12 页 | ✅ |
| 0.9.1 | 随电脑自动启动、重启后继续、手机离线提醒 | ✅ |
| 0.9.2 | 识别没有本体游戏的 DLC 和模组 | ✅ |
| 0.9.3 | 免费本体游戏优先，跳过付费游戏，修复“重试已跳过” | ✅ |
| 0.9.4 | 重试受保护的成就，Free Packages 重新加载对话框 | ✅ |
| 0.9.5 | Free Packages 缓存以可读方式保存（每行一条） | ✅ |
| 0.9.6 | 从独立标签页的菜单重试受保护的成就 | ✅ |
| 0.9.7 | 搜索时计数如实，对话框在应用窗口上方打开 | ✅ |
| 0.9.8 | 每个没有免费许可的商店页面都有明确原因 | ✅ |
| 0.9.9 | Setup 先关闭正在运行的程序，保留桌面快捷方式，Design Alpha 外观 | ✅ |
| 1.0.0 | 识别抢先体验，激活上限由 Steam 决定 | ✅ |
| 1.0.1 | Design Alpha Setup 实时显示已复制文件的列表 | ✅ |
| 1.0.2 | 两个应用都能防崩溃保存，发布闸门 | ✅ |
| 1.0.3 | 按列表显示的顺序领取软件包 | ✅ |
| 1.0.4 | 每次发布都精确构建启动它的那个提交 | ✅ |
| 1.0.5 | 在 Steam 上限处不再误报“会话已过期” | ✅ |
| 1.0.6 | 宽屏上设置页面最多分三列 | ✅ |
| 1.0.7 | 三种模式的总剩余时间 | ✅ |
| 1.0.8 | 组合目标，运行中实时更改目标 | ✅ |
| 1.0.9 | 与 Steam 个人资料一致的成就计数（可关闭） | ✅ |
| 1.1.0 | 🤖 AI 助手（MCP）：Claude、ChatGPT/Codex、Gemini CLI、Cursor … 可以读取并（可选）控制程序 | ✅ |
| 1.1.1 | “连接 Claude Desktop”能找到新的 Claude 数据文件夹 | ✅ |
| 1.1.2 | 在时钟旁继续运行（带概览的托盘图标），记住窗口 | ✅ |
| 1.1.3 | 在设置中说明 Steam 个人资料检查并可重新开始；修正个人资料数字 | ✅ |
| 1.1.4 | 路线图重新完整，每次发布都成为 GitHub 部署 | ✅ |
| 1.1.5 | Windows .exe 使用自建引导程序并带文件信息（发布者 Rheinwolf），减少 Defender 误报 | ✅ |
| 1.1.6 | 每次发布也都有自己的软件包；旧版本已补记为部署 | ✅ |
| 1.1.7 | 每个 JSON 文件易读并按 A–Z / 0–∞ 排序，新条目插入到正确位置 | ✅ |
| 1.1.8 | 两个程序都提供原生 Windows ARM64 下载（Steam 工作进程仍为 x64） | ✅ |
| 1.1.9 | 缓存整个 Steam 目录（更新 / 重建）及独立缓存文件夹 | ✅ |
| 1.2.0 | 目录收录每个应用（试玩版、DLC、模组 …），附商店信息和统计窗口 | ✅ |
| 1.2.1 | 一份共同的更新日志：共同的更改只写一次 | ✅ |
| 1.2.2 | 用 Windows 加密的配对、一次性验证码、重新找到电脑、自定义 TOTP 密码、应用启动界面 | ✅ |
| 1.2.3 | Flutter 修复：加密旧设置不再占用 config.json | ✅ |
| 1.2.4 | 两个程序共用一个动画 Windows 安装程序 (x64/ARM64)，单独文件放在一个 ZIP 中 | ✅ |
| 1.2.5 | 无需安装程序几秒内更新：后台下载、一键、游戏不中断 | ✅ |
| 1.2.6 | Flutter 程序支持 Linux 和 macOS，Linux（.run）与 macOS（.dmg）各一个安装程序 | ✅ |
| 1.2.7 | Steam 登录在更新后保留，关闭登录窗口不再卡住按钮 | ✅ |
| 1.2.8 | Steam 个人资料检查再次覆盖整个目录（先取数量，429 减速） | ✅ |
| 1.2.9 | 各处默认使用 Steam 自己的 steamclient64.dll（游戏 DLL = 调试选项） | ✅ |
| 1.3.0 | 每个部署都显示自己的版本，不再缺漏 | ✅ |
| 1.3.1 | 所有缓存合并为一个 SQLite 文件 (steam_cache.db)，设置中的缓存管理 | ✅ |
| 1.3.2 | 1.3.1 的完整 Windows 版本(Flutter 测试也在 Windows 上运行) | ✅ |
| 1.3.3 | 两个程序始终使用最新 SQLite,缓存管理中显示版本 | ✅ |
| 1.3.4 | 缓存管理实时且准确，Free Packages 缓存包含所有类型 | ✅ |
| 1.3.5 | 每个拉取请求的预览版 Windows 安装程序（发布前试用） | ✅ |
| 1.3.6 | 在每个系统上用 AES-256 加密所有机密 + 迁移包（Argon2id） | ✅ |
| 1.3.7 | 统计与成就编辑器（像 SAM/SGI 一样修改数值、备份、20 个选项） | ✅ |
| 1.3.8 | 挂机计划：每个功能何时运行（规则、按功能、日期范围） | ✅ |
| 1.3.9 | 来自 Ludusavi 数据库的 Steam Cloud 之外存档位置 | ✅ |
| 1.4.0 | Python 界面支持 17 种语言，跟随系统语言 | ✅ |
| 1.4.1 | 存档编辑器（JSON/INI/XML/plist/SQLite/注册表/十六进制，每次修改前备份，22 个选项） | ✅ |
| 1.4.2 | 支持 Liquid Glass（iOS 26）的原生 iPhone 应用，新图标，26 项外观选项 | ✅ |
| 1.4.3 | Flutter 界面支持 17 种语言，跟随系统语言 | ✅ |
| 1.4.4 | 修复：Python 版点击“检查更新”时窗口卡死 | ✅ |
| 1.4.5 | 修复：Free Packages 不再列出尚未发行（“即将推出”）的游戏 | ✅ |
| 1.4.6 | 缓存和 Steam 目录集中到一处，个人资料检查不再从库重新开始 | ✅ |
| 1.4.7 | 独立的存档标签页：搜索整个库，一键编辑、备份或打开存档；右键 → 编辑存档 | ✅ |
| 1.4.8 | 修复：鼠标滚轮也会滚动对话框后面的窗口 | ✅ |
| 1.4.9 | 商店搜索选项卡：整个 Steam 目录、筛选、预设、隐藏已拥有的游戏 | ✅ |
| 1.5.0 | 更新窗口显示共同更改；所有用户安装也能一键更新 | ✅ |
| 1.5.1 | Free Packages：按评价、标签和语言精细筛选，Playtest，玩游戏时暂停 | ✅ |
| 1.5.2 | 在其他设备（如 Steam Deck）上玩游戏时暂停挂机 | ✅ |
| 1.5.3 | 收藏夹按规则自动填充（试用版、100 %、类型、标签、评价……），带预览和备份 | ✅ |
| 1.5.4 | 像真实通关一样的解锁节奏：顺序和间隔来自全球解锁率或好友的公开资料 | ✅ |
| 1.5.5 | 命令行与无窗口服务器模式，另有内置 Steam 的 Docker 镜像 | ✅ |
| 1.5.6 | Flutter 程序也有 AI 助手；每个版本附带真正的 Claude 插件；带指示灯的连接窗口 | ✅ |
| 1.5.7 | 明文存档、20 款游戏的作弊菜单、来自独立 GitHub 仓库的模组(仅限离线游戏) | ✅ |
| 1.5.8 | 新的 Python 窗口 (Qt)，带有设计、环绕光和流畅滚动；经典窗口仍可使用 | ✅ |
| 1.5.9 | 无需密码切换自己的 Steam 账户；每个账户都有自己的列表和设置 | ✅ |
| 1.6.0 | Linux 只需一个带动画的安装程序：两个程序、x86_64 和 ARM64 都在一个文件里 | ✅ |
| 1.6.1 | 集换式卡牌、库存和社区市场合并到一个窗口:价格、宝石价值、缺少的卡牌,只有你同意后才会出售 | ✅ |
| 1.6.2 | Steam 活动助手：特卖免费送什么、还差什么、日期和提醒；可按需浏览探索队列 | ✅ |
| 1.6.3 | 管理截图（备份、恢复、导出、添加）和创意工坊文件，包括已卸载游戏的残留 | ✅ |
| 1.6.4 | 挂机目标“通关所需的时间”（IGDB 或自己的时间），库中新增一列 | ✅ |
| 1.6.5 | 库中最快 100 %、为每个成就搜索指南、解锁走势图 | ✅ |
| 1.6.6 | 将空闲的成就位置用于游戏时间 | ✅ |
| 1.6.7 | Flutter 程序：更新后立即可用，正在运行的游戏保持可见，窗口在正确的显示器上打开 | ✅ |
| 1.6.8 | 用 Steam 和 SteamGridDB 补全缺失的游戏图片，Python 库列表显示图片 | ✅ |
| 1.6.9 | Steam 家庭：显示借用游戏及其所有者，并以谨慎的规则挂机 | ✅ |
| 1.7.0 | 所有新功能一起测试：修复共享位置、小窗口和残留的德语文本 | ✅ |
| 1.7.1 | 用你的语言显示完整更新日志的更新窗口；跳过未完成的版本 | ✅ |
| 1.7.2 | 新窗口：滚动流畅、筛选无需等待、图片提前载入；切换窗口时游戏继续运行 | ✅ |
| 1.7.3 | 安装程序可在游戏运行时更新 | ✅ |
| 1.7.4 | 可选择提前加载整个 Steam 商店的图片：先测量大小，可暂停和继续 | ✅ |
| 1.7.5 | 没有许可证的游戏算作已检查，不再一直停在未完成 | ✅ |
| 1.7.6 | 每个游戏列表最左侧显示行号，仅供滚动时参考 | ✅ |
| 1.7.7 | 自动更新：关闭、仅下载或自动安装，可自定检查时间，且没有 Windows 询问 | ✅ |
| 1.7.8 | Steam 图片服务器迁移后，商店图片可以重新加载，错误提示会说明真正的原因 | ✅ |
| 1.7.9 | 新窗口整洁紧凑：独立菜单项、居中的设置、列表和窗口缩放 | ✅ |
| 1.8.0 | 自动更新不再等待 Free Packages，后者随后从原处继续 | ✅ |
| 1.8.1 | 即使未保存 Steam 登录，更新后 Free Packages 也会继续 | ✅ |
| 1.8.2 | 游戏时间只计算一次：更新、停止和暂停后小时数正确 | ✅ |
| 1.8.3 | 所有文件夹集中在一个概览中：各自移动到自己的位置，安全复制并比较 | ✅ |
| 1.8.4 | 新的免费包从 Steam 的变更列表实时送达，并排到队列最前面 | ✅ |
| 1.8.5 | 更新可以通过推送通知，而不必反复查找；固定查找时间已移除 | ✅ |
| 1.8.6 | 更新后，即使窗口曾被最小化，也会以最大化状态回到原来的显示器 | ✅ |
| 1.8.7 | 只要程序在运行，时钟旁的图标就一直在 | ✅ |
| 1.8.8 | 手机应用关闭时也能收到推送消息，电脑失联时还会报警 | ✅ |
| 1.8.9 | 卡牌市场:最高求购单、为自己的上架物品重新定价、制作和打开补充包、修复社区登录 | ✅ |
| 1.9.0 | 商店搜索和收藏规则支持通关时间、Steam Deck 和 ProtonDB，新增模板“已精通”和“已弃坑” | ✅ |
| 1.9.1 | 徽章会显示 SteamCardExchange 的机器人有哪些缺少的卡牌，并附链接（不会发送交易报价） | ✅ |
| 1.9.2 | Steam Deck：Decky 插件在游戏模式中显示挂机状态，并可启动或停止电脑 | ✅ |
| 1.9.3 | 库存成为主页面：筛选、保护，并卖掉所有从不使用的物品 | ✅ |
| 1.9.4 | 绊线：当 Steam 没有增加游戏时间或显示的时长不同时，应用会自动发现 | ✅ |
| 1.9.5 | 统计页面新增排名猎人:总游戏时间、距下一目标的实时倒计时、专属头衔 | ✅ |
| 1.9.6 | 每天早上手机收到一份报告：自昨天以来的时长、新的免费游戏、成就和错误 | ✅ |
| 1.9.7 | 一个按钮全部停止，另一个还会真正关闭程序 | ✅ |
| 1.9.8 | 年度回顾：你电脑的人事档案，包含时长、班次和工作证明，仅使用已记录的数据 | ✅ |
| 1.9.9 | 您自己启动第 33 个游戏时发出通知；挂机游戏可以让出位置 | ✅ |
| 2.0.0 | Steam 登录会及时自动续期；如果过期，只有 Free Packages 等待 | ✅ |
| 2.0.1 | 经典窗口也有排行猎手，总游戏时间处处一致，用你的语言解释 Steam 上限 | ✅ |
| 2.0.2 | 内存占用大幅减少：Steam 目录在内存中只保留一份，也可以只保留活动部分 | ✅ |
| 2.0.3 | 用手机登录 Steam：点一下打开 Steam 应用，Free Packages 继续运行 | ✅ |
| 2.0.4 | Python 程序启动更快：先窗口、概览和正在运行的游戏，其余逐个加载 | ✅ |
| 2.0.5 | iPhone 应用：每张卡片和每款游戏都能打开页面，iOS 27 设计、实时活动、小组件、Siri；Android 上有同样的页面 | ✅ |
| 2.0.6 | iPhone 应用现名 *Idle Remote*，无需电脑的演示，已为 TestFlight 和 AltStore PAL 做好准备 | ✅ |
| 2.0.7 | Python 程序的新窗口更流畅：主题、页面和列表立即响应，正在运行的游戏显示为绿色 | ✅ |
| 2.0.8 | 最多 32 个喜欢的游戏的播放列表，一直运行到您停止，以及仅付费游戏模式 | ✅ |
| 2.0.9 | 电脑灯光（RGB）：键盘、鼠标和风扇显示窗口的环绕灯光 | ✅ |
| 2.1.0 | 游戏时间列表新增“全部”“未完成”“已完成”“已跳过”选项卡，始终实时更新 | ✅ |
| 2.1.1 | 按每个新游戏的价格搜索便宜的游戏包，勾选的游戏一起放入 Steam 购物车 | ✅ |
| 2.1.2 | 排行猎手支持 Steam Ladder:你在世界、地区和国家的排名,以及接下来会超过谁 | ✅ |
| 2.1.3 | 移动文件夹：进度条始终前进；窗口在程序所在处打开；完整更新日志可离线查看 | ✅ |
| 2.1.4 | 所有窗口共用一个图片库；游戏列表、愿望单、库存和价格启动后立即可见；所有缓存在一张表中 | ✅ |
| 2.1.5 | 重装 Windows 后连接旧的数据文件夹：自动识别并合并，不覆盖任何内容 | ✅ |
| 2.1.6 | 外出时无需 VPN 的手机遥控：通过你自己的免费 Cloudflare 账户中的信箱；Tailscale 仍可选用，并附分步帮助 | ✅ |
| 2.1.7 | 您启动游戏时挂机游戏自动让位，始终保持 32 个；更新后不再出现 33 个游戏 | ✅ |
| 2.1.8 | 运行期间成就只计算一次；游戏时间和状态栏与打开的视图一致；经典窗口重绘不再卡顿 | ✅ |
| 2.1.9 | 礼包目录：Steam 上的每一个礼包都存入缓存数据库，并通过 Steam 的变更列表保持最新 | ✅ |
| 2.2.0 | 更新日志：未完成的版本带有标记，任何旧版本都可以找回 | ✅ |
| 2.2.1 | 成就标签页中的表格：游戏库、免费礼包和 Steam 上的所有游戏，并列出 Steam 个人资料计入的部分 | ✅ |
| 2.2.2 | 手机遥控：地址列表说明 Cloudflare 的作用以及是否已设置 | ✅ |
| 2.2.3 | 手机遥控：在家和外出合为一张卡片，地址固定，并显示当前路径 | ✅ |
| 2.2.4 | 手机应用：直接打开主电脑，可关闭列表，显示连接方式 | ✅ |
| 2.2.5 | 新的 README：徽章、应用图标和图片 | ✅ |
| 2.2.6 | 手机应用：Ping 按钮显示到电脑往返的毫秒数，点按应用版本查看更新内容 | ✅ |
| 2.2.7 | 共享位置：离目标最远的游戏暂停，快完成的游戏在重启后不再等待 | ✅ |
| 2.2.8 | 电脑程序只保留一个窗口，即 Qt 窗口；经典窗口和电脑版 Flutter 程序各发布一个告别版本 | ✅ |
| 2.2.9 | 电脑上只有一个程序，第 1 部分：不再构建 Flutter 程序 | ✅ |
| 2.3.0 | 电脑上只有一个程序，第 2 部分：源代码已移除 | ✅ |
| 2.3.1 | 电脑上只有一个程序，第 3 部分：其余部分已移除 | ✅ |
| 2.3.2 | 电脑上只有一个程序：不再包含 Flutter 程序，手机应用保留 | ✅ |
| 2.3.3 | Ping 历史：每次测量都双向保存在电脑上，并显示在手机应用中 | ✅ |
| 2.3.4 | README 中的新图片：电脑上只有一个程序 | ✅ |
| 2.3.5 | 更新一目了然：标题栏按钮、带倒计时的 Windows 通知，以及窗口消失期间的卡片 | ✅ |
| 2.3.6 | 日常使用中发现的问题：被占用的文件、被 Steam 拒绝的游戏以及市场登录 | ✅ |
| 2.3.7 | 通知直接来自手机应用，无需 ntfy：Android 立即送达，iPhone 已准备好 | ✅ |
| 2.3.8 | 库存永久保存：内容、价格、价格走势，还可选择保存整个 Steam 市场 | ✅ |
| 2.3.9 | 打开更新日志时窗口不再卡住 | ✅ |
| 2.4.0 | 库存中每件物品的历史：有多少、值多少、什么时候 | ✅ |
| 2.4.1 | 只剩两个名称：桌面应用和手机应用 | ✅ |
| 2.4.2 | 加载库存时窗口不再卡住；Steam 市场会说明它在等什么 | ✅ |
| 2.4.3 | 整个应用的所有缓存设置现已整齐地集中在设置中的一处 | ✅ |
| 2.4.4 | 可选保存 Steam 市场上每件物品的价格历史，并为自己的物品和整个市场分别设置更新间隔 | ✅ |
| 2.4.5 | 缺少 DLC 的成就不再拖住运行，程序会显示其余成就在哪个 DLC 中以及价格 | ✅ |
| 2.4.6 | Free Packages 会查找每款游戏的免费 DLC，并紧接着添加 | ✅ |
| 2.4.7 | Free Packages 计数恢复正确：已在列表中的包不再显示为“尚未加载” | ✅ |
| 2.4.8 | 手机应用：日志变成迷你终端 | ✅ |
| 2.4.9 | 排行榜猎手：仅比较付费游戏，iPhone 上实时显示时长 | ✅ |
| 2.5.0 | Android 应用：以 Pixel 风格从零重做 | ✅ |
| 2.5.1 | 网络中断：游戏继续运行，恢复后应用与 Steam 核对，手机上的信息板显示结果 | ✅ |
| 2.5.2 | Android 应用可自行更新，就在更新日志旁边；iPhone 应用会提示新版本 | ✅ |
| 2.5.3 | 减少卡顿：Free Packages、库存和统计不再拖住窗口 | ✅ |
| 2.5.4 | 按真实个人资料的解锁节奏：多个个人资料、每个游戏的预览和专用个人资料、安静的夜晚 | ✅ |
| 2.5.5 | 非 Steam 游戏的存档，以及更安全的 Windows 注册表存档备份 | ✅ |
| 2.5.6 | 闪电启动：概览一准备好窗口就打开，其他页面在空闲时跟上 | ✅ |
| 2.5.7 | 管理手机：列出所有已配对的手机，每部单独设置权限（仅查看、控制、管理员），可单独注销 | ✅ |
| 2.5.8 | 电脑与手机之间的信使：单聊和群聊，端到端加密 | ✅ |
| 2.5.9 | 成就组带进度条和各自的目标；手动解锁会跳过无法达成的成就 | ✅ |
| 2.6.0 | 将消息发送到 Discord、Telegram、Home Assistant 或自己的地址，各自选择消息类型并带测试按钮 | ✅ |
| 2.6.1 | Steam 市场物品关注列表，电脑和手机均有价格提醒 | ✅ |
| 2.6.2 | 窗口打开或关闭时不再偶尔崩溃 | ✅ |
| 2.6.3 | iPhone 应用：演示中可以使用消息功能，钥匙串关闭时会提示 | ✅ |
| 2.6.4 | 显示并通知 Epic、GOG 和 Prime Gaming 的免费游戏，附结束日期和商店页面链接 | ✅ |
| 2.6.5 | 与好友一换一交换多余的集换式卡牌 | ✅ |
| 2.6.6 | 自毁模式：整个库同时运行 | ✅ |
| 2.6.7 | 修复: 设置中的标题错误 | ✅ |
| 2.6.8 | 年度回顾新增 Steam Replay 页面：Steam 自己的数字与本应用的数字并排显示 | ✅ |
| 2.6.9 | 修复: Mac 上的自毁模式 | ✅ |
| 2.7.0 | 修复: Windows 任务栏和开始菜单中只有一个条目 | ✅ |
| 2.7.1 | 修复: 安装程序不再因早已结束的程序而放弃 | ✅ |
| 2.7.2 | 从任何地方配对手机：使用移动数据、开着 VPN 也可以 | ✅ |
| 2.7.3 | iPhone 显示自己的名称，所选的小数位数处处生效 | ✅ |
| 2.7.4 | 手机上的日志实时更新，长度随你定 | ✅ |
| 2.7.5 | Android 应用：返回旧版本，以及新名称 | ✅ |
| 2.7.6 | 总游戏时间最多 20 位小数，可拆分到阿秒 | ✅ |
| 2.7.7 | 年度回顾现在也能在手机上看 | ✅ |
| 2.7.8 | 浏览器扩展：在 Steam 页面上显示游戏在这里的进度 | ✅ |
| 2.7.9 | 挂机时电脑保持唤醒，全部完成后可以进入睡眠 | ✅ |
| 2.8.0 | 骰子从您自己的游戏库里挑出今天玩什么 | ✅ |
| 2.8.1 | 发售日历显示愿望单里的游戏何时推出 | ✅ |
| 2.8.2 | 手机应用：Android 7.0 重新连上 GitHub | ✅ |
| 2.8.3 | 手机应用：日志加载时不再中断 | ✅ |
| 2.8.4 | 排行榜猎人：简洁的倒计时、第二个目标和以天计的总时间 | ✅ |
| 2.8.5 | 勾掉互联网中断、随时查看历史，并显示所有 IP 地址 | ✅ |
| 2.8.6 | 绊线：少了多少、为什么、怎么修复 | ✅ |
| 2.8.7 | 手机应用：Android 手机显示自己的型号 | ✅ |
| 2.8.8 | 手机可以配对另一部手机 | ✅ |
| 2.8.9 | 手机遥控：全部集中在一个清晰的页面，只有一个二维码 | ✅ |
| 2.9.0 | Android 应用：无需电脑的演示，已为 Google Play 准备就绪 | ✅ |
| 2.9.1 | 设置助手：一步一步完成最重要的设置 | ✅ |
| 2.9.2 | 排名猎手：每一个下一名次，远在前 100 名之外也能看到 | ✅ |
| 2.9.3 | 手机应用：较长的值不再挤压文字 | ✅ |
| 2.9.4 | 手机列表：Android 安全更新有多旧？ | ✅ |
| 2.9.5 | 消息：所有设备使用相同设置 | ✅ |
| 2.9.6 | 通知：一条代替 29 条，设置更清晰 | ✅ |
| 2.9.7 | 所有设备使用相同设置，不仅限于消息 | ✅ |
| 2.9.8 | 在手机上更改程序设置 | ✅ |
| 2.9.9 | 手机应用：演示不再与真实电脑混在一起 | ✅ |
| 3.0.0 | 一键重新查询 Steam Ladder,手机和电脑都可以 | ✅ |
| 3.0.1 | 排名猎人:名次和小时合并到一个列表,数字卡片移到最上方 | ✅ |
| 3.0.2 | 自毁模式:真正启动已安装的游戏,且任何手机都不能启动它 | ✅ |
| 3.0.3 | 免费和付费游戏依次挂机,首个列表由你选择 | ✅ |
| 3.0.4 | 一次收齐所有剩余的集换式卡牌，卡牌到手即通知 | ✅ |
| 3.0.5 | 每种模式的列表大小相同，并且只显示整行 | ✅ |
| 3.0.6 | 每次更改一个编号，以及帮助与联系页面 | ✅ |
| 3.0.7 | 总游戏时长达成目标时小小庆祝一下,电脑和手机都有 | ✅ |
| 3.0.8 | 单个游戏时长排行榜的追赶计算器 | ✅ |
| 3.0.9 | 挂机要花多少电费 | ✅ |
| 3.1.0 | Android：主屏幕小组件 | ✅ |
| 3.1.1 | 告诉电脑该做什么:手机应用中的语音命令 | ✅ |
| 3.1.2 | 把你的游戏时长与 Steam 好友比较 | ✅ |
| 3.1.3 | iPhone：小组件追上 Android | ✅ |
| 3.1.4 | Android 与 iPhone 应用看齐 | ✅ |
| 3.1.5 | 手机设置重新整理，从一开始就处处相同 | ✅ |
| 3.1.6 | 用“保存”按钮代替立即更改 | ✅ |
| 3.1.7 | 游戏时长在自己的页面上用区块搭建 | ✅ |
| 3.1.8 | 已检查安全警报并修复漏洞 | ✅ |
| 3.1.9 | 修复游戏时间计划和手机应用 | ✅ |
| 3.2.0 | 丢失的 100 %：已完成的游戏又新增了成就 | ✅ |
| 3.2.1 | 在手机上也能与好友比较游戏时长 | ✅ |
| 3.2.2 | 在所有列表中隐藏单个游戏 | ✅ |
| 3.2.3 | 浏览器扩展：商店页面显示价格和历史最低价 | ✅ |
| 3.2.4 | 你自己游戏的新闻和补丁说明 | ✅ |
| 3.2.5 | 按自己的速度出售整个库存 | ✅ |
| 3.2.6 | 与 Steam 好友比较成就 | ✅ |
| 3.2.7 | 将缺少的集换式卡牌打包购买 | ✅ |
| 3.2.8 | 修复出售、好友、新闻和隐藏游戏 | ✅ |
| 3.2.9 | 对好友隐身 | ✅ |
| 3.3.0 | 实付价格 | ✅ |
| 3.3.1 | 卡牌看守 | ✅ |
| 3.3.2 | 修复卡牌看守、停止和切换账号 | ✅ |
| 3.3.3 | 为愿望单设置心愿价格 | ✅ |
| 3.3.4 | 存档自动备份 | ✅ |
| 3.3.5 | 你的 Steam 等级，以及最便宜的升级办法 | ✅ |
| 3.3.6 | 更安全的存档备份，修复心愿价格和 Steam 等级 | ✅ |
| 3.3.7 | Steam 检查会发现 Steam 的改动 | ✅ |
| 3.3.8 | 截图会自动进入你自己的文件夹 | ✅ |
| 3.3.9 | 更安全的截图副本和更克制的 Steam 检查 | ✅ |
| 3.4.0 | 硬盘满了，哪些游戏可以删 | ✅ |
| 3.4.1 | 记录你真正玩过什么的日记 | ✅ |
| 3.4.2 | “腾出空间”和“游戏日记”说法一致，不经询问什么都不会删除 | ✅ |
| 3.4.3 | 收藏你最稀有成就的奖杯柜 | ✅ |
| 3.4.4 | 清理吃灰游戏堆 | ✅ |
| 3.4.5 | “奖杯柜”无需成就模式也会填满，“吃灰游戏堆”了解你的真实进度 | ✅ |
| 3.4.6 | Steam 的下载一目了然 | ✅ |
| 3.4.7 | 查看你有哪些游戏已经买不到了 | ✅ |
| 3.4.8 | 下载后挂机总会恢复，“全部停止”能停止向 Steam 的每一个查询 | ✅ |
| 3.4.9 | 查看你的游戏缺少哪些 DLC 以及价格 | ✅ |
| 3.5.0 | 查看、修改并找回所有游戏的启动选项 | ✅ |
| 3.5.1 | 启动选项保持完整，密码保持隐藏，DLC 一个不漏 | ✅ |
| 3.5.2 | 现在有多少人在玩你的游戏 | ✅ |
| 3.5.3 | 查看 Steam 云中的存档并复制到电脑 | ✅ |
| 3.5.4 | Steam 云真正得到复制，玩家人数知道什么是平常水平 | ✅ |
| 3.5.5 | 为每个游戏写下自己的笔记、评分和状态 | ✅ |
| 3.5.6 | 其他商店的游戏，与 Steam 对比 | ✅ |
| 3.5.7 | 笔记不再被覆盖，启动器也不会丢失游戏 | ✅ |
| 3.5.8 | 随游戏一起启动和结束的程序 | ✅ |
| 3.5.9 | 关注并保存你的创意工坊模组 | ✅ |
| 3.6.0 | 每种语言都是单独的文件 | ✅ |
| 3.6.1 | 字体随你选：自带 60 款，另有 1,800 多款点一下即可获取 | ✅ |
| 3.6.2 | 语言不再丢失，拔掉硬盘的模组不算消失，程序可靠启动 | ✅ |
| 3.6.3 | 五种新语言：印尼语、越南语、泰语、孟加拉语和乌尔都语 | ✅ |
| 3.6.4 | 浏览器扩展：在 Steam 页面上显示市场价值 | ✅ |
| 3.6.5 | 语言和字体只由各自的文件夹决定 | ✅ |
| 3.6.6 | 字体骰子：每隔几分钟、几小时、几天、几周或几个月换一个字体 | ✅ |
| 3.6.7 | 和 Steam 好友的游戏之夜 | ✅ |
| 3.6.8 | 静默更新保留桌面快捷方式，安装失败会如实报告 | ✅ |
| 3.6.9 | 三种方言：巴伐利亚语、低地德语和瑞士德语 | ✅ |
| 3.7.0 | 游戏之夜认得新好友，浏览器从容询问，方言系统改用德语 | ✅ |
| 3.7.1 | 整个手机应用实时更新 | ✅ |
| 3.7.2 | 手机上同时显示两个时间：现有游戏，以及包含所有免费游戏包 | ✅ |
| 3.7.3 | 手机登录 Steam 恢复正常，并在到期前提醒 | ✅ |

## 社区

[行为准则](CODE_OF_CONDUCT.md) · [贡献指南](CONTRIBUTING.md) · [安全策略](SECURITY.md) · [代码签名](CODE_SIGNING.md) · [无障碍](ACCESSIBILITY.md) · [支持](SUPPORT.md) · [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/zh-CN-Home)

## 免责声明

本项目仅供在**你自己的** Steam 账户上使用。挂机累计游戏时长和解锁成就可能违背 Steam 订户协议的精神以及部分游戏的规则。切勿在带有反作弊保护的游戏中使用。使用风险自负。本项目与 Valve Corporation 无关。Steam 及 Steam 标志是 Valve Corporation 的商标。

## 许可证

[MIT](../../../LICENSE)——仅英文许可证文本具有法律效力。

打包好的 Python 程序还包含 PySide6 (LGPLv3) 和 PySide6-Fluent-Widgets (GPLv3)，因此按 GPLv3 条款分发。本仓库中的源代码仍为 MIT。 QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
