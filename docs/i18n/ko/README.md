# Steam Idle Automation

> 🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · **한국어** · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md)

> ℹ️ 이 문서는 번역본입니다. 영어 원문이 기준입니다.

**본인의** Steam 라이브러리를 차례로 처리하며, 실제로 게임을 실행하지 않고도 Steam이 각 게임의 플레이 시간을 집계하게 하는 GUI 기반의 작은 Windows 도구(Python + Tkinter)입니다.

> ⚠️ **상태: 베타(v0.15.0).** Windows 실행 파일(설치 프로그램 및 포터블 `.exe`), 전체 로컬 라이브러리, 플레이 시간 및 도전 과제 개요, 속도 조절, 공유 데이터 폴더가 준비되었습니다. 마무리 작업과 전체 설명서는 v1.0.0에서 제공됩니다. [로드맵](#로드맵)을 참고하세요.

## 제공할 기능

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
| 1.0.0 | 마무리 작업 및 전체 설명서 | ⏳ |

## 면책 조항

이 프로젝트는 **본인의** Steam 계정에서만 사용하도록 만들어졌습니다. 플레이 시간 방치 누적과 도전 과제 달성 처리는 Steam 구독자 계약의 취지와 개별 게임의 규칙에 어긋날 수 있습니다. 안티치트 보호가 있는 게임에서는 절대 사용하지 마세요. 사용에 따른 책임은 본인에게 있습니다. 이 프로젝트는 Valve Corporation과 관련이 없습니다. Steam 및 Steam 로고는 Valve Corporation의 상표입니다.

## 라이선스

[MIT](../../../LICENSE) – 법적 효력은 영어 라이선스 원문에만 있습니다.
