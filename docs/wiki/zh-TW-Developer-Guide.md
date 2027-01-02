# 開發者指南

## 倉庫結構

| 路徑 | 內容 |
|---|---|
| `src/steam_idle/` | Python/Qt 程式（`app.py` 圖形介面、`scheduler.py`、`worker.py` + `steamworks.py` / `steamclient.py` = 一款遊戲、`library.py`、`freepackages.py`、工具 …） |
| `mobile/` | 手機應用（`android-native/` Kotlin, `ios-native/` Swift） |
| `tests/` | Python 測試（`unittest`），用 C 寫的假 Steam 函式庫 |
| `packaging/` | PyInstaller/Inno Setup 指令碼、構建輔助工具 |
| `docs/` | `REMOTE_API.md`、`docs/i18n/<lang>/` 中的翻譯、**本 Wiki 位於 `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`、`mac-files.yml`、`retry-macs.yml`、`release.yml`、`deploy.yml`、`audit.yml`、`wiki.yml` |

## 執行與測試

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: 图形界面
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI 使用 unittest – 测试请写成 unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

worker 會輸出 `STATUS starting|achievements|running|finished|stopped|error`；退出程式碼 `0` 完成/已停止，`2` 函式庫問題，`3` Steam init failed。

## 專案規則

- 一切用**英語**，外加 40 種翻譯：`de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`。
- 一個共同的版本號，位於 `VERSION`、`src/steam_idle/__init__.py`、`mobile/ios-native/project.yml`。絕不使用兩位數部分（不要 2.10.0）；小改動 = 補丁號。
- 每個版本：在 `CHANGELOG.md`、`CHANGELOG-Python.md`（手機應用有變化時還有 `CHANGELOG-Mobile.md`）中新增條目，外加它們的 40 種翻譯。
- 倉庫使用 **SHA-256 物件 ID**：`actions/checkout` 不可用，工作流使用 `git init --object-format=sha256`。
- 資料檔只能透過 **safe_store**（`src/steam_idle/safe_store.py`）儲存：唯一的暫存檔、檢查、`.bak`、鎖定，以及多個程式（視窗、伺服器模式）同時儲存時的合併。共用的測試資料：`tests/fixtures/shared/`。

## 釋出

每次推送到 `main` 都會構建一個版本 `v<VERSION>`：Windows Setup/Portable、macOS `.dmg`/Portable、Linux `.AppImage`/`.tar.gz`/`.deb`（x86_64 + arm64）、Android `.apk`、未簽名的 iOS `.ipa`、原始碼 ZIP 和一個 GHCR Docker 包。Mac 和 iPhone 檔案會在發行後補上 (`mac-files.yml`)。

只有在 `verify` 工作(`python -m unittest`)通過後才會建置發行版本。

## SQLite (1.3.3)

程式使用固定在 `third_party/sqlite` 中的 SQLite(`VERSION.json` 記錄版本以及來自 sqlite.org 的每個檔案的 SHA3-256)。Python 應用程式的 Windows 建置使用該版本的官方 `sqlite3.dll`。當 sqlite.org 有較新版本時,CI 工作 *SQLite is the newest release* 會變紅:執行 `python packaging/sqlite_latest.py --update` 並提交 `third_party/sqlite`。

## 依類型的 Free Packages 快取 (1.3.4)

商店搜尋依內容類型各執行一次（`stream_all_kinds` / `FreeScanOptions.onlyKind`），先執行顯示中的類型；篩選在顯示時套用（`cached_kinds_view` / `filterAndSort`）。`cache_store` 每次儲存後執行被動 `wal_checkpoint`，關閉時執行 `TRUNCATE`；`info()` 將 `items` 部分計為項目，將所有列計為大小。

## 依拉取請求的預覽安裝程式 (1.3.5)

`.github/workflows/preview-setup.yml` 建置 x64 安裝程式，再以 `installer_combo.iss` 產生合併的 `…-Windows-Setup.exe`（不含 ARM64 程式；腳本只在其存在時加入），執行安裝視窗自我測試，並以成品 `preview-windows-setup` 上傳（保留 7 天）。同一拉取請求的新推送會取消舊的建置。

## 新增語言 (3.6.0)

桌面應用程式的所有文字都在 `languages/<code>.json` 中，每種語言一個檔案，依主題排列。新語言不需要寫程式碼：

1. `python packaging/languages.py new <code> <名稱> <英文名稱>` 會產生帶英文文字的檔案。第一行寫明語言的名稱以及各系統對它的叫法；沒有別的清單（3.6.5）。
2. 進行翻譯，`{大括號}` 中的內容保持不變。`python packaging/languages.py open <code>` 會顯示還缺什麼。
3. 先執行 `python packaging/languages.py write`，再執行 `check`。這樣安裝程式裡也會有該語言。
4. 手機應用程式、瀏覽器擴充功能、外掛、本 Wiki、README 和更新紀錄也都包含在內。`python packaging/language_complete.py <code>` 會顯示還缺什麼；只有什麼都不缺時，一種語言才會發布。只有方言（`dialect_of`）不需要 Wiki、更新紀錄和 Setup 中的詢問。它也沒有自己的 README：所屬語言的 README 用幾行介紹它，其餘內容見 Wiki 頁面 `<語言>-Dialects`。

## 保持本 Wiki 最新

Wiki 位於倉庫的 **`docs/wiki/`** 中。每次推送到 `main` 且涉及 `docs/wiki/` 時，工作流 `wiki.yml` 會把它複製到 GitHub Wiki。**不要在 Wiki 網站上編輯頁面**——它們會被覆蓋。

- 英文頁面：`docs/wiki/<Page>.md`
- 翻譯：`docs/wiki/<lang>-<Page>.md`（Wiki 頁面名稱必須唯一）
- 每次修改功能或設定 → 在同一個 pull request 中更新英文頁面**和** 40 種翻譯。
- `tests/test_wiki.py` 檢查每個頁面都存在於全部 41 種語言中，並且 Wiki 連結指向已存在的頁面。
