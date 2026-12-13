# 変更履歴

> 🌍 [English](../../../CHANGELOG.md) · 日本語

このプロジェクトの主な変更はすべてこのファイルに記録されます。形式は [Keep a Changelog](https://keepachangelog.com/ja/1.1.0/) に従い、[セマンティック バージョニング](https://semver.org/lang/ja/) を採用しています。

## [0.3.0] – 2026-12-13

### 追加
- GUI（`start.bat`）：API キー（非表示）、SteamID64、1 ゲームあたりの時間、同時実行数、プレイ時間の上限、除外リスト、実績、言語の各欄。テスト、リスト表示、開始、停止、完了リストのリセットの各ボタン。ライブログとステータス行。
- `IPlayerService/GetOwnedGames` によるライブラリ読み込み（プレイ済みの基本プレイ無料ゲームを含む）。キーの誤りや非公開プロフィールの場合はわかりやすいメッセージを表示。
- 最大 32 本を同時実行するキュー。完了済み・除外・長時間プレイ済みのゲームはスキップ。進捗は `done.json`、設定は `config.json` に保存。
- リスト表示での推定合計時間。
- 停止時およびウィンドウを閉じたときにすべてのゲームを正しく終了。
- ログファイル `steam_idle.log`（GUI）と `test_worker.log`（テストスクリプト）。

## [0.2.0] – 2026-12-13

### 追加
- バックグラウンドワーカー `steam_idle.worker`：`steam_api64.dll`（ctypes）経由でゲームの AppID により Steam に登録し、指定時間動作した後に正しく終了します。
- 複数の SDK バージョンに対応（`SteamAPI_InitFlat`、`SteamAPI_Init`、`SteamInternal_SteamAPI_Init`、ISteamUserStats v010〜v013 と旧アクセサー、任意の `RequestCurrentStats`）。
- 全実績の解除をオプションで実行（`--achievements`、既定ではオフ）。
- 停止ファイル、親プロセスの監視、Ctrl+C による停止。
- `test_worker.bat`：AppID 480（Spacewar）で 2 分間のダブルクリックテスト。
- 模擬 Steam ライブラリを使った自動テストとテスト用ワークフロー。

## [0.1.1] – 2026-12-13

### 修正
- `actions/checkout` が SHA-256 リポジトリに対応していないため、リリースワークフローは git で直接コードを取得するようになりました。

## [0.1.0] – 2026-12-13

### 追加
- プロジェクトの骨組み：README、MIT ライセンス、`.gitignore`、変更履歴。
- リリースとパッケージの自動ワークフロー（GitHub Actions）。
- インストールガイドとロードマップ。
- README と変更履歴の 16 言語への翻訳（`docs/i18n/`）。
