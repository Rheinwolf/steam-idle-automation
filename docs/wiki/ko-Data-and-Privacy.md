# 데이터와 개인정보

## 내 데이터는 어디에?

기본값은 **`문서/Steam Idle Automation`** – 두 프로그램과 모든 버전이 공유합니다. *설정 → 데이터 폴더*에서 바꿀 수 있습니다: 프로그램 옆(포터블), 시스템의 앱 데이터 폴더, 또는 원하는 아무 폴더. 기존 파일은 복사되며 아무것도 삭제되지 않습니다.

## 파일

| 파일 | 내용 |
|---|---|
| `config.json` | 모든 설정 |
| `done.json` / `achievements_done.json` | 완료한 게임(멈췄다가 이어 갈 수 있도록) |
| `claimed_free.json` | 받은/건너뛴 무료 패키지, 활성화 카운터 |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | Steam 상점 데이터 캐시; `free_cache.json`과 `appdetails_cache.json`은 한 줄에 한 항목씩 읽기 쉽게 저장 (3.3.8) |
| `eta_stats.json` | 시간 예측이 학습한 내용 |
| `first_seen.json` | 게임이 처음 나타난 시점(환불 보호) |
| `own_prices.json` | 직접 정한 가격(시간당 가격 목표) |
| `free_watch.json`, `wishlist_alerts.json` | 감시자와 할인 알림 기록 |
| `keys_redeemed.json` | 등록한 키, **가려짐** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | 휴대폰 리모컨 인증서 |
| `steam_idle.log` (+ 조각) | 로그 파일 |
| `savegames/`, `collections_backup/` | 백업 |
| `location.json` (사용자별) | 어떤 데이터 폴더가 활성인지 |

## 무엇이 어디로 가나요

- 프로그램은 **오직** Steam(상점, 커뮤니티, Web API)과 – 사용하는 경우 – IsThereAnyDeal, GitHub(업데이트 확인)와만 통신합니다.
- 텔레메트리 없음, 저희 쪽 계정 없음, 클라우드 없음.
- 휴대폰 리모컨: 휴대폰 ↔ PC 직접, 암호화.

## 비밀 정보

- **Steam 비밀번호:** 필요 없고, 저장하지도 않습니다.
- **상점 쿠키:** Windows에서는 자격 증명 관리자에, 다른 곳에서는 *로그인 유지*가 켜져 있을 때만 `config.json`에.
- **API 키:** `config.json`에. 로그는 키, 쿠키, 코드를 자동으로 숨깁니다.
- `config.json`이나 설정 화면 스크린샷을 공유하지 마세요.

## 모두 삭제

프로그램을 제거한 다음 `문서/Steam Idle Automation`을 삭제하세요. Windows에서는 자격 증명 관리자의 `SteamIdleAutomation/FreePackagesCookies` 항목도 지우세요.
