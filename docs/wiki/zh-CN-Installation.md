# 安装

## 1. 选择正确的文件

打开 [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases)，下载适合你系统的文件（`X.Y.Z` 为版本号）：

| 系统 | 文件 | 说明 |
|---|---|---|
| Windows – 两个程序 | `SteamIdleAutomation-vX.Y.Z-Windows-Setup.exe` | 适用于两个程序和两种架构 (x64/ARM64) 的一个动画安装程序，勾选你想要的 |
| Linux – 两个程序 | `…-Linux-Setup.run` | 两个程序共用一个安装程序：`sh <文件>`，选择 Python、Flutter 或两者；显示全新安装或更新；带动画，自动选择 x86_64 或 ARM64 |
| macOS – 两个程序 | `…-macOS-Setup.dmg` | 两个应用放在一个磁盘映像中：把需要的拖到*应用程序* |
| Windows – Flutter | `…-Flutter-Dart-Setup.exe` / `…-Flutter-Dart-Portable.exe` | 安装程序 / 单文件，免安装 |
| Windows – Python | `…-Python-Tkinter-Setup.exe` / `…-Python-Tkinter-Portable.exe` | 安装程序 / 单文件，免安装 |
| Windows ARM64（如 Snapdragon） | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` | 窗口为原生 ARM64；Steam 部分在 Windows 的 x64 仿真中运行 |
| macOS（Apple Silicon） | `…-Python-Tkinter-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` | 拖到*应用程序* / 解压后启动 |
| Linux x86_64 / Steam Deck | `…-linux-amd64.deb`、`…-linux-x86_64.tar.gz`、`…-linux-x86_64-Portable.AppImage` | 软件包 / 带 `install.sh` 的压缩包 / 单文件 |
| Linux arm64 | 同上，带 `arm64` | |
| Android | `…-Android.apk` | 手机应用，见[手机遥控](zh-CN-Phone-Remote) |
| iPhone | `…-iOS-unsigned.ipa` | 用 Sideloadly 安装 |
| 源代码 | `steam-idle-automation-….zip` | 用 `start.bat` / `./start.sh` 启动 |

**Setup 还是 Portable？** Setup = 像普通程序一样安装，带开始菜单项和卸载程序。Portable = 一个可以放在任何地方（包括 U 盘）的文件；删掉就没了。

## 2. 安装

- **Windows 安装程序：** 双击，确认 Windows 的提问（UAC），一直点击 *下一步* 直到 *完成*。以后运行更新的安装程序会直接更新程序：跳过许可和文件夹页面，只显示 *保留桌面快捷方式*（如果快捷方式现在在桌面上则已勾选——取消勾选即删除）。如果程序正在运行，安装程序会先询问并将其关闭（先温和，6 秒后强制）。
- **Windows 安装程序（动画）：** `…-Windows-Setup.exe` 为每个程序显示是全新安装还是更新，先关闭正在运行的程序，并在复制时实时显示文件列表。如果动画无法启动（或使用 `/VERYSILENT`），则运行经典向导。表中的所有其他文件——单独安装程序、便携版、macOS、Linux——都在发布页面的 `…-All-Files.zip` 中。
- **更整洁的发布页面 (3.9.4)：** 每个平台一行，分别有 Setup 和 Portable 两个框。新增：每个平台一个包含两个程序的 `…-Portable.zip`。Mac 和 iPhone 文件会在发布后补上。
- **Linux 安装程序（.run）：** `sh SteamIdleAutomation-vX.Y.Z-Linux-Setup.run`。从 4.0.3 起，x86_64 和 ARM64 共用一个文件，并使用与 Windows 相同的动画窗口。没有桌面或窗口无法打开时，会由简单菜单询问（`--classic` 始终使用该菜单）。为每个程序显示全新安装或更新，询问要安装哪个（窗口或文本菜单），先关闭正在运行的程序，并安装到你的主目录（无需 `sudo`）。不提问：`--yes --all`（或 `--python` / `--flutter`）。
- **Windows Portable：** 双击 `.exe`。SmartScreen 可能会警告（“未知发布者”）——*更多信息 → 仍要运行*。
- **macOS：** 打开 `.dmg`，把应用拖进*应用程序*。首次启动：右键 → **打开**（应用未经 Apple 签名）。或在终端中：`xattr -cr /Applications/SteamIdleAutomation.app`。
- **Linux .deb：** `sudo apt install ./SteamIdleAutomation-….deb`
- **Linux .tar.gz：** 解压后运行 `./install.sh`（无需 `sudo`）。
- **Linux AppImage：** 对文件执行 `chmod +x`（或*属性 → 允许执行*），然后双击。

## 3. 其他需要的东西

- **Steam 客户端**，已运行并登录（用于挂机和成就）。
- 可选：用于精确云端游戏时间的 **Steam Web API 密钥**——见[入门](zh-CN-Getting-Started)。
- 程序会**自动**使用 Steam 自己的 `steamclient64.dll`（`steamclient.so` / `steamclient.dylib`），无需安装任何游戏。某款游戏的 `steam_api64.dll` 只是设置中的调试选项。

## 更新

每个程序启动时都会检查新版本（可关闭：`check_updates`）。它先显示两个程序的共同更改，再显示自己的更改，并且只下载自己的文件。

**自 3.6.8 起 – 无需安装程序，几秒内更新：** 找到的更新会在后台下载（`…-Update.zip`，设置 `update_mode`）。随后出现 **⟳ Update now**；点击一次即可替换程序文件，并在几秒内重启应用。正在运行的游戏时长和成就游戏不会中断，由新版本接管。便携版会在第一次更新时移入旁边的 `Steam Idle Automation (Python)` / `(Flutter)` 文件夹。

**自 3.9.3 起——为所有用户安装（Program Files）时也可以：** Windows 会询问一次是否允许程序进行更改；选择*是*后更新方式相同，无需 Setup，游戏继续运行。数据就放在程序旁边的副本以及从源代码运行的副本仍使用 Setup 或下载页面。

**4.2.0 – 像手机一样的自动更新:** **三个级别：** 关闭、仅下载并通知（与以前相同），或自动安装。正在运行的游戏继续运行；窗口消失几秒后回到原来的位置，如果原本是隐藏的则保持隐藏。 **合适的时机：** 自动安装会等到你有一段时间没有使用程序。也可以选择：电脑前没有人、没有游戏在运行、仅在启动后不久，或立即安装，还可以限定时段。安装前会先出现带有“*稍后*”的提示，失败过的版本绝不会自动重试。 **何时以及多久检查一次：** 从每分钟到每隔几个月，或在固定的日期和时间。间隔较短时只读取最新版本的编号，因此不会达到 GitHub 的限制。 **不再有 Windows 询问：** 如果程序是为所有用户安装的，可以在设置中一次性允许更新。之后 Windows 任务计划程序中的一个任务只做一件事：从 GitHub 下载本程序最新的完成版本，校验并替换。你可以随时收回许可，程序本身仍然不使用管理员权限运行。 **最后一次点击：** 升级到 4.2.0 这一步仍需要你操作。所有选项都在 `config.json` 中（`update_mode`、`update_check_*`、`update_install_when` 等）。

**4.2.3 – 自动更新与 Free Packages:** **Free Packages 不再阻碍更新：** 运行中的 Free Packages 即使只是在等待 Steam 的暂停结束，也被视为忙碌，而这往往要几个小时，所以自动更新一直轮不到。现在更新会在这段暂停期间安装；如果正在领取礼包，最多等待十分钟。 **从原处继续：** 更新后，Free Packages 会带着剩余的暂停时间和已领取的礼包数量自动继续。

**4.2.4 – 更新后的 Free Packages:** **未保存登录也会继续：** 如果没有开启记住 Steam 登录，更新后 Free Packages 可能一直处于关闭状态，因为程序的两个部分会同时从迷你浏览器读取登录信息并互相干扰。现在一个会等待另一个。 **启动慢也没关系：** Flutter 应用会等到游戏库和登录都就绪，而不是悄悄跳过 Free Packages。

**4.2.5 – 游戏时间只计算一次:** **更新之后：** 更新期间继续运行的游戏重新显示正确的小时数。以前，已经玩过的时间可能被计算两次，实际只有 22 小时的游戏会显示 29.5 小时。游戏始终在正确的时间结束，只是显示有误。在 Flutter 应用中，只有从 0 小时开始的游戏受影响。 **停止或暂停之后：** 运行时间不再叠加到 Steam 已经更新的小时数上。以前，这类游戏会被当作已完成，在下次启动时被跳过，直到重新启动程序。

**4.3.7 – 应用监视自己的游戏时间:** **自动发现：** 应用每 10 分钟向 Steam 查询其记录的时长。如果游戏在运行却两小时没有增加时间、个别游戏没有计时，或与 Steam 相差超过 3 小时，就会提醒你。消息会出现在日志、电脑和手机上，恢复后也会通知。 **几乎没有误报：** Steam 经常延迟更新。因此只计算真正的运行时间，需要连续多次检查异常才会提醒；暂停、电脑睡眠或 Steam 没有响应后会重新开始等待，应用还会学习 Steam 平时的延迟。 **由你决定：** 所有限制都在设置的“绊线”中。如果愿意，应用可以把没有计时的游戏重启一次。需要 Steam Web API 密钥；从家庭借来的游戏无法检查。

**4.1.6 – 安装程序可在游戏运行时更新:** **游戏继续运行：** 游戏运行时也可以启动新的 Windows 或 Linux 安装程序。程序交出正在运行的游戏，只关闭自己的窗口；安装程序替换文件后，程序会自动以新版本回来并重新接管游戏。 **安全的退路：** 如果程序没有回应或打开了两个窗口，安装程序会像以前一样先询问并关闭程序。即使安装被取消或崩溃，程序也会回来。 **从下一次更新开始：** 正在运行的程序必须是 4.1.6 或更新版本。用安装程序升级到 4.1.6 时，程序会最后一次被关闭。

**4.1.4 – 可查看完整更新日志的更新窗口:** 不再有空的更新： 新版本出现在 GitHub 上的时间比其 Windows 文件早 10 到 30 分钟。在这段时间里，程序只能提供下载页面。现在它会选择最新的已完成版本，说明还有更新的版本正在构建，并自动再次检查。 显示所有版本的大窗口： 先列出你的版本之后的所有版本，下面是更早的版本，并可搜索。没有更新时也能打开（设置中的“更新日志”）。 使用你的语言： 文本来自 GitHub 上已翻译的更新日志，缺少翻译的部分显示英文。内容保存在缓存文件夹中，离线也能阅读。

## 卸载

Windows：*设置 → 应用 → Steam Idle Automation (…) → 卸载*。`文档/Steam Idle Automation` 中的设置和进度会保留；想全部删除就手动删掉该文件夹。
