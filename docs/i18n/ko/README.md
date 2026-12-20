# Steam Idle Automation

> 🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · **한국어** · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md)

> ℹ️ 이 문서는 번역본입니다. 영어 원문이 기준입니다.

**본인의** Steam 라이브러리를 위한 GUI 기반 올인원 도구 모음입니다. 플레이 시간을 쌓고, 원하는 속도로 업적을 해제하며(선택 사항, 기본값은 꺼짐), 무료 Steam 패키지를 받고, 그 밖에도 다양한 Steam 도우미 기능을 제공합니다. 게임을 실제로 실행하지 않고, 터미널도 필요 없으며, 설정 파일을 직접 편집할 필요도 없습니다. 두 개의 독립 프로그램(Python/Tkinter: Windows, macOS Apple Silicon, Linux / Flutter/Dart: Windows)과 선택 사항인 휴대폰 리모컨(Android/iOS)으로 제공됩니다.

> ✅ **최신 릴리스 ([GitHub Releases](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)) – Windows x64, macOS Apple Silicon (ARM64), Linux x86_64 및 Linux ARM64.** 4개 플랫폼용 네이티브 패키지(Windows `.exe`, macOS ARM64 `.dmg`, Linux `.tar.gz` + `.deb`), 로컬/Web API 라이브러리, 플레이 시간·도전 과제(7가지 정렬)·미니 브라우저 Free Packages 및 공유 폴더 `Documents/Steam Idle Automation`을 지원합니다.

## 두 개의 독립 프로그램

Steam Idle Automation은 따로 또는 나란히 설치·사용·업데이트할 수 있는 **두 개의 독립 프로그램**으로 제공됩니다:

| | 🐍 **Python/Tkinter** | 🎯 **Flutter/Dart** |
|---|---|---|
| 이름 | Steam Idle Automation vX.X (Python/Tkinter) | Steam Idle Automation vX.X (Flutter/Dart) |
| Windows | `…-Python-Tkinter-Setup.exe` / `…-Python-Tkinter-Portable.exe` | `…-Flutter-Dart-Setup.exe` / `…-Flutter-Dart-Portable.exe` / `…-Flutter-Dart-Portable.zip` |
| macOS / Linux | `…-Python-Tkinter-macos-arm64.dmg` / `-Portable.zip`, `…-Python-Tkinter-linux-….tar.gz/.deb/-Portable.AppImage` | – |
| 변경 내역 | [CHANGELOG-Python.md](CHANGELOG-Python.md) | [CHANGELOG-Flutter.md](CHANGELOG-Flutter.md) |

**🧩 둘 다 한 번에 (Windows):** `…-Combo-Setup.exe`는 두 프로그램을 위한 하나의 Setup입니다. 각 프로그램을 자체 Setup과 똑같이 설치하거나 업데이트합니다 – 이름, 폴더, 바로 가기, 제거 프로그램, 업데이트 확인이 각각 따로입니다. 원하지 않는 쪽은 체크를 해제하세요. 나중에 다시 실행하면 둘 다 업데이트됩니다.

**🎒 Linux와 Mac용 포터블:** `…-Python-Tkinter-linux-x86_64-Portable.AppImage`(또는 `-arm64-`)는 파일 하나입니다. 실행 가능하게 만들고(`chmod +x` 또는 *속성 → 실행 허용*) 더블클릭하면 끝, 설치가 필요 없습니다. Mac에서는 `…-Python-Tkinter-macos-arm64-Portable.zip`의 압축을 풀고 `SteamIdleAutomation.app`을 실행하세요(처음에는 Apple 서명이 없으므로 오른쪽 클릭 → **열기**).

모든 릴리스에는 공통 버전 번호로 두 프로그램이 함께 들어 있습니다. 각 프로그램은 스스로 업데이트를 확인하고, 자신의 변경 사항만 보여 주며, 자신의 Setup만 내려받습니다. 설정과 진행 상황(`문서/Steam Idle Automation`)은 공유됩니다.

## 주요 기능

