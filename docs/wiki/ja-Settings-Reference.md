# 設定リファレンス

すべての設定はデータフォルダーの `config.json` に保存されます。`code` の名前がファイル内のキーです。

横幅の広い画面では、設定ページのグループが最大3列で表示されます。Pythonはウィンドウ幅約2100 px以上（1300 px以上で2列）。それより狭いウィンドウは1列のままです。

## 一般
| キー | 初期値 | 意味 |
|---|---|---|
| `api_key` | 空 | Steam Web API キー（任意、32 文字） |
| `steam_id` | 自動 | 17 桁の SteamID64 |
| `language` | 自動 | プログラムの言語: 空 = システムの言語（なければ英語）、または `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga` のいずれか。再起動後に反映 (1.4.0) |
| `language_autofetch` | オン | 足りない言語を自動で取得する. 選んだ言語、更新後に古くなった言語、スマホが求めた言語が対象です。オフのときは指示した場合だけ取得します。 (3.6.0) |
| `setup_show` | `first` | セットアップアシスタントを表示: `first` (初回のみ), `always` (起動のたびに), `never` (表示しない). いちばん大事な設定を順番に確認します。自動起動時と更新後に勝手に開くことはありません。 (2.9.1) |
| `steam_path` | 自動 | Steam フォルダー |
| `steam_library` | `steamclient` | `steamclient` = Steam 自身の `steamclient64.dll`（推奨）。`game` = デバッグ：いずれかのゲームの `steam_api64.dll`、なければ Steam 自身のもの。以前の `auto` は `steamclient` になります |
| `check_updates` | オン | `update_mode` = `off`: それでも新しいバージョンを探し、知らせるだけにする |
| `update_mode` | `load` | 自動アップデート: `off` = オフ, `load` = ダウンロードだけして、準備ができたら知らせる（推奨）, `auto` = 自動でインストールし、実行中のゲームはそのまま続ける (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | 起動時に更新を確認する / 実行中に更新を確認する: `every` = 一定の間隔で繰り返す（推奨）, `push` = 新しいバージョンが出たらすぐ（プッシュ） (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | 確認の間隔 (1–999) / 単位: `minutes` = 分, `hours` = 時間, `days` = 日, `weeks` = 週, `months` = か月（30日） (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | プッシュ：念のため確認する間隔（時間） / プッシュ：通知後にランダムに待つ時間の上限（秒） (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | インストールのタイミング: `unused` = このプログラムをしばらく使っていないとき（推奨）, `away` = PC の前に誰もいないとき（マウスもキーボードも操作なし）, `no_games` = ここでゲームが動いていないとき, `start` = プログラムの起動直後だけ, `now` = ダウンロードが終わったらすぐ / 使われていない状態を待つ時間（分） (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | 決まった時間帯だけインストールする / 開始（時、0〜23） / 終了（時、0〜23） (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | 事前に知らせる時間（秒、0 = 知らせない） / 「後で」を押したら再開するまで（時間） / インストール後に内容を知らせる (1.7.7) |
| `qt_update_note` | `system` | 更新のお知らせの表示先: `system` = Windows の通知, `window` = プログラムのウィンドウ内, `both` = 両方. Windows が通知を表示しない場合（オフ、フォーカス セッション）は、ウィンドウ内に表示します。 (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | タイトルバーに更新ボタン / タイトルバーに変更履歴ボタン (2.3.5) |
| `qt_title_click` | `now` | 「v… に更新」をクリックしたとき: `now` = すぐに更新, `window` = 先に変更内容を表示 (2.3.5) |
| `qt_update_card` | true | 更新でウィンドウが消えている間、小さなカードを表示. 更新中であることを知らせます。ウィンドウが非表示または最小化されていた場合は出ません。 (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | 公開からこの時間が過ぎたバージョンだけインストール（時間） / 自動アップデートの間隔を最低これだけ空ける（時間） (1.7.7) |
| `update_unfinished` | `previous` | 最新バージョンがまだ作成中のとき: `previous` = 完成済みの最新バージョンを使う（推奨）, `wait` = 最新バージョンを待つ, `early` = このPC用のファイルができ次第使う (1.7.1) |
| `update_pending_minutes` | 15 | 作成中のバージョンを再確認する間隔（分） (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | 変更履歴の言語 ("" = プログラムと同じ) / 変更履歴：スマホアプリも表示 / 変更履歴：新しいテストに関する行も表示 (1.7.1) |
| `update_back_updates` | "stay" | 以前のバージョンに戻した後の自動アップデート: `stay` = オフ、ただし新しいバージョンは知らせる / `quiet` = オフ、新しいバージョンも探さない / `keep` = そのままにする（すぐ最新に戻ることがあります） (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | 以前のバージョンに戻す前に設定とリストをコピー / 残しておくコピーの数, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | 自分で起動したセットアップが、実行中のままプログラムを更新できるようにする：ゲームは動き続け、プログラムは自動で再起動します. オフ：これまでどおり、セットアップが確認してから先にプログラムを終了します。その場合ゲームは停止します。 / セットアップを待つ最長時間（分）, 1–60 (1.7.3) |
| `autostart` | オフ | PC と一緒に起動（エディションごとにサインイン項目を 1 つ） |
| `autostart_resume` | オン | 再起動後、動いていたモードを再開 |
| `autostart_minimized` | オン | PC と一緒に起動したときは最小化して起動 |
| `autostart_delay` | 60 | サインイン後、再開までの待ち時間（秒、0–900）。Steam の起動も待つ |
| `start_order` | `staged` | `staged` = まずウィンドウと概要、残りは一つずつ、`together` = すべて同時に (2.0.4) |
| `start_wait_seconds` | `3` | `staged`：概要の表示後に待つ秒数 (0–120) |
| `start_pause_seconds` | `2` | `staged`：次の処理までの間隔、秒 (0–60) |
| `start_limit_seconds` | `90` | `staged`：この秒数が過ぎたら概要なしで続行 (10–600) |
| `start_pages` | `quiet` | 概要以外のページ: `quiet` = 起動後の手が空いたときに準備（推奨） · `needed` = 開いたときだけ（メモリを節約） · `together` = ウィンドウの表示前にすべて (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: 次のページまでのマウス静止時間（秒） (0–30) (2.5.6) |
| `close_action` | 確認する | ウィンドウの X の動作：`ask`（確認）、`tray`（時計の横で動作を続ける）、`quit`（終了） |
| `minimize_to_tray` | オフ | 最小化ボタンでもウィンドウを時計の横に隠す |
| `tray_always` | オン | プログラムの動作中は時計の横に常にアイコンを表示する (1.8.7) |
| `tray_keep_shown` | オン | タスク バーの設定でアイコンをオンのままにする (2.7.0) |
| `remember_window` | オン | 前回と同じモニター・位置・サイズ、最大化/全画面で開く |
| `stop_all_buttons` | `both` | ウィンドウ内のボタン (1.9.7): `both` = 両方（推奨） / `stop` = 「すべて停止」のみ / `quit` = 「すべて停止して終了」のみ / `none` = なし（時計横のメニューには残ります） |
| `stop_all_hold` | `manual` | その後の自動開始: `manual` = 自分で開始するまで休止（推奨） / `minutes` = 一定時間休止 / `none` = すぐに許可（スケジュールが再開することがあります） |
| `stop_all_hold_minutes` | 60 | 休止する分数 |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | 「すべて停止」の対象: `playtime` = プレイ時間 / `achievements` = 実績 / `free` = Free Packages / `cards` = トレーディングカード / `tools` = マーケット、キー、ライセンス整理 / `events` = イベントヘルパー / `pictures` = ストア画像の読み込み / `scans` = 検索（カタログ、無料リスト、価格、ウィッシュリスト） |
| `stop_all_ask` | `never` | 停止前に確認する: `never` = 確認しない、1クリックで実行（推奨） / `running` = 何か実行中のときだけ / `always` = 常に |
| `stop_quit_ask` | `never` | 停止して終了する前に確認する: `never` = 確認しない、1クリックで実行（推奨） / `running` = 何か実行中のときだけ / `always` = 常に |
| `stop_quit_wait_seconds` | 15 | ゲームを正しく終了するための秒数 |
| `stop_quit_resume` | オン | 次回の自動起動時に実行中だったものを続ける |
| `stop_quit_server` | オン | バックグラウンドのサーバーモードも終了する |
| `ui_window` | `qt` | Python (1.5.8～2.2.7)：開くウィンドウ。2.2.8 以降は無効で、Qt ウィンドウだけです |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8)：デザイン、自分の色、回る光（場所、種類、色、速さ、幅など） |
| `rgb_sync` (2.0.9) | オフ | Python: PCの照明をアプリと同期する。試験的な機能：実際のRGB機器ではまだテストされていません。動いた場合も動かない場合も、GitHubのIssueでお知らせください。 |
| `rgb_source` | `auto` | 接続: `auto` = 自動：OpenRGB、なければWindows, `openrgb` = OpenRGBのみ, `windows` = Windowsの動的ライティングのみ |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | OpenRGBサーバーのアドレス / OpenRGBサーバーのポート |
| `rgb_effect` | `app` | 効果: `app` = ウィンドウと同じ, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | 色: `app` = ウィンドウと同じ, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | 光の広がり方: `device` = 各機器が1周分を表示, `chain` = 1つの光がすべての機器を通り抜ける, `same` = すべてのランプを同じ色に |
| `rgb_when` | `always` | PCが光るとき: `always` = 常に, `window` = このウィンドウが手前にある間だけ, `games` = ゲームの実行中だけ |
| `rgb_brightness` | 100 | 明るさ（パーセント）, 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | 1周の秒数（0 = ウィンドウと同じ） / 1秒あたりの画像数（推奨 30） |
| `rgb_reverse` / `rgb_restore` | オフ / オン | 逆向きに回る / 終わったら元の照明に戻す |
| `rgb_skip` | [] | 参加する機器: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8)：なめらかなスクロール、行単位で停止、ホイール 1 段あたりの行数、行の高さ、文字サイズ |
| `qt_font` | `""` | フォント – 本文のフォント (3.6.1) |
| `qt_font_title` | `""` | フォント – 見出しのフォント (3.6.1) |
| `qt_font_list` | `""` | フォント – 一覧のフォント (3.6.1) |
| `qt_font_mono` | `""` | フォント – コードと数字のフォント (3.6.1) |
| `font_folders` | `[]` | フォント – 自分のフォルダー (3.6.1) |
| `font_web` | オン | フォント – 読み込める自由なフォントを表示 (3.6.1) |
| `font_shuffle` | `false` | フォント – フォントをランダムに変える (3.6.6) |
| `font_shuffle_every` | `1` | フォント – 変更の間隔 (3.6.6) |
| `font_shuffle_unit` | `"days"` | フォント – 単位 (3.6.6) |
| `font_shuffle_from` | `"program"` | フォント – 対象のフォント (3.6.6) |
| `font_shuffle_parts` | `"one"` | フォント – 変えるもの (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | フォント – 対象の種類 (3.6.6) |
| `font_shuffle_start` | `false` | フォント – プログラムの起動時にも毎回 (3.6.6) |
| `font_shuffle_fair` | `true` | フォント – 全部が出るまで同じものは出さない (3.6.6) |
| `font_shuffle_tell` | `true` | フォント – 今のフォントを短く知らせる (3.6.6) |
| `font_favourites` | `[]` | フォント – お気に入り (3.6.6) |
| `font_sample` | `""` | フォント – 試し書きの文章 (3.6.6) |
| `font_sample_size` | `22` | フォント – 試し書きの文章 (px) (3.6.6) |
| `font_sample_list` | `false` | フォント – 一覧にも表示 (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9)：一覧とウィンドウ全体のズーム（%）、名前つきメニュー |
| `qt_zoom_snap` | `true` | 拡大・縮小を行単位に合わせる（推奨） (3.0.5) |
| `qt_zoom_rows` | `1` | 拡大・縮小1段階で増減する行数（1を推奨）, 1–5 (3.0.5) |
| `review_top` | 8 | 年間まとめ: 担当リストのゲーム数 (3–12) (Python, 1.9.8) |
| `review_ach_runs` | オン | 年間まとめ: 実績解除だけの稼働も数える (Python, 1.9.8) |
| `review_names` | オン | 年間まとめ: ゲーム名を表示（保存する画像にも） (Python, 1.9.8) |
| `review_humor` | オン | 年間まとめ: ユーモアのある推薦状 (Python, 1.9.8) |
| `review_animate` | オン | 年間まとめ: ページとスタンプを動かす (Python, 1.9.8) |
| `review_remind` | オン | 年間まとめ: 年末年始にお知らせする (Python, 1.9.8) |
| `review_steam` | オン | 年間まとめ: Steam Replay の数字のページ. 年間まとめを開いたときに、Steam から Replay を取得します。内容は保存しません。 (2.6.8) |
| `review_steam_compare` | オン | 年間まとめ: アプリの数字を横に表示する (2.6.8) |
| `review_steam_months` | オン | 年間まとめ: 月ごとの時間（Steam の集計） (2.6.8) |
| `review_steam_top` | 5 | 年間まとめ: 最も遊んだゲーム（Steam の集計） (0–10) (2.6.8) |
| `review_steam_open` | `browser` | 年間まとめ: Steam のページを開く場所: `browser` = ブラウザー, `steam` = Steam (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / オン | Python: スクロールの感触: `direct` = すぐ動き出し、なめらかに止まる（推奨）, `soft` = なめらかに動き出し、なめらかに止まる / 描画済みの行を保持する（スクロールがなめらか、推奨） (1.7.2) |
| `row_numbers` | オン | Python: ゲーム一覧の行に番号を付ける（スクロール時の目安のみ、並べ替えはしない） (1.7.6) |
| `test_appid` | 480 | テストボタン用のゲーム |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | オン / オフ / オフ | 切り替える前に確認する / ログイン名を表示する / ログインが記憶されていないアカウントも許可する（Steam がパスワードを尋ねます） |
| `account_after` | `none` (`same`, `last`) | Steam アカウント – 切り替えた後: `none` = 何も開始しない, `same` = 実行していたものを続ける, `last` = そのアカウントで最後に実行していたものを開始 |
| `account_parts` | `lists, free, targets, library` | アカウントごとに分けるもの: `lists` = 完了したゲーム, `free` = Free Packages の履歴, `targets` = プレイ時間と実績の設定, `library` = 除外とライブラリのフィルター |
| `account_start_steam` / `account_silent` / `account_go_online` | オン / オン / オン | その後 Steam を再起動する / Steam を最小化して起動する / アカウントの Steam オフラインモードを解除する |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | オフ / 60 / 120 / 10 | Steam が終了しない場合は強制終了する（クラウドセーブが不完全になる可能性があります） / Steam の終了を待つ秒数 / サインインを待つ秒数 / 残すバックアップの数（0 = すべて） |
| `shots_show` | `all` | スクリーンショット: `all` = すべての画像, `local` = 未アップロードのみ, `uploaded` = アップロード済みのみ, `unlisted` = Steam の一覧にないもののみ |
| `shots_sort` | `newest` | スクリーンショット – 並び順: `newest` = 新しい順, `oldest` = 古い順, `largest` = 大きい順, `smallest` = 小さい順 |
| `shots_double` / `workshop_double` | `open` / `web` | ダブルクリック: `open` = 開く, `folder` = フォルダーを開く, `steam` = Steam のスクリーンショット管理 / `web` = ワークショップのページ, `steam` = Steam で開く, `folder` = フォルダーを開く |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / オン / オフ | プレビューの幅（ピクセル） / ページを開いたら読み込む / この PC のすべての Steam アカウントを表示 |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / オン / オン | エクスポート: `zip` = 1 つの ZIP ファイル, `folder` = フォルダー / ゲーム名と日付でファイル名を付ける / ゲームごとにフォルダーを分ける |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | 画像の追加: `file` = ファイルの日付を使う, `now` = 今日の日付を使う / JPG の品質（%） / 長辺のピクセル数（0 = Steam の上限まで） |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | バックアップフォルダー / 残すバックアップの数（0 = すべて） |
| `workshop_show` / `workshop_titles` | `all` / オン | ワークショップ: `all` = すべてのアイテム, `outdated` = 更新待ちのみ, `problems` = 問題のあるもののみ, `orphan` = 未インストールのゲームのみ / 名前と最新バージョンを Steam に問い合わせる |
| `event_mode` | `remind` (`off`, `auto`) | Steam イベント – アプリに許可すること: `off` = 何もしない, `remind` = お知らせのみ（Steam 側は何も変えません）, `auto` = 自動でキューを巡回し、無料アイテムを受け取る |
| `event_queue_type` | `new` (`soon`, `releases`) | Steam イベント – 対象のキュー: `new` = あなたへの新着, `soon` = 近日登場, `releases` = すべての新作 |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | オン / オフ / オン / オン / オン | Steam イベント – セールで報酬があるときにディスカバリーキューを巡回する / セール以外でも巡回する（報酬なし） / セールにあれば、その日の無料ステッカーを受け取る / この PC に通知 / スマホに通知 |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Steam イベント – 確認の間隔（時間） [1–48] / この時刻より前は実行しない（0～23 時） [0–23] / 1 日の最大キュー数 [1–10] / ゲームごとの待ち時間（秒） [1–60] / 何日前に予告するか（0 = 開始時のみ） [0–14] / 終了の何日前に警告するか（0 = しない） [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Steam イベント – お知らせする内容: `sale` = 大型セールの開始, `open` = 今日まだ受け取っていないアイテム, `ending` = 未取得アイテムがあるセールの終了, `awards` = Steam Awards, `nextfest` = 無料体験版の Next Fest, `fest` = テーマ別フェス |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | オン / オン / オン / オン / オン | 他ストアの無料ゲーム – 他ストアの無料ゲームを調べる / 予告されたゲームの開始直後にもう一度確認する / 予告されたゲームも表示 / この PC に通知 / スマホに通知 |
| `gw_stores` | `epic, gog, prime` | 他ストアの無料ゲーム – ストア: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | 他ストアの無料ゲーム – 通知する内容: `new` = 新しい無料ゲーム, `ending` = まもなく終了する配布, `next` = 予告されたゲーム |
| `gw_hours` / `gw_end_hours` | 6 / 6 | 他ストアの無料ゲーム – 確認の間隔（時間） [1–168] / 「まもなく終了」とする時間（終了前、時間） [1–72] |
| `gw_prime_days` | 34 | 他ストアの無料ゲーム – Prime のゲームをリストに残す日数 [7–120]. Amazon が公表するのは開始日だけで、終了日はありません。この日数を過ぎるとリストから消えますが、まだ受け取れる場合もあります。 |
| `gw_extras` / `gw_hide_done` | オフ / オフ | 他ストアの無料ゲーム – 無料の追加コンテンツ（DLC）も表示 / 入手済みのゲームを隠す |
| `gw_country` | – | 他ストアの無料ゲーム – ストアの国. 2 文字、通貨を決めます（DE = ユーロ）。 |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | オン / オン / オン / オン | 発売カレンダー – ウィッシュリストの発売日を見守る / 発売予定時刻の直後にもう一度確認する / この PC に通知 / スマホに通知 |
| `cal_tell` | `soon, out, moved, dated` | 発売カレンダー – 通知する内容: `soon` = まもなく発売, `out` = 発売された, `moved` = 日程が変わった, `dated` = 日程が発表された |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | 発売カレンダー – 何日前に知らせるか [1–60] / 追加のお知らせ、何日前（0 = なし） [0–180] / お知らせはこの時刻以降（時） [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | オン / オン / オン / オン | 発売カレンダー – DLC、サウンドトラック、ソフトウェアも含める / 早期アクセスの開始も含める / 月・四半期・年だけわかっているゲームも含める / 日程がまったくないゲームも含める |
| `cal_hours` / `cal_past_days` | 12 / 30 | 発売カレンダー – 確認の間隔（時間） [1–168] / 発売済みのゲームを表示し続ける日数 [0–365] |
| `cal_view` | `month` | 発売カレンダー – カレンダーの最初の表示: `month` = 月, `list` = リスト |
| `cal_week` | `auto` | 発売カレンダー – 週の始まり: `auto` = システムと同じ, `monday` = 月曜日, `sunday` = 日曜日 |
| `gn_on` | オン | あなたのゲームのニュース – 自分のゲームのニュースを集める (3.2.4) |
| `gn_games` | `all` | あなたのゲームのニュース – 確認するゲーム: `all` = ライブラリのすべてのゲーム / `played` = 遊んだことのあるゲーム / `recent` = 最近 2 週間のゲーム (3.2.4) |
| `gn_notify` | `star` | あなたのゲームのニュース – ニュースを知らせるゲーム: `off` = なし / `star` = スター付きのゲーム / `recent` = 最近 2 週間のゲームとスター付きのゲーム / `played` = 遊んだことのあるすべてのゲーム / `all` = すべてのゲーム (3.2.4) |
| `gn_tell` | `patch, news` | あなたのゲームのニュース – 通知する内容: `patch` = パッチノート / `news` = ニュース / `press` = プレス (3.2.4) |
| `gn_hours_recent` | 6 | あなたのゲームのニュース – スター付きと最近 2 週間のゲーム: 確認の間隔（時間） [1–168] (3.2.4) |
| `gn_hours_played` | 24 | あなたのゲームのニュース – そのほかの遊んだゲーム: 確認の間隔（時間） [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | あなたのゲームのニュース – 残りすべて: 確認の間隔（時間） [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | あなたのゲームのニュース – Steam への問い合わせの上限（1 時間あたり） [10–1200] (3.2.4) |
| `gn_pause` | 2 | あなたのゲームのニュース – 質問と質問の間隔（秒） [1–60] (3.2.4) |
| `gn_each` | 5 | あなたのゲームのニュース – ゲームごとの最新記事の数 [1–20] (3.2.4) |
| `gn_keep_days` | 90 | あなたのゲームのニュース – 記事を一覧に残す日数 [7–730] (3.2.4) |
| `gn_bundle` | 60 | あなたのゲームのニュース – ニュースを 1 つの通知にまとめる（分、0 = すぐ） [0–1440] (3.2.4) |
| `gn_press` | オフ | あなたのゲームのニュース – プレスの記事も含める (3.2.4) |
| `gn_guess` | オン | あなたのゲームのニュース – 「Update 1.2」のようなタイトルは Steam の印がなくてもパッチノートとみなす (3.2.4) |
| `gn_translate` | オン | あなたのゲームのニュース – 翻訳された本文があれば表示する (3.2.4) |
| `gn_open_reads` | オン | あなたのゲームのニュース – 開いた記事を既読にする (3.2.4) |
| `gn_unread` | オフ | あなたのゲームのニュース – 未読の記事だけで始める (3.2.4) |
| `gn_view` | `all` | あなたのゲームのニュース – 最初に表示: `all` = すべて / `patch` = パッチノート / `news` = ニュース / `press` = プレス (3.2.4) |
| `gn_desktop` | オン | あなたのゲームのニュース – この PC に通知 (3.2.4) |
| `gn_phone` | オン | あなたのゲームのニュース – スマホに通知 (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | オン / オン / オン | 見張り番 – プレイ時間を監視する（推奨） / Steam がプレイ時間を加算しないときに知らせる / アプリと Steam の時間が違うときに知らせる |
| `tripwire_minutes` | 120 | 見張り番 – 知らせるまでの、時間が増えない分数（30〜1440、推奨 120） |
| `tripwire_diff_hours` | 3 | 見張り番 – 許容する時間差（0.5〜100 時間、推奨 3） |
| `tripwire_check_minutes` | 10 | 見張り番 – Steam に確認する間隔（5〜120 分、推奨 10） |
| `tripwire_confirm` | 3 | 見張り番 – 知らせるまでの連続確認回数（1〜20、推奨 3） |
| `tripwire_repeat_hours` | 24 | 見張り番 – 同じ問題を再度知らせるまでの時間（0 = しない、推奨 24） |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | オン / オン / オン / オン | 見張り番 – Steam の普段の遅れを学習し、必要なら長く待つ（推奨） / 元に戻ったときも知らせる / この PC に通知 / スマホに通知 |
| `tripwire_restart` | オン | 見張り番 – Steam が計測しなくなったゲームを終了して再起動する (2.8.6) |
| `tripwire_catch_up` | オン | 見張り番 – Steam に足りない時間を取り戻す (2.8.6) |
| `tripwire_tries` | 2 | 見張り番 – あきらめるまでの試行回数（ゲームごと） (2.8.6) |
| `tripwire_done_minutes` | 30 | 見張り番 – 終了したゲーム：許容するずれ（分） (2.8.6) |
| `tripwire_ignore` | 空 | 見張り番 – 確認しないゲーム（AppID をカンマ区切り） |
| `dice_state` | `any` | 今日は何を遊ぶ？ – 対象のゲーム (2.8.0): `any` = すべて, `new` = まともに遊んでいない, `started` = 遊び始めたもの, `forgotten` = 忘れていたもの |
| `dice_players` | `any` | 今日は何を遊ぶ？ – 誰と遊ぶ: `any` = どちらでも, `solo` = 一人で, `coop` = 協力プレイ, `couch` = 同じ画面で, `multi` = マルチプレイ |
| `dice_installed` / `dice_genres` | `any` / `[]` | 今日は何を遊ぶ？ – インストール済み: `any`, `yes`, `no` / ジャンル |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | 今日は何を遊ぶ？ – クリアまで最長 … 時間 [0–500] / クリアまで最短 … 時間 [0–500] / 好評率 … % 以上 [0–100]; 0 = どちらでも |
| `dice_count` | 1 | 今日は何を遊ぶ？ – 1回に出る本数 [1–6] |
| `dice_weight` | `equal` | 今日は何を遊ぶ？ – 出やすくするもの: `equal` = すべて同じ, `new` = あまり遊んでいないもの, `reviews` = 評価の高いもの, `short` = すぐ終わるもの, `forgotten` = 長く遊んでいないもの |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | 今日は何を遊ぶ？ – 「まともに遊んでいない」は … 時間まで [0–100] / 「忘れていたもの」は … 日遊ばなかったら [1–3650] / 直近 … 件は繰り返さない [0–500] |
| `dice_real` / `dice_free` / `dice_family` | オン / オン / オン | 今日は何を遊ぶ？ – 本当に遊んだ分だけ数える（このアプリの放置時間を差し引く） / 無料ゲームも含める / Steamファミリーのゲームも含める |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | オフ / オフ / オフ / オフ / オフ / オン | 今日は何を遊ぶ？ – ソフトウェアも含める / ツールも含める / 体験版も含める / サントラなどの付属品も含める / 情報が足りないゲームも含める / サイコロを転がす演出 |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | 追い越し計算機 – 自分の1日の時間 (3.0.8): `nonstop` = 24時間つけっぱなし, `weeks` = 直近2週間と同じ, `own` = 自分で入力 [1–24] |
| `chase_lead` | 1 | 追い越し計算機 – 何時間上回ったら追い越しとするか |
| `chase_still` / `chase_same` / `chase_nonstop` | オン / オン / オン | 追い越し計算機 – 表示するケース: 相手がやめたら / 相手が今のペースなら / 相手が24時間なら |
| `chase_sort` | `hours` | 追い越し計算機 – 並び順: `hours` = 時間が多い順, `soon` = 早く追い越せる順 |
| `chase_refresh_hours` | 12 | 追い越し計算機 – 公開プロフィールを … 時間後に読み直す（0 = ボタンのみ） |
| `chase_game` / `chase_rivals` | 0 / `{}` | 追い越し計算機 – ゲームを探す (AppID) / プレイヤー |
| `dice_conds` / `dice_match` | `[]` / `all` | 今日は何を遊ぶ？ – 自分の条件 / ゲームが合う条件：: `all` = すべての条件を満たす, `any` = 少なくとも 1 つの条件を満たす |
| `dice_never` / `dice_last` | `[]` / `[]` | 今日は何を遊ぶ？ – 提案しないゲーム (AppIDs) / 直近 … 件は繰り返さない (AppIDs) |
| `awake_on` | オン | PCのスリープ – 何かが動いている間はスリープさせない (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | PCのスリープ – スリープを防ぐ対象: `playtime` = プレイ時間, `achievements` = 実績, `free` = 無料パッケージ, `cards` = カード集め |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | オフ / オン / オフ / オフ | PCのスリープ – 画面もつけたままにする / 待機中も防ぐ（自分のゲーム、スケジュール、ネット、Steam） / 新しいゲームを待つだけのときも防ぐ / バッテリー使用中も |
| `awake_battery_min` | 30 | PCのスリープ – バッテリー使用中の下限（%） [5–100] |
| `inv_on` | オフ | フレンドから見えなくする – 放置中はフレンドから隠す (3.2.9) |
| `inv_status` | `invisible` | フレンドから見えなくする – 放置中の状態: `invisible` = ログイン状態を隠す、チャットは使える（推奨） / `offline` = オフライン、チャットなし (3.2.9) |
| `inv_after` | `before` | フレンドから見えなくする – 終わった後の状態: `before` = 前と同じ（推奨） / `online` = オンライン / `away` = 退席中 / `busy` = 取り込み中 / `nothing` = 隠れたまま (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | フレンドから見えなくする – 隠す対象: `playtime` = プレイ時間 / `achievements` = 実績 / `cards` = カード集め (3.2.9) |
| `inv_paused` | オン | フレンドから見えなくする – 一時停止中も隠れたままにする (3.2.9) |
| `inv_own` | オフ | フレンドから見えなくする – 自分でプレイ中は表示する (3.2.9) |
| `inv_delay` | 60 | フレンドから見えなくする – 最後のゲームから戻すまで（秒） [0–3600] (3.2.9) |
| `inv_respect` | オン | フレンドから見えなくする – 途中で自分が変えた状態はそのままにする (3.2.9) |
| `inv_strict` | オフ | フレンドから見えなくする – 隠れてからゲームを始める (3.2.9) |
| `inv_window` | オフ | フレンドから見えなくする – 決まった時間帯のみ (3.2.9) |
| `inv_from` | 8 | フレンドから見えなくする – 開始（時） [0–23] (3.2.9) |
| `inv_to` | 18 | フレンドから見えなくする – 終了（時） [0–23] (3.2.9) |
| `inv_tell` | `trouble` | フレンドから見えなくする – PCとスマホへの通知: `trouble` = 問題があったときだけ / `all` = 毎回 / `none` = 通知しない (3.2.9) |
| `after_action` | `none` | PCのスリープ – すべて終わったら: `none` = つけたまま, `sleep` = スリープ, `hibernate` = 休止状態, `shutdown` = シャットダウン |
| `after_parts` | `playtime, achievements, free, cards` | PCのスリープ – 終わっている必要があるもの |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | PCのスリープ – マウスとキーボードの無操作時間（分、0＝見ない） [0–240] / 中止できるカウントダウン（秒） [30–3600] / 「あとで」の待ち時間（分） [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | オフ / オン / オフ | PCのスリープ – スケジュールの時間が終わったら完了とみなす / 他のプログラムがスリープを防いでいる間は待つ（動画、ダウンロード） / 毎回行う（オフなら1回だけで、その後はつけたまま） |
| `after_window` / `after_from` / `after_to` | オフ / 22 / 7 | PCのスリープ – 決まった時間帯のみ / 開始（時） / 終了（時） |
| `after_desktop` / `after_phone` | オン / オン | PCのスリープ – この PC に通知 / スマホに通知 |
| `cost_on` | オン | 電気代 – 電気代を表示 (3.0.9) |
| `cost_watts` | 60 | 電気代 – 放置中のPCの消費電力（ワット） [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | 電気代 – 1kWhあたりの単価 [0–10000] / 通貨 (3.0.9) |
| `cost_anyway` | `never` | 電気代 – PCはどのみち付いていますか？: `never` = いいえ、放置のためだけに動いています, `hours` = はい、決まった時間帯に, `always` = はい、いつも (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | 電気代 – 付いている時間の開始（時） / 付いている時間の終了（時） (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | 電気代 – 対象の曜日: `0` = 月, `1` = 火, `2` = 水, `3` = 木, `4` = 金, `5` = 土, `6` = 日 (3.0.9) |
| `cost_extra_watts` | 5 | 電気代 – PCがどのみち付いているときの放置による増加分（ワット） [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | 電気代 – 数えるもの: `playtime` = プレイ時間, `achievements` = 実績 (3.0.9) |
| `cost_main` | `month` | 電気代 – 大きく表示する数字: `today` = 今日, `week` = 過去7日間, `month` = 今月, `year` = 今年, `all` = 記録のすべて (3.0.9) |
| `cost_night` | オフ | 電気代 – 時間帯別の第2単価（夜間料金） (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | 電気代 – 第2単価（1kWhあたり） [0–10000] / 第2単価の開始（時） / 第2単価の終了（時） (3.0.9) |
| `net_watch` | オン | インターネットの切断 – インターネットの切断を検知する（推奨） (2.5.1) |
| `net_check_minutes` | 1 | インターネットの切断 – 接続を確認する間隔（分、1–60、推奨 1） (2.5.1) |
| `net_compare` | オン | インターネットの切断 – 復旧後に Steam と照合する（推奨） (2.5.1) |
| `net_compare_minutes` | 120 | インターネットの切断 – Steam の反映を待つ時間（分、30–720、推奨 120） (2.5.1) |
| `net_catch_up` | オン | インターネットの切断 – 足りないプレイ時間と実績を取り戻す（推奨） (2.5.1) |
| `net_min_minutes` | 2 | インターネットの切断 – 知らせる切断の最短時間（分、0–120、推奨 2） (2.5.1) |
| `net_note_back` | オン | インターネットの切断 – 復旧したら知らせる（推奨） (2.5.1) |
| `net_note_result` | オン | インターネットの切断 – 照合の結果を知らせる（推奨） (2.5.1) |
| `net_board` | オン | インターネットの切断 – 結果をスマホアプリで一度表示する（推奨） (2.5.1) |
| `net_desktop` | オン | インターネットの切断 – この PC に通知 (2.5.1) |
| `net_phone` | オン | インターネットの切断 – スマホに通知 (2.5.1) |
| `net_keep` | オン | インターネットの切断 – インターネット切断の履歴を保存する. 切断ごとに開始、終了、長さと Steam との照合結果をこの PC のキャッシュデータベースに書き込みます。PC とスマホの「インターネットと IP アドレス」に表示されます。 (2.8.5) |
| `net_keep_days` | 365 | インターネットの切断 – 切断の保存期間（日）. 0 = 無期限。最新の 5,000 件まで保存します。 (2.8.5) |
| `net_keep_short` | オン | インターネットの切断 – 通知しない短い切断も記録する (2.8.5) |
| `net_public_ip` | オン | インターネットの切断 – インターネット上のアドレスを調べる. この PC がどのアドレスから来ているかを Cloudflare に尋ねます。PC やスマホで一覧を見ているときだけです。ほかには何も送信しません。 (2.8.5) |

## ライブラリ
| キー | 初期値 | 意味 |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | オン | ライブラリに含めるもの |
| `include_demos` | オフ | 体験版. オフ：どのように起動しても、体験版にプレイ時間は付きません。体験版かどうかは名前ではなく Steam 自身の情報で判断します。 (4.0.6) |
| `include_unclear` | オフ | Steam が種類を示さないタイトル. 体験版かどうか Steam が示していません。オフの間はプレイ時間が付きません。 (4.0.6) |
| `extra_appids` | 空 | 手動で追加した AppID |
| `excluded` | アンチチートのゲーム | 決して起動しない |
| `hidden_games` | `[]` | 非表示のゲーム (AppIDs) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | 非表示にする場所: `library` = プレイ時間と実績, `tools` = 統計、レポート、ツール, `files` = セーブデータ、スクリーンショット、ワークショップ, `phone` = スマートフォンアプリ、音声、AI (3.2.2) |
| `hide_running` | off | 非表示のゲームも実行中は表示する (3.2.2) |
| `hide_alone` | off | 非表示のゲームでは時間の加算も実績の解除もしない (3.2.2) |
| `hide_sums` | on | 非表示のゲームも合計と進捗に含める (3.2.2) |
| `hide_note` | on | 非表示のゲームの数を一覧の下に表示する (3.2.2) |
| `auto_refresh_minutes` | 3 | 実行中にライブラリを再読み込み、0 = オフ |
| `watch_for_new_games` | オン | 終了せず待機モード |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | オン / オン / オン | ゲーム画像 – ライブラリ一覧に画像を表示 / 新しいゲームの画像をSteamで調べる / 足りない画像をSteamGridDBで補う (1.6.8) |
| `sgdb_key` | 空 | SteamGridDBのキー. 無料：Steamでログインし、APIページからキーをコピーします。暗号化して保存されます。 |
| `pic_sgdb_style` | `any` | SteamGridDB画像のスタイル: `any` = 評価の高い順、スタイル不問, `alternate` = 別のアートワーク, `blurred` = ぼかした背景, `white_logo` = 白いロゴ, `material` = フラットでシンプル, `no_logo` = ロゴなし |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | オフ / オフ | ジョーク画像を許可 / 成人向けと表示された画像を許可 |
| `pic_retry_days` | 14 | 見つからない画像を再検索するまでの日数, 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | オン / オン / 256 | Python: 起動後に保存済みの画像をすべてメモリに読み込む（推奨） / ライブラリ全体の足りない画像をバックグラウンドでSteamから取得する（推奨） / 画像用メモリ（MB、推奨256）, 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | オン | ストア検索とFree Packagesにも画像を表示 (1.7.4) |
| `spic_on` / `spic_paused` | オフ / オフ | Steamストア全体の画像 / 自分で一時停止中 (1.7.4) |
| `spic_scope` | `store` | 対象の画像: `store` = ストア全体（ライブラリとウィッシュリストが先）, `library` = 自分のライブラリのみ, `wishlist` = 自分のウィッシュリストのみ (1.7.4) |
| `spic_size` | `normal` | 画像サイズ: `small` = 小、231 x 87（1枚約12 KB）, `normal` = 標準、460 x 215（1枚約42 KB、推奨）, `large` = 大、920 x 430（1枚約95 KB） (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | オン / オン / オン / オン / オン / オン | ゲームの画像 / DLCの画像 / 体験版の画像 / ソフトウェアの画像 / その他すべて（サウンドトラック、動画、Mod、ハードウェア） / 未発売のものも含める (1.7.4) |
| `spic_min_reviews` | 0 | レビュー数がこの値以上のゲームのみ（0＝すべて） (1.7.4) |
| `spic_folder` | "" | この画像の保存場所 (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | この画像に使う容量の上限（GB、0＝無制限） / ドライブに必ず残す空き容量（GB） (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | 同時に読み込む画像数（推奨6） / 1秒あたりの画像数の上限（推奨20、Steamのサーバーにやさしい） / 速度制限（Mbit/s、0＝なし） (1.7.4) |
| `spic_when` | `always` | 読み込むタイミング: `always` = 常にバックグラウンドで（推奨）, `idle` = アプリがほかに何もしていないときだけ, `window` = 決まった時間帯だけ (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | 開始（時、0～23） / 終了（時、0～23） (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | オン / 90 | 自分がプレイ中は一時停止（推奨） / 変更された画像を確認する間隔（日、0＝しない） (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | オン / オン / オン / オン / オン | Steam ファミリー（借りているゲーム） (1.6.9) – Steam ファミリーを読み取る / ファミリー（借用） / 一度も遊んでいない借用可能なゲームも一覧に表示 / ライブラリに「所有者」列を表示 / 誰がいつ何を遊んだかを読み取る |
| `family_idle` / `family_achievements` | オフ / オフ | 借りたゲームを放置する（プレイ時間） / 借りたゲームの実績を解除する |
| `family_quiet_days` | 14 | 他の人が過去 … 日以内に遊んだゲームには触れない（0＝オフ） [0–365] |
| `family_min_copies` | 1 | ファミリーが … 本以上所有しているゲームのみ [1–6] |
| `family_max_parallel` | 0 | 同時に動かす借用ゲーム（0＝個別の上限なし） [0–32] |
| `family_guard_own_days` | 0 | 他の人が過去 … 日以内に遊んだ自分の共有ゲームにも触れない（0＝オフ） [0–365] |
| `family_skip_members` | 空 | この人たちのゲームは放置しない (名前または SteamID64（カンマ区切り）) |
| `family_refresh_hours` | 24 | Steam に再確認する間隔（時間） [1–720] |

## プレイ時間
| キー | 初期値 | 意味 |
|---|---|---|
| `skip_above_hours` | 100 | 目標プレイ時間、0 = 目標なし |
| `hours_per_game` | 12 | 1 回の実行の上限、0 = なし |
| `max_parallel` | 30 | 同時ゲーム数 (1–32) |
| `slot_share` | オフ | 空いている実績枠をプレイ時間に使う |
| `slot_share_total` | 32 | 両モード合計の枠数（1〜32） |
| `slot_share_pick` | `most_left` | 枠を譲るゲーム：`most_left` = 目標から最も遠いもの / `least_left` = 目標に最も近いもの / `newest` = 最後に起動したもの / `longest_run` = 最も長く動作しているもの |
| `slot_share_same_game` | オン | 待っているゲーム自体が動作中なら、自分の枠を使う |
| `playlist_active` | `""` | 実行する対象 (2.0.8): `""` = ライブラリ全体 / `@paid` = 有料ゲームのみ / `@free` = 無料ゲームのみ / `@free_first` = 無料ゲームが先、次に有料ゲーム / `@paid_first` = 有料ゲームが先、次に無料ゲーム / `@touch` = すべてのゲームを数分ずつ (3.0.3) / `id` = プレイリスト |
| `playlists` | `[]` | プレイリスト: `name`, `games` (≤ 32), `goal` = `endless` (停止するまで) / `total` (各ゲームがX時間になるまで) / `each` (1本につきX時間で終了) / `app` (設定の目標に従う), `hours`, `parallel` (同時に動かす数（0 = 自動）), `order` = `list` (このリストの順) / `app` (ライブラリ上部で選んだ順), `excluded` (除外リストのゲームも動かす) |
| `playlist_paid` | `goal: app` | 有料ゲームのみ: `goal`, `hours`, `parallel`, `unsold` (Steamで販売終了したゲームも含める（価格不明）) |
| `playlist_split` | `goal: app` | 無料ゲームが先、次に有料ゲーム / 有料ゲームが先、次に無料ゲーム / 無料ゲームのみ: `goal`, `hours`, `parallel`, `fill` (上の表で空いた枠を下の表が使ってもよい), `unknown` (価格のないゲーム), `family` (ファミリーから借りたゲーム) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | すべてのゲームを数分ずつ: 1 本あたりの分数, 1–600 (3.0.3) |
| `touch_games` | `all` | 対象のゲーム: `all` = すべてのゲームをまとめて / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | 追加の分数, 0–30. Steam は 1 分単位で少し遅れて数えます。少し余裕を持たせると確実に目標に届きます。 (3.0.3) |
| `touch_parallel` | `0` | すべてのゲームを数分ずつ: 同時に動かす数（0 = 自動）, 0–32 (3.0.3) |
| `run_save_restart` | `all` | ゲームの実行中に保存したとき: `all` = すべて止めてから最初から始める / `needed` = 時間が変わるゲームだけ再起動する. 保存ボタンのある設定に適用されます。動いた時間はどちらでも数えられます。 (3.1.6) |
| `plan_active` | `""` | 実行するプラン: `id` (3.1.7) |
| `plans` | `[]` | プランは順番に動くブロックでできています。各ブロックが、どのゲームを、どれだけ、どの順で動かすかを決めます。 `name`, `blocks`: `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | 最初に表示するリスト: `all` = すべて / `open` = 未完了 / `done` = 完了 / `skipped` = スキップ (3.0.3) |
| `list_start_when` | `switch` | 選択するタイミング: `switch` = 表示を切り替えるたび / `start` = 起動時のみ、その後は表示ごとに記憶 (3.0.3) |
| `list_start_playtime` | `""` | 最初に表示するリスト – プレイ時間: `""` = すべての表示と同じ (3.0.3) |
| `list_start_achievements` | `""` | 最初に表示するリスト – 実績: `""` = すべての表示と同じ / `checked` = 確認済み (3.0.3) |
| `list_start_free` | `""` | 最初に表示するリスト – 無料パッケージ: `""` = すべての表示と同じ (3.0.3) |
| `slot_share_resume` | `first` | 一時停止したゲームの再開：`first` = 最初に（ほかのゲームより先） / `queue` = 通常の順番で |
| `slot_share_batch` | 1 | この数のゲームが待ったら枠を空ける |
| `slot_share_wait_minutes` | 60 | …またはこの分数だけ待った後（0＝なし） |
| `slot_share_keep_minutes` | 5 | この時間以内に終わるゲームは停止しない（分） |
| `slot_share_min_run_minutes` | 0 | 各ゲームを最低これだけ動かす（分） |
| `slot_share_return_seconds` | 30 | 枠を返すまでの時間（秒） |
| `slot_share_slow_minutes` | 30 | 解除を「遅い」とみなす長さ（1ゲームあたりの分） |
| `slot_share_slow_max` | 0 | 同時に行う遅い解除の数（0＝追加の制限なし） |
| `playtime_order` | `least_left` | 順序 |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / 空 | 1 時間あたり価格の目標 |
| `paid_on` | オフ | 支払った価格 – 購入履歴を自動で読み取る (3.3.0) |
| `paid_days` | 1 | 支払った価格 – 再読み取りまでの日数 [1–30] (3.3.0) |
| `paid_else` | `regular` | 支払った価格 – 購入が不明なゲーム: `regular` = 通常の Steam 価格を使う / `current` = 今日の Steam 価格を使う / `none` = 対象にしない (3.3.0) |
| `paid_split` | `price` | 支払った価格 – 1 回の購入に複数のゲーム: `price` = 通常価格の比率で分ける / `even` = 均等に分ける (3.3.0) |
| `paid_dlc` | オフ | 支払った価格 – DLC とサウンドトラックをゲームの価格に足す (3.3.0) |
| `paid_gifts` | オン | 支払った価格 – 他の人へのギフトも支出に含める (3.3.0) |
| `paid_ingame` | オン | 支払った価格 – ゲーム内購入も支出に含める (3.3.0) |
| `paid_guard` | オン | 支払った価格 – 返金保護を実際の購入日から数える (3.3.0) |
| `paid_tell` | `deadline, cheaper` | 支払った価格 – 通知する内容: `deadline` = 返金期限がもうすぐ切れる / `cheaper` = まだ返金できるゲームが安くなった (3.3.0) |
| `paid_tell_days` | 2 | 支払った価格 – 期限の何日前に知らせるか [1–13] (3.3.0) |
| `paid_cheaper` | 20 | 支払った価格 – 何 % 安くなったら知らせるか [1–90] (3.3.0) |
| `paid_desktop` | オン | 支払った価格 – この PC に通知 (3.3.0) |
| `paid_phone` | オン | 支払った価格 – スマホに通知 (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | クリア時間を目標にする (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | IGDB へのアクセス、ライブラリの列、IGDB に再度問い合わせるまでの日数 (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | オン / 14 / 2.0 | 返金保護 |
| `licence_check` / `licence_retry_days` | オン / 7 | ライセンスのないゲームを除外する / Steam に再び問い合わせるまで（日） [1–365] (1.7.5) |
| `dlc_check` | オン | アカウントにない DLC の実績を飛ばす (2.4.5) |
| `dlc_archived` | オン | アーカイブ済みの実績も飛ばす (2.4.5) |
| `dlc_button` | オン | 一覧の上に「足りない DLC」を表示 (2.4.5) |
| `dlc_prices` | オン | 足りない DLC の価格を調べる (2.4.5) |
| `dlc_retry_days` | 7 | 再確認するまでの日数 (2.4.5) |
| `dlc_click_minutes` | 10 | Steam で DLC を開いてから再確認するまで（分） (2.4.5) |
| `dlc_price_hours` | 24 | 足りない DLC の価格を保持（時間） (2.4.5) |
| `achs_on` | オン | 実績ウィンドウに「セット」ページを表示 (2.5.9) |
| `achs_run` | オン | 自動実行でも目標を守る (2.5.9) |
| `achs_goal` | 100 | セットごとの目標（%） (2.5.9) |
| `achs_goal_dlc` | 100 | DLC セットごとの目標（%） (2.5.9) |
| `achs_pick` | common | 100 % 未満のときの優先順: `common` = 達成率の高い順（推奨）, `rare` = 達成率の低い順, `order` = ゲームの順番, `random` = ランダム (2.5.9) |
| `achs_sort` | steam | セットの並び順: `steam` = Steam と同じ, `name` = 名前順, `least` = 進捗の少ない順, `most` = 進捗の多い順, `size` = 大きいセット順 (2.5.9) |
| `achs_show` | all | 最初に表示するセット: `all` = すべてのセット, `open` = 未達成, `done` = 目標達成, `closed` = 達成不可 (2.5.9) |
| `achs_single` | オン | 1 セットだけのゲームでも表示 (2.5.9) |
| `achs_column` | オン | 実績一覧に「セット」列を表示 (2.5.9) |
| `achs_english` | オフ | セット名を英語で表示 (2.5.9) |
| `pause_when_playing` / `pause_ignore` | オン / 空 | プレイ中は一時停止 |
| `limit_watch` | オン | 自分でゲームを起動したときに Steam の枠がすべて埋まっていたら知らせる (1.9.9) |
| `limit_watch_action` | `room` | そのときの動作: `tell` = 知らせるだけ / `room` = 知らせて、放置中のゲームが枠を譲る |
| `limit_watch_pick` | `most_left` | 枠を譲るゲーム: `most_left` = 目標から最も遠いもの / `least_left` = 目標に最も近いもの / `newest` = 最後に起動したもの / `longest_run` = 最も長く動作しているもの |
| `limit_watch_total` | 32 | この本数を超えたら満員とみなす（1〜32） |
| `limit_watch_seconds` | 5 | 確認の間隔（秒） |
| `limit_watch_after_seconds` | 0 | 自分のゲームがこの秒数動いてから |
| `limit_watch_repeat_minutes` | 0 | 再通知の間隔（分、0 = ゲームごとに 1 回） |
| `limit_watch_desktop` | オン | この PC に通知 |
| `limit_watch_phone` | オン | スマホアプリに通知 |
| `limit_watch_room_default` | オン | `room` への一度だけの切り替え(2.1.7)が済んでいるか |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | オン / `pause` (`notify`) / `playtime, achievements, cards` | 別のデバイスでのプレイ |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | 確認の間隔（秒） / ゲーム終了後の待ち時間（分） / 応答がないまま再開するまでの時間（分、0 = 待ち続ける） |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | オン / オン / オフ / 空 | サインイン中のSteamデバイスに問い合わせる（Steamログイン） / Steamプロフィールに問い合わせる（Web API キー） / Steam以外のゲームも数える（デバイス一覧のみ） / 数えないデバイス |
| `rank_card` | オン | 統計ページにランキングハンターを表示 (1.9.5) |
| `rank_cards_first` | オン | 数字のカードをランキングハンターの上に表示 (3.0.1) |
| `rank_view` | `all` | カウントダウンと目標の対象: `all` = すべて / `paid` = 有料ゲームのみ / `known` = Steam が数える分 (2.4.9) |
| `rank_table` | オン | 「すべて / 有料ゲームのみ」の表を表示 (2.4.9) |
| `rank_goal_mode` | `list` | 目標: `list` = リストから / `step` = 一定時間ごと |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | 目標のリスト. セミコロンで区切ります。50k も使えます。名前を付けるとライバルになります: Friend = 40k。ライバルはどちらの方式でも有効です。 |
| `rank_step_hours` | 2000 | … 時間ごとに目標を置く |
| `rank_step_rows` | 5 | 表示する数 |
| `rank_far_goal` | 100000 | 横に表示する 2 つ目の目標（時間） (0–100000000). 次の目標のカウントダウンの横に、専用のカウントダウンつきで遠い目標を表示します。0 でオフ、達成すると消えます。 |
| `rank_stripes` | `rows` | 順位と目標の一覧を交互に色分け: `rows` = 1 行おき / `columns` = 1 列おき / `both` = 行と列 / `off` = なし (3.0.1) |
| `rank_clock` | `seconds` | カウントダウン: `seconds` = 秒まで / `minutes` = 分まで / `days` = 日数で |
| `rank_titles` | オン | 自分の称号を表示 |
| `rank_decimals` | 3 | 合計プレイ時間の小数点以下の桁数 (0–20). 統計ページとスマホアプリの大きな数字用です。小さなカードは短いままです。Steam 自体は分単位でしか数えず、それより細かい部分はプログラムがリアルタイムで数えます。時計の限界はナノ秒で、その下の ps、fs、as は完全に演出です。 |
| `rank_split` | オン | 4 桁以上は時間、分、秒、ミリ秒などに分ける |
| `rank_live_rate` | 10 | 分けたときの 1 秒あたりの更新回数 (1–30) |
| `rank_days` | `total` | 合計プレイ時間を下に日数で表示: `total` = 小数つきの日数（730.4 日） / `split` = 日、時間、分、秒 / `off` = オフ |
| `rank_pace` | `auto` | ペース: `auto` = 自動 / `measured` = アプリの計測 / `two_weeks` = Steam の過去2週間 / `plan` = 最良の場合(全枠を24時間) |
| `rank_window_days` | 7 | 過去 … 日間で計測 |
| `rank_min_hours` | 12 | … 時間後に計測を信頼 |
| `rank_history_days` | 0 | 計測履歴を … 日間保存. 0 = ずっと。履歴は1時間に1つ、後に1日に1つの数値です。 |
| `rank_count_free` | オン | 無料ゲームを数える |
| `rank_count_apps` | オン | ソフトウェアを数える |
| `rank_count_tools` | オン | ツールを数える (4.0.6) |
| `rank_count_family` | オフ | ファミリーから借りたゲームを数える |
| `rank_paid_unsold` | オフ | 販売終了のゲームも有料として数える (2.4.9) |
| `rank_ladder` | オフ | Steam Ladder に自分の順位を問い合わせる. Steam ID とキーだけを steamladder.com に送ります。上の機能はすべて、これなしでも使えます。 (2.1.2) |
| `ladder_key` | `""` | Steam Ladder のキー. steamladder.com のアカウントで取得します。暗号化して保存されます。 |
| `rank_ladder_area` | `country` | ライバルの範囲:`country` = 自分の国 / `region` = 自分の地域 (3.0.0) / `world` = 全世界 |
| `rank_ladder_minutes` | 10 | Steam Ladder の数値を … 分ごとに読み込み直す. 0 = ボタンのみ。 (3.0.0) |
| `rank_ladder_rows` | 5 | 表示するライバルの数 |
| `rank_ladder_patron` | オフ | Steam Ladder の Patreon 支援者です。その場合、Steam Ladder が 1 時間ごとに自動でプロフィールを更新します。アプリは更新を依頼せず、数値だけを読み込みます。 (4.0.7) |
| `rank_ladder_refresh` | オン | 問い合わせる前に Steam Ladder にプロフィールを読み直してもらう. オフにすると、順位が古い時間に基づくことがあります。最大で4時間に1回です。 (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | … 時間ごとに自分の時間を読み直してもらう. 0時から数えた決まった時刻に行います。4 = 0、4、8、12、16、20時。Steam Ladder に断られたら、1分ごとに再試行します。 (3.0.0) |
| `rank_places` | オン | 次の順位を表示する（上位100位よりずっと下でも） (2.9.2) |
| `rank_place_rows` | 5 | 表示する次の順位の数 (2.9.2) |
| `rank_place_step` | 0 | 順位の間隔. 1 = すべての順位。0 = 自動：あなたの順位に合ったきりのよい数字。 (2.9.2) |
| `rank_place_since` | `day` | 自分の順位を比べる相手: `day` = 前日, `week` = 1週間前, `month` = 1か月前, `start` = 最初の確認時 (2.9.2) |
| `party_on` | オン | 合計プレイ時間が目標に達したらお祝いする (3.0.7) |
| `party_goals` | `20000` | お祝いする目標. ; で区切ります。名前も付けられます：20k; 折り返し = 50000 (3.0.7) |
| `party_source` | `own` | お祝いするもの: `own` = この目標だけ / `countdown` = カウントダウンの目標 / `both` = 両方 (3.0.7) |
| `party_view` | `all` | 対象の合計時間: `all` = すべて / `paid` = 有料ゲームのみ / `known` = Steam が数える分 (3.0.7) |
| `party_late_days` | 7 | … 日後までなら、後からお祝いする. アプリがお祝いできる前に達成した目標のためです。0 = しない。 (3.0.7) |
| `party_show` | `note` | PC では: `note` = ボタン付きの小さなお知らせ / `open` = ウィンドウが手前にあれば、すぐに画像 / `off` = 何も出さず、統計に 1 行だけ (3.0.7) |
| `party_animate` | オン | 紙吹雪を少し降らせる (3.0.7) |
| `party_wait_play` | オン | 自分がプレイしている間は待つ (3.0.7) |
| `party_quiet` | オン | 静かな時間帯は待つ (3.0.7) |
| `party_quiet_from` | 22 | 静かな時間の開始（時） (3.0.7) |
| `party_quiet_to` | 8 | 静かな時間の終了（時） (3.0.7) |
| `party_phone` | オン | スマホアプリにも知らせる (3.0.7) |
| `party_humor` | オン | 数字の下に皮肉をひとこと (3.0.7) |
| `party_pic_form` | `wide` | 形式: `wide` = 横長 (1920 × 1080) / `square` = 正方形 (1080 × 1080) / `story` = 縦長 (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | 色: `auto` = ウィンドウと同じ / `dark` = ダーク / `light` = ライト (3.0.7) |
| `party_pic_name` | – | 画像に入れる名前. 空欄にすると、名前なしの画像になります。 (3.0.7) |
| `party_pic_date` | オン | 画像に日付を入れる (3.0.7) |
| `party_pic_days` | オン | 画像に休みなしの日数を入れる (3.0.7) |
| `party_pic_games` | オン | 画像にゲームの数を入れる (3.0.7) |

## 実績
| キー | 初期値 | 意味 |
|---|---|---|
| `achievements_max_parallel` | 1 | 同時ゲーム数 |
| `achievements_max` | 0 | 1 ゲームあたり最大、0 = すべて |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | 実績間の休止 |
| `achievements_natural` | オフ | よくあるものから |
| `ach_pace_mode` | `manual` | 順番と間隔: `manual` = 手動（秒数を自分で指定） / `global` = 世界の解除率から / `friend` = フレンドの公開プロフィールと同じように |
| `ach_pace_basis` | `game` | 時間の指定方法 `game` = ゲームごとの時間数 / `achievement` = 実績ごとの平均分数 |
| `ach_pace_hours` | 10 | 1ゲームの全実績にかける時間 |
| `ach_pace_minutes` | 15 | 実績1つあたりの分数（平均） |
| `ach_pace_even_share` | 25 | 均等に配分する時間の割合（%） |
| `ach_pace_jitter` | 30 | 各間隔のランダムな変動（± %） |
| `ach_pace_min_gap_seconds` | 20 | 最短の間隔（秒） |
| `ach_pace_max_gap_minutes` | 180 | 最長の間隔（分、0 = 無制限） |
| `ach_pace_first_delay_minutes` | 5 | 最初の実績までの待ち時間（分） |
| `ach_pace_friend` | – | フレンド（SteamID64、プロフィールのリンク、カスタム名） |
| `ach_pace_friend_speed` | 1 | 速さ（2 = フレンドの2倍） |
| `ach_pace_missing` | `global` | フレンドが持っていない実績: `global` = その後に世界の解除率順で解除 / `blend` = 世界の解除率が合う位置に挟んで解除 / `skip` = ロックしたままにする |
| `ach_pace_fallback` | `global` | プロフィールにそのゲームの情報がない場合: `global` = 世界の解除率を使う / `skip` = そのゲームには触れない |
| `ach_pace_more` | – | ほかのプロフィール（カンマ区切り） (2.5.4) |
| `ach_pace_pick` | `first` | プロフィールが複数ある場合：: `first` = 最初に合うものを使う / `most` = 実績が最も多いものを使う (2.5.4) |
| `ach_pace_take` | `both` | プロフィールから取り入れる内容：: `both` = 順番と間隔 / `order` = 順番だけ (2.5.4) |
| `ach_pace_stretch` | `speed` | 1ゲームの長さ：: `speed` = プロフィールどおり（速度で調整） / `total` = 下で設定した時間に合わせて伸縮する (2.5.4) |
| `ach_pace_min_cover` | 20 | プロフィールに必要な解除時刻つき実績の割合（%、0 = 問わない） (2.5.4) |
| `ach_pace_max_bulk` | 50 | これより多くが一度に解除されたプロフィールは使わない（%、100 = 常に使う） (2.5.4) |
| `ach_pace_keep_days` | 30 | テンプレートの保存期間（日、0 = 毎回 Steam に問い合わせる） (2.5.4) |
| `ach_pace_night` | オフ | 夜間は解除しない (2.5.4) |
| `ach_pace_night_from` | 23 | 静かな時間の開始（時） (2.5.4) |
| `ach_pace_night_to` | 7 | 静かな時間の終了（時） (2.5.4) |
| `ach_pace_night_spread` | 45 | 夜が明けてから最大…分ランダムに遅らせて再開 (2.5.4) |
| `ach_pace_games` | – | このゲーム専用のプロフィール (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | 最短で100 %: 並び順（`effort`、`rarest`、`open`、`progress`、`hours`）、未解除数の上限、最低解除率、最低進捗、除外するゲーム、珍しい実績の重み |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | 世界の解除率を有効とする日数、同時に読み込むゲーム数、リクエスト間の休止 |
| `ach_guide_*` | `steam` | ガイド検索: サイト（`steam`、`google`、`duckduckgo`、`bing`、`youtube`、`custom`）、独自アドレス、追加の語、完全一致、Steam での並び順 |
| `ach_chart_*` | 90, `day`, `auto` | グラフ: 期間の日数（0 = すべて）、棒の単位 `day`/`week`/`month`/`year`、取得元、対数目盛、累計 |
| `ach_count_library` | オン | ライブラリの全実績を数える |
| `ach_count_steam` | オン | Steam プロフィールと同じく数える (1.0.9) |
| `ach_table_on` | オン | 実績タブに「ライブラリ、無料パッケージ、Steam 全体」の表を表示する (2.2.1) |
| `ach_table_games` | オン | ゲーム数の列 (2.2.1) |
| `ach_table_have` | オン | 獲得済みの列 (2.2.1) |
| `ach_table_gone` | オフ | 販売が終了したゲームも数える (2.2.1) |
| `ach_table_only_games` | オフ | 「Steam の全ゲーム」：本物のゲームだけ（体験版とソフトウェアを除く） (2.2.1) |
| `perfect_on` | `true` | 100 % のゲームを見守る (3.2.0) |
| `perfect_hours` | `12` | 確認の間隔（時間） (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | 通知する内容: `new` 実績が追加された / `gone` 実績がリセットされた / `back` ゲームが再び 100 % になった (3.2.0) |
| `perfect_min` | `1` | 新しい実績がこの数以上なら通知 (1–100) (3.2.0) |
| `perfect_again` | `"run"` | 実績モードが新しい実績を解除する時期: `run` 次に動くとき / `wait` 数日後 / `hand` 指示したときだけ (3.2.0) |
| `perfect_wait_days` | `7` | 待つ日数 (1–90) (3.2.0) |
| `perfect_family` | `false` | Steam ファミリーから借りたゲームも含める (3.2.0) |
| `perfect_keep_days` | `365` | 再び 100 % になったゲームを一覧に残す日数 (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | この PC に通知 (3.2.0) |
| `perfect_phone` | `true` | スマホに通知 (3.2.0) |
| `catalog_cache` | オフ | ライブラリだけでなく Steam の全アプリの結果をキャッシュ (1.1.9) |
| `cache_dir` | 空 | 全キャッシュ用の専用フォルダー。空 = `<データフォルダー>\cache` (1.1.9) |
| `log_dir` | 空 | ログファイル用のフォルダー。空 = データフォルダー (1.8.3) |
| `move_compare` | `content` | 移動したコピーの比較方法：`content`（内容）または `size`（サイズ） (1.8.3) |
| `move_originals` | `delete` | 移動後の元ファイル：`delete`（削除）または `keep`（残す） (1.8.3) |
| `connect_settings` | `old` | 以前のフォルダーを接続するとき、どちらの設定を使うか：`old`（フォルダーの設定）または `new`（この PC の設定） (2.1.5) |
| `achievements_order` | `progress` | 順序 |

## Free Packages
| キー | 初期値 | 意味 |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | オン/オフ/オン/オン/オフ/オフ | 種類 |
| `free_only_achievements` / `free_only_trading_cards` | オン / オフ | 機能 |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | オン | 受け取り前のチェック |
| `free_only_wishlist` / `free_only_promos` | オフ | 絞り込み |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | オン / オン / オン / オフ | 🔄 再読み込みダイアログ：削除する内容（前回の選択を記憶） |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | Steam のアクティベーション上限 |
| `free_random_checks` | 2 | 断られたあとに判断に使うランダムなパッケージ数、0 = 1 つ通るまで |
| `free_request_delay` | 1.5 | リクエスト間の秒数 |
| `free_include_playtests` / `free_playtest_request` | オフ / オフ | 種類としてのプレイテスト、非公開のものにアクセスを申請 |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / オフ / オン | 最低評価 (%)、最低レビュー数、レビューのないタイトルを残す、本編の評価を使う |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / any | 欲しい / 不要な Steam タグ ID、`any`（どれか）または `all`（すべて） |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / any / オフ / オン | Steam の言語番号、`any` または `all`、フル音声のみ、情報のないタイトルを残す |
| `free_pause_when_playing` / `free_pause_resume_minutes` | オン / 0 | プレイ中は受け取りを一時停止、ゲームを閉じた後の追加の分数 |
| `free_watch_hours` / `free_watch_claim` | 0 / オン | ウォッチャー |
| `free_live` / `free_live_minutes` | オン / 5 | Steam の変更リストを読む；確認の間隔（分、1～1440） |
| `free_live_first` / `free_live_tell` | all / all | 先頭に入れるもの / 通知するもの：`all`、`timed`（終了日のあるものだけ）、`off` |
| `free_live_claim` | オフ | Free Packages が動いていなくても見つけたらすぐ追加する |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | オン / 6 / 30 | 未発売のパッケージを覚えておく；… 時間ごとに再確認；… 日後に忘れる |
| `free_live_catalog` | オン | 変更されたゲームを Steam カタログに書き込む（`catalog_cache` が必要） |
| `free_dlc` | オン | すべてのゲームで無料 DLC を探す (2.4.6) |
| `free_dlc_own` | オン | すでに持っているゲームも (2.4.6) |
| `free_dlc_first` | new | 列の先頭に置くもの: `new` = 追加したばかりのゲームの DLC, `all` = すべての無料 DLC, `off` = なし（一覧の順のまま） (2.4.6) |
| `free_dlc_claim` | new | 「開始」なしで追加: `new` = ゲームが追加された直後, `all` = すべて, `off` = しない（Free Packages の実行中のみ） (2.4.6) |
| `free_dlc_always` | オン | 上で DLC を外していても (2.4.6) |
| `free_dlc_steam` | オフ | Steam 自身でしか追加できない DLC を Steam で開く (2.4.6) |
| `free_dlc_tell` | オン | 見つかったら知らせる (2.4.6) |
| `free_dlc_days` | 14 | ゲームを再確認するまで（日） (2.4.6) |
| `free_dlc_pause_ms` | 1000 | 問い合わせの間隔（ミリ秒） (2.4.6) |
| `pipeline_loop` | オン | 連続ループ:クールダウン後に次のパッケージ(ほかのパイプライン手順は 1.0.5 で削除) |

## ツール
| キー | 初期値 | 意味 |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | トレーディングカード |
| `cards_order` | fewest_drops | 順番: `fewest_drops` 残りドロップが少ない順, `most_drops` 残りドロップが多い順, `least_played` プレイ時間が短い順, `most_played` プレイ時間が長い順, `name` 名前順, `appid` AppID順, `random` ランダム (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | ウォームアップ：この時間未満のゲームを先にまとめて起動（0 = オフ） / ウォームアップ中の同時起動数 (1.6.1) |
| `cards_mode` | `sweep` | トレーディングカード – 進め方: `sweep` = 一気に片付ける（おすすめ） / `all` = すべて同時に / `own` = 自分で設定 (3.0.4) |
| `cards_sweep_hours` | 3.0 | トレーディングカード – カード前に必要な時間 (3.0.4) |
| `cards_quick_minutes` | 5 | トレーディングカード – 新しいカードの確認間隔（分） (3.0.4) |
| `cards_skip_hours` | 6.0 | トレーディングカード – カードなしで他を優先するまでの時間 (3.0.4) |
| `cards_hold_others` | オン | トレーディングカード – その間プレイ時間と実績を一時停止 (3.0.4) |
| `cards_tell` | `card` | トレーディングカード – スマホへの通知: `card` = カードごと / `game` = ゲームが終わるごと / `end` = すべて終わったときだけ / `off` = しない (3.0.4) |
| `cw_on` | オフ | カード見張り – 残りのカードを自動で探す (3.3.1) |
| `cw_hours` | 12 | カード見張り – 確認の間隔（時間） [1–168] (3.3.1) |
| `cw_do` | `start` | カード見張り – カードが残っているとき: `start` = 集める / `tell` = 知らせるだけ (3.3.1) |
| `cw_which` | `all` | カード見張り – 対象のカード: `all` = 残りすべて / `new` = 前回の確認以降に増えたものだけ (3.3.1) |
| `cw_only` | オフ | カード見張り – 新しいカードがあるゲームだけ集める (3.3.1) |
| `cw_min` | 1 | カード見張り – この枚数から開始する [1–100] (3.3.1) |
| `cw_busy` | `now` | カード見張り – プレイ時間や実績の実行中は: `now` = それでもカードを始める / `wait` = 終わるまで待つ (3.3.1) |
| `cw_refund` | オン | カード見張り – まだ返金できるゲームには触れない (3.3.1) |
| `cw_desktop` | オン | カード見張り – この PC に通知 (3.3.1) |
| `cw_phone` | オン | カード見張り – スマホに通知 (3.3.1) |
| `market_sell_enabled` | off | 販売を許可（必ずプレビューと確認あり） (1.6.1) |
| `market_strategy` | lowest | 価格のルール: `lowest` 最安の出品と同じ, `undercut` 最安の出品の少し下, `median` 最近の販売の中央値, `higher` 出品と中央値の高い方 (1.6.1) |
| `market_undercut` | 1 | 値下げ幅（1/100単位） (1.6.1) |
| `market_adjust_percent` | 0 | 価格の増減（%） (1.6.1) |
| `market_min_price` | 0.05 | 購入者が支払う最低価格 (1.6.1) |
| `market_review_above` | 2 | この価格を超えたら1個ずつ（0 = オフ） (1.6.1) |
| `market_keep_copies` | 1 | 各アイテムの手元に残す数 (1.6.1) |
| `market_keep_foil` | on | フォイルカードは販売しない (1.6.1) |
| `market_kinds` | card | 「おすすめを選択」の対象: `card` カード, `foil` フォイルカード, `booster` ブースターパック, `background` 背景, `emoticon` エモーティコン, `gems` ジェム, `other` その他 (1.6.1) |
| `market_exclude` | "" | 販売しないゲーム（AppID） (1.6.1) |
| `market_daily_items` | 50 | 1日の最大個数（0 = 無制限） (1.6.1) |
| `market_daily_value` | 0 | 1日の最大金額（0 = 無制限） (1.6.1) |
| `market_price_pause` | 4 | 価格取得の間隔（秒） (1.6.1) |
| `market_sell_pause` | 10 | 販売の間隔（秒） (1.6.1) |
| `market_sell_block` | 0 | この個数ごとに長めの休憩（0 = なし） (3.2.5) |
| `market_sell_rest` | 5 | その休憩の長さ（分） (3.2.5) |
| `market_sell_waiting` | 0 | 未確認の出品がこの数ある間は待つ（0 = 確認しない） (3.2.5) |
| `market_sell_order` | `list` | 販売の順番: `list` = リストの順, `dear` = 高いものから, `cheap` = 安いものから, `game` = ゲームごと (3.2.5) |
| `market_backoff_minutes` | 5 | 「リクエストが多すぎます」後の待ち時間（分） (1.6.1) |
| `market_price_hours` | 12 | 価格を使う時間（時間） (1.6.1) |
| `market_currency` | 3 | ウォレットが不明なときの通貨 (1.6.1) |
| `market_destroy_enabled` | off | ジェム、バッジ、ブースターパックを許可（元に戻せません） (1.6.1) |
| `market_orders_with_prices` | off | 「価格を取得」で最高の買い注文も調べる (1.8.9) |
| `market_order_min_percent` | 70 | 最安の出品に対してこの割合以上の買い注文にだけ売る（%、0 = 常に） (1.8.9) |
| `market_order_levels` | 1 | 使用する買い注文の価格段階の数 (1.8.9) |
| `market_reprice_raise` | on | 新しい価格は高くなってもよい (1.8.9) |
| `market_reprice_max_drop` | 50 | 価格を次より大きく下げない（%） (1.8.9) |
| `market_reprice_min_change` | 1 | これより小さい価格変更は見送る（1/100 単位） (1.8.9) |
| `market_reprice_min_days` | 0 | この日数以上経った出品だけ (1.8.9) |
| `market_booster_keep` | 0 | ゲームごとに開けずに残すパック (1.8.9) |
| `market_booster_gems_keep` | 0 | 残しておくジェム (1.8.9) |
| `market_booster_untradable` | off | トレード不可のパックになるジェムも使う (1.8.9) |
| `market_booster_max` | 10 | 一度に作成するパックの上限（0 = 無制限） (1.8.9) |
| `market_trade_bot` | on | 交換ボットにある不足カードを表示（SteamCardExchange） (1.9.1) |
| `market_trade_filter` | all | バッジ一覧の表示: `all` すべてのバッジ, `some` 交換ボットにカードがあるものだけ, `complete` 不足カードがすべてボットにあるものだけ (1.9.1) |
| `market_trade_max_missing` | 0 | このフィルターでの不足カードの上限（0 = 制限なし） (1.9.1) |
| `market_trade_max_credits` | 0 | このフィルターでの1枚あたりクレジットの上限（0 = 制限なし） (1.9.1) |
| `market_trade_auto` | off | バッジを読み込むたびに交換ボットも確認 (1.9.1) |
| `market_trade_details` | on | 「足りないカード」でボットのゲームページも読む (1.9.1) |
| `market_trade_hours` | 6 | ボットの在庫を使う時間（時間） (1.9.1) |
| `inventory_filter` | {} | フィルター (1.9.3) |
| `inventory_protect` | [] | 保護する / 解除する (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | 「すべて売る」に含めるもの (1.9.3) |
| `inventory_keep_copies` | 0 | 各アイテムの手元に残す数 (1.9.3) |
| `inventory_keep_foil` | off | フォイルカードは販売しない (1.9.3) |
| `inventory_min_price` | 0.03 | 購入者が支払う最低価格 (1.9.3) |
| `inventory_review_above` | 2.0 | この価格を超えたら1個ずつ（0 = オフ） (1.9.3) |
| `inventory_daily_items` | 0 | 1日の最大個数（0 = 無制限） (1.9.3) |
| `inventory_daily_value` | 0.0 | 1日の最大金額（0 = 無制限） (1.9.3) |
| `inventory_fresh_hours` | 6 | 売る前に、これより古い価格を取り直す（時間） (1.9.3) |
| `inventory_autoload` | on | このページを開いたらインベントリを読み込む (1.9.3) |
| `inventory_autoprice` | off | 読み込み直後に価格を取得する (1.9.3) |
| `inventory_skip_games` | "" | これらのゲームのインベントリを読み込まない（AppID） (1.9.3) |
| `inventory_load_pause` | 3.0 | インベントリ間の待ち時間（秒） (1.9.3) |
| `inventory_double` | market | ダブルクリック (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | 列 (1.9.3) |
| `inventory_old_prices` | on | 新しい価格が来るまで古い価格を（灰色で）表示する (2.3.8) |
| `inventory_worth` | on | インベントリの価値を 1 日 1 回書き留める (2.3.8) |
| `inventory_history_auto` | off | 価格と一緒に推移も読み込む（アイテムごとに質問が 1 つ増えます） (2.3.8) |
| `inventory_update_days` | 1 | 自分のアイテム（内容と価格） (2.4.4) |
| `inventory_history_hours` | 168 | 推移をもう一度聞くまでの時間（時間） (2.3.8) |
| `inventory_history_days` | 0 | アイテムごとに残す推移の日数（0 = すべて） (2.3.8) |
| `inventory_log_keep` | off | 保存する期間 (2.4.0) |
| `inventory_log_own_days` | 60 | 自分で決める日数（それより古い記録は削除されます） (2.4.0) |
| `inventory_log_counts` | on | 個数が変わったら記録する (2.4.0) |
| `inventory_log_prices` | on | 価格が変わったら記録する (2.4.0) |
| `inventory_log_step` | change | 価格をどれだけ細かく追うか (2.4.0) |
| `inventory_log_auto_hours` | 24 | インベントリを自動で読み込む間隔（時間、0 = 「読み込む」を押したときだけ） (2.4.0) |
| `inventory_log_auto_prices` | off | そのとき価格も問い合わせる（アイテムごとに 1 回） (2.4.0) |
| `inventory_log_items` | {} | このアイテムの保存 (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / 自動 | セールアラーム |
| `wp_scope` | `all` | ウィッシュリストとセール通知 – 知らせる対象: `all` = リストの全ゲーム / `own` = 希望価格を決めたゲームのみ (3.3.3) |
| `wp_low` | `off` | ウィッシュリストとセール通知 – 全ゲーム：最安値のときも: `off` = いいえ / `match` = 並んだとき / `new` = 更新したときだけ (3.3.3) |
| `wp_ends` | 0 | ウィッシュリストとセール通知 – セール終了の … 時間前に知らせる（0 = しない） [0–168] (3.3.3) |
| `wp_desktop` | オン | ウィッシュリストとセール通知 – この PC に通知 (3.3.3) |
| `wp_phone` | オン | ウィッシュリストとセール通知 – スマホに通知 (3.3.3) |
| `savegame_dir` / `savegame_keep` | データフォルダー / 10 | セーブデータ |
| `asv_on` | オフ | セーブデータの自動バックアップ – プレイ後にバックアップ (3.3.4) |
| `asv_keep` | 5 | セーブデータの自動バックアップ – ゲームごとの自動バックアップ数 (0 = すべて) [0–999] (3.3.4) |
| `asv_scope` | `all` | セーブデータの自動バックアップ – 対象のゲーム: `all` = プレイするすべてのゲーム / `only` = リストのゲームだけ / `except` = リスト以外のすべて (3.3.4) |
| `asv_games` | `[]` | セーブデータの自動バックアップ – ゲームのリスト (AppID) (3.3.4) |
| `asv_wait` | 20 | セーブデータの自動バックアップ – ゲーム終了後に待つ秒数 [5–600] (3.3.4) |
| `asv_start` | オフ | セーブデータの自動バックアップ – ゲーム開始時にもバックアップ (3.3.4) |
| `asv_every` | 0 | セーブデータの自動バックアップ – プレイ中も … 分ごと (0 = しない) [0–240] (3.3.4) |
| `asv_min` | 0 | セーブデータの自動バックアップ – … 分以上プレイした場合のみ [0–120] (3.3.4) |
| `asv_days` | 0 | セーブデータの自動バックアップ – 自動バックアップを … 日後に削除 (0 = しない) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | セーブデータの自動バックアップ – セーブデータが … MB を超えるゲームは除外 [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | セーブデータの自動バックアップ – 自動バックアップ全体の容量 (MB、0 = 制限なし) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | セーブデータの自動バックアップ – 自動バックアップの通知: `trouble` = 問題があったときだけ / `all` = バックアップのたびに / `none` = しない (3.3.4) |
| `asv_desktop` | オン | セーブデータの自動バックアップ – この PC に通知 (3.3.4) |
| `asv_phone` | オン | セーブデータの自動バックアップ – スマホに通知 (3.3.4) |
| `lv_on` | オフ | Steam レベル – レベルを定期的に確認する (3.3.5) |
| `lv_hours` | 12 | Steam レベル – 確認の間隔（時間） [1–168] (3.3.5) |
| `lv_goal` | `next` | Steam レベル – 目標: `next` = 次のレベル / `ten` = 次の 10 の倍数（ショーケース追加） / `own` = 自分で決めたレベル (3.3.5) |
| `lv_own` | 100 | Steam レベル – 自分の目標レベル [1–5000] (3.3.5) |
| `lv_badge` | 5 | Steam レベル – バッジをこのレベルまで作る [1–5] (3.3.5) |
| `lv_foil` | オフ | Steam レベル – Foil バッジも含める（高価） (3.3.5) |
| `lv_skip_drops` | オン | Steam レベル – まだ無料でカードが出るゲームを除く (3.3.5) |
| `lv_step` | 0 | Steam レベル – バッジ 1 レベルの上限額（0 = 制限なし） [0–1000] (3.3.5) |
| `lv_budget` | 0 | Steam レベル – 合計の上限額（0 = 制限なし） [0–100000] (3.3.5) |
| `lv_sets` | 10 | Steam レベル – 一度に計算するセット数 [1–200] (3.3.5) |
| `lv_tell` | `up` | Steam レベル – お知らせ: `up` = レベルが上がるたび / `goal` = 自分の目標に達したときだけ / `none` = しない (3.3.5) |
| `lv_desktop` | オン | Steam レベル – この PC に通知 (3.3.5) |
| `lv_phone` | オン | Steam レベル – スマホに通知 (3.3.5) |
| `sc_on` | オフ | Steam チェック – Steam を定期的にチェックする (3.3.7) |
| `sc_tell` | `changed` | Steam チェック – 通知する内容: `changed` = Steam が何かを変えたときだけ / `all` = ログイン切れ、キーの誤り、障害のときも / `none` = 通知しない (3.3.7) |
| `sc_hours` | 24 | Steam チェック – 確認の間隔（時間） [1–336] (3.3.7) |
| `sc_sure` | 2 | Steam チェック – 連続何回で知らせるか [1–5] (3.3.7) |
| `sc_well` | オン | Steam チェック – 元に戻ったときも知らせる (3.3.7) |
| `sc_pause` | 1 | Steam チェック – 質問の間隔（秒） [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Steam チェック – 遅いとみなす秒数（0 = なし） [0–60] (3.3.7) |
| `sc_probes` | `all` | Steam チェック – Steam に尋ねること: `price` = ストアの価格 / `dlcs` = ゲームの DLC (3.4.9) / `details` = ゲームの詳細 / `page` = ゲームのストアページ / `search` = 無料ゲームの検索 / `tags` = タグの名前 / `rare` = 実績のレア度 / `sets` = 実績リストとセット / `news` = ゲームのニュース / `players` = ゲームを遊んでいる人数 (3.5.2) / `mods` = ワークショップ MOD のバージョン (3.5.9) / `servers` = Steam サーバーの一覧 / `market` = マーケットの価格 / `library` = あなたのゲームとプレイ時間 / `counts` = ゲームごとの実績 / `trophies` = 実績の珍しさ (3.4.3) / `level` = レベルとバッジ / `profile` = あなたのプロフィール / `wishes` = ウィッシュリスト / `friends` = フレンドリスト / `owned` = アカウントの所有物 / `licences` = あなたのライセンス / `history` = 購入履歴 / `cloud` = Steam クラウドのファイル (3.5.3) / `badges` = バッジページとカード / `inventory` = インベントリ / `wallet` = ウォレットの通貨と手数料 / `listings` = マーケットの出品 / `boosters` = ブースターパック作成ページ / `family` = Steam ファミリー / `devices` = Steam にログイン中の機器 (3.3.7) |
| `sc_desktop` | オン | Steam チェック – この PC に通知 (3.3.7) |
| `sc_phone` | オン | Steam チェック – スマホに通知 (3.3.7) |
| `ssg_on` | オフ | スクリーンショットを自動コピー – 新しいスクリーンショットを自動でコピーする (3.3.8) |
| `ssg_dir` | `""` | スクリーンショットを自動コピー – コピー先のフォルダー. 空欄 = ピクチャ内の「Steam-Screenshots」。Proton Drive や OneDrive など、クラウドが同期するフォルダーを選ぶと、画像は自動でそこにも届きます。 (3.3.8) |
| `ssg_layout` | `game` | スクリーンショットを自動コピー – コピーの分け方: `game` = ゲームごとに 1 フォルダー / `game_year` = ゲーム → 年 / `year_game` = 年 → ゲーム / `month` = 月ごとに 1 フォルダー / `flat` = すべて 1 つのフォルダーに (3.3.8) |
| `ssg_scope` | `all` | スクリーンショットを自動コピー – 対象のゲーム: `all` = プレイするすべてのゲーム / `only` = リストのゲームだけ / `except` = リスト以外のすべて (3.3.8) |
| `ssg_games` | `[]` | スクリーンショットを自動コピー – ゲームのリスト (AppID) (3.3.8) |
| `ssg_play` | オン | スクリーンショットを自動コピー – ゲームを終了したときに確認する (3.3.8) |
| `ssg_wait` | 10 | スクリーンショットを自動コピー – ゲーム終了後に待つ秒数 [5–600] (3.3.8) |
| `ssg_every` | 60 | スクリーンショットを自動コピー – さらに … 分ごとに確認する（0 = しない） [0–1440] (3.3.8) |
| `ssg_start` | オン | スクリーンショットを自動コピー – プログラムの起動後にも確認する (3.3.8) |
| `ssg_past` | オン | スクリーンショットを自動コピー – 以前の画像もコピーする (3.3.8) |
| `ssg_readable` | オン | スクリーンショットを自動コピー – ゲーム名と日付でファイル名を付ける (3.3.8) |
| `ssg_hidden` | オフ | スクリーンショットを自動コピー – 非表示のゲームの画像もコピーする (3.3.8) |
| `ssg_accounts` | オフ | スクリーンショットを自動コピー – この PC のすべての Steam アカウントの画像 (3.3.8) |
| `ssg_free_mb` | 1000 | スクリーンショットを自動コピー – ドライブに最低 … MB の空きを残す（0 = 確認しない） [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | スクリーンショットを自動コピー – コピーしたスクリーンショットの通知: `trouble` = 問題があったときだけ / `all` = 何かをコピーするたび / `none` = しない (3.3.8) |
| `ssg_desktop` | オン | スクリーンショットを自動コピー – この PC に通知 (3.3.8) |
| `ssg_phone` | オン | スクリーンショットを自動コピー – スマホに通知 (3.3.8) |
| `room_on` | オフ | 空きの少ないドライブを空ける – ドライブを見守り、残りが少なくなったら知らせる (3.4.0) |
| `room_mode` | `gb` | 空きの少ないドライブを空ける – 残りが少ないとみなす条件: `gb` = 指定した GB 未満 / `percent` = ドライブの割合で指定 (3.4.0) |
| `room_gb` | 50 | 空きの少ないドライブを空ける – 空きが … GB 未満になったら知らせる [1–100000] (3.4.0) |
| `room_percent` | 10 | 空きの少ないドライブを空ける – 空きが … % 未満になったら知らせる [1–90] (3.4.0) |
| `room_goal` | 100 | 空きの少ないドライブを空ける – 最終的に空けたい GB [1–100000]. 必要な分のゲームだけに印を付けます。小さなドライブでは最大 90 % までにします。 (3.4.0) |
| `room_order` | `mix` | 空きの少ないドライブを空ける – 先に提案するもの: `mix` = 大きくて長く遊んでいない / `old` = 最も長く遊んでいない / `size` = 最も大きい / `hours` = 自分のプレイ時間が最も短い (3.4.0) |
| `room_real` | オン | 空きの少ないドライブを空ける – 先に放置した分を差し引く. 差し引けるのは、このプログラムが記録した分だけです。オフにすると、昨日放置したゲームは昨日遊んだものとして扱われます。 (3.4.0) |
| `room_rest` | 90 | 空きの少ないドライブを空ける – 直近 … 日に実際に遊んだゲームは残す（0 = 気にしない） [0–3650] (3.4.0) |
| `room_fresh` | 14 | 空きの少ないドライブを空ける – 未プレイのゲームはインストールや更新から … 日間残す [0–365] (3.4.0) |
| `room_hours` | 0 | 空きの少ないドライブを空ける – 自分で … 時間以上遊んだゲームは残す（0 = 気にしない） [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | 空きの少ないドライブを空ける – … MB 未満のゲームは提案しない [0–1000000] (3.4.0) |
| `room_leftovers` | オン | 空きの少ないドライブを空ける – Steam の消し忘れを先に数える. もうインストールされていないゲームのシェーダーキャッシュ、ワークショップのファイル、ダウンロードです。残りファイルのタブからごみ箱へ移すと、消すゲームが減ります。 (3.4.0) |
| `room_never` | `[]` | 空きの少ないドライブを空ける – これらのゲームは提案しない. AppID をカンマ区切りで入力します。ウィンドウの一覧とスマホアプリにも専用ボタンがあります。 (3.4.0) |
| `room_skip` | `""` | 空きの少ないドライブを空ける – これらのドライブは対象外にする. 例: D: または /media/games。複数はセミコロンで区切ります。 (3.4.0) |
| `room_every` | 60 | 空きの少ないドライブを空ける – … 分ごとに確認する [5–1440] (3.4.0) |
| `room_again` | 7 | 空きの少ないドライブを空ける – … 日後にもう一度知らせる（0 = 一度だけ） [0–365] (3.4.0) |
| `room_desktop` | オン | 空きの少ないドライブを空ける – この PC に通知 (3.4.0) |
| `room_phone` | オン | 空きの少ないドライブを空ける – スマホに通知 (3.4.0) |
| `diary_on` | オン | プレイ日記 – 日記をつける (3.4.1) |
| `diary_min` | 3 | プレイ日記 – これより短いセッションは数えない（分） [0–120] (3.4.1) |
| `diary_gap` | 10 | プレイ日記 – … 分までの休憩は同じセッションとみなす [0–240]. 再起動やクラッシュのためです。休憩そのものはプレイ時間に含みません。 (3.4.1) |
| `diary_break` | 0 | プレイ日記 – … 分後に休憩を知らせる（0 = しない） [0–1440] (3.4.1) |
| `diary_limit` | 0 | プレイ日記 – 1 日に … 分遊んだら知らせる（0 = しない） [0–1440] (3.4.1) |
| `diary_report` | `none` | プレイ日記 – まとめを送る: `none` = しない / `week` = 毎週月曜日 / `month` = 毎月 1 日 (3.4.1) |
| `diary_max` | 24 | プレイ日記 – これより長いセッションは数えない（時間） [0–168]. ゲームの閉じ忘れ対策です。0 = すべて数えます。 (3.4.1) |
| `diary_day` | 0 | プレイ日記 – 1 日の始まり（… 時） [0–12]. 5 にすると、4 時まで遊んだ夜は前日の夜として数えます。 (3.4.1) |
| `diary_never` | `[]` | プレイ日記 – 日記に書かないゲーム. AppID をコンマで区切ります。例：一日中動いている Steam のソフト。 (3.4.1) |
| `diary_keep` | 0 | プレイ日記 – … 日後にセッションを忘れる [0–36500]. 0 = ずっと残します。忘れたものは元に戻せません。 (3.4.1) |
| `diary_break_again` | 30 | プレイ日記 – … その後 … 分ごとに再通知（0 = 1 回だけ） [0–1440] (3.4.1) |
| `diary_hour` | 9 | プレイ日記 – まとめは … 時以降 [0–23] (3.4.1) |
| `diary_desktop` | オン | プレイ日記 – この PC に通知 (3.4.1) |
| `diary_phone` | オン | プレイ日記 – スマホに通知 (3.4.1) |
| `trophy_own` | オフ | トロフィー棚 – このプログラムを使っていないゲームだけ. 実績モードが動いたことのあるゲームや完了したゲームを、プログラムが覚えている範囲で除きます。 (3.4.3) |
| `trophy_on` | オフ | トロフィー棚 – 新しいものを自動で探す (3.4.3) |
| `trophy_hours` | 24 | トロフィー棚 – … 時間ごとに確認 [1–336] (3.4.3) |
| `trophy_tell` | `none` | トロフィー棚 – 珍しいものが増えたら知らせる: `none` = 知らせない / `own` = このプログラムを使っていないゲームだけ / `all` = すべてのゲーム (3.4.3) |
| `trophy_rare` | 5 | トロフィー棚 – 通知する珍しさ：プレイヤーの … % まで [0.1–50] (3.4.3) |
| `trophy_secret` | オン | トロフィー棚 – 隠し実績の説明を表示 (3.4.3) |
| `trophy_zero` | オン | トロフィー棚 – 0.0 % の実績も数える. 実績が追加されたばかりのときや数値が壊れているときも、Steam は 0.0 % と表示します。 (3.4.3) |
| `trophy_per_game` | 0 | トロフィー棚 – 一覧は 1 ゲームにつき … 個まで [0–50]. 0 = 各ゲームで最も珍しい 50 個。合計には常にすべてが入ります。 (3.4.3) |
| `trophy_most` | 0 | トロフィー棚 – 実績が … 個より多いゲームを除く [0–10000]. 0 = 制限なし。何もしなくても数千個もらえるゲームがあります。 (3.4.3) |
| `trophy_skip` | `[]` | トロフィー棚 – 除くゲーム. AppID をコンマで区切ります。一覧にも合計にも入りません。 (3.4.3) |
| `trophy_days` | 30 | トロフィー棚 – 割合を … 日後に読み直す [1–365]. その間は、新しい実績のあるゲームだけを問い合わせます。大きなライブラリでは待ち時間が大きく減ります。 (3.4.3) |
| `trophy_batch` | 50 | トロフィー棚 – Steam への 1 回の問い合わせのゲーム数 [5–100] (3.4.3) |
| `trophy_pause` | 1 | トロフィー棚 – 問い合わせの間隔（秒） [0.5–30] (3.4.3) |
| `trophy_desktop` | オン | トロフィー棚 – この PC に通知 (3.4.3) |
| `trophy_phone` | オン | トロフィー棚 – スマホに通知 (3.4.3) |
| `pile_on` | オン | 積みゲーの山 – 山を見張る. 1 日に数回確認し、グラフとお知らせのために 1 日 1 回、山の高さを記録します。Steam には何も問い合わせません。 (3.4.4) |
| `pile_touch` | 15 | 積みゲーの山 – 本当に遊んだ時間が … 分未満 = 未プレイ [0–600] (3.4.4) |
| `pile_rest` | 60 | 積みゲーの山 – … 日遊ばないと放置中とみなす [1–3650] (3.4.4) |
| `pile_time` | `main` | 積みゲーの山 – 基準にするクリア時間: `main` = ストーリー（推奨） / `extra` = ストーリー＋寄り道 / `full` = すべて（100 %）. ない場合は一番近い別の時間を使います。自分で入力した時間が常に優先されます。 (3.4.4) |
| `pile_done` | 100 | 積みゲーの山 – クリア時間の … % からクリア済み [10–500]. エンドロールを見たかどうかは Steam ではわからないため、時間で判断します。違うゲームは一覧で手動で設定してください。 (3.4.4) |
| `pile_full` | オン | 積みゲーの山 – 全実績 = 極めた. 自分で解除した場合だけです。このプログラムが実績を解除したゲームと、一度も遊んでいないゲームは数えません。 (3.4.4) |
| `pile_guess` | 0 | 積みゲーの山 – 時間がわからないゲームは … 時間とみなす（0 = 不明のまま） [0–1000]. 残り時間と「クリア済み」の判定に使います。この時間には ~ が付きます。 (3.4.4) |
| `pile_igdb` | オン | 積みゲーの山 – 足りない時間を IGDB に問い合わせる. 自分の無料 IGDB キーがある場合だけです（ライブラリのクリア時間と同じキー）。ない場合は、保存済みの時間と自分の時間だけを使います。 (3.4.4) |
| `pile_going` | オン | 積みゲーの山 – 今遊んでいるゲームも山に含める (3.4.4) |
| `pile_free` | オフ | 積みゲーの山 – 無料ゲームも数える (3.4.4) |
| `pile_family` | オフ | 積みゲーの山 – Steam ファミリーから借りたゲームも数える (3.4.4) |
| `pile_never` | `[]` | 積みゲーの山 – 山に入れないゲーム. コンマ区切りの AppID。例：ベンチマークやツール。 (3.4.4) |
| `pile_order` | `near` | 積みゲーの山 – 次にクリアするもの: `near` = 一番進んでいるものから / `short` = 早く終わるものから / `old` = 一番長く待っているものから / `long` = 残りが長いものから (3.4.4) |
| `pile_next_max` | 0 | 積みゲーの山 – 残り … 時間以下のゲームだけを提案する（0 = すべて） [0–10000] (3.4.4) |
| `pile_pace` | 0 | 積みゲーの山 – 週に … 時間遊ぶ（0 = 計算する） [0–168]. プレイ日記から計算します。日記がまだ新しいうちは、Steam の直近 2 週間を使います。放置は遊びではありません。 (3.4.4) |
| `pile_pace_days` | 30 | 積みゲーの山 – 直近 … 日間から計算する [7–365] (3.4.4) |
| `pile_cheer` | オフ | 積みゲーの山 – ゲームをクリアしたら知らせる (3.4.4) |
| `pile_report` | `none` | 積みゲーの山 – まとめを送る: `none` = しない / `week` = 毎週月曜日 / `month` = 毎月 1 日 (3.4.4) |
| `pile_hour` | 9 | 積みゲーの山 – まとめは … 時以降 [0–23] (3.4.4) |
| `pile_desktop` | オン | 積みゲーの山 – この PC に通知 (3.4.4) |
| `pile_phone` | オン | 積みゲーの山 – スマホに通知 (3.4.4) |
| `gone_on` | オン | もう買えないゲーム – ストアを自動で見張る. これがオンのときだけ、ゲームが消えた日が分かります。Steam への問い合わせは 200 本につき 1 回で、キーもログインも不要です。 (3.4.7) |
| `gone_tell` | `none` | もう買えないゲーム – 通知する: `none` = しない / `gone` = ゲームが消えたとき / `both` = 消えたときと戻ったとき (3.4.7) |
| `gone_order` | `newest` | もう買えないゲーム – リストの並び順: `newest` = 最近消えた順 / `name` = 名前順 / `hours` = プレイ時間の長い順 (3.4.7) |
| `gone_wishes` | オフ | もう買えないゲーム – ウィッシュリストも見張る. ここから消えたゲームは、Steam ではもう買えません。リストではハートが付きます。 (3.4.7) |
| `gone_elsewhere` | オン | もう買えないゲーム – ほかの国でまだ売られているか確かめる. 見つからないゲームをアメリカのストア（アメリカではイギリス）に問い合わせます。そこで売られていれば「お住まいの国では販売なし」と表示します。国はウィッシュリストの設定のものです。 (3.4.7) |
| `gone_apps` / `gone_tools` | オフ / オフ | もう買えないゲーム – ソフトウェアも含める / ツールも含める (4.0.6) |
| `gone_demos` | オフ | もう買えないゲーム – 体験版・テスト版も含める. これらは単体で販売されたことがありません。ストアページが消えると、"Playtest" や "Demo" といった名前だけが手がかりです。 (4.0.6) |
| `gone_family` | オフ | もう買えないゲーム – Steam ファミリーから借りたゲームも数える (3.4.7) |
| `gone_sure` | 12 | もう買えないゲーム – … 時間後にもう一度確かめてから数える [0–72]. Steam ストアは時々調子が悪くなります。0 = 1 回目で数えます。 (3.4.7) |
| `gone_hours` | 24 | もう買えないゲーム – … 時間ごとに確認 [6–336] (3.4.7) |
| `gone_batch` | 200 | もう買えないゲーム – Steam への 1 回の問い合わせのゲーム数 [20–200] (3.4.7) |
| `gone_pause` | 2 | もう買えないゲーム – 問い合わせの間隔（秒） [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | もう買えないゲーム – 除くゲーム. AppID をコンマで区切ります。一覧にも合計にも入りません。 (3.4.7) |
| `gone_desktop` | オン | もう買えないゲーム – この PC に通知 (3.4.7) |
| `gone_phone` | オン | もう買えないゲーム – スマホに通知 (3.4.7) |
| `addon_on` | オン | 所有ゲームの DLC – 価格を自動で最新に保つ. ゲーム 200 本ごと、DLC 200 個ごとに Steam へ 1 回問い合わせます。キーもログインも不要です。 (3.4.9) |
| `addon_tell` | `none` | 所有ゲームの DLC – 通知する: `none` = しない / `sale` = 未所持の DLC がセールになったとき / `new` = 新しい DLC が出たとき / `both` = 両方 (3.4.9) |
| `addon_cut` | 50 | 所有ゲームの DLC – この割引率（%）から [1–100] (3.4.9) |
| `addon_max` | 0 | 所有ゲームの DLC – この価格まで（0 = 制限なし） [0–1000]. お使いのストアの通貨です。通知だけに適用され、一覧には常にすべて表示されます。 (3.4.9) |
| `addon_order` | `cut` | 所有ゲームの DLC – リストの並び順: `cut` = 割引率の高い順 / `price` = 安い順 / `name` = 名前順 / `game` = ゲーム順 / `newest` = 新しい順 (3.4.9) |
| `addon_games_order` | `near` | 所有ゲームの DLC – ゲームの並び順: `near` = 不足が少ない順 / `cost` = そろえる費用の安い順 / `name` = 名前順 / `hours` = プレイ時間の長い順 (3.4.9) |
| `addon_music` | オン | 所有ゲームの DLC – サウンドトラックも数える (3.4.9) |
| `addon_soon` | オフ | 所有ゲームの DLC – 発表済みの DLC も表示 (3.4.9) |
| `addon_off` | オフ | 所有ゲームの DLC – 購入できない DLC も表示. 不足には数えません。数えると誰もゲームをそろえられなくなるためです。 (3.4.9) |
| `addon_family` | オフ | 所有ゲームの DLC – Steam ファミリーから借りたゲームも数える (3.4.9) |
| `addon_played` | 0 | 所有ゲームの DLC – プレイ時間が次以上のゲームのみ（時間） [0–10000] (3.4.9) |
| `addon_hours` | 24 | 所有ゲームの DLC – … 時間ごとに確認 [6–336] (3.4.9) |
| `addon_days` | 7 | 所有ゲームの DLC – 新しい DLC を探す間隔（日） [1–90] (3.4.9) |
| `addon_batch` | 200 | 所有ゲームの DLC – Steam への 1 回の問い合わせのゲーム数 [20–200] (3.4.9) |
| `addon_pause` | 2 | 所有ゲームの DLC – 問い合わせの間隔（秒） [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | 所有ゲームの DLC – 除くゲーム. ゲームまたは個別の DLC の AppID をカンマ区切りで入力します。一覧にも合計にも含まれません。 (3.4.9) |
| `addon_desktop` | オン | 所有ゲームの DLC – この PC に通知 (3.4.9) |
| `addon_phone` | オン | 所有ゲームの DLC – スマホに通知 (3.4.9) |
| `lo_on` | オン | 起動オプション – 自動で確認する. この PC のファイルを 1 つ読むだけで、Steam には何も問い合わせません。 (3.5.0) |
| `lo_auto` | オン | 起動オプション – Steam が閉じたらすぐ変更を書き込む. オフの場合は「今すぐ書き込む」を押すまで待ちます。このために Steam を終了することはありません。 (3.5.0) |
| `lo_notice` | オン | 起動オプション – このプログラム以外での変更を記録する. オフにすると、Steam が忘れたものは元に戻せません。 (3.5.0) |
| `lo_order` | `name` | 起動オプション – リストの並び順: `name` = 名前順 / `hours` = プレイ時間の長い順 / `changed` = 最近変更した順 (3.5.0) |
| `lo_minutes` | 60 | 起動オプション – … 分ごとに確認 [5–1440] (3.5.0) |
| `lo_wait` | 10 | 起動オプション – Steam 終了後 … 秒待つ [0–120] (3.5.0) |
| `lo_hints` | オン | 起動オプション – 間違いらしいものを知らせる. 閉じていない引用符、重複した語、%command% の不足などです。あくまでヒントで、ゲームが何を理解するかはゲームにしかわかりません。 (3.5.0) |
| `lo_tools` | オフ | 起動オプション – ライブラリにないものも含める. 返金したゲームやツールの起動オプションは残りがちです。ここでは Steam は番号しか示しません。 (3.5.0) |
| `lo_keep` | 365 | 起動オプション – 変更を … 日間保存（0 = 無期限） [0–3650] (3.5.0) |
| `lo_backups` | 10 | 起動オプション – Steam のファイルのコピー数 [1–50]. 書き込みのたびに 1 つ作り、数を超えると最も古いものを消します。 (3.5.0) |
| `lo_desktop` | オン | 起動オプション – この PC に通知 (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | 起動オプション – テンプレートとして保存 (3.5.0) |
| `players_on` | オン | プレイヤー数 – 自動で確認する. Steam は 1 回の問い合わせで 1 本分しか答えません。そのため大きなライブラリは、キーもログインも使わず、1 日の中で少しずつ問い合わせます。 (3.5.2) |
| `players_hours` | 24 | プレイヤー数 – … 時間ごとに確認 [3–336] (3.5.2) |
| `players_tell` | `none` | プレイヤー数 – 通知する: `none` = しない / `wake` = ゲームが目を覚ましたとき / `fall` = ゲームが眠りについたとき / `both` = 両方 (3.5.2) |
| `players_order` | `most` | プレイヤー数 – リストの並び順: `most` = 人数の多い順 / `least` = 人数の少ない順 / `change` = 差の大きい順 / `name` = 名前順 / `hours` = プレイ時間の長い順 (3.5.2) |
| `players_tiny` | 20 | プレイヤー数 – ほとんどいない: … 人未満 [2–1000] (3.5.2) |
| `players_big` | 10000 | プレイヤー数 – 大にぎわい: … 人以上 [100–1000000] (3.5.2) |
| `players_rise` | 200 | プレイヤー数 – 目を覚ます: 普段より … % 以上多い [20–5000] (3.5.2) |
| `players_fall` | 70 | プレイヤー数 – 眠りにつく: 普段より … % 以上少ない [20–95] (3.5.2) |
| `players_least` | 50 | プレイヤー数 – … さらに最低この人数の差 [1–100000]. そうしないと、1 人が 4 人になっただけで 300 % の殺到になってしまいます。 (3.5.2) |
| `players_days` | 14 | プレイヤー数 – 普段の人数 = 直近 … 日の中央値 [3–60]. ゲームの普段の人数を言えるようになるには、自前の記録が 3 日分必要です。 (3.5.2) |
| `players_sure` | 3 | プレイヤー数 – … 時間後も同じなら数える [0–72]. 朝の 4 時はどのゲームも静かです。0 = 最初の確認で数えます。 (3.5.2) |
| `players_played` | オフ | プレイヤー数 – 遊んだことのあるゲームだけ (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | オフ / オフ / オフ | プレイヤー数 – ソフトウェアも含める / ツールも含める / 体験版も含める (4.0.6) |
| `players_family` | オン | プレイヤー数 – Steam ファミリーから借りたゲームも数える (3.5.2) |
| `players_skip` | `[]` | プレイヤー数 – 除くゲーム. AppID をコンマで区切ります。一覧にも合計にも入りません。 (3.5.2) |
| `players_batch` | 200 | プレイヤー数 – 1 回に確認する本数 [20–2000]. 自動確認はこの本数だけ問い合わせ、続きは 15 分後です。ボタンを押すとすべて問い合わせます。 (3.5.2) |
| `players_pause` | 1.5 | プレイヤー数 – 問い合わせの間隔（秒） [0.5–30] (3.5.2) |
| `players_keep` | 60 | プレイヤー数 – 毎日の人数を … 日間保存 [7–365] (3.5.2) |
| `players_desktop` | オン | プレイヤー数 – この PC に通知 (3.5.2) |
| `players_phone` | オン | プレイヤー数 – スマホに通知 (3.5.2) |
| `cl_on` | オン | Steam クラウドのセーブデータ – 一覧を最新に保つ. 無料パッケージ用の Web ログインが必要です。Steam への問い合わせは毎回 1 件だけです。 (3.5.3) |
| `cl_days` | 3 | Steam クラウドのセーブデータ – … 日ごとに確認 [1–90] (3.5.3) |
| `cl_copy` | オフ | Steam クラウドのセーブデータ – 新しいファイルと変更されたファイルを自動でコピーする. 初回は時間がかかることがあります。ゲームごとに 1 件の問い合わせ、ファイルごとに 1 回のダウンロードが必要です。 (3.5.3) |
| `cl_dir` | `""` | Steam クラウドのセーブデータ – コピー先のフォルダー. 空欄 = ドキュメント内の「Steam-Cloud」。ゲームごとにフォルダーが作られます。 (3.5.3) |
| `cl_scope` | `all` | Steam クラウドのセーブデータ – 対象のゲーム: `all` = クラウドにファイルがあるすべて / `only` = リストのゲームだけ / `except` = リスト以外のすべて / `absent` = この PC に未インストールのゲームのみ (3.5.3) |
| `cl_games` | `[]` | Steam クラウドのセーブデータ – ゲームのリスト (AppID). カンマ区切りの数字 (例: 620, 440)。AppID はストアページのアドレスにあります。 (3.5.3) |
| `cl_hidden` | オフ | Steam クラウドのセーブデータ – 非表示のゲームのファイルもコピーする. その場合、ゲーム名がフォルダー名として誰にでも見えます。 (3.5.3) |
| `cl_keep` | 3 | Steam クラウドのセーブデータ – ファイルごとに残す古い版の数 [0–50]. ゲームのフォルダー内の「_old」に入ります。0 = 新しい版で置き換えます。 (3.5.3) |
| `cl_recheck` | 14 | Steam クラウドのセーブデータ – … 日後に各ゲームをもう一度確認 [1–365]. Steam の一覧には数と丸めた大きさしか出ません。大きさが変わらずに更新されたファイルもこれで見つかります。 (3.5.3) |
| `cl_file_mb` | 500 | Steam クラウドのセーブデータ – … MB より大きいファイルは除く [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Steam クラウドのセーブデータ – ドライブに最低 … MB の空きを残す（0 = 確認しない） [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Steam クラウドのセーブデータ – 問い合わせの間隔（秒） [0.5–30] (3.5.3) |
| `cl_order` | `size` | Steam クラウドのセーブデータ – リストの並び順: `size` = 大きい順 / `name` = 名前順 / `files` = ファイルが多い順 / `copied` = 最近コピーした順 (3.5.3) |
| `cl_tell` | `trouble` | Steam クラウドのセーブデータ – コピーしたファイルの通知: `trouble` = 問題があったときだけ / `all` = 何かをコピーするたび / `none` = しない (3.5.3) |
| `cl_desktop` | オン | Steam クラウドのセーブデータ – この PC に通知 (3.5.3) |
| `cl_phone` | オン | Steam クラウドのセーブデータ – スマホに通知 (3.5.3) |
| `jot_tell` | `none` | ゲームメモ – 思い出させる: `none` = しない / `start` = ゲームの開始時 / `stop` = ゲームの終了時 / `both` = 両方. ゲームの開始時にメモが表示され、終了時にはどこまで進んだかを尋ねます。このプログラムが放置稼働しているゲームは対象外です。 (3.5.5) |
| `jot_scale` | `stars` | ゲームメモ – 評価の表し方: `stars` = 星 5 つ（半分も可） / `ten` = 1～10 / `hundred` = 1～100 (3.5.5) |
| `jot_order` | `changed` | ゲームメモ – リストの並び順: `changed` = 最近変更した順 / `name` = 名前順 / `rating` = 評価の高い順 / `hours` = プレイ時間の長い順 (3.5.5) |
| `jot_pinned` | オフ | ゲームメモ – 固定したゲームだけ知らせる (3.5.5) |
| `jot_known` | オフ | ゲームメモ – 終了時は、すでにメモがあるゲームだけ尋ねる (3.5.5) |
| `jot_after` | 10 | ゲームメモ – この分数以上遊んだときだけ尋ねる [0–600] (3.5.5) |
| `jot_again` | 60 | ゲームメモ – 同じメモを再び表示するまでの最短時間（分） [0–1440] (3.5.5) |
| `jot_show` | 300 | ゲームメモ – お知らせに表示するメモの文字数 [20–1000] (3.5.5) |
| `jot_never` | `[]` | ゲームメモ – これらのゲームは知らせない（AppID をカンマ区切りで） (3.5.5) |
| `jot_desktop` | オン | ゲームメモ – この PC に通知 (3.5.5) |
| `jot_phone` | オフ | ゲームメモ – スマホに通知. お知らせにはゲーム名とメモがあることだけが載ります。書いた内容は含まれません。 (3.5.5) |
| `shops_on` | オフ | ほかのストアのゲーム – リストを自動で読む. 通知を使うときだけ必要です。オフのときは、ページを開くとファイルを読みます。 (3.5.6) |
| `shops_hours` | 24 | ほかのストアのゲーム – … 時間ごとに確認 [1–336] (3.5.6) |
| `shops_tell` | `none` | ほかのストアのゲーム – 通知する: `none` = しない / `double` = 同じゲームを二重に持っているとき / `wish` = 欲しいゲームを別の場所ですでに持っているとき / `both` = 両方 (3.5.6) |
| `shops_order` | `name` | ほかのストアのゲーム – リストの並び順: `name` = 名前順 / `shop` = ストア順 / `hours` = プレイ時間の長い順 (3.5.6) |
| `shops_epic` | オン | ほかのストアのゲーム – Epic Games Launcher. インストール済みのゲームと、たいていは Epic ライブラリの残りも分かります。 (3.5.6) |
| `shops_galaxy` | オン | ほかのストアのゲーム – GOG Galaxy (3.5.6) |
| `shops_linked` | オン | ほかのストアのゲーム – GOG Galaxy に連携したものも. Galaxy で Epic、Xbox、Ubisoft などを連携していれば、そのゲームも一覧に入ります。Steam は除きます。 (3.5.6) |
| `shops_heroic` | オン | ほかのストアのゲーム – Heroic Games Launcher. Epic、GOG、Amazon に対応。Linux と Mac でも使えます。 (3.5.6) |
| `shops_amazon` | オン | ほかのストアのゲーム – Amazon Games (3.5.6) |
| `shops_loose` | オン | ほかのストアのゲーム – 比べるときに版の違いを無視する. 名前の後ろの「Ultimate Edition」や「GOTY」は数えません。そうした一致には「おそらく」が付きます。リマスターは別のゲームのままです。 (3.5.6) |
| `shops_family` | オフ | ほかのストアのゲーム – Steam ファミリーから借りたゲームも数える (3.5.6) |
| `shops_wishes` | オン | ほかのストアのゲーム – Steam のウィッシュリストと比べる. このプログラムが最後に読んだウィッシュリストを使います。Steam には問い合わせません。 (3.5.6) |
| `shops_apart` | `[]` | ほかのストアのゲーム – これらのゲームは比べない. たまたま同じ名前のゲームを、カンマ区切りで入力します。リストの右クリックでも同じことができます。 (3.5.6) |
| `shops_desktop` | オン | ほかのストアのゲーム – この PC に通知 (3.5.6) |
| `shops_phone` | オン | ほかのストアのゲーム – スマホに通知 (3.5.6) |
| `comp_on` | オン | ゲームと一緒に使うプログラム – プログラムを自動で起動・終了する. オフ: 何も起動しなくなります。今開いているものは、ゲーム後に閉じます。 (3.5.8) |
| `comp_linger` | 15 | ゲームと一緒に使うプログラム – ゲーム後に待つ秒数 [0–600]. この時間内にゲームが落ちて再起動しても、プログラムは開いたままです。 (3.5.8) |
| `comp_grace` | 10 | ゲームと一緒に使うプログラム – 終了を待つ秒数 [1–120]. 過ぎると「閉じられなかった」扱いです。強制終了は、そう選んだプログラムだけです。 (3.5.8) |
| `comp_keep` | 100 | ゲームと一緒に使うプログラム – 履歴の件数（0 = なし） [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | ゲームと一緒に使うプログラム – 通知する: `none` = しない / `trouble` = 問題があったときだけ / `all` = 起動と終了のたび (3.5.8) |
| `comp_never` | `[]` | ゲームと一緒に使うプログラム – プログラムを起動しないゲーム（AppID、カンマ区切り） (3.5.8) |
| `comp_desktop` | オン | ゲームと一緒に使うプログラム – この PC に通知 (3.5.8) |
| `comp_phone` | オフ | ゲームと一緒に使うプログラム – スマホに通知 (3.5.8) |
| `mods_on` | オン | ワークショップの MOD – MOD を見守る. MOD 100 個ごとに Steam へ 1 回の問い合わせ。キーもログインも不要です。 (3.5.9) |
| `mods_hours` | 12 | ワークショップの MOD – … 時間ごとに確認 [1–336] (3.5.9) |
| `mods_fresh` | 14 | ワークショップの MOD – 最近更新とみなす日数 [1–365] (3.5.9) |
| `mods_sure` | 6 | ワークショップの MOD – 消えた MOD は … 時間後に通知 [0–72]. それまでに二度目の確認でも同じ結果になる必要があります。作業中だけ一時的に MOD を隠す作者もいます。 (3.5.9) |
| `mods_skip` | `[]` | ワークショップの MOD – これらのゲームの MOD を除外. カンマ区切りの数字 (例: 620, 440)。AppID はストアページのアドレスにあります。 (3.5.9) |
| `mods_copy` | オフ | ワークショップの MOD – 新しい MOD と変更された MOD を自動でコピー. MOD 自体と同じだけの空き容量がさらに必要です。どれくらいかは一覧に表示されます。 (3.5.9) |
| `mods_dir` | `` | ワークショップの MOD – コピー先のフォルダー. 空欄 = ドキュメント内の「Steam-Workshop」。その中にゲームごと、さらに MOD ごとのフォルダーができます。 (3.5.9) |
| `mods_scope` | `all` | ワークショップの MOD – どのゲームの MOD をコピーするか: `all` = MOD のあるすべてのゲーム / `only` = リストのゲームだけ / `except` = リスト以外のすべて (3.5.9) |
| `mods_games` | `[]` | ワークショップの MOD – ゲームのリスト (AppID). カンマ区切りの数字 (例: 620, 440)。AppID はストアページのアドレスにあります。 (3.5.9) |
| `mods_gone_only` | オフ | ワークショップの MOD – 消えた MOD だけをコピー. 容量を大きく節約できますが、プログラムが気づく前に Steam がファイルを削除してしまうことがあります。 (3.5.9) |
| `mods_hidden` | オフ | ワークショップの MOD – 非表示のゲームの MOD もコピー. その場合、ゲーム名がフォルダー名として誰にでも見えます。 (3.5.9) |
| `mods_keep` | 1 | ワークショップの MOD – MOD ごとに残す古い版の数 [0–20]. ゲームの「_old」フォルダーにあります。更新でセーブデータが壊れたときの戻り道です。0 = 新しい版が古い版を置き換えます。 (3.5.9) |
| `mods_item_mb` | 5000 | ワークショップの MOD – … MB を超える MOD を除外 [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | ワークショップの MOD – ドライブに最低 … MB の空きを残す（0 = 確認しない） [0–1000000] (3.5.9) |
| `mods_order` | `state` | ワークショップの MOD – リストの並び順: `state` = 注意が必要なものから / `changed` = 更新の新しい順 / `name` = 名前順 / `game` = ゲーム順 / `size` = 大きい順 (3.5.9) |
| `mods_tell` | `none` | ワークショップの MOD – MOD に関する通知: `none` = 知らせない / `gone` = 消えたときだけ / `update` = 更新のときだけ / `both` = 両方 (3.5.9) |
| `mods_desktop` | オン | ワークショップの MOD – この PC に通知 (3.5.9) |
| `mods_phone` | オン | ワークショップの MOD – スマホに通知 (3.5.9) |
| `dl_on` | オン | Steam のダウンロード – Steam のダウンロードを見張る. Steam がこの PC に普段から書き込んでいる内容を読み、完了したものを一覧に残します。Steam にオンラインで問い合わせることはありません。 (3.4.6) |
| `dl_yield` | オフ | Steam のダウンロード – 放置稼ぎがダウンロードに道を譲る. 放置稼ぎのせいで Steam がダウンロードを止めているときだけです。プレイ時間、実績、トレーディングカードは全部そろうまで一時停止し、その後は自動で再開します。Steam でゲーム中のダウンロードを許可していれば不要です。 (3.4.6) |
| `dl_power` | `wait` | Steam のダウンロード – ダウンロードと PC のスリープ: `off` = 関係させない / `wait` = 全部そろうまで PC は起きたまま（おすすめ） / `alone` = … ダウンロードだけの場合も、その後に電源を切れる. 最後にどうするかは「PCのスリープ」で決めます。そこで何も選ばなければ PC は起きたままになるだけです。自分で一時停止したものや Steam が後で行う予定のものは数えません。 (3.4.6) |
| `dl_tell` | `none` | Steam のダウンロード – 完了したら知らせる: `none` = 知らせない / `each` = ゲームごと / `all` = 全部そろったら 1 回 (3.4.6) |
| `dl_held` | オフ | Steam のダウンロード – Steam がダウンロードを止めていたら知らせる (3.4.6) |
| `dl_unit` | `bytes` | Steam のダウンロード – 速度の単位: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Steam のダウンロード – 止められて … 分後に対応する [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Steam のダウンロード – 道を譲るのは最長 … 分 [5–1440]. その後は放置稼ぎを再開し、別のダウンロードのときだけまた道を譲ります。譲っても何もダウンロードされなければ 15 分後に再開します。 (3.4.6) |
| `dl_yield_from` | 0 | Steam のダウンロード – 道を譲るのは … 時から [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Steam のダウンロード – … … 時まで [0–23]. 同じ時刻を 2 回指定すると終日になります。 (3.4.6) |
| `dl_every` | 15 | Steam のダウンロード – 未完了があるあいだ：… 秒ごとに確認 [5–600] (3.4.6) |
| `dl_calm` | 60 | Steam のダウンロード – それ以外：… 秒ごとに確認 [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Steam のダウンロード – … MB 以上だけ知らせる [0–1000000] (3.4.6) |
| `dl_tools` | オフ | Steam のダウンロード – Steam 自身のツールも数える（Proton、再頒布可能パッケージ） (3.4.6) |
| `dl_never` | `[]` | Steam のダウンロード – これらのゲームを無視する. AppID をカンマで区切ります。表示もお知らせもせず、放置稼ぎも道を譲りません。 (3.4.6) |
| `dl_keep` | 365 | Steam のダウンロード – 一覧を … 日間残す（0 = ずっと） [0–3650] (3.4.6) |
| `dl_desktop` | オン | Steam のダウンロード – この PC に通知 (3.4.6) |
| `dl_phone` | オン | Steam のダウンロード – スマホに通知 (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | セーブデータ (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | これらのセーブも探す (推奨) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | 自分で Steam に追加したゲーム (2.5.5) |
| `savegame_nonsteam_hidden` | true | Steam で非表示のものも含む (2.5.5) |
| `savegame_nonsteam_unknown` | true | セーブ場所が不明でも表示する (2.5.5) |
| `savegame_nonsteam_match` | folder | データベースでの検索方法 (2.5.5) |
| `savegame_nonsteam_steam_places` | false | Steam 版専用の場所も確認する (2.5.5) |
| `savegame_nonsteam_folders` | [] | 他のゲームのフォルダー (; 区切り) (2.5.5) |
| `savegame_own_games` | [] | 自分で登録したゲーム (2.5.5) |
| `savegame_registry_machine` | true | 全ユーザー共通のキーも含む (復元には管理者権限が必要) (2.5.5) |
| `savegame_registry_mode` | merge | 復元時 (2.5.5) |
| `savegame_registry_max_kb` | 10240 | 安全ブレーキ – 1 ゲームの最大 KB (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | セーブデータエディター (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 セーブデータ (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | わかりやすいセーブデータ編集、チートメニュー、MOD (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | コレクションの整理 |
| `collections_auto_rules` | [] | コレクション用の自作自動ルール (1.5.3) |
| `collections_min_size` | 2 | 組み込みルールの最小コレクション (1.5.3) |
| `store_search_facts_limit` | 200 | ストア検索の「クリア時間と ProtonDB を読み込む」1 回で問い合わせるゲーム数 (1.9.0) |
| `proton_cache_days` | 30 | 同じゲームを ProtonDB に再び問い合わせるまでの日数 (1.9.0) |
| `proton_pause_ms` | 300 | ProtonDB への 2 回の問い合わせの間隔（ミリ秒） (1.9.0) |
| `bundles_auto` | オン | リストが古くなったら自動で更新 (2.1.1) |
| `bundles_cache_hours` | 24 | 古いとみなすまで（時間） (2.1.1) |
| `bundles_full_days` | 14 | 全番号を調べ直す間隔（日） (2.1.1) |
| `bundles_pause_ms` | 500 | 問い合わせの間隔（ms） (2.1.1) |
| `bundles_limit` | 5000 | 表示する最大行数（0 = すべて、推奨 5000） (2.1.1) |
| `bundles_double` | store | ダブルクリック (2.1.1) |
| `cart_max_items` | 50 | 1 クリックの上限 (2.1.1) |
| `cart_batch` | 10 | まとめて送る件数 (2.1.1) |
| `cart_pause_ms` | 1000 | 送信の間隔（ms） (2.1.1) |
| `cart_confirm` | オン | 先に今日の価格のリストを表示する (2.1.1) |
| `cart_warn_total` | 50 | この金額を超えたらもう一度確認（€、0 = しない） (2.1.1) |
| `cart_unmark` | オン | そのあとマークを外す (2.1.1) |
| `cart_open` | browser | そのあと (2.1.1) |
| `pkgs_on` | off | パッケージカタログ全体をキャッシュする (2.1.9) |
| `pkgs_scope` | hidden | 範囲 (2.1.9) |
| `pkgs_stream` | オン | 変更されたパッケージを Steam の変更リストから更新する (2.1.9) |
| `pkgs_minutes` | 5 | 変更リストを見る間隔（分） (2.1.9) |
| `pkgs_full_days` | 30 | すべてをもう一度調べるまで（日） (2.1.9) |
| `pkgs_recent` | 100000 | 短い一巡で調べる最新のパッケージ番号の数 (2.1.9) |
| `pkgs_pause_ms` | 500 | 問い合わせの間隔（ms） (2.1.9) |
| `pkgs_single` | off | ゲームが 1 本だけのパッケージもパック検索に表示する (2.1.9) |
| `mkt_on` | off | Steam マーケット全体をキャッシュに保つ (2.3.8) |
| `mkt_scope` | all | 読み込むもの (2.3.8) |
| `mkt_auto` | on | 自動で更新 (2.3.8) |
| `mkt_days` | 7 | 更新間隔（日） (2.3.8) |
| `mkt_pause` | 5 | 質問と質問の間隔（秒） (2.3.8) |
| `mkt_rest_minutes` | 5 | 「リクエストが多すぎます」の後の休憩（分、毎回 2 倍） (2.3.8) |
| `mkt_only` | "" | このゲームだけ (AppID) (2.3.8) |
| `mkt_skip` | "" | このゲームを除く (AppID) (2.3.8) |
| `mkt_points` | 60 | アイテムごとに残す以前の価格の数 (2.3.8) |
| `mkt_results` | 1000 | 検索で表示する最大件数 (2.3.8) |
| `mkt_convert` | on | 価格を自分の通貨に換算する (2.3.8) |
| `mh_on` | off | すべてのアイテムの価格履歴を読み込む (2.4.4) |
| `mh_scope` | all | 読み込むもの (2.4.4) |
| `mh_own_first` | on | 自分のアイテムを何よりも先に (2.4.4) |
| `mh_order` | offers | 最初に読み込むもの (2.4.4) |
| `mh_days` | 0 | 履歴をSteamにもう一度問い合わせる (2.4.4) |
| `mh_keep_days` | 0 | 保存する履歴の長さ (2.4.4) |
| `mh_min_offers` | 0 | 出品数がこれ以上のアイテムだけ (2.4.4) |
| `mh_min_price` | 0.0 | この価格以上のアイテムだけ（米ドル） (2.4.4) |
| `mh_only` | "" | このゲームだけ (AppID) (2.4.4) |
| `mh_skip` | "" | このゲームを除く (AppID) (2.4.4) |
| `mh_pause` | 8 | 質問と質問の間隔（秒） (2.4.4) |
| `mh_adapt` | on | 「リクエストが多すぎます」の後は自動で遅くする (2.4.4) |
| `mh_rest_minutes` | 5 | 「リクエストが多すぎます」の後の休憩（分、毎回 2 倍） (2.4.4) |
| `mh_cap_gb` | 10 | このファイルの最大サイズ（GB） (2.4.4) |
| `mh_min_free_gb` | 5 | ドライブに必ず残す空き容量（GB） (2.4.4) |
| `swap_need` | missing | カードを交換 – もらうカード (2.6.5) |
| `swap_fair` | missing | カードを交換 – 相手がもらうカード (2.6.5) |
| `swap_keep` | 1 | カードを交換 – 各カードを手元に残す枚数 (2.6.5) |
| `swap_max` | 20 | カードを交換 – 1 つのオファーの最大交換数（0 = すべて） (2.6.5) |
| `swap_foil` | on | カードを交換 – フォイルカードも交換する（フォイルどうしのみ） (2.6.5) |
| `swap_skip_full` | on | カードを交換 – すでに最高レベルのバッジを除外する (2.6.5) |
| `swap_keep_theirs` | 1 | カードを交換 – 相手が各カードを残す枚数 (2.6.5) |
| `swap_max_loss` | 0.0 | カードを交換 – 自分のカードが高くてもよい上限（0 = 問わない） (2.6.5) |
| `swap_skip_games` | – | カードを交換 – 除外するゲーム（AppID） (2.6.5) |
| `swap_remember_days` | 3 | カードを交換 – 開いたオファーのカードを確保する日数（0 = しない） (2.6.5) |
| `swap_most` | 50 | カードを交換 – 1 回の検索の最大人数（0 = 全員） (2.6.5) |
| `swap_pause` | 8 | カードを交換 – 質問と質問の間隔（秒） (2.6.5) |
| `swap_login` | off | カードを交換 – 自分のログインで読み込む（フレンド限定のインベントリも表示） (2.6.5) |
| `swap_fill` | on | カードを交換 – トレードページのリンクにカードを含める (2.6.5) |
| `swap_only` | off | カードを交換 – 合う交換がある人だけ表示 (2.6.5) |
| `swap_hours` | 12 | カードを交換 – フレンドのカードを最新とみなす時間数 (2.6.5) |
| `swap_people` | [] | カードを交換 – 人を追加 (2.6.5) |
| `swap_hidden` | [] | カードを交換 – この人には問い合わせない (2.6.5) |
| `buy_goal` | `set` | 足りないカードを買う – 目標: `set` = 各セットを1回ずつ完成 / `level` = 選んだバッジレベルまで (4.0.1) |
| `buy_level` | 5 | 足りないカードを買う – このバッジレベルまでカードを集める [1–5] (3.2.7) |
| `buy_foil` | オフ | 足りないカードを買う – Foil バッジも含める（高価） (3.2.7) |
| `buy_min_have` | 1 | 足りないカードを買う – この種類数以上のカードを持つセットだけ（0 = 未着手も含む） [0–20] (3.2.7) |
| `buy_min_share` | 0 | 足りないカードを買う – この割合（%）以上そろったセットだけ [0–100] (3.2.7) |
| `buy_min_hours` | 0 | 足りないカードを買う – この時間以上プレイしたゲームだけ [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | 足りないカードを買う – 一度に扱うセット数（0 = すべて） [0–500] (3.2.7) |
| `buy_order` | `fewest` | 足りないカードを買う – 先に選ぶセット: `fewest` = 足りないカードが少ない順 / `cheap` = 安い順 / `played` = プレイ時間が長い順 / `name` = 名前順 (3.2.7) |
| `buy_max_card` | 0 | 足りないカードを買う – これより高いカードを含むセットを除く（0 = 制限なし） [0–1000] (3.2.7) |
| `buy_max_set` | 0 | 足りないカードを買う – 合計がこれより高いセットを除く（0 = 制限なし） [0–10000] (3.2.7) |
| `buy_budget` | 0 | 足りないカードを買う – 一度の合計をこの額までにする（0 = 制限なし） [0–100000] (3.2.7) |
| `buy_skip_drops` | オフ | 足りないカードを買う – まだ無料でカードが出るゲームを除く (3.2.7) |
| `buy_skip_games` | – | 足りないカードを買う – 除外するゲーム（AppID） (3.2.7) |
| `buy_again_days` | 1 | 足りないカードを買う – Steam で開いたセットを再び提案しない日数 [0–60] (3.2.7) |
| `buy_per_page` | 15 | 足りないカードを買う – Steam の 1 ページに載せるカードの種類数 [1–100] (3.2.7) |
| `buy_open` | オン | 足りないカードを買う – ページを開いたとき、古くなった情報を読み込む (3.2.7) |
| `buy_pause` | 3 | 足りないカードを買う – 質問と質問の間隔（秒） [1–60] (3.2.7) |
| `buy_hours` | 6 | 足りないカードを買う – カードと価格を最新とみなす時間 [1–720] (3.2.7) |
| `buy_all` | オン | 足りないカードを買う – 該当するすべてのセットの価格をバックグラウンドで少しずつ読み込む (3.9.8) |
| `buy_all_pause` | 8 | 足りないカードを買う – バックグラウンドでの質問と質問の間隔（秒） [3–120] (3.9.8) |
| `buy_all_days` | 7 | 足りないカードを買う – バックグラウンドで価格を読み直すまでの日数 [1–90] (3.9.8) |
| `fc_by` | `total` | フレンドと比較 – 順位の基準: `total` = 合計時間 / `recent` = 直近 2 週間 (3.1.2) |
| `fc_view` | `friends` | フレンドと比較 – 最初に表示: `friends` = フレンド / `together` = フレンド 1 人 / `games` = ゲームごと (3.1.2) |
| `fc_open` | オン | フレンドと比較 – ページを開いたとき、古くなった情報を読み込む (3.1.2) |
| `fc_free` | オン | フレンドと比較 – プレイした無料ゲームも数える (3.1.2) |
| `fc_private` | オン | フレンドと比較 – 時間が見えないフレンドも表示する (3.1.2) |
| `fc_played` | オフ | フレンドと比較 – 2 人ともプレイしたゲームだけ (3.1.2) |
| `fc_min_hours` | 0 | フレンドと比較 – ゲーム: この時間以上だけ (0 = すべて) [0–10000] (3.1.2) |
| `fc_skip_games` | – | フレンドと比較 – 除外するゲーム（AppID）： (3.1.2) |
| `fc_most` | 0 | フレンドと比較 – 一度に読み込むフレンドの上限 (0 = すべて) [0–2000] (3.1.2) |
| `fc_pause` | 1 | フレンドと比較 – 質問と質問の間隔（秒） [0–60] (3.1.2) |
| `fc_hours` | 24 | フレンドと比較 – フレンドの時間を最新とみなす時間数 [1–720] (3.1.2) |
| `fc_hidden` | [] | フレンドと比較 – この人には問い合わせない (3.1.2) |
| `ng_kind` | `any` | ゲームナイト – できること: `any` = すべてのマルチプレイゲーム / `online` = オンライン / `coop` = 協力プレイ / `versus` = 対戦 / `couch` = 同じソファで / `lan` = ローカルネットワーク (3.6.7) |
| `ng_show` | `any` | ゲームナイト – 持っている人: `any` = 遊べるものすべて / `all` = 全員が持っている / `share` = 1 本あれば足りる / `buy` = 誰かが持っていない (3.6.7) |
| `ng_sort` | `played` | ゲームナイト – 並び順: `played` = 合計時間が長い順 / `fresh` = あまり遊んでいない順 / `liked` = 評価が高い順 / `name` = 名前順 / `price` = 安い順 (3.6.7) |
| `ng_played` | `any` | ゲームナイト – これまでのプレイ: `any` = 新しいものも経験済みも / `new` = 全員が初めて / `known` = 全員が経験済み (3.6.7) |
| `ng_missing` | 1 | ゲームナイト – 持っていない人がこの人数以下なら購入を提案 (0 = しない) [0–10] (3.6.7) |
| `ng_price` | 0 | ゲームナイト – 1 人あたりこの価格まで購入を提案 (0 = 問わない) [0–500] (3.6.7) |
| `ng_reviews` | 0 | ゲームナイト – 評価: 好評がこのパーセント以上 (0 = 問わない) [0–100] (3.6.7) |
| `ng_share` | オン | ゲームナイト – 1 本で足りる Remote Play Together のゲームも数える (3.6.7) |
| `ng_free` | オン | ゲームナイト – 誰かがまだ追加していない無料ゲームも表示する (3.6.7) |
| `ng_most` | 2000 | ゲームナイト – ストアに問い合わせるゲームの上限 [100–20000] (3.6.7) |
| `ng_open` | オン | ゲームナイト – グループが変わったらすぐに足りない情報を読む (3.6.7) |
| `ng_names` | オン | ゲームナイト – コピーするテキストに、誰が持っていないかを書く (3.6.7) |
| `ng_skip` | – | ゲームナイト – 除外するゲーム（AppID） (3.6.7) |
| `ng_hours` | 24 | ゲームナイト – ストアの情報の有効時間 (時間) [1–168] (3.6.7) |
| `fa_by` | `unlocked` | 実績を比較 – 順位の基準: `unlocked` = 解除した実績 / `perfect` = 100 % のゲーム / `average` = 平均達成率 (3.2.6) |
| `fa_view` | `friends` | 実績を比較 – 最初に表示: `friends` = フレンド / `together` = フレンド 1 人 / `games` = ゲームごと (3.2.6) |
| `fa_show` | `all` | 実績を比較 – 1 人のフレンドで表示: `all` = すべてのゲーム / `theirs` = フレンドのほうが多い / `mine` = あなたのほうが多い (3.2.6) |
| `fa_open` | オン | 実績を比較 – ページを開いたとき、古くなった情報を読み込む (3.2.6) |
| `fa_secret` | オフ | 実績を比較 – 隠し実績の説明を表示する (3.2.6) |
| `fa_started` | オフ | 実績を比較 – 2 人とも始めたゲームだけ (3.2.6) |
| `fa_min_total` | 0 | 実績を比較 – ゲーム: 実績がこの数以上 (0 = すべて) [0–5000] (3.2.6) |
| `fa_unplayed` | オフ | 実績を比較 – プレイ時間のないゲームも問い合わせる(Steam への問い合わせが増えます) (3.2.6) |
| `fa_most` | 0 | 実績を比較 – 一度に読み込むフレンドの上限 (0 = すべて) [0–2000] (3.2.6) |
| `fa_pause` | 1 | 実績を比較 – 質問と質問の間隔（秒） [0–60] (3.2.6) |
| `fa_single` | 50 | 実績を比較 – Steam が 1 本ずつしか答えない場合: フレンドごとのゲーム数の上限 (0 = しない) [0–500] (3.2.6) |
| `fa_hours` | 72 | 実績を比較 – フレンドの実績を最新とみなす時間数 [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | 自爆モード – 安全タイマー（秒、120以上） (2.6.6) |
| `boom_what` | `idle` | 自爆モード – 自爆の種類. 「本当に」とは、「プレイ」を押したときと同じようにSteamがゲームを起動することです。ソフトウェア、ツール、更新待ちのゲーム、保護機能が除外するものは対象外です。別のランチャーで動くゲームは自分で閉じる必要があるかもしれません。 `idle` = ライブラリ全体を放置稼働 / `real` = インストール済みの全ゲームを本当に起動 / `both` = 両方：インストール済みは本当に、残りは放置 (3.0.2) |
| `boom_phone` | off | 自爆モード – スマホからこのモードを開始できる. オフ（推奨）：管理者のスマホを含め、どのスマホからも開始できません。停止はいつでも可能です。この設定はPCでのみ変更できます。 (3.0.2) |
| `boom_real_pause` | 5.0 | 自爆モード – 本物のゲーム：次の起動までの間隔（秒） (3.0.2) |
| `boom_real_max` | 0 | 自爆モード – 本物のゲーム：最大本数（0 = すべて） (3.0.2) |
| `boom_real_grace` | 10 | 自爆モード – 本物のゲーム：自分で閉じるまでの猶予（秒） (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | 自爆モード – 開始する対象 (2.6.6) |
| `boom_excluded` | off | 自爆モード – 除外したゲームも開始する (2.6.6) |
| `boom_wave` | 10 | 自爆モード – 1回にまとめて開始する本数 (2.6.6) |
| `boom_wave_pause` | 1.0 | 自爆モード – 次の開始までの間隔（秒） (2.6.6) |
| `boom_minutes` | 0 | 自爆モード – 終了までの時間（分、0 = 手動停止まで） (2.6.6) |
| `boom_min_free_mb` | 0 | 自爆モード – 緊急ブレーキ：空きメモリがこれを下回ったら終了（MB、0 = オフ） (2.6.6) |
| `boom_low_priority` | on | 自爆モード – CPUはWindowsとログを優先する (2.6.6) |
| `boom_resume` | on | 自爆モード – 終了後は以前の実行内容を再開する (2.6.6) |
| `boom_backup` | on | 自爆モード – 開始前に設定とデータベースをバックアップする (2.6.6) |
| `boom_beat_seconds` | 1.0 | 自爆モード – ログ：状態を記録する間隔（秒） (2.6.6) |
| `boom_keep_logs` | 10 | 自爆モード – 保存するログの数 (2.6.6) |
| `mw_on` | on | 価格アラーム – ウォッチリストの価格を確認する（推奨） (2.6.1) |
| `mw_minutes` | 30 | 価格アラーム – 確認する間隔（分） (2.6.1) |
| `mw_desktop` | on | 価格アラーム – この PC に通知 (2.6.1) |
| `mw_phone` | on | 価格アラーム – スマホに通知 (2.6.1) |
| `mw_quiet` | off | 価格アラーム – おやすみ時間：この間はアラームを出さない (2.6.1) |
| `mw_quiet_from` | 22 | 価格アラーム – 静かな時間の開始（時） (2.6.1) |
| `mw_quiet_to` | 8 | 価格アラーム – 静かな時間の終了（時） (2.6.1) |
| `mw_quiet_do` | later | 価格アラーム – おやすみ時間中のアラーム (2.6.1) |
| `mw_new_drop` | 10 | 価格アラーム – 何 % 下がったら知らせるか（0 = なし） (2.6.1) |
| `mw_new_rise` | 0 | 価格アラーム – 何 % 上がったら知らせるか（0 = なし） (2.6.1) |
| `mw_new_days` | 7 | 価格アラーム – 変動を数える期間 (2.6.1) |
| `mw_new_once` | off | 価格アラーム – 一度だけ知らせてオフにする (2.6.1) |
| `mw_source` | lowest | 価格アラーム – 対象の価格 (2.6.1) |
| `mw_confirm` | 1 | 価格アラーム – 連続で何回確認できたら知らせるか (2.6.1) |
| `mw_rearm` | 3 | 価格アラーム – 価格が何 % 戻ったら再び知らせるか (2.6.1) |
| `mw_more` | 10 | 価格アラーム – 価格がさらに何 % 動いたらもう一度知らせるか（0 = なし） (2.6.1) |
| `mw_repeat_hours` | 0 | 価格アラーム – 続いている間、何時間ごとに知らせるか（0 = なし） (2.6.1) |
| `mw_min_sold` | 0 | 価格アラーム – 24 時間にこの数以上売れた場合だけ知らせる (2.6.1) |
| `mw_pause` | 8 | 価格アラーム – 質問と質問の間隔（秒） (2.6.1) |
| `mw_adapt` | on | 価格アラーム – 「リクエストが多すぎます」の後は自動で遅くする (2.6.1) |
| `mw_rest_minutes` | 5 | 価格アラーム – 「リクエストが多すぎます」の後の休憩（分、毎回 2 倍） (2.6.1) |
| `mw_log_most` | 200 | 価格アラーム – 残しておく過去のアラームの数 (2.6.1) |
| `cleanup_steam_leftovers` | オン | Steam の残りカス |

## スマホリモコン
| キー | 初期値 | 意味 |
|---|---|---|
| `remote_enabled` | オフ | オン/オフ |
| `remote_port` | 8765 | ポート |
| `remote_address` (2.2.3) | – | QR コードのアドレス。空 = 最初のもの（ホームネットワーク） |
| `remote_tls` | オン | 暗号化 |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | 証明書の更新 |
| `remote_relay` (2.1.6) | off | 自宅と外出先 |
| `remote_relay_url` | – | 郵便受けのアドレス |
| `remote_relay_access` / `remote_relay_key` | – | 郵便受けの 2 つの鍵。暗号化して保存 |
| `remote_relay_actions` | on | 外出先でも操作する（オフ：閲覧のみ） |
| `remote_relay_login` | on | 外出先でも Steam ログイン |
| `remote_relay_log` | on | 外出先でもログを表示 |
| `remote_phones` (2.5.7) | – | ペアリング済みのスマホとその鍵・権限（暗号化して保存） |
| `remote_new_role` | `control` | 新しくペアリングしたスマホの権限 (`read`, `control`) |
| `remote_relay_admin` | オン | 管理者のスマホは外出先でもスマホを管理できる |
| `remote_control_login` | オン | 「操作」のスマホに Steam へのサインインも許可 |
| `remote_control_settings` (2.9.8) | オン | 「操作」のスマホにプログラムの設定変更を許可. アクセス、サインイン、他のサービスのページには常に管理者のスマホが必要です。 |
| `remote_sync_phones` (3.1.5) | オン | 設定を変更できるペアリング済みのスマホが、この PC と設定を共有する |
| `remote_friends` (3.2.1) | `all` | スマホにフレンドとの比較の表示を許可: `all` = ペアリング済みのすべてのスマホ / `control` = 「操作」または「管理者」のスマホだけ / `admin` = 管理者のスマホだけ / `off` = スマホには表示しない（この PC だけ）. フレンドの名前とプレイ時間がこの PC からスマホへ、必ず暗号化された回線で送られます。スマホには何も保存されません。 |
| `remote_friend_achievements` (3.2.6) | `same` | スマホに実績の比較の表示を許可: `same` = 時間の比較と同じ / `all` = ペアリング済みのすべてのスマホ / `control` = 「操作」または「管理者」のスマホだけ / `admin` = 管理者のスマホだけ / `off` = スマホには表示しない（この PC だけ）. フレンドの名前と実績がこの PC からスマホへ、必ず暗号化された回線で送られます。どちらも Steam が元々全員に公開しているもので、スマホには何も保存されません。 |
| `remote_night` (3.6.7) | `same` | スマホでゲームナイトを見られるようにする: `same` = 時間の比較と同じ / `all` = ペアリング済みのすべてのスマホ / `control` = 「操作」または「管理者」のスマホだけ / `admin` = 管理者のスマホだけ / `off` = スマホには表示しない（この PC だけ）. フレンドの名前と持っているゲームが、この PC からスマホへ、必ず暗号化された回線で送られます。どちらも Steam が誰にでも公開している情報で、スマホには保存されません。 |
| `remote_paid` (3.3.0) | `admin` | 支払った価格を見られるスマホ: `all` = ペアリング済みのすべてのスマホ / `control` = 「操作」または「管理者」のスマホだけ / `admin` = 管理者のスマホだけ / `off` = スマホには表示しない（この PC だけ）. 購入したものとその金額が、この PC からそれらのスマホへ暗号化された回線でのみ送られます。支払い情報は読み取らず、送信もしません。 |
| `remote_wishes` (3.3.3) | `all` | ウィッシュリストを見られるスマホ: `all` = ペアリング済みのすべてのスマホ / `control` = 「操作」または「管理者」のスマホだけ / `admin` = 管理者のスマホだけ / `off` = スマホには表示しない（この PC だけ）. リスト、価格、希望が、この PC からそれらのスマホへ暗号化された回線でのみ送られます。希望の変更には操作できるスマホが必要です。 |
| `remote_saves` (3.3.4) | `all` | セーブデータのバックアップを見られるスマホ: `all` = ペアリング済みのすべてのスマホ / `control` = 「操作」または「管理者」のスマホだけ / `admin` = 管理者のスマホだけ / `off` = スマホには表示しない（この PC だけ）. これらのスマホに送られるのはゲーム名とバックアップの日時とサイズだけで、ファイルは決して送られません。操作できるスマホはバックアップを開始することもできます。 |
| `remote_level` (3.3.5) | `all` | Steam レベルを見られるスマホ: `all` = ペアリング済みのすべてのスマホ / `control` = 「操作」または「管理者」のスマホだけ / `admin` = 管理者のスマホだけ / `off` = スマホには表示しない（この PC だけ）. これらのスマホにはレベル、XP、最安の道のバッジが送られます。操作できるスマホは PC に Steam への再確認をさせることもできます。 |
| `remote_steam_check` (3.3.7) | `all` | スマホで Steam チェックを見られる: `all` = ペアリング済みのすべてのスマホ / `control` = 「操作」または「管理者」のスマホだけ / `admin` = 管理者のスマホだけ / `off` = スマホには表示しない（この PC だけ）. どの答えが想定どおりかだけを表示し、中身は表示しません。 |
| `remote_shots` (3.3.8) | `all` | スクリーンショットの数を見られるスマホ: `all` = ペアリング済みのすべてのスマホ / `control` = 「操作」または「管理者」のスマホだけ / `admin` = 管理者のスマホだけ / `off` = スマホには表示しない（この PC だけ）. これらのスマホに送られるのはゲーム名、枚数、日時、サイズだけです。操作できるスマホは新しい画像をコピーさせることもできます。 |
| `remote_shot_pics` (3.3.8) | `off` | スクリーンショットの縮小画像を見られるスマホ: `all` = ペアリング済みのすべてのスマホ / `control` = 「操作」または「管理者」のスマホだけ / `admin` = 管理者のスマホだけ / `off` = スマホには表示しない（この PC だけ）. スクリーンショットにはチャットや名前が写ることがあるため、オンにするまでオフです。送られるのは幅約 200 ピクセルの Steam の縮小画像だけで、暗号化された接続を使い、アプリでゲームを開いたときに限ります。スマホには保存されません。 |
| `remote_room` (3.4.0) | `all` | ドライブとインストール済みゲームを見られる人: `all` = ペアリング済みのすべてのスマホ / `control` = 「操作」または「管理者」のスマホだけ / `admin` = 管理者のスマホだけ / `off` = スマホには表示しない（この PC だけ）. スマホに送られるのは、各ドライブの短い名前と空き容量、ゲームごとの名前・サイズ・自分のプレイ時間・最後のプレイ・セーブのバックアップの日付です。フォルダーは送られません。スマホからアンインストールはできません。 |
| `remote_diary` (3.4.1) | `all` | プレイ日記を見られる人: `all` = ペアリング済みのすべてのスマホ / `control` = 「操作」または「管理者」のスマホだけ / `admin` = 管理者のスマホだけ / `off` = スマホには表示しない（この PC だけ）. スマホには、どのゲームをいつどれだけ遊んだかと、ライブラリの実際の時間が届きます。スマホからは変更も削除もできません。 |
| `remote_trophies` (3.4.3) | `all` | スマホでのトロフィー棚: `all` = ペアリング済みのすべてのスマホ / `control` = 「操作」または「管理者」のスマホだけ / `admin` = 管理者のスマホだけ / `off` = スマホには表示しない（この PC だけ）. スマホには、最も珍しい実績の名前とゲーム、ポイント、合計が届きます。非表示のゲームは含まれません。 |
| `remote_pile` (3.4.4) | `all` | 積みゲーの山を見られる人: `all` = ペアリング済みのすべてのスマホ / `control` = 「操作」または「管理者」のスマホだけ / `admin` = 管理者のスマホだけ / `off` = スマホには表示しない（この PC だけ）. スマホには、ゲーム名と状態、自分のプレイ時間、クリア時間、最後に本当に遊んだ日が届きます。ゲームの状態を設定することもできます。 |
| `remote_gone` (3.4.7) | `all` | もう買えないゲームをスマホに表示: `all` = ペアリング済みのすべてのスマホ / `control` = 「操作」または「管理者」のスマホだけ / `admin` = 管理者のスマホだけ / `off` = スマホには表示しない（この PC だけ）. スマホには、これらのゲームの名前、消えた時期、プレイ時間が届きます。希望すればウィッシュリストのゲームも含みます。非表示のゲームは送られません。 |
| `remote_addons` (3.4.9) | `all` | 所有ゲームの DLC をスマホに表示: `all` = ペアリング済みのすべてのスマホ / `control` = 「操作」または「管理者」のスマホだけ / `admin` = 管理者のスマホだけ / `off` = スマホには表示しない（この PC だけ）. スマホには、未所持の DLC の名前と価格、ゲームごとの所持数が届きます。非表示のゲームは送られません。 |
| `remote_launch` (3.5.0) | `control` | スマホでの起動オプション: `all` = ペアリング済みのすべてのスマホ / `control` = 「操作」または「管理者」のスマホだけ / `admin` = 管理者のスマホだけ / `off` = スマホには表示しない（この PC だけ）. 閲覧専用です。起動オプションはどんなプログラムも起動できるため、変更は PC でしかできません。パスワードやキーは伏せられ、非表示のゲームは送られません。 |
| `remote_players` (3.5.2) | `all` | スマホでのプレイヤー数: `all` = ペアリング済みのすべてのスマホ / `control` = 「操作」または「管理者」のスマホだけ / `admin` = 管理者のスマホだけ / `off` = スマホには表示しない（この PC だけ）. スマホには、ゲーム名、遊んでいる人数、自分のプレイ時間が送られます。非表示のゲームは含まれません。 |
| `remote_cloud` (3.5.3) | `all` | スマホでの Steam クラウド: `all` = ペアリング済みのすべてのスマホ / `control` = 「操作」または「管理者」のスマホだけ / `admin` = 管理者のスマホだけ / `off` = スマホには表示しない（この PC だけ）. スマホに表示されるのはゲームとファイルの数、大きさだけで、ファイル名や中身は送られません。コピーは常に PC に保存されます。非表示のゲームは送られません。 |
| `remote_jotter` (3.5.5) | `control` | スマホのゲームメモ: `all` = ペアリング済みのすべてのスマホ / `control` = 「操作」または「管理者」のスマホだけ / `admin` = 管理者のスマホだけ / `off` = スマホには表示しない（この PC だけ）. スマホには、書いた内容、評価、状態、プレイ時間が常に暗号化されて送られます。スマホには保存されません。操作を許可したスマホからは書き込みもできます。非表示のゲームは含まれません。 |
| `remote_shops` (3.5.6) | `all` | スマホにほかのストアのゲームを表示: `all` = ペアリング済みのすべてのスマホ / `control` = 「操作」または「管理者」のスマホだけ / `admin` = 管理者のスマホだけ / `off` = スマホには表示しない（この PC だけ）. スマホには名前、ストア、インストールの有無、プレイ時間、Steam との一致が送られます。フォルダーは送られません。非表示のゲームは含まれません。 |
| `remote_companions` (3.5.8) | `control` | スマホでのゲーム用プログラム: `all` = ペアリング済みのすべてのスマホ / `control` = 「操作」または「管理者」のスマホだけ / `admin` = 管理者のスマホだけ / `off` = スマホには表示しない（この PC だけ）. スマホに見えるのはプログラム名、起動中かどうか、最近の出来事だけで、ファイルやフォルダーは見えません。操作を許可したスマホはオン・オフを切り替えられますが、追加や起動はできません。 |
| `remote_mods` (3.5.9) | `all` | スマホでのワークショップ MOD: `all` = ペアリング済みのすべてのスマホ / `control` = 「操作」または「管理者」のスマホだけ / `admin` = 管理者のスマホだけ / `off` = スマホには表示しない（この PC だけ）. スマホには MOD の状態と大きさだけが表示され、この PC のフォルダーは表示されません。コピーは常に PC に保存されます。非表示のゲームは表示されません。 |
| `remote_downloads` (3.4.6) | `all` | Steam のダウンロードを見られる人: `all` = ペアリング済みのすべてのスマホ / `control` = 「操作」または「管理者」のスマホだけ / `admin` = 管理者のスマホだけ / `off` = スマホには表示しない（この PC だけ）. スマホには、Steam がダウンロード中または完了したものの名前とサイズ、速度、放置稼ぎが道を譲っているかどうかが届きます。フォルダーは届きません。操作できるスマホなら、道を譲らせたり再開させたりできます。 |
| `remote_read_log` | オン | 「閲覧のみ」のスマホにログの表示を許可 |
| `remote_phone_note` | オン | スマホがペアリングされたらこの PC に通知 |
| `remote_away_days` | 0 | この日数使われていないスマホの登録を解除（0 = しない） |
| `remote_patch_show` (2.9.4) | オン | Android スマホのセキュリティ アップデートの日付を表示 |
| `remote_patch_days` | 90 | この日数より古いセキュリティ アップデートに印を付ける（0 = しない） |
| `remote_relay_pair` (2.7.2) | オン | 新しいスマホを郵便受け経由でペアリングする |
| `remote_invite_minutes` | 10 | どこからでもペアリング：QR コードの有効時間（分） |
| `remote_invite_phones` | 1 | どこからでもペアリング：1 つの QR コードで入れる台数 |
| `chat_on` (2.5.8) | オン | この PC とスマホのメッセンジャー |
| `chat_between` | オン | スマホ同士のやり取りを許可 |
| `chat_read_only` | オン | 閲覧専用のスマホも送信できる |
| `chat_road` | オン | 外出先でも、自分の Cloudflare ポスト経由で |
| `chat_receipts` | オン | 既読を相手に知らせる |
| `chat_sound` | オン | 新着時に音を鳴らす |
| `chat_secret` | オフ | 新しいメッセージを隠す（極秘） |
| `chat_enter` | オン | Enter で送信、Shift + Enter で改行 |
| `chat_note` | `name` | 新着メッセージの通知 (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | 新しいメッセージは読んだ後に消滅 (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | この端末のメッセージを削除するまでの期間 (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | 未配達メッセージの保管期間 (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | 手紙の鍵を取り替える間隔 (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | すべての端末で同じ設定にする: メッセンジャーから共有する設定 (`note` = 新着メッセージの通知, `receipts` = 既読を相手に知らせる, `secret` = 新しいメッセージを隠す（極秘）, `burn` = 新しいメッセージは読んだ後に消滅, `keep` = この端末のメッセージを削除するまでの期間, `keys` = 手紙の鍵を取り替える間隔, `groups` = どの端末からでもグループを変更する) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | すべての端末で同じ設定にする: その他の設定から共有するもの (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | on | Ping の履歴を保存する |
| `ping_keep_days` | 365 | Ping の保存期間（日）. 0 = 無期限。保存されるのは最新の 4,000 件までです。 |
| `nb_way` (2.9.6) | `calm` | 通知はいつ届ける？ `calm` = まとめて、新しいものが来なくなったら（推奨）, `every` = まとめて、一定の間隔で, `daily` = まとめて、1 日 1 回, `each` = すぐに、1件ずつ（通知が多くなります） |
| `nb_kinds` | `free, game` | まとめる内容: `free` = 新しい無料パッケージを追加, `game` = ゲームが目標に到達, `other` = その他すべて（Steam イベント、価格、ネット障害など） |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | 新着なしの時間（分） / ただし最長の待ち時間（分） |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | 間隔（分） / 時刻（0～23 時） |
| `nb_names` | 5 | 名前を挙げるパッケージやゲームの数（0＝件数だけ） |
| `nb_ver_way` (4.0.2) | `pace` | このプログラムの新しいバージョン: `pace` = 最初はすぐに、続きはまとめて（おすすめ）, `daily` = まとめて、1 日 1 回, `each` = すぐに、1件ずつ（通知が多くなります） |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | 次の通知までの最短間隔（時間） / 時刻（0～23 時） |
| `push_enabled` (1.8.8) | オフ | スマホにメッセージを送る |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | 知らせる内容: `game` = ゲームが目標に到達, `finished` = すべて完了, `stopped` = 途中で停止, `standby` = 新しいゲームを待機中, `free` = 新しい無料パッケージを追加, `notice` = Steam イベント（セール、ステッカー、日程）, `offline` = 警報：PC に到達できない, `started` = 何かが開始された |
| `push_topic` | – | 専用チャンネル（パスワードと同じく秘密に） |
| `push_server` / `push_token` | `https://ntfy.sh` / – | ntfy サーバー / アクセストークン（任意） |
| `push_offline_minutes` / `push_offline_running` | 30 / オン | オフライン警報までの時間（分） / 何かが動いている間だけオフライン警報 |
| `push_names` / `push_pc_name` | オン / オフ | ゲーム名を含める / この PC の名前を含める |
| `push_collect_minutes` | 5 | 完了したゲームをまとめる時間（分、0 = すぐ通知） |
| `push_priority` | 3 | 重要度（1 = 音なし、5 = 緊急） |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | オフ / 22 / 8 | 静かな時間帯：音なしで届く / 静かな時間の開始（時） / 静かな時間の終了（時） |
| `push_alarm_loud` | オフ | その時間もオフライン警報は鳴らす |
| `push_day_max` | 100 | 1 日の最大メッセージ数 |
| `push_click` | オン | メッセージをタップすると専用アプリを開く |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | オフ | Discord・Telegram などへの通知 – ここに通知を送る (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | 知らせる内容: `game` = ゲームが目標に到達, `finished` = すべて完了, `stopped` = 途中で停止, `standby` = 新しいゲームを待機中, `free` = 新しい無料パッケージを追加, `event` = Steam イベント（セール、ステッカー、日程）, `check` = 見張り番：プレイ時間の監視, `limit` = Steam の枠がすべて埋まっています, `net` = インターネットの切断, `morning` = おはようレポート, `price` = 価格アラーム, `giveaway` = 他ストアの無料ゲーム, `release` = 発売カレンダー, `news` = あなたのゲームのニュース, `power` = PCのスリープ, `started` = 何かが開始された, `paid` = 支払った価格 (3.3.0), `cards` = カード見張り (3.3.1), `wish` = ウィッシュリストとセール通知 (3.3.3), `saves` = セーブデータの自動バックアップ (3.3.4), `level` = Steam レベル (3.3.5), `steam` = Steam チェック (3.3.7), `shots` = スクリーンショットを自動コピー (3.3.8), `room` = 空きの少ないドライブを空ける (3.4.0), `diary` = プレイ日記 (3.4.1), `trophy` = トロフィー棚 (3.4.3), `pile` = 積みゲーの山 (3.4.4), `download` = Steam のダウンロード (3.4.6), `gone` = もう買えないゲーム (3.4.7), `addon` = 所有ゲームの DLC (3.4.9), `players` = プレイヤー数 (3.5.2), `cloud` = Steam クラウドのセーブデータ (3.5.3), `mods` = ワークショップの MOD (3.5.9), `shops` = ほかのストアのゲーム (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | オン | ゲーム名を含める |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | オフ | 常に音なしで届く |
| `out_discord_url` / `out_discord_card` | – / オン | Discord: ウェブフック URL（秘密に） / ただの文字ではなく色付きカードで |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: ボットのトークン / チャットの番号または @チャンネル / グループのトピック（番号、0 = なし） |
| `out_home_way` | `panel` | Home Assistant: 届く形: `panel` = Home Assistant 内の通知, `notify` = 端末へのメッセージ（notify）, `event` = オートメーション用イベント, `webhook` = Webhook（トークン不要） |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Home Assistant のアドレス / 長期アクセストークン / サービス（例：mobile_app_my_phone） / Webhook の ID（秘密に） |
| `out_web_url` / `out_web_token` | – | 自分のアドレス（Webhook）: アドレス（https://…） / アクセストークン（任意、Bearer として送信） |
| `out_web_form` | `json` | 形式: `json` = すべての詳細を含む JSON, `slack` = Slack（Mattermost、Rocket.Chat も）, `text` = プレーンテキスト |
| `out_home_alive` / `out_web_alive` | 0 | 生存信号の間隔（分、0 = なし） |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | オフ / 22 / 8 | 静かな時間帯：音なしで届く / 静かな時間の開始（時） / 静かな時間の終了（時） |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / オフ / 200 | 完了したゲームをまとめる時間（分、0 = すぐ通知） / この PC の名前を含める / 1 日の最大メッセージ数 |
| `phone_login` (2.0.3) | オン | スマホで Steam にサインイン： スマホでのサインインを許可 |
| `phone_login_keep` | オン | このサインインを暗号化して保存し、自動で更新する |
| `phone_login_notify` | オン | サインインが必要なときにスマホへ知らせる |
| `phone_login_screen` | オン | QR コードを PC の画面に表示する |
| `phone_login_warn` | オン | サインインが自動で更新できなくなったら早めに知らせる |
| `phone_login_minutes` | 5 | 承認を待つ時間（分） (1–30) |
| `phone_login_name` | – | Steam に表示されるこの PC の名前（空欄 = 自動） |
| `morning_enabled` (1.9.6) | オン | おはようレポート: レポートを送る |
| `morning_hour` / `morning_minute` | 8 / 0 | 時（0～23） / 分（0～59） |
| `morning_days` | [0,1,2,3,4,5,6] | 送る曜日 |
| `morning_late_hours` | 6 | PCがオフだった場合、何時間後まで送るか（0 = 定刻のみ） |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | レポートの内容: `hours` = プレイ時間, `games` = 時間が最も増えたゲーム, `free` = 新しい無料ゲーム, `ach` = 新しい実績, `errors` = エラー, `now` = 現在実行中のもの, `total` = 合計プレイ時間, `joke` = 最後のひとこと |
| `morning_top` | 3 | 1行に表示する名前の最大数 |
| `morning_skip_empty` | オフ | 何も起きなかったときは送らない |
| `morning_phone` / `morning_desktop` | オン / オフ | スマホに通知 / このPCに通知 |
| `morning_push_names` | オフ | 外部のプッシュサーバー（ntfy）にもゲーム名を送る |

## AIアシスタント（MCP）
| キー | 初期値 | 意味 |
|---|---|---|
| `ai_enabled` | オフ | AIアシスタントのオン/オフ |
| `ai_control` | オフ | 操作を許可（オフ＝読み取りのみ） |
| `ai_port` | 8766 | ポート（127.0.0.1のみ） |
| `ai_key` | – | インターフェースのキー |
| `ai_blocked_tools` | `[]` | AI が使える機能: チェックを外すと、どの AI アプリからも見えなくなります。すべてオン = 推奨。 |
| `ai_max_page` | 200 | 1回の回答の最大件数 (10–1000) |
| `ai_lock_tries` | 10 | ロックまでの間違ったキーの回数 (3–100) |
| `ai_lock_seconds` | 60 | ロック時間 (10–3600) |
| `ai_plugin_link` | オフ | Claude の拡張機能/プラグインがアドレスとキーを自動で見つける（自分のユーザーアカウント専用のファイル） |

## ブラウザー拡張機能 (2.7.8)

ブラウザーの Steam ページに、このアプリでのゲームの状況（時間、目標、実績、実行中かどうか）を表示します。ワンクリックで開始・停止できます。

| キー | 初期値 | 意味 |
|---|---|---|
| `browser_enabled` | オフ | ブラウザー拡張機能の接続を許可 |
| `browser_control` | オン | 拡張機能によるゲームの開始と停止を許可. オフ: 見るだけになります。実績の解除は決してできず、除外したゲームは除外されたままです。 |
| `browser_port` | 8767 | ポート（127.0.0.1のみ） |
| `browser_key` | – | インターフェースのキー |
| `browser_lock_tries` | 10 | ロックまでの間違ったキーの回数 (3–100) |
| `browser_lock_seconds` | 60 | ロック時間 (10–3600) |

## コマンドラインとサーバーモード (1.5.5)
| キー | 初期値 | 意味 |
|---|---|---|
| `cli_enabled` | オン | このウィンドウはコマンドラインに応答する（推奨） |
| `cli_achievements` | オン | コマンドで実績解除を開始できる（毎回 --yes が必要） |
| `server_start` | `playtime` | サーバーモードで開始するもの `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | 開始時に Steam とログインを待つ分数（0 = 無制限） |
| `server_check_seconds` | 60 | Steam がまだ動いているか確認する間隔（秒、0 = しない） |
| `server_status_minutes` | 30 | ログに状態を書く間隔（分、0 = しない） |
| `server_exit_when_done` | オフ | やることがなくなったらサーバーモードを終了 |
| `server_remote` | オン | サーバーモードでもスマホのリモコンを使う（オンの場合） |
| `server_ai` | オン | サーバーモードでも AI アシスタントを使う（オンの場合） |

## キャッシュ
**すべて「設定」→「キャッシュと Steam カタログ」に：** インベントリ、履歴、マーケット価格、ゲームバンドル、ProtonDB、クリア時間、実績の達成率、ファミリー、ランキング、Ping、画像の設定は、ほかのページやウィンドウに散らばっていました。テーマごとに整理してここに移しました。設定した値はすべてそのまま残ります。 (2.4.3)

| キー | 初期値 | 意味 |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`、`memory` = メモリのみ（起動のたびに作り直し）(1.3.1) |
| `catalog_memory` | `auto` | Steam カタログをどれだけ RAM に置くか: `full` = すべて、`part` = 使用中の部分だけ、`auto` = 搭載 RAM に応じて (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`: この GB 数以上ならすべて RAM に置く (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: 全データを RAM に残すアプリの数 (500–400000) |
| `cache_refresh` | `{}` | キャッシュごとの更新ルール: `auto`、`never`、または完成後に N `minutes`/`hours`/`days` ごと。下限 60 分（カタログ、プロフィール確認、Free Packages）または 15 分 (1.3.1) |
| `catalog_prices` | `false` | カタログ内の全有料アプリの現在価格と過去最安値を保存、最大 1 日 1 回 (1.3.1) |
| `profile_scan_scope` | `catalog` | Steam プロフィールチェックの範囲: `library` = ライブラリのみ、`catalog` = ライブラリの後に Steam カタログの残り（推奨）。回答は `cache_refresh` に関係なく最低7日間有効 (1.4.6) |
| `profile_page_delay` | `2.0` | Steam プロフィールチェックでストアページ間に待つ秒数、1〜60 (1.4.6) |

## アイドルのスケジュール
| キー | 初期値 | 意味 |
|---|---|---|
| `schedule_enabled` | `false` | スケジュールのオン/オフ（1.3.8） |
| `schedule_rules` | `[]` | 最大 50 ルール：`name`、`enabled`、`action`（`allow`/`block`）、`days`（0 = 月曜）、`start`/`end`（`HH:MM`、終了が開始より前 = 日付をまたぐ、同じ = 終日）、`modes`（`playtime`、`achievements`、`cards`、`free`）、`date_from`/`date_until`（`YYYY-MM-DD[ HH:MM]`）、`max_parallel`（0 = 変更なし） |
| `schedule_modes` | `{}` | 機能ごと：`outside`（`pause`、`stop`、`ignore`）と `auto_start` |
| `schedule_log` | `true` | 切り替えをすべてログに書く |
| `schedule_apply_parallel` | `true` | ルールで同時ゲーム数を減らせる |

## ログ
| キー | 初期値 | 意味 |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | このサイズでログを分割、0 = しない |
| `log_keep_files` | 3 | 残す古い分割数、0 = すべて |

## 統計と実績のエディター (1.3.7)
| キー | 初期値 | 意味 |
|---|---|---|
| `stats_editor_enabled` | `true` | 統計エディターを表示する（右クリック → *統計を編集*） |
| `stats_confirm` | `always` | 保存前に確認: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | ゲームの最小/最大を守る |
| `stats_respect_increment_only` | `true` | 「増加のみ」を守る（`false` = 警告のみ） |
| `stats_respect_max_change` | `true` | ゲームが 1 回の保存で許すより大きな変化を警告 |
| `stats_edit_protected` | `false` | 保護された統計も変更する |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | 保護された統計 / 平均値を表示 |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | この割合 / この量以上の変更で警告、0 = しない |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | 保存前にバックアップ / ゲームごとに残す数、0 = すべて |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | *すべてリセット* を表示 / 実績もリセット |
| `stats_save_wait_seconds` | 5 | Steam が保存するまで待つ秒数 |
| `stats_float_decimals` | 2 | 表示する小数点以下の桁数 |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | 解除・ロック前に確認 / 全体の取得率を読み込む |
| `achv_default_filter` | `all` | 開いたときのフィルター: `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | 保護された実績も変更する |
| `achv_allow_closed` | `false` | 足りない DLC やアーカイブ済みの実績も試す (2.5.9) |
