# インストールと初回起動

## 1. ダウンロード
[最新リリース](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)を開き、ファイルを 1 つ選びます：
- **Windows:** `…-Flutter-Dart-Setup.exe`（おすすめ）、`…-Python-Tkinter-Setup.exe`、または両方入る `…-Combo-Setup.exe`。ポータブル版（`…-Portable.exe`）はインストール不要です。
- **macOS（Apple Silicon）:** `…-macos-arm64.dmg` – 初回は右クリック → **開く**。
- **Linux / Steam Deck:** `.deb`、`.tar.gz`、または `-Portable.AppImage`（実行可能にしてからダブルクリック）。
- **スマホ:** `…-Android.apk` または `…-iOS-unsigned.ipa`（Sideloadly でインストール）。

## 2. 起動
1. Steam を起動してログインします。
2. Steam Idle Automation を起動します。ライブラリは自動で読み込まれます – API キーは不要です。
3. *任意:* 正確なクラウドのプレイ時間のために、**設定**で無料の Steam Web API キーと SteamID64 を入力します。キーは決して共有しないでください。

## 3. 最初の実行
1. **Test (2 min)** をクリック：Steam にテスト用ゲームが起動中と表示されるはずです。
2. **プレイ時間**か**実績**を選び、**開始**をクリックします。
3. プログラムはいつでも閉じられます。次に起動すると続きから再開します。

## スマホリモコン
PC で **設定 → スマホリモコン** をオンにし、アプリかカメラで QR コードを読み取ります（同じ Wi-Fi）。外出先では Tailscale を使います。

設定と進行状況は `ドキュメント/Steam Idle Automation` に保存されます。
