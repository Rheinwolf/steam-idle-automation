# FAQ とトラブルシューティング

## 質問

**BAN されることはある？**
アイドルは Steam から見ると、バックグラウンドで動くゲームと同じです。Valve の VAC はマルチプレイでのチート対策です――そのためアンチチートのゲームは初期設定で除外されています。実績の解除は個々のゲームのルールに反する場合があります。自分のアカウントでのみ、自己責任で使ってください。

**ゲームをインストールしている必要はある？**
いいえ。役に立つのはインストール済みのゲーム *1 本* だけで、その `steam_api64.dll` を借りるためです――3.1.7 以降はそれすら不要です（Steam 自身の `steamclient64.dll`）。

**その間、普通に遊べる？**
はい。3.1.6 以降、自分でプレイしている間はアイドルが一時停止します。フレンドにはアイドル中のゲームが「プレイ中」と表示されることがあります。

**なぜ 30 本で、それ以上じゃないの？**
Steam はアカウントごとに同時 32 本まで。30 本ならあなたの分の余裕が残ります。

**PC はつけっぱなしにする必要がある？**
はい、プレイ時間はプログラムが動いている間だけ数えられます。いつ止めても再開しても大丈夫――進捗は保存されます。

**Python と Flutter どっち？**
機能は同じです。Flutter の方がモダンな見た目（Windows のみ）、Python は macOS と Linux でも動きます。設定は共有なので切り替えられます。

**閉じたらプログラムはどこへ行ったの？**
*ウィンドウの X ボタン：時計の横で動作を続ける* の場合、アイドルを続け、タスクバー右下の通知領域に小さなアイコンとして残ります（^ 矢印の中かもしれません）。クリックで概要、メニューからウィンドウを開くか *終了*。*設定 → その他* で変更できます。

**バグ / セキュリティ問題を見つけた。**
バグ：[issue](https://github.com/Rheinwolf/steam-idle-automation/issues/new/choose) を作ってください。セキュリティ問題は非公開で報告してください。[セキュリティポリシー](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/ja/SECURITY.md)を参照。

**Claude、ChatGPTなどのAIに状況を聞けますか？**
はい：*設定 → AIアシスタント（MCP）*、[AIアシスタント](ja-AI-Assistants) を参照。

## 問題

| 問題 | 解決策 |
|---|---|
| テストで Steam に何も表示されない | Steam は起動してログイン済み？同じ Windows ユーザー？📜 ログ タブを見てください。 |
| 「Steam init failed」（終了コード 3） | Steam が起動していないか、このゲームが拒否している（一部のゲーム）。飛ばされます。 |
| 「DLL の問題」（終了コード 2） | Steam の `steamclient64.dll` が見つからない → 設定で Steam フォルダーを確認するか、`steam_library` を `game` にして小さな Steam ゲームを何か 1 本インストール。 |
| 全部ではなく約 600 本しか出ない | 2.8.1 以降に更新（Steam の新しい appinfo シャード）。完全な精度には API キーを追加。 |
| プレイ時間が多すぎるように見える | 表示だけの問題――3.2.3 で修正済み。Steam 自身の数値が正しいです。 |
| Free Packages：「rate limited」 | Steam の上限（約 90 分で 30）。プログラムが自動で待ちます。 |
| Free Packages：HTTP 403 | パッケージがあなたのアカウント/地域でブロックされています。飛ばされます。*すべて*失敗する場合：再ログイン。 |
| ログインウィンドウがすぐ閉じる | Edge/Chrome の更新。もう一度試すか、別のブラウザーで。 |
| スマホが接続できない | 同じ Wi-Fi？ファイアウォールは許可した？リモコンはオン？正しいアドレス（127.0.0.1 ではない）？外出先：Tailscale。 |
| ブラウザーが証明書について警告する | 想定どおり（自作の証明書）。1 回続行してください。 |
| Defender / SmartScreen / ウイルス対策が警告する（「Trojan」「Wacatac」） | 誤検知です。プログラムはコード署名されておらず、PyInstaller でパックされています。公式の Releases ページからのみダウンロードし、表示された SHA-256 と照合してください。その後 Windows セキュリティで *許可* し、[microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) で報告してください（*Incorrectly detected*）。 |
| macOS：「アプリが壊れている」 | `xattr -cr /Applications/SteamIdleAutomation.app` |

## ログ

📜 ログ タブ → *ログファイルを開く*。すべての手順を見るにはレベルを *すべて*（`debug_log_level: all`）に。秘密情報は自動で隠されるので、ログの抜粋を [issue](https://github.com/Rheinwolf/steam-idle-automation/issues) で共有できます。
