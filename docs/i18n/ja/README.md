# Steam Idle Automation

> 🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · **日本語** · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md)

> ℹ️ これは翻訳です。英語版が正式なものとなります。

**ご自身の** Steam ライブラリのための、GUI 付きオールインワン・ツールボックスです。プレイ時間を積み上げ、実績を好みのペースで解除し（任意・初期設定はオフ）、無料の Steam パッケージを受け取り、ほかにも多数の Steam 補助機能を備えています。ゲームを実際に起動することも、ターミナルを使うことも、設定ファイルを手で編集することもありません。2 つの独立したプログラム（Python/Tkinter：Windows・macOS Apple Silicon・Linux、Flutter/Dart：Windows）と、任意のスマホ用リモコン（Android/iOS）があります。

> ✅ **最新リリース ([GitHub Releases](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)) – Windows x64 / macOS Apple Silicon (ARM64) / Linux x86_64・ARM64。** 4 プラットフォーム向けネイティブパッケージ（Windows `.exe`、macOS ARM64 `.dmg`、Linux `.tar.gz` + `.deb`）、ローカル/Web API ライブラリ、プレイ時間・実績（7 種の並び順）・Free Packages 自動化と共有データフォルダ `Documents/Steam Idle Automation` に対応。

## 2つの独立したプログラム

Steam Idle Automation は **2つの独立したプログラム** として提供され、別々に、または並べてインストール・使用・更新できます:

| | 🐍 **Python/Tkinter** | 🎯 **Flutter/Dart** |
|---|---|---|
| 名前 | Steam Idle Automation vX.X (Python/Tkinter) | Steam Idle Automation vX.X (Flutter/Dart) |
| Windows | `…-Python-Tkinter-Setup.exe` / `…-Python-Tkinter-Portable.exe` | `…-Flutter-Dart-Setup.exe` / `…-Flutter-Dart-Portable.exe` / `…-Flutter-Dart-Portable.zip` |
| macOS / Linux | `…-Python-Tkinter-macos-arm64.dmg` / `-Portable.zip`, `…-Python-Tkinter-linux-….tar.gz/.deb/-Portable.AppImage` | – |
| 変更履歴 | [CHANGELOG-Python.md](CHANGELOG-Python.md) | [CHANGELOG-Flutter.md](CHANGELOG-Flutter.md) |

**🧩 両方まとめて (Windows):** `…-Combo-Setup.exe` は両プログラム用のセットアップ 1 つです。各プログラムを個別のセットアップとまったく同じようにインストール/更新します（名前・フォルダー・ショートカット・アンインストーラー・更新確認はそれぞれ別）。不要な方のチェックを外してください。後で再実行すると両方を更新します。

**🎒 Linux と Mac のポータブル版:** `…-Python-Tkinter-linux-x86_64-Portable.AppImage`(または `-arm64-`)はファイル 1 つだけ。実行可能にして(`chmod +x`、または *プロパティ → 実行を許可*)ダブルクリックするだけで、インストール不要です。Mac では `…-Python-Tkinter-macos-arm64-Portable.zip` を展開して `SteamIdleAutomation.app` を起動します(初回は Apple の署名がないため 右クリック → **開く**)。

各リリースには共通のバージョン番号で両方のプログラムが含まれます。各プログラムは自分で更新を確認し、自分の変更点だけを表示し、自分の Setup だけをダウンロードします。設定と進捗（`ドキュメント/Steam Idle Automation`）は共有されます。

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

## 📱 スマホリモコン（3.0.0 の新機能）

スマホのブラウザから両方のプログラムを操作できます。アプリストアもアカウントもクラウドも不要です。

1. **PC で:** *設定 → スマホリモコン → オンにする*。QR コードと 8 文字のペアリングコードが表示されます。
2. **スマホで（同じ Wi-Fi）:** カメラで QR コードを読み取ります。初回起動時に Windows がファイアウォールについて尋ねたら *アクセスを許可する* をクリックします。
3. **アプリのように:** iPhone は *共有 → ホーム画面に追加*、Android は *アプリをインストール*。

