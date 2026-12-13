# 변경 내역

> 🌍 [English](../../../CHANGELOG.md) · 한국어

이 프로젝트의 주요 변경 사항은 모두 이 파일에 기록됩니다. 형식은 [Keep a Changelog](https://keepachangelog.com/ko/1.1.0/)를 따르며, 프로젝트는 [유의적 버전](https://semver.org/lang/ko/)을 사용합니다.

## [0.2.0] – 2026-12-13

### 추가됨
- 백그라운드 워커 `steam_idle.worker`: `steam_api64.dll`(ctypes)을 통해 게임의 AppID로 Steam에 등록하고, 정해진 시간 동안 실행한 뒤 정상적으로 종료합니다.
- 여러 SDK 버전 지원(`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 및 구형 접근 방식; 선택적 `RequestCurrentStats`).
- 모든 도전 과제 선택적 달성 처리(`--achievements`, 기본값: 꺼짐).
- 중지 파일, 부모 프로세스 감시 또는 Ctrl+C로 중지.
- `test_worker.bat`: AppID 480(Spacewar)으로 2분간 더블 클릭 테스트.
- 모의 Steam 라이브러리를 사용한 자동 테스트와 테스트 워크플로.

## [0.1.1] – 2026-12-13

### 수정됨
- `actions/checkout`이 SHA-256 저장소를 지원하지 않으므로, 릴리스 워크플로가 이제 git으로 직접 코드를 가져옵니다.

## [0.1.0] – 2026-12-13

### 추가됨
- 프로젝트 골격: README, MIT 라이선스, `.gitignore`, 변경 내역.
- 자동 릴리스 및 패키지 워크플로(GitHub Actions).
- 설치 가이드와 로드맵.
- README와 변경 내역의 16개 언어 번역(`docs/i18n/`).
