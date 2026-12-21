# 開発者ガイド

## リポジトリ構成

| パス | 内容 |
|---|---|
| `src/steam_idle/` | Python/Tkinter プログラム（`app.py` GUI、`scheduler.py`、`worker.py` + `steamworks.py` / `steamclient.py` = 1 ゲーム、`library.py`、`freepackages.py`、ツール …） |
| `flutter_preview/` | Flutter/Dart プログラム（`lib/main.dart`、`lib/core/*`、Dart ワーカー `bin/steam_worker.dart`） |
| `mobile/` | スマホアプリ（Flutter、Android + iOS） |
| `tests/` | Python テスト（`unittest`）、C で書いた偽の Steam ライブラリ |
| `packaging/` | PyInstaller/Inno Setup スクリプト、ビルド補助 |
| `docs/` | `REMOTE_API.md`、`docs/i18n/<lang>/` の翻訳、**この Wiki は `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`、`mac-files.yml`、`retry-macs.yml`、`release.yml`、`deploy.yml`、`wiki.yml` |

## 実行とテスト

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: GUI
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI は unittest を使用 – テストは unittest.TestCase で書く
cd flutter_preview && flutter test
```

ワーカーは `STATUS starting|achievements|running|finished|stopped|error` を出力します。終了コード `0` 完了/停止、`2` ライブラリの問題、`3` Steam init failed。

## プロジェクトのルール

- すべて**英語**、さらに 16 の翻訳：`de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi`。
- **両方のプログラム**がすべての機能を持つ（機能の同等性）。
- 共通のバージョン番号を `VERSION`、`src/steam_idle/__init__.py`、`flutter_preview/pubspec.yaml`、`mobile/pubspec.yaml`、`flutter_preview/lib/main.dart` の `kAppVersion`、`mobile/lib/version.dart` に。2 桁の部分は使わない（2.10.0 は不可）。小さな変更 = パッチ番号。
- 各バージョン：`CHANGELOG-Python.md`、`CHANGELOG-Flutter.md`（スマホアプリが変わった場合は `CHANGELOG-Mobile.md` も）に記入し、その 16 の翻訳も。
- リポジトリは **SHA-256 オブジェクト ID** を使用：`actions/checkout` は動かないため、ワークフローは `git init --object-format=sha256` を使います。
- データファイルの保存は必ず **safe_store**（`src/steam_idle/safe_store.py` / `flutter_preview/lib/core/safe_store.dart`）を通します：一意の一時ファイル、検証、`.bak`、ロック、そして両プログラムが保存するときの統合。両アプリ共通のテストデータ：`tests/fixtures/shared/`。

## リリース

`main` への push ごとに 1 つのリリース `v<VERSION>` をビルド：両プログラムの Windows Setup/Portable + Combo Setup、macOS `.dmg`/Portable、Linux `.AppImage`/`.tar.gz`/`.deb`（x86_64 + arm64）、Android `.apk`、署名なし iOS `.ipa`、ソース ZIP、GHCR の Docker パッケージ。Mac と iPhone のファイルはリリース後に追加されます (`mac-files.yml`)。

リリースは、ジョブ `verify`（Python と Flutter の全テストおよび `flutter analyze`）が成功した後にのみビルドされます。

## SQLite (3.7.6)

両プログラムは `third_party/sqlite` に固定された SQLite を使います(`VERSION.json` にバージョンと sqlite.org の各ファイルの SHA3-256 があります)。Flutter アプリは `flutter_preview/pubspec.yaml` の `hooks` セクションで `sqlite3.c` をコンパイルし、Python アプリの Windows ビルドはそのバージョンの公式 `sqlite3.dll` を使います。sqlite.org に新しい版が出ると CI ジョブ *SQLite is the newest release* が赤くなります。`python packaging/sqlite_latest.py --update` を実行して `third_party/sqlite` をコミットしてください。 `sqlite3.c` と `sqlite3.h` は git に含めません（コードスキャナーが SQLite のコードを自前のものとして報告するため）。`python packaging/sqlite_latest.py --fetch` が Flutter のビルド前に固定された SHA3-256 で検証してダウンロードします。ローカルでも一度実行してください。

## 種類別の Free Packages キャッシュ (3.7.7)

ストア検索はコンテンツの種類ごとに 1 回実行され（`stream_all_kinds` / `FreeScanOptions.onlyKind`）、表示中の種類が先です。フィルターは表示時に適用されます（`cached_kinds_view` / `filterAndSort`）。`cache_store` は保存のたびにパッシブな `wal_checkpoint`、終了時に `TRUNCATE` を実行し、`info()` は `items` 部分を件数、全行をサイズとして数えます。

## プルリクエストごとのプレビュー用セットアップ (3.7.8)

`.github/workflows/preview-setup.yml` は Python と Flutter の x64 セットアップを並行してビルドし、続いて `installer_combo.iss` で統合 `…-Windows-Setup.exe` を作ります（ARM64 プログラムは含みません。スクリプトは存在するときだけ追加します）。セットアップ画面のセルフテストを実行し、成果物 `preview-windows-setup`（7 日間保存）としてアップロードします。同じプルリクエストへの新しいプッシュは古いビルドを取り消します。

## この Wiki を最新に保つ

Wiki はリポジトリの **`docs/wiki/`** にあります。ワークフロー `wiki.yml` は、`docs/wiki/` に触れる `main` への push ごとにそれを GitHub Wiki にコピーします。**Wiki のウェブサイトでページを編集しないでください**――上書きされます。

- 英語のページ：`docs/wiki/<Page>.md`
- 翻訳：`docs/wiki/<lang>-<Page>.md`（Wiki のページ名は一意である必要あり）
- 機能や設定を変えたら → 英語ページ**と** 16 の翻訳を同じ pull request で更新。
- `tests/test_wiki.py` は、すべてのページが 17 言語すべてに存在し、Wiki のリンクが既存のページを指していることを確認します。
