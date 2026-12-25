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

> 🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · **日本語** · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md)

> ℹ️ これは翻訳です。英語版が正式なものとなります。

**ご自身の** Steam ライブラリのための、GUI 付きオールインワン・ツールボックスです。プレイ時間を積み上げ、実績を好みのペースで解除し（任意・初期設定はオフ）、無料の Steam パッケージを受け取り、ほかにも多数の Steam 補助機能を備えています。ゲームを実際に起動することも、ターミナルを使うことも、設定ファイルを手で編集することもありません。Windows、macOS（Apple Silicon）、Linux 用の 1 つのプログラムで、任意のスマホ用リモコン（Android/iOS）もあります。

> ✅ **最新リリース ([GitHub Releases](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)) – Windows x64 / macOS Apple Silicon (ARM64) / Linux x86_64・ARM64。** 4 プラットフォーム向けネイティブパッケージ（Windows `.exe`、macOS ARM64 `.dmg`、Linux `.tar.gz` + `.deb`）、ローカル/Web API ライブラリ、プレイ時間・実績（7 種の並び順）・Free Packages 自動化と共有データフォルダ `Documents/Steam Idle Automation` に対応。

<!-- tour:start -->
## 📸 画面を見てみる

<a href="../../../docs/screenshots/ja/playtime.webp"><img src="../../../docs/screenshots/ja/playtime.webp" alt="プレイ時間" width="100%"></a>

**プレイ時間:** 最大 30 本のゲームを同時に実行します。緑の行は実行中、バーは目標までの進み具合、上のタイルはすべてが終わる時期を示します。

<table>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/ja/achievements.webp"><img src="../../../docs/screenshots/ja/achievements.webp" alt="実績" width="100%"></a><br>
<b>実績</b><br>
各ゲームに残っている実績の数がわかります。解除は初期設定ではオフで、ペースと順番は自分で決められます。
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/ja/free-packages.webp"><img src="../../../docs/screenshots/ja/free-packages.webp" alt="無料パッケージ" width="100%"></a><br>
<b>無料パッケージ</b><br>
無料の Steam パッケージを見つけ、Steam の上限内でバックグラウンドで受け取ります。何を受け取るかは右側のフィルターで決まります。
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/ja/statistics.webp"><img src="../../../docs/screenshots/ja/statistics.webp" alt="統計" width="100%"></a><br>
<b>統計</b><br>
合計プレイ時間、次の節目までのカウントダウン、ランク、到達予定日を表示します。
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/ja/designs.webp"><img src="../../../docs/screenshots/ja/designs.webp" alt="デザイン" width="100%"></a><br>
<b>デザイン</b><br>
10 種類のデザインから選ぶか、自分の色を使えます。クリックするだけで、ウィンドウがすぐに変わります。
</td>
</tr>
</table>

<sub>画像をクリックすると大きく表示されます。画像内のゲームと数字は架空のものです。</sub>
<!-- tour:end -->

## PC 用プログラムは 1 つ

Steam Idle Automation は Windows、macOS、Linux 用の **1 つのプログラム** で、どこでも同じウィンドウです。

| | 🐍 **Steam Idle Automation** |
|---|---|
| Windows | `…-Python-Tkinter-Setup.exe` / `…-Python-Tkinter-Portable.exe` |
| Windows ARM64 | `…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` |
| macOS | `…-Python-Tkinter-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` |
| Linux | `…-Python-Tkinter-linux-….tar.gz` / `.deb` / `-Portable.AppImage` |
| 変更履歴 | [CHANGELOG.md](CHANGELOG.md) · [CHANGELOG-Python.md](CHANGELOG-Python.md) |

古いバージョンが更新を見つけられるように、ファイル名には今も「Python-Tkinter」が入っています。Tkinter 自体は 2.2.8 でなくなりました。

**🧩 システムごとに 1 つの Setup：** Windows は `…-Windows-Setup.exe`（アニメーション付き、x64/ARM64 を自動選択）、Linux は `…-Linux-Setup.run`（アニメーション付き、x86_64/ARM64 を自動選択、`sh <ファイル>` で起動）、macOS は `…-macOS-Setup.dmg`。上の表の個別ファイル（Setup、Portable、パッケージ）はすべてリリースページの `…-All-Files.zip` に入っています。

**🎒 Linux と Mac のポータブル版:** `…-Python-Tkinter-linux-x86_64-Portable.AppImage`(または `-arm64-`)はファイル 1 つだけ。実行可能にして(`chmod +x`、または *プロパティ → 実行を許可*)ダブルクリックするだけで、インストール不要です。Mac では `…-Python-Tkinter-macos-arm64-Portable.zip` を展開して `SteamIdleAutomation.app` を起動します(初回は Apple の署名がないため 右クリック → **開く**)。

プログラムは自分で更新を探します。1.2.5 以降は Setup なしで数秒で更新します。`…-Update.zip` をバックグラウンドでダウンロードし、**⟳ Update now** でゲームを止めずに入れ替えます。

**PC 用 Flutter プログラムは終了しました：** 最終版は v2.2.8 で、[専用ページ](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/last-flutter-pc-app)から引き続き入手できます。インストール済みのものは動き続けますが、更新はもう届きません。設定と進捗は共通なので、このリリースのプログラムをインストールすればそのまま続けられます。スマートフォンアプリは続き、各リリースに含まれます。

## できること

- Steam Web API（`IPlayerService/GetOwnedGames`、プレイ済みの基本プレイ無料ゲームを含む）を使って Steam ライブラリ全体を読み込みます。
- ゲームごとに非表示のバックグラウンドプロセスを起動します。このプロセスは `steam_api64.dll`（`ctypes` 経由の Steamworks Flat API）を通じてゲームの AppID で Steam に登録されるため、Steam はゲームを「プレイ中」と表示し、プレイ時間をカウントします。
- **オプション：** ゲームの実績をすべて解除します（**既定ではオフ**）。
- 各ゲームを設定可能な時間（既定：12 時間）実行し、その後正しく終了します。
- 最大 30 本まで同時実行（Steam の上限は 32）、変更可能です。
- 処理済みのゲーム（進捗は保存されるので、中断して後から再開できます）、プレイ時間の上限を超えたゲーム、除外リスト（既定では CS2、Dota 2、TF2、PUBG、Apex Legends、Rust、レインボーシックス シージ、GTA V などのマルチプレイ／アンチチート搭載ゲーム）をスキップします。
- ライブログ画面、ステータス行、`config.json` への設定保存、`start.bat` のダブルクリックで起動。

## 動作要件