- Steam Web API(`IPlayerService/GetOwnedGames`, 플레이한 무료 게임 포함)를 통해 전체 Steam 라이브러리를 불러옵니다.
- 게임마다 보이지 않는 백그라운드 프로세스를 시작합니다. 이 프로세스는 `steam_api64.dll`(`ctypes`를 통한 Steamworks Flat API)로 게임의 AppID를 사용해 Steam에 등록되므로, Steam은 게임을 "실행 중"으로 표시하고 플레이 시간을 집계합니다.
- **선택 사항:** 게임의 모든 도전 과제를 달성 처리합니다(**기본값: 꺼짐**).
- 각 게임을 설정 가능한 시간(기본값: 12시간) 동안 실행한 뒤 정상적으로 종료합니다.
- 최대 30개 게임 동시 실행(Steam 제한은 32개), 변경 가능.
- 이미 완료한 게임(진행 상황이 저장되므로 중단 후 나중에 이어서 할 수 있음), 플레이 시간 한도를 넘은 게임, 제외 목록(기본값: CS2, Dota 2, TF2, PUBG, Apex 레전드, Rust, 레인보우 식스 시즈, GTA V 등 멀티플레이/안티치트 게임)을 건너뜁니다.
- 실시간 로그 창, 상태 표시줄, `config.json`에 설정 저장, `start.bat` 더블 클릭으로 실행.

## 요구 사항

