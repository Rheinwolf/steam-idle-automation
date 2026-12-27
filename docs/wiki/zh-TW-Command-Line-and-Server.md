# 命令列與伺服器模式 ⌨️

可以用文字命令啟動、停止和查看一切，也可以讓程式不開視窗執行，例如在家用伺服器上。那裡的 Steam 必須正在執行並已登入。只有這台電腦上你的使用者帳戶可以使用。

把視窗想像成汽車的儀表板。命令列是遙控鑰匙，伺服器模式則是沒有儀表板的同一具引擎。

> 僅 Python 程式（自 1.5.5 起），支援 Windows、macOS 和 Linux。設定和進度與視窗相同。

## 命令在哪裡？

*設定 → 命令列與伺服器模式* 會顯示適合你電腦的完整命令。一般來說：

| | 命令 |
|---|---|
| Windows (在程式資料夾中) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (從原始碼執行) | `python -m steam_idle.cli status` |

## 命令

| 命令 | 作用 |
|---|---|
| `steam-idle status` | 顯示正在執行的內容、進度和預計完成時間 |
| `steam-idle start playtime` | 開始掛遊戲時數 |
| `steam-idle start achievements --yes` | 開始解鎖成就，必須加 `--yes` |
| `steam-idle stop` | 停止某個功能或全部 |
| `steam-idle game 220` | 啟動單一遊戲，若正在執行則停止 |
| `steam-idle slots 10` | 同時掛 10 個遊戲 |
| `steam-idle list` | 列出遊戲；也可用 `running`、`open`、`done`、`checked` |
| `steam-idle log` | 顯示最新的記錄 |
| `steam-idle remote on` | 開啟手機遙控，顯示位址、代碼和 QR Code |
| `steam-idle relay show` | 外出時的手機遙控：還有 `setup`、`test`、`on`、`off`、`remove` |
| `steam-idle relay pair` (2.7.2) | 可從任何地方配對手機的 QR 碼（`--no-qr`：僅連結） |
| `steam-idle notify-test` | 向 Discord、Telegram、Home Assistant 或自己的位址傳送測試訊息（`discord`、`telegram`、`home`、`web`） |
| `steam-idle phones` | 列出已配對的手機；對單支手機還可用 `role`、`rename` 和 `remove` |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | 列出設定或變更一項 |
| `steam-idle check` | 檢查 Steam、登入和資料資料夾 |
| `steam-idle quit` | 結束伺服器模式並乾淨地關閉其遊戲 |

`--json` 輸出供指令碼使用的結果，`--help` 說明每個命令。

## 供指令碼使用的結束代碼

| 代碼 | 含義 |
|---|---|
| 0 | 完成 |
| 1 | 被拒絕或發生錯誤 |
| 2 | 命令有誤 |
| 3 | 視窗和伺服器模式都沒有執行 |
| 4 | Steam 未執行或無人登入 |
| 5 | 程式已在執行 |

## 伺服器模式：完全沒有視窗

這台電腦上的 Steam 必須已開啟並登入。然後：

```bash
steam-idle serve playtime
```

其餘內容都來自設定；`steam-idle serve --help` 列出僅對單次執行有效的選項。如果 Steam 關閉或登出，伺服器會暫停，之後自動繼續。*Ctrl+C* 或 `steam-idle quit` 可乾淨地結束。

`steam-idle serve playtime --playlist "Name"` 依名稱啟動播放清單。`paid` 只使用付費遊戲，`library` 使用整個收藏庫。 (2.0.8) `free` 只執行免費遊戲,`free-first` 和 `paid-first` 依序執行兩類。 `touch` 讓每款遊戲執行幾分鐘。 (3.0.3)

在 Linux 上自動啟動：將以下內容儲存為 `~/.config/systemd/user/steam-idle.service`，然後執行 `systemctl --user enable --now steam-idle`。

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

1. 下載 [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml)，用 `docker compose up -d` 啟動。
2. `docker compose logs` 會顯示瀏覽器視窗的密碼。
3. 開啟 `http://localhost:6080/vnc.html`，同意安裝 Steam，並勾選「記住我」自行登入。程式絕不會替你完成這些步驟，也絕不會看到你的密碼。
4. 之後它會自動執行。用 `docker compose exec steam-idle steam-idle status` 查看。
5. 更新：`docker compose pull && docker compose up -d`。Steam、登入和進度都保留在磁碟區中。

## 哪些做不到

- **未用真實帳戶測試：** 啟動、Steam 視窗、登入頁面和正常停止已在容器中測試。容器內的登入和掛機沒有測試，因為開發者的測試機沒有 Steam 帳戶。
- 沒有 Steam 就什麼都做不了：在伺服器上 Steam 也必須執行並登入。Steam 有時會要求重新登入，這時請再做一次第 3 步。
- Free Packages 和交換卡片需要視窗，因為它們使用瀏覽器中的登入。
- 映像檔需要 x86-64 處理器，無法在樹莓派上執行。
- Steam 會建立自己的沙箱，因此容器需要 `seccomp=unconfined`（在 Ubuntu 24.04 上還需要 `apparmor=unconfined`）。這會讓容器的牆壁薄一點。

## 安全

- 只有這台電腦和你的使用者帳戶可以使用命令列。
- 解鎖成就每次都需要 `--yes`，也可以在設定中完全禁止。
- 絕不要把 6080 連接埠開放到網際網路：進來的人就等於坐在你的 Steam 帳戶前。從其他電腦請使用 `ssh -L 6080:localhost:6080 user@server`。
- 金鑰和密碼永遠不會顯示。用 `steam-idle config set KEY --stdin` 輸入，就不會留在命令歷史中。
