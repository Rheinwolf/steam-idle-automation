# データとプライバシー

## データはどこ？

初期設定では **`ドキュメント/Steam Idle Automation`** ――両プログラムとすべてのバージョンで共有されます。*設定 → データフォルダー* で次に切り替えられます：プログラムの隣（ポータブル）、システムのアプリデータフォルダー、または任意のフォルダー。既存のファイルはコピーされ、何も削除されません。

## ファイル

| ファイル | 内容 |
|---|---|
| `config.json` | すべての設定 |
| `done.json` / `achievements_done.json` | 完了したゲーム（停止して続きから再開するため） |
| `claimed_free.json` | 受け取った/飛ばした無料パッケージ、アクティベーションカウンター |
| `free_cache.json`、`appdetails_cache.json`、`license_kinds_cache.json`、`store_tags_cache.json`、`prices_cache.json` | Steam ストアデータのキャッシュ。`free_cache.json` と `appdetails_cache.json` は 1 行に 1 件の読みやすい形式で保存(3.3.8) |
| `eta_stats.json` | 時間推定が学習した内容 |
| `first_seen.json` | ゲームが初めて現れた日時（返金保護） |
| `own_prices.json` | 自分で決めた価格（1 時間あたり価格の目標） |
| `free_watch.json`、`wishlist_alerts.json` | ウォッチャーとセールアラームの記録 |
| `keys_redeemed.json` | 登録したキー、**マスク済み** |
| `remote_tls_cert.pem`、`remote_tls_key.pem`、`remote_tls.json` | スマホリモコンの証明書 |
| `steam_idle.log`（＋分割ファイル） | ログファイル |
| `savegames/`、`collections_backup/` | バックアップ |
| `location.json`（ユーザーごと） | どのデータフォルダーが有効か |

## 何がどこへ送られるか

- プログラムが通信するのは **Steam**（ストア、コミュニティ、Web API）と――使う場合のみ――IsThereAnyDeal と GitHub（更新確認）**だけ**です。
- テレメトリーなし、私たちのアカウントなし、クラウドなし。
- スマホリモコン：スマホ ↔ PC を直接、暗号化。

## 秘密情報

- **Steam のパスワード:** 必要なく、保存もしません。
- **ストアの Cookie:** Windows では資格情報マネージャーに。その他の OS では *ログイン状態を保存* がオンの場合のみ `config.json` に。
- **API キー:** `config.json` に。ログはキー、Cookie、コードを自動で隠します。
- `config.json` や設定画面のスクリーンショットを共有しないでください。

## すべて削除する

プログラムをアンインストールし、`ドキュメント/Steam Idle Automation` を削除します。Windows では資格情報マネージャーの項目 `SteamIdleAutomation/FreePackagesCookies` も削除してください。
