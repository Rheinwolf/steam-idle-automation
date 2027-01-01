# 常见问题与故障排除

## 问题

**我会被封号吗？**
对 Steam 来说，挂机本身就和游戏在后台运行一样。Valve 的 VAC 针对的是多人游戏中的作弊——所以反作弊游戏默认被排除。解锁成就可能违反个别游戏的规则。只用于你自己的账户，风险自负。

**游戏必须安装吗？**
不必。只有*一款*已安装的游戏有用，因为要借用它的 `steam_api64.dll`——而自 0.7.3 起连这也不需要了（Steam 自己的 `steamclient64.dll`）。

**期间我能正常玩游戏吗？**
能。自 0.7.2 起，你自己玩的时候挂机会暂停。好友可能会看到挂机的游戏显示为“正在玩”。自 1.5.2 起，你在其他设备（例如 Steam Deck）上玩时也会暂停。

**可以使用多个 Steam 账户吗？**
可以，从 1.5.9 起：*设置 → Steam 账户* 可以在 Steam 已经记住的账户之间无需密码切换。同一时间只能登录一个账户，所以也只有一个账户在挂机。

**为什么是 30 款而不是更多？**
Steam 每个账户最多同时 32 款。30 款给你留出余地。

**电脑必须一直开着吗？**
是的，只有程序运行时才计算游戏时间。随时停止、随时继续——进度会保存。

**电脑版 Flutter 程序已停止**
它的最后版本是 v2.2.8，仍可在[单独的页面](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8)获取。已安装的副本可以继续使用，但不再收到更新。设置和进度是共用的：安装此版本中的程序即可继续。手机应用会保留，并随每个版本提供。

**我关闭后程序去哪了？**
选择 *窗口 X 按钮：在时钟旁继续运行* 时，它会继续挂机，并以小图标留在任务栏右下角的通知区域（可能在 ^ 箭头里）。点击查看概览；通过菜单重新打开窗口或 *退出*。在 *设置 → 附加* 中更改。

**我发现了一个错误 / 安全问题。**
错误：请写信告诉我们，见[帮助与联系](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/zh-CN/SUPPORT.md)。安全问题请私下报告，见[安全策略](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/zh-CN/SECURITY.md)。

**可以问 Claude、ChatGPT 或其他 AI 当前进度吗？**
可以：*设置 → AI 助手（MCP）*，见 [AI 助手](zh-CN-AI-Assistants)。

**程序支持哪些语言？**
Python 程序支持 17 种：英语、德语、法语、西班牙语、意大利语、葡萄牙语（巴西）、荷兰语、波兰语、俄语、乌克兰语、土耳其语、日语、中文（简体和繁体）、韩语、阿拉伯语和印地语 (1.4.0)。选择 *设置 → 语言：Auto / System* 时跟随 Windows 显示语言，若没有该语言则使用英语。更改在重新启动后生效。 **随时可以改主意：** 在“设置 → 语言 → 管理语言”中一键获取更多语言，或删除不需要的语言，无需重新安装，也无需管理员。已选择但缺少的语言会自动获取，此功能可以关闭。 (3.6.0) **从 17 种语言到 31 种：** 程序现在也支持 Bahasa Indonesia、Tiếng Việt、ไทย、বাংলা、اردو。Android 和 iPhone 应用以及浏览器扩展同样支持，每种语言还有自己的 README。 (3.6.3)**放进去就有：** 把语言文件放进 `languages`，或把字体放进 `fonts`，下次启动后就能选用。删掉就没了。其他什么都不用改。 (3.6.5)

## 问题排查

| 问题 | 解决办法 |
|---|---|
| 打开显示器后无法移动窗口 | 约三秒后它会自动回来。如果没有：先按 Esc，再按 Windows + 左箭头。 (3.9.4) |
| 窗口盖住了整个屏幕 | **退出全屏** – 返回窗口：点此按钮、按 F11 或 Esc、双击标题栏，或拖动标题栏。 (3.7.7) |
| 测试时 Steam 里什么都没显示 | Steam 在运行并已登录吗？是同一个 Windows 用户吗？查看 📜 日志 选项卡。 |
| “Steam init failed”（退出代码 3） | Steam 没运行，或这款游戏拒绝（部分游戏）。会被跳过。 |
| “DLL 问题”（退出代码 2） | 找不到 Steam 的 `steamclient64.dll` → 在设置中检查 Steam 文件夹，或把 `steam_library` 设为 `game` 并随便安装一款小型 Steam 游戏。 |
| 只有约 600 款而不是全部 | 更新到 0.5.4+（Steam 新的 appinfo 分片）。添加 API 密钥以获得完全准确的结果。 |
| 游戏时间看起来太高 | 只是显示问题——已在 0.7.9 修复。Steam 自己的数字是对的。 |
| Free Packages：“rate limited” | Steam 的限制（约 90 分钟 30 次）。程序会自动等待。 |
| Free Packages：HTTP 403 | 该包对你的账户/地区被封锁；会被跳过。如果*全部*失败：重新登录。 |
| 登录窗口立刻关闭 | Edge/Chrome 更新；再试一次，或换个浏览器。 |
| 点击 *检查更新* 时窗口卡死（Python，1.2.5–1.4.3） | 已在 1.4.4 修复。请用发布页面上的 Windows Setup 安装一次 1.4.4（不要通过更新窗口）。 |
| Steam 个人资料检查一次又一次从我的库重新开始 | 已在 1.4.6 修复: 答案至少 7 天内保持新鲜。*主题与设置 → 缓存和 Steam 目录* ③ 显示两个阶段。 |
| 运行期间成就数量过高（Python，2.1.7 及更早） | 已在 2.1.8 修复。只是显示的数字有误，没有多解锁任何成就。 |
| 「应用详情」缓存只有几十个条目 | 正常: 它只在领取免费包时按需填充，针对 Steam 目录无法回答的应用。 |
| 手机连不上 | 同一 Wi-Fi？防火墙已允许？遥控已开启？地址正确（不是 127.0.0.1）？在外面：*外出时：经由 Cloudflare（无需 VPN）* / Tailscale。 |
| 浏览器警告证书 | 正常（自签名证书）。继续一次即可。 |
| Defender / SmartScreen / 杀毒软件报警（“Trojan”“Wacatac”） | 误报：程序没有代码签名，并用 PyInstaller 打包。只从官方 Releases 页面下载，并核对页面上显示的 SHA-256。然后在 Windows 安全中心点 *允许*，并在 [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) 报告（*Incorrectly detected*）。 |
| macOS：“应用已损坏” | `xattr -cr /Applications/SteamIdleAutomation.app` |

## 日志

📜 日志 选项卡 → *打开日志文件*。把级别设为 *全部*（`debug_log_level: all`）即可看到每一步。机密信息会自动隐藏，所以你可以附上日志片段，见[帮助与联系](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/zh-CN/SUPPORT.md)。
