# Hướng dẫn cho nhà phát triển

## Cấu trúc kho mã

| Đường dẫn | Nội dung |
|---|---|
| `src/steam_idle/` | Chương trình Python/Qt (`app.py` Giao diện, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = một game, `library.py`, `freepackages.py`, công cụ …) |
| `mobile/` | ứng dụng điện thoại (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | Các bài kiểm thử Python (`unittest`), thư viện Steam giả viết bằng C |
| `packaging/` | Script PyInstaller/Inno Setup, công cụ hỗ trợ dựng |
| `docs/` | `REMOTE_API.md`, bản dịch trong `docs/i18n/<lang>/`, **wiki này trong `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Chạy và kiểm thử

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: giao diện đồ họa
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI dùng unittest – viết bài kiểm thử dưới dạng unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

Worker in ra `STATUS starting|achievements|running|finished|stopped|error`; mã thoát `0` xong/đã dừng, `2` vấn đề thư viện, `3` khởi tạo Steam thất bại.

## Quy tắc của dự án

- Mọi thứ bằng **tiếng Anh**, cộng thêm 40 bản dịch: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Một số phiên bản chung trong `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Không bao giờ có phần hai chữ số (không có 2.10.0); việc nhỏ = tăng số cuối.
- Mỗi phiên bản: các mục trong `CHANGELOG.md`, `CHANGELOG-Python.md` (và `CHANGELOG-Mobile.md` nếu ứng dụng điện thoại thay đổi) cùng 40 bản dịch của chúng.
- Kho mã dùng **SHA-256 object ID**: `actions/checkout` không hoạt động, các workflow dùng `git init --object-format=sha256`.
- Chỉ lưu tệp dữ liệu qua **safe_store** (`src/steam_idle/safe_store.py`): tệp tạm duy nhất, kiểm tra, `.bak`, khóa và hợp nhất khi nhiều chương trình cùng lưu (cửa sổ, chế độ máy chủ). Dữ liệu kiểm thử dùng chung: `tests/fixtures/shared/`.

## Phát hành

Mỗi lần push lên `main` dựng một bản phát hành `v<VERSION>`: Windows Setup/Portable, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android `.apk`, iOS `.ipa` chưa ký, ZIP mã nguồn và một gói Docker trên GHCR. Các tệp Mac và iPhone đến sau bản phát hành (`mac-files.yml`).

Bản phát hành chỉ được dựng sau khi job `verify` (`python -m unittest`) đã đạt.

## SQLite (1.3.3)

Chương trình dùng bản SQLite được ghim trong `third_party/sqlite` (`VERSION.json` giữ phiên bản và SHA3-256 của mọi tệp từ sqlite.org). Bản dựng Windows của ứng dụng Python lấy `sqlite3.dll` chính thức của phiên bản đó. Job CI *SQLite is the newest release* chuyển đỏ khi sqlite.org có bản mới hơn: chạy `python packaging/sqlite_latest.py --update` và commit `third_party/sqlite`.

## Bộ nhớ đệm Free Packages theo từng loại (1.3.4)

Việc tìm trong Cửa hàng chạy một lần cho mỗi loại nội dung (`stream_all_kinds` / `FreeScanOptions.onlyKind`), các loại đang hiện chạy trước; bộ lọc được áp dụng khi hiển thị (`cached_kinds_view` / `filterAndSort`). `cache_store` chạy một `wal_checkpoint` thụ động sau mỗi lần lưu và `TRUNCATE` khi đóng; `info()` đếm phần `items` là số mục và mọi dòng là dung lượng.

## Setup xem trước cho mỗi pull request (1.3.5)

`.github/workflows/preview-setup.yml` dựng Setup x64, rồi dựng `…-Windows-Setup.exe` kết hợp bằng `installer_combo.iss` (các chương trình ARM64 được bỏ ra, script chỉ thêm chúng khi có), chạy bài tự kiểm tra của cửa sổ Setup và tải lên dưới dạng artifact `preview-windows-setup` (giữ 7 ngày). Lần push mới hơn vào cùng pull request sẽ hủy bản dựng cũ hơn.

## Thêm một ngôn ngữ (3.6.0)

Mọi văn bản của ứng dụng trên máy tính nằm trong `languages/<code>.json`, mỗi ngôn ngữ một tệp, sắp xếp theo chủ đề. Ngôn ngữ mới không cần viết mã:

1. `python packaging/languages.py new <code> <tên> <tên tiếng Anh>` tạo tệp với văn bản tiếng Anh. Dòng đầu tiên cho biết tên ngôn ngữ và cách các hệ thống gọi nó; không có danh sách nào khác (3.6.5).
2. Dịch nó và giữ nguyên mọi thứ trong `{curly brackets}`. `python packaging/languages.py open <code>` cho biết còn thiếu gì.
3. `python packaging/languages.py write` rồi `check`. Bước này cũng thêm ngôn ngữ vào các bộ Setup.
4. Ứng dụng điện thoại, tiện ích trình duyệt, các plugin, wiki này, README và nhật ký thay đổi cũng thuộc về đó. `python packaging/language_complete.py <code>` cho biết còn thiếu gì; một ngôn ngữ chỉ ra mắt khi không còn thiếu gì. Chỉ phương ngữ (`dialect_of`) mới không cần wiki, nhật ký thay đổi và câu hỏi trong Setup. Phương ngữ cũng không có README riêng: README của ngôn ngữ đó giới thiệu nó trong vài dòng, phần còn lại nằm ở trang wiki `<ngôn ngữ>-Dialects`.

## Giữ wiki này luôn mới

Wiki nằm trong **`docs/wiki/`** của kho mã. Workflow `wiki.yml` chép nó sang wiki GitHub ở mỗi lần push lên `main` có đụng đến `docs/wiki/`. **Đừng sửa trang trên website wiki** – chúng sẽ bị ghi đè.

- Các trang tiếng Anh: `docs/wiki/<Page>.md`
- Bản dịch: `docs/wiki/<lang>-<Page>.md` (tên trang wiki phải là duy nhất)
- Mỗi thay đổi về tính năng hay cài đặt → cập nhật trang tiếng Anh **và** 40 bản dịch trong cùng một pull request.
- `tests/test_wiki.py` kiểm tra rằng mọi trang đều có bằng cả 41 ngôn ngữ và các liên kết wiki trỏ tới trang có thật.
