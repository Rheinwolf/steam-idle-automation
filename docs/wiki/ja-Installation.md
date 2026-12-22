# インストール

## 1. 正しいファイルを選ぶ

[Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) を開き、お使いのシステム用のファイルをダウンロードします（`X.Y.Z` はバージョン）：

| システム | ファイル | 内容 |
|---|---|---|
| Windows – 両方のプログラム | `SteamIdleAutomation-vX.Y.Z-Windows-Setup.exe` | 両プログラム・両アーキテクチャ (x64/ARM64) 用のアニメーション付きインストーラー 1 つ、必要なものにチェック |
| Linux – 両プログラム | `…-Linux-Setup.run` | 両プログラム用の 1 つの Setup：`sh <ファイル>`、Python・Flutter・両方を選択、新規インストールか更新かを表示；アニメーション付き、x86_64/ARM64 を自動選択 |
| macOS – 両プログラム | `…-macOS-Setup.dmg` | 両アプリを 1 つのディスクイメージに：必要なものを*アプリケーション*へドラッグ |
| Windows – Flutter | `…-Flutter-Dart-Setup.exe` / `…-Flutter-Dart-Portable.exe` | インストーラー / インストール不要の 1 ファイル |
| Windows – Python | `…-Python-Tkinter-Setup.exe` / `…-Python-Tkinter-Portable.exe` | インストーラー / インストール不要の 1 ファイル |
| Windows ARM64（例: Snapdragon） | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` | ウィンドウはネイティブ ARM64、Steam 部分は Windows の x64 エミュレーションで動作 |
| macOS (Apple Silicon) | `…-Python-Tkinter-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` | *アプリケーション*へドラッグ / 解凍して起動 |
| Linux x86_64 / Steam Deck | `…-linux-amd64.deb`、`…-linux-x86_64.tar.gz`、`…-linux-x86_64-Portable.AppImage` | パッケージ / `install.sh` 付きアーカイブ / 1 ファイル |
| Linux arm64 | 同じものの `arm64` 版 | |
| Android | `…-Android.apk` | スマホアプリ、[スマホリモコン](ja-Phone-Remote)を参照 |
| iPhone | `…-iOS-unsigned.ipa` | Sideloadly でインストール |
| ソースコード | `steam-idle-automation-….zip` | `start.bat` / `./start.sh` で起動 |

**Setup と Portable どっち？** Setup = 普通のプログラムと同じようにインストールされ、スタートメニュー項目とアンインストーラーが付きます。Portable = どこにでも（USB メモリにも）置ける 1 ファイル。削除すれば消えます。

## 2. インストール

- **Windows Setup：** ダブルクリックし、Windows の確認（UAC）を承認して、*完了*まで*次へ*をクリックします。後で新しい Setup を実行すると、そのまま更新されます。ライセンスとフォルダーのページは省略され、*デスクトップのショートカットを残す* だけが表示されます（今ショートカットがデスクトップにあればチェック済み。外すと削除）。プログラムが実行中なら、Setup はまず尋ねてから終了させます（穏やかに、6 秒後は強制的に）。
- **Windows セットアップ（アニメーション）：** `…-Windows-Setup.exe` はプログラムごとに新規インストールか更新かを表示し、実行中のプログラムを先に終了して、ファイル一覧をライブ表示しながらコピーします。アニメーションを起動できない場合（または `/VERYSILENT`）は従来のウィザードが動きます。表のその他のファイル（個別セットアップ、ポータブル、macOS、Linux）はすべてリリースページの `…-All-Files.zip` に入っています。
- **見やすくなったリリースページ (3.9.4):** プラットフォームごとに 1 行で、Setup と Portable の枠が並びます。新しく、両方のプログラムが入った `…-Portable.zip` をプラットフォームごとに用意しました。Mac と iPhone のファイルはリリース後に追加されます。
- **Linux Setup（.run）：** `sh SteamIdleAutomation-vX.Y.Z-Linux-Setup.run`。4.0.3 からは x86_64 と ARM64 で 1 つのファイルになり、Windows と同じアニメーション付きウィンドウが開きます。デスクトップがない場合やウィンドウを開けない場合は、簡単なメニューが尋ねます（`--classic` で常にこのメニュー）。各プログラムの新規インストール／更新を表示し、どれを入れるか尋ね（ウィンドウまたはテキストメニュー）、起動中のプログラムを先に閉じてホームフォルダーにインストールします（`sudo` 不要）。質問なし：`--yes --all`（または `--python` / `--flutter`）。
- **Windows Portable:** `.exe` をダブルクリック。SmartScreen が警告することがあります（「不明な発行元」）――*詳細情報 → 実行*。
- **macOS:** `.dmg` を開き、アプリを*アプリケーション*へドラッグ。初回起動：右クリック → **開く**（Apple の署名がないため）。またはターミナルで：`xattr -cr /Applications/SteamIdleAutomation.app`。
- **Linux .deb:** `sudo apt install ./SteamIdleAutomation-….deb`
- **Linux .tar.gz:** 展開して `./install.sh`（`sudo` 不要）。
- **Linux AppImage:** ファイルに `chmod +x`（または*プロパティ → 実行を許可*）してダブルクリック。

## 3. ほかに必要なもの

- 起動してログイン済みの **Steam クライアント**（アイドルと実績用）。
- 任意：正確なクラウドのプレイ時間のための **Steam Web API キー**――[はじめに](ja-Getting-Started)を参照。
- プログラムは Steam 自身の `steamclient64.dll`（`steamclient.so` / `steamclient.dylib`）を**自動的に**使います。ゲームをインストールしておく必要はありません。ゲームの `steam_api64.dll` は設定内のデバッグ用オプションにすぎません。

## アップデート

各プログラムは起動時に新しいリリースを確認します（オフにできます：`check_updates`）。まず両プログラム共通の変更、次に自分の変更を表示し、自分のファイルだけをダウンロードします。

**3.6.8 以降 – インストーラーなしで数秒で更新:** 見つかった更新はバックグラウンドでダウンロードされます（`…-Update.zip`、設定 `update_auto_download`）。その後 **⟳ Update now** が表示され、ワンクリックでプログラムファイルを入れ替えて数秒でアプリを再起動します。実行中のプレイ時間・実績のゲームは止まらず、新しいバージョンが引き継ぎます。ポータブル版は最初の更新で隣の `Steam Idle Automation (Python)` / `(Flutter)` フォルダーに移ります。

**3.9.3 以降 – すべてのユーザー向けにインストールした場合（Program Files）も:** Windows がプログラムによる変更を許可するか 1 回だけ確認します。*はい*の後は同じように、Setup なしでゲームを続けたまま更新されます。データをプログラムのすぐ隣に置くコピーと、ソースから実行するコピーは引き続き Setup またはダウンロードページを使います。

**4.1.4 – 変更履歴をすべて読める更新ウィンドウ:** 空の更新はもうありません： 新しいリリースは、Windows 用ファイルより 10〜30 分早く GitHub に現れます。その間、プログラムはダウンロードページしか案内できませんでした。今後は最新の完成版を選び、さらに新しい版が作成中であることを知らせ、自動で再確認します。 全バージョンを載せた大きなウィンドウ： お使いの版より後のものを先に、その下に古い版を表示し、検索もできます。更新がなくても開けます（設定の「変更履歴」）。 あなたの言語で： GitHub にある翻訳済みの変更履歴を使い、翻訳がない部分は英語になります。キャッシュフォルダーに保存され、オフラインでも読めます。

## アンインストール

Windows：*設定 → アプリ → Steam Idle Automation (…) → アンインストール*。`ドキュメント/Steam Idle Automation` の設定と進捗は残ります。すべて消したい場合はそのフォルダーを手動で削除してください。
