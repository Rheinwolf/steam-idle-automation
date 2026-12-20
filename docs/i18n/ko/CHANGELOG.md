# 변경 내역

> 🌍 [English](../../../CHANGELOG.md) · 한국어

두 프로그램 모두에 해당하는 변경 사항은 여기에 **한 번만**, 최신순으로 적습니다. 아래 두 프로그램 변경 기록에는 그 프로그램만의 변경 사항만 적습니다.

Steam Idle Automation은 두 개의 독립 프로그램으로 구성되며, 각각 자체 변경 내역이 있습니다:

- 🐍 [Steam Idle Automation (Python/Tkinter)](CHANGELOG-Python.md)
- 🎯 [Steam Idle Automation (Flutter/Dart)](CHANGELOG-Flutter.md)

## [3.6.4] – 2026-12-20

### 변경 – 하나의 공통 변경 기록
- 두 프로그램 모두에 해당하는 변경 사항은 이제 `CHANGELOG.md` 와 릴리스 노트 맨 위(*두 프로그램의 새 기능*)에 **한 번만** 적습니다. Python 과 Flutter 변경 기록에는 각자의 변경 사항만 적고, 없으면 *개별 변경 사항 없음* 이라고 적습니다.

## [3.6.3] – 2026-12-20

### 추가 – 카탈로그가 Steam의 모든 것을 색인, 통계 창 포함
- **모든 앱, 모든 종류:** Steam 카탈로그가 이제 게임, 체험판, DLC, 모드, 소프트웨어, 사운드트랙, 동영상, 하드웨어를 모두 담고 각각의 상점 정보(종류, 무료 여부, 가격, 할인, 패키지, 본편, 체험판, 도전 과제, 트레이딩 카드)를 저장합니다(`IStoreBrowseService/GetItems`, 키 불필요, 요청당 앱 200개). 하루보다 오래된 정보는 다시 가져오고, 게임 페이지에서 찾은 체험판도 카탈로그에 추가합니다.
- **도전 과제:** 도전 과제 수와 Steam 프로필 확인은 실제로 도전 과제가 있는 앱에만 묻기 때문에 전체 실행이 훨씬 짧아집니다.
- **Free Packages** 는 본편과 유료/무료 확인을 먼저 카탈로그에서 읽고, 아직 보유하지 않은 카탈로그의 무료 후보(패키지가 있는 0 €, free to play)를 목록에 추가합니다.
- **카탈로그 통계 …:** 새 창에서 Steam에 종류별로 앱이 몇 개인지, 지금 무료·free to play·무료 배포(100 % 할인)·할인 중인 앱이 몇 개인지, 도전 과제와 카드가 있는 앱, 그중 내가 가진 앱 수, 프로필 확인 진행 상황을 보여 줍니다.
- **도전 과제 잠재력:** 도전 과제 탭에 모든 free package를 받고 그 안의 도전 과제를 전부 달성하면 몇 개가 되는지도 표시합니다(*잠재력 …*: 내 도전 과제, 아직 없는 free package, 그 도전 과제 수, 합계, 남은 수, 도전 과제가 가장 많은 free package). 이미 가진 앱은 한 번만 셉니다.
- **테스트:** Python +6(`tests/test_catalog.py`, `tests/test_ach_potential.py`), Flutter +2(`test/catalog_test.dart`, `test/ach_potential_test.dart`)