- Windows 10 または 11
- [Python 3.10 以降](https://www.python.org/downloads/)（インストール時に **「Add python.exe to PATH」** にチェック）
- 起動してログイン済みの Steam クライアント
- Steam Web API キーと SteamID64（下記参照）
- `steam_api64.dll` のコピー（下記参照。Valve の所有物のため、このリポジトリには**含まれていません**）

## ローカルモード（API キー不要）と Steam Web API キーの比較

| 項目 | ⚡ ローカル Steam クライアントのみ（キー不要） | ✔ Steam Web API キー＋ローカルキャッシュ *(推奨)* |
|---|---|---|
| **セットアップ** | 不要 – すぐ起動し `loginusers.vdf` からアカウントを自動検出 | <https://steamcommunity.com/dev/apikey> で無料キーを取得 |
| **非公開 Steam プロフィール** | ✅ ゲームの詳細が非公開でも動作 | ❌ *ゲームの詳細 → 公開* が必要 |
| **ライブラリの網羅性** | ローカルキャッシュ内の所持・無料ゲーム・アプリ・ツール (`packageinfo.vdf` / `appinfo.vdf`) | Web API＋ローカルキャッシュを統合（取りこぼしなし） |
| **プレイ時間の精度** | **この PC** に同期されたローカルプレイ時間 (`localconfig.vdf`) | ✅ 全 PC / Steam Deck 横断の正確な**クラウドプレイ時間** |
| **事前実績カウント** | `appcache/stats/*.bin` にキャッシュ済みのゲームのみ（他は `?` 表示） | ✅ 全ゲームの正確な `解除済み / 合計`（約 3 秒）、100% 達成済みを自動スキップ |
| **放置と実績解除** | ✅ 100% 同一（起動中の Steam クライアント＋`steam_api64.dll` 経由） | ✅ 100% 同一（起動中の Steam クライアント＋`steam_api64.dll` 経由） |

## インストール（手順）

1. **ダウンロード：** プロジェクトページで緑の **Code** ボタン → **Download ZIP** をクリックするか、[Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) から最新の ZIP をダウンロードし、任意のフォルダーに展開します。
2. **`steam_api64.dll` の入手：** Steam ライブラリフォルダー（例：`C:\Program Files (x86)\Steam\steamapps\common`）を開き、インストール済みの任意のゲームフォルダーで `steam_api64.dll` を探して、ツールのフォルダー（`start.bat` と同じ場所）に**コピー**します。
3. **API キーの取得：** <https://steamcommunity.com/dev/apikey> を開いてログインし、ドメイン名に `localhost` と入力、規約に同意して **登録** をクリックします。キーは秘密にしてください。
4. **SteamID64 の確認：** Steam クライアントで右上の自分の名前 → **アカウント詳細** をクリックします。`7656119…` で始まる 17 桁の数字が SteamID64 です。
5. **起動：** `start.bat` をダブルクリックします。API キーと SteamID64 を入力し、**Test (2 min)** で Steam がゲームを実行中と表示するか確認し、次に **Show list** で処理されるゲームと所要時間を確認して、最後に **Start** をクリックします。ウィンドウはいつでも閉じられます。実行中のゲームは正しく終了し、次回の起動時には中断したところから再開します。インターフェースなしで手早く試したい場合は、引き続き `test_worker.bat` を使えます。

## 📱 スマホリモコン（0.5.7 の新機能）

スマホのブラウザからプログラムを操作できます。アプリストアもアカウントもクラウドも不要です。

1. **PC で:** *設定 → スマホリモコン → オンにする*。QR コードと 8 文字のペアリングコードが表示されます。
2. **スマホで（同じ Wi-Fi）:** カメラで QR コードを読み取ります。初回起動時に Windows がファイアウォールについて尋ねたら *アクセスを許可する* をクリックします。
3. **アプリのように:** iPhone は *共有 → ホーム画面に追加*、Android は *アプリをインストール*。

進捗と残り時間の概要、⏱ プレイ時間・🏆 実績・🎁 Free Packages の開始/停止、検索付きリスト、ワンタップでの個別ゲーム操作、同時実行数、ログ、通知（ゲームが目標に到達、パッケージ追加、実行完了）が使えます。

- **外出先:** PC とスマホに [Tailscale](https://tailscale.com/) を入れ、*Tailscale* と表示されたアドレス（100.x.x.x）を使います。
- **セキュリティ:** 既定ではオフ。すべてのリクエストにペアリングコードが必要で、10 回間違えるとそのアドレスは 1 分間ロックされます。*新しいコード* ですべてのスマホが切断されます。実績はスマホで確認した後にのみ開始します。
- **暗号化（0.7.7 の新機能）:** 接続は PC が自分で作った証明書による HTTPS です。アプリは QR コードからそのフィンガープリントを確認するため、途中の誰も盗聴したり PC になりすましたりできません。*新しい証明書*: *しない*・*起動するたび*・*X 日/週ごと* – ペアリング済みのスマホは自動で引き継ぎます。ブラウザーは証明書ごとに一度警告します（自己署名）。これは正常です。
- **開発者向け:** 将来のネイティブアプリ用 API は [docs/REMOTE_API.md](../../REMOTE_API.md) に記載しています。

### 📱 Android と iPhone 用スマホアプリ（0.6.5 の新機能）

ブラウザーページの代わりに本物のアプリ – 同じ機能に加えて、QR スキャナー、複数の PC、バックグラウンド通知。スマホごとのネイティブアプリ：Android は Google の Material 3 Expressive と Kotlin、iPhone は Liquid Glass と SwiftUI（`mobile/`）。各リリースで PC 版と同じバージョン番号で提供されます。

- **Android:** リリースから `SteamIdleAutomation-vX.Y.Z-Android.apk` をダウンロードして開き、*不明なアプリのインストール* を一度許可します。更新は古いバージョンの上にインストールされます。
- **iPhone:** `SteamIdleAutomation-vX.Y.Z-iOS-unsigned.ipa` をダウンロードし、[Sideloadly](https://sideloadly.io/) と自分の Apple ID（無料）でインストールします。Apple はこうしたアプリを 7 日間動かせます。Sideloadly は PC で動いている間、自動で更新します。
- **ペアリング:** PC で *設定 → スマホリモコン* をオンにし、アプリで *PC を追加 → QR コードを読み取る* をタップします。
- **通知 – スマホアプリから直接 (2.3.7):** スマホアプリが PC との専用の接続を保ちます。自宅では直接、外出先では自分の郵便受け経由です。そのため Android に小さな無音の通知が出ますが、非表示にできます。何を通知するかは選べます。 本物のプッシュには有料の Apple 開発者アカウントと、自分の Cloudflare 郵便受けに入れる鍵が必要です。それまではアプリがいつ確認できるかを iOS が決めるため、通知が遅れることがあります。
- **スマホへのプッシュ通知 (1.8.8):** ゲームが目標に到達、すべて完了、何かが停止、新しい無料パッケージの追加。外出先でも、スマホアプリを起動していなくても通知が届きます。 Sideloadly で入れたアプリには Apple がプッシュを許可しないため、無料アプリ *ntfy*（iPhone・Android）が通知を受け取ります。オンにして、非公開チャンネルを ntfy に一度入力し、テストを送るだけです。

## 🤖 AIアシスタント（MCP） （1.1.0 の新機能）

リストをクリックして回る代わりにAIに聞きましょう：*「ライブラリはどこまで進んだ？」*、*「完了に近いゲーム10本は？」*、*「Free Packagesはなぜ一時停止中？」*、*「価格目標はどう動くの？」*――許可すれば *「プレイ時間を止めて」* も。

本プログラムは **MCP**（Model Context Protocol）を話します。Claude、ChatGPT/Codex、Gemini CLI、Cursor、VS Code、Windsurf、LM Studio など多くのアプリが理解するオープン標準です。すべてのAIに1つのインターフェース――個別の仕組みは不要です。

1. *設定 → AIアシスタント（MCP） → AIアシスタントを許可。*
2. **Claude を接続** → **拡張機能を Claude で開く** をクリックし、Claudeで *インストール* を確認。ほかのAIアプリは **その他の AI アプリ…** で選び、表示されたテキストをコピー。
3. ウィンドウには3つのランプがあり、Claudeが接続すると3つ目が緑になります。Claudeに聞きます：*「私の Steam ライブラリはどこまで進んだ？」*

- **常に（読み取りのみ）：** 3つのモードの状態と残り時間 · 大きなリスト（数千本のゲーム）を名前・状態・進捗・時間・未解除の実績で検索 · リストの統計 · ゲームを全リストから検索 · ログ（秘密情報は除去） · イベント（完了、目標到達、パッケージ追加） · 17言語のこのマニュアル。
- **「操作を許可」のときだけ：** プレイ時間・実績・Free Packagesの開始/停止 · ライブラリ再読み込み · 同時ゲーム数 · 1本のゲームの開始/停止。実績にはさらにチャットでのあなたの *はい* が必要です：AIは必ず先に確認します。
- **初期設定はオフ。** 操作は別の2つ目のスイッチです（一度確認します）。
- **127.0.0.1のみ** で待ち受け――ネットワークやインターネットからは届きません。
- Steam Web APIキー、ログインCookie、スマホのコードやその秘密は決して渡しません。ログ行はフィルタされます。
- 📖 [Wiki: AIアシスタント（MCP）](https://github.com/Rheinwolf/steam-idle-automation/wiki/ja-AI-Assistants) · [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md) · [Claude plugin](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin)

## ⌨️ コマンドラインとサーバーモード （1.5.5 の新機能）

テキストコマンドで開始・停止・確認ができ、自宅サーバーなどではウィンドウなしで動かすこともできます。その環境で Steam が起動し、ログインしている必要があります。使えるのはこのコンピューターのあなたのユーザーアカウントだけです。

```bash
steam-idle status
steam-idle start playtime
steam-idle serve playtime
```

- **Dockerイメージ：** `ghcr.io/rheinwolf/steam-idle-automation:server` にはSteamとログイン用のブラウザーウィンドウが入っています。ログインは自分で行います。コンテナー内でのログインと放置は、実際のアカウントではまだ検証していません。
- 📖 [Wiki: コマンドラインとサーバーモード](https://github.com/Rheinwolf/steam-idle-automation/wiki/ja-Command-Line-and-Server)

## ロードマップ

| バージョン | 内容 | 状態 |
|---|---|---|
| 0.0.2 | プロジェクトの骨組み、ライセンス、ドキュメント、翻訳 | ✅ |
| 0.0.3 | 修正：SHA-256 リポジトリ用のリリースワークフロー | ✅ |
| 0.0.4 | バックグラウンドワーカー（`ctypes` 経由の `steam_api64.dll`、複数の SDK バージョン、実績解除オプション） | ✅ |
| 0.0.5 | Tkinter GUI、ライブラリ読み込み、フィルター、キュー、進捗ファイル、`start.bat` | ✅ |
| 0.0.6 | ライブ概要付きのモダンなダークインターフェース：実行中のゲーム、残り時間、進捗バー | ✅ |
| 0.0.7 | 目標プレイ時間：各ゲームは目標を少し超えるまでだけ実行、短いものから順に | ✅ |
| 0.0.8 | 「実績のみ」モード：プレイ時間を稼がずに実績を解除 | ✅ |
| 0.0.9 | ライブラリ全体：無料ライセンス、インストール済みアプリ/ツール、独自 AppID、フィルター、全体の進捗 | ✅ |
| 0.1.0 | ローカル Steam ライブラリ全体（`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`）、`steam_api64.dll` 自動検出、ポータブル版・インストーラー版 `.exe` | ✅ |
| 0.1.1 | 修正：GitHub Actions での Windows リリースの簡易テスト | ✅ |
| 0.1.2 | 修正：Steam SDK 1.35–1.49 の DLL での実績（ISteamClient 経由） | ✅ |
| 0.1.3 | 実績ペース設定（上限と待機秒数）および選択可能な共有データフォルダ（`Documents\Steam Idle Automation`） | ✅ |
| 0.1.4 | 完全な実績オーバービュー（`解除済 / 合計`、進捗バー、未解除・完了ゲーム一覧、リアルタイム更新） | ✅ |
| 0.1.5 | 現在のモードを知る開始ボタン、実績ペースのプレビュー | ✅ |
| 0.1.6 | 実績モード専用の同時実行ゲーム数設定（既定 1）、プレイ時間から独立 | ✅ |
| 0.1.7 | API キー任意化（設定不要のローカル Steam モード＋長所/短所比較、キーあり時はハイブリッド維持） | ✅ |
| 0.1.8 | 未インストールゲームの Steam 残骸自動クリーンアップ（空の `shadercache`・レジストリ）、UI ヒントとワンクリック Steam 再起動 | ✅ |
| 0.1.9 | **🎁 無料パッケージ & 自動パイプライン:** 詳細検索とフィルタ（全件 / デモ除外 / 実績あり / SteamDB インポート）→ 追加（バックグラウンド 50 件/時間ループ）→ 再読込 → 実績解除 → プレイ時間放置 | ✅ |
| 0.2.0 | **🎁 無料パッケージライブ一覧 & 実績数降順ソート:** 6 列ライブ表（理由・詳細付き）、`🏆 実績数が多い順`、CookieJar 修正、セッション確認と確実なクールダウン検出 | ✅ |
| 0.2.1 | **🎁 概要内への Free Packages 統合・設定整理・クールダウン自動チェック:** 概要内のコンパクト表示（`⏱` / `🏆` / `🎁`）、セッションとパイプラインを設定へ移動、60秒ごとの自動解除チェック＆先頭からの取りこぼしなし再試行 | ✅ |
| 0.2.2 | **共有 32 スロットプール・独立した開始/停止・`0 = オフ`/無制限モード＆全 Free Packages リアルタイム配信＋キャッシュ：** プレイ時間・実績・Free Packages を個別に開始/停止（`32/32` 警告付き）、Extras の旧実績チェックを削除、`x/50` 制限なしで全件を `free_cache.json` へライブ保存 | ✅ |
| 0.2.3 | **全3モードの学習型 ETA（`eta_stats.json`）：** プレイ時間・実績・Free Packages の残り時間と完了予定日時を表示（数時間〜数日の実測リズムを学習して精度が継続的に向上）＋ライブスキャン ETA | ✅ |
| 0.2.4 | **仮想化フルカタログテーブル（`VirtualTable`、66,000行超で60 FPS）：** 450行上限を撤廃し全 Free Packages を `#` 列・表示範囲付きでスクロール可能に＋ライブラリ表の仮想化と `packageinfo.vdf` キャッシュ | ✅ |
| 0.2.5 | **自動更新（開始時＆実行中）＋スタンバイモード：** 開始時に必ず最新化し、実行中（既定3分）や Free Packages 追加時にも自動更新して完了後は手動停止まで **⏸ スタンバイ** で待機 | ✅ |
| 0.2.6 | **100% 完走する Free Packages スキャナー：** ライブカウントダウン付き `HTTP 429` 自動待機・適応ペーシングおよび `5xx`／`IncompleteRead`／途中空ページの自動リトライで 10,000〜66,000+ 件を中断せず完走 | ✅ |
| 0.2.7 | **行ハイライト＋ダブルクリックで Steam 表示・ワーカー UTF-8 修正・100 % 取得：** クリックで行全体強調、ダブルクリックで Steam ページを開く；`cp1252` クラッシュ修正；重複のない決定的 `Released_DESC` スキャン＋非ブロッキング期限切れ警告 | ✅ |
| 0.2.8 | **内蔵 Steam ミニブラウザログイン＆24時間自動更新（`steam_login.py`）：** `🌐 Steam Login` で F12 不要の自動クッキー取得・検証＋バックグラウンド24時間自動更新 | ✅ |
| 0.2.9 | **ミニブラウザ Windows 11 Edge 修正：** 互換レイヤー再起動による早期キャンセル（`--edge-skip-compat-layer-relaunch`）を修正、CDP 監視と `Browser.close` クリーン終了、Steam ストアホームへ遷移 | ✅ |
| 0.3.0 | **設定可能な連続デバッグログ (`debug_log.py`):** 3段階（**オフ**／**重要のみ**／**すべて**・`worker --debug`・HTTP/CDP/プール/例外含む）、再起動ごとに空行を挟んで追記する `steam_idle.log`、機密自動マスク、**📜 ログ**ツールバー | ✅ |
| 0.3.1 | **クールダウン安全な3回拒否自動スキップ＆クリック可能な「スキップ ↗」詳細一覧：** 地域制限等で3回個別拒否されたパッケージを自動スキップ（プローブ自動ローテーション）、理由を `claimed_free.json` に保存し、**追加済み**下の **`X スキップ ↗`** からフィルタ・検索・Steamリンク・**↻ 再試行**が可能 | ✅ |
| 0.3.2 | **常時表示・大きく見やすいスクロールバー：** 25,000〜100,000+件でも最小高さ10%（`virtual_table.py`）、幅約19pxの高コントラスト常時表示デザイン＆**📜 ログ**タブの自動非表示解消 | ✅ |
| 0.3.3 | **右クリック手動スキップメニュー：** **🎁 Free Packages** の行を右クリックしてスキップ／解除・Steamページ・IDコピーが可能。クールダウン中も即時反映され **`X スキップ ↗`** に **👤 手動スキップ** として表示 | ✅ |
| 0.3.4 | **3件以上連続ブロック対策の全リストランダム検証：** 3回連続 `HTTP 500` 後のクールダウン判定前に全リストから最大2件の新規ランダムパッケージを検証（10件以上連続ブロックでも停滞せず、クールダウンプローブもランダム化） | ✅ |
| 0.3.5 | 失敗したランダム確認は元の位置に戻る（緑の行が残らない）、表の色をより分かりやすく | ✅ |
| 0.3.6 | 実績の順番を選べる（7モード＋ライブ再シャッフル） | ✅ |
| 0.3.7 | 実績の表が開始キューと1対1で一致、右クリック「再確認」 | ✅ |
| 0.3.8 | クロスプラットフォーム安定版：Windows x64、macOS Apple Silicon、Linux x86_64 と ARM64 | ✅ |
| 0.3.9 | 暗い Windows タイトルバー、すっきりしたドロップダウン、右クリックで個別に開始・追加 | ✅ |
| 0.4.0 | Free Packages が新しいゲームをプレイ時間と実績へライブで渡す | ✅ |
| 0.4.1 | 修正：最大化したウィンドウを閉じても後ろのウィンドウをクリックしなくなった | ✅ |
| 0.4.2 | 新エディション：ネイティブの Flutter/Dart デスクトップアプリ | ✅ |
| 0.4.3 | Flutter 版：Python アプリの全機能と回帰テスト | ✅ |
| 0.4.4 | Flutter 版：すべての設定、カバーキャッシュ、完全なデバッグログ、Windows インストーラー | ✅ |
| 0.4.5 | Free Packages：ライブ統計、スキャン設定をその場で、8種類の並び順 | ✅ |
| 0.4.6 | Free Packages リストを修正：実績、並び順、一時停止の理由、名前、AppID、選択 | ✅ |
| 0.4.7 | Flutter：保存されるだけだった設定が本当に効くように、安全確認、「リストを表示」と「セッションをテスト」 | ✅ |
| 0.4.8 | Flutter：右クリックメニュー、スキップ一覧の全表示、説明文、専用データフォルダー、ストアのスキャン順 | ✅ |
| 0.4.9 | 英語とドイツ語の Flutter アプリ（言語切り替え付き） | ✅ |
| 0.5.0 | Python アプリ：Free Packages の並び順、状態タブ、クリックできるタイル | ✅ |
| 0.5.1 | Steam が拒否するゲームは実績の実行中にスキップ | ✅ |
| 0.5.2 | Python と Flutter で別々のインストーラー、正しいバージョン表示 | ✅ |
| 0.5.3 | Python/Tkinter と Flutter/Dart が2つの独立したプログラムに | ✅ |
| 0.5.4 | ライブラリ全体を再び検出（Steam の新しい分割 appinfo キャッシュ） | ✅ |
| 0.5.5 | プレイ時間の順番（残り時間が少ない順）と目標での確実な停止 | ✅ |
| 0.5.6 | 開始順の1つのリスト、実績タブ、Flutter Portable を1つの EXE に | ✅ |
| 0.5.7 | 📱 両プログラム用のスマホリモコン | ✅ |
| 0.5.8 | 両プログラム用のコンボ Setup。どの Setup もアップデーターを兼ねる | ✅ |
| 0.5.9 | すべての表の列に検索ボックス | ✅ |
| 0.6.0 | Steam の本当の無料ライセンス上限、HTTP 403 の修正、84種類すべての結果コード | ✅ |
| 0.6.1 | Linux（AppImage）と macOS（ZIP）のポータブル版 | ✅ |
| 0.6.2 | Steam アカウントの所有ゲーム、追加前の事前確認、無視・ウィッシュリストのフィルター | ✅ |
| 0.6.3 | 保護された実績はスキップ、返金保護 | ✅ |
| 0.6.4 | Steam のログイン Cookie を Windows 資格情報マネージャーに保存 | ✅ |
| 0.6.5 | 📱 Android と iPhone 用のスマホアプリ | ✅ |
| 0.6.6 | Free Packages：無料配布のみ、体験版は本当にオフ | ✅ |
| 0.6.7 | ゲームごとの実績表示：実績を1つずつ解除またはロック | ✅ |
| 0.6.8 | 自然な解除：よくある実績から順に、ランダムな休止 | ✅ |
| 0.6.9 | 見張りモード：期間限定の無料配布を自動で受け取る | ✅ |
| 0.7.0 | 無料ライセンスの整理 | ✅ |
| 0.7.1 | トレーディングカードの収集 | ✅ |
| 0.7.2 | 自分でプレイしている間はアイドルを一時停止 | ✅ |
| 0.7.3 | Steam 自身の steamclient64.dll を使用 | ✅ |
| 0.7.4 | 多数の Steam キーを一度に登録 | ✅ |
| 0.7.5 | ウィッシュリストとセール通知 | ✅ |
| 0.7.6 | ディスク容量とインストール | ✅ |
| 0.7.7 | 暗号化されたスマホリモコン（証明書ピンニング付き TLS） | ✅ |
| 0.7.8 | セーブデータ管理 | ✅ |
| 0.7.9 | 実行中のゲームで現在の実行が二重に表示されなくなった | ✅ |
| 0.8.0 | 任意のライブラリ整理、より賢い無料ライセンスの整理 | ✅ |
| 0.8.1 | あなたのリズムを学ぶ多段階の残り時間予測 | ✅ |
| 0.8.2 | 実績あるライブラリの証明書（独自の暗号なし） | ✅ |
| 0.8.3 | アイドル目標「1時間あたりの価格」 | ✅ |
| 0.8.4 | 検証済みアップデート、より安全なリモコン、コードスキャンを確認 | ✅ |
| 0.8.5 | アカウント価値つきの統計ダッシュボード | ✅ |
| 0.8.6 | コミュニティ規約、テンプレート、17言語の Wiki | ✅ |
| 0.8.9 | Free Packages はインターネット障害後も続行 | ✅ |
| 0.9.0 | 完全な Wiki：17言語で12ページ | ✅ |
| 0.9.1 | PC と一緒に自動起動、再起動後に再開、スマホのオフライン通知 | ✅ |
| 0.9.2 | 本編のない DLC と Mod を認識 | ✅ |
| 0.9.3 | 無料の本編を先に、有料ゲームはスキップ、「スキップを再試行」を修正 | ✅ |
| 0.9.4 | 保護された実績の再試行、Free Packages の再読み込みダイアログ | ✅ |
| 0.9.5 | Free Packages のキャッシュを読みやすく保存（1行に1件） | ✅ |
| 0.9.6 | 保護された実績の再試行を専用タブのメニューから | ✅ |
| 0.9.7 | 検索中も正直なカウンター、ダイアログはアプリのウィンドウの上に開く | ✅ |
| 0.9.8 | 無料ライセンスのないストアページごとに明確な理由 | ✅ |
| 0.9.9 | Setup は実行中のプログラムを先に閉じ、デスクトップのショートカットを残す、Design Alpha の見た目 | ✅ |
| 1.0.0 | 早期アクセスを認識、有効化の上限は Steam が判断 | ✅ |
| 1.0.1 | Design Alpha Setup はコピー中のファイルをライブ表示 | ✅ |
| 1.0.2 | 両アプリでクラッシュに強い保存、リリースのゲート | ✅ |
| 1.0.3 | パッケージはリストの表示順に追加 | ✅ |
| 1.0.4 | 各リリースは自分を起動したコミットをそのままビルド | ✅ |
| 1.0.5 | Steam の上限で誤った「セッション切れ」が出なくなった | ✅ |
| 1.0.6 | ワイド画面では設定ページを最大3列で表示 | ✅ |
| 1.0.7 | 3つのモードすべての合計残り時間 | ✅ |
| 1.0.8 | 組み合わせ目標、実行中に目標をライブで変更 | ✅ |
| 1.0.9 | Steam プロフィールと同じ実績数（オフにできる） | ✅ |
| 1.1.0 | 🤖 AI アシスタント（MCP）：Claude、ChatGPT/Codex、Gemini CLI、Cursor … がプログラムを読み取り、（任意で）操作できる | ✅ |
| 1.1.1 | 「Claude Desktop に接続」が新しい Claude のデータフォルダーを見つける | ✅ |
| 1.1.2 | 時計の横で動き続ける（概要つきのトレイアイコン）、ウィンドウを記憶 | ✅ |
| 1.1.3 | Steam プロフィールの確認を設定で説明し、やり直し可能に。プロフィールの数を修正 | ✅ |
| 1.1.4 | ロードマップを再び完全に、各リリースが GitHub のデプロイメントに | ✅ |
| 1.1.5 | 独自ブートローダーとファイル情報（発行元 Rheinwolf）付きの Windows .exe、Defender の誤検知を削減 | ✅ |
| 1.1.6 | 各リリースにパッケージも用意、古いリリースもデプロイメントとして記録 | ✅ |
| 1.1.7 | すべての JSON ファイルを読みやすく A–Z / 0–∞ 順に、新しい項目は正しい位置へ | ✅ |
| 1.1.8 | 両プログラムにネイティブ Windows ARM64 版を追加（Steam ワーカーは x64 のまま） | ✅ |
| 1.1.9 | Steam カタログ全体のキャッシュ（更新 / 再作成）とキャッシュ専用フォルダー | ✅ |
| 1.2.0 | カタログがすべてのアプリ（体験版、DLC、MOD …）をストア情報と統計ウィンドウ付きで索引化 | ✅ |
| 1.2.1 | 共通の変更履歴: 共通の変更は一度だけ記載 | ✅ |
| 1.2.2 | Windows で暗号化したペアリング、ワンタイムコード、PC の再発見、独自の TOTP パスワード、アプリの起動画面 | ✅ |
| 1.2.3 | Flutter 修正: 古い設定の暗号化で config.json がふさがらなくなりました | ✅ |
| 1.2.4 | 両プログラム用のアニメーション付き Windows セットアップ 1 つ (x64/ARM64)、個別ファイルは 1 つの ZIP に | ✅ |
| 1.2.5 | インストーラーなしで数秒で更新: バックグラウンドでダウンロード、ワンクリック、ゲームは止まらない | ✅ |
| 1.2.6 | Flutter 版が Linux と macOS に対応、Linux（.run）と macOS（.dmg）にそれぞれ Setup | ✅ |
| 1.2.7 | Steam ログインが更新後も残り、ログイン画面を閉じてもボタンが固まらない | ✅ |
| 1.2.8 | Steam プロフィール確認が再びカタログ全体に（実績数を先に、429 は減速） | ✅ |
| 1.2.9 | Steam 自身の steamclient64.dll がすべてで既定（ゲームの DLL = デバッグ用オプション） | ✅ |
| 1.3.0 | すべてのデプロイがバージョンを表示、抜けなし | ✅ |
| 1.3.1 | すべてのキャッシュを 1 つの SQLite ファイルに (steam_cache.db)、設定でキャッシュ管理 | ✅ |
| 1.3.2 | 1.3.1 の Windows 版完全リリース(Flutter テストを Windows でも実行) | ✅ |
| 1.3.3 | 両プログラムで常に最新の SQLite、キャッシュ管理にバージョン表示 | ✅ |
| 1.3.4 | キャッシュ管理がライブで正確に、Free Packages キャッシュは全種類 | ✅ |
| 1.3.5 | プルリクエストごとのプレビュー Windows セットアップ（リリース前に試す） | ✅ |
| 1.3.6 | すべての秘密情報をあらゆるシステムで AES-256 暗号化 + 引っ越しパッケージ（Argon2id） | ✅ |
| 1.3.7 | 統計と実績のエディター（SAM/SGI のような値の変更、バックアップ、20 のオプション） | ✅ |
| 1.3.8 | アイドルのスケジュール：各機能が動く時間（ルール、機能ごと、期間） | ✅ |
| 1.3.9 | Ludusavi データベースによる Steam Cloud 以外のセーブ場所 | ✅ |
| 1.4.0 | Python 版の画面が 17 言語に対応、システムの言語に従う | ✅ |
| 1.4.1 | セーブデータエディター（JSON/INI/XML/plist/SQLite/レジストリ/16進、変更前に毎回バックアップ、22 オプション） | ✅ |
| 1.4.2 | Liquid Glass 対応ネイティブ iPhone アプリ（iOS 26）、新アイコン、26 のデザイン設定 | ✅ |
| 1.4.3 | Flutter 版の画面が 17 言語に対応、システムの言語に従う | ✅ |
| 1.4.4 | 修正: Python 版で「アップデートを確認」を押すと画面が固まる問題 | ✅ |
| 1.4.5 | 修正: Free Packages に未発売（「近日登場」）のゲームが表示されなくなりました | ✅ |
| 1.4.6 | キャッシュと Steam カタログを1か所に、プロフィールチェックがライブラリからやり直さなくなった | ✅ |
| 1.4.7 | 専用のセーブデータタブ：ライブラリ全体を検索し、1クリックで編集・バックアップ・フォルダーを開く；右クリック → セーブを編集 | ✅ |
| 1.4.8 | 修正: ダイアログの背後のウィンドウもマウスホイールでスクロールしていた問題 | ✅ |
| 1.4.9 | ストア検索タブ: Steam カタログ全体、フィルター、プリセット、所有ゲームを隠す | ✅ |
| 1.5.0 | 更新ウィンドウに共通の変更を表示、すべてのユーザー用インストールでもワンクリック更新 | ✅ |
| 1.5.1 | Free Packages: 評価・タグ・言語の詳細フィルター、プレイテスト、プレイ中の一時停止 | ✅ |
| 1.5.2 | 別のデバイス（Steam Deck など）でプレイ中はアイドルを一時停止 | ✅ |
| 1.5.3 | ルールで自動的に埋まるコレクション(体験版、100 %、ジャンル、タグ、評価など)、プレビューとバックアップ付き | ✅ |
| 1.5.4 | 実際のプレイのような解除ペース：世界の解除率またはフレンドの公開プロフィールから順番と間隔を決定 | ✅ |
| 1.5.5 | コマンドラインとウィンドウなしのサーバーモード、さらにSteam入りDockerイメージ | ✅ |
| 1.5.6 | Flutter版にもAIアシスタント、毎回のリリースに本物のClaudeプラグイン、ランプ付き接続ウィンドウ | ✅ |
| 1.5.7 | わかりやすいセーブデータ編集、20 本のチートメニュー、専用 GitHub リポジトリの MOD(オフラインゲームのみ) | ✅ |
| 1.5.8 | デザイン、回る光、なめらかなスクロールを備えた新しい Python ウィンドウ (Qt)。従来のウィンドウも引き続き利用可能 | ✅ |
| 1.5.9 | 自分の Steam アカウントをパスワードなしで切り替え。リストと設定はアカウントごとに別々 | ✅ |
| 1.6.0 | Linux 用のアニメーション付き Setup を 1 つに：両プログラム、x86_64 と ARM64 を 1 ファイルで | ✅ |
| 1.6.1 | トレーディングカード、インベントリ、コミュニティマーケットをひとつのウィンドウに:価格、ジェムの価値、足りないカード、売却はあなたの「はい」の後だけ | ✅ |
| 1.6.2 | Steam イベントのお手伝い: セールで無料でもらえるもの、残り、日程とお知らせ。希望すればディスカバリーキューも | ✅ |
| 1.6.3 | スクリーンショットの管理 (バックアップ、復元、エクスポート、追加) とワークショップのファイル、アンインストールしたゲームの残りも対象 | ✅ |
| 1.6.4 | 放置の目標「クリアに必要な時間だけ」（IGDB または自分の時間）とライブラリの列 | ✅ |
| 1.6.5 | ライブラリ内の最短100 %、実績ごとのガイド検索、解除した実績のグラフ | ✅ |
| 1.6.6 | 空いている実績枠をプレイ時間に使う | ✅ |
| 1.6.7 | Flutter版：アップデート直後から操作可能、実行中のゲームを表示、ウィンドウは正しいモニターで開く | ✅ |
| 1.6.8 | 足りないゲーム画像をSteamとSteamGridDBから補完、Pythonのライブラリ一覧に画像 | ✅ |
| 1.6.9 | Steam ファミリー：所有者付きの借用ゲームと、慎重な放置のルール | ✅ |
| 1.7.0 | 新機能をすべてまとめてテスト：共有枠、小さいウィンドウ、残っていたドイツ語を修正 | ✅ |
| 1.7.1 | 変更履歴をすべて自分の言語で読める更新ウィンドウ。未完成のリリースは飛ばします | ✅ |
| 1.7.2 | 新しいウィンドウ: なめらかなスクロール、待たないフィルター、画像の先読み。ウィンドウを切り替えてもゲームは動き続けます | ✅ |
| 1.7.3 | ゲームを動かしたままセットアップで更新 | ✅ |
| 1.7.4 | 希望に応じてSteamストア全体の画像を事前に読み込み：容量を先に測定、一時停止と再開 | ✅ |
| 1.7.5 | ライセンスのないゲームは未完了のまま残らず、確認済みとして扱う | ✅ |
| 1.7.6 | すべてのゲーム一覧の左端に行番号（スクロール時の目安のみ） | ✅ |
| 1.7.7 | 自動アップデート：オフ、ダウンロードだけ、自動インストールから選択。探す時刻も自由で、Windows の確認も不要 | ✅ |
| 1.7.8 | Steam の画像サーバー移転後もストア画像を再び読み込めるようになり、エラーに本当の理由を表示 | ✅ |
| 1.7.9 | 新しいウィンドウを整理してコンパクトに: 独立したメニュー項目、中央の設定、一覧とウィンドウのズーム | ✅ |
| 1.8.0 | 自動アップデートが Free Packages を待たなくなり、Free Packages はその後続きから再開 | ✅ |
| 1.8.1 | Steam ログインを保存していなくても、アップデート後に Free Packages が続行 | ✅ |
| 1.8.2 | プレイ時間を一度だけ数える：アップデート、停止、一時停止の後も正しい時間 | ✅ |
| 1.8.3 | すべてのフォルダーを一つの一覧で：それぞれ別の場所へ、安全にコピー・比較して移動 | ✅ |
| 1.8.4 | 新しい無料パッケージが Steam の変更リストからライブで届き、列の先頭に入る | ✅ |
| 1.8.5 | アップデートを探す代わりにプッシュで受け取れるように、固定の確認時刻は廃止 | ✅ |
| 1.8.6 | 更新後、最小化されていてもウィンドウは最大化された状態で元のモニターに戻る | ✅ |
| 1.8.7 | プログラムの動作中は時計の横のアイコンを常に表示 | ✅ |
| 1.8.8 | アプリを閉じていてもスマホに届くプッシュ通知と、PC が沈黙したときのアラーム | ✅ |
| 1.8.9 | カードのマーケット:最高の買い注文、自分の出品の新しい価格、ブースターパックの作成と開封、コミュニティのログインを修復 | ✅ |
| 1.9.0 | ストア検索とコレクションのルールにクリア時間、Steam Deck、ProtonDB、テンプレート「マスター済み」と「中断」 | ✅ |
| 1.9.1 | 足りないカードのうち SteamCardExchange のボットに在庫があるものをバッジに表示、リンク付き(トレードオファーは送信しない) | ✅ |
| 1.9.2 | Steam Deck：Decky プラグインがゲームモードで放置状況を表示し、PC を開始・停止 | ✅ |
| 1.9.3 | メインページになったインベントリ：絞り込み、保護、使わないものの一括販売 | ✅ |
| 1.9.4 | 見張り番：Steam がプレイ時間を加算しないときや時間が違うときに、アプリが自分で気づく | ✅ |
| 1.9.5 | 統計ページにランキングハンター: 総プレイ時間、次の目標までのリアルタイムカウントダウン、自分の称号 | ✅ |
| 1.9.6 | 毎朝スマホにレポート：昨日からの時間、新しい無料ゲーム、実績、エラー | ✅ |
| 1.9.7 | ボタン一つですべて停止、もう一つのボタンでプログラムも完全に終了 | ✅ |
| 1.9.8 | 一年の振り返り：時間、シフト、推薦状が入ったあなたのPCの人事ファイル。記録されたデータだけを使用 | ✅ |
| 1.9.9 | 自分で 33 本目のゲームを起動すると通知。放置中のゲームが枠を譲ることも可能 | ✅ |
| 2.0.0 | Steam ログインを期限前に自動更新。期限が切れても待つのは Free Packages だけ | ✅ |
| 2.0.1 | ランキングハンターをクラシックウィンドウにも追加、合計プレイ時間を統一、Steam の上限をあなたの言語で説明 | ✅ |
| 2.0.2 | メモリを大幅に節約: Steam カタログは RAM に 1 つだけ、希望すれば使用中の部分だけ | ✅ |
| 2.0.3 | スマホから Steam にサインイン：1 回のタップで Steam アプリが開き、Free Packages が再開 | ✅ |
| 2.0.4 | Python 版の起動を高速化：まずウィンドウ、概要、実行中のゲーム、残りは一つずつ | ✅ |
| 2.0.5 | iPhone アプリ：どのカードもゲームもページが開く、iOS 27 デザイン、ライブアクティビティ、ウィジェット、Siri。Android にも同じページ | ✅ |
| 2.0.6 | iPhoneアプリの名前が *Idle Remote* に、PCなしのデモ、TestFlightとAltStore PALの準備 | ✅ |
| 2.0.7 | Python プログラムの新しいウィンドウがなめらかに：デザイン、ページ、リストがすぐに反応し、実行中のゲームは緑色で表示 | ✅ |
| 2.0.8 | 止めるまで動く最大 32 本のプレイリストと、有料ゲームのみのモード | ✅ |
| 2.0.9 | PCの照明（RGB）：キーボード、マウス、ファンがウィンドウの周回ライトを表示 | ✅ |
| 2.1.0 | プレイ時間リストに「すべて」「未完了」「完了」「スキップ」のタブ、常にリアルタイム | ✅ |
| 2.1.1 | 新しいゲーム1本あたりの価格で安いゲームパックを検索し、選んだゲームをまとめて Steam のカートへ | ✅ |
| 2.1.2 | ランキングハンターに Steam Ladder:世界・地域・国での順位と、次に追い抜く相手 | ✅ |
| 2.1.3 | フォルダー移動：バーが常に進む。ウィンドウはプログラムのある場所に開く。変更履歴全体をオフラインで表示 | ✅ |
| 2.1.4 | 全ウィンドウ共通の画像保管庫。ゲーム一覧、ウィッシュリスト、インベントリ、価格が起動直後に表示。全キャッシュを一つの表に | ✅ |
| 2.1.5 | Windows を入れ直した後に以前のデータフォルダーを接続：認識して統合し、何も上書きしない | ✅ |
| 2.1.6 | VPN なしで外出先からスマホリモコン：自分の無料 Cloudflare アカウントの郵便受けを経由。Tailscale も手順の案内つきで引き続き選べます | ✅ |
| 2.1.7 | 自分でゲームを起動すると放置中のゲームが自動で枠を譲り、32 本のまま。更新後に 33 本になる問題も解消 | ✅ |
| 2.1.8 | 実行中の実績を一度だけ数えるように。プレイ時間とステータス行は開いている表示に対応。クラシック画面がカクつかずに描画 | ✅ |
| 2.1.9 | パッケージカタログ：Steam のすべてのパッケージをキャッシュデータベースに保存し、Steam の変更リストで最新に保つ | ✅ |
| 2.2.0 | 変更履歴：未完成のバージョンに印が付き、以前のどのバージョンにも戻せる | ✅ |
| 2.2.1 | 実績タブの表：ライブラリ、無料パッケージ、Steam の全ゲームと、それぞれ Steam プロフィールが数える分 | ✅ |
| 2.2.2 | スマホリモコン：アドレス一覧に Cloudflare の説明と設定状態を表示 | ✅ |
| 2.2.3 | スマホリモコン：自宅と外出先を 1 枚のカードに、固定アドレス、使用中の経路の表示 | ✅ |
| 2.2.4 | スマホアプリ: メイン PC を直接表示、一覧はオフ可能、接続経路を表示 | ✅ |
| 2.2.5 | 新しい README：バッジ、アプリのアイコン、画像 | ✅ |
| 2.2.6 | スマホアプリ: PC までの往復ミリ秒を測る Ping ボタン、アプリのバージョンをタップして更新情報を表示 | ✅ |
| 2.2.7 | 共有枠：目標から最も遠いゲームが一時停止し、もうすぐ終わるゲームは再起動後も待たされません | ✅ |
| 2.2.8 | PC プログラムのウィンドウは Qt の 1 つだけに。クラシックウィンドウと PC 用 Flutter プログラムは最終版を別リリースで公開 | ✅ |
| 2.2.9 | PC 用プログラムは 1 つ、その 1：Flutter 版はもうビルドされません | ✅ |
| 2.3.0 | PC 用プログラムは 1 つ、その 2：ソースコードを削除 | ✅ |
| 2.3.1 | PC 用プログラムは 1 つ、その 3：残りを削除 | ✅ |
| 2.3.2 | PC 用プログラムは 1 つに：Flutter プログラムは同梱を終了、スマートフォンアプリは継続 | ✅ |
| 2.3.3 | Ping の履歴: すべての測定を両方向とも PC に保存し、スマホアプリに表示 | ✅ |
| 2.3.4 | README の新しい画像：PC 用プログラムは 1 つ | ✅ |
| 2.3.5 | アップデートを見やすく: タイトルバーのボタン、カウントダウン付きの Windows 通知、ウィンドウが消えている間のカード | ✅ |
| 2.3.6 | 日常の使用で見つかった不具合：使用中のファイル、Steam に拒否されるゲーム、マーケットのサインイン | ✅ |
| 2.3.7 | ntfy なしでスマホアプリから直接通知: Android はすぐに、iPhone は準備済み | ✅ |
| 2.3.8 | インベントリをずっと保存：中身、価格、価格の推移、希望すれば Steam マーケット全体も | ✅ |
| 2.3.9 | 変更履歴を開いてもウィンドウが固まらなくなりました | ✅ |
| 2.4.0 | インベントリのアイテムごとの履歴：いくつあり、いくらで、いつだったか | ✅ |
| 2.4.1 | 名前は 2 つだけに：デスクトップアプリとスマホアプリ | ✅ |
| 2.4.2 | インベントリの読み込み中にウィンドウが固まらなくなり、Steam マーケットは何を待っているかを表示します | ✅ |
| 2.4.3 | アプリ全体のキャッシュ設定が、設定の 1 か所に整理されました | ✅ |
| 2.4.4 | 希望すれば Steam マーケットの全アイテムの価格履歴を保存、自分のアイテムとマーケット全体の更新間隔も別々に | ✅ |
| 2.4.5 | 足りない DLC の実績で処理が止まらなくなり、残りがどの DLC にあり、いくらかを表示します | ✅ |
| 2.4.6 | Free Packages がすべてのゲームの無料 DLC を探し、ゲームの直後に追加します | ✅ |
| 2.4.7 | Free Packages の数が正しくなりました：一覧にあるのに「未読み込み」と出るパッケージはもうありません | ✅ |
| 2.4.8 | スマホアプリ：ログがミニターミナルに | ✅ |
| 2.4.9 | ランキングハンター：有料ゲームだけで比較、iPhone で時間をライブ表示 | ✅ |
| 2.5.0 | Android アプリ：Pixel のデザインで一から作り直し | ✅ |
| 2.5.1 | インターネットの切断：ゲームは動き続け、復旧後に Steam と照合し、スマホの案内ボードが結果を表示します | ✅ |
| 2.5.2 | Android アプリが変更履歴のすぐ隣で自動更新。iPhone アプリは新しいバージョンをお知らせ | ✅ |
| 2.5.3 | フリーズを軽減：Free Packages、インベントリ、統計がウィンドウを止めなくなりました | ✅ |
| 2.5.4 | 実際のプロフィールに沿った解除ペース：複数のプロフィール、ゲームごとのプレビューと専用プロフィール、静かな夜 | ✅ |
| 2.5.5 | Steam 以外のゲームのセーブと、Windows レジストリのセーブのより安全なバックアップ | ✅ |
| 2.5.6 | 高速起動：概要の準備ができるとすぐにウィンドウが開き、ほかのページは手が空いたときに続きます | ✅ |

## コミュニティ

[行動規範](CODE_OF_CONDUCT.md) · [貢献ガイド](CONTRIBUTING.md) · [セキュリティポリシー](SECURITY.md) · [コード署名](CODE_SIGNING.md) · [アクセシビリティ](ACCESSIBILITY.md) · [サポート](SUPPORT.md) · [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/ja-Home)

## 免責事項

このプロジェクトは**ご自身の** Steam アカウントでの使用のみを目的としています。放置によるプレイ時間の加算や実績の解除は、Steam 利用規約の趣旨や個々のゲームのルールに反する場合があります。アンチチート保護のあるゲームでは絶対に使用しないでください。自己責任でご利用ください。このプロジェクトは Valve Corporation とは無関係です。Steam および Steam ロゴは Valve Corporation の商標です。

## ライセンス

[MIT](../../../LICENSE) – 法的拘束力を持つのは英語のライセンス文のみです。

配布用の Python プログラムには PySide6 (LGPLv3) と PySide6-Fluent-Widgets (GPLv3) も含まれるため、GPLv3 の条件で配布されます。このリポジトリのソースコードは MIT のままです。 QR: [qrcodegen](../../../third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
