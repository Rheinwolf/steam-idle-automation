# データとプライバシー

## データはどこ？

初期設定では **`ドキュメント/Steam Idle Automation`** ――すべてのバージョンで共有されます。*設定 → データフォルダー* で次に切り替えられます：プログラムの隣（ポータブル）、システムのアプリデータフォルダー、または任意のフォルダー。既存のファイルはコピーされ、何も削除されません。

## ファイル

| ファイル | 内容 |
|---|---|
| `config.json` | すべての設定 |
| `done.json` / `achievements_done.json` | 完了したゲーム（停止して続きから再開するため） |
| `claimed_free.json` | 受け取った/飛ばした無料パッケージ、アクティベーションカウンター |
| `free_cache.json`、`appdetails_cache.json`、`license_kinds_cache.json`、`store_tags_cache.json`、`prices_cache.json` | Steam ストアデータのキャッシュ。`free_cache.json` と `appdetails_cache.json` は 1 行に 1 件の読みやすい形式で保存(0.9.5) |
| `steam_catalog.json` (1.1.9) | すべてのキャッシュ（専用フォルダー、既定 `<データフォルダー>\cache`、設定で変更可）。1.1.9 で追加: `steam_catalog.json` = Steam の全アプリとその実績数 |
| `steam_cache.db` (1.3.1) | キャッシュフォルダー内の 1 つの SQLite ファイルにすべてのキャッシュ（カタログ、プロフィール確認、Free Packages 検索、ストア詳細、価格、タグ、ライセンス種別）。上の JSON キャッシュは一度だけ取り込まれ、その後削除されます。*設定 → キャッシュ管理*: 更新、削除、JSON 書き出し、メモリのみ |
| `store_pictures.db` (2.1.4) | ゲーム画像 (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | ゲーム一覧, Steamファミリー, ウィッシュリスト, インベントリ, マーケット価格, トレードボットの在庫, MODの最新バージョン |
| `ping_history` / `steam_cache.db` (2.3.3) | Ping の履歴. スマホと PC が互いに応答するまでの時間です。スマホアプリに表示されます。ここにしかないため、「更新」しても何も変わらず、削除すると元に戻せません。 |
| `net_history` / `steam_cache.db` (2.8.5) | インターネットの切断：開始、終了、長さ、Steam との照合結果。ここにしかないため、削除すると元に戻せません。 |
| `store_pictures.db` (1.7.4) | Steamストア全体の画像（オンにした場合のみ） |
| `family.json` (1.6.9) | Steam ファミリー：メンバー、共有ゲーム、最後に遊んだ日時 |
| `changelog_cache` / `steam_cache.db` (2.1.3) | 変更履歴, GitHub から読み込み |
| `steam_packages` / `steam_cache.db` (2.1.9) | パッケージカタログ: Steam のすべてのパッケージ：名前、価格、内容（ストア外も含む）。更新は価格と変更を問い合わせるだけで、何も削除しません。 |
| `price_history` / `steam_cache.db` (2.3.8) | 価格の推移: アイテムの以前の値段とインベントリの価値。更新すると古いものとして印が付き、次に見るとき Steam にもう一度聞きます。何も失われません。 |
| `inventory_log` / `steam_cache.db` (2.4.0) | インベントリの履歴: 各アイテムをいつ、いくつ持っていたかと、その価格。ここにしかないため、「更新」では何も変わらず、削除すると元に戻せません。 |
| `market_catalog` / `steam_cache.db` (2.3.8) | Steam マーケット: Steam マーケットのすべてのアイテムと価格、出品数。更新するとマーケットをもう一度たどり、何も削除しません。 |
| `market_history.db` (2.4.4) | マーケットの価格履歴: Steamマーケットの各アイテムの過去の価格。専用のファイル（market_history.db）にあります。更新すると足りないものを続けて読み込みます。 |
| `card_swaps` / `steam_cache.db` (2.6.5) | フレンドリストと、比べた人のトレーディングカード。 |
| `market_watch.json` (2.6.1) | ウォッチリスト / 価格アラーム |
| `own_games.json` (1.7.2) | 直近数分間の自分のゲーム（次のプログラムが別の端末と間違えないように） |
| `eta_stats.json` | 時間推定が学習した内容 |
| `window_python.json` | 前回のウィンドウの場所（モニター、位置、サイズ、最大化/全画面） |
| `first_seen.json` | ゲームが初めて現れた日時（返金保護） |
| `own_prices.json` | 自分で決めた価格（1 時間あたり価格の目標） |
| `own_times.json` (1.6.4) | 自分で入力したクリア時間 |
| `rank_hunter.json` (1.9.5) | 測定した総プレイ時間と Steam Ladder の最後の回答; 確認ごとの順位 (2.9.2) |
| `free_watch.json`、`wishlist_alerts.json` | ウォッチャーとセールアラームの記録 |
| `release_calendar.json` (2.8.1) | 発売カレンダーの日付、通知済みの内容、通知を止めたゲーム |
| `free_live.json` (1.8.4) | ライブで見つけたものと未発売の無料パッケージ（Steam の変更リスト） |
| `phone_push.json` (1.8.8) | 送信待ちのプッシュ通知、今日の件数、オフラインアラームの時刻 |
| `morning_report.json` (1.9.6) | おはようレポート用のライブラリの記録と、前回のレポート |
| `messenger.json`, `messenger_post.json` (2.5.8) | メッセンジャー: このPCの鍵とチャット（暗号化）、受け取りを待つ封印済みの手紙 |
| `rgb_restore.json` (2.0.9) | 元に戻すための以前のPC照明。プログラムが制御している間だけ存在します |
| `steam_login_profile/phone_login.json` (2.0.3) | スマホで Steam にサインイン： このサインインを暗号化して保存し、自動で更新する |
| `keys_redeemed.json` | 登録したキー、**マスク済み** |
| `remote_tls_cert.pem`、`remote_tls_key.pem`、`remote_tls.json` | スマホリモコンの証明書 |
| `steam_idle.log`（＋分割ファイル） | ログファイル |
| `self_destruct_….log` (2.6.6) | 自爆モード：クラッシュログ、1回につき1つ |
| `self_destruct_backup/` (2.6.6) | 自爆モード：直近3回の開始前の設定、リスト、データベースのコピー |
| `accounts/` (1.5.9) | 使用していないアカウントのリストと設定。アカウントごとに 1 フォルダー、秘密情報は暗号化。`steam_backup/` には Steam の設定のバックアップが入ります。移行パッケージに含まれるログイン情報は使用中のアカウントの分だけです |
| `version_backups/`, `version_back_*.json` (2.2.0) | 以前のバージョンに戻す: 以前のバージョンに戻す前に設定とリストをコピー |
| `screenshots/` (1.6.3) | 削除したスクリーンショットのバックアップ (`shots_backup_dir` でフォルダーを変更)。ワークショップのアイテム名はアカウントを使わずに Steam に問い合わせ、キャッシュします |
| `control_….json` (1.5.5) | コマンドラインが動作中のプログラムを見つけるための情報（ポートと使い捨てキー。本人だけが読め、終了時に削除） |
| `savegames/`、`collections_backup/` | バックアップ |
| `location.json`（ユーザーごと） | どのデータフォルダーが有効か |

## 読みやすく並び替えられたファイル (1.1.7)

すべての JSON ファイルは 1 行に 1 項目の読みやすい形式で、A→Z、0→∞ の順に並べて保存されます（AppID は数値順: 9、10、100）。新しい項目、たとえば新しく確認したゲームは、末尾ではなく正しい位置に入ります。順序に意味がある一覧（コレクションのルール、検索結果、時系列）は順序を保ちます。ログファイルは変更されません。

## 安全な保存と復旧 (1.0.2)

- 各ファイルはまず一意の名前の一時ファイルに書き込まれ、検証されてから入れ替えられます。クラッシュ、停電、ディスク容量不足があっても、以前のバージョンはそのまま残ります。
- 保存のたびに、直前の正常なバージョンが `<ファイル>.bak` として残ります（ファイルごとに 1 つ）。起動時にファイルが壊れていた場合は `.bak` から自動で復元し、壊れたファイルを `<ファイル>.corrupt` として残し、その旨をお知らせします。
- 保存に失敗した場合（ディスク容量不足、書き込み権限なし）は、はっきりとしたメッセージが表示されます。保存済みと表示されることはありません。

## 何がどこへ送られるか

- プログラムが通信するのは **Steam**（ストア、コミュニティ、Web API）と――使う場合のみ――IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder と GitHub（更新確認）**だけ**です。
- アップデートでプッシュを選んだ場合（1.8.5）は ntfy.sh とも通信します。相手に見えるのは IP アドレスとプログラムのバージョンで、それ以外はプログラムから送られません。
- テレメトリーなし、私たちのアカウントなし、クラウドなし。
- スマホリモコン：スマホ ↔ PC を直接、暗号化。
- 外出先のスマホリモコン（2.1.6、用意した場合のみ）: 封をしたメッセージが自分の Cloudflare アカウントを通ります。Cloudflare に見えるのはインターネットアドレス、時刻、サイズで、内容は見えません。
- インターネットと IP アドレス (2.8.5): この PC がどのアドレスから来ているかを Cloudflare に尋ねます。PC やスマホで一覧を見ているときだけです。ほかには何も送信しません。
- 通知 – スマホアプリから直接 (2.3.7): 通知は任意です。アプリが自分でPCに新着を確認します。Appleのプッシュ鍵をご自分のCloudflare郵便受けに入れた場合に限り、その郵便受けがこのiPhoneのプッシュ用アドレスを保存し、Appleがゲーム名を含まない短い一般的なメッセージを届けます。別アプリntfyは別の方法で、その規約に従います。
- メッセンジャー (2.5.8): メッセージは送信側の端末で封をされ、受信側でだけ開きます（X25519 と AES-256 による HPKE、Ed25519 で署名）。Cloudflare にも、スマホ同士の間にいる PC にも読めません。 PC には、誰が誰にいつ、おおよそどれだけ書いたかが見えます。Cloudflare には何かが通ったことしか見えません。
- メッセンジャー (2.9.5): 同じ設定にすると、参加している端末どうしが設定を伝え合います。設定はメッセージと同じように封印されます。その端末自体で同意しない限り、参加することはありません。ただし参加した端末は、古いメッセージをいつ削除するかなど、ほかの端末の設定も変えられます。
- Discord、Telegram、Home Assistant、自分のアドレスへの通知（2.6.0、設定した場合のみ）：メッセージは PC から直接送られます。Discord と Telegram は内容を読むことができ、IP アドレスも見えます。ゲーム名は省けます。
- Epic、GOG、Prime Gaming の無料ゲーム（2.6.4、オフにできます）：アプリは Epic、GOG、Amazon の公開ページを、サインインも Cookie もなしで読みます。ストアには IP アドレスが見え、Epic と GOG には国を表す 2 文字も送られます。
- Steam Replay（2.6.8、オフにできます）：年間まとめを開くと、アプリは Steam へのログインまたは Web API キーを使って Replay を Steam に問い合わせます。送信先は Steam だけで、応答の内容は保存しません。

## 秘密情報

- **Steam パスワード:** 一切不要で、保存もされません。
- **その他すべての秘密情報**（API キー、スマホのペアリング、AI キー、IsThereAnyDeal/SteamGridDB キー、記憶した Steam ログイン）: `config.json` に AES-256-GCM で暗号化して保存（`sia1:…`）。マスターキーはシステムの金庫（Windows DPAPI、macOS キーチェーン、Linux Secret Service）に、金庫がない場合は自分だけが読めるキーファイル（`master_key.json`）にあります。ログはキー・Cookie・コードを自動で隠します。
- **新しい PC やアカウント（1.3.6）:** *設定 → 暗号化と引っ越し → 引っ越しパッケージを作成* でパスワードを選び、データフォルダーとパッケージをコピーし、新しい PC で *引っ越しパッケージをインポート* します。
- `config.json` や設定のスクリーンショットを共有しないでください。

## すべて削除する

プログラムをアンインストールし、`Documents/Steam Idle Automation` とマスターキーのフォルダーを削除します: Windows `%LOCALAPPDATA%\SteamIdleAutomation`、macOS `~/Library/Application Support/SteamIdleAutomation`（とキーチェーン項目 `SteamIdleAutomation`）、Linux `~/.config/SteamIdleAutomation`。

## steam_cache.db の中を見る (1.3.1)

`steam_cache.db` は普通の SQLite ファイルなので、どの SQLite ビューアーでも開けます。無料の [DB Browser for SQLite](https://sqlitebrowser.org) がおすすめです:

1. DB Browser for SQLite をインストールし、*ファイル → 読み取り専用でデータベースを開く…* を選び、キャッシュフォルダーの `steam_cache.db` を開きます（*設定 → キャッシュフォルダー → 開く*）。読み取り専用ならアプリ実行中でも安全です。
2. *データ閲覧* タブの `docs` テーブル: `doc` はキャッシュ名（例: `steam_catalog`）、`key` は項目（多くは AppID）、`value` は JSON の中身です。列の上のフィルター行に入力して検索します（例: `doc` に `steam_catalog`、`key` に `620`）。
3. `doc_info` テーブルは各キャッシュの最終更新時刻、`meta` テーブルは形式のバージョンと各キャッシュの最終更新時刻を示します。
4. *SQL 実行* タブで質問できます。例: `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`
5. 普通のファイルがよければ、*設定 → キャッシュ管理 → JSON で書き出し* が選んだキャッシュを `<キャッシュフォルダー>\export\<キャッシュ>.json` に書き出します。アプリ実行中はデータベースを編集しないでください。
