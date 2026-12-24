# 개발자 가이드

## 저장소 구조

| 경로 | 내용 |
|---|---|
| `src/steam_idle/` | Python/Tkinter 프로그램(`app.py` GUI, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = 게임 하나, `library.py`, `freepackages.py`, 도구 …) |
| `flutter_preview/` | Flutter/Dart 프로그램(`lib/main.dart`, `lib/core/*`, Dart 워커 `bin/steam_worker.dart`) |
| `mobile/` | 휴대폰 앱(Flutter, Android + iOS) |
| `tests/` | Python 테스트(`unittest`), C로 만든 가짜 Steam 라이브러리 |
| `packaging/` | PyInstaller/Inno Setup 스크립트, 빌드 도우미 |
| `docs/` | `REMOTE_API.md`, `docs/i18n/<lang>/`의 번역, **이 위키는 `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `wiki.yml` |

## 실행과 테스트

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: GUI
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI는 unittest 사용 – 테스트는 unittest.TestCase로 작성
cd flutter_preview && flutter test
```

워커는 `STATUS starting|achievements|running|finished|stopped|error`를 출력합니다. 종료 코드 `0` 완료/정지, `2` 라이브러리 문제, `3` Steam init failed.

## 프로젝트 규칙

- 모든 것은 **영어**로, 그리고 16개 번역: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi`.
- **두 프로그램 모두** 모든 기능을 갖습니다(기능 동등성).
- 공통 버전 번호 하나를 `VERSION`, `src/steam_idle/__init__.py`, `flutter_preview/pubspec.yaml`, `mobile/pubspec.yaml`, `flutter_preview/lib/main.dart`의 `kAppVersion`, `mobile/lib/version.dart`에. 두 자리 부분은 절대 금지(2.10.0 불가). 작은 변경 = 패치 단계.
- 버전마다: `CHANGELOG-Python.md`, `CHANGELOG-Flutter.md`(휴대폰 앱이 바뀌었으면 `CHANGELOG-Mobile.md`도)에 항목을 추가하고 16개 번역도.
- 저장소는 **SHA-256 객체 ID**를 씁니다: `actions/checkout`이 동작하지 않아 워크플로는 `git init --object-format=sha256`을 사용합니다.
- 데이터 파일은 반드시 **safe_store**(`src/steam_idle/safe_store.py` / `flutter_preview/lib/core/safe_store.dart`)로만 저장합니다: 고유한 임시 파일, 검사, `.bak`, 잠금, 두 프로그램이 저장할 때의 병합. 두 앱 공용 테스트 데이터: `tests/fixtures/shared/`.

## 릴리스

`main`에 push할 때마다 릴리스 `v<VERSION>` 하나를 빌드합니다: 두 프로그램의 Windows Setup/Portable + Combo Setup, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb`(x86_64 + arm64), Android `.apk`, 서명 없는 iOS `.ipa`, 소스 ZIP, GHCR Docker 패키지. Mac 및 iPhone 파일은 릴리스 후에 추가됩니다 (`mac-files.yml`).

릴리스는 `verify` 작업(모든 Python·Flutter 테스트와 `flutter analyze`)이 통과한 뒤에만 빌드됩니다.

## SQLite (3.7.6)

두 프로그램은 `third_party/sqlite`에 고정된 SQLite를 사용합니다(`VERSION.json`에 버전과 sqlite.org 각 파일의 SHA3-256이 있습니다). Flutter 앱은 `flutter_preview/pubspec.yaml`의 `hooks` 섹션으로 `sqlite3.c`를 컴파일하고, Python 앱의 Windows 빌드는 그 버전의 공식 `sqlite3.dll`을 사용합니다. sqlite.org에 더 새 버전이 나오면 CI 작업 *SQLite is the newest release*가 빨간색이 됩니다. `python packaging/sqlite_latest.py --update`를 실행하고 `third_party/sqlite`를 커밋하세요. `sqlite3.c`와 `sqlite3.h`는 git에 두지 않습니다(코드 스캐너가 SQLite 코드를 우리 코드로 보고하기 때문). `python packaging/sqlite_latest.py --fetch`가 Flutter 빌드 전마다 고정된 SHA3-256으로 확인하며 내려받습니다. 로컬에서도 한 번 실행하세요.

## 종류별 Free Packages 캐시 (3.7.7)

상점 검색은 콘텐츠 종류마다 한 번 실행되며(`stream_all_kinds` / `FreeScanOptions.onlyKind`) 표시 중인 종류가 먼저입니다. 필터는 표시할 때 적용됩니다(`cached_kinds_view` / `filterAndSort`). `cache_store`는 저장할 때마다 패시브 `wal_checkpoint`, 닫을 때 `TRUNCATE`를 실행하며, `info()`는 `items` 부분을 항목으로, 모든 행을 크기로 셉니다.

## 풀 리퀘스트별 미리보기 설치 프로그램 (3.7.8)

`.github/workflows/preview-setup.yml`는 Python과 Flutter의 x64 설치 프로그램을 병렬로 빌드한 뒤 `installer_combo.iss`로 통합 `…-Windows-Setup.exe`를 만듭니다(ARM64 프로그램 제외, 스크립트는 있을 때만 넣습니다). 설치 창 자체 테스트를 실행하고 `preview-windows-setup` 아티팩트(7일 보관)로 업로드합니다. 같은 풀 리퀘스트에 더 새로운 푸시가 오면 이전 빌드는 취소됩니다.

## 이 위키를 최신으로 유지하기

위키는 저장소의 **`docs/wiki/`**에 있습니다. 워크플로 `wiki.yml`은 `docs/wiki/`를 건드리는 `main` push마다 이를 GitHub 위키로 복사합니다. **위키 웹사이트에서 페이지를 편집하지 마세요** – 덮어써집니다.

- 영어 페이지: `docs/wiki/<Page>.md`
- 번역: `docs/wiki/<lang>-<Page>.md`(위키 페이지 이름은 고유해야 함)
- 기능이나 설정을 바꿀 때마다 → 같은 pull request에서 영어 페이지**와** 16개 번역을 업데이트.
- `tests/test_wiki.py`는 모든 페이지가 17개 언어 전부에 있는지, 위키 링크가 존재하는 페이지를 가리키는지 확인합니다.