進捗と残り時間の概要、⏱ プレイ時間・🏆 実績・🎁 Free Packages の開始/停止、検索付きリスト、ワンタップでの個別ゲーム操作、同時実行数、ログ、通知（ゲームが目標に到達、パッケージ追加、実行完了）が使えます。

- **外出先:** PC とスマホに [Tailscale](https://tailscale.com/) を入れ、*Tailscale* と表示されたアドレス（100.x.x.x）を使います。
- **セキュリティ:** 既定ではオフ。すべてのリクエストにペアリングコードが必要で、10 回間違えるとそのアドレスは 1 分間ロックされます。*新しいコード* ですべてのスマホが切断されます。実績はスマホで確認した後にのみ開始します。
- **暗号化（3.2.1 の新機能）:** 接続は PC が自分で作った証明書による HTTPS です。アプリは QR コードからそのフィンガープリントを確認するため、途中の誰も盗聴したり PC になりすましたりできません。*新しい証明書*: *しない*・*起動するたび*・*X 日/週ごと* – ペアリング済みのスマホは自動で引き継ぎます。ブラウザーは証明書ごとに一度警告します（自己署名）。これは正常です。
- **開発者向け:** 将来のネイティブアプリ用 API は [docs/REMOTE_API.md](../../REMOTE_API.md) に記載しています。

### 📱 Android と iPhone 用スマホアプリ（3.0.8 の新機能）

ブラウザーページの代わりに本物のアプリ – 同じ機能に加えて、QR スキャナー、複数の PC、バックグラウンド通知。両方のスマホで 1 つの Flutter コード（`mobile/`）。各リリースで PC 版と同じバージョン番号で提供されます。

- **Android:** リリースから `SteamIdleAutomation-vX.Y.Z-Android.apk` をダウンロードして開き、*不明なアプリのインストール* を一度許可します。更新は古いバージョンの上にインストールされます。
- **iPhone:** `SteamIdleAutomation-vX.Y.Z-iOS-unsigned.ipa` をダウンロードし、[Sideloadly](https://sideloadly.io/) と自分の Apple ID（無料）でインストールします。Apple はこうしたアプリを 7 日間動かせます。Sideloadly は PC で動いている間、自動で更新します。
- **ペアリング:** PC で *設定 → スマホリモコン* をオンにし、アプリで *PC を追加 → QR コードを読み取る* をタップします。

## 🤖 AIアシスタント（MCP） （3.5.3 の新機能）

リストをクリックして回る代わりにAIに聞きましょう：*「ライブラリはどこまで進んだ？」*、*「完了に近いゲーム10本は？」*、*「Free Packagesはなぜ一時停止中？」*、*「価格目標はどう動くの？」*――許可すれば *「プレイ時間を止めて」* も。

本プログラムは **MCP**（Model Context Protocol）を話します。Claude、ChatGPT/Codex、Gemini CLI、Cursor、VS Code、Windsurf、LM Studio など多くのアプリが理解するオープン標準です。すべてのAIに1つのインターフェース――個別の仕組みは不要です。

1. *設定 → AIアシスタント（MCP） → AIアシスタントを許可。*
2. **Claude Desktopに接続** をクリック――または **ほかのAIアプリ…** でアプリを選び、表示されたテキストをコピー。
3. AIアプリを完全に終了して再起動。こう聞きます：*「Steam Idle Automationの進み具合は？」*

- **常に（読み取りのみ）：** 3つのモードの状態と残り時間 · 大きなリスト（数千本のゲーム）を名前・状態・進捗・時間・未解除の実績で検索 · リストの統計 · ゲームを全リストから検索 · ログ（秘密情報は除去） · イベント（完了、目標到達、パッケージ追加） · 17言語のこのマニュアル。
- **「操作を許可」のときだけ：** プレイ時間・実績・Free Packagesの開始/停止 · ライブラリ再読み込み · 同時ゲーム数 · 1本のゲームの開始/停止。実績にはさらにチャットでのあなたの *はい* が必要です：AIは必ず先に確認します。
- **初期設定はオフ。** 操作は別の2つ目のスイッチです（一度確認します）。
- **127.0.0.1のみ** で待ち受け――ネットワークやインターネットからは届きません。
- Steam Web APIキー、ログインCookie、スマホのコードやその秘密は決して渡しません。ログ行はフィルタされます。
- 📖 [Wiki: AIアシスタント（MCP）](https://github.com/Rheinwolf/steam-idle-automation/wiki/ja-AI-Assistants) · [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md) · [Claude Skill](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-skill)


## ロードマップ

| バージョン | 内容 | 状態 |
|---|---|---|
| 0.1.0 | プロジェクトの骨組み、ライセンス、ドキュメント、翻訳 | ✅ |
| 0.2.0 | バックグラウンドワーカー（`ctypes` 経由の `steam_api64.dll`、複数の SDK バージョン、実績解除オプション） | ✅ |
| 0.3.0 | Tkinter GUI、ライブラリ読み込み、フィルター、キュー、進捗ファイル、`start.bat` | ✅ |
| 0.4.0 | ライブ概要付きのモダンなダークインターフェース：実行中のゲーム、残り時間、進捗バー | ✅ |
| 0.5.0 | 目標プレイ時間：各ゲームは目標を少し超えるまでだけ実行、短いものから順に | ✅ |
| 0.6.0 | 「実績のみ」モード：プレイ時間を稼がずに実績を解除 | ✅ |
| 0.7.0 | ライブラリ全体：無料ライセンス、インストール済みアプリ/ツール、独自 AppID、フィルター、全体の進捗 | ✅ |
| 0.8.0 | ローカル Steam ライブラリ全体（`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`）、`steam_api64.dll` 自動検出、ポータブル版・インストーラー版 `.exe` | ✅ |
| 0.9.0 | 実績ペース設定（上限と待機秒数）および選択可能な共有データフォルダ（`Documents\Steam Idle Automation`） | ✅ |
| 0.10.0 | 完全な実績オーバービュー（`解除済 / 合計`、進捗バー、未解除・完了ゲーム一覧、リアルタイム更新） | ✅ |
| 0.11.0 | 実績モード専用の同時実行ゲーム数設定（既定 1）、プレイ時間から独立 | ✅ |
| 0.12.0 | API キー任意化（設定不要のローカル Steam モード＋長所/短所比較、キーあり時はハイブリッド維持） | ✅ |
| 0.13.0 | 未インストールゲームの Steam 残骸自動クリーンアップ（空の `shadercache`・レジストリ）、UI ヒントとワンクリック Steam 再起動 | ✅ |
| 0.14.0 | **🎁 無料パッケージ & 自動パイプライン:** 詳細検索とフィルタ（全件 / デモ除外 / 実績あり / SteamDB インポート）→ 追加（バックグラウンド 50 件/時間ループ）→ 再読込 → 実績解除 → プレイ時間放置 | ✅ |
| 0.15.0 | **🎁 無料パッケージライブ一覧 & 実績数降順ソート:** 6 列ライブ表（理由・詳細付き）、`🏆 実績数が多い順`、CookieJar 修正、セッション確認と確実なクールダウン検出 | ✅ |
| 0.16.0 | **🎁 概要内への Free Packages 統合・設定整理・クールダウン自動チェック:** 概要内のコンパクト表示（`⏱` / `🏆` / `🎁`）、セッションとパイプラインを設定へ移動、60秒ごとの自動解除チェック＆先頭からの取りこぼしなし再試行 | ✅ |
| 0.17.0 | **共有 32 スロットプール・独立した開始/停止・`0 = オフ`/無制限モード＆全 Free Packages リアルタイム配信＋キャッシュ：** プレイ時間・実績・Free Packages を個別に開始/停止（`32/32` 警告付き）、Extras の旧実績チェックを削除、`x/50` 制限なしで全件を `free_cache.json` へライブ保存 | ✅ |
| 0.18.0 | **全3モードの学習型 ETA（`eta_stats.json`）：** プレイ時間・実績・Free Packages の残り時間と完了予定日時を表示（数時間〜数日の実測リズムを学習して精度が継続的に向上）＋ライブスキャン ETA | ✅ |
| 0.19.0 | **仮想化フルカタログテーブル（`VirtualTable`、66,000行超で60 FPS）：** 450行上限を撤廃し全 Free Packages を `#` 列・表示範囲付きでスクロール可能に＋ライブラリ表の仮想化と `packageinfo.vdf` キャッシュ | ✅ |
| 0.20.0 | **自動更新（開始時＆実行中）＋スタンバイモード：** 開始時に必ず最新化し、実行中（既定3分）や Free Packages 追加時にも自動更新して完了後は手動停止まで **⏸ スタンバイ** で待機 | ✅ |
| 0.21.0 | **100% 完走する Free Packages スキャナー：** ライブカウントダウン付き `HTTP 429` 自動待機・適応ペーシングおよび `5xx`／`IncompleteRead`／途中空ページの自動リトライで 10,000〜66,000+ 件を中断せず完走 | ✅ |
| 0.22.0 | **行ハイライト＋ダブルクリックで Steam 表示・ワーカー UTF-8 修正・100 % 取得：** クリックで行全体強調、ダブルクリックで Steam ページを開く；`cp1252` クラッシュ修正；重複のない決定的 `Released_DESC` スキャン＋非ブロッキング期限切れ警告 | ✅ |
| 0.23.0 | **内蔵 Steam ミニブラウザログイン＆24時間自動更新（`steam_login.py`）：** `🌐 Steam Login` で F12 不要の自動クッキー取得・検証＋バックグラウンド24時間自動更新 | ✅ |
| 0.23.1 | **ミニブラウザ Windows 11 Edge 修正：** 互換レイヤー再起動による早期キャンセル（`--edge-skip-compat-layer-relaunch`）を修正、CDP 監視と `Browser.close` クリーン終了、Steam ストアホームへ遷移 | ✅ |
| 0.24.0 | **設定可能な連続デバッグログ (`debug_log.py`):** 3段階（**オフ**／**重要のみ**／**すべて**・`worker --debug`・HTTP/CDP/プール/例外含む）、再起動ごとに空行を挟んで追記する `steam_idle.log`、機密自動マスク、**📜 ログ**ツールバー | ✅ |
| 0.25.0 | **クールダウン安全な3回拒否自動スキップ＆クリック可能な「スキップ ↗」詳細一覧：** 地域制限等で3回個別拒否されたパッケージを自動スキップ（プローブ自動ローテーション）、理由を `claimed_free.json` に保存し、**追加済み**下の **`X スキップ ↗`** からフィルタ・検索・Steamリンク・**↻ 再試行**が可能 | ✅ |
| 0.25.1 | **常時表示・大きく見やすいスクロールバー：** 25,000〜100,000+件でも最小高さ10%（`virtual_table.py`）、幅約19pxの高コントラスト常時表示デザイン＆**📜 ログ**タブの自動非表示解消 | ✅ |
| 0.26.0 | **右クリック手動スキップメニュー：** **🎁 Free Packages** の行を右クリックしてスキップ／解除・Steamページ・IDコピーが可能。クールダウン中も即時反映され **`X スキップ ↗`** に **👤 手動スキップ** として表示 | ✅ |
| 0.26.1 | **3件以上連続ブロック対策の全リストランダム検証：** 3回連続 `HTTP 500` 後のクールダウン判定前に全リストから最大2件の新規ランダムパッケージを検証（10件以上連続ブロックでも停滞せず、クールダウンプローブもランダム化） | ✅ |
| 1.0.0 | 仕上げと完全なマニュアル | ✅ |

## コミュニティ

[行動規範](CODE_OF_CONDUCT.md) · [貢献ガイド](CONTRIBUTING.md) · [セキュリティポリシー](SECURITY.md) · [アクセシビリティ](ACCESSIBILITY.md) · [サポート](SUPPORT.md) · [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/ja-Home)

## 免責事項

このプロジェクトは**ご自身の** Steam アカウントでの使用のみを目的としています。放置によるプレイ時間の加算や実績の解除は、Steam 利用規約の趣旨や個々のゲームのルールに反する場合があります。アンチチート保護のあるゲームでは絶対に使用しないでください。自己責任でご利用ください。このプロジェクトは Valve Corporation とは無関係です。Steam および Steam ロゴは Valve Corporation の商標です。

## ライセンス

[MIT](../../../LICENSE) – 法的拘束力を持つのは英語のライセンス文のみです。
