# 開發者指南

## 倉庫結構

| 路徑 | 內容 |
|---|---|
| `src/steam_idle/` | Python/Tkinter 程式（`app.py` 圖形介面、`scheduler.py`、`worker.py` + `steamworks.py` / `steamclient.py` = 一款遊戲、`library.py`、`freepackages.py`、工具 …） |
| `flutter_preview/` | Flutter/Dart 程式（`lib/main.dart`、`lib/core/*`、Dart worker `bin/steam_worker.dart`） |
| `mobile/` | 手機應用（Flutter，Android + iOS） |
| `tests/` | Python 測試（`unittest`），用 C 寫的假 Steam 函式庫 |
| `packaging/` | PyInstaller/Inno Setup 指令碼、構建輔助工具 |
| `docs/` | `REMOTE_API.md`、`docs/i18n/<lang>/` 中的翻譯、**本 Wiki 位於 `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`、`mac-files.yml`、`retry-macs.yml`、`release.yml`、`deploy.yml`、`wiki.yml` |

## 執行與測試

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: 图形界面
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI 使用 unittest – 测试请写成 unittest.TestCase
cd flutter_preview && flutter test
```

worker 會輸出 `STATUS starting|achievements|running|finished|stopped|error`；退出程式碼 `0` 完成/已停止，`2` 函式庫問題，`3` Steam init failed。

## 專案規則

- 一切用**英語**，外加 16 種翻譯：`de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi`。
- **兩個程式**都要獲得每項功能（功能對等）。
- 一個共同的版本號，位於 `VERSION`、`src/steam_idle/__init__.py`、`flutter_preview/pubspec.yaml`、`mobile/pubspec.yaml`、`flutter_preview/lib/main.dart` 中的 `kAppVersion` 和 `mobile/lib/version.dart`。絕不使用兩位數部分（不要 2.10.0）；小改動 = 補丁號。
- 每個版本：在 `CHANGELOG-Python.md`、`CHANGELOG-Flutter.md`（手機應用有變化時還有 `CHANGELOG-Mobile.md`）中新增條目，外加它們的 16 種翻譯。
- 倉庫使用 **SHA-256 物件 ID**：`actions/checkout` 不可用，工作流使用 `git init --object-format=sha256`。
- 資料檔只能透過 **safe_store**（`src/steam_idle/safe_store.py` / `flutter_preview/lib/core/safe_store.dart`）儲存：唯一的暫存檔、檢查、`.bak`、鎖定，以及兩個程式同時儲存時的合併。兩個應用程式共用的測試資料：`tests/fixtures/shared/`。

## 釋出

每次推送到 `main` 都會構建一個版本 `v<VERSION>`：兩個程式的 Windows Setup/Portable + Combo Setup、macOS `.dmg`/Portable、Linux `.AppImage`/`.tar.gz`/`.deb`（x86_64 + arm64）、Android `.apk`、未簽名的 iOS `.ipa`、原始碼 ZIP 和一個 GHCR Docker 包。Mac 和 iPhone 檔案會在發行後補上 (`mac-files.yml`)。

只有在 `verify` 工作（全部 Python 與 Flutter 測試以及 `flutter analyze`）通過後才會建置發行版本。

## SQLite (3.7.6)

兩個程式都使用固定在 `third_party/sqlite` 中的 SQLite(`VERSION.json` 記錄版本以及來自 sqlite.org 的每個檔案的 SHA3-256)。Flutter 應用程式透過 `flutter_preview/pubspec.yaml` 的 `hooks` 區段編譯 `sqlite3.c`;Python 應用程式的 Windows 建置使用該版本的官方 `sqlite3.dll`。當 sqlite.org 有較新版本時,CI 工作 *SQLite is the newest release* 會變紅:執行 `python packaging/sqlite_latest.py --update` 並提交 `third_party/sqlite`。 `sqlite3.c` 與 `sqlite3.h` 不放在 git 中（否則程式碼掃描會把 SQLite 的程式碼當成我們的）：`python packaging/sqlite_latest.py --fetch` 會在每次 Flutter 建置前下載並以固定的 SHA3-256 驗證——本機也請先執行一次。

## 依類型的 Free Packages 快取 (3.7.7)

商店搜尋依內容類型各執行一次（`stream_all_kinds` / `FreeScanOptions.onlyKind`），先執行顯示中的類型；篩選在顯示時套用（`cached_kinds_view` / `filterAndSort`）。`cache_store` 每次儲存後執行被動 `wal_checkpoint`，關閉時執行 `TRUNCATE`；`info()` 將 `items` 部分計為項目，將所有列計為大小。

## 依拉取請求的預覽安裝程式 (3.7.8)

`.github/workflows/preview-setup.yml` 並行建置 Python 與 Flutter 的 x64 安裝程式，再以 `installer_combo.iss` 產生合併的 `…-Windows-Setup.exe`（不含 ARM64 程式；腳本只在其存在時加入），執行安裝視窗自我測試，並以成品 `preview-windows-setup` 上傳（保留 7 天）。同一拉取請求的新推送會取消舊的建置。

## 保持本 Wiki 最新

Wiki 位於倉庫的 **`docs/wiki/`** 中。每次推送到 `main` 且涉及 `docs/wiki/` 時，工作流 `wiki.yml` 會把它複製到 GitHub Wiki。**不要在 Wiki 網站上編輯頁面**——它們會被覆蓋。

- 英文頁面：`docs/wiki/<Page>.md`
- 翻譯：`docs/wiki/<lang>-<Page>.md`（Wiki 頁面名稱必須唯一）
- 每次修改功能或設定 → 在同一個 pull request 中更新英文頁面**和** 16 種翻譯。
- `tests/test_wiki.py` 檢查每個頁面都存在於全部 17 種語言中，並且 Wiki 連結指向已存在的頁面。
