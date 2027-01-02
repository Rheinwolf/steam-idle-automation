# 開発者ガイド

## リポジトリ構成

| パス | 内容 |
|---|---|
| `src/steam_idle/` | Python/Qt プログラム（`app.py` GUI、`scheduler.py`、`worker.py` + `steamworks.py` / `steamclient.py` = 1 ゲーム、`library.py`、`freepackages.py`、ツール …） |
| `mobile/` | スマホアプリ（`android-native/` Kotlin, `ios-native/` Swift） |
| `tests/` | Python テスト（`unittest`）、C で書いた偽の Steam ライブラリ |
| `packaging/` | PyInstaller/Inno Setup スクリプト、ビルド補助 |
| `docs/` | `REMOTE_API.md`、`docs/i18n/<lang>/` の翻訳、**この Wiki は `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`、`mac-files.yml`、`retry-macs.yml`、`release.yml`、`deploy.yml`、`audit.yml`、`wiki.yml` |

## 実行とテスト

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: GUI
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI は unittest を使用 – テストは unittest.TestCase で書く
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

ワーカーは `STATUS starting|achievements|running|finished|stopped|error` を出力します。終了コード `0` 完了/停止、`2` ライブラリの問題、`3` Steam init failed。

## プロジェクトのルール

- すべて**英語**、さらに 40 の翻訳：`de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`。
- 共通のバージョン番号を `VERSION`、`src/steam_idle/__init__.py`、`mobile/ios-native/project.yml` に。2 桁の部分は使わない（2.10.0 は不可）。小さな変更 = パッチ番号。
- 各バージョン：`CHANGELOG.md`、`CHANGELOG-Python.md`（スマホアプリが変わった場合は `CHANGELOG-Mobile.md` も）に記入し、その 40 の翻訳も。
- リポジトリは **SHA-256 オブジェクト ID** を使用：`actions/checkout` は動かないため、ワークフローは `git init --object-format=sha256` を使います。
- データファイルの保存は必ず **safe_store**（`src/steam_idle/safe_store.py`）を通します：一意の一時ファイル、検証、`.bak`、ロック、そして複数のプログラム（ウィンドウ、サーバーモード）が保存するときの統合。共通のテストデータ：`tests/fixtures/shared/`。

## リリース

`main` への push ごとに 1 つのリリース `v<VERSION>` をビルド：Windows Setup/Portable、macOS `.dmg`/Portable、Linux `.AppImage`/`.tar.gz`/`.deb`（x86_64 + arm64）、Android `.apk`、署名なし iOS `.ipa`、ソース ZIP、GHCR の Docker パッケージ。Mac と iPhone のファイルはリリース後に追加されます (`mac-files.yml`)。

リリースは、ジョブ `verify`(`python -m unittest`)が成功した後にのみビルドされます。

## SQLite (1.3.3)

プログラムは `third_party/sqlite` に固定された SQLite を使います(`VERSION.json` にバージョンと sqlite.org の各ファイルの SHA3-256 があります)。Python アプリの Windows ビルドはそのバージョンの公式 `sqlite3.dll` を使います。sqlite.org に新しい版が出ると CI ジョブ *SQLite is the newest release* が赤くなります。`python packaging/sqlite_latest.py --update` を実行して `third_party/sqlite` をコミットしてください。

## 種類別の Free Packages キャッシュ (1.3.4)

ストア検索はコンテンツの種類ごとに 1 回実行され（`stream_all_kinds` / `FreeScanOptions.onlyKind`）、表示中の種類が先です。フィルターは表示時に適用されます（`cached_kinds_view` / `filterAndSort`）。`cache_store` は保存のたびにパッシブな `wal_checkpoint`、終了時に `TRUNCATE` を実行し、`info()` は `items` 部分を件数、全行をサイズとして数えます。

## プルリクエストごとのプレビュー用セットアップ (1.3.5)

`.github/workflows/preview-setup.yml` は x64 セットアップをビルドし、続いて `installer_combo.iss` で統合 `…-Windows-Setup.exe` を作ります（ARM64 プログラムは含みません。スクリプトは存在するときだけ追加します）。セットアップ画面のセルフテストを実行し、成果物 `preview-windows-setup`（7 日間保存）としてアップロードします。同じプルリクエストへの新しいプッシュは古いビルドを取り消します。

## 言語を追加する (3.6.0)

デスクトップアプリの文章はすべて `languages/<code>.json` にあり、言語ごとに 1 ファイル、テーマ別に並んでいます。新しい言語にコードは要りません:

1. `python packaging/languages.py new <code> <名前> <英語名>` で英語の文章が入ったファイルができます。最初の行に言語の名前と各システムでの呼び名が入ります。ほかに一覧はありません (3.6.5)。
2. 翻訳します。`{波かっこ}` の中はそのまま残します。`python packaging/languages.py open <code>` で残りが分かります。
3. `python packaging/languages.py write`、続けて `check`。これでセットアップにも追加されます。
4. スマホアプリ、ブラウザー拡張、プラグイン、この Wiki、README、変更履歴も含まれます。`python packaging/language_complete.py <code>` で足りないものがわかります。言語は、足りないものがなくなってから公開します。Wiki、変更履歴、Setup での質問がなくてよいのは方言（`dialect_of`）だけです。専用の README もありません。その言語の README が数行で紹介し、くわしくは Wiki ページ `<言語>-Dialects` で説明します。

## この Wiki を最新に保つ

Wiki はリポジトリの **`docs/wiki/`** にあります。ワークフロー `wiki.yml` は、`docs/wiki/` に触れる `main` への push ごとにそれを GitHub Wiki にコピーします。**Wiki のウェブサイトでページを編集しないでください**――上書きされます。

- 英語のページ：`docs/wiki/<Page>.md`
- 翻訳：`docs/wiki/<lang>-<Page>.md`（Wiki のページ名は一意である必要あり）
- 機能や設定を変えたら → 英語ページ**と** 40 の翻訳を同じ pull request で更新。
- `tests/test_wiki.py` は、すべてのページが 41 言語すべてに存在し、Wiki のリンクが既存のページを指していることを確認します。
