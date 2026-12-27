# 命令行与服务器模式 ⌨️

可以用文字命令启动、停止和查看一切，也可以让程序不开窗口运行，例如在家用服务器上。那里的 Steam 必须正在运行并已登录。只有这台电脑上你的用户账户可以使用。

把窗口想象成汽车的仪表盘。命令行是遥控钥匙，服务器模式则是没有仪表盘的同一台发动机。

> 仅 Python 程序（自 1.5.5 起），支持 Windows、macOS 和 Linux。设置和进度与窗口相同。

## 命令在哪里？

*设置 → 命令行与服务器模式* 会显示适合你电脑的完整命令。一般来说：

| | 命令 |
|---|---|
| Windows (在程序文件夹中) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (从源代码运行) | `python -m steam_idle.cli status` |

## 命令

| 命令 | 作用 |
|---|---|
| `steam-idle status` | 显示正在运行的内容、进度和预计完成时间 |
| `steam-idle start playtime` | 开始挂游戏时长 |
| `steam-idle start achievements --yes` | 开始解锁成就，必须加 `--yes` |
| `steam-idle stop` | 停止某个功能或全部 |
| `steam-idle game 220` | 启动单个游戏，若正在运行则停止 |
| `steam-idle slots 10` | 同时挂 10 个游戏 |
| `steam-idle list` | 列出游戏；也可用 `running`、`open`、`done`、`checked` |
| `steam-idle log` | 显示最新的日志 |
| `steam-idle remote on` | 开启手机遥控，显示地址、代码和二维码 |
| `steam-idle relay show` | 外出时的手机遥控：还有 `setup`、`test`、`on`、`off`、`remove` |
| `steam-idle relay pair` (2.7.2) | 可从任何地方配对手机的二维码（`--no-qr`：仅链接） |
| `steam-idle notify-test` | 向 Discord、Telegram、Home Assistant 或自己的地址发送测试消息（`discord`、`telegram`、`home`、`web`） |
| `steam-idle phones` | 列出已配对的手机；对单部手机还可用 `role`、`rename` 和 `remove` |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | 列出设置或修改一项 |
| `steam-idle check` | 检查 Steam、登录和数据文件夹 |
| `steam-idle quit` | 结束服务器模式并干净地关闭其游戏 |

`--json` 输出供脚本使用的结果，`--help` 解释每个命令。

## 供脚本使用的退出代码

| 代码 | 含义 |
|---|---|
| 0 | 完成 |
| 1 | 被拒绝或发生错误 |
| 2 | 命令有误 |
| 3 | 窗口和服务器模式都没有运行 |
| 4 | Steam 未运行或无人登录 |
| 5 | 程序已在运行 |

## 服务器模式：完全没有窗口

这台电脑上的 Steam 必须已打开并登录。然后：

```bash
steam-idle serve playtime
```

其余内容都来自设置；`steam-idle serve --help` 列出仅对单次运行有效的选项。如果 Steam 关闭或退出登录，服务器会暂停，之后自动继续。*Ctrl+C* 或 `steam-idle quit` 可干净地结束。

`steam-idle serve playtime --playlist "Name"` 按名称启动播放列表。`paid` 只使用付费游戏，`library` 使用整个库。 (2.0.8) `free` 只运行免费游戏,`free-first` 和 `paid-first` 依次运行两类。 `touch` 让每款游戏运行几分钟。 (3.0.3)

在 Linux 上自动启动：将以下内容保存为 `~/.config/systemd/user/steam-idle.service`，然后运行 `systemctl --user enable --now steam-idle`。

```ini
[Unit]
Description=Steam Idle Automation

[Service]
ExecStart=%h/.local/bin/steam-idle serve playtime
Restart=on-failure
TimeoutStopSec=60

[Install]
WantedBy=default.target
```

## Docker 🐳

1. 下载 [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml)，用 `docker compose up -d` 启动。
2. `docker compose logs` 会显示浏览器窗口的密码。
3. 打开 `http://localhost:6080/vnc.html`，同意安装 Steam，并勾选“记住我”自行登录。程序绝不会替你完成这些步骤，也绝不会看到你的密码。
4. 之后它会自动运行。用 `docker compose exec steam-idle steam-idle status` 查看。
5. 更新：`docker compose pull && docker compose up -d`。Steam、登录和进度都保留在卷中。

## 哪些做不到

- **未用真实账户测试：** 启动、Steam 窗口、登录页面和正常停止已在容器中测试。容器内的登录和挂机没有测试，因为开发者的测试机没有 Steam 账户。
- 没有 Steam 就什么都做不了：在服务器上 Steam 也必须运行并登录。Steam 有时会要求重新登录，这时请再做一次第 3 步。
- Free Packages 和集换式卡牌需要窗口，因为它们使用浏览器中的登录。
- 镜像需要 x86-64 处理器，无法在树莓派上运行。
- Steam 会建立自己的沙盒，因此容器需要 `seccomp=unconfined`（在 Ubuntu 24.04 上还需要 `apparmor=unconfined`）。这会让容器的墙壁薄一点。

## 安全

- 只有这台电脑和你的用户账户可以使用命令行。
- 解锁成就每次都需要 `--yes`，也可以在设置中完全禁止。
- 绝不要把 6080 端口开放到互联网：进来的人就等于坐在你的 Steam 账户前。从其他电脑请使用 `ssh -L 6080:localhost:6080 user@server`。
- 密钥和密码永远不会显示。用 `steam-idle config set KEY --stdin` 输入，就不会留在命令历史中。
