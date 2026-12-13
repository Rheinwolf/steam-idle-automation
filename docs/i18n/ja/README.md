# Steam Idle Automation

> 🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · **日本語** · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md)

> ℹ️ これは翻訳です。英語版が正式なものとなります。

**ご自身の** Steam ライブラリを順番に処理し、実際にゲームを起動することなく、各ゲームのプレイ時間を Steam にカウントさせる、GUI 付きの小さな Windows ツール（Python + Tkinter）です。

> ⚠️ **ステータス：ベータ（v0.9.0）。** Windows 実行ファイル（インストーラー・ポータブル `.exe`）、ローカルライブラリ全体の読み込み、実績ペース設定、共有データフォルダ `Documents\Steam Idle Automation` が完成しました。仕上げと完全なマニュアルは v1.0.0 で追加予定です。[ロードマップ](#ロードマップ)をご覧ください。

## できるようになること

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

## インストール（手順）

1. **ダウンロード：** プロジェクトページで緑の **Code** ボタン → **Download ZIP** をクリックするか、[Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) から最新の ZIP をダウンロードし、任意のフォルダーに展開します。
2. **`steam_api64.dll` の入手：** Steam ライブラリフォルダー（例：`C:\Program Files (x86)\Steam\steamapps\common`）を開き、インストール済みの任意のゲームフォルダーで `steam_api64.dll` を探して、ツールのフォルダー（`start.bat` と同じ場所）に**コピー**します。
3. **API キーの取得：** <https://steamcommunity.com/dev/apikey> を開いてログインし、ドメイン名に `localhost` と入力、規約に同意して **登録** をクリックします。キーは秘密にしてください。
4. **SteamID64 の確認：** Steam クライアントで右上の自分の名前 → **アカウント詳細** をクリックします。`7656119…` で始まる 17 桁の数字が SteamID64 です。
5. **起動：** `start.bat` をダブルクリックします。API キーと SteamID64 を入力し、**Test (2 min)** で Steam がゲームを実行中と表示するか確認し、次に **Show list** で処理されるゲームと所要時間を確認して、最後に **Start** をクリックします。ウィンドウはいつでも閉じられます。実行中のゲームは正しく終了し、次回の起動時には中断したところから再開します。インターフェースなしで手早く試したい場合は、引き続き `test_worker.bat` を使えます。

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
| 1.0.0 | 仕上げと完全なマニュアル | ⏳ |

## 免責事項

このプロジェクトは**ご自身の** Steam アカウントでの使用のみを目的としています。放置によるプレイ時間の加算や実績の解除は、Steam 利用規約の趣旨や個々のゲームのルールに反する場合があります。アンチチート保護のあるゲームでは絶対に使用しないでください。自己責任でご利用ください。このプロジェクトは Valve Corporation とは無関係です。Steam および Steam ロゴは Valve Corporation の商標です。

## ライセンス

[MIT](../../../LICENSE) – 法的拘束力を持つのは英語のライセンス文のみです。
