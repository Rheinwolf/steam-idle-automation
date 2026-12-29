# 데이터와 개인정보

## 내 데이터는 어디에?

기본값은 **`문서/Steam Idle Automation`** – 모든 버전이 공유합니다. *설정 → 데이터 폴더*에서 바꿀 수 있습니다: 프로그램 옆(포터블), 시스템의 앱 데이터 폴더, 또는 원하는 아무 폴더. 기존 파일은 복사되며 아무것도 삭제되지 않습니다.

## 파일

| 파일 | 내용 |
|---|---|
| `config.json` | 모든 설정 |
| `done.json` / `achievements_done.json` | 완료한 게임(멈췄다가 이어 갈 수 있도록) |
| `claimed_free.json` | 받은/건너뛴 무료 패키지, 활성화 카운터 |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | Steam 상점 데이터 캐시; `free_cache.json`과 `appdetails_cache.json`은 한 줄에 한 항목씩 읽기 쉽게 저장 (0.9.5) |
| `steam_catalog.json` (1.1.9) | 모든 캐시, 전용 폴더에 저장(기본값 `<데이터 폴더>\cache`, 설정에서 변경 가능). 1.1.9 신규: `steam_catalog.json` = Steam의 모든 앱과 도전 과제 수 |
| `steam_cache.db` (1.3.1) | 캐시 폴더의 SQLite 파일 하나에 모든 캐시(카탈로그, 프로필 확인, Free Packages 검색, 상점 세부 정보, 가격, 태그, 라이선스 종류); 위의 JSON 캐시는 한 번 가져온 뒤 삭제됩니다. *설정 → 캐시 관리*: 새로 고침, 삭제, JSON 내보내기, 메모리만 |
| `store_pictures.db` (2.1.4) | 게임 이미지 (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | 게임 목록, Steam 가족, 찜 목록, 보관함, 장터 가격, 교환 봇 재고, 최신 모드 버전 |
| `ping_history` / `steam_cache.db` (2.3.3) | 핑 기록. 휴대폰과 PC가 서로 응답하는 데 걸린 시간입니다. 휴대폰 앱에 표시됩니다. 여기에만 있으므로 '새로 고침'은 아무것도 바꾸지 않으며 삭제하면 되돌릴 수 없습니다. |
| `net_history` / `steam_cache.db` (2.8.5) | 인터넷 끊김: 시작, 끝, 길이, Steam과 비교한 결과. 여기에만 있으므로 삭제하면 되돌릴 수 없습니다. |
| `store_pictures.db` (1.7.4) | Steam 상점 전체의 이미지, 켠 경우에만 |
| `family.json` (1.6.9) | Steam 가족: 구성원, 공유 게임, 마지막 플레이 |
| `changelog_cache` / `steam_cache.db` (2.1.3) | 변경 기록, GitHub에서 불러옴 |
| `steam_packages` / `steam_cache.db` (2.1.9) | 패키지 카탈로그: Steam의 모든 패키지: 이름, 가격, 내용, 상점 밖의 것도 포함. 새로 고침은 가격과 변경 사항만 물어보고 아무것도 삭제하지 않습니다. |
| `price_history` / `steam_cache.db` (2.3.8) | 가격 추이: 아이템의 예전 가격과 보관함의 가치. 새로 고침은 오래된 것으로 표시만 하고 다음에 볼 때 Steam에 다시 묻습니다. 사라지는 것은 없습니다. |
| `inventory_log` / `steam_cache.db` (2.4.0) | 보관함 기록: 각 아이템이 언제 몇 개 있었는지와 가격입니다. 여기에만 있으므로 “새로 고침”은 아무것도 바꾸지 않고, 삭제하면 되돌릴 수 없습니다. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Steam 장터: Steam 장터의 모든 아이템과 가격, 등록 수. 새로 고침은 장터를 다시 훑으며 아무것도 삭제하지 않습니다. |
| `market_history.db` (2.4.4) | 시장의 가격 기록: Steam 시장의 모든 아이템이 예전에 얼마였는지, 별도 파일(market_history.db)에 보관합니다. 새로 고치면 없는 것을 이어서 불러옵니다. |
| `card_swaps` / `steam_cache.db` (2.6.5) | 내 친구 목록과 비교한 사람들의 트레이딩 카드. |
| `friend_hours` / `steam_cache.db` (3.1.2) | 친구 목록과 친구들의 게임별 시간입니다. Steam이 모두에게 공개하는 내용만 담깁니다. 그러면 친구의 이름과 시간이 이 PC에서 휴대폰으로 항상 암호화된 회선을 통해 전송됩니다. 휴대폰에는 아무것도 저장되지 않습니다. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | 친구들이 게임에서 달성한 도전 과제 수이며, Steam이 모두에게 공개하는 내용입니다. 그러면 친구의 이름과 도전 과제가 이 PC에서 휴대폰으로 항상 암호화된 회선을 통해 전송됩니다. 둘 다 Steam이 어차피 모두에게 공개하는 내용이며, 휴대폰에는 아무것도 저장되지 않습니다. |
| `purchases.json` (3.3.0) | Steam 구매 내역: 날짜, 이름, 가격, 거래 번호, 그리고 이름에 대해 고른 게임입니다. 결제 정보는 없습니다. 이 PC에만 남습니다. |
| `card_watch.json` (3.3.1) | Steam 계정별: 마지막으로 확인한 시각, 카드가 남아 있던 게임, 직접 멈춘 게임입니다. 이 PC에만 남습니다. |
| `wish_prices.json` (3.3.3) | Steam 계정별: 희망 가격, 찜 목록 게임의 최저가, 이미 알린 할인입니다. 이 PC에만 남습니다. |
| `steam_level.json` (3.3.5) | Steam 계정마다 레벨, 날짜별 XP, 배지 개수. 이 PC에만 남습니다. |
| `steam_check.json` (3.3.7) | Steam에 한 질문마다 결과, 답이 걸린 시간, 마지막으로 정상이었던 때, 어느 Steam 계정의 것인지. 답의 내용은 절대 저장하지 않습니다. 이 PC에만 남습니다. |
| `shot_guard.json` (3.3.8) | 어떤 스크린샷을 어떤 이름으로 복사했는지와 각 게임의 폴더. 사진은 없습니다. 이 PC에만 남습니다. |
| `room_guard.json` (3.4.0) | 거의 찼다고 알린 드라이브와 그 시각. 이 PC에만 남습니다. |
| `play_diary.json` (3.4.1) | 직접 플레이한 게임과 그 시작 및 종료 시각. 이 PC에 남으며, 끄지 않는 한 페어링된 휴대폰에서 볼 수 있습니다. |
| `trophies.json` (3.4.3) | 달성한 도전 과제의 이름과 희귀도, Steam 계정마다 목록 하나. 이 PC에 남으며, 끄지 않는 한 연결된 휴대폰에서 볼 수 있습니다. |
| `shame_pile.json` (3.4.4) | 직접 정한 상태와 매일의 더미 높이를 Steam 계정별로 담습니다. 이 PC에만 남으며, 끄지 않는 한 연결된 휴대폰에서 더미를 볼 수 있습니다. |
| `gone_games.json` (3.4.7) | Steam 상점이 각 게임에 대해 마지막으로 한 말, 게임이 언제부터 없는지, 최근 변화를 Steam 계정별로 담습니다. 이 PC에 남으며, 끄지 않는 한 연결된 휴대폰에서 목록을 볼 수 있습니다. |
| `addons.json` (3.4.9) | 내 게임의 DLC, 마지막으로 확인한 가격, 가지고 있는 것과 새로 나온 것을 Steam 계정별로 기록합니다. 이 PC에만 남으며, 끄지 않는 한 연결된 휴대폰에서 목록을 볼 수 있습니다. |
| `launch_options.json` (3.5.0) | 프로그램이 마지막으로 읽은 Steam의 시작 옵션, 기록을 기다리는 것, 지난 1년의 변경을 Steam 계정별로 담습니다. 옆의 `launch_backups` 폴더에는 매번 쓰기 전 Steam 파일의 사본이 있습니다. 시작 옵션에 비밀번호를 적었다면 둘 다 그것을 담고 있을 수 있습니다. 이 PC에만 남습니다. |
| `players_now.json` (3.5.2) | 내 게임마다 몇 명이 하고 있었는지: 마지막 인원, 날마다 가장 많았던 인원, 지금까지 본 최고치와 그에 관한 알림. Steam에는 게임 번호만 묻고 내 계정은 절대 쓰지 않습니다. |
| `cloud_saves.json` (3.5.3) | 내 게임 중 어떤 게임이 Steam 클라우드에 파일을 가지고 있는지, 몇 개이고 얼마나 큰지, 어떤 것을 언제 복사했는지. 사본 자체는 내가 고른 폴더에 있습니다. 프로그램은 내 웹 로그인으로 Steam의 페이지에만 묻고, 다른 누구도 알 수 없습니다. |
| `jotter.json` (3.5.5) | 게임마다 쓴 내용, 평점, 고정 여부, 마지막으로 바꾼 시각. 지운 메모는 오래된 사본이 되살리지 않도록 시각만 남습니다. 그 무엇도 Steam이나 다른 곳으로 가지 않습니다. |
| `other_shops.json` (3.5.6) | 마지막으로 읽은 다른 상점의 게임: 이름, 상점, 설치 여부, 그곳에서의 플레이 시간, 이미 알린 일치 항목. 폴더나 로그인 정보는 없습니다. Steam, 상점, 그 밖의 어디로도 보내지 않습니다. |
| `companions.json` (3.5.8) | 추가한 프로그램의 이름, 파일, 시작 옵션, 폴더, 게임, 끝날 때의 동작과 시작·종료 기록. 이 PC에만 남으며 휴대폰에는 이름과 상태만 전달됩니다. |
| `mod_watch.json` (3.5.9) | 창작마당 모드의 번호, 이름, 게임, 크기, 마지막 변경, 사라진 시점, 복사본 여부. 이 PC에만 남으며 Steam에는 모드 번호만 보내 물어봅니다. 복사본은 직접 고른 폴더에 있습니다. |
| `languages/` (3.6.0) | 나중에 가져온 언어. 프로그램이 GitHub에서 불러옵니다. 직접 만든 언어 파일도 넣을 수 있으며 업데이트가 건드리지 않습니다(3.6.5). |
| `downloads.json` (3.4.6) | Steam이 다운로드한 게임과 크기, 걸린 시간, 속도. 따로 정하지 않으면 1년 동안 보관합니다. 이 PC에만 남으며, 끄지 않는 한 연결된 휴대폰에서 볼 수 있습니다. |
| `friend_status.json` (3.2.9) | Steam 계정별로 실행 전의 Steam 상태입니다. 충돌 후에도 되돌리기 위한 것이며 이 PC에만 남습니다. |
| `card_buy` / `steam_cache.db` (3.2.7) | 내 배지, 그 안의 카드, 부족한 카드의 장터 가격. |
| `game_news` / `steam_cache.db` (3.2.4) | 내 게임 최신 글의 제목과 첫 부분. 비워도 저절로 다시 채워지며, 읽음 표시와 별표는 남습니다. |
| `market_watch.json` (2.6.1) | 관심 목록 / 가격 알림 |
| `own_games.json` (1.7.2) | 최근 몇 분간의 내 게임(다음 프로그램이 다른 기기로 여기지 않도록) |
| `eta_stats.json` | 시간 예측이 학습한 내용 |
| `window_python.json` | 창이 지난번에 있던 곳(모니터, 위치, 크기, 최대화/전체 화면) |
| `first_seen.json` | 게임이 처음 나타난 시점(환불 보호) |
| `own_prices.json` | 직접 정한 가격(시간당 가격 목표) |
| `own_times.json` (1.6.4) | 직접 입력한 클리어 시간 |
| `rank_hunter.json` (1.9.5) | 측정한 총 플레이 시간과 Steam Ladder의 마지막 응답; 확인할 때마다의 순위 (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | 감시자와 할인 알림 기록 |
| `release_calendar.json` (2.8.1) | 출시 달력의 날짜, 이미 알린 내용, 알림을 끈 게임 |
| `news_marks.json` (3.2.4) | 내 게임 소식: 읽은 글, 별표한 게임, 숨긴 게임 |
| `perfect_games.json` (3.2.0) | 100 %인 게임과 도전 과제 수, 그중 100 %를 잃은 게임 |
| `free_live.json` (1.8.4) | 실시간으로 찾은 것과 아직 출시되지 않은 무료 패키지(Steam 변경 목록) |
| `phone_push.json` (1.8.8) | 대기 중인 푸시 메시지, 오늘 개수, 오프라인 알람 시각 |
| `morning_report.json` (1.9.6) | 아침 인사 보고서용 라이브러리 기록과 마지막 보고서 |
| `messenger.json`, `messenger_post.json` (2.5.8) | 메신저: 이 PC의 열쇠와 채팅(암호화됨), 아직 받는 사람을 기다리는 봉인된 편지 |
| `rgb_restore.json` (2.0.9) | 되돌리기 위한 이전 PC 조명. 프로그램이 조명을 제어하는 동안에만 있음 |
| `steam_login_profile/phone_login.json` (2.0.3) | 휴대폰으로 Steam 로그인: 이 로그인을 암호화해 저장하고 자동으로 갱신 |
| `keys_redeemed.json` | 등록한 키, **가려짐** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | 휴대폰 리모컨 인증서 |
| `steam_idle.log` (+ 조각) | 로그 파일 |
| `self_destruct_….log` (2.6.6) | 자폭 모드: 다운 로그, 실행마다 하나 |
| `self_destruct_backup/` (2.6.6) | 자폭 모드: 최근 세 번의 시작 전 설정, 목록, 데이터베이스 사본 |
| `accounts/` (1.5.9) | 사용 중이 아닌 계정의 목록과 설정, 계정마다 폴더 하나, 비밀 정보는 암호화됨. `steam_backup/`에는 Steam 설정 백업이 있습니다. 이전 패키지에는 사용 중인 계정의 로그인 데이터만 들어 있습니다 |
| `version_backups/`, `version_back_*.json` (2.2.0) | 이전 버전으로 되돌리기: 되돌리기 전에 설정과 목록 복사 |
| `screenshots/` (1.6.3) | 삭제한 스크린샷의 백업(`shots_backup_dir`로 폴더 변경). 창작마당 항목 이름은 내 계정 없이 Steam에 물어보고 캐시에 저장합니다 |
| `control_….json` (1.5.5) | 명령줄이 실행 중인 프로그램을 찾는 방법(포트와 일회용 키, 본인만 읽을 수 있으며 종료 시 삭제) |
| `savegames/`, `collections_backup/` | 백업, 자동 백업 포함 (3.3.4) |
| `location.json` (사용자별) | 어떤 데이터 폴더가 활성인지 |

## 읽기 쉽고 정렬된 파일 (1.1.7)

모든 JSON 파일은 한 줄에 한 항목씩 읽기 쉽게, A부터 Z, 0부터 무한대 순으로 정렬되어 저장됩니다(AppID는 숫자순: 9, 10, 100). 새 항목, 예를 들어 새로 확인한 게임은 끝이 아니라 제자리에 들어갑니다. 순서가 중요한 목록(컬렉션 규칙, 검색 결과, 시간 기록)은 순서를 유지합니다. 로그 파일은 바뀌지 않습니다.

## 안전한 저장과 복구 (1.0.2)

- 모든 파일은 먼저 고유한 이름의 임시 파일에 기록되고, 검사를 거친 뒤에야 교체됩니다. 프로그램이 멈추거나 정전, 디스크 공간 부족이 생겨도 이전 버전은 그대로 남습니다.
- 저장할 때마다 마지막 정상 버전이 `<파일>.bak`으로 보관됩니다(파일당 1개). 시작할 때 파일이 손상되어 있으면 프로그램이 `.bak`에서 자동으로 복구하고, 손상된 파일은 `<파일>.corrupt`로 남겨 두며 알려 드립니다.
- 저장에 실패하면(디스크 가득 참, 쓰기 권한 없음) 분명한 메시지가 표시되며, 저장된 것으로 표시되는 일은 없습니다.

## 무엇이 어디로 가나요

- 프로그램은 **오직** Steam(상점, 커뮤니티, Web API)과 – 사용하는 경우 – IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder, GitHub(업데이트 확인)와만 통신합니다.
- 업데이트에 푸시를 선택하면(1.8.5) ntfy.sh와도 통신합니다. IP 주소와 프로그램 버전을 볼 수 있으며, 그 밖에는 프로그램에서 아무것도 받지 않습니다.
- 텔레메트리 없음, 저희 쪽 계정 없음, 클라우드 없음.
- 휴대폰 리모컨: 휴대폰 ↔ PC 직접, 암호화.
- 밖에서 쓰는 휴대폰 리모컨(2.1.6, 설정한 경우에만): 봉인된 메시지가 자신의 Cloudflare 계정을 거칩니다. Cloudflare는 인터넷 주소, 시간, 크기를 보지만 내용은 볼 수 없습니다.
- 인터넷과 IP 주소 (2.8.5): 이 PC가 어떤 주소에서 오는지 Cloudflare에 묻습니다. PC나 휴대폰에서 개요를 볼 때만 묻고, 다른 것은 보내지 않습니다.
- 알림 – 휴대폰 앱에서 바로 (2.3.7): 알림은 선택 사항입니다. 앱이 직접 PC에 새 소식을 묻습니다. Apple 푸시 키를 본인의 Cloudflare 우편함에 넣은 경우에만 그 우편함이 이 iPhone의 푸시 주소를 저장하고, Apple이 게임 이름이 없는 짧은 일반 메시지를 전달합니다. 별도 앱 ntfy는 자체 규칙이 있는 다른 방법입니다.
- 메신저 (2.5.8): 모든 메시지는 보내는 기기에서 봉인되고 받는 기기에서만 열립니다(X25519와 AES-256을 쓰는 HPKE, Ed25519 서명). Cloudflare도, 두 휴대폰 사이의 PC도 읽을 수 없습니다. PC는 누가 누구에게 언제, 대략 얼마나 썼는지 봅니다. Cloudflare는 무언가 지나간다는 것만 봅니다.
- 프로그램 설정을 휴대폰에서 (2.9.8): **아직 PC에서만:** 표, 로그인, 버튼, 디자인, 그리고 스스로를 잠글 수 있는 몇 가지 항목입니다. 비밀번호와 키는 절대 전송되지 않으며, 휴대폰은 저장 여부만 봅니다. 나머지는 차례로 추가됩니다.
- 메신저 (2.9.5): 같은 설정을 쓰면 참여한 기기끼리 설정을 서로 알려 주며, 모든 메시지처럼 봉인됩니다. 그 기기에서 직접 동의하지 않으면 어떤 기기도 참여하지 않습니다. 다만 참여한 기기는 오래된 메시지를 언제 지울지처럼 다른 기기의 설정도 바꿀 수 있습니다.
- Discord, Telegram, Home Assistant 또는 내 주소로 보내는 알림(2.6.0, 직접 설정한 경우에만): 메시지는 PC에서 바로 전송됩니다. Discord와 Telegram은 내용을 읽을 수 있고 IP 주소를 봅니다. 게임 이름은 뺄 수 있습니다.
- Epic, GOG, Prime Gaming의 무료 게임(2.6.4, 끌 수 있음): 앱은 Epic, GOG, Amazon의 공개 페이지를 로그인과 쿠키 없이 읽습니다. 스토어는 IP 주소를 볼 수 있고, Epic과 GOG는 국가를 나타내는 두 글자도 받습니다.
- Steam Replay(2.6.8, 끌 수 있음): 연간 결산을 열면 앱이 Steam 로그인이나 Web API 키로 Steam에 Replay를 요청합니다. 요청은 Steam에만 전송되고 응답 내용은 저장하지 않습니다.
- 글꼴 불러오기 (3.6.1): “받기”를 누를 때만 프로그램이 Google(fonts.gstatic.com, 파일이 옮겨졌으면 fonts.google.com)에서 파일을 가져옵니다. 이때 Google은 IP 주소와 어떤 글꼴인지를 봅니다. 누르지 않으면 아무에게도 묻지 않습니다.

## 비밀 정보

- **Steam 비밀번호:** 전혀 필요 없고 저장되지도 않습니다.
- **그 밖의 모든 비밀 정보**(API 키, 휴대폰 페어링, AI 키, IsThereAnyDeal/SteamGridDB 키, 기억된 Steam 로그인): `config.json`에 AES-256-GCM으로 암호화(`sia1:…`). 마스터 키는 시스템 금고(Windows DPAPI, macOS 키체인, Linux Secret Service)에, 금고가 없으면 나만 읽을 수 있는 키 파일(`master_key.json`)에 있습니다. 로그는 키, 쿠키, 코드를 자동으로 숨깁니다.
- **새 PC 또는 계정(1.3.6):** *설정 → 암호화 및 이사 → 이사 패키지 만들기*에서 비밀번호를 고르고, 데이터 폴더와 패키지를 복사한 뒤 새 PC에서 *이사 패키지 가져오기*를 누르세요.
- `config.json`이나 설정 화면 스크린샷을 공유하지 마세요.

## 모두 삭제

프로그램을 제거한 뒤 `Documents/Steam Idle Automation`과 마스터 키 폴더를 삭제하세요: Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation`(및 키체인 항목 `SteamIdleAutomation`), Linux `~/.config/SteamIdleAutomation`.

## steam_cache.db 들여다보기 (1.3.1)

`steam_cache.db`는 평범한 SQLite 파일이라 어떤 SQLite 뷰어로도 열 수 있습니다. 무료 [DB Browser for SQLite](https://sqlitebrowser.org)가 잘 맞습니다:

1. DB Browser for SQLite를 설치하고 *파일 → 읽기 전용으로 데이터베이스 열기…*를 선택한 뒤 캐시 폴더의 `steam_cache.db`를 고릅니다(*설정 → 캐시 폴더 → 열기*). 읽기 전용은 앱이 실행 중이어도 안전합니다.
2. *데이터 보기* 탭의 `docs` 테이블: `doc`은 캐시(예: `steam_catalog`), `key`는 항목(대개 AppID), `value`는 JSON 형식의 항목입니다. 열 위의 필터 줄에 입력해 검색합니다. 예: `doc` 아래에 `steam_catalog`, `key` 아래에 `620`.
3. `doc_info` 테이블은 각 캐시가 마지막으로 바뀐 시각을, `meta` 테이블은 형식 버전과 각 캐시의 마지막 새로 고침 시각을 보여 줍니다.
4. *SQL 실행* 탭으로 질문할 수 있습니다. 예: `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`
5. 평범한 파일이 좋다면 *설정 → 캐시 관리 → JSON으로 내보내기*가 선택한 캐시를 `<캐시 폴더>\export\<캐시>.json`에 씁니다. 앱이 실행 중일 때는 데이터베이스를 편집하지 마세요.