- Windows 10 또는 11
- [Python 3.10 이상](https://www.python.org/downloads/)(설치 시 **"Add python.exe to PATH"** 체크)
- 실행 중이며 로그인된 Steam 클라이언트
- Steam Web API 키와 SteamID64(아래 참고)
- `steam_api64.dll` 사본(아래 참고 – Valve 소유이므로 이 저장소에는 **포함되어 있지 않습니다**)

## 로컬 모드(API 키 없음) vs Steam Web API 키

| 항목 | ⚡ 로컬 Steam 클라이언트만 사용(키 없음) | ✔ Steam Web API 키 + 로컬 캐시 *(권장)* |
|---|---|---|
| **설정** | 설정 불필요 – 즉시 시작, `loginusers.vdf`에서 계정 자동 감지 | <https://steamcommunity.com/dev/apikey>에서 무료 키 발급 |
| **비공개 Steam 프로필** | ✅ 게임 세부 정보가 비공개여도 작동 | ❌ *게임 세부 정보 → 공개* 필요 |
| **라이브러리 완성도** | 로컬 캐시된 보유·무료 게임, 앱 및 도구(`packageinfo.vdf` / `appinfo.vdf`) | 전체 Web API + 로컬 캐시 결합(누락 없음) |
| **플레이 시간 정확도** | **이 PC**에 동기화된 로컬 플레이 시간(`localconfig.vdf`) | ✅ 모든 PC / Steam Deck 기준 정확한 **클라우드 플레이 시간** |
| **사전 도전 과제 수** | `appcache/stats/*.bin`에 캐시된 게임만 표시(그 외 `?`) | ✅ 모든 게임의 정확한 `달성 / 전체`(약 3초), 100% 완료 게임 자동 건너뜀 |
| **아이들링 및 달성 해제** | ✅ 100% 동일(실행 중인 Steam 클라이언트 + `steam_api64.dll`) | ✅ 100% 동일(실행 중인 Steam 클라이언트 + `steam_api64.dll`) |

## 설치(단계별)

1. **다운로드:** 프로젝트 페이지에서 초록색 **Code** 버튼 → **Download ZIP**을 클릭하거나, [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases)에서 최신 ZIP을 내려받아 원하는 폴더에 압축을 풉니다.
2. **`steam_api64.dll` 준비:** Steam 라이브러리 폴더(예: `C:\Program Files (x86)\Steam\steamapps\common`)를 열고, 설치된 아무 게임 폴더에서 `steam_api64.dll`을 찾아 도구 폴더(`start.bat` 옆)에 **복사**합니다.
3. **API 키 발급:** <https://steamcommunity.com/dev/apikey>를 열고 로그인한 뒤, 도메인 이름에 `localhost`를 입력하고 약관에 동의한 후 **등록**을 클릭합니다. 키는 비밀로 유지하세요.
4. **SteamID64 확인:** Steam 클라이언트 오른쪽 위의 이름 → **계정 세부 정보**를 클릭합니다. `7656119…`로 시작하는 17자리 숫자가 SteamID64입니다.
5. **실행:** `start.bat`을 더블 클릭합니다. API 키와 SteamID64를 입력하고 **Test (2 min)**를 클릭해 Steam이 게임을 실행 중으로 표시하는지 확인한 다음, **Show list**로 처리할 게임과 소요 시간을 확인하고, 마지막으로 **Start**를 클릭합니다. 창은 언제든 닫을 수 있으며, 실행 중인 게임은 정상적으로 종료되고 다음 실행 시 중단한 곳부터 이어서 진행합니다. 인터페이스 없이 빠르게 테스트하려면 계속 `test_worker.bat`을 사용할 수 있습니다.

## 📱 휴대폰 리모컨 (3.0.0 신규)

휴대폰 브라우저에서 두 프로그램을 모두 제어하세요 – 앱 스토어도, 계정도, 클라우드도 필요 없습니다.

1. **PC에서:** *설정 → 휴대폰 리모컨 → 켜기*. QR 코드와 8자리 페어링 코드가 나타납니다.
2. **휴대폰에서 (같은 Wi-Fi):** 카메라로 QR 코드를 스캔합니다. 처음 실행할 때 Windows가 방화벽을 물으면 *액세스 허용*을 클릭하세요.
3. **앱처럼:** iPhone: *공유 → 홈 화면에 추가*; Android: *앱 설치*.

진행률과 남은 시간이 담긴 개요, ⏱ 플레이 시간·🏆 도전 과제·🎁 Free Packages 시작/정지, 검색이 되는 목록, 한 번의 탭으로 개별 게임 제어, 동시 실행 게임 수, 로그와 알림(게임이 목표 도달, 패키지 추가, 실행 완료)을 사용할 수 있습니다.

- **외출 중:** PC와 휴대폰에 [Tailscale](https://tailscale.com/)을 설치하고 *Tailscale*로 표시된 주소(100.x.x.x)를 사용하세요.
- **보안:** 기본값은 꺼짐. 모든 요청에 페어링 코드가 필요하고, 10번 틀리면 해당 주소가 1분간 잠기며, *새 코드*는 모든 휴대폰의 연결을 끊습니다. 도전 과제는 휴대폰에서 확인한 뒤에만 시작됩니다.
- **암호화(3.2.1 신규):** 연결은 PC가 직접 만든 인증서를 쓰는 HTTPS이며, 앱이 QR 코드로 지문을 확인하므로 중간의 누구도 엿듣거나 PC를 사칭할 수 없습니다. *새 인증서*: *안 함*, *시작할 때마다*, *X일/주마다* – 페어링된 휴대폰이 스스로 넘겨받습니다. 브라우저는 인증서마다 한 번 경고합니다(자체 서명). 정상입니다.
- **개발자:** 향후 네이티브 앱용 API는 [docs/REMOTE_API.md](../../REMOTE_API.md)에 설명되어 있습니다.

### 📱 Android 및 iPhone용 휴대폰 앱 (3.0.8 신규)

브라우저 페이지 대신 진짜 앱 – 같은 기능에 QR 스캐너, 여러 PC, 백그라운드 알림이 더해졌습니다. 두 휴대폰에 하나의 Flutter 코드(`mobile/`)를 사용하며, 모든 릴리스에 PC 프로그램과 같은 버전 번호로 포함됩니다.

- **Android:** 릴리스에서 `SteamIdleAutomation-vX.Y.Z-Android.apk`를 내려받아 열고 *알 수 없는 앱 설치*를 한 번 허용하세요. 업데이트는 이전 버전 위에 설치됩니다.
- **iPhone:** `SteamIdleAutomation-vX.Y.Z-iOS-unsigned.ipa`를 내려받아 [Sideloadly](https://sideloadly.io/)와 본인 Apple ID(무료)로 설치하세요. Apple은 이런 앱을 7일 동안 실행하도록 허용하며, Sideloadly가 PC에서 실행 중이면 자동으로 갱신합니다.
- **페어링:** PC에서 *설정 → 휴대폰 리모컨*을 켜고, 앱에서 *PC 추가 → QR 코드 스캔*을 누르세요.

## 🤖 AI 어시스턴트 (MCP) (3.5.3 신규)

목록을 클릭하며 다니는 대신 AI에게 물어보세요: *“내 라이브러리는 얼마나 진행됐어?”*, *“거의 끝난 게임 10개는?”*, *“Free Packages가 왜 일시 정지됐어?”*, *“가격 목표는 어떻게 작동해?”* – 허용하면 *“플레이 시간 멈춰”*도 됩니다.

이 프로그램은 **MCP**(Model Context Protocol)를 사용합니다. Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio 등 많은 앱이 이해하는 개방형 표준입니다. 모든 AI에 인터페이스 하나 – 따로 만들 필요가 없습니다.

1. *설정 → AI 어시스턴트(MCP) → AI 어시스턴트 허용.*
2. **Claude Desktop 연결**을 클릭하거나 **다른 AI 앱…**에서 앱을 골라 표시된 텍스트를 복사하세요.
3. AI 앱을 완전히 종료한 뒤 다시 시작하세요. 이렇게 물어보세요: *“Steam Idle Automation 진행 상황은?”*

- **항상 (읽기 전용):** 세 모드의 상태와 남은 시간 · 큰 목록(수천 개 게임)을 이름·상태·진행률·시간·남은 도전 과제로 검색 · 목록 통계 · 모든 목록에서 게임 찾기 · 로그(비밀 정보 제거) · 이벤트(실행 완료, 목표 도달, 패키지 추가) · 17개 언어로 된 이 설명서.
- **「제어 허용」 시에만:** 플레이 시간·도전 과제·Free Packages 시작/중지 · 라이브러리 다시 불러오기 · 동시 게임 수 · 게임 하나 시작/중지. 도전 과제는 채팅에서 당신의 *예*가 추가로 필요합니다: AI가 먼저 물어봐야 합니다.
- **기본값은 꺼짐.** 제어는 별도의 두 번째 스위치입니다(한 번 확인).
- **127.0.0.1에서만** 대기 – 네트워크나 인터넷에서는 접근할 수 없습니다.
- Steam Web API 키, 로그인 쿠키, 휴대폰 코드나 그 비밀 값은 절대 넘기지 않습니다. 로그 줄은 필터링됩니다.
- 📖 [Wiki: AI 어시스턴트 (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/ko-AI-Assistants) · [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md) · [Claude Skill](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-skill)


## 로드맵

| 버전 | 내용 | 상태 |
|---|---|---|
| 0.1.0 | 프로젝트 골격, 라이선스, 문서, 번역 | ✅ |
| 0.2.0 | 백그라운드 워커(`ctypes`를 통한 `steam_api64.dll`, 여러 SDK 버전 지원, 선택적 도전 과제) | ✅ |
| 0.3.0 | Tkinter GUI, 라이브러리 불러오기, 필터, 대기열, 진행 파일, `start.bat` | ✅ |
| 0.4.0 | 실시간 개요를 갖춘 현대적인 다크 인터페이스: 실행 중인 게임, 남은 시간, 진행 막대 | ✅ |
| 0.5.0 | 목표 플레이 시간: 각 게임은 목표를 살짝 넘길 때까지만 실행, 짧은 것부터 | ✅ |
| 0.6.0 | ‘업적만’ 모드: 플레이 시간을 쌓지 않고 업적 해제 | ✅ |
| 0.7.0 | 라이브러리 전체: 무료 라이선스, 설치된 앱/도구, 직접 입력한 AppID, 필터, 라이브러리 전체 진행률 | ✅ |
| 0.8.0 | 전체 로컬 Steam 라이브러리(`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), `steam_api64.dll` 자동 탐색, 포터블 및 설치형 `.exe` | ✅ |
| 0.9.0 | 도전 과제 속도 조절(게임당 최대 개수 + 초 간격) 및 선택 가능한 공유 데이터 폴더(`Documents\Steam Idle Automation`) | ✅ |
| 0.10.0 | 전체 도전 과제 개요(`해제됨 / 전체`, 진행률 막대, 미완료/완료 게임, 실시간 업데이트) | ✅ |
| 0.11.0 | 도전 과제 전용 동시 실행 게임 수 설정(기본 1), 플레이 시간과 독립 | ✅ |
| 0.12.0 | 선택적 API 키(즉시 실행 로컬 Steam 모드 + 장단점 비교, 키 입력 시 하이브리드 유지) | ✅ |
| 0.13.0 | 미설치 게임의 Steam 잔여물 자동 정리(빈 `shadercache` 및 레지스트리), UI 안내 및 원클릭 Steam 재시작 | ✅ |
| 0.14.0 | **🎁 무료 패키지 및 자동 파이프라인:** 상세 검색·필터(전체 / 데모 제외 / 도전 과제 / SteamDB 가져오기) → 추가(백그라운드 50/시간 루프) → 새로고침 → 도전 과제 → 플레이 시간 | ✅ |
| 0.15.0 | **🎁 무료 패키지 실시간 개요 & 도전 과제 많은 순 정렬:** 6열 실시간 표(사유/세부정보), `🏆 도전 과제 많은 순`, CookieJar 수정, 세션 확인 및 정확한 쿨다운 감지 | ✅ |
| 0.16.0 | **🎁 개요 내 Free Packages 통합, 설정 정리 및 쿨다운 자동 테스트:** 개요 안의 컴팩트 뷰(`⏱` / `🏆` / `🎁`), 세션·파이프라인을 설정으로 이동, 60초마다 자동 해제 확인 및 처음부터 누락 없이 재시작 | ✅ |
| 0.17.0 | **공유 32슬롯 풀, 독립 시작/중지, `0 = 끄기`/무한 모드 및 모든 Free Packages 실시간 스트리밍 + 캐시:** 플레이타임·도전과제·Free Packages 개별 제어(`32/32` 경고 포함), 기타 탭의 기존 도전과제 체크 제거, `x/50` 제한 없이 전 항목 실시간 정렬 및 `free_cache.json` 캐시 | ✅ |
| 0.18.0 | **3개 모든 모드의 학습형 ETA (`eta_stats.json`):** 플레이타임·도전과제·Free Packages의 남은 시간 및 완료 예정 시각 표시(수 시간~수일간의 실제 리듬을 학습해 점점 정확해짐) + 라이브 스캔 ETA | ✅ |
| 0.19.0 | **가상화 전체 목록 테이블(`VirtualTable`, 66,000+행 60 FPS):** 450행 제한 제거 – `#` 순번 열과 실시간 범위로 모든 Free Packages 스크롤 + 라이브러리 테이블 가상화 및 `packageinfo.vdf` 캐시 | ✅ |
| 0.20.0 | **자동 새로고침(시작 및 실행 중) + 대기 모드:** 시작 시 항상 갱신, 실행 중 주기적 갱신(기본 3분) 및 Free Packages 수령 시 자동 깨우기, 완료 후 수동 중지 전까지 **⏸ Standby** 대기 | ✅ |
| 0.21.0 | **중단 없는 100% Free Packages 스캐너:** 실시간 카운트다운 `HTTP 429` 자동 재개·적응형 속도 조절 및 `5xx` / `IncompleteRead` / 중간 빈 페이지 자동 재시도로 10,000~66,000+개 끝까지 스캔 | ✅ |
| 0.22.0 | **행 강조 + 더블클릭 Steam 열기, 워커 UTF-8 수정 및 100% 스캔:** 클릭 시 행 강조·더블클릭으로 Steam 이동, `cp1252` 충돌 수정, 중복 없는 결정적 `Released_DESC` 스캔 + 비차단 세션 만료 경고 | ✅ |
| 0.23.0 | **내장 Steam 미니 브라우저 로그인 및 24시간 자동 갱신(`steam_login.py`):** 원클릭 `🌐 Steam Login`으로 F12 없이 `sessionid` + `steamLoginSecure` 자동 수집 + 백그라운드 24시간 자동 갱신 | ✅ |
| 0.23.1 | **미니 브라우저 Windows 11 Edge 수정:** 호환 계층 재실행 조기 취소(`--edge-skip-compat-layer-relaunch`) 해결, CDP 추적·`Browser.close` 깔끔 종료 및 Steam 홈 이동 | ✅ |
| 0.24.0 | **설정 가능한 연속 디버그 로깅 (`debug_log.py`):** 3단계(**끔** / **중요 항목만** / **전체 상세**, `worker --debug`·HTTP/CDP/풀/크래시 포함), 재시작마다 빈 줄로 구분되는 단일 `steam_idle.log`, 민감 정보 자동 마스킹 및 **📜 로그** 도구 모음 | ✅ |
| 0.25.0 | **쿨다운 안전 3회 거부 자동 건너뛰기 및 클릭 가능한 «건너뜀 ↗» 상세 창:** 지역 제한/오류 패키지를 쿨다운 외 3회 확인 거부 시 자동 건너뛰고(순환 테스트) 사유를 `claimed_free.json`에 저장하며 **추가됨** 아래 **`X 건너뜀 ↗`** 클릭으로 필터·검색·Steam 열기·**↻ 재시도** 지원 | ✅ |
| 0.25.1 | **항상 보이는 크고 선명한 스크롤바:** 25,000~100,000+ 행에서도 최소 10% 손잡이 높이(`virtual_table.py`), 약 19px 고대비 상시 표시 스타일 및 **📜 로그** 탭 상시 스크롤바 | ✅ |
| 0.26.0 | **우클릭 수동 건너뛰기 메뉴:** **🎁 Free Packages** 행 우클릭으로 건너뛰기/취소, Steam 열기, ID 복사 지원 — 쿨다운 중에도 즉시 반영되며 **`X 건너뜀 ↗`**에 **👤 수동 건너뜀**으로 표시 | ✅ |
| 0.26.1 | **연속 3+ 차단 패키지 클러스터 대응 전체 목록 무작위 검증:** 3회 연속 `HTTP 500` 후 쿨다운 진입 전 전체 목록에서 최대 2개의 새 무작위 패키지 검증(10+ 연속 차단 게임도 멈추지 않고 자동 스킵, 쿨다운 프로브도 무작위) | ✅ |
| 1.0.0 | 마무리 작업 및 전체 설명서 | ✅ |

## 커뮤니티

[행동 강령](CODE_OF_CONDUCT.md) · [기여 안내](CONTRIBUTING.md) · [보안 정책](SECURITY.md) · [접근성](ACCESSIBILITY.md) · [지원](SUPPORT.md) · [위키](https://github.com/Rheinwolf/steam-idle-automation/wiki/ko-Home)

## 면책 조항

이 프로젝트는 **본인의** Steam 계정에서만 사용하도록 만들어졌습니다. 플레이 시간 방치 누적과 도전 과제 달성 처리는 Steam 구독자 계약의 취지와 개별 게임의 규칙에 어긋날 수 있습니다. 안티치트 보호가 있는 게임에서는 절대 사용하지 마세요. 사용에 따른 책임은 본인에게 있습니다. 이 프로젝트는 Valve Corporation과 관련이 없습니다. Steam 및 Steam 로고는 Valve Corporation의 상표입니다.

## 라이선스

[MIT](../../../LICENSE) – 법적 효력은 영어 라이선스 원문에만 있습니다.
