# コマンドラインとサーバーモード ⌨️

テキストコマンドで開始・停止・確認ができ、自宅サーバーなどではウィンドウなしで動かすこともできます。その環境で Steam が起動し、ログインしている必要があります。使えるのはこのコンピューターのあなたのユーザーアカウントだけです。

ウィンドウを車のダッシュボードと考えてください。コマンドラインはリモコンキー、サーバーモードはダッシュボードのない同じエンジンです。

> Python版のみ（1.5.5以降）、Windows・macOS・Linux。設定と進行状況はウィンドウと共通です。

## コマンドはどこ？

*設定 → コマンドラインとサーバーモード* に、お使いのコンピューター用の正確な行が表示されます。一般的には：

| | コマンド |
|---|---|
| Windows (プログラムフォルダー内) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (ソースコードから) | `python -m steam_idle.cli status` |

## コマンド

| コマンド | 動作 |
|---|---|
| `steam-idle status` | 動いているもの、進み具合、終了予定を表示 |
| `steam-idle start playtime` | プレイ時間を開始 |
| `steam-idle start achievements --yes` | 実績の解除を開始（`--yes` が必要） |
| `steam-idle stop` | 1つの機能またはすべてを停止 |
| `steam-idle game 220` | 1つのゲームを開始、動作中なら停止 |
| `steam-idle slots 10` | 10本のゲームを同時に実行 |
| `steam-idle list` | ゲームの一覧。`running`、`open`、`done`、`checked` も可 |
| `steam-idle log` | 最新のログを表示 |
| `steam-idle remote on` | スマホリモコンをオンにし、アドレス・コード・QRコードを表示 |
| `steam-idle relay show` | 外出先のスマホリモコン。`setup`、`test`、`on`、`off`、`remove` も使えます |
| `steam-idle relay pair` (2.7.2) | どこからでもスマホをペアリングする QR コード（`--no-qr`：リンクのみ） |
| `steam-idle notify-test` | Discord、Telegram、Home Assistant、自分のアドレスへのテストメッセージ（`discord`、`telegram`、`home`、`web`） |
| `steam-idle phones` | ペアリング済みのスマホを一覧表示。1台には `role`、`rename`、`remove` も使えます |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | 設定を一覧表示、または1つ変更 |
| `steam-idle check` | Steam、ログイン、データフォルダーを確認 |
| `steam-idle quit` | サーバーモードを終了し、ゲームをきれいに閉じる |

`--json` はスクリプト用の回答を出力し、`--help` は各コマンドを説明します。

## スクリプト用の終了コード

| コード | 意味 |
|---|---|
| 0 | 完了 |
| 1 | 拒否された、またはエラーが発生 |
| 2 | コマンドの誤り |
| 3 | ウィンドウもサーバーモードも動いていない |
| 4 | Steamがない、または誰もログインしていない |
| 5 | プログラムはすでに動いている |

## サーバーモード：ウィンドウなし

このコンピューターでSteamが開いていて、ログイン済みである必要があります。その後：

```bash
steam-idle serve playtime
```

その他はすべて設定から読み込まれます。1回だけのオプションは `steam-idle serve --help` で確認できます。Steamが閉じたりログアウトしたりすると、サーバーは一時停止し、その後自動で再開します。*Ctrl+C* または `steam-idle quit` できれいに終了します。

`steam-idle serve playtime --playlist "Name"` 名前を指定してプレイリストを開始します。`paid` は有料ゲームのみ、`library` はライブラリ全体です。 (2.0.8) `free` は無料ゲームのみ、`free-first` と `paid-first` は片方ずつ順番に動かします。 `touch` はすべてのゲームを数分ずつ動かします。 (3.0.3)

Linuxで自動起動するには、これを `~/.config/systemd/user/steam-idle.service` として保存し、`systemctl --user enable --now steam-idle` を実行します。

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

1. [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) をダウンロードし、`docker compose up -d` で起動します。
2. `docker compose logs` でブラウザーウィンドウのパスワードが表示されます。
3. `http://localhost:6080/vnc.html` を開き、Steamのインストールに同意し、「ログイン情報を記憶」を付けて自分でログインします。プログラムがこの手順を代行することはなく、パスワードを見ることもありません。
4. あとは自動で動きます。確認は `docker compose exec steam-idle steam-idle status`。
5. 更新：`docker compose pull && docker compose up -d`。Steam、ログイン、進行状況はボリュームに残ります。

## できないこと

- **実際のアカウントでは未検証：** 起動、Steamウィンドウ、ログインページ、正常終了はコンテナーで検証済みです。コンテナー内でのログインと放置は、開発側のテスト機にSteamアカウントがないため未検証です。
- Steamなしでは何も動きません。サーバーでもSteamが動作し、ログイン済みである必要があります。Steamが再ログインを求めることがあり、その場合は手順3をもう一度行います。
- Free Packagesとトレーディングカードは、ブラウザーでのログインを使うためウィンドウが必要です。
- イメージにはx86-64プロセッサーが必要です。Raspberry Piでは動きません。
- Steamは独自のサンドボックスを作るため、コンテナーに `seccomp=unconfined` が必要です（Ubuntu 24.04では `apparmor=unconfined` も）。その分、コンテナーの壁は少し薄くなります。

## 安全性

- コマンドラインを使えるのは、このコンピューターとあなたのユーザーアカウントだけです。
- 実績の解除には毎回 `--yes` が必要で、設定で完全に禁止することもできます。
- ポート6080は絶対にインターネットに公開しないでください。入った人はあなたのSteamアカウントの前に座ることになります。別のコンピューターからは `ssh -L 6080:localhost:6080 user@server` を使います。
- キーとパスワードは決して表示されません。`steam-idle config set KEY --stdin` で入力すれば、コマンド履歴にも残りません。
