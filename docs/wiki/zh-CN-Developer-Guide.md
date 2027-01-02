# 开发者指南

## 仓库结构

| 路径 | 内容 |
|---|---|
| `src/steam_idle/` | Python/Qt 程序（`app.py` 图形界面、`scheduler.py`、`worker.py` + `steamworks.py` / `steamclient.py` = 一款游戏、`library.py`、`freepackages.py`、工具 …） |
| `mobile/` | 手机应用（`android-native/` Kotlin, `ios-native/` Swift） |
| `tests/` | Python 测试（`unittest`），用 C 写的假 Steam 库 |
| `packaging/` | PyInstaller/Inno Setup 脚本、构建辅助工具 |
| `docs/` | `REMOTE_API.md`、`docs/i18n/<lang>/` 中的翻译、**本 Wiki 位于 `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`、`mac-files.yml`、`retry-macs.yml`、`release.yml`、`deploy.yml`、`audit.yml`、`wiki.yml` |

## 运行与测试

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: 图形界面
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI 使用 unittest – 测试请写成 unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

worker 会输出 `STATUS starting|achievements|running|finished|stopped|error`；退出代码 `0` 完成/已停止，`2` 库问题，`3` Steam init failed。

## 项目规则

- 一切用**英语**，外加 40 种翻译：`de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`。
- 一个共同的版本号，位于 `VERSION`、`src/steam_idle/__init__.py`、`mobile/ios-native/project.yml`。绝不使用两位数部分（不要 2.10.0）；小改动 = 补丁号。
- 每个版本：在 `CHANGELOG.md`、`CHANGELOG-Python.md`（手机应用有变化时还有 `CHANGELOG-Mobile.md`）中添加条目，外加它们的 40 种翻译。
- 仓库使用 **SHA-256 对象 ID**：`actions/checkout` 不可用，工作流使用 `git init --object-format=sha256`。
- 数据文件只能通过 **safe_store**（`src/steam_idle/safe_store.py`）保存：唯一的临时文件、校验、`.bak`、加锁，以及多个程序（窗口、服务器模式）同时保存时的合并。共用的测试数据：`tests/fixtures/shared/`。

## 发布

每次推送到 `main` 都会构建一个版本 `v<VERSION>`：Windows Setup/Portable、macOS `.dmg`/Portable、Linux `.AppImage`/`.tar.gz`/`.deb`（x86_64 + arm64）、Android `.apk`、未签名的 iOS `.ipa`、源码 ZIP 和一个 GHCR Docker 包。Mac 和 iPhone 文件会在发布后补上 (`mac-files.yml`)。

只有在 `verify` 任务(`python -m unittest`)通过后才会构建发布版本。

## SQLite (1.3.3)

程序使用固定在 `third_party/sqlite` 中的 SQLite(`VERSION.json` 记录版本以及来自 sqlite.org 的每个文件的 SHA3-256)。Python 应用的 Windows 构建使用该版本的官方 `sqlite3.dll`。当 sqlite.org 有更新版本时,CI 任务 *SQLite is the newest release* 会变红:运行 `python packaging/sqlite_latest.py --update` 并提交 `third_party/sqlite`。

## 按类型的 Free Packages 缓存 (1.3.4)

商店搜索按内容类型各运行一次（`stream_all_kinds` / `FreeScanOptions.onlyKind`），先运行显示中的类型；筛选在显示时生效（`cached_kinds_view` / `filterAndSort`）。`cache_store` 每次保存后执行被动 `wal_checkpoint`，关闭时执行 `TRUNCATE`；`info()` 将 `items` 部分计为条目，将所有行计为大小。

## 按拉取请求的预览安装程序 (1.3.5)

`.github/workflows/preview-setup.yml` 构建 x64 安装程序，再用 `installer_combo.iss` 生成合并的 `…-Windows-Setup.exe`（不含 ARM64 程序；脚本仅在其存在时加入），运行安装窗口自检，并作为构件 `preview-windows-setup` 上传（保留 7 天）。同一拉取请求的新推送会取消旧的构建。

## 添加语言 (3.6.0)

桌面应用的所有文字都在 `languages/<code>.json` 中，每种语言一个文件，按主题排列。新语言不需要写代码：

1. `python packaging/languages.py new <code> <名称> <英文名称>` 会生成带英文文本的文件。第一行写明语言的名称以及各系统对它的叫法；没有别的列表（3.6.5）。
2. 进行翻译，`{花括号}` 中的内容保持不变。`python packaging/languages.py open <code>` 会显示还缺什么。
3. 先运行 `python packaging/languages.py write`，再运行 `check`。这样安装程序里也会有该语言。
4. 手机应用、浏览器扩展、插件、本 Wiki、README 和更新日志也都包括在内。`python packaging/language_complete.py <code>` 会显示还缺什么；只有什么都不缺时，一种语言才会发布。只有方言（`dialect_of`）不需要 Wiki、更新日志和 Setup 中的询问。它也没有自己的 README：所属语言的 README 用几行介绍它，其余内容见 Wiki 页面 `<语言>-Dialects`。

## 保持本 Wiki 最新

Wiki 位于仓库的 **`docs/wiki/`** 中。每次推送到 `main` 且涉及 `docs/wiki/` 时，工作流 `wiki.yml` 会把它复制到 GitHub Wiki。**不要在 Wiki 网站上编辑页面**——它们会被覆盖。

- 英文页面：`docs/wiki/<Page>.md`
- 翻译：`docs/wiki/<lang>-<Page>.md`（Wiki 页面名称必须唯一）
- 每次修改功能或设置 → 在同一个 pull request 中更新英文页面**和** 40 种翻译。
- `tests/test_wiki.py` 检查每个页面都存在于全部 41 种语言中，并且 Wiki 链接指向已存在的页面。
