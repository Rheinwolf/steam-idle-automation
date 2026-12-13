# 변경 내역

> 🌍 [English](../../../CHANGELOG.md) · 한국어

이 프로젝트의 주요 변경 사항은 모두 이 파일에 기록됩니다. 형식은 [Keep a Changelog](https://keepachangelog.com/ko/1.1.0/)를 따르며, 프로젝트는 [유의적 버전](https://semver.org/lang/ko/)을 사용합니다.

## [0.3.0] – 2026-12-13

### 추가됨
- 그래픽 인터페이스(`start.bat`): API 키(숨김), SteamID64, 게임당 시간, 동시 실행 수, 플레이 시간 한도, 제외 목록, 도전 과제, 언어 입력란; 테스트, 목록 보기, 시작, 중지, 완료 목록 초기화 버튼; 실시간 로그와 상태 표시줄.
- `IPlayerService/GetOwnedGames`를 통한 라이브러리 불러오기(플레이한 무료 게임 포함), 잘못된 키나 비공개 프로필에 대한 명확한 안내.
- 최대 32개 게임을 동시에 실행하는 대기열, 완료·제외·장시간 플레이한 게임은 건너뜀; 진행 상황은 `done.json`, 설정은 `config.json`에 저장.
- 목록 보기에서 예상 총 소요 시간 표시.
- 중지 시와 창을 닫을 때 모든 게임을 정상적으로 종료.
- 로그 파일 `steam_idle.log`(인터페이스)와 `test_worker.log`(테스트 스크립트).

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
