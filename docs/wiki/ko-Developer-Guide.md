# 개발자 가이드

## 저장소 구조

| 경로 | 내용 |
|---|---|
| `src/steam_idle/` | Python/Qt 프로그램(`app.py` GUI, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = 게임 하나, `library.py`, `freepackages.py`, 도구 …) |
| `mobile/` | 휴대폰 앱(`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | Python 테스트(`unittest`), C로 만든 가짜 Steam 라이브러리 |
| `packaging/` | PyInstaller/Inno Setup 스크립트, 빌드 도우미 |
| `docs/` | `REMOTE_API.md`, `docs/i18n/<lang>/`의 번역, **이 위키는 `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## 실행과 테스트

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: GUI
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI는 unittest 사용 – 테스트는 unittest.TestCase로 작성
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

워커는 `STATUS starting|achievements|running|finished|stopped|error`를 출력합니다. 종료 코드 `0` 완료/정지, `2` 라이브러리 문제, `3` Steam init failed.

## 프로젝트 규칙

- 모든 것은 **영어**로, 그리고 40개 번역: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- 공통 버전 번호 하나를 `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`에. 두 자리 부분은 절대 금지(2.10.0 불가). 작은 변경 = 패치 단계.
- 버전마다: `CHANGELOG.md`, `CHANGELOG-Python.md`(휴대폰 앱이 바뀌었으면 `CHANGELOG-Mobile.md`도)에 항목을 추가하고 40개 번역도.
- 저장소는 **SHA-256 객체 ID**를 씁니다: `actions/checkout`이 동작하지 않아 워크플로는 `git init --object-format=sha256`을 사용합니다.
- 데이터 파일은 반드시 **safe_store**(`src/steam_idle/safe_store.py`)로만 저장합니다: 고유한 임시 파일, 검사, `.bak`, 잠금, 여러 프로그램(창, 서버 모드)이 저장할 때의 병합. 공용 테스트 데이터: `tests/fixtures/shared/`.

## 릴리스

`main`에 push할 때마다 릴리스 `v<VERSION>` 하나를 빌드합니다: Windows Setup/Portable, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb`(x86_64 + arm64), Android `.apk`, 서명 없는 iOS `.ipa`, 소스 ZIP, GHCR Docker 패키지. Mac 및 iPhone 파일은 릴리스 후에 추가됩니다 (`mac-files.yml`).

릴리스는 `verify` 작업(`python -m unittest`)이 통과한 뒤에만 빌드됩니다.

## SQLite (1.3.3)

프로그램은 `third_party/sqlite`에 고정된 SQLite를 사용합니다(`VERSION.json`에 버전과 sqlite.org 각 파일의 SHA3-256이 있습니다). Python 앱의 Windows 빌드는 그 버전의 공식 `sqlite3.dll`을 사용합니다. sqlite.org에 더 새 버전이 나오면 CI 작업 *SQLite is the newest release*가 빨간색이 됩니다. `python packaging/sqlite_latest.py --update`를 실행하고 `third_party/sqlite`를 커밋하세요.

## 종류별 Free Packages 캐시 (1.3.4)

상점 검색은 콘텐츠 종류마다 한 번 실행되며(`stream_all_kinds` / `FreeScanOptions.onlyKind`) 표시 중인 종류가 먼저입니다. 필터는 표시할 때 적용됩니다(`cached_kinds_view` / `filterAndSort`). `cache_store`는 저장할 때마다 패시브 `wal_checkpoint`, 닫을 때 `TRUNCATE`를 실행하며, `info()`는 `items` 부분을 항목으로, 모든 행을 크기로 셉니다.

## 풀 리퀘스트별 미리보기 설치 프로그램 (1.3.5)

`.github/workflows/preview-setup.yml`는 x64 설치 프로그램을 빌드한 뒤 `installer_combo.iss`로 통합 `…-Windows-Setup.exe`를 만듭니다(ARM64 프로그램 제외, 스크립트는 있을 때만 넣습니다). 설치 창 자체 테스트를 실행하고 `preview-windows-setup` 아티팩트(7일 보관)로 업로드합니다. 같은 풀 리퀘스트에 더 새로운 푸시가 오면 이전 빌드는 취소됩니다.

## 언어 추가하기 (3.6.0)

데스크톱 앱의 모든 문구는 `languages/<code>.json`에 있으며, 언어마다 파일 하나, 주제별로 정리되어 있습니다. 새 언어에는 코드가 필요 없습니다:

1. `python packaging/languages.py new <code> <이름> <영어 이름>`이 영어 문구가 든 파일을 만듭니다. 첫 줄에 언어 이름과 시스템에서 부르는 이름이 들어 있으며 다른 목록은 없습니다(3.6.5).
2. 번역하되 `{중괄호}` 안의 내용은 그대로 둡니다. `python packaging/languages.py open <code>`가 아직 빠진 것을 보여 줍니다.
3. `python packaging/languages.py write` 다음에 `check`를 실행합니다. 설치 프로그램에도 언어가 추가됩니다.
4. 휴대폰 앱, 브라우저 확장, 플러그인, 이 위키, README, 변경 기록도 포함됩니다. `python packaging/language_complete.py <code>` 명령이 빠진 것을 보여 주며, 빠진 것이 없어야 언어가 공개됩니다. 방언(`dialect_of`)만 위키, 변경 기록, Setup의 질문 없이도 됩니다. 방언에는 자체 README도 없습니다. 해당 언어의 README가 몇 줄로 소개하고, 나머지는 위키 페이지 `<언어>-Dialects`에서 설명합니다.

## 이 위키를 최신으로 유지하기

위키는 저장소의 **`docs/wiki/`**에 있습니다. 워크플로 `wiki.yml`은 `docs/wiki/`를 건드리는 `main` push마다 이를 GitHub 위키로 복사합니다. **위키 웹사이트에서 페이지를 편집하지 마세요** – 덮어써집니다.

- 영어 페이지: `docs/wiki/<Page>.md`
- 번역: `docs/wiki/<lang>-<Page>.md`(위키 페이지 이름은 고유해야 함)
- 기능이나 설정을 바꿀 때마다 → 같은 pull request에서 영어 페이지**와** 40개 번역을 업데이트.
- `tests/test_wiki.py`는 모든 페이지가 41개 언어 전부에 있는지, 위키 링크가 존재하는 페이지를 가리키는지 확인합니다.
