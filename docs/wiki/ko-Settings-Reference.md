# 설정 참조

모든 설정은 데이터 폴더의 `config.json`에 저장됩니다. `code`에 있는 이름이 파일의 키입니다.

넓은 화면에서는 설정 페이지가 그룹을 최대 3열로 보여 줍니다. Python는 창 너비 약 2100 px부터(1300 px부터 2열)입니다. 더 좁은 창은 1열을 유지합니다.

## 일반
| 키 | 기본값 | 의미 |
|---|---|---|
| `api_key` | 비어 있음 | Steam Web API 키(선택, 32자) |
| `steam_id` | 자동 | 17자리 SteamID64 |
| `language` | 자동 | 프로그램 언어: 비우면 = 시스템 언어(없으면 영어), 또는 `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga` 중 하나; 다시 시작한 후 적용 (1.4.0) |
| `language_autofetch` | 켜짐 | 없는 언어 자동으로 가져오기. 선택한 언어, 업데이트 후 오래된 언어, 휴대폰이 요청한 언어가 해당됩니다. 끄면 직접 시킬 때만 가져옵니다. (3.6.0) |
| `setup_show` | `first` | 설정 도우미 표시: `first` (처음 한 번만), `always` (시작할 때마다), `never` (표시 안 함). 가장 중요한 설정을 단계별로 안내합니다. 자동 시작이나 업데이트 후에는 스스로 열리지 않습니다. (2.9.1) |
| `steam_path` | 자동 | Steam 폴더 |
| `steam_library` | `steamclient` | `steamclient` = Steam 자체 `steamclient64.dll`(권장); `game` = 디버그: 어떤 게임의 `steam_api64.dll`, 없으면 Steam 자체 것. 이전 `auto`는 `steamclient`가 됩니다 |
| `check_updates` | 켜짐 | `update_mode` = `off`: 그래도 새 버전을 찾아보고 알림만 받기 |
| `update_mode` | `load` | 자동 업데이트: `off` = 끄기, `load` = 내려받기만 하고 준비되면 알림(권장), `auto` = 자동으로 설치하고 실행 중인 게임은 계속 유지 (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | 프로그램 시작 시 업데이트 확인 / 실행 중 업데이트 확인: `every` = 일정한 간격으로 반복(권장), `push` = 새 버전이 나오는 즉시(푸시) (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | 확인 간격 (1–999) / 단위: `minutes` = 분, `hours` = 시간, `days` = 일, `weeks` = 주, `months` = 개월(30일) (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | 푸시: 만일을 위해 그래도 확인하는 간격(시간) / 푸시: 메시지를 받은 뒤 무작위로 기다리는 최대 시간(초) (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | 적당한 때: `unused` = 이 프로그램을 한동안 쓰지 않을 때(권장), `away` = PC 앞에 아무도 없을 때(마우스·키보드 사용 없음), `no_games` = 여기서 실행 중인 게임이 없을 때, `start` = 프로그램을 시작한 직후에만, `now` = 내려받는 즉시 / 사용하지 않은 채 기다릴 시간(분) (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | 하루 중 정해진 시간에만 설치 / 시작(시, 0~23) / 끝(시, 0~23) (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | 미리 알리는 시간(초, 0 = 알리지 않음) / ‘나중에’를 누르면 다시 시도할 때까지(시간) / 설치 후 무엇이 설치되었는지 알림 (1.7.7) |
| `qt_update_note` | `system` | 업데이트 알림 표시 위치: `system` = Windows 알림, `window` = 프로그램 창 안, `both` = 둘 다. Windows가 알림을 표시하지 않으면(꺼짐, 집중 세션) 창에 표시됩니다. (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | 제목 표시줄의 업데이트 버튼 / 제목 표시줄의 변경 내역 버튼 (2.3.5) |
| `qt_title_click` | `now` | ‘v… 업데이트’를 클릭하면: `now` = 바로 업데이트, `window` = 먼저 새로운 점 표시 (2.3.5) |
| `qt_update_card` | true | 업데이트로 창이 사라진 동안 작은 카드 표시. 업데이트 중임을 알려 줍니다. 창이 숨겨졌거나 최소화된 경우에는 표시되지 않습니다. (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | 나온 지 이만큼 지난 버전만 설치(시간) / 두 자동 업데이트 사이의 최소 간격(시간) (1.7.7) |
| `update_unfinished` | `previous` | 최신 버전을 아직 만드는 중일 때: `previous` = 완성된 최신 버전 사용(권장), `wait` = 최신 버전 기다리기, `early` = 이 PC용 파일이 준비되는 즉시 사용 (1.7.1) |
| `update_pending_minutes` | 15 | 버전을 만드는 동안 다시 확인하는 간격(분) (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | 변경 기록 언어 ("" = 프로그램과 동일) / 변경 기록: 휴대폰 앱도 표시 / 변경 기록: 새 테스트에 관한 줄도 표시 (1.7.1) |
| `update_back_updates` | "stay" | 되돌린 뒤의 자동 업데이트: `stay` = 끄기, 새 버전은 계속 알림 / `quiet` = 끄기, 새 버전도 찾지 않음 / `keep` = 그대로 두기(바로 다시 최신 버전이 될 수 있음) (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | 되돌리기 전에 설정과 목록 복사 / 보관할 사본 수, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | 직접 실행한 설치 프로그램이 실행 중인 프로그램을 업데이트하도록 허용: 게임은 계속 실행되고 프로그램은 스스로 다시 시작됩니다. 끔: 설치 프로그램이 이전처럼 먼저 묻고 프로그램을 닫습니다. 이때 게임도 멈춥니다. / 설치 프로그램을 기다리는 최대 시간(분), 1–60 (1.7.3) |
| `autostart` | 꺼짐 | PC와 함께 시작 (에디션마다 로그인 항목 1개) |
| `autostart_resume` | 켜짐 | 재시작 후 실행 중이던 모드를 이어서 진행 |
| `autostart_minimized` | 켜짐 | PC와 함께 시작할 때 최소화로 시작 |
| `autostart_delay` | 60 | 로그인 후 이어서 진행하기 전 대기 시간(초, 0–900); Steam도 기다림 |
| `start_order` | `staged` | `staged` = 창과 개요 먼저, 나머지는 하나씩, `together` = 모두 한꺼번에 (2.0.4) |
| `start_wait_seconds` | `3` | `staged`: 개요가 표시된 뒤 기다릴 초 (0–120) |
| `start_pause_seconds` | `2` | `staged`: 두 단계 사이의 초 (0–60) |
| `start_limit_seconds` | `90` | `staged`: 이 시간(초)이 지나면 개요 없이 계속 (10–600) |
| `start_pages` | `quiet` | 개요 뒤의 페이지: `quiet` = 시작 후 한가할 때 준비(권장) · `needed` = 열 때만(메모리 절약) · `together` = 창이 나타나기 전에 모두 (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: 다음 페이지 전 마우스 정지 시간(초) (0–30) (2.5.6) |
| `close_action` | 묻기 | 창의 X 동작: `ask`(묻기), `tray`(시계 옆에서 계속 실행) 또는 `quit`(종료) |
| `minimize_to_tray` | 끔 | 최소화 버튼도 창을 시계 옆으로 숨김 |
| `tray_always` | 켜짐 | 프로그램이 실행 중이면 시계 옆에 아이콘을 항상 표시 (1.8.7) |
| `tray_keep_shown` | 켜짐 | 작업 표시줄 설정에서 아이콘을 켜 둔 상태로 유지 (2.7.0) |
| `remember_window` | 켬 | 지난번처럼 같은 모니터, 같은 위치와 크기, 최대화/전체 화면으로 열기 |
| `stop_all_buttons` | `both` | 창의 버튼 (1.9.7): `both` = 둘 다(권장) / `stop` = "모두 중지"만 / `quit` = "모두 중지하고 종료"만 / `none` = 없음(시계 옆 메뉴에는 남음) |
| `stop_all_hold` | `manual` | 이후 자동 시작: `manual` = 내가 시작할 때까지 쉬기(권장) / `minutes` = 정해진 시간 동안 쉬기 / `none` = 바로 허용(일정이 다시 시작할 수 있음) |
| `stop_all_hold_minutes` | 60 | 쉬는 시간(분) |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | "모두 중지"가 멈추는 것: `playtime` = 플레이 시간 / `achievements` = 도전 과제 / `free` = Free Packages / `cards` = 트레이딩 카드 / `tools` = 장터, 키, 라이선스 정리 / `events` = 이벤트 도우미 / `pictures` = 상점 이미지 불러오기 / `scans` = 검색(카탈로그, 무료 목록, 가격, 찜 목록) |
| `stop_all_ask` | `never` | 중지 전에 묻기: `never` = 묻지 않음, 한 번 클릭으로 충분(권장) / `running` = 무언가 실행 중일 때만 / `always` = 항상 |
| `stop_quit_ask` | `never` | 중지하고 종료하기 전에 묻기: `never` = 묻지 않음, 한 번 클릭으로 충분(권장) / `running` = 무언가 실행 중일 때만 / `always` = 항상 |
| `stop_quit_wait_seconds` | 15 | 게임이 정상 종료될 때까지 기다리는 초 |
| `stop_quit_resume` | 켬 | 다음 자동 시작 때 실행 중이던 것을 이어서 하기 |
| `stop_quit_server` | 켬 | 백그라운드 서버 모드도 종료 |
| `ui_window` | `qt` | Python (1.5.8~2.2.7): 열리던 창. 2.2.8부터 효과 없음, Qt 창만 있음 |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8): 디자인, 나만의 색상, 회전하는 빛(위치, 종류, 색상, 속도, 너비 등) |
| `rgb_sync` (2.0.9) | 꺼짐 | Python: PC 조명을 앱과 동기화. 실험 기능: 아직 실제 RGB 기기로 테스트하지 않았습니다. 작동하든 안 하든 GitHub 이슈로 알려 주세요. |
| `rgb_source` | `auto` | 연결: `auto` = 자동: OpenRGB, 없으면 Windows, `openrgb` = OpenRGB만, `windows` = Windows 동적 조명만 |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | OpenRGB 서버 주소 / OpenRGB 서버 포트 |
| `rgb_effect` | `app` | 효과: `app` = 창과 같게, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | 색상: `app` = 창과 같게, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | 빛이 퍼지는 방식: `device` = 기기마다 한 바퀴 전체 표시, `chain` = 빛 하나가 모든 기기를 지나감, `same` = 모든 램프를 같은 색으로 |
| `rgb_when` | `always` | PC가 빛나는 때: `always` = 항상, `window` = 이 창이 맨 앞에 있을 때만, `games` = 게임이 실행 중일 때만 |
| `rgb_brightness` | 100 | 밝기(퍼센트), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | 한 바퀴 시간(초, 0 = 창과 같게) / 초당 화면 수(30 권장) |
| `rgb_reverse` / `rgb_restore` | 꺼짐 / 켜짐 | 반대 방향으로 돌기 / 끝나면 이전 조명으로 되돌리기 |
| `rgb_skip` | [] | 참여하는 기기: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8): 부드러운 스크롤, 줄 단위 정지, 휠 한 칸당 줄 수, 줄 높이, 글자 크기 |
| `qt_font` | `""` | 글꼴 – 본문 글꼴 (3.6.1) |
| `qt_font_title` | `""` | 글꼴 – 제목 글꼴 (3.6.1) |
| `qt_font_list` | `""` | 글꼴 – 목록 글꼴 (3.6.1) |
| `qt_font_mono` | `""` | 글꼴 – 코드와 숫자 글꼴 (3.6.1) |
| `font_folders` | `[]` | 글꼴 – 내 폴더 (3.6.1) |
| `font_web` | 켜짐 | 글꼴 – 받을 수 있는 자유 글꼴 표시 (3.6.1) |
| `font_shuffle` | `false` | 글꼴 – 글꼴을 무작위로 바꾸기 (3.6.6) |
| `font_shuffle_every` | `1` | 글꼴 – 변경 간격 (3.6.6) |
| `font_shuffle_unit` | `"days"` | 글꼴 – 단위 (3.6.6) |
| `font_shuffle_from` | `"program"` | 글꼴 – 어떤 글꼴에서 (3.6.6) |
| `font_shuffle_parts` | `"one"` | 글꼴 – 바뀌는 부분 (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | 글꼴 – 어떤 종류 (3.6.6) |
| `font_shuffle_start` | `false` | 글꼴 – 프로그램을 시작할 때마다 (3.6.6) |
| `font_shuffle_fair` | `true` | 글꼴 – 모두 한 번씩 나오기 전에는 반복 없음 (3.6.6) |
| `font_shuffle_tell` | `true` | 글꼴 – 지금 어떤 글꼴인지 짧게 알리기 (3.6.6) |
| `font_favourites` | `[]` | 글꼴 – 즐겨찾기 (3.6.6) |
| `font_sample` | `""` | 글꼴 – 나의 시험 문장 (3.6.6) |
| `font_sample_size` | `22` | 글꼴 – 나의 시험 문장 (px) (3.6.6) |
| `font_sample_list` | `false` | 글꼴 – 목록에도 표시 (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9): 목록과 창 전체의 확대/축소(%), 이름이 있는 메뉴 |
| `qt_zoom_snap` | `true` | 확대/축소 단계를 온전한 행에 맞춤(권장) (3.0.5) |
| `qt_zoom_rows` | `1` | 확대/축소 단계당 증감 행 수(1 권장), 1–5 (3.0.5) |
| `review_top` | 8 | 연간 결산: 업무 목록의 게임 수 (3–12) (Python, 1.9.8) |
| `review_ach_runs` | 켜짐 | 연간 결산: 도전 과제만 달성하는 실행도 포함 (Python, 1.9.8) |
| `review_names` | 켜짐 | 연간 결산: 게임 이름 표시 (저장한 그림에도) (Python, 1.9.8) |
| `review_humor` | 켜짐 | 연간 결산: 유머가 담긴 추천서 (Python, 1.9.8) |
| `review_animate` | 켜짐 | 연간 결산: 페이지와 도장 움직임 (Python, 1.9.8) |
| `review_remind` | 켜짐 | 연간 결산: 새해 무렵에 알림 (Python, 1.9.8) |
| `review_steam` | 켜짐 | 연간 결산: Steam Replay 숫자가 있는 페이지. 연간 결산을 열 때 Steam에 Replay를 요청합니다. 아무것도 저장하지 않습니다. (2.6.8) |
| `review_steam_compare` | 켜짐 | 연간 결산: 앱의 숫자를 나란히 표시 (2.6.8) |
| `review_steam_months` | 켜짐 | 연간 결산: 월별 시간 (Steam 집계) (2.6.8) |
| `review_steam_top` | 5 | 연간 결산: 가장 많이 한 게임 (Steam 집계) (0–10) (2.6.8) |
| `review_steam_open` | `browser` | 연간 결산: Steam 페이지 여는 곳: `browser` = 브라우저에서, `steam` = Steam에서 (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / 켜짐 | Python: 스크롤 느낌: `direct` = 바로 시작하고 부드럽게 멈춤(권장), `soft` = 부드럽게 시작하고 멈춤 / 그린 행을 준비해 두기(더 부드러운 스크롤, 권장) (1.7.2) |
| `row_numbers` | 켜짐 | Python: 게임 목록의 행에 번호 매기기(스크롤할 때 위치 확인용, 정렬하지 않음) (1.7.6) |
| `test_appid` | 480 | 테스트 버튼용 게임 |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | 켜짐 / 꺼짐 / 꺼짐 | 전환하기 전에 묻기 / 로그인 이름 표시 / 로그인이 기억되지 않은 계정도 허용(Steam이 비밀번호를 묻습니다) |
| `account_after` | `none` (`same`, `last`) | Steam 계정 – 전환한 뒤: `none` = 아무것도 시작하지 않기, `same` = 실행하던 기능 계속하기, `last` = 그 계정에서 마지막으로 실행한 기능 시작 |
| `account_parts` | `lists, free, targets, library` | 계정마다 따로 보관: `lists` = 완료한 게임, `free` = Free Packages 기록, `targets` = 플레이 시간 및 도전 과제 설정, `library` = 제외 목록과 라이브러리 필터 |
| `account_start_steam` / `account_silent` / `account_go_online` | 켜짐 / 켜짐 / 켜짐 | 이후 Steam 다시 시작 / Steam을 최소화하여 시작 / 계정의 Steam 오프라인 모드 끄기 |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | 꺼짐 / 60 / 120 / 10 | Steam이 닫히지 않으면 강제 종료(클라우드 저장이 불완전할 수 있음) / Steam이 닫힐 때까지 기다리는 시간(초) / 로그인을 기다리는 시간(초) / 보관할 백업 수(0 = 모두) |
| `shots_show` | `all` | 스크린샷: `all` = 모든 이미지, `local` = 업로드하지 않은 것만, `uploaded` = 업로드한 것만, `unlisted` = Steam 목록에 없는 것만 |
| `shots_sort` | `newest` | 스크린샷 – 정렬: `newest` = 최신순, `oldest` = 오래된순, `largest` = 큰 순, `smallest` = 작은 순 |
| `shots_double` / `workshop_double` | `open` / `web` | 두 번 클릭: `open` = 열기, `folder` = 폴더 열기, `steam` = Steam 스크린샷 관리자 / `web` = 창작마당 페이지, `steam` = Steam에서 열기, `folder` = 폴더 열기 |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / 켜짐 / 꺼짐 | 미리보기 너비(픽셀) / 페이지를 열 때 읽기 / 이 PC의 모든 Steam 계정 표시 |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / 켜짐 / 켜짐 | 내보내기: `zip` = ZIP 파일 하나, `folder` = 폴더 / 게임과 날짜로 파일 이름 지정 / 게임마다 폴더 하나 |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | 이미지 추가: `file` = 파일 날짜 사용, `now` = 오늘 날짜 사용 / JPG 품질(퍼센트) / 가장 긴 변(픽셀, 0 = Steam이 허용하는 최대) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | 백업 폴더 / 보관할 백업 수(0 = 모두) |
| `workshop_show` / `workshop_titles` | `all` / 켜짐 | 창작마당: `all` = 모든 항목, `outdated` = 업데이트 대기 중인 것만, `problems` = 문제가 있는 것만, `orphan` = 설치되지 않은 게임만 / 이름과 최신 버전을 Steam에 문의 |
| `event_mode` | `remind` (`off`, `auto`) | Steam 이벤트 – 앱이 할 수 있는 일: `off` = 아무것도 안 함, `remind` = 알림만 (Steam에서 아무것도 바꾸지 않음), `auto` = 스스로 대기열을 둘러보고 무료 아이템 받기 |
| `event_queue_type` | `new` (`soon`, `releases`) | Steam 이벤트 – 어떤 대기열: `new` = 나를 위한 신제품, `soon` = 출시 예정, `releases` = 모든 신제품 |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | 켜짐 / 꺼짐 / 켜짐 / 켜짐 / 켜짐 | Steam 이벤트 – 할인에 보상이 있을 때 맞춤 대기열 둘러보기 / 할인이 없어도 둘러보기(보상 없음) / 할인에 있으면 오늘의 무료 스티커 받기 / 이 PC에 메시지 표시 / 휴대폰에 메시지 표시 |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Steam 이벤트 – 확인 간격(시간) [1–48] / 이 시각 이전에는 하지 않음(0–23시) [0–23] / 하루 최대 대기열 수 [1–10] / 게임당 멈춤 시간(초) [1–60] / 며칠 전에 미리 알릴지(0 = 시작할 때만) [0–14] / 종료 며칠 전에 경고할지(0 = 안 함) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Steam 이벤트 – 알림 받을 내용: `sale` = 대규모 할인 시작, `open` = 오늘 아직 받지 않은 아이템, `ending` = 받지 않은 아이템이 있는 할인의 종료, `awards` = Steam 어워드, `nextfest` = 무료 데모가 있는 Next Fest, `fest` = 테마 축제 |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | 켜짐 / 켜짐 / 켜짐 / 켜짐 / 켜짐 | 다른 스토어의 무료 게임 – 다른 스토어의 무료 게임 확인 / 예고된 게임이 시작된 직후 다시 확인 / 예고된 게임도 표시 / 이 PC에 메시지 표시 / 휴대폰에 메시지 표시 |
| `gw_stores` | `epic, gog, prime` | 다른 스토어의 무료 게임 – 스토어: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | 다른 스토어의 무료 게임 – 알릴 내용: `new` = 새 무료 게임, `ending` = 곧 끝나는 배포, `next` = 예고된 게임 |
| `gw_hours` / `gw_end_hours` | 6 / 6 | 다른 스토어의 무료 게임 – 확인 간격(시간) [1–168] / "곧 끝남" 기준(종료 전 시간) [1–72] |
| `gw_prime_days` | 34 | 다른 스토어의 무료 게임 – Prime 게임을 목록에 유지(일) [7–120]. Amazon은 게임이 시작되는 날만 알리고 종료일은 알리지 않습니다. 이 기간이 지나면 목록에서 사라지지만 아직 받을 수 있을지도 모릅니다. |
| `gw_extras` / `gw_hide_done` | 꺼짐 / 꺼짐 | 다른 스토어의 무료 게임 – 무료 추가 콘텐츠(DLC)도 표시 / 이미 받은 게임 숨기기 |
| `gw_country` | – | 다른 스토어의 무료 게임 – 상점 국가. 두 글자, 통화를 결정합니다 (DE = 유로). |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | 켜짐 / 켜짐 / 켜짐 / 켜짐 | 출시 달력 – 찜 목록의 출시일 지켜보기 / 예정 시각 직후 다시 확인 / 이 PC에 메시지 표시 / 휴대폰에 메시지 표시 |
| `cal_tell` | `soon, out, moved, dated` | 출시 달력 – 알릴 내용: `soon` = 곧 출시, `out` = 출시됨, `moved` = 날짜가 바뀜, `dated` = 날짜가 발표됨 |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | 출시 달력 – 며칠 전에 알림 [1–60] / 추가 알림, 며칠 전 (0 = 없음) [0–180] / 알림은 이 시각 이후 (시) [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | 켜짐 / 켜짐 / 켜짐 / 켜짐 | 출시 달력 – DLC, 사운드트랙, 소프트웨어도 포함 / 앞서 해보기 출시도 포함 / 월, 분기, 연도만 정해진 게임도 포함 / 날짜가 전혀 없는 게임도 포함 |
| `cal_hours` / `cal_past_days` | 12 / 30 | 출시 달력 – 확인 간격(시간) [1–168] / 출시된 게임을 계속 표시할 기간 (일) [0–365] |
| `cal_view` | `month` | 출시 달력 – 달력을 열 때 보기: `month` = 월, `list` = 목록 |
| `cal_week` | `auto` | 출시 달력 – 한 주의 시작: `auto` = 시스템과 같게, `monday` = 월요일, `sunday` = 일요일 |
| `gn_on` | 켜짐 | 내 게임 소식 – 내 게임의 소식 모으기 (3.2.4) |
| `gn_games` | `all` | 내 게임 소식 – 확인할 게임: `all` = 라이브러리의 모든 게임 / `played` = 플레이한 게임 / `recent` = 최근 2주간의 게임 (3.2.4) |
| `gn_notify` | `star` | 내 게임 소식 – 소식을 알릴 게임: `off` = 없음 / `star` = 별표한 게임 / `recent` = 최근 2주간의 게임과 별표한 게임 / `played` = 플레이한 모든 게임 / `all` = 모든 게임 (3.2.4) |
| `gn_tell` | `patch, news` | 내 게임 소식 – 알릴 내용: `patch` = 패치 노트 / `news` = 소식 / `press` = 언론 (3.2.4) |
| `gn_hours_recent` | 6 | 내 게임 소식 – 별표한 게임과 최근 2주간의 게임: 확인 간격(시간) [1–168] (3.2.4) |
| `gn_hours_played` | 24 | 내 게임 소식 – 그 밖에 플레이한 게임: 확인 간격(시간) [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | 내 게임 소식 – 나머지 전부: 확인 간격(시간) [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | 내 게임 소식 – 시간당 Steam에 묻는 최대 횟수 [10–1200] (3.2.4) |
| `gn_pause` | 2 | 내 게임 소식 – 질문 사이 간격(초) [1–60] (3.2.4) |
| `gn_each` | 5 | 내 게임 소식 – 게임당 최신 글 수 [1–20] (3.2.4) |
| `gn_keep_days` | 90 | 내 게임 소식 – 글을 목록에 두는 기간(일) [7–730] (3.2.4) |
| `gn_bundle` | 60 | 내 게임 소식 – 소식을 알림 하나로 모으기(분, 0 = 바로) [0–1440] (3.2.4) |
| `gn_press` | 꺼짐 | 내 게임 소식 – 언론 기사도 포함 (3.2.4) |
| `gn_guess` | 켜짐 | 내 게임 소식 – "Update 1.2" 같은 제목은 Steam 표시가 없어도 패치 노트로 보기 (3.2.4) |
| `gn_translate` | 켜짐 | 내 게임 소식 – 번역된 본문이 있으면 보여 주기 (3.2.4) |
| `gn_open_reads` | 켜짐 | 내 게임 소식 – 글을 열면 읽음으로 표시 (3.2.4) |
| `gn_unread` | 꺼짐 | 내 게임 소식 – 읽지 않은 글만으로 시작 (3.2.4) |
| `gn_view` | `all` | 내 게임 소식 – 먼저 보여 줄 보기: `all` = 전체 / `patch` = 패치 노트 / `news` = 소식 / `press` = 언론 (3.2.4) |
| `gn_desktop` | 켜짐 | 내 게임 소식 – 이 PC에 메시지 표시 (3.2.4) |
| `gn_phone` | 켜짐 | 내 게임 소식 – 휴대폰에 메시지 표시 (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | 켜짐 / 켜짐 / 켜짐 | 감시선 – 플레이 시간 감시 (권장) / Steam이 플레이 시간을 더하지 않으면 알림 / 앱과 Steam의 시간이 다르면 알림 |
| `tripwire_minutes` | 120 | 감시선 – 알리기 전까지 시간이 늘지 않은 분 (30–1440, 권장 120) |
| `tripwire_diff_hours` | 3 | 감시선 – 허용되는 시간 차이 (0.5–100, 권장 3) |
| `tripwire_check_minutes` | 10 | 감시선 – Steam 확인 간격(분) (5–120, 권장 10) |
| `tripwire_confirm` | 3 | 감시선 – 알리기 전 연속 확인 횟수 (1–20, 권장 3) |
| `tripwire_repeat_hours` | 24 | 감시선 – 같은 문제를 …시간 뒤 다시 알림 (0 = 안 함, 권장 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | 켜짐 / 켜짐 / 켜짐 / 켜짐 | 감시선 – Steam의 평소 지연을 학습해 필요하면 더 기다림 (권장) / 다시 정상이 되면 그것도 알림 / 이 PC에 메시지 표시 / 휴대폰에 메시지 표시 |
| `tripwire_restart` | 켜짐 | 감시선 – Steam이 더 이상 집계하지 않는 게임을 종료하고 다시 시작 (2.8.6) |
| `tripwire_catch_up` | 켜짐 | 감시선 – Steam에 부족한 시간 채우기 (2.8.6) |
| `tripwire_tries` | 2 | 감시선 – 포기하기 전 게임당 시도 횟수 (2.8.6) |
| `tripwire_done_minutes` | 30 | 감시선 – 끝난 게임: 허용 차이(분) (2.8.6) |
| `tripwire_ignore` | 비어 있음 | 감시선 – 확인하지 않을 게임 (쉼표로 구분한 AppID) |
| `dice_state` | `any` | 오늘 뭐 하지? – 어떤 게임 (2.8.0): `any` = 모두, `new` = 제대로 안 해 본 게임, `started` = 시작한 게임, `forgotten` = 잊힌 게임 |
| `dice_players` | `any` | 오늘 뭐 하지? – 누가 플레이하나: `any` = 상관없음, `solo` = 혼자, `coop` = 함께 (협동), `couch` = 한 화면에서, `multi` = 멀티플레이 |
| `dice_installed` / `dice_genres` | `any` / `[]` | 오늘 뭐 하지? – 설치됨: `any`, `yes`, `no` / 장르 |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | 오늘 뭐 하지? – 최대 … 시간 안에 완료 [0–500] / 완료까지 최소 … 시간 [0–500] / 긍정적 평가 최소 … % [0–100]; 0 = 상관없음 |
| `dice_count` | 1 | 오늘 뭐 하지? – 한 번에 나오는 게임 수 [1–6] |
| `dice_weight` | `equal` | 오늘 뭐 하지? – 더 자주 나오는 게임: `equal` = 모두 똑같이, `new` = 적게 플레이한 게임, `reviews` = 평가가 좋은 게임, `short` = 금방 끝나는 게임, `forgotten` = 오래 안 한 게임 |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | 오늘 뭐 하지? – ‘제대로 안 해 본 게임’ 기준: … 시간까지 [0–100] / ‘잊힌 게임’ 기준: … 일 동안 안 함 [1–3650] / 최근 제안 … 개는 반복하지 않기 [0–500] |
| `dice_real` / `dice_free` / `dice_family` | 켜짐 / 켜짐 / 켜짐 | 오늘 뭐 하지? – 실제 플레이만 계산: 이 앱이 쌓은 시간 빼기 / 무료 게임도 포함 / Steam 가족의 게임도 포함 |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | 꺼짐 / 꺼짐 / 꺼짐 / 꺼짐 / 꺼짐 / 켜짐 | 오늘 뭐 하지? – 프로그램도 포함 / 도구도 포함 / 데모도 포함 / 사운드트랙과 기타 부가 항목도 포함 / 정보가 없는 게임도 포함 / 주사위 굴러가는 효과 |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | 따라잡기 계산기 – 나의 하루 시간 (3.0.8): `nonstop` = 24시간 내내, `weeks` = 최근 2주와 같이, `own` = 직접 입력 [1–24] |
| `chase_lead` | 1 | 따라잡기 계산기 – 몇 시간 앞서야 앞지른 것으로 볼지 |
| `chase_still` / `chase_same` / `chase_nonstop` | 켜짐 / 켜짐 / 켜짐 | 따라잡기 계산기 – 표시할 경우: 상대가 멈추면 / 상대가 지금처럼 하면 / 상대가 24시간 내내 하면 |
| `chase_sort` | `hours` | 따라잡기 계산기 – 정렬: `hours` = 시간이 많은 순, `soon` = 빨리 앞지르는 순 |
| `chase_refresh_hours` | 12 | 따라잡기 계산기 – 공개 프로필을 … 시간 뒤 다시 읽기 (0 = 버튼으로만) |
| `chase_game` / `chase_rivals` | 0 / `{}` | 따라잡기 계산기 – 게임 찾기 (AppID) / 플레이어 |
| `dice_conds` / `dice_match` | `[]` / `all` | 오늘 뭐 하지? – 직접 정한 조건 / 게임이 맞는 기준:: `all` = 모든 조건 충족, `any` = 조건 하나 이상 충족 |
| `dice_never` / `dice_last` | `[]` / `[]` | 오늘 뭐 하지? – 제안하지 않을 게임 (AppIDs) / 최근 제안 … 개는 반복하지 않기 (AppIDs) |
| `awake_on` | 켜짐 | PC 절전 – 실행 중에는 PC를 깨어 있게 하기 (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | PC 절전 – 깨어 있게 할 기능: `playtime` = 플레이 시간, `achievements` = 도전 과제, `free` = 무료 패키지, `cards` = 카드 파밍 |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | 꺼짐 / 켜짐 / 꺼짐 / 꺼짐 | PC 절전 – 화면도 켜 두기 / 대기 중일 때도 (직접 하는 게임, 일정, 인터넷, Steam) / 새 게임만 기다릴 때도 / 배터리 사용 중에도 |
| `awake_battery_min` | 30 | PC 절전 – 배터리 하한(%) [5–100] |
| `inv_on` | 꺼짐 | 친구에게 숨기기 – 방치 중에는 친구에게 숨기기 (3.2.9) |
| `inv_status` | `invisible` | 친구에게 숨기기 – 방치 중 상태: `invisible` = 숨김, 채팅은 계속 가능 (권장) / `offline` = 오프라인, 채팅 없음 (3.2.9) |
| `inv_after` | `before` | 친구에게 숨기기 – 이후 상태: `before` = 이전과 같게 (권장) / `online` = 온라인 / `away` = 자리 비움 / `busy` = 다른 용무 중 / `nothing` = 계속 숨김 (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | 친구에게 숨기기 – 숨길 기능: `playtime` = 플레이 시간 / `achievements` = 도전 과제 / `cards` = 카드 파밍 (3.2.9) |
| `inv_paused` | 켜짐 | 친구에게 숨기기 – 일시 정지 중에도 숨김 유지 (3.2.9) |
| `inv_own` | 꺼짐 | 친구에게 숨기기 – 직접 게임할 때는 보이기 (3.2.9) |
| `inv_delay` | 60 | 친구에게 숨기기 – 마지막 게임 후 복귀 (초) [0–3600] (3.2.9) |
| `inv_respect` | 켜짐 | 친구에게 숨기기 – 그사이 내가 바꾼 상태는 그대로 두기 (3.2.9) |
| `inv_strict` | 꺼짐 | 친구에게 숨기기 – 숨겨진 뒤에만 게임 시작 (3.2.9) |
| `inv_window` | 꺼짐 | 친구에게 숨기기 – 특정 시간대에만 (3.2.9) |
| `inv_from` | 8 | 친구에게 숨기기 – 시작(시) [0–23] (3.2.9) |
| `inv_to` | 18 | 친구에게 숨기기 – 끝(시) [0–23] (3.2.9) |
| `inv_tell` | `trouble` | 친구에게 숨기기 – PC와 휴대폰 알림: `trouble` = 문제가 있을 때만 / `all` = 매번 / `none` = 안 함 (3.2.9) |
| `after_action` | `none` | PC 절전 – 모두 끝나면: `none` = 켜 두기, `sleep` = 절전, `hibernate` = 최대 절전 모드, `shutdown` = 종료 |
| `after_parts` | `playtime, achievements, free, cards` | PC 절전 – 끝나야 하는 기능 |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | PC 절전 – 마우스·키보드 미사용 시간(분, 0 = 확인 안 함) [0–240] / 취소용 카운트다운(초) [30–3600] / "나중에" 대기 시간(분) [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | 꺼짐 / 켜짐 / 꺼짐 | PC 절전 – 일정 시간이 끝나면 완료로 간주 / 다른 프로그램이 PC를 깨워 두면 기다리기(영화, 다운로드) / 매번(아니면 한 번만, 이후 다시 켜 둠) |
| `after_window` / `after_from` / `after_to` | 꺼짐 / 22 / 7 | PC 절전 – 특정 시간대에만 / 시작(시) / 끝(시) |
| `after_desktop` / `after_phone` | 켜짐 / 켜짐 | PC 절전 – 이 PC에 메시지 표시 / 휴대폰에 메시지 표시 |
| `cost_on` | 켜짐 | 전기 요금 – 전기 요금 표시 (3.0.9) |
| `cost_watts` | 60 | 전기 요금 – 방치 중 PC 소비 전력(와트) [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | 전기 요금 – kWh당 요금 [0–10000] / 통화 (3.0.9) |
| `cost_anyway` | `never` | 전기 요금 – PC가 어차피 켜져 있나요?: `never` = 아니요, 방치 때문에만 켭니다, `hours` = 예, 특정 시간대에, `always` = 예, 항상 (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | 전기 요금 – 어차피 켜진 시간 시작(시) / 어차피 켜진 시간 끝(시) (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | 전기 요금 – 해당 요일: `0` = 월, `1` = 화, `2` = 수, `3` = 목, `4` = 금, `5` = 토, `6` = 일 (3.0.9) |
| `cost_extra_watts` | 5 | 전기 요금 – PC가 어차피 켜져 있을 때 방치의 추가 소비(와트) [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | 전기 요금 – 포함할 항목: `playtime` = 플레이 시간, `achievements` = 도전 과제 (3.0.9) |
| `cost_main` | `month` | 전기 요금 – 크게 표시할 숫자: `today` = 오늘, `week` = 최근 7일, `month` = 이번 달, `year` = 올해, `all` = 기록 전체 (3.0.9) |
| `cost_night` | 꺼짐 | 전기 요금 – 특정 시간대의 두 번째 요금(심야 요금) (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | 전기 요금 – kWh당 두 번째 요금 [0–10000] / 두 번째 요금 시작(시) / 두 번째 요금 끝(시) (3.0.9) |
| `net_watch` | 켜짐 | 인터넷 끊김 – 인터넷 끊김 감지 (권장) (2.5.1) |
| `net_check_minutes` | 1 | 인터넷 끊김 – 인터넷 확인 간격(분, 1–60, 권장 1) (2.5.1) |
| `net_compare` | 켜짐 | 인터넷 끊김 – 이후 Steam과 비교 (권장) (2.5.1) |
| `net_compare_minutes` | 120 | 인터넷 끊김 – Steam 반영을 기다리는 시간(분, 30–720, 권장 120) (2.5.1) |
| `net_catch_up` | 켜짐 | 인터넷 끊김 – 빠진 플레이 시간과 도전 과제 채우기 (권장) (2.5.1) |
| `net_min_minutes` | 2 | 인터넷 끊김 – 이 시간(분) 이상 끊겼을 때만 알림 (0–120, 권장 2) (2.5.1) |
| `net_note_back` | 켜짐 | 인터넷 끊김 – 인터넷이 돌아오면 알림 (권장) (2.5.1) |
| `net_note_result` | 켜짐 | 인터넷 끊김 – 비교 결과 알림 (권장) (2.5.1) |
| `net_board` | 켜짐 | 인터넷 끊김 – 휴대폰 앱에 결과를 한 번 표시 (권장) (2.5.1) |
| `net_desktop` | 켜짐 | 인터넷 끊김 – 이 PC에 메시지 표시 (2.5.1) |
| `net_phone` | 켜짐 | 인터넷 끊김 – 휴대폰에 메시지 표시 (2.5.1) |
| `net_keep` | 켜짐 | 인터넷 끊김 – 인터넷 끊김 기록 저장. 끊김마다 시작, 끝, 길이와 Steam 비교 결과를 이 PC의 캐시 데이터베이스에 기록합니다. PC와 휴대폰의 '인터넷과 IP 주소'에 표시됩니다. (2.8.5) |
| `net_keep_days` | 365 | 인터넷 끊김 – 끊김 보관 기간(일). 0 = 계속 보관. 최신 끊김 5,000개까지만 보관합니다. (2.8.5) |
| `net_keep_short` | 켜짐 | 인터넷 끊김 – 알림 없는 짧은 끊김도 기록 (2.8.5) |
| `net_public_ip` | 켜짐 | 인터넷 끊김 – 인터넷 주소 알아보기. 이 PC가 어떤 주소에서 오는지 Cloudflare에 묻습니다. PC나 휴대폰에서 개요를 볼 때만 묻고, 다른 것은 보내지 않습니다. (2.8.5) |

## 라이브러리
| 키 | 기본값 | 의미 |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | 켜짐 | 라이브러리로 칠 것 |
| `include_demos` | 꺼짐 | 데모. 끔: 어떤 방법으로 시작하든 데모에는 플레이 시간이 쌓이지 않습니다. 데모인지는 이름이 아니라 Steam이 직접 알려 줍니다. (4.0.6) |
| `include_unclear` | 꺼짐 | Steam이 구분하지 않는 타이틀. Steam이 데모인지 알려 주지 않습니다. 꺼져 있는 동안 플레이 시간이 쌓이지 않습니다. (4.0.6) |
| `extra_appids` | 비어 있음 | 직접 추가한 AppID |
| `excluded` | 안티치트 게임 | 절대 시작 안 함 |
| `hidden_games` | `[]` | 숨긴 게임 (AppIDs) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | 숨길 위치: `library` = 플레이 시간과 도전 과제, `tools` = 통계, 보고서, 도구, `files` = 세이브, 스크린샷, 창작마당, `phone` = 휴대폰 앱, 음성, AI (3.2.2) |
| `hide_running` | off | 숨긴 게임도 실행 중에는 표시 (3.2.2) |
| `hide_alone` | off | 숨긴 게임은 시간을 쌓지 않고 도전 과제도 달성하지 않기 (3.2.2) |
| `hide_sums` | on | 숨긴 게임도 합계와 진행률에 포함 (3.2.2) |
| `hide_note` | on | 숨긴 게임 수를 목록 아래에 표시 (3.2.2) |
| `auto_refresh_minutes` | 3 | 실행 중 라이브러리 다시 불러오기, 0 = 끔 |
| `watch_for_new_games` | 켜짐 | 종료 대신 대기 모드 |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | 켜짐 / 켜짐 / 켜짐 | 게임 이미지 – 라이브러리 목록에 이미지 표시 / 최신 게임의 이미지를 Steam에서 찾기 / 빠진 이미지를 SteamGridDB에서 채우기 (1.6.8) |
| `sgdb_key` | 비어 있음 | SteamGridDB 키. 무료: 그곳에 Steam으로 로그인한 뒤 API 페이지에서 키를 복사하세요. 암호화되어 저장됩니다. |
| `pic_sgdb_style` | `any` | SteamGridDB 이미지 스타일: `any` = 평점이 가장 높은 이미지, 모든 스타일, `alternate` = 다른 아트워크, `blurred` = 흐린 배경, `white_logo` = 흰색 로고, `material` = 플랫하고 단순함, `no_logo` = 로고 없음 |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | 꺼짐 / 꺼짐 | 장난 이미지 허용 / 성인용으로 표시된 이미지 허용 |
| `pic_retry_days` | 14 | 빠진 이미지를 다시 찾는 간격(일), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | 켜짐 / 켜짐 / 256 | Python: 시작 후 저장된 이미지를 모두 메모리에 불러오기(권장) / 전체 라이브러리의 없는 이미지를 백그라운드에서 Steam에서 가져오기(권장) / 이미지용 메모리(MB, 256 권장), 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | 켜짐 | 상점 검색과 Free Packages에도 이미지 표시 (1.7.4) |
| `spic_on` / `spic_paused` | 꺼짐 / 꺼짐 | Steam 상점 전체 이미지 / 사용자가 일시 중지함 (1.7.4) |
| `spic_scope` | `store` | 대상 이미지: `store` = 상점 전체(라이브러리와 찜 목록 먼저), `library` = 내 라이브러리만, `wishlist` = 내 찜 목록만 (1.7.4) |
| `spic_size` | `normal` | 이미지 크기: `small` = 작게, 231 x 87(장당 약 12 KB), `normal` = 보통, 460 x 215(장당 약 42 KB, 권장), `large` = 크게, 920 x 430(장당 약 95 KB) (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | 켜짐 / 켜짐 / 켜짐 / 켜짐 / 켜짐 / 켜짐 | 게임 이미지 / DLC 이미지 / 데모 이미지 / 소프트웨어 이미지 / 그 밖의 모든 것(사운드트랙, 동영상, 모드, 하드웨어) / 아직 출시되지 않은 것도 포함 (1.7.4) |
| `spic_min_reviews` | 0 | 평가가 이 수 이상인 게임만(0 = 전체) (1.7.4) |
| `spic_folder` | "" | 이 이미지의 저장 위치 (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | 이 이미지에 쓸 최대 공간(GB, 0 = 제한 없음) / 드라이브에 항상 남겨 둘 공간(GB) (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | 동시에 받는 이미지 수(6 권장) / 초당 최대 이미지 수(20 권장, Steam 서버 부담을 줄임) / 속도 제한(Mbit/s, 0 = 없음) (1.7.4) |
| `spic_when` | `always` | 받는 시점: `always` = 항상 백그라운드에서(권장), `idle` = 앱이 다른 일을 하지 않을 때만, `window` = 정해진 시간대에만 (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | 시작(시, 0–23) / 끝(시, 0–23) (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | 켜짐 / 90 | 내가 게임하는 동안 일시 중지(권장) / 변경된 이미지 확인 간격(일, 0 = 안 함) (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | 켜짐 / 켜짐 / 켜짐 / 켜짐 / 켜짐 | Steam 가족 (빌린 게임) (1.6.9) – Steam 가족 읽기 / 가족 (빌린 게임) / 한 번도 플레이하지 않은 빌릴 수 있는 게임도 표시 / 라이브러리에 "소유자" 열 표시 / 누가 언제 무엇을 플레이했는지 읽기 |
| `family_idle` / `family_achievements` | 꺼짐 / 꺼짐 | 빌린 게임 방치 실행 (플레이 시간) / 빌린 게임의 도전 과제 해제 |
| `family_quiet_days` | 14 | 다른 사람이 최근 … 일 안에 플레이했으면 건드리지 않기 (0 = 끔) [0–365] |
| `family_min_copies` | 1 | 가족이 … 개 이상 보유한 게임만 [1–6] |
| `family_max_parallel` | 0 | 동시에 실행할 빌린 게임 (0 = 별도 제한 없음) [0–32] |
| `family_guard_own_days` | 0 | 다른 사람이 최근 … 일 안에 플레이했으면 내 공유 게임도 건드리지 않기 (0 = 끔) [0–365] |
| `family_skip_members` | 비어 있음 | 이 사람들의 게임은 절대 실행하지 않기 (이름 또는 SteamID64, 쉼표로 구분) |
| `family_refresh_hours` | 24 | Steam에 다시 묻는 간격(시간) [1–720] |

## 플레이 시간
| 키 | 기본값 | 의미 |
|---|---|---|
| `skip_above_hours` | 100 | 목표 플레이 시간, 0 = 목표 없음 |
| `hours_per_game` | 12 | 실행당 상한, 0 = 없음 |
| `max_parallel` | 30 | 동시 게임 수(1–32) |
| `slot_share` | 꺼짐 | 비어 있는 도전 과제 자리를 플레이 시간에 사용 |
| `slot_share_total` | 32 | 두 모드를 합친 자리 수 (1–32) |
| `slot_share_pick` | `most_left` | 자리를 내주는 게임: `most_left` = 목표에서 가장 먼 게임 / `least_left` = 목표에 가장 가까운 게임 / `newest` = 가장 나중에 시작한 게임 / `longest_run` = 가장 오래 실행 중인 게임 |
| `slot_share_same_game` | 켜짐 | 기다리는 게임이 이미 실행 중이면 자기 자리를 사용 |
| `playlist_active` | `""` | 실행 대상 (2.0.8): `""` = 전체 라이브러리 / `@paid` = 유료 게임만 / `@free` = 무료 게임만 / `@free_first` = 무료 게임 먼저, 그다음 유료 게임 / `@paid_first` = 유료 게임 먼저, 그다음 무료 게임 / `@touch` = 모든 게임을 몇 분씩 (3.0.3) / `id` = 플레이리스트 |
| `playlists` | `[]` | 플레이리스트: `name`, `games` (≤ 32), `goal` = `endless` (중지할 때까지) / `total` (각 게임이 X시간이 될 때까지) / `each` (게임당 X시간 후 중지) / `app` (설정의 목표), `hours`, `parallel` (동시 실행 수(0 = 자동)), `order` = `list` (이 목록 순서대로) / `app` (라이브러리 위에서 고른 순서), `excluded` (제외 목록의 게임도 실행) |
| `playlist_paid` | `goal: app` | 유료 게임만: `goal`, `hours`, `parallel`, `unsold` (Steam에서 더 이상 팔지 않는 게임도 포함(가격 알 수 없음)) |
| `playlist_split` | `goal: app` | 무료 게임 먼저, 그다음 유료 게임 / 유료 게임 먼저, 그다음 무료 게임 / 무료 게임만: `goal`, `hours`, `parallel`, `fill` (위쪽 표가 비워 둔 자리를 아래쪽 표가 사용), `unknown` (가격이 없는 게임), `family` (가족에게 빌린 게임) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | 모든 게임을 몇 분씩: 게임당 분, 1–600 (3.0.3) |
| `touch_games` | `all` | 대상 게임: `all` = 모든 게임 함께 / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | 추가 분, 0–30. Steam은 분 단위로 조금 늦게 집계합니다. 약간의 여유를 두면 목표에 확실히 도달합니다. (3.0.3) |
| `touch_parallel` | `0` | 모든 게임을 몇 분씩: 동시 실행 수(0 = 자동), 0–32 (3.0.3) |
| `run_save_restart` | `all` | 게임이 실행 중일 때 저장하면: `all` = 모든 게임을 멈춘 뒤 다시 시작 / `needed` = 시간이 바뀌는 게임만 다시 시작. 저장 버튼이 있는 설정에 적용됩니다. 실행된 시간은 어느 쪽이든 인정됩니다. (3.1.6) |
| `plan_active` | `""` | 실행할 계획: `id` (3.1.7) |
| `plans` | `[]` | 계획은 차례로 실행되는 블록으로 이루어집니다. 각 블록이 어떤 게임을, 얼마나, 어떤 순서로 실행할지 정합니다. `name`, `blocks`: `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | 보기의 첫 목록: `all` = 전체 / `open` = 미완료 / `done` = 완료 / `skipped` = 건너뜀 (3.0.3) |
| `list_start_when` | `switch` | 선택 시점: `switch` = 보기를 전환할 때마다 / `start` = 프로그램 시작 시에만, 이후 보기마다 목록을 기억 (3.0.3) |
| `list_start_playtime` | `""` | 보기의 첫 목록 – 플레이타임: `""` = 모든 보기와 동일 (3.0.3) |
| `list_start_achievements` | `""` | 보기의 첫 목록 – 도전 과제: `""` = 모든 보기와 동일 / `checked` = 확인됨 (3.0.3) |
| `list_start_free` | `""` | 보기의 첫 목록 – 무료 패키지: `""` = 모든 보기와 동일 (3.0.3) |
| `slot_share_resume` | `first` | 일시 정지된 게임 재개: `first` = 가장 먼저, 다른 게임보다 앞서 / `queue` = 일반 순서대로 |
| `slot_share_batch` | 1 | 이 수만큼 게임이 기다리면 자리 내주기 |
| `slot_share_wait_minutes` | 60 | … 또는 이만큼 기다린 뒤(분, 0 = 안 함) |
| `slot_share_keep_minutes` | 5 | 이 시간 안에 끝나는 게임은 정지하지 않음(분) |
| `slot_share_min_run_minutes` | 0 | 각 게임을 최소 이만큼 실행(분) |
| `slot_share_return_seconds` | 30 | 자리를 돌려주기까지(초) |
| `slot_share_slow_minutes` | 30 | 느린 해제로 보는 기준(게임당 분) |
| `slot_share_slow_max` | 0 | 동시에 진행할 느린 해제 수 (0 = 별도 제한 없음) |
| `playtime_order` | `least_left` | 순서 |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / 비어 있음 | 시간당 가격 목표 |
| `paid_on` | 꺼짐 | 지불한 가격 – 구매 내역 자동으로 읽기 (3.3.0) |
| `paid_days` | 1 | 지불한 가격 – 다시 읽는 간격(일) [1–30] (3.3.0) |
| `paid_else` | `regular` | 지불한 가격 – 구매 기록이 없는 게임: `regular` = Steam 정가 사용 / `current` = 오늘의 Steam 가격 사용 / `none` = 제외 (3.3.0) |
| `paid_split` | `price` | 지불한 가격 – 한 번에 여러 게임을 산 경우: `price` = 정가 비율로 나누기 / `even` = 똑같이 나누기 (3.3.0) |
| `paid_dlc` | 꺼짐 | 지불한 가격 – DLC와 사운드트랙을 게임 가격에 더하기 (3.3.0) |
| `paid_gifts` | 켜짐 | 지불한 가격 – 다른 사람에게 준 선물도 지출로 계산 (3.3.0) |
| `paid_ingame` | 켜짐 | 지불한 가격 – 게임 내 구매도 지출로 계산 (3.3.0) |
| `paid_guard` | 켜짐 | 지불한 가격 – 환불 보호를 실제 구매일부터 계산 (3.3.0) |
| `paid_tell` | `deadline, cheaper` | 지불한 가격 – 알릴 내용: `deadline` = 환불 기한이 곧 끝남 / `cheaper` = 아직 환불 가능한 게임이 싸짐 (3.3.0) |
| `paid_tell_days` | 2 | 지불한 가격 – 기한 며칠 전에 알림 [1–13] (3.3.0) |
| `paid_cheaper` | 20 | 지불한 가격 – 몇 % 이상 싸지면 알림 [1–90] (3.3.0) |
| `paid_desktop` | 켜짐 | 지불한 가격 – 이 PC에 메시지 표시 (3.3.0) |
| `paid_phone` | 켜짐 | 지불한 가격 – 휴대폰에 메시지 표시 (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | 클리어 시간을 목표로 사용 (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | IGDB 접근, 라이브러리 열, IGDB에 다시 물어보기까지의 일수 (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | 켜짐 / 14 / 2.0 | 환불 보호 |
| `licence_check` / `licence_retry_days` | 켜짐 / 7 | 라이선스가 없는 게임 제외 / Steam에 다시 물을 때까지 (일) [1–365] (1.7.5) |
| `dlc_check` | 켜짐 | 계정에 없는 DLC의 도전 과제 건너뛰기 (2.4.5) |
| `dlc_archived` | 켜짐 | 보관된 도전 과제도 건너뛰기 (2.4.5) |
| `dlc_button` | 켜짐 | 목록 위에 "없는 DLC" 표시 (2.4.5) |
| `dlc_prices` | 켜짐 | 없는 DLC의 가격 조회 (2.4.5) |
| `dlc_retry_days` | 7 | 이런 게임을 다시 확인할 때까지(일) (2.4.5) |
| `dlc_click_minutes` | 10 | Steam에서 DLC를 연 뒤 다시 확인할 때까지(분) (2.4.5) |
| `dlc_price_hours` | 24 | 없는 DLC 가격 보관(시간) (2.4.5) |
| `achs_on` | 켜짐 | 도전 과제 창의 "세트" 페이지 (2.5.9) |
| `achs_run` | 켜짐 | 자동 실행도 목표를 지킴 (2.5.9) |
| `achs_goal` | 100 | 세트별 목표 (%) (2.5.9) |
| `achs_goal_dlc` | 100 | DLC 세트별 목표 (%) (2.5.9) |
| `achs_pick` | common | 100 % 미만일 때 먼저 할 것: `common` = 흔한 것부터 (권장), `rare` = 희귀한 것부터, `order` = 게임 순서대로, `random` = 무작위 (2.5.9) |
| `achs_sort` | steam | 세트 순서: `steam` = Steam과 같게, `name` = 이름순, `least` = 진행률 낮은 순, `most` = 진행률 높은 순, `size` = 큰 세트부터 (2.5.9) |
| `achs_show` | all | 처음에 보여 줄 세트: `all` = 모든 세트, `open` = 남은 것, `done` = 목표 달성, `closed` = 달성 불가 (2.5.9) |
| `achs_single` | 켜짐 | 세트가 하나뿐인 게임에도 (2.5.9) |
| `achs_column` | 켜짐 | 도전 과제 목록의 "세트" 열 (2.5.9) |
| `achs_english` | 꺼짐 | 세트 이름을 영어로 (2.5.9) |
| `pause_when_playing` / `pause_ignore` | 켜짐 / 비어 있음 | 직접 플레이할 때 일시 정지 |
| `limit_watch` | 켜짐 | 내가 직접 게임을 시작했는데 Steam 자리가 모두 찼으면 알림 (1.9.9) |
| `limit_watch_action` | `room` | 그때의 동작: `tell` = 알리기만 함 / `room` = 알리고, 방치 중인 게임이 자리를 내줌 |
| `limit_watch_pick` | `most_left` | 자리를 내주는 게임: `most_left` = 목표에서 가장 먼 게임 / `least_left` = 목표에 가장 가까운 게임 / `newest` = 가장 나중에 시작한 게임 / `longest_run` = 가장 오래 실행 중인 게임 |
| `limit_watch_total` | 32 | 이 게임 수를 넘으면 가득 찬 것으로 봄 (1–32) |
| `limit_watch_seconds` | 5 | 확인 간격 (초) |
| `limit_watch_after_seconds` | 0 | 내 게임이 이만큼 실행된 뒤에만 (초) |
| `limit_watch_repeat_minutes` | 0 | 다시 알림 간격 (분, 0 = 게임당 한 번) |
| `limit_watch_desktop` | 켜짐 | 이 PC에 알림 |
| `limit_watch_phone` | 켜짐 | 휴대폰 앱에 알림 |
| `limit_watch_room_default` | 켜짐 | `room`으로 한 번 바꾸는 작업(2.1.7) 완료 여부 |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | 켜짐 / `pause` (`notify`) / `playtime, achievements, cards` | 다른 기기에서 플레이 |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | 확인 간격(초) / 게임이 끝난 뒤 기다리는 시간(분) / 응답이 없을 때 계속하기까지의 시간(분, 0 = 계속 대기) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | 켜짐 / 켜짐 / 꺼짐 / 비어 있음 | 로그인된 내 Steam 기기 조회(Steam 로그인) / Steam 프로필 조회(Web API 키) / Steam 외 게임도 포함(기기 목록만) / 포함하지 않을 기기 |
| `rank_card` | 켜짐 | 통계 페이지에 순위 사냥꾼 표시 (1.9.5) |
| `rank_cards_first` | 켜짐 | 숫자 카드를 순위 사냥꾼 위에 표시 (3.0.1) |
| `rank_view` | `all` | 카운트다운과 목표 기준: `all` = 전체 / `paid` = 유료 게임만 / `known` = Steam이 세는 수 (2.4.9) |
| `rank_table` | 켜짐 | “전체 / 유료 게임만” 표 표시 (2.4.9) |
| `rank_goal_mode` | `list` | 목표: `list` = 목록에서 / `step` = 일정 시간마다 |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | 목표 목록. 세미콜론으로 구분하며 50k도 됩니다. 이름을 붙이면 라이벌이 됩니다: Friend = 40k. 라이벌은 두 방식 모두에서 적용됩니다. |
| `rank_step_hours` | 2000 | … 시간마다 목표 하나 |
| `rank_step_rows` | 5 | 표시할 개수 |
| `rank_far_goal` | 100000 | 옆에 표시할 두 번째 목표(시간) (0–100000000). 다음 단계의 카운트다운 옆에 자체 카운트다운이 있는 먼 목표를 표시합니다. 0이면 끄고, 달성하면 사라집니다. |
| `rank_stripes` | `rows` | 순위와 목표 목록을 번갈아 색칠: `rows` = 한 행씩 걸러 / `columns` = 한 열씩 걸러 / `both` = 행과 열 / `off` = 사용 안 함 (3.0.1) |
| `rank_clock` | `seconds` | 카운트다운: `seconds` = 초 단위까지 / `minutes` = 분 단위까지 / `days` = 일 단위 |
| `rank_titles` | 켜짐 | 내 칭호 표시 |
| `rank_decimals` | 3 | 총 플레이 시간의 소수점 자릿수 (0–20). 통계 페이지와 휴대폰 앱의 큰 숫자에 적용되며 작은 카드는 짧게 유지됩니다. Steam은 분 단위로만 세고, 더 세밀한 부분은 프로그램이 실시간으로 셉니다. 프로그램의 시계는 나노초까지입니다. 그 아래의 ps, fs, as는 순전히 쇼입니다. |
| `rank_split` | 켜짐 | 4자리부터 시간, 분, 초, 밀리초 등으로 나누기 |
| `rank_live_rate` | 10 | 나눌 때 초당 업데이트 횟수 (1–30) |
| `rank_days` | `total` | 총 플레이 시간을 아래에 일 단위로 환산: `total` = 소수점 한 자리까지의 일수 (730.4일) / `split` = 일, 시간, 분, 초 / `off` = 끔 |
| `rank_pace` | `auto` | 속도: `auto` = 자동 / `measured` = 앱에서 측정 / `two_weeks` = Steam의 최근 2주 / `plan` = 최선의 경우(모든 자리를 하루 종일) |
| `rank_window_days` | 7 | 최근 … 일 측정 |
| `rank_min_hours` | 12 | … 시간 후 측정값 신뢰 |
| `rank_history_days` | 0 | 측정 기록을 … 일 보관. 0 = 영구. 기록은 시간당 숫자 하나, 나중에는 하루에 하나입니다. |
| `rank_count_free` | 켜짐 | 무료 게임 포함 |
| `rank_count_apps` | 켜짐 | 소프트웨어 포함 |
| `rank_count_tools` | 켜짐 | 도구 포함 (4.0.6) |
| `rank_count_family` | 꺼짐 | 가족에게 빌린 게임 포함 |
| `rank_paid_unsold` | 꺼짐 | 더 이상 판매하지 않는 게임도 유료로 계산 (2.4.9) |
| `rank_ladder` | 꺼짐 | Steam Ladder에 내 순위 묻기. Steam ID와 키만 steamladder.com으로 보냅니다. 위의 모든 기능은 이것 없이도 작동합니다. (2.1.2) |
| `ladder_key` | `""` | Steam Ladder 키. steamladder.com 계정에서 받습니다. 암호화되어 저장됩니다. |
| `rank_ladder_area` | `country` | 라이벌 범위: `country` = 내 국가 / `region` = 내 지역 (3.0.0) / `world` = 전 세계 |
| `rank_ladder_minutes` | 10 | … 분마다 Steam Ladder 수치 다시 불러오기. 0 = 버튼으로만. (3.0.0) |
| `rank_ladder_rows` | 5 | 표시할 라이벌 수 |
| `rank_ladder_patron` | 꺼짐 | 저는 Steam Ladder의 Patreon 후원자입니다. 그러면 Steam Ladder가 매시간 스스로 프로필을 업데이트합니다. 앱은 더 이상 이를 요청하지 않고 수치만 불러옵니다. (4.0.7) |
| `rank_ladder_refresh` | 켜짐 | 묻기 전에 Steam Ladder가 내 프로필을 다시 읽게 하기. 끄면 순위가 오래된 시간을 바탕으로 할 수 있습니다. 최대 4시간에 한 번입니다. (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | … 시간마다 내 시간을 다시 읽게 하기. 자정부터 센 정해진 시각에 합니다. 4 = 0, 4, 8, 12, 16, 20시. Steam Ladder가 거절하면 앱이 1분마다 다시 시도합니다. (3.0.0) |
| `rank_places` | 켜짐 | 다음 순위 표시(상위 100위보다 한참 아래여도) (2.9.2) |
| `rank_place_rows` | 5 | 표시할 다음 순위 수 (2.9.2) |
| `rank_place_step` | 0 | 순위 간격. 1 = 모든 순위. 0 = 자동: 내 순위에 맞는 딱 떨어지는 숫자. (2.9.2) |
| `rank_place_since` | `day` | 내 순위 비교 대상: `day` = 전날, `week` = 일주일 전, `month` = 한 달 전, `start` = 맨 처음 확인한 때 (2.9.2) |
| `party_on` | 켜짐 | 총 플레이 시간이 목표에 도달하면 축하하기 (3.0.7) |
| `party_goals` | `20000` | 축하할 목표. ;로 구분하고, 원하면 이름을 붙이세요: 20k; 절반 = 50000 (3.0.7) |
| `party_source` | `own` | 축하 대상: `own` = 이 목표만 / `countdown` = 카운트다운의 목표 / `both` = 둘 다 (3.0.7) |
| `party_view` | `all` | 기준이 되는 총 시간: `all` = 전체 / `paid` = 유료 게임만 / `known` = Steam이 세는 수 (3.0.7) |
| `party_late_days` | 7 | 최대 …일 뒤까지 늦게라도 축하하기. 앱이 축하하기 전에 이미 달성한 목표를 위한 설정입니다. 0 = 안 함. (3.0.7) |
| `party_show` | `note` | PC에서: `note` = 버튼이 있는 작은 알림 / `open` = 창이 앞에 있으면 바로 이미지 / `off` = 알림 없이 통계에 한 줄만 (3.0.7) |
| `party_animate` | 켜짐 | 색종이를 조금 뿌리기 (3.0.7) |
| `party_wait_play` | 켜짐 | 내가 플레이하는 동안 기다리기 (3.0.7) |
| `party_quiet` | 켜짐 | 조용한 시간에는 기다리기 (3.0.7) |
| `party_quiet_from` | 22 | 조용한 시간 시작(시) (3.0.7) |
| `party_quiet_to` | 8 | 조용한 시간 끝(시) (3.0.7) |
| `party_phone` | 켜짐 | 휴대폰 앱에도 알리기 (3.0.7) |
| `party_humor` | 켜짐 | 숫자 아래에 건조한 농담 한마디 (3.0.7) |
| `party_pic_form` | `wide` | 형식: `wide` = 가로 (1920 × 1080) / `square` = 정사각형 (1080 × 1080) / `story` = 세로 (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | 색상: `auto` = 창과 같게 / `dark` = 어둡게 / `light` = 밝게 (3.0.7) |
| `party_pic_name` | – | 이미지에 넣을 이름. 비워 두면 이름 없는 이미지가 됩니다. (3.0.7) |
| `party_pic_date` | 켜짐 | 이미지에 날짜 넣기 (3.0.7) |
| `party_pic_days` | 켜짐 | 이미지에 쉬지 않은 일수 넣기 (3.0.7) |
| `party_pic_games` | 켜짐 | 이미지에 게임 수 넣기 (3.0.7) |

## 도전 과제
| 키 | 기본값 | 의미 |
|---|---|---|
| `achievements_max_parallel` | 1 | 동시 게임 수 |
| `achievements_max` | 0 | 게임당 최대, 0 = 전부 |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | 도전 과제 사이 쉬는 시간 |
| `achievements_natural` | 꺼짐 | 흔한 것부터 |
| `ach_pace_mode` | `manual` | 순서와 간격: `manual` = 수동 (직접 정한 초) / `global` = 전 세계 해제율 기준 / `friend` = 친구의 공개 프로필처럼 |
| `ach_pace_basis` | `game` | 시간 지정 방식 `game` = 게임당 시간 / `achievement` = 도전 과제당 평균 분 |
| `ach_pace_hours` | 10 | 게임의 모든 도전 과제에 걸리는 시간 |
| `ach_pace_minutes` | 15 | 도전 과제당 분 (평균) |
| `ach_pace_even_share` | 25 | 균등하게 나누는 시간 비율 (%) |
| `ach_pace_jitter` | 30 | 각 간격의 무작위 변화 (± %) |
| `ach_pace_min_gap_seconds` | 20 | 가장 짧은 간격 (초) |
| `ach_pace_max_gap_minutes` | 180 | 가장 긴 간격 (분, 0 = 제한 없음) |
| `ach_pace_first_delay_minutes` | 5 | 첫 도전 과제 전 대기 시간 (분) |
| `ach_pace_friend` | – | 친구 (SteamID64, 프로필 링크 또는 사용자 지정 이름) |
| `ach_pace_friend_speed` | 1 | 속도 (2 = 친구보다 두 배 빠름) |
| `ach_pace_missing` | `global` | 친구에게 없는 도전 과제: `global` = 이후 전 세계 해제율순으로 해제 / `blend` = 전 세계 해제율이 맞는 자리에 끼워 넣어 해제 / `skip` = 잠긴 상태로 두기 |
| `ach_pace_fallback` | `global` | 프로필에 게임 정보가 없을 때: `global` = 전 세계 해제율 사용 / `skip` = 그 게임은 건드리지 않기 |
| `ach_pace_more` | – | 다른 프로필 (쉼표로 구분) (2.5.4) |
| `ach_pace_pick` | `first` | 프로필이 여러 개일 때: `first` = 맞는 첫 번째 프로필 사용 / `most` = 도전 과제가 가장 많은 프로필 사용 (2.5.4) |
| `ach_pace_take` | `both` | 프로필에서 가져올 것: `both` = 순서와 간격 / `order` = 순서만 (2.5.4) |
| `ach_pace_stretch` | `speed` | 게임 한 개의 길이: `speed` = 프로필과 같게, 속도로 조절 / `total` = 아래에 설정한 시간에 맞춰 늘리거나 줄이기 (2.5.4) |
| `ach_pace_min_cover` | 20 | 프로필에 해제 시각이 있어야 하는 도전 과제 (%, 0 = 상관없음) (2.5.4) |
| `ach_pace_max_bulk` | 50 | 이보다 많이 한꺼번에 해제된 프로필은 건너뛰기 (%, 100 = 안 함) (2.5.4) |
| `ach_pace_keep_days` | 30 | 템플릿 보관 (일, 0 = 매번 Steam에 묻기) (2.5.4) |
| `ach_pace_night` | 꺼짐 | 밤에는 해제하지 않기 (2.5.4) |
| `ach_pace_night_from` | 23 | 조용한 시간 시작(시) (2.5.4) |
| `ach_pace_night_to` | 7 | 조용한 시간 끝(시) (2.5.4) |
| `ach_pace_night_spread` | 45 | 밤이 끝난 뒤 무작위로 최대 …분 후에 계속 (2.5.4) |
| `ach_pace_games` | – | 이 게임 전용 프로필 (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | 가장 빠른 100 %: 정렬(`effort`, `rarest`, `open`, `progress`, `hours`), 남은 도전 과제 최대 수, 최저 해제율, 최저 진행률, 제외할 게임, 희귀 과제의 비중 |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | 전 세계 해제율의 유효 기간, 동시에 읽는 게임 수, 요청 사이의 간격 |
| `ach_guide_*` | `steam` | 공략 검색: 사이트(`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), 직접 정한 주소, 추가 단어, 정확한 구문, Steam 정렬 순서 |
| `ach_chart_*` | 90, `day`, `auto` | 차트: 기간(일, 0 = 전체), 막대 단위 `day`/`week`/`month`/`year`, 출처, 로그 눈금, 누적 합계 |
| `ach_count_library` | 켜짐 | 라이브러리의 모든 도전 과제 집계 |
| `ach_count_steam` | 켜짐 | Steam 프로필처럼 집계 (1.0.9) |
| `ach_table_on` | 켜짐 | 도전 과제 탭에 "라이브러리, 무료 패키지, 전체 Steam" 표 표시 (2.2.1) |
| `ach_table_games` | 켜짐 | 게임 수 열 (2.2.1) |
| `ach_table_have` | 켜짐 | 이미 보유한 수 열 (2.2.1) |
| `ach_table_gone` | 꺼짐 | 더 이상 판매하지 않는 게임도 세기 (2.2.1) |
| `ach_table_only_games` | 꺼짐 | "Steam의 모든 게임": 실제 게임만, 데모와 소프트웨어 제외 (2.2.1) |
| `perfect_on` | `true` | 100 % 게임 지켜보기 (3.2.0) |
| `perfect_hours` | `12` | 확인 간격(시간) (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | 알릴 내용: `new` 새 도전 과제가 추가됨 / `gone` 도전 과제가 초기화됨 / `back` 게임이 다시 100 %가 됨 (3.2.0) |
| `perfect_min` | `1` | 새 도전 과제가 이만큼 이상일 때 알림 (1–100) (3.2.0) |
| `perfect_again` | `"run"` | 도전 과제 모드가 새 과제를 해제하는 시점: `run` 다음에 실행될 때 / `wait` 며칠 뒤에 / `hand` 내가 지시할 때만 (3.2.0) |
| `perfect_wait_days` | `7` | 기다릴 일수 (1–90) (3.2.0) |
| `perfect_family` | `false` | Steam 가족에게 빌린 게임도 포함 (3.2.0) |
| `perfect_keep_days` | `365` | 다시 100 %가 된 게임을 목록에 두는 기간(일) (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | 이 PC에 메시지 표시 (3.2.0) |
| `perfect_phone` | `true` | 휴대폰에 메시지 표시 (3.2.0) |
| `catalog_cache` | 꺼짐 | 라이브러리뿐 아니라 Steam의 모든 앱에 대한 결과를 캐시 (1.1.9) |
| `cache_dir` | 비어 있음 | 모든 캐시용 전용 폴더. 비어 있음 = `<데이터 폴더>\cache` (1.1.9) |
| `log_dir` | 비어 있음 | 로그 파일 전용 폴더; 비어 있음 = 데이터 폴더 (1.8.3) |
| `move_compare` | `content` | 옮긴 복사본의 비교 방법: `content`(내용) 또는 `size`(크기) (1.8.3) |
| `move_originals` | `delete` | 이동 후 원본: `delete`(삭제) 또는 `keep`(유지) (1.8.3) |
| `connect_settings` | `old` | 예전 폴더를 연결할 때 어느 쪽 설정을 쓸지: `old`(폴더의 설정) 또는 `new`(이 PC의 설정) (2.1.5) |
| `achievements_order` | `progress` | 순서 |

## Free Packages
| 키 | 기본값 | 의미 |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | 켜짐/꺼짐/켜짐/켜짐/꺼짐/꺼짐 | 종류 |
| `free_only_achievements` / `free_only_trading_cards` | 켜짐 / 꺼짐 | 기능 |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | 켜짐 | 받기 전 확인 |
| `free_only_wishlist` / `free_only_promos` | 꺼짐 | 범위 좁히기 |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | 켜짐 / 켜짐 / 켜짐 / 꺼짐 | 🔄 다시 불러오기 창: 지울 항목(마지막 선택 기억) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | Steam 활성화 한도 |
| `free_random_checks` | 2 | 거절된 뒤 판단에 쓰는 무작위 패키지 수, 0 = 하나가 될 때까지 |
| `free_request_delay` | 1.5 | 요청 사이 초 |
| `free_include_playtests` / `free_playtest_request` | 꺼짐 / 꺼짐 | 종류로서의 플레이테스트, 비공개 플레이테스트 접근 요청 |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / 꺼짐 / 켜짐 | 최소 평가(%), 최소 평가 수, 평가 없는 타이틀 유지, 본편의 평가 사용 |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / any | 원하는 / 원하지 않는 Steam 태그 ID, `any`(하나라도) 또는 `all`(모두) |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / any / 꺼짐 / 켜짐 | Steam 언어 번호, `any` 또는 `all`, 전체 음성만, 정보 없는 타이틀 유지 |
| `free_pause_when_playing` / `free_pause_resume_minutes` | 켜짐 / 0 | 플레이하는 동안 받기 일시 정지, 게임을 닫은 뒤 추가로 기다릴 분 |
| `free_watch_hours` / `free_watch_claim` | 0 / 켜짐 | 감시자 |
| `free_live` / `free_live_minutes` | 켜짐 / 5 | Steam 변경 목록 읽기; 확인 간격(분, 1~1440) |
| `free_live_first` / `free_live_tell` | all / all | 맨 앞에 넣을 것 / 알릴 것: `all`, `timed`(종료일이 있는 것만), `off` |
| `free_live_claim` | 꺼짐 | Free Packages가 실행 중이 아니어도 바로 추가 |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | 켜짐 / 6 / 30 | 아직 출시되지 않은 패키지 기억; …시간마다 다시 확인; …일 뒤 잊기 |
| `free_live_catalog` | 켜짐 | 변경된 게임을 Steam 카탈로그에 기록(`catalog_cache` 필요) |
| `free_dlc` | 켜짐 | 모든 게임의 무료 DLC 찾기 (2.4.6) |
| `free_dlc_own` | 켜짐 | 이미 가진 게임도 (2.4.6) |
| `free_dlc_first` | new | 대기열 맨 앞: `new` = 방금 추가한 게임의 DLC, `all` = 모든 무료 DLC, `off` = 없음, 목록 순서 유지 (2.4.6) |
| `free_dlc_claim` | new | "시작" 없이 추가: `new` = 해당 게임이 추가된 직후, `all` = 모두, `off` = 안 함, Free Packages 실행 중에만 (2.4.6) |
| `free_dlc_always` | 켜짐 | 위에서 DLC를 꺼도 (2.4.6) |
| `free_dlc_steam` | 꺼짐 | Steam만 추가할 수 있는 DLC를 Steam에서 열기 (2.4.6) |
| `free_dlc_tell` | 켜짐 | 찾으면 알리기 (2.4.6) |
| `free_dlc_days` | 14 | 게임 다시 확인(일 후) (2.4.6) |
| `free_dlc_pause_ms` | 1000 | 요청 사이 간격(ms) (2.4.6) |
| `pipeline_loop` | 켜짐 | 연속 루프: 쿨다운 후 다음 패키지 (나머지 파이프라인 단계는 1.0.5에서 제거) |

## 도구
| 키 | 기본값 | 의미 |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | 트레이딩 카드 |
| `cards_order` | fewest_drops | 순서: `fewest_drops` 남은 드롭이 적은 순, `most_drops` 남은 드롭이 많은 순, `least_played` 적게 플레이한 순, `most_played` 많이 플레이한 순, `name` 이름순, `appid` AppID순, `random` 무작위 (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | 예열: 이 시간보다 적게 한 게임을 먼저 함께 실행 (0 = 끔) / 예열 중 동시에 실행할 게임 수 (1.6.1) |
| `cards_mode` | `sweep` | 트레이딩 카드 – 방식: `sweep` = 한 번에 끝내기 (권장) / `all` = 모두 동시에 / `own` = 직접 설정 (3.0.4) |
| `cards_sweep_hours` | 3.0 | 트레이딩 카드 – 먼저 필요한 플레이 시간 (3.0.4) |
| `cards_quick_minutes` | 5 | 트레이딩 카드 – 새 카드 확인 간격(분) (3.0.4) |
| `cards_skip_hours` | 6.0 | 트레이딩 카드 – 카드가 없으면 다른 게임을 먼저 할 시간 (3.0.4) |
| `cards_hold_others` | 켜짐 | 트레이딩 카드 – 그동안 플레이 시간과 도전 과제 일시정지 (3.0.4) |
| `cards_tell` | `card` | 트레이딩 카드 – 휴대폰 알림: `card` = 카드마다 / `game` = 게임이 끝날 때마다 / `end` = 모두 끝났을 때만 / `off` = 안 함 (3.0.4) |
| `cw_on` | 꺼짐 | 카드 지킴이 – 남은 카드를 자동으로 찾기 (3.3.1) |
| `cw_hours` | 12 | 카드 지킴이 – 확인 간격(시간) [1–168] (3.3.1) |
| `cw_do` | `start` | 카드 지킴이 – 카드가 남아 있으면: `start` = 모으기 / `tell` = 알려 주기만 (3.3.1) |
| `cw_which` | `all` | 카드 지킴이 – 어떤 카드를 셀지: `all` = 남은 카드 전부 / `new` = 지난 확인 이후 늘어난 카드만 (3.3.1) |
| `cw_only` | 꺼짐 | 카드 지킴이 – 새 카드가 있는 게임만 진행 (3.3.1) |
| `cw_min` | 1 | 카드 지킴이 – 카드가 이만큼 모이면 시작 [1–100] (3.3.1) |
| `cw_busy` | `now` | 카드 지킴이 – 플레이 시간이나 도전 과제가 실행 중이면: `now` = 그래도 카드 시작 / `wait` = 끝날 때까지 기다리기 (3.3.1) |
| `cw_refund` | 켜짐 | 카드 지킴이 – 아직 환불할 수 있는 게임은 건드리지 않기 (3.3.1) |
| `cw_desktop` | 켜짐 | 카드 지킴이 – 이 PC에 메시지 표시 (3.3.1) |
| `cw_phone` | 켜짐 | 카드 지킴이 – 휴대폰에 메시지 표시 (3.3.1) |
| `market_sell_enabled` | off | 판매 허용 (항상 미리보기와 확인) (1.6.1) |
| `market_strategy` | lowest | 가격 규칙: `lowest` 최저 제안과 같게, `undercut` 최저 제안보다 조금 낮게, `median` 최근 판매의 중앙값, `higher` 제안과 중앙값 중 높은 쪽 (1.6.1) |
| `market_undercut` | 1 | 낮출 금액 (1/100 단위) (1.6.1) |
| `market_adjust_percent` | 0 | 가격 올리기 또는 내리기 (%) (1.6.1) |
| `market_min_price` | 0.05 | 구매자가 내는 최저 가격 (1.6.1) |
| `market_review_above` | 2 | 이 가격을 넘으면 하나씩만 (0 = 끔) (1.6.1) |
| `market_keep_copies` | 1 | 아이템마다 보관할 개수 (1.6.1) |
| `market_keep_foil` | on | 은박 카드는 절대 판매 안 함 (1.6.1) |
| `market_kinds` | card | ‘추천 선택’ 대상: `card` 카드, `foil` 은박 카드, `booster` 부스터 팩, `background` 배경, `emoticon` 이모티콘, `gems` 보석, `other` 기타 (1.6.1) |
| `market_exclude` | "" | 절대 판매하지 않을 게임 (AppID) (1.6.1) |
| `market_daily_items` | 50 | 하루 최대 개수 (0 = 제한 없음) (1.6.1) |
| `market_daily_value` | 0 | 하루 최대 금액 (0 = 제한 없음) (1.6.1) |
| `market_price_pause` | 4 | 가격 조회 간격 (초) (1.6.1) |
| `market_sell_pause` | 10 | 판매 간격 (초) (1.6.1) |
| `market_sell_block` | 0 | 이 개수마다 긴 휴식 (0 = 안 함) (3.2.5) |
| `market_sell_rest` | 5 | 그 휴식의 길이 (분) (3.2.5) |
| `market_sell_waiting` | 0 | 미확인 판매 등록이 이만큼이면 대기 (0 = 확인 안 함) (3.2.5) |
| `market_sell_order` | `list` | 판매 순서: `list` = 목록 순서대로, `dear` = 비싼 것부터, `cheap` = 싼 것부터, `game` = 게임별로 (3.2.5) |
| `market_backoff_minutes` | 5 | ‘요청이 너무 많음’ 후 대기 시간 (분) (1.6.1) |
| `market_price_hours` | 12 | 가격 사용 시간 (시간) (1.6.1) |
| `market_currency` | 3 | 지갑을 모를 때의 통화 (1.6.1) |
| `market_destroy_enabled` | off | 보석, 배지, 부스터 팩 허용 (되돌릴 수 없음) (1.6.1) |
| `market_orders_with_prices` | off | “가격 가져오기”에서 최고 구매 주문도 조회 (1.8.9) |
| `market_order_min_percent` | 70 | 최저가의 이 비율 이상인 구매 주문에만 판매 (%, 0 = 항상) (1.8.9) |
| `market_order_levels` | 1 | 사용할 구매 주문 가격 단계 수 (1.8.9) |
| `market_reprice_raise` | on | 새 가격은 더 높아질 수도 있음 (1.8.9) |
| `market_reprice_max_drop` | 50 | 가격을 이보다 많이 내리지 않음 (%) (1.8.9) |
| `market_reprice_min_change` | 1 | 더 작은 가격 변경은 건너뜀 (1/100 단위) (1.8.9) |
| `market_reprice_min_days` | 0 | 최소 이 일수가 지난 등록만 (1.8.9) |
| `market_booster_keep` | 0 | 게임별로 열지 않고 남길 부스터 팩 (1.8.9) |
| `market_booster_gems_keep` | 0 | 남겨 둘 보석 (1.8.9) |
| `market_booster_untradable` | off | 교환 불가 팩이 되는 보석도 사용 (1.8.9) |
| `market_booster_max` | 10 | 한 번에 만들 최대 부스터 팩 (0 = 제한 없음) (1.8.9) |
| `market_trade_bot` | on | 교환 봇에 있는 부족한 카드 표시 (SteamCardExchange) (1.9.1) |
| `market_trade_filter` | all | 배지 목록에 표시: `all` 모든 배지, `some` 교환 봇에 카드가 있는 배지만, `complete` 부족한 카드가 모두 봇에 있는 배지만 (1.9.1) |
| `market_trade_max_missing` | 0 | 이 필터에서 부족한 카드 최대 수 (0 = 상관없음) (1.9.1) |
| `market_trade_max_credits` | 0 | 이 필터에서 카드당 최대 크레딧 (0 = 상관없음) (1.9.1) |
| `market_trade_auto` | off | 배지를 불러올 때마다 교환 봇도 확인 (1.9.1) |
| `market_trade_details` | on | “없는 카드”에서 봇의 게임 페이지도 읽기 (1.9.1) |
| `market_trade_hours` | 6 | 봇 재고 사용 시간 (시간) (1.9.1) |
| `inventory_filter` | {} | 필터 (1.9.3) |
| `inventory_protect` | [] | 보호 / 보호 해제 (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | “모두 판매”에 포함 (1.9.3) |
| `inventory_keep_copies` | 0 | 아이템마다 보관할 개수 (1.9.3) |
| `inventory_keep_foil` | off | 은박 카드는 절대 판매 안 함 (1.9.3) |
| `inventory_min_price` | 0.03 | 구매자가 내는 최저 가격 (1.9.3) |
| `inventory_review_above` | 2.0 | 이 가격을 넘으면 하나씩만 (0 = 끔) (1.9.3) |
| `inventory_daily_items` | 0 | 하루 최대 개수 (0 = 제한 없음) (1.9.3) |
| `inventory_daily_value` | 0.0 | 하루 최대 금액 (0 = 제한 없음) (1.9.3) |
| `inventory_fresh_hours` | 6 | 판매 전 이보다 오래된 가격 다시 조회 (시간) (1.9.3) |
| `inventory_autoload` | on | 이 페이지를 열 때 보관함 불러오기 (1.9.3) |
| `inventory_autoprice` | off | 불러온 직후 가격 조회 (1.9.3) |
| `inventory_skip_games` | "" | 이 게임들의 보관함은 불러오지 않기 (AppID) (1.9.3) |
| `inventory_load_pause` | 3.0 | 보관함 사이 대기 시간 (초) (1.9.3) |
| `inventory_double` | market | 두 번 클릭 (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | 열 (1.9.3) |
| `inventory_old_prices` | on | 새 가격이 올 때까지 이전 가격을 (회색으로) 계속 표시 (2.3.8) |
| `inventory_worth` | on | 하루에 한 번 보관함의 가치를 적어 두기 (2.3.8) |
| `inventory_history_auto` | off | 가격과 함께 추이도 불러오기 (아이템마다 질문 하나 추가) (2.3.8) |
| `inventory_update_days` | 1 | 내 아이템(내용과 가격) (2.4.4) |
| `inventory_history_hours` | 168 | 추이를 다시 묻는 간격(시간) (2.3.8) |
| `inventory_history_days` | 0 | 아이템마다 보관할 추이 일수 (0 = 전체) (2.3.8) |
| `inventory_log_keep` | off | 보관 기간 (2.4.0) |
| `inventory_log_own_days` | 60 | 직접 정한 일수(더 오래된 기록은 삭제됨) (2.4.0) |
| `inventory_log_counts` | on | 개수가 바뀌면 기록 (2.4.0) |
| `inventory_log_prices` | on | 가격이 바뀌면 기록 (2.4.0) |
| `inventory_log_step` | change | 가격을 얼마나 자세히 따라갈지 (2.4.0) |
| `inventory_log_auto_hours` | 24 | 보관함을 자동으로 읽는 간격(시간, 0 = 불러오기를 누를 때만) (2.4.0) |
| `inventory_log_auto_prices` | off | 그때 가격도 물어보기(아이템당 질문 1번) (2.4.0) |
| `inventory_log_items` | {} | 이 아이템 보관 (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / 자동 | 할인 알림 |
| `wp_scope` | `all` | 찜 목록 및 할인 알림 – 알림 대상: `all` = 찜 목록의 모든 게임 / `own` = 희망 가격을 정한 게임만 (3.3.3) |
| `wp_low` | `off` | 찜 목록 및 할인 알림 – 모든 게임: 최저가일 때도: `off` = 아니요 / `match` = 도달했을 때 / `new` = 더 낮아졌을 때만 (3.3.3) |
| `wp_ends` | 0 | 찜 목록 및 할인 알림 – 할인 종료 …시간 전에 알림(0 = 안 함) [0–168] (3.3.3) |
| `wp_desktop` | 켜짐 | 찜 목록 및 할인 알림 – 이 PC에 메시지 표시 (3.3.3) |
| `wp_phone` | 켜짐 | 찜 목록 및 할인 알림 – 휴대폰에 메시지 표시 (3.3.3) |
| `savegame_dir` / `savegame_keep` | 데이터 폴더 / 10 | 세이브 |
| `asv_on` | 꺼짐 | 세이브 자동 백업 – 플레이 후 백업 (3.3.4) |
| `asv_keep` | 5 | 세이브 자동 백업 – 게임당 자동 백업 수 (0 = 모두) [0–999] (3.3.4) |
| `asv_scope` | `all` | 세이브 자동 백업 – 대상 게임: `all` = 내가 플레이하는 모든 게임 / `only` = 목록에 있는 게임만 / `except` = 목록에 있는 게임 제외 (3.3.4) |
| `asv_games` | `[]` | 세이브 자동 백업 – 게임 목록 (AppID) (3.3.4) |
| `asv_wait` | 20 | 세이브 자동 백업 – 게임 종료 후 대기 시간(초) [5–600] (3.3.4) |
| `asv_start` | 꺼짐 | 세이브 자동 백업 – 게임을 시작할 때도 백업 (3.3.4) |
| `asv_every` | 0 | 세이브 자동 백업 – 플레이 중에도 …분마다 (0 = 안 함) [0–240] (3.3.4) |
| `asv_min` | 0 | 세이브 자동 백업 – …분 이상 플레이한 경우에만 [0–120] (3.3.4) |
| `asv_days` | 0 | 세이브 자동 백업 – …일 후 자동 백업 삭제 (0 = 안 함) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | 세이브 자동 백업 – 세이브가 … MB를 넘는 게임은 제외 [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | 세이브 자동 백업 – 모든 자동 백업의 총 공간(MB, 0 = 제한 없음) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | 세이브 자동 백업 – 자동 백업 알림: `trouble` = 문제가 있을 때만 / `all` = 백업할 때마다 / `none` = 안 함 (3.3.4) |
| `asv_desktop` | 켜짐 | 세이브 자동 백업 – 이 PC에 메시지 표시 (3.3.4) |
| `asv_phone` | 켜짐 | 세이브 자동 백업 – 휴대폰에 메시지 표시 (3.3.4) |
| `lv_on` | 꺼짐 | Steam 레벨 – 내 레벨을 정기적으로 확인 (3.3.5) |
| `lv_hours` | 12 | Steam 레벨 – 확인 간격(시간) [1–168] (3.3.5) |
| `lv_goal` | `next` | Steam 레벨 – 목표: `next` = 다음 레벨 / `ten` = 다음 10단위 레벨(새 진열장) / `own` = 직접 정한 레벨 (3.3.5) |
| `lv_own` | 100 | Steam 레벨 – 내 목표 레벨 [1–5000] (3.3.5) |
| `lv_badge` | 5 | Steam 레벨 – 배지를 이 레벨까지 만들기 [1–5] (3.3.5) |
| `lv_foil` | 꺼짐 | Steam 레벨 – 은박 배지도 포함(비쌈) (3.3.5) |
| `lv_skip_drops` | 켜짐 | Steam 레벨 – 아직 카드가 무료로 나오는 게임 제외 (3.3.5) |
| `lv_step` | 0 | Steam 레벨 – 배지 레벨 하나에 최대 금액(0 = 제한 없음) [0–1000] (3.3.5) |
| `lv_budget` | 0 | Steam 레벨 – 전체 최대 금액(0 = 제한 없음) [0–100000] (3.3.5) |
| `lv_sets` | 10 | Steam 레벨 – 한 번에 계산할 세트 수 [1–200] (3.3.5) |
| `lv_tell` | `up` | Steam 레벨 – 알림: `up` = 레벨이 오를 때마다 / `goal` = 내 목표에 도달했을 때만 / `none` = 안 함 (3.3.5) |
| `lv_desktop` | 켜짐 | Steam 레벨 – 이 PC에 메시지 표시 (3.3.5) |
| `lv_phone` | 켜짐 | Steam 레벨 – 휴대폰에 메시지 표시 (3.3.5) |
| `sc_on` | 꺼짐 | Steam 점검 – Steam을 정기적으로 점검 (3.3.7) |
| `sc_tell` | `changed` | Steam 점검 – 알릴 내용: `changed` = Steam이 무언가를 바꿨을 때만 / `all` = 로그인 만료, 잘못된 키, 장애일 때도 / `none` = 안 함 (3.3.7) |
| `sc_hours` | 24 | Steam 점검 – 확인 간격(시간) [1–336] (3.3.7) |
| `sc_sure` | 2 | Steam 점검 – 연속 몇 번 뒤에 알릴지 [1–5] (3.3.7) |
| `sc_well` | 켜짐 | Steam 점검 – 다시 될 때도 알림 (3.3.7) |
| `sc_pause` | 1 | Steam 점검 – 질문 사이 간격(초) [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Steam 점검 – 느린 답으로 볼 시간(초, 0 = 안 함) [0–60] (3.3.7) |
| `sc_probes` | `all` | Steam 점검 – Steam에 물을 것: `price` = 상점 가격 / `dlcs` = 게임의 DLC (3.4.9) / `details` = 게임 세부 정보 / `page` = 게임 상점 페이지 / `search` = 무료 게임 검색 / `tags` = 태그 이름 / `rare` = 도전 과제 희귀도 / `sets` = 도전 과제 목록과 세트 / `news` = 게임 소식 / `players` = 게임을 하는 인원 (3.5.2) / `mods` = 창작마당 모드 버전 (3.5.9) / `servers` = Steam 서버 목록 / `market` = 장터 가격 / `library` = 내 게임과 시간 / `counts` = 게임별 내 도전 과제 / `trophies` = 내 도전 과제의 희귀도 (3.4.3) / `level` = 내 레벨과 배지 / `profile` = 내 프로필 / `wishes` = 내 찜 목록 / `friends` = 내 친구 목록 / `owned` = 내 계정이 가진 것 / `licences` = 내 라이선스 / `history` = 내 구매 내역 / `cloud` = Steam 클라우드의 파일 (3.5.3) / `badges` = 내 배지 페이지와 카드 / `inventory` = 내 보관함 / `wallet` = 지갑의 통화와 수수료 / `listings` = 장터에 올린 내 물건 / `boosters` = 부스터 팩 제작 페이지 / `family` = 내 Steam 가족 / `devices` = Steam에 로그인한 기기 (3.3.7) |
| `sc_desktop` | 켜짐 | Steam 점검 – 이 PC에 메시지 표시 (3.3.7) |
| `sc_phone` | 켜짐 | Steam 점검 – 휴대폰에 메시지 표시 (3.3.7) |
| `ssg_on` | 꺼짐 | 스크린샷 자동 복사 – 새 스크린샷을 알아서 복사 (3.3.8) |
| `ssg_dir` | `""` | 스크린샷 자동 복사 – 복사본 폴더. 비워 두면 사진 폴더의 “Steam-Screenshots”입니다. Proton Drive나 OneDrive처럼 클라우드가 동기화하는 폴더를 고르면 사진이 저절로 그곳에도 올라갑니다. (3.3.8) |
| `ssg_layout` | `game` | 스크린샷 자동 복사 – 복사본 정리 방식: `game` = 게임마다 폴더 하나 / `game_year` = 게임, 그 안에 연도 / `year_game` = 연도, 그 안에 게임 / `month` = 월마다 폴더 하나 / `flat` = 모두 한 폴더에 (3.3.8) |
| `ssg_scope` | `all` | 스크린샷 자동 복사 – 대상 게임: `all` = 내가 플레이하는 모든 게임 / `only` = 목록에 있는 게임만 / `except` = 목록에 있는 게임 제외 (3.3.8) |
| `ssg_games` | `[]` | 스크린샷 자동 복사 – 게임 목록 (AppID) (3.3.8) |
| `ssg_play` | 켜짐 | 스크린샷 자동 복사 – 게임을 끝내면 확인 (3.3.8) |
| `ssg_wait` | 10 | 스크린샷 자동 복사 – 게임 종료 후 대기 시간(초) [5–600] (3.3.8) |
| `ssg_every` | 60 | 스크린샷 자동 복사 – … 분마다도 확인 (0 = 안 함) [0–1440] (3.3.8) |
| `ssg_start` | 켜짐 | 스크린샷 자동 복사 – 프로그램을 시작한 뒤에도 확인 (3.3.8) |
| `ssg_past` | 켜짐 | 스크린샷 자동 복사 – 이전 사진도 복사 (3.3.8) |
| `ssg_readable` | 켜짐 | 스크린샷 자동 복사 – 게임과 날짜로 파일 이름 지정 (3.3.8) |
| `ssg_hidden` | 꺼짐 | 스크린샷 자동 복사 – 숨긴 게임의 사진도 복사 (3.3.8) |
| `ssg_accounts` | 꺼짐 | 스크린샷 자동 복사 – 이 PC의 모든 Steam 계정 사진 (3.3.8) |
| `ssg_free_mb` | 1000 | 스크린샷 자동 복사 – 드라이브에 최소 … MB 비워 두기 (0 = 확인 안 함) [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | 스크린샷 자동 복사 – 복사된 스크린샷 알림: `trouble` = 문제가 있을 때만 / `all` = 무언가 복사될 때마다 / `none` = 안 함 (3.3.8) |
| `ssg_desktop` | 켜짐 | 스크린샷 자동 복사 – 이 PC에 메시지 표시 (3.3.8) |
| `ssg_phone` | 켜짐 | 스크린샷 자동 복사 – 휴대폰에 메시지 표시 (3.3.8) |
| `room_on` | 꺼짐 | 가득 찬 드라이브 공간 확보 – 드라이브를 지켜보다가 거의 차면 알리기 (3.4.0) |
| `room_mode` | `gb` | 가득 찬 드라이브 공간 확보 – 드라이브가 거의 찼다고 보는 기준: `gb` = 지정한 GB 미만 / `percent` = 드라이브의 일정 비율 미만 (3.4.0) |
| `room_gb` | 50 | 가득 찬 드라이브 공간 확보 – 여유 공간이 … GB 미만이면 알리기 [1–100000] (3.4.0) |
| `room_percent` | 10 | 가득 찬 드라이브 공간 확보 – 여유 공간이 … % 미만이면 알리기 [1–90] (3.4.0) |
| `room_goal` | 100 | 가득 찬 드라이브 공간 확보 – 최종 여유 공간 목표(GB) [1–100000]. 이 목표에 필요한 만큼의 게임만 표시합니다. 작은 드라이브에서는 최대 90 %까지만 요구합니다. (3.4.0) |
| `room_order` | `mix` | 가득 찬 드라이브 공간 확보 – 먼저 제안할 게임: `mix` = 크고 오래 안 한 게임 / `old` = 가장 오래 안 한 게임 / `size` = 가장 큰 게임 / `hours` = 직접 플레이한 시간이 가장 적은 게임 (3.4.0) |
| `room_real` | 켜짐 | 가득 찬 드라이브 공간 확보 – 내 방치 시간을 먼저 빼기. 이 프로그램이 기록한 실행만 뺄 수 있습니다. 끄면 어제 방치한 게임이 어제 플레이한 것으로 계산됩니다. (3.4.0) |
| `room_rest` | 90 | 가득 찬 드라이브 공간 확보 – 최근 … 일 안에 실제로 한 게임은 유지 (0 = 상관없음) [0–3650] (3.4.0) |
| `room_fresh` | 14 | 가득 찬 드라이브 공간 확보 – 안 해 본 게임은 설치나 업데이트 후 … 일 동안 유지 [0–365] (3.4.0) |
| `room_hours` | 0 | 가득 찬 드라이브 공간 확보 – 직접 … 시간 이상 한 게임은 유지 (0 = 상관없음) [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | 가득 찬 드라이브 공간 확보 – … MB 미만 게임은 제안하지 않기 [0–1000000] (3.4.0) |
| `room_leftovers` | 켜짐 | 가득 찬 드라이브 공간 확보 – Steam이 남긴 파일을 먼저 계산. 더 이상 설치되지 않은 게임의 셰이더 캐시, 창작마당 파일, 다운로드입니다. 잔여 파일 탭에서 휴지통으로 보내면 지울 게임이 줄어듭니다. (3.4.0) |
| `room_never` | `[]` | 가득 찬 드라이브 공간 확보 – 이 게임은 절대 제안하지 않기. 쉼표로 구분한 AppID입니다. 창의 목록과 휴대폰 앱에도 버튼이 있습니다. (3.4.0) |
| `room_skip` | `""` | 가득 찬 드라이브 공간 확보 – 이 드라이브는 제외. 예: D: 또는 /media/games. 여러 개는 세미콜론으로 구분합니다. (3.4.0) |
| `room_every` | 60 | 가득 찬 드라이브 공간 확보 – … 분마다 확인 [5–1440] (3.4.0) |
| `room_again` | 7 | 가득 찬 드라이브 공간 확보 – … 일 후 다시 알림 (0 = 한 번만) [0–365] (3.4.0) |
| `room_desktop` | 켜짐 | 가득 찬 드라이브 공간 확보 – 이 PC에 메시지 표시 (3.4.0) |
| `room_phone` | 켜짐 | 가득 찬 드라이브 공간 확보 – 휴대폰에 메시지 표시 (3.4.0) |
| `diary_on` | 켜짐 | 플레이 일기 – 일기 쓰기 (3.4.1) |
| `diary_min` | 3 | 플레이 일기 – 이보다 짧은 세션은 세지 않음(분) [0–120] (3.4.1) |
| `diary_gap` | 10 | 플레이 일기 – …분 이하의 휴식은 같은 세션 [0–240]. 재시작이나 충돌을 위한 설정입니다. 휴식 자체는 세지 않습니다. (3.4.1) |
| `diary_break` | 0 | 플레이 일기 – …분 후 휴식 알림(0 = 안 함) [0–1440] (3.4.1) |
| `diary_limit` | 0 | 플레이 일기 – 하루에 …분 플레이하면 알림(0 = 안 함) [0–1440] (3.4.1) |
| `diary_report` | `none` | 플레이 일기 – 요약 보내기: `none` = 안 함 / `week` = 매주 월요일 / `month` = 매월 1일 (3.4.1) |
| `diary_max` | 24 | 플레이 일기 – 이보다 긴 세션은 세지 않음(시간) [0–168]. 누군가 게임 끄는 것을 잊은 경우입니다. 0 = 모든 세션을 셉니다. (3.4.1) |
| `diary_day` | 0 | 플레이 일기 – 하루의 시작 시각(…시) [0–12]. 5로 하면 새벽 4시까지 논 밤은 전날 저녁에 속합니다. (3.4.1) |
| `diary_never` | `[]` | 플레이 일기 – 일기에 쓰지 않을 게임. 쉼표로 구분한 AppID: 예를 들어 하루 종일 켜 두는 Steam 프로그램. (3.4.1) |
| `diary_keep` | 0 | 플레이 일기 – …일 후 세션 잊기 [0–36500]. 0 = 영원히 보관. 잊은 것은 되돌릴 수 없습니다. (3.4.1) |
| `diary_break_again` | 30 | 플레이 일기 – … 이후 …분마다 다시(0 = 한 번만) [0–1440] (3.4.1) |
| `diary_hour` | 9 | 플레이 일기 – 요약은 …시 이후 [0–23] (3.4.1) |
| `diary_desktop` | 켜짐 | 플레이 일기 – 이 PC에 메시지 표시 (3.4.1) |
| `diary_phone` | 켜짐 | 플레이 일기 – 휴대폰에 메시지 표시 (3.4.1) |
| `trophy_own` | 꺼짐 | 트로피 진열장 – 이 프로그램의 도움이 없던 게임만. 도전 과제 모드가 실행된 적이 있거나 완료한 게임을 프로그램이 기억하는 범위에서 제외합니다. (3.4.3) |
| `trophy_on` | 꺼짐 | 트로피 진열장 – 새 과제를 자동으로 찾기 (3.4.3) |
| `trophy_hours` | 24 | 트로피 진열장 – …시간마다 확인 [1–336] (3.4.3) |
| `trophy_tell` | `none` | 트로피 진열장 – 희귀한 과제가 생기면 알리기: `none` = 알리지 않음 / `own` = 이 프로그램의 도움이 없던 게임만 / `all` = 모든 게임 (3.4.3) |
| `trophy_rare` | 5 | 트로피 진열장 – 알릴 희귀도: 플레이어의 … %까지 [0.1–50] (3.4.3) |
| `trophy_secret` | 켜짐 | 트로피 진열장 – 숨겨진 과제의 설명 보기 (3.4.3) |
| `trophy_zero` | 켜짐 | 트로피 진열장 – 0.0 %인 과제도 세기. 과제가 막 추가되었거나 수치가 잘못되었을 때도 Steam은 0.0 %로 표시합니다. (3.4.3) |
| `trophy_per_game` | 0 | 트로피 진열장 – 목록에 게임당 최대 …개 [0–50]. 0 = 게임마다 가장 희귀한 50개. 합계는 항상 전부 셉니다. (3.4.3) |
| `trophy_most` | 0 | 트로피 진열장 – 과제가 …개보다 많은 게임 제외 [0–10000]. 0 = 제한 없음. 거저 수천 개를 주는 게임도 있습니다. (3.4.3) |
| `trophy_skip` | `[]` | 트로피 진열장 – 제외할 게임. 쉼표로 구분한 AppID. 목록과 합계 모두에서 빠집니다. (3.4.3) |
| `trophy_days` | 30 | 트로피 진열장 – …일 뒤 비율 다시 읽기 [1–365]. 그 사이에는 새 과제가 있는 게임만 묻습니다. 라이브러리가 크면 기다리는 시간이 크게 줄어듭니다. (3.4.3) |
| `trophy_batch` | 50 | 트로피 진열장 – Steam에 한 번에 묻는 게임 수 [5–100] (3.4.3) |
| `trophy_pause` | 1 | 트로피 진열장 – 질문 사이 간격(초) [0.5–30] (3.4.3) |
| `trophy_desktop` | 켜짐 | 트로피 진열장 – 이 PC에 메시지 표시 (3.4.3) |
| `trophy_phone` | 켜짐 | 트로피 진열장 – 휴대폰에 메시지 표시 (3.4.3) |
| `pile_on` | 켜짐 | 쌓아 둔 게임 더미 – 더미 지켜보기. 하루에 몇 번 확인하고, 그래프와 알림을 위해 하루에 한 번 더미의 높이를 기록합니다. Steam에는 아무것도 묻지 않습니다. (3.4.4) |
| `pile_touch` | 15 | 쌓아 둔 게임 더미 – 실제 플레이가 …분 미만 = 손대지 않음 [0–600] (3.4.4) |
| `pile_rest` | 60 | 쌓아 둔 게임 더미 – …일 동안 플레이하지 않으면 멈춘 게임 [1–3650] (3.4.4) |
| `pile_time` | `main` | 쌓아 둔 게임 더미 – 기준으로 삼을 클리어 시간: `main` = 스토리(권장) / `extra` = 스토리 + 부가 콘텐츠 / `full` = 전부(100 %). 없으면 가장 가까운 다른 시간을 씁니다. 직접 입력한 시간이 항상 우선합니다. (3.4.4) |
| `pile_done` | 100 | 쌓아 둔 게임 더미 – 클리어 시간의 … %부터 끝낸 게임 [10–500]. 엔딩을 봤는지는 Steam이 알려 주지 않으므로 시간으로 판단합니다. 틀린 게임은 목록에서 직접 설정하세요. (3.4.4) |
| `pile_full` | 켜짐 | 쌓아 둔 게임 더미 – 모든 도전 과제 = 마스터. 직접 달성한 경우에만 해당합니다. 이 프로그램이 도전 과제를 달성한 게임과 한 번도 플레이하지 않은 게임은 제외됩니다. (3.4.4) |
| `pile_guess` | 0 | 쌓아 둔 게임 더미 – 시간을 모르는 게임: …시간으로 가정 (0 = 비워 두기) [0–1000]. 남은 시간과 '끝냄' 판단에 쓰입니다. 이런 시간에는 ~ 표시가 붙습니다. (3.4.4) |
| `pile_igdb` | 켜짐 | 쌓아 둔 게임 더미 – 없는 시간을 IGDB에 묻기. 직접 받은 무료 IGDB 키가 있을 때만 가능하며, 라이브러리의 클리어 시간과 같은 키입니다. 없으면 저장된 시간과 직접 입력한 시간만 씁니다. (3.4.4) |
| `pile_going` | 켜짐 | 쌓아 둔 게임 더미 – 지금 플레이 중인 게임도 더미에 포함 (3.4.4) |
| `pile_free` | 꺼짐 | 쌓아 둔 게임 더미 – 무료 게임 포함 (3.4.4) |
| `pile_family` | 꺼짐 | 쌓아 둔 게임 더미 – Steam 가족에게 빌린 게임 포함 (3.4.4) |
| `pile_never` | `[]` | 쌓아 둔 게임 더미 – 더미에 넣지 않을 게임. 쉼표로 구분한 AppID: 예를 들어 벤치마크와 도구. (3.4.4) |
| `pile_order` | `near` | 쌓아 둔 게임 더미 – 다음에 끝낼 게임: `near` = 가장 많이 진행한 게임부터 / `short` = 가장 빨리 끝나는 게임부터 / `old` = 가장 오래 기다린 게임부터 / `long` = 가장 오래 걸리는 게임부터 (3.4.4) |
| `pile_next_max` | 0 | 쌓아 둔 게임 더미 – 남은 시간이 …시간 이하인 게임만 추천 (0 = 모두) [0–10000] (3.4.4) |
| `pile_pace` | 0 | 쌓아 둔 게임 더미 – 일주일에 …시간 플레이 (0 = 계산) [0–168]. 플레이 일기로 계산하며, 일기가 아직 짧으면 Steam의 최근 2주를 씁니다. 방치는 플레이가 아닙니다. (3.4.4) |
| `pile_pace_days` | 30 | 쌓아 둔 게임 더미 – 최근 …일로 계산 [7–365] (3.4.4) |
| `pile_cheer` | 꺼짐 | 쌓아 둔 게임 더미 – 게임을 끝내면 알리기 (3.4.4) |
| `pile_report` | `none` | 쌓아 둔 게임 더미 – 요약 보내기: `none` = 안 함 / `week` = 매주 월요일 / `month` = 매월 1일 (3.4.4) |
| `pile_hour` | 9 | 쌓아 둔 게임 더미 – 요약은 …시 이후 [0–23] (3.4.4) |
| `pile_desktop` | 켜짐 | 쌓아 둔 게임 더미 – 이 PC에 메시지 표시 (3.4.4) |
| `pile_phone` | 켜짐 | 쌓아 둔 게임 더미 – 휴대폰에 메시지 표시 (3.4.4) |
| `gone_on` | 켜짐 | 더 이상 판매되지 않음 – 상점을 자동으로 지켜보기. 이렇게 해야만 게임이 사라진 날을 알 수 있습니다. 게임 200개당 Steam에 한 번 묻고, 키나 로그인은 필요 없습니다. (3.4.7) |
| `gone_tell` | `none` | 더 이상 판매되지 않음 – 알림 보내기: `none` = 안 함 / `gone` = 게임이 사라질 때 / `both` = 사라지거나 돌아올 때 (3.4.7) |
| `gone_order` | `newest` | 더 이상 판매되지 않음 – 목록 순서: `newest` = 최근에 사라진 순 / `name` = 이름순 / `hours` = 많이 한 순 (3.4.7) |
| `gone_wishes` | 꺼짐 | 더 이상 판매되지 않음 – 찜 목록도 지켜보기. 여기서 사라진 게임은 Steam에서 더 이상 살 수 없습니다. 목록에 하트로 표시됩니다. (3.4.7) |
| `gone_elsewhere` | 켜짐 | 더 이상 판매되지 않음 – 다른 나라에서 아직 파는지 확인. 없어진 게임을 미국 상점(미국에서는 영국 상점)에 물어봅니다. 그곳에서 팔면 "내 나라에서는 안 팖"으로 표시됩니다. 나라는 찜 목록에 설정된 것입니다. (3.4.7) |
| `gone_apps` / `gone_tools` | 꺼짐 / 꺼짐 | 더 이상 판매되지 않음 – 프로그램도 포함 / 도구도 포함 (4.0.6) |
| `gone_demos` | 꺼짐 | 더 이상 판매되지 않음 – 데모와 테스트 버전도 포함. 따로 판매된 적이 없는 것들입니다. 상점 페이지가 없어지면 "Playtest"나 "Demo" 같은 이름으로만 알 수 있습니다. (4.0.6) |
| `gone_family` | 꺼짐 | 더 이상 판매되지 않음 – Steam 가족에게 빌린 게임 포함 (3.4.7) |
| `gone_sure` | 12 | 더 이상 판매되지 않음 – … 시간 뒤 다시 확인한 후에 인정 [0–72]. Steam 상점은 가끔 상태가 좋지 않습니다. 0 = 첫 확인으로 인정합니다. (3.4.7) |
| `gone_hours` | 24 | 더 이상 판매되지 않음 – …시간마다 확인 [6–336] (3.4.7) |
| `gone_batch` | 200 | 더 이상 판매되지 않음 – Steam에 한 번에 묻는 게임 수 [20–200] (3.4.7) |
| `gone_pause` | 2 | 더 이상 판매되지 않음 – 질문 사이 간격(초) [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | 더 이상 판매되지 않음 – 제외할 게임. 쉼표로 구분한 AppID. 목록과 합계 모두에서 빠집니다. (3.4.7) |
| `gone_desktop` | 켜짐 | 더 이상 판매되지 않음 – 이 PC에 메시지 표시 (3.4.7) |
| `gone_phone` | 켜짐 | 더 이상 판매되지 않음 – 휴대폰에 메시지 표시 (3.4.7) |
| `addon_on` | 켜짐 | 내 게임의 DLC – 가격을 자동으로 최신 상태로 유지. 게임 200개, DLC 200개마다 Steam에 한 번 묻습니다. 키나 로그인은 필요 없습니다. (3.4.9) |
| `addon_tell` | `none` | 내 게임의 DLC – 알림 보내기: `none` = 안 함 / `sale` = 없는 DLC가 할인할 때 / `new` = 새 DLC가 나올 때 / `both` = 둘 다 (3.4.9) |
| `addon_cut` | 50 | 내 게임의 DLC – 이 할인율(%)부터 [1–100] (3.4.9) |
| `addon_max` | 0 | 내 게임의 DLC – 이 가격까지만 (0 = 상관없음) [0–1000]. 내 상점의 통화 기준입니다. 알림에만 적용되고 목록에는 항상 모두 표시됩니다. (3.4.9) |
| `addon_order` | `cut` | 내 게임의 DLC – 목록 순서: `cut` = 할인율 높은 순 / `price` = 저렴한 순 / `name` = 이름순 / `game` = 게임별 / `newest` = 최신 출시 순 (3.4.9) |
| `addon_games_order` | `near` | 내 게임의 DLC – 게임 순서: `near` = 적게 빠진 순 / `cost` = 완성 비용이 적은 순 / `name` = 이름순 / `hours` = 많이 한 순 (3.4.9) |
| `addon_music` | 켜짐 | 내 게임의 DLC – 사운드트랙 포함 (3.4.9) |
| `addon_soon` | 꺼짐 | 내 게임의 DLC – 발표된 DLC도 표시 (3.4.9) |
| `addon_off` | 꺼짐 | 내 게임의 DLC – 살 수 없는 DLC도 표시. 빠진 것으로 세지 않습니다. 그러면 아무도 게임을 완성할 수 없기 때문입니다. (3.4.9) |
| `addon_family` | 꺼짐 | 내 게임의 DLC – Steam 가족에게 빌린 게임 포함 (3.4.9) |
| `addon_played` | 0 | 내 게임의 DLC – 플레이 시간이 이만큼 이상인 게임만(시간) [0–10000] (3.4.9) |
| `addon_hours` | 24 | 내 게임의 DLC – …시간마다 확인 [6–336] (3.4.9) |
| `addon_days` | 7 | 내 게임의 DLC – 새 DLC 찾기 간격(일) [1–90] (3.4.9) |
| `addon_batch` | 200 | 내 게임의 DLC – Steam에 한 번에 묻는 게임 수 [20–200] (3.4.9) |
| `addon_pause` | 2 | 내 게임의 DLC – 질문 사이 간격(초) [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | 내 게임의 DLC – 제외할 게임. 게임이나 개별 DLC의 AppID를 쉼표로 구분합니다. 목록과 합계에서 모두 제외됩니다. (3.4.9) |
| `addon_desktop` | 켜짐 | 내 게임의 DLC – 이 PC에 메시지 표시 (3.4.9) |
| `addon_phone` | 켜짐 | 내 게임의 DLC – 휴대폰에 메시지 표시 (3.4.9) |
| `lo_on` | 켜짐 | 시작 옵션 – 자동으로 확인. 이 PC의 파일 하나만 읽습니다. Steam에는 아무것도 묻지 않습니다. (3.5.0) |
| `lo_auto` | 켜짐 | 시작 옵션 – Steam이 닫히는 대로 변경 내용 쓰기. 끄면 ‘지금 쓰기’를 누를 때까지 기다립니다. 이 때문에 Steam을 종료하는 일은 없습니다. (3.5.0) |
| `lo_notice` | 켜짐 | 시작 옵션 – 이 프로그램 밖에서 바뀐 내용 기록. 끄면 Steam이 잊어버린 것을 되찾을 수 없습니다. (3.5.0) |
| `lo_order` | `name` | 시작 옵션 – 목록 순서: `name` = 이름순 / `hours` = 많이 한 순 / `changed` = 최근 변경 순 (3.5.0) |
| `lo_minutes` | 60 | 시작 옵션 – …분마다 확인 [5–1440] (3.5.0) |
| `lo_wait` | 10 | 시작 옵션 – Steam이 닫힌 뒤 …초 기다리기 [0–120] (3.5.0) |
| `lo_hints` | 켜짐 | 시작 옵션 – 실수처럼 보이는 것 알려 주기. 닫히지 않은 따옴표, 두 번 쓴 단어, 빠진 %command%. 힌트일 뿐입니다. 게임이 무엇을 이해하는지는 게임만 압니다. (3.5.0) |
| `lo_tools` | 꺼짐 | 시작 옵션 – 라이브러리에 없는 것도 포함. 환불한 게임과 도구는 시작 옵션을 남겨 두는 일이 많습니다. Steam은 여기서 번호만 알려 줍니다. (3.5.0) |
| `lo_keep` | 365 | 시작 옵션 – 변경 내용을 …일 보관 (0 = 계속) [0–3650] (3.5.0) |
| `lo_backups` | 10 | 시작 옵션 – Steam 파일의 사본 수 [1–50]. 쓸 때마다 먼저 하나를 만듭니다. 수를 넘으면 가장 오래된 것을 지웁니다. (3.5.0) |
| `lo_desktop` | 켜짐 | 시작 옵션 – 이 PC에 메시지 표시 (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | 시작 옵션 – 서식으로 저장 (3.5.0) |
| `players_on` | 켜짐 | 플레이어 수 – 자동으로 확인. Steam은 한 번에 게임 하나에 대해서만 답합니다. 그래서 큰 라이브러리는 키나 로그인 없이 하루에 걸쳐 조금씩 나누어 묻습니다. (3.5.2) |
| `players_hours` | 24 | 플레이어 수 – …시간마다 확인 [3–336] (3.5.2) |
| `players_tell` | `none` | 플레이어 수 – 알림 보내기: `none` = 안 함 / `wake` = 게임이 깨어날 때 / `fall` = 게임이 잠들 때 / `both` = 둘 다 (3.5.2) |
| `players_order` | `most` | 플레이어 수 – 목록 순서: `most` = 플레이어 많은 순 / `least` = 플레이어 적은 순 / `change` = 차이 큰 순 / `name` = 이름순 / `hours` = 많이 한 순 (3.5.2) |
| `players_tiny` | 20 | 플레이어 수 – 거의 없음: … 명 미만 [2–1000] (3.5.2) |
| `players_big` | 10000 | 플레이어 수 – 북적임: … 명부터 [100–1000000] (3.5.2) |
| `players_rise` | 200 | 플레이어 수 – 깨어남: 평소보다 최소 … % 많음 [20–5000] (3.5.2) |
| `players_fall` | 70 | 플레이어 수 – 잠듦: 평소보다 최소 … % 적음 [20–95] (3.5.2) |
| `players_least` | 50 | 플레이어 수 – … 그리고 최소 이만큼의 인원 차이 [1–100000]. 그러지 않으면 한 명이 네 명이 되는 것도 300 %의 쇄도가 됩니다. (3.5.2) |
| `players_days` | 14 | 플레이어 수 – 평소 = 최근 …일의 중간값 [3–60]. 프로그램이 게임의 평소 인원을 말하려면 먼저 3일 치 기록이 필요합니다. (3.5.2) |
| `players_sure` | 3 | 플레이어 수 – …시간 뒤에도 그대로여야 인정 [0–72]. 새벽 4시에는 모든 게임이 조용합니다. 0 = 첫 확인부터 인정. (3.5.2) |
| `players_played` | 꺼짐 | 플레이어 수 – 내가 해 본 게임만 (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | 꺼짐 / 꺼짐 / 꺼짐 | 플레이어 수 – 프로그램도 포함 / 도구도 포함 / 데모도 포함 (4.0.6) |
| `players_family` | 켜짐 | 플레이어 수 – Steam 가족에게 빌린 게임 포함 (3.5.2) |
| `players_skip` | `[]` | 플레이어 수 – 제외할 게임. 쉼표로 구분한 AppID. 목록과 합계 모두에서 빠집니다. (3.5.2) |
| `players_batch` | 200 | 플레이어 수 – 한 번에 확인할 게임 수 [20–2000]. 자동 확인은 이만큼의 게임을 묻고, 나머지는 15분 뒤에 이어집니다. 버튼은 모든 게임을 묻습니다. (3.5.2) |
| `players_pause` | 1.5 | 플레이어 수 – 질문 사이 간격(초) [0.5–30] (3.5.2) |
| `players_keep` | 60 | 플레이어 수 – 일별 인원을 …일 동안 보관 [7–365] (3.5.2) |
| `players_desktop` | 켜짐 | 플레이어 수 – 이 PC에 메시지 표시 (3.5.2) |
| `players_phone` | 켜짐 | 플레이어 수 – 휴대폰에 메시지 표시 (3.5.2) |
| `cl_on` | 켜짐 | Steam 클라우드의 저장 데이터 – 목록을 최신으로 유지. 무료 패키지의 웹 로그인이 필요하며 매번 Steam에 한 번만 묻습니다. (3.5.3) |
| `cl_days` | 3 | Steam 클라우드의 저장 데이터 – …일마다 확인 [1–90] (3.5.3) |
| `cl_copy` | 꺼짐 | Steam 클라우드의 저장 데이터 – 새 파일과 바뀐 파일을 알아서 복사. 처음에는 시간이 걸릴 수 있습니다. 게임마다 질문 한 번, 파일마다 다운로드 한 번이 필요합니다. (3.5.3) |
| `cl_dir` | `""` | Steam 클라우드의 저장 데이터 – 복사본 폴더. 비우면 문서 폴더의 “Steam-Cloud”입니다. 게임마다 폴더가 따로 생깁니다. (3.5.3) |
| `cl_scope` | `all` | Steam 클라우드의 저장 데이터 – 대상 게임: `all` = 클라우드에 파일이 있는 모든 게임 / `only` = 목록에 있는 게임만 / `except` = 목록에 있는 게임 제외 / `absent` = 이 PC에 설치되지 않은 게임만 (3.5.3) |
| `cl_games` | `[]` | Steam 클라우드의 저장 데이터 – 게임 목록 (AppID). 쉼표로 구분한 숫자, 예: 620, 440. AppID는 상점 페이지 주소에 있습니다. (3.5.3) |
| `cl_hidden` | 꺼짐 | Steam 클라우드의 저장 데이터 – 숨긴 게임의 파일도 복사. 그러면 게임 이름이 폴더에 적혀 누구나 볼 수 있습니다. (3.5.3) |
| `cl_keep` | 3 | Steam 클라우드의 저장 데이터 – 파일마다 보관할 이전 버전 수 [0–50]. 게임 폴더의 “_old”에 있습니다. 0 = 새 버전이 이전 버전을 대체합니다. (3.5.3) |
| `cl_recheck` | 14 | Steam 클라우드의 저장 데이터 – …일 뒤 각 게임을 다시 확인 [1–365]. Steam 목록에는 개수와 반올림한 크기만 나옵니다. 커지지 않고 바뀐 파일도 이렇게 찾습니다. (3.5.3) |
| `cl_file_mb` | 500 | Steam 클라우드의 저장 데이터 – … MB보다 큰 파일은 제외 [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Steam 클라우드의 저장 데이터 – 드라이브에 최소 … MB 비워 두기 (0 = 확인 안 함) [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Steam 클라우드의 저장 데이터 – 질문 사이 간격(초) [0.5–30] (3.5.3) |
| `cl_order` | `size` | Steam 클라우드의 저장 데이터 – 목록 순서: `size` = 큰 것부터 / `name` = 이름순 / `files` = 파일이 많은 것부터 / `copied` = 최근에 복사한 것부터 (3.5.3) |
| `cl_tell` | `trouble` | Steam 클라우드의 저장 데이터 – 복사한 파일에 대한 알림: `trouble` = 문제가 있을 때만 / `all` = 무언가 복사될 때마다 / `none` = 안 함 (3.5.3) |
| `cl_desktop` | 켜짐 | Steam 클라우드의 저장 데이터 – 이 PC에 메시지 표시 (3.5.3) |
| `cl_phone` | 켜짐 | Steam 클라우드의 저장 데이터 – 휴대폰에 메시지 표시 (3.5.3) |
| `jot_tell` | `none` | 게임 메모 – 알려 주기: `none` = 안 함 / `start` = 게임이 시작될 때 / `stop` = 게임이 끝날 때 / `both` = 둘 다. 게임이 시작되면 메모가 나타나고, 끝나면 어디까지 했는지 묻습니다. 이 프로그램이 켜 두는 게임은 제외됩니다. (3.5.5) |
| `jot_scale` | `stars` | 게임 메모 – 평점 방식: `stars` = 별 다섯 개(반 개 가능) / `ten` = 1~10 / `hundred` = 1~100 (3.5.5) |
| `jot_order` | `changed` | 게임 메모 – 목록 순서: `changed` = 최근 변경순 / `name` = 이름순 / `rating` = 평점 높은 순 / `hours` = 많이 한 순 (3.5.5) |
| `jot_pinned` | 꺼짐 | 게임 메모 – 고정한 게임만 알리기 (3.5.5) |
| `jot_known` | 꺼짐 | 게임 메모 – 끝날 때 이미 메모가 있는 게임만 묻기 (3.5.5) |
| `jot_after` | 10 | 게임 메모 – 이만큼(분) 플레이한 뒤에만 묻기 [0–600] (3.5.5) |
| `jot_again` | 60 | 게임 메모 – 같은 메모를 다시 보여 주기까지 최소 시간(분) [0–1440] (3.5.5) |
| `jot_show` | 300 | 게임 메모 – 알림에 표시할 메모 글자 수 [20–1000] (3.5.5) |
| `jot_never` | `[]` | 게임 메모 – 이 게임은 알리지 않기(쉼표로 구분한 AppID) (3.5.5) |
| `jot_desktop` | 켜짐 | 게임 메모 – 이 PC에 메시지 표시 (3.5.5) |
| `jot_phone` | 꺼짐 | 게임 메모 – 휴대폰에 메시지 표시. 알림에는 게임 이름과 메모가 있다는 사실만 나옵니다. 쓴 내용은 들어 있지 않습니다. (3.5.5) |
| `shops_on` | 꺼짐 | 다른 상점의 게임 – 목록을 자동으로 읽기. 알림에만 필요합니다. 꺼져 있으면 페이지를 열 때 파일을 읽습니다. (3.5.6) |
| `shops_hours` | 24 | 다른 상점의 게임 – …시간마다 확인 [1–336] (3.5.6) |
| `shops_tell` | `none` | 다른 상점의 게임 – 알림 보내기: `none` = 안 함 / `double` = 게임을 중복으로 가지고 있을 때 / `wish` = 찜한 게임을 다른 곳에 이미 가지고 있을 때 / `both` = 둘 다 (3.5.6) |
| `shops_order` | `name` | 다른 상점의 게임 – 목록 순서: `name` = 이름순 / `shop` = 상점순 / `hours` = 많이 한 순 (3.5.6) |
| `shops_epic` | 켜짐 | 다른 상점의 게임 – Epic Games Launcher. 설치된 게임과, 대개 Epic 라이브러리의 나머지도 압니다. (3.5.6) |
| `shops_galaxy` | 켜짐 | 다른 상점의 게임 – GOG Galaxy (3.5.6) |
| `shops_linked` | 켜짐 | 다른 상점의 게임 – GOG Galaxy에 연결된 것도. Galaxy에 Epic, Xbox, Ubisoft 등을 연결했다면 그 게임도 목록에 나옵니다. Steam은 제외됩니다. (3.5.6) |
| `shops_heroic` | 켜짐 | 다른 상점의 게임 – Heroic Games Launcher. Epic, GOG, Amazon을 압니다. Linux와 Mac에서도 됩니다. (3.5.6) |
| `shops_amazon` | 켜짐 | 다른 상점의 게임 – Amazon Games (3.5.6) |
| `shops_loose` | 켜짐 | 다른 상점의 게임 – 비교할 때 에디션 무시. 이름 뒤의 "Ultimate Edition"이나 "GOTY"는 세지 않습니다. 이런 일치에는 "아마"가 붙습니다. 리마스터는 별개의 게임으로 남습니다. (3.5.6) |
| `shops_family` | 꺼짐 | 다른 상점의 게임 – Steam 가족에게 빌린 게임 포함 (3.5.6) |
| `shops_wishes` | 켜짐 | 다른 상점의 게임 – 내 Steam 찜 목록과 비교. 이 프로그램이 마지막으로 읽은 찜 목록을 씁니다. 이를 위해 Steam에 묻지 않습니다. (3.5.6) |
| `shops_apart` | `[]` | 다른 상점의 게임 – 이 게임은 비교하지 않기. 우연히 이름만 같은 게임을 쉼표로 구분해 적습니다. 목록에서 오른쪽 클릭해도 됩니다. (3.5.6) |
| `shops_desktop` | 켜짐 | 다른 상점의 게임 – 이 PC에 메시지 표시 (3.5.6) |
| `shops_phone` | 켜짐 | 다른 상점의 게임 – 휴대폰에 메시지 표시 (3.5.6) |
| `comp_on` | 켜짐 | 게임과 함께 쓰는 프로그램 – 프로그램을 자동으로 시작하고 닫기. 끔: 더는 아무것도 시작하지 않습니다. 지금 열린 것은 게임 뒤에 닫힙니다. (3.5.8) |
| `comp_linger` | 15 | 게임과 함께 쓰는 프로그램 – 게임 뒤 대기(초) [0–600]. 이 시간 안에 게임이 튕기거나 다시 시작되면 프로그램은 열려 있습니다. (3.5.8) |
| `comp_grace` | 10 | 게임과 함께 쓰는 프로그램 – 닫힐 때까지 기다리는 시간(초) [1–120]. 그 뒤에는 닫히지 않은 것으로 봅니다. 강제 종료는 프로그램에서 그렇게 고른 경우에만 합니다. (3.5.8) |
| `comp_keep` | 100 | 게임과 함께 쓰는 프로그램 – 기록 항목 수(0 = 없음) [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | 게임과 함께 쓰는 프로그램 – 알림 보내기: `none` = 안 함 / `trouble` = 문제가 있을 때만 / `all` = 시작하고 닫을 때마다 (3.5.8) |
| `comp_never` | `[]` | 게임과 함께 쓰는 프로그램 – 프로그램을 시작하지 않는 게임(AppID, 쉼표로 구분) (3.5.8) |
| `comp_desktop` | 켜짐 | 게임과 함께 쓰는 프로그램 – 이 PC에 메시지 표시 (3.5.8) |
| `comp_phone` | 꺼짐 | 게임과 함께 쓰는 프로그램 – 휴대폰에 메시지 표시 (3.5.8) |
| `mods_on` | 켜짐 | 창작마당 모드 – 내 모드 지켜보기. 모드 100개당 Steam에 한 번 묻습니다. 키도 로그인도 필요 없습니다. (3.5.9) |
| `mods_hours` | 12 | 창작마당 모드 – …시간마다 확인 [1–336] (3.5.9) |
| `mods_fresh` | 14 | 창작마당 모드 – …일 동안 최근 업데이트로 표시 [1–365] (3.5.9) |
| `mods_sure` | 6 | 창작마당 모드 – 사라진 모드는 …시간 뒤에 알림 [0–72]. 그때까지 두 번째 확인에서도 같은 결과가 나와야 합니다. 작업하는 동안만 잠시 모드를 숨기는 제작자도 있습니다. (3.5.9) |
| `mods_skip` | `[]` | 창작마당 모드 – 이 게임들의 모드 제외. 쉼표로 구분한 숫자, 예: 620, 440. AppID는 상점 페이지 주소에 있습니다. (3.5.9) |
| `mods_copy` | 꺼짐 | 창작마당 모드 – 새 모드와 바뀐 모드를 저절로 복사. 모드 자체만큼의 공간이 더 필요합니다. 얼마인지는 목록에 나옵니다. (3.5.9) |
| `mods_dir` | `` | 창작마당 모드 – 복사본 폴더. 비우면 문서 폴더의 “Steam-Workshop”입니다. 그 안에 게임마다, 다시 모드마다 폴더가 생깁니다. (3.5.9) |
| `mods_scope` | `all` | 창작마당 모드 – 어떤 게임의 모드를 복사할지: `all` = 모드가 있는 모든 게임 / `only` = 목록에 있는 게임만 / `except` = 목록에 있는 게임 제외 (3.5.9) |
| `mods_games` | `[]` | 창작마당 모드 – 게임 목록 (AppID). 쉼표로 구분한 숫자, 예: 620, 440. AppID는 상점 페이지 주소에 있습니다. (3.5.9) |
| `mods_gone_only` | 꺼짐 | 창작마당 모드 – 사라진 모드만 복사. 공간이 많이 절약되지만, 프로그램이 알아채기 전에 Steam이 먼저 파일을 삭제할 수 있습니다. (3.5.9) |
| `mods_hidden` | 꺼짐 | 창작마당 모드 – 숨긴 게임의 모드도 복사. 그러면 게임 이름이 폴더에 적혀 누구나 볼 수 있습니다. (3.5.9) |
| `mods_keep` | 1 | 창작마당 모드 – 모드마다 보관할 이전 버전 수 [0–20]. 게임의 “_old” 폴더에 있습니다. 업데이트가 저장 데이터를 망가뜨렸을 때 돌아갈 길입니다. 0 = 새 버전이 이전 버전을 대체합니다. (3.5.9) |
| `mods_item_mb` | 5000 | 창작마당 모드 – …MB보다 큰 모드 제외 [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | 창작마당 모드 – 드라이브에 최소 … MB 비워 두기 (0 = 확인 안 함) [0–1000000] (3.5.9) |
| `mods_order` | `state` | 창작마당 모드 – 목록 순서: `state` = 주의가 필요한 것 먼저 / `changed` = 최근에 바뀐 것 먼저 / `name` = 이름순 / `game` = 게임순 / `size` = 큰 것부터 (3.5.9) |
| `mods_tell` | `none` | 창작마당 모드 – 모드 알림: `none` = 알리지 않음 / `gone` = 사라졌을 때만 / `update` = 업데이트만 / `both` = 둘 다 (3.5.9) |
| `mods_desktop` | 켜짐 | 창작마당 모드 – 이 PC에 메시지 표시 (3.5.9) |
| `mods_phone` | 켜짐 | 창작마당 모드 – 휴대폰에 메시지 표시 (3.5.9) |
| `dl_on` | 켜짐 | Steam 다운로드 – Steam 다운로드 지켜보기. Steam이 이 PC에 원래 기록하는 내용을 읽고, 완료된 것을 목록으로 남깁니다. Steam에 온라인으로 묻지 않습니다. (3.4.6) |
| `dl_yield` | 꺼짐 | Steam 다운로드 – 방치가 다운로드에 자리 비켜 주기. 방치 때문에 Steam이 다운로드를 붙잡고 있을 때만 해당합니다. 플레이 시간, 도전 과제, 트레이딩 카드가 다 받을 때까지 멈췄다가 저절로 계속됩니다. Steam에서 게임 중 다운로드를 허용하면 필요 없습니다. (3.4.6) |
| `dl_power` | `wait` | Steam 다운로드 – 다운로드와 PC 절전: `off` = 서로 상관없음 / `wait` = 다 받을 때까지 PC가 깨어 있음 (권장) / `alone` = … 다운로드만 있었어도 끝난 뒤 끌 수 있음. 끝난 뒤 무엇을 할지는 ‘PC 절전’에서 정합니다. 거기서 아무것도 고르지 않으면 PC는 깨어 있기만 합니다. 직접 일시 정지했거나 Steam이 나중으로 예약한 다운로드는 세지 않습니다. (3.4.6) |
| `dl_tell` | `none` | Steam 다운로드 – 끝나면 알리기: `none` = 안 함 / `each` = 게임마다 / `all` = 모두 끝나면 한 번 (3.4.6) |
| `dl_held` | 꺼짐 | Steam 다운로드 – Steam이 다운로드를 붙잡으면 알리기 (3.4.6) |
| `dl_unit` | `bytes` | Steam 다운로드 – 속도 단위: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Steam 다운로드 – … 분 동안 붙잡히면 대응 [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Steam 다운로드 – 최대 … 분 동안 비켜 주기 [5–1440]. 그 뒤 방치가 계속되고, 다른 다운로드가 있을 때만 다시 비켜 줍니다. 비켜 줘도 아무것도 받지 않으면 15분 뒤 계속됩니다. (3.4.6) |
| `dl_yield_from` | 0 | Steam 다운로드 – … 시부터만 비켜 주기 [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Steam 다운로드 – … … 시까지 [0–23]. 같은 시각을 두 번 넣으면 하루 종일입니다. (3.4.6) |
| `dl_every` | 15 | Steam 다운로드 – 남은 것이 있는 동안: … 초마다 확인 [5–600] (3.4.6) |
| `dl_calm` | 60 | Steam 다운로드 – 그 밖에는: … 초마다 확인 [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Steam 다운로드 – … MB 이상만 알리기 [0–1000000] (3.4.6) |
| `dl_tools` | 꺼짐 | Steam 다운로드 – Steam 자체 도구 포함 (Proton, 재배포 패키지) (3.4.6) |
| `dl_never` | `[]` | Steam 다운로드 – 이 게임 무시. 쉼표로 구분한 AppID. 표시하거나 알리지 않으며, 방치도 비켜 주지 않습니다. (3.4.6) |
| `dl_keep` | 365 | Steam 다운로드 – 목록을 … 일 동안 보관 (0 = 계속) [0–3650] (3.4.6) |
| `dl_desktop` | 켜짐 | Steam 다운로드 – 이 PC에 메시지 표시 (3.4.6) |
| `dl_phone` | 켜짐 | Steam 다운로드 – 휴대폰에 메시지 표시 (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | 세이브 파일 (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | 이 게임들의 세이브도 찾기(권장) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | 직접 Steam에 추가한 게임 (2.5.5) |
| `savegame_nonsteam_hidden` | true | Steam에서 숨긴 게임도 포함 (2.5.5) |
| `savegame_nonsteam_unknown` | true | 저장 위치를 몰라도 표시 (2.5.5) |
| `savegame_nonsteam_match` | folder | 데이터베이스에서 찾기 (2.5.5) |
| `savegame_nonsteam_steam_places` | false | Steam 버전 전용 위치도 확인 (2.5.5) |
| `savegame_nonsteam_folders` | [] | 다른 게임이 있는 폴더(;로 구분) (2.5.5) |
| `savegame_own_games` | [] | 직접 등록한 게임 (2.5.5) |
| `savegame_registry_machine` | true | 모든 사용자용 키도 포함(복원에는 관리자 권한 필요) (2.5.5) |
| `savegame_registry_mode` | merge | 복원할 때 (2.5.5) |
| `savegame_registry_max_kb` | 10240 | 안전 제한 – 게임당 최대 KB (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | 세이브 편집기 (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 세이브 (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | 알아보기 쉬운 세이브, 치트 메뉴와 모드 (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | 컬렉션 정리 |
| `collections_auto_rules` | [] | 컬렉션용 내 자동 규칙 (1.5.3) |
| `collections_min_size` | 2 | 기본 규칙의 최소 컬렉션 크기 (1.5.3) |
| `store_search_facts_limit` | 200 | 상점 검색에서 “클리어 시간과 ProtonDB 불러오기” 클릭 한 번에 조회하는 게임 수 (1.9.0) |
| `proton_cache_days` | 30 | ProtonDB에 같은 게임을 다시 물어볼 때까지의 일수 (1.9.0) |
| `proton_pause_ms` | 300 | ProtonDB에 보내는 두 질문 사이의 간격(밀리초) (1.9.0) |
| `bundles_auto` | 켜짐 | 목록이 오래되면 자동으로 업데이트 (2.1.1) |
| `bundles_cache_hours` | 24 | 오래됨 기준(시간) (2.1.1) |
| `bundles_full_days` | 14 | 모든 번호를 다시 훑는 간격(일) (2.1.1) |
| `bundles_pause_ms` | 500 | 질문 사이 간격(ms) (2.1.1) |
| `bundles_limit` | 5000 | 최대 표시 행 수(0 = 전부, 권장 5000) (2.1.1) |
| `bundles_double` | store | 두 번 클릭 (2.1.1) |
| `cart_max_items` | 50 | 클릭당 최대 (2.1.1) |
| `cart_batch` | 10 | 함께 보내는 수 (2.1.1) |
| `cart_pause_ms` | 1000 | 전송 사이 간격(ms) (2.1.1) |
| `cart_confirm` | 켜짐 | 먼저 오늘 가격의 목록 보기 (2.1.1) |
| `cart_warn_total` | 50 | 이 금액을 넘으면 한 번 더 묻기(€, 0 = 안 함) (2.1.1) |
| `cart_unmark` | 켜짐 | 그 뒤 표시 지우기 (2.1.1) |
| `cart_open` | browser | 그 뒤 (2.1.1) |
| `pkgs_on` | off | 전체 패키지 카탈로그 캐시하기 (2.1.9) |
| `pkgs_scope` | hidden | 범위 (2.1.9) |
| `pkgs_stream` | 켜짐 | 변경된 패키지를 Steam 변경 목록으로 새로 고침 (2.1.9) |
| `pkgs_minutes` | 5 | 변경 목록 확인 간격(분) (2.1.9) |
| `pkgs_full_days` | 30 | 전부 다시 훑는 간격(일) (2.1.9) |
| `pkgs_recent` | 100000 | 짧은 순회에서 확인할 최신 패키지 번호 수 (2.1.9) |
| `pkgs_pause_ms` | 500 | 질문 사이 간격(ms) (2.1.9) |
| `pkgs_single` | off | 패키지 검색에 게임이 하나뿐인 패키지도 표시 (2.1.9) |
| `mkt_on` | off | Steam 장터 전체를 캐시에 보관 (2.3.8) |
| `mkt_scope` | all | 불러올 것 (2.3.8) |
| `mkt_auto` | on | 자동 업데이트 (2.3.8) |
| `mkt_days` | 7 | 업데이트 간격(일) (2.3.8) |
| `mkt_pause` | 5 | 질문 사이 간격(초) (2.3.8) |
| `mkt_rest_minutes` | 5 | "요청이 너무 많음" 이후 휴식(분, 매번 두 배) (2.3.8) |
| `mkt_only` | "" | 이 게임만 (AppID) (2.3.8) |
| `mkt_skip` | "" | 이 게임 제외 (AppID) (2.3.8) |
| `mkt_points` | 60 | 아이템마다 보관할 이전 가격 수 (2.3.8) |
| `mkt_results` | 1000 | 검색에 표시할 최대 결과 수 (2.3.8) |
| `mkt_convert` | on | 가격을 내 통화로 환산 (2.3.8) |
| `mh_on` | off | 모든 아이템의 가격 기록 불러오기 (2.4.4) |
| `mh_scope` | all | 불러올 것 (2.4.4) |
| `mh_own_first` | on | 내 아이템을 무엇보다 먼저 (2.4.4) |
| `mh_order` | offers | 먼저 불러올 것 (2.4.4) |
| `mh_days` | 0 | Steam에 기록을 다시 묻기 (2.4.4) |
| `mh_keep_days` | 0 | 보관할 기록의 길이 (2.4.4) |
| `mh_min_offers` | 0 | 판매 등록이 이만큼 이상인 아이템만 (2.4.4) |
| `mh_min_price` | 0.0 | 이 가격 이상인 아이템만(미국 달러) (2.4.4) |
| `mh_only` | "" | 이 게임만 (AppID) (2.4.4) |
| `mh_skip` | "" | 이 게임 제외 (AppID) (2.4.4) |
| `mh_pause` | 8 | 질문 사이 간격(초) (2.4.4) |
| `mh_adapt` | on | “요청이 너무 많음” 이후 자동으로 느리게 (2.4.4) |
| `mh_rest_minutes` | 5 | "요청이 너무 많음" 이후 휴식(분, 매번 두 배) (2.4.4) |
| `mh_cap_gb` | 10 | 이 파일의 최대 크기(GB) (2.4.4) |
| `mh_min_free_gb` | 5 | 드라이브에 항상 남겨 둘 공간(GB) (2.4.4) |
| `swap_need` | missing | 카드 교환 – 받는 카드 (2.6.5) |
| `swap_fair` | missing | 카드 교환 – 상대가 받는 카드 (2.6.5) |
| `swap_keep` | 1 | 카드 교환 – 카드마다 남겨 둘 장수 (2.6.5) |
| `swap_max` | 20 | 카드 교환 – 제안당 최대 교환 수(0 = 전부) (2.6.5) |
| `swap_foil` | on | 카드 교환 – 은박 카드도 교환(은박끼리만) (2.6.5) |
| `swap_skip_full` | on | 카드 교환 – 이미 최고 레벨인 배지는 건너뛰기 (2.6.5) |
| `swap_keep_theirs` | 1 | 카드 교환 – 상대가 카드마다 남겨 둘 장수 (2.6.5) |
| `swap_max_loss` | 0.0 | 카드 교환 – 내 카드가 이만큼까지 더 비싸도 됨(0 = 상관없음) (2.6.5) |
| `swap_skip_games` | – | 카드 교환 – 건너뛸 게임(AppID) (2.6.5) |
| `swap_remember_days` | 3 | 카드 교환 – 연 제안의 카드를 이 일수만큼 비워 두기(0 = 안 함) (2.6.5) |
| `swap_most` | 50 | 카드 교환 – 검색당 최대 인원(0 = 전부) (2.6.5) |
| `swap_pause` | 8 | 카드 교환 – 질문 사이 간격(초) (2.6.5) |
| `swap_login` | off | 카드 교환 – 내 로그인으로 읽기(친구 전용 인벤토리도 표시) (2.6.5) |
| `swap_fill` | on | 카드 교환 – 거래 페이지 링크에 카드 넣기 (2.6.5) |
| `swap_only` | off | 카드 교환 – 맞는 교환이 있는 사람만 보기 (2.6.5) |
| `swap_hours` | 12 | 카드 교환 – 친구 카드를 최신으로 보는 시간 (2.6.5) |
| `swap_people` | [] | 카드 교환 – 사람 추가 (2.6.5) |
| `swap_hidden` | [] | 카드 교환 – 이 사람에게 묻지 않기 (2.6.5) |
| `buy_goal` | `set` | 부족한 카드 구매 – 목표: `set` = 세트마다 한 번씩 완성 / `level` = 선택한 배지 레벨까지 (4.0.1) |
| `buy_level` | 5 | 부족한 카드 구매 – 이 배지 레벨까지 카드 모으기 [1–5] (3.2.7) |
| `buy_foil` | 꺼짐 | 부족한 카드 구매 – 은박 배지도 포함(비쌈) (3.2.7) |
| `buy_min_have` | 1 | 부족한 카드 구매 – 서로 다른 카드가 이만큼 이상 있는 세트만(0 = 시작하지 않은 세트도) [0–20] (3.2.7) |
| `buy_min_share` | 0 | 부족한 카드 구매 – 이 비율(%) 이상 완성된 세트만 [0–100] (3.2.7) |
| `buy_min_hours` | 0 | 부족한 카드 구매 – 이 시간 이상 플레이한 게임만 [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | 부족한 카드 구매 – 한 번에 처리할 세트 수(0 = 모두) [0–500] (3.2.7) |
| `buy_order` | `fewest` | 부족한 카드 구매 – 먼저 고를 세트: `fewest` = 부족한 카드가 적은 순 / `cheap` = 저렴한 순 / `played` = 많이 플레이한 순 / `name` = 이름순 (3.2.7) |
| `buy_max_card` | 0 | 부족한 카드 구매 – 이보다 비싼 카드가 있는 세트 제외(0 = 제한 없음) [0–1000] (3.2.7) |
| `buy_max_set` | 0 | 부족한 카드 구매 – 합계가 이보다 비싼 세트 제외(0 = 제한 없음) [0–10000] (3.2.7) |
| `buy_budget` | 0 | 부족한 카드 구매 – 한 번에 이 금액을 넘지 않기(0 = 제한 없음) [0–100000] (3.2.7) |
| `buy_skip_drops` | 꺼짐 | 부족한 카드 구매 – 아직 카드가 무료로 나오는 게임 제외 (3.2.7) |
| `buy_skip_games` | – | 부족한 카드 구매 – 건너뛸 게임(AppID) (3.2.7) |
| `buy_again_days` | 1 | 부족한 카드 구매 – Steam에서 연 세트를 다시 제안하지 않을 일수 [0–60] (3.2.7) |
| `buy_per_page` | 15 | 부족한 카드 구매 – Steam 한 페이지에 넣을 카드 종류 수 [1–100] (3.2.7) |
| `buy_open` | 켜짐 | 부족한 카드 구매 – 페이지를 열 때 오래된 내용 읽기 (3.2.7) |
| `buy_pause` | 3 | 부족한 카드 구매 – 질문 사이 간격(초) [1–60] (3.2.7) |
| `buy_hours` | 6 | 부족한 카드 구매 – 카드와 가격을 최신으로 볼 시간 [1–720] (3.2.7) |
| `buy_all` | 켜짐 | 부족한 카드 구매 – 해당하는 모든 세트의 가격을 백그라운드에서 조금씩 읽기 (3.9.8) |
| `buy_all_pause` | 8 | 부족한 카드 구매 – 백그라운드 질문 사이 간격(초) [3–120] (3.9.8) |
| `buy_all_days` | 7 | 부족한 카드 구매 – 백그라운드에서 가격을 다시 읽을 때까지의 일수 [1–90] (3.9.8) |
| `fc_by` | `total` | 친구와 비교 – 순위 기준: `total` = 전체 시간 / `recent` = 최근 2주 (3.1.2) |
| `fc_view` | `friends` | 친구와 비교 – 먼저 보여 줄 보기: `friends` = 친구 / `together` = 친구 한 명 / `games` = 게임별 (3.1.2) |
| `fc_open` | 켜짐 | 친구와 비교 – 페이지를 열 때 오래된 내용 읽기 (3.1.2) |
| `fc_free` | 켜짐 | 친구와 비교 – 플레이한 무료 게임도 세기 (3.1.2) |
| `fc_private` | 켜짐 | 친구와 비교 – 시간이 보이지 않는 친구도 표시 (3.1.2) |
| `fc_played` | 꺼짐 | 친구와 비교 – 둘 다 플레이한 게임만 (3.1.2) |
| `fc_min_hours` | 0 | 친구와 비교 – 게임: 이 시간 이상만 (0 = 모두) [0–10000] (3.1.2) |
| `fc_skip_games` | – | 친구와 비교 – 건너뛸 게임(AppID) (3.1.2) |
| `fc_most` | 0 | 친구와 비교 – 한 번에 읽을 최대 친구 수 (0 = 모두) [0–2000] (3.1.2) |
| `fc_pause` | 1 | 친구와 비교 – 질문 사이 간격(초) [0–60] (3.1.2) |
| `fc_hours` | 24 | 친구와 비교 – 친구의 시간을 최신으로 보는 시간 [1–720] (3.1.2) |
| `fc_hidden` | [] | 친구와 비교 – 이 사람에게 묻지 않기 (3.1.2) |
| `ng_kind` | `any` | 게임의 밤 – 가능한 방식: `any` = 모든 멀티플레이어 게임 / `online` = 온라인 / `coop` = 함께 (협동) / `versus` = 서로 대결 / `couch` = 한 소파에서 / `lan` = 로컬 네트워크 (3.6.7) |
| `ng_show` | `any` | 게임의 밤 – 가진 사람: `any` = 가능한 모든 게임 / `all` = 모두 가지고 있음 / `share` = 한 개면 충분 / `buy` = 누군가 없음 (3.6.7) |
| `ng_sort` | `played` | 게임의 밤 – 순서: `played` = 함께한 시간이 많은 순 / `fresh` = 거의 안 한 게임부터 / `liked` = 평가가 좋은 순 / `name` = 이름순 / `price` = 싼 순 (3.6.7) |
| `ng_played` | `any` | 게임의 밤 – 지금까지 플레이: `any` = 새 게임과 해 본 게임 / `new` = 모두에게 새 게임 / `known` = 모두가 해 봄 (3.6.7) |
| `ng_missing` | 1 | 게임의 밤 – 없는 사람이 이 수 이하이면 구매 제안 (0 = 안 함) [0–10] (3.6.7) |
| `ng_price` | 0 | 게임의 밤 – 1인당 이 가격까지 구매 제안 (0 = 상관없음) [0–500] (3.6.7) |
| `ng_reviews` | 0 | 게임의 밤 – 평가: 긍정 비율이 이 퍼센트 이상 (0 = 상관없음) [0–100] (3.6.7) |
| `ng_share` | 켜짐 | 게임의 밤 – 한 개면 충분한 Remote Play Together 게임도 세기 (3.6.7) |
| `ng_free` | 켜짐 | 게임의 밤 – 누군가 아직 추가해야 하는 무료 게임도 표시 (3.6.7) |
| `ng_most` | 2000 | 게임의 밤 – 상점에 물어볼 게임 수의 한도 [100–20000] (3.6.7) |
| `ng_open` | 켜짐 | 게임의 밤 – 그룹이 바뀌면 바로 빠진 정보 읽기 (3.6.7) |
| `ng_names` | 켜짐 | 게임의 밤 – 복사한 텍스트에 누가 게임이 없는지 적기 (3.6.7) |
| `ng_skip` | – | 게임의 밤 – 건너뛸 게임(AppID) (3.6.7) |
| `ng_hours` | 24 | 게임의 밤 – 상점 정보의 유효 시간(시간) [1–168] (3.6.7) |
| `fa_by` | `unlocked` | 도전 과제 비교 – 순위 기준: `unlocked` = 달성한 도전 과제 / `perfect` = 100 % 게임 / `average` = 평균 달성률 (3.2.6) |
| `fa_view` | `friends` | 도전 과제 비교 – 먼저 보여 줄 보기: `friends` = 친구 / `together` = 친구 한 명 / `games` = 게임별 (3.2.6) |
| `fa_show` | `all` | 도전 과제 비교 – 친구 한 명에서 표시: `all` = 모든 게임 / `theirs` = 친구가 더 많음 / `mine` = 내가 더 많음 (3.2.6) |
| `fa_open` | 켜짐 | 도전 과제 비교 – 페이지를 열 때 오래된 내용 읽기 (3.2.6) |
| `fa_secret` | 꺼짐 | 도전 과제 비교 – 숨겨진 도전 과제의 설명 표시 (3.2.6) |
| `fa_started` | 꺼짐 | 도전 과제 비교 – 둘 다 시작한 게임만 (3.2.6) |
| `fa_min_total` | 0 | 도전 과제 비교 – 게임: 도전 과제가 이 수 이상 (0 = 모두) [0–5000] (3.2.6) |
| `fa_unplayed` | 꺼짐 | 도전 과제 비교 – 플레이 시간이 없는 게임도 조회 (Steam 요청이 늘어남) (3.2.6) |
| `fa_most` | 0 | 도전 과제 비교 – 한 번에 읽을 최대 친구 수 (0 = 모두) [0–2000] (3.2.6) |
| `fa_pause` | 1 | 도전 과제 비교 – 질문 사이 간격(초) [0–60] (3.2.6) |
| `fa_single` | 50 | 도전 과제 비교 – Steam이 게임별로만 답할 경우: 친구당 최대 게임 수 (0 = 조회 안 함) [0–500] (3.2.6) |
| `fa_hours` | 72 | 도전 과제 비교 – 친구의 도전 과제를 최신으로 보는 시간(시간) [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | 자폭 모드 – 안전 타이머(초, 최소 120) (2.6.6) |
| `boom_what` | `idle` | 자폭 모드 – 자폭 종류. "진짜로"는 플레이를 누른 것처럼 Steam이 게임을 실행한다는 뜻입니다. 프로그램, 도구, 업데이트가 필요한 게임, 보호 기능이 막는 것은 빠집니다. 다른 런처로 실행되는 게임은 직접 닫아야 할 수 있습니다. `idle` = 라이브러리 전체를 방치 실행 / `real` = 설치된 모든 게임을 진짜로 / `both` = 둘 다: 설치된 게임은 진짜로, 나머지는 방치 (3.0.2) |
| `boom_phone` | off | 자폭 모드 – 휴대폰에서 이 모드 시작 허용. 끔(권장): 관리자 휴대폰을 포함해 어떤 휴대폰도 시작할 수 없습니다. 중지는 항상 됩니다. 이 스위치는 PC에서만 바꿀 수 있습니다. (3.0.2) |
| `boom_real_pause` | 5.0 | 자폭 모드 – 진짜 게임: 실행 간격(초) (3.0.2) |
| `boom_real_max` | 0 | 자폭 모드 – 진짜 게임: 최대 개수(0 = 전부) (3.0.2) |
| `boom_real_grace` | 10 | 자폭 모드 – 진짜 게임: 스스로 닫힐 시간(초) (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | 자폭 모드 – 시작할 대상 (2.6.6) |
| `boom_excluded` | off | 자폭 모드 – 제외한 게임도 시작 (2.6.6) |
| `boom_wave` | 10 | 자폭 모드 – 한 번에 시작할 게임 수 (2.6.6) |
| `boom_wave_pause` | 1.0 | 자폭 모드 – 다음 묶음까지 간격(초) (2.6.6) |
| `boom_minutes` | 0 | 자폭 모드 – 종료까지(분, 0 = 직접 멈출 때까지) (2.6.6) |
| `boom_min_free_mb` | 0 | 자폭 모드 – 비상 브레이크: 여유 메모리가 이보다 적으면 종료(MB, 0 = 끔) (2.6.6) |
| `boom_low_priority` | on | 자폭 모드 – 프로세서를 Windows와 로그에 우선 배정 (2.6.6) |
| `boom_resume` | on | 자폭 모드 – 끝나면 이전에 실행하던 것을 계속 (2.6.6) |
| `boom_backup` | on | 자폭 모드 – 시작 전에 설정과 데이터베이스 백업 (2.6.6) |
| `boom_beat_seconds` | 1.0 | 자폭 모드 – 로그: 상태 기록 간격(초) (2.6.6) |
| `boom_keep_logs` | 10 | 자폭 모드 – 보관할 로그 수 (2.6.6) |
| `mw_on` | on | 가격 알림 – 관심 목록의 가격 확인 (권장) (2.6.1) |
| `mw_minutes` | 30 | 가격 알림 – 확인 간격(분) (2.6.1) |
| `mw_desktop` | on | 가격 알림 – 이 PC에 메시지 표시 (2.6.1) |
| `mw_phone` | on | 가격 알림 – 휴대폰에 메시지 표시 (2.6.1) |
| `mw_quiet` | off | 가격 알림 – 방해 금지 시간: 이 시간에는 알림 없음 (2.6.1) |
| `mw_quiet_from` | 22 | 가격 알림 – 조용한 시간 시작(시) (2.6.1) |
| `mw_quiet_to` | 8 | 가격 알림 – 조용한 시간 끝(시) (2.6.1) |
| `mw_quiet_do` | later | 가격 알림 – 방해 금지 시간의 알림 (2.6.1) |
| `mw_new_drop` | 10 | 가격 알림 – 이만큼(%) 내리면 알림 (0 = 안 함) (2.6.1) |
| `mw_new_rise` | 0 | 가격 알림 – 이만큼(%) 오르면 알림 (0 = 안 함) (2.6.1) |
| `mw_new_days` | 7 | 가격 알림 – 변동을 계산하는 기간 (2.6.1) |
| `mw_new_once` | off | 가격 알림 – 한 번만 알리고 끄기 (2.6.1) |
| `mw_source` | lowest | 가격 알림 – 기준 가격 (2.6.1) |
| `mw_confirm` | 1 | 가격 알림 – 연속으로 이만큼 확인된 뒤에만 알림 (2.6.1) |
| `mw_rearm` | 3 | 가격 알림 – 가격이 이만큼(%) 되돌아오면 다시 준비 (2.6.1) |
| `mw_more` | 10 | 가격 알림 – 가격이 이만큼(%) 더 움직이면 다시 알림 (0 = 안 함) (2.6.1) |
| `mw_repeat_hours` | 0 | 가격 알림 – 계속되는 동안 이 시간마다 다시 알림 (0 = 안 함) (2.6.1) |
| `mw_min_sold` | 0 | 가격 알림 – 24시간 동안 최소 이만큼 팔렸을 때만 알림 (2.6.1) |
| `mw_pause` | 8 | 가격 알림 – 질문 사이 간격(초) (2.6.1) |
| `mw_adapt` | on | 가격 알림 – “요청이 너무 많음” 이후 자동으로 느리게 (2.6.1) |
| `mw_rest_minutes` | 5 | 가격 알림 – "요청이 너무 많음" 이후 휴식(분, 매번 두 배) (2.6.1) |
| `mw_log_most` | 200 | 가격 알림 – 보관할 지난 알림 수 (2.6.1) |
| `cleanup_steam_leftovers` | 켜짐 | Steam 잔여물 |

## 휴대폰 리모컨
| 키 | 기본값 | 의미 |
|---|---|---|
| `remote_enabled` | 꺼짐 | 켜기/끄기 |
| `remote_port` | 8765 | 포트 |
| `remote_address` (2.2.3) | – | QR 코드의 주소. 비어 있음 = 첫 번째(홈 네트워크) |
| `remote_tls` | 켜짐 | 암호화 |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | 인증서 갱신 |
| `remote_relay` (2.1.6) | off | 집과 밖에서 |
| `remote_relay_url` | – | 우편함 주소 |
| `remote_relay_access` / `remote_relay_key` | – | 우편함의 키 두 개, 암호화하여 저장 |
| `remote_relay_actions` | on | 밖에서도 조작(끔: 보기만) |
| `remote_relay_login` | on | 밖에서도 Steam 로그인 |
| `remote_relay_log` | on | 밖에서도 로그 표시 |
| `remote_phones` (2.5.7) | – | 페어링된 휴대폰과 열쇠·권한, 암호화하여 저장 |
| `remote_new_role` | `control` | 새로 페어링한 휴대폰의 권한 (`read`, `control`) |
| `remote_relay_admin` | 켜짐 | 관리자 휴대폰은 밖에서도 휴대폰을 관리할 수 있음 |
| `remote_control_login` | 켜짐 | "제어" 권한의 휴대폰은 Steam 로그인도 가능 |
| `remote_control_settings` (2.9.8) | 켜짐 | "제어" 권한의 휴대폰은 프로그램 설정을 바꿀 수 있음. 접근, 로그인, 다른 서비스 페이지는 항상 관리자 휴대폰이 필요합니다. |
| `remote_sync_phones` (3.1.5) | 켜짐 | 설정을 바꿀 수 있는 페어링된 휴대폰이 이 PC의 설정을 공유 |
| `remote_friends` (3.2.1) | `all` | 휴대폰에서 친구와의 비교 보기 허용: `all` = 페어링된 모든 휴대폰 / `control` = "제어" 또는 "관리자" 권한의 휴대폰만 / `admin` = 관리자 휴대폰만 / `off` = 휴대폰 없음, 이 PC만. 그러면 친구의 이름과 시간이 이 PC에서 휴대폰으로 항상 암호화된 회선을 통해 전송됩니다. 휴대폰에는 아무것도 저장되지 않습니다. |
| `remote_friend_achievements` (3.2.6) | `same` | 휴대폰에서 도전 과제 비교 보기 허용: `same` = 시간 비교와 동일 / `all` = 페어링된 모든 휴대폰 / `control` = "제어" 또는 "관리자" 권한의 휴대폰만 / `admin` = 관리자 휴대폰만 / `off` = 휴대폰 없음, 이 PC만. 그러면 친구의 이름과 도전 과제가 이 PC에서 휴대폰으로 항상 암호화된 회선을 통해 전송됩니다. 둘 다 Steam이 어차피 모두에게 공개하는 내용이며, 휴대폰에는 아무것도 저장되지 않습니다. |
| `remote_night` (3.6.7) | `same` | 휴대폰에서 게임의 밤 보기 허용: `same` = 시간 비교와 동일 / `all` = 페어링된 모든 휴대폰 / `control` = "제어" 또는 "관리자" 권한의 휴대폰만 / `admin` = 관리자 휴대폰만 / `off` = 휴대폰 없음, 이 PC만. 그러면 친구의 이름과 가진 게임이 이 PC에서 휴대폰으로, 항상 암호화된 회선으로 전송됩니다. 둘 다 Steam이 누구에게나 공개하는 정보이며 휴대폰은 아무것도 저장하지 않습니다. |
| `remote_paid` (3.3.0) | `admin` | 지불한 가격을 볼 수 있는 휴대폰: `all` = 페어링된 모든 휴대폰 / `control` = "제어" 또는 "관리자" 권한의 휴대폰만 / `admin` = 관리자 휴대폰만 / `off` = 휴대폰 없음, 이 PC만. 무엇을 얼마에 샀는지가 이 PC에서 해당 휴대폰으로 암호화된 회선으로만 전송됩니다. 결제 정보는 읽거나 보내지 않습니다. |
| `remote_wishes` (3.3.3) | `all` | 찜 목록을 볼 수 있는 휴대폰: `all` = 페어링된 모든 휴대폰 / `control` = "제어" 또는 "관리자" 권한의 휴대폰만 / `admin` = 관리자 휴대폰만 / `off` = 휴대폰 없음, 이 PC만. 목록, 가격, 희망이 이 PC에서 해당 휴대폰으로 암호화된 회선으로만 전송됩니다. 희망은 제어할 수 있는 휴대폰만 바꿀 수 있습니다. |
| `remote_saves` (3.3.4) | `all` | 세이브 백업을 볼 수 있는 휴대폰: `all` = 페어링된 모든 휴대폰 / `control` = "제어" 또는 "관리자" 권한의 휴대폰만 / `admin` = 관리자 휴대폰만 / `off` = 휴대폰 없음, 이 PC만. 해당 휴대폰에는 게임 이름과 백업의 날짜 및 크기만 전송되며 파일은 절대 전송되지 않습니다. 제어할 수 있는 휴대폰은 백업을 시작할 수도 있습니다. |
| `remote_level` (3.3.5) | `all` | Steam 레벨을 볼 수 있는 휴대폰: `all` = 페어링된 모든 휴대폰 / `control` = "제어" 또는 "관리자" 권한의 휴대폰만 / `admin` = 관리자 휴대폰만 / `off` = 휴대폰 없음, 이 PC만. 해당 휴대폰에는 레벨, XP, 가장 싼 길의 배지가 전송됩니다. 제어할 수 있는 휴대폰은 PC가 Steam에 다시 확인하게 할 수도 있습니다. |
| `remote_steam_check` (3.3.7) | `all` | 휴대폰에서 Steam 점검 보기: `all` = 페어링된 모든 휴대폰 / `control` = "제어" 또는 "관리자" 권한의 휴대폰만 / `admin` = 관리자 휴대폰만 / `off` = 휴대폰 없음, 이 PC만. 어떤 답이 예상대로인지만 보여 주고 내용은 보여 주지 않습니다. |
| `remote_shots` (3.3.8) | `all` | 스크린샷 수를 볼 수 있는 휴대폰: `all` = 페어링된 모든 휴대폰 / `control` = "제어" 또는 "관리자" 권한의 휴대폰만 / `admin` = 관리자 휴대폰만 / `off` = 휴대폰 없음, 이 PC만. 해당 휴대폰에는 게임 이름, 개수, 날짜, 크기만 전송됩니다. 제어할 수 있는 휴대폰은 새 사진을 복사하게 할 수도 있습니다. |
| `remote_shot_pics` (3.3.8) | `off` | 스크린샷 미리보기를 볼 수 있는 휴대폰: `all` = 페어링된 모든 휴대폰 / `control` = "제어" 또는 "관리자" 권한의 휴대폰만 / `admin` = 관리자 휴대폰만 / `off` = 휴대폰 없음, 이 PC만. 스크린샷에 채팅이나 이름이 보일 수 있어 직접 켤 때까지 꺼져 있습니다. 약 200픽셀 너비의 Steam 미리보기만 암호화된 연결로, 앱에서 게임을 열 때만 전송됩니다. 휴대폰은 저장하지 않습니다. |
| `remote_room` (3.4.0) | `all` | 드라이브와 설치된 게임을 볼 수 있는 사람: `all` = 페어링된 모든 휴대폰 / `control` = "제어" 또는 "관리자" 권한의 휴대폰만 / `admin` = 관리자 휴대폰만 / `off` = 휴대폰 없음, 이 PC만. 휴대폰은 각 드라이브의 짧은 이름과 여유 공간, 게임별 이름, 크기, 직접 플레이한 시간, 마지막 플레이, 세이브 백업 시점을 받습니다. 폴더는 보내지 않습니다. 휴대폰에서는 아무것도 제거할 수 없습니다. |
| `remote_diary` (3.4.1) | `all` | 플레이 일기를 볼 수 있는 사람: `all` = 페어링된 모든 휴대폰 / `control` = "제어" 또는 "관리자" 권한의 휴대폰만 / `admin` = 관리자 휴대폰만 / `off` = 휴대폰 없음, 이 PC만. 휴대폰은 어떤 게임을 언제 얼마나 플레이했는지와 라이브러리의 실제 시간을 받습니다. 휴대폰에서는 아무것도 바꾸거나 지울 수 없습니다. |
| `remote_trophies` (3.4.3) | `all` | 휴대폰의 트로피 진열장: `all` = 페어링된 모든 휴대폰 / `control` = "제어" 또는 "관리자" 권한의 휴대폰만 / `admin` = 관리자 휴대폰만 / `off` = 휴대폰 없음, 이 PC만. 휴대폰은 가장 희귀한 과제의 이름과 게임, 점수, 합계를 받습니다. 숨긴 게임은 빠집니다. |
| `remote_pile` (3.4.4) | `all` | 쌓아 둔 게임 더미를 볼 수 있는 사람: `all` = 페어링된 모든 휴대폰 / `control` = "제어" 또는 "관리자" 권한의 휴대폰만 / `admin` = 관리자 휴대폰만 / `off` = 휴대폰 없음, 이 PC만. 휴대폰은 게임 이름과 상태, 직접 플레이한 시간, 클리어 시간, 마지막으로 실제 플레이한 날을 받습니다. 게임의 상태를 설정할 수도 있습니다. |
| `remote_gone` (3.4.7) | `all` | 휴대폰에 판매 종료 게임 표시: `all` = 페어링된 모든 휴대폰 / `control` = "제어" 또는 "관리자" 권한의 휴대폰만 / `admin` = 관리자 휴대폰만 / `off` = 휴대폰 없음, 이 PC만. 휴대폰은 이 게임들의 이름, 사라진 날짜, 내 플레이 시간을 받으며, 원하면 찜 목록의 게임도 받습니다. 숨긴 게임은 제외됩니다. |
| `remote_addons` (3.4.9) | `all` | 휴대폰에 내 게임의 DLC 표시: `all` = 페어링된 모든 휴대폰 / `control` = "제어" 또는 "관리자" 권한의 휴대폰만 / `admin` = 관리자 휴대폰만 / `off` = 휴대폰 없음, 이 PC만. 휴대폰은 없는 DLC의 이름과 가격, 게임별 보유 DLC 수를 받습니다. 숨긴 게임은 제외됩니다. |
| `remote_launch` (3.5.0) | `control` | 휴대폰의 시작 옵션: `all` = 페어링된 모든 휴대폰 / `control` = "제어" 또는 "관리자" 권한의 휴대폰만 / `admin` = 관리자 휴대폰만 / `off` = 휴대폰 없음, 이 PC만. 읽기 전용입니다. 시작 옵션은 어떤 프로그램이든 실행할 수 있으므로 PC에서만 바꿉니다. 안에 든 비밀번호와 키는 가려지고 숨긴 게임은 제외됩니다. |
| `remote_players` (3.5.2) | `all` | 휴대폰의 플레이어 수: `all` = 페어링된 모든 휴대폰 / `control` = "제어" 또는 "관리자" 권한의 휴대폰만 / `admin` = 관리자 휴대폰만 / `off` = 휴대폰 없음, 이 PC만. 휴대폰은 게임 이름, 플레이 중인 인원, 내 플레이 시간을 받습니다. 숨긴 게임은 제외됩니다. |
| `remote_cloud` (3.5.3) | `all` | 휴대폰의 Steam 클라우드: `all` = 페어링된 모든 휴대폰 / `control` = "제어" 또는 "관리자" 권한의 휴대폰만 / `admin` = 관리자 휴대폰만 / `off` = 휴대폰 없음, 이 PC만. 휴대폰에는 게임과 파일의 개수, 크기만 보이며 파일 이름이나 내용은 보이지 않습니다. 복사본은 항상 PC에 저장됩니다. 숨긴 게임은 제외됩니다. |
| `remote_jotter` (3.5.5) | `control` | 휴대폰의 게임 메모: `all` = 페어링된 모든 휴대폰 / `control` = "제어" 또는 "관리자" 권한의 휴대폰만 / `admin` = 관리자 휴대폰만 / `off` = 휴대폰 없음, 이 PC만. 휴대폰은 쓴 내용, 평점, 상태, 플레이 시간을 항상 암호화된 상태로 받습니다. 휴대폰에는 저장하지 않습니다. 조작이 허용된 휴대폰은 쓸 수도 있습니다. 숨긴 게임은 제외됩니다. |
| `remote_shops` (3.5.6) | `all` | 휴대폰의 다른 상점 게임: `all` = 페어링된 모든 휴대폰 / `control` = "제어" 또는 "관리자" 권한의 휴대폰만 / `admin` = 관리자 휴대폰만 / `off` = 휴대폰 없음, 이 PC만. 휴대폰은 이름, 상점, 설치 여부, 플레이 시간, Steam과의 일치를 받습니다. 폴더는 절대 받지 않습니다. 숨긴 게임은 제외됩니다. |
| `remote_companions` (3.5.8) | `control` | 휴대폰의 게임용 프로그램: `all` = 페어링된 모든 휴대폰 / `control` = "제어" 또는 "관리자" 권한의 휴대폰만 / `admin` = 관리자 휴대폰만 / `off` = 휴대폰 없음, 이 PC만. 휴대폰은 프로그램 이름, 열림 여부, 최근 일만 보며 파일이나 폴더는 보지 못합니다. 제어가 허용된 휴대폰은 프로그램을 켜고 끌 수 있지만 추가하거나 시작할 수는 없습니다. |
| `remote_mods` (3.5.9) | `all` | 휴대폰의 창작마당 모드: `all` = 페어링된 모든 휴대폰 / `control` = "제어" 또는 "관리자" 권한의 휴대폰만 / `admin` = 관리자 휴대폰만 / `off` = 휴대폰 없음, 이 PC만. 휴대폰에는 모드의 상태와 크기만 보이고 이 PC의 폴더는 보이지 않습니다. 복사본은 항상 PC에 저장됩니다. 숨긴 게임은 계속 숨겨집니다. |
| `remote_downloads` (3.4.6) | `all` | Steam 다운로드를 볼 수 있는 휴대폰: `all` = 페어링된 모든 휴대폰 / `control` = "제어" 또는 "관리자" 권한의 휴대폰만 / `admin` = 관리자 휴대폰만 / `off` = 휴대폰 없음, 이 PC만. 휴대폰은 Steam이 받고 있거나 받은 것의 이름과 크기, 속도, 방치가 비켜 주는지를 받습니다. 폴더는 보내지 않습니다. 제어 권한이 있는 휴대폰은 방치를 비키게 하거나 계속하게 할 수 있습니다. |
| `remote_read_log` | 켜짐 | "보기 전용" 휴대폰도 로그를 볼 수 있음 |
| `remote_phone_note` | 켜짐 | 휴대폰이 페어링되면 이 PC에 알림 |
| `remote_away_days` | 0 | 이 일수만큼 접속하지 않은 휴대폰 등록 해제(0 = 안 함) |
| `remote_patch_show` (2.9.4) | 켜짐 | Android 휴대폰의 보안 업데이트 날짜 표시 |
| `remote_patch_days` | 90 | 이 일수보다 오래된 보안 업데이트 표시(0 = 안 함) |
| `remote_relay_pair` (2.7.2) | 켜짐 | 우편함을 통해 새 휴대폰 페어링 |
| `remote_invite_minutes` | 10 | 어디서나 페어링: QR 코드 유효 시간(분) |
| `remote_invite_phones` | 1 | 어디서나 페어링: QR 코드 하나로 들어올 수 있는 휴대폰 수 |
| `chat_on` (2.5.8) | 켜짐 | 이 PC와 휴대폰 사이의 메신저 |
| `chat_between` | 켜짐 | 휴대폰끼리 주고받기 허용 |
| `chat_read_only` | 켜짐 | 보기 전용 휴대폰도 쓸 수 있음 |
| `chat_road` | 켜짐 | 밖에서도 내 Cloudflare 우편함으로 |
| `chat_receipts` | 켜짐 | 읽음 표시 보내기 |
| `chat_sound` | 켜짐 | 새 메시지 소리 |
| `chat_secret` | 꺼짐 | 새 메시지 가리기(일급비밀) |
| `chat_enter` | 켜짐 | Enter로 보내기, Shift + Enter로 줄 바꿈 |
| `chat_note` | `name` | 새 메시지 알림 (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | 새 메시지는 읽은 뒤 자동 삭제 (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | 이 기기의 메시지 삭제 시점 (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | 전달 안 된 메시지 보관 (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | 편지 키 교체 간격 (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | 모든 기기에서 같은 설정 사용: 메신저에서 공유하는 설정 (`note` = 새 메시지 알림, `receipts` = 읽음 표시 보내기, `secret` = 새 메시지 가리기(일급비밀), `burn` = 새 메시지는 읽은 뒤 자동 삭제, `keep` = 이 기기의 메시지 삭제 시점, `keys` = 편지 키 교체 간격, `groups` = 모든 기기에서 그룹 변경) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | 모든 기기에서 같은 설정 사용: 그 밖의 설정에서 공유하는 항목 (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | on | 핑 기록 저장 |
| `ping_keep_days` | 365 | 핑 보관 기간(일). 0 = 계속 보관. 최신 측정 4,000개까지만 보관합니다. |
| `nb_way` (2.9.6) | `calm` | 알림을 언제 받을까요? `calm` = 묶어서, 새로운 것이 더 오지 않으면(권장), `every` = 묶어서, 일정한 간격으로, `daily` = 묶어서, 하루에 한 번, `each` = 바로, 하나씩(알림이 많음) |
| `nb_kinds` | `free, game` | 묶을 내용: `free` = 새 무료 패키지 추가됨, `game` = 게임이 목표에 도달, `other` = 그 밖의 모든 것(Steam 이벤트, 가격, 인터넷 장애 등) |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | 새로운 것이 없는 시간(분) / 단, 최대 대기 시간(분) |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | 간격(분) / 몇 시에(0–23) |
| `nb_names` | 5 | 이름을 표시할 패키지나 게임 수(0 = 개수만) |
| `nb_ver_way` (4.0.2) | `pace` | 이 프로그램의 새 버전: `pace` = 첫 번째는 바로, 다음은 모아서 (권장), `daily` = 묶어서, 하루에 한 번, `each` = 바로, 하나씩(알림이 많음) |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | 다음 알림까지 최소 간격 (시간) / 몇 시에(0–23) |
| `push_enabled` (1.8.8) | 꺼짐 | 휴대폰으로 메시지 보내기 |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | 알릴 내용: `game` = 게임이 목표에 도달, `finished` = 모두 완료, `stopped` = 할 일이 남은 채 중지됨, `standby` = 새 게임 대기 중, `free` = 새 무료 패키지 추가됨, `notice` = Steam 이벤트(할인, 스티커, 일정), `offline` = 경보: PC에 연결할 수 없음, `started` = 무언가 시작됨 |
| `push_topic` | – | 개인 채널(비밀번호처럼 비밀로 유지) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | ntfy 서버 / 액세스 토큰(선택) |
| `push_offline_minutes` / `push_offline_running` | 30 / 켜짐 | 오프라인 경보까지(분) / 무언가 실행 중일 때만 오프라인 경보 |
| `push_names` / `push_pc_name` | 켜짐 / 꺼짐 | 게임 이름 표시 / 이 PC의 이름 표시 |
| `push_collect_minutes` | 5 | 완료된 게임 모으기(분, 0 = 바로 알림) |
| `push_priority` | 3 | 중요도(1 = 소리 없음, 5 = 긴급) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | 꺼짐 / 22 / 8 | 조용한 시간: 소리 없이 도착 / 조용한 시간 시작(시) / 조용한 시간 끝(시) |
| `push_alarm_loud` | 꺼짐 | 오프라인 경보는 그때도 울림 |
| `push_day_max` | 100 | 하루 최대 메시지 수 |
| `push_click` | 켜짐 | 메시지를 누르면 우리 휴대폰 앱 열기 |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | 꺼짐 | Discord, Telegram 등으로 알림 – 여기로 알림 보내기 (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | 알릴 내용: `game` = 게임이 목표에 도달, `finished` = 모두 완료, `stopped` = 할 일이 남은 채 중지됨, `standby` = 새 게임 대기 중, `free` = 새 무료 패키지 추가됨, `event` = Steam 이벤트(할인, 스티커, 일정), `check` = 감시선: 플레이 시간 감시, `limit` = Steam 자리가 모두 찼습니다, `net` = 인터넷 끊김, `morning` = 굿모닝 보고서, `price` = 가격 알림, `giveaway` = 다른 스토어의 무료 게임, `release` = 출시 달력, `news` = 내 게임 소식, `power` = PC 절전, `started` = 무언가 시작됨, `paid` = 지불한 가격 (3.3.0), `cards` = 카드 지킴이 (3.3.1), `wish` = 찜 목록 및 할인 알림 (3.3.3), `saves` = 세이브 자동 백업 (3.3.4), `level` = Steam 레벨 (3.3.5), `steam` = Steam 점검 (3.3.7), `shots` = 스크린샷 자동 복사 (3.3.8), `room` = 가득 찬 드라이브 공간 확보 (3.4.0), `diary` = 플레이 일기 (3.4.1), `trophy` = 트로피 진열장 (3.4.3), `pile` = 쌓아 둔 게임 더미 (3.4.4), `download` = Steam 다운로드 (3.4.6), `gone` = 더 이상 판매되지 않음 (3.4.7), `addon` = 내 게임의 DLC (3.4.9), `players` = 플레이어 수 (3.5.2), `cloud` = Steam 클라우드의 저장 데이터 (3.5.3), `mods` = 창작마당 모드 (3.5.9), `shops` = 다른 상점의 게임 (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | 켜짐 | 게임 이름 표시 |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | 꺼짐 | 항상 소리 없이 도착 |
| `out_discord_url` / `out_discord_card` | – / 켜짐 | Discord: 웹후크 URL(비밀로 유지) / 일반 텍스트 대신 색상 카드로 |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: 봇 토큰 / 채팅 번호 또는 @채널 / 그룹 주제(번호, 0 = 없음) |
| `out_home_way` | `panel` | Home Assistant: 도착 형태: `panel` = Home Assistant 안의 알림, `notify` = 기기로 보내는 메시지(notify), `event` = 자동화용 이벤트, `webhook` = 웹훅(토큰 없음) |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Home Assistant 주소 / 장기 액세스 토큰 / 서비스, 예: mobile_app_my_phone / 웹훅 ID(비밀로 유지) |
| `out_web_url` / `out_web_token` | – | 내 주소(웹훅): 주소(https://…) / 액세스 토큰(선택, Bearer로 전송) |
| `out_web_form` | `json` | 형식: `json` = 모든 세부 정보가 담긴 JSON, `slack` = Slack(Mattermost, Rocket.Chat 포함), `text` = 일반 텍스트 |
| `out_home_alive` / `out_web_alive` | 0 | 생존 신호 간격(분, 0 = 없음) |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | 꺼짐 / 22 / 8 | 조용한 시간: 소리 없이 도착 / 조용한 시간 시작(시) / 조용한 시간 끝(시) |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / 꺼짐 / 200 | 완료된 게임 모으기(분, 0 = 바로 알림) / 이 PC의 이름 표시 / 하루 최대 메시지 수 |
| `phone_login` (2.0.3) | 켜짐 | 휴대폰으로 Steam 로그인: 휴대폰 로그인 허용 |
| `phone_login_keep` | 켜짐 | 이 로그인을 암호화해 저장하고 자동으로 갱신 |
| `phone_login_notify` | 켜짐 | 로그인이 필요하면 휴대폰에 알리기 |
| `phone_login_screen` | 켜짐 | QR 코드를 PC 화면에 표시 |
| `phone_login_warn` | 켜짐 | 로그인이 더 이상 자동으로 갱신되지 않으면 미리 알리기 |
| `phone_login_minutes` | 5 | 승인 대기 시간(분) (1–30) |
| `phone_login_name` | – | Steam에 표시되는 이 PC의 이름(비우면 자동) |
| `morning_enabled` (1.9.6) | 켜짐 | 굿모닝 보고서: 보고서 보내기 |
| `morning_hour` / `morning_minute` | 8 / 0 | 시 (0–23) / 분 (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | 보낼 요일 |
| `morning_late_hours` | 6 | PC가 꺼져 있었다면 몇 시간 뒤까지 보낼지 (0 = 정시에만) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | 보고서 내용: `hours` = 플레이 시간, `games` = 시간이 가장 많이 늘어난 게임, `free` = 새 무료 게임, `ach` = 새 도전 과제, `errors` = 오류, `now` = 지금 실행 중인 항목, `total` = 총 플레이 시간, `joke` = 마무리 한마디 |
| `morning_top` | 3 | 한 줄에 표시할 최대 이름 수 |
| `morning_skip_empty` | 꺼짐 | 아무 일도 없었으면 보내지 않기 |
| `morning_phone` / `morning_desktop` | 켜짐 / 꺼짐 | 휴대폰으로 알림 / 이 PC에서 알림 |
| `morning_push_names` | 꺼짐 | 외부 푸시 서버(ntfy)로도 게임 이름 보내기 |

## AI 어시스턴트 (MCP)
| 키 | 기본값 | 의미 |
|---|---|---|
| `ai_enabled` | 꺼짐 | AI 어시스턴트 켜기/끄기 |
| `ai_control` | 꺼짐 | 제어 허용 (끄면 읽기 전용) |
| `ai_port` | 8766 | 포트 (127.0.0.1만) |
| `ai_key` | – | 인터페이스 키 |
| `ai_blocked_tools` | `[]` | AI가 사용할 수 있는 것: 체크를 해제하면 어떤 AI 앱에도 더 이상 보이지 않습니다. 모두 체크 = 권장. |
| `ai_max_page` | 200 | 답변당 최대 항목 수 (10–1000) |
| `ai_lock_tries` | 10 | 잠길 때까지 잘못된 키 횟수 (3–100) |
| `ai_lock_seconds` | 60 | 잠금 시간 (10–3600) |
| `ai_plugin_link` | 꺼짐 | Claude 확장 프로그램/플러그인이 주소와 키를 스스로 찾기(내 사용자 계정 전용 파일) |

## 브라우저 확장 프로그램 (2.7.8)

브라우저의 Steam 페이지에 이 앱에서 게임이 어디까지 왔는지 보여 줍니다: 시간, 목표, 도전 과제, 실행 여부. 클릭 한 번으로 시작하거나 중지합니다.

| 키 | 기본값 | 의미 |
|---|---|---|
| `browser_enabled` | 꺼짐 | 브라우저 확장 프로그램 연결 허용 |
| `browser_control` | 켜짐 | 확장 프로그램이 게임을 시작하고 중지할 수 있음. 끔: 보기만 합니다. 도전 과제는 절대 해제할 수 없고, 제외한 게임은 계속 제외됩니다. |
| `browser_port` | 8767 | 포트 (127.0.0.1만) |
| `browser_key` | – | 인터페이스 키 |
| `browser_lock_tries` | 10 | 잠길 때까지 잘못된 키 횟수 (3–100) |
| `browser_lock_seconds` | 60 | 잠금 시간 (10–3600) |

## 명령줄 및 서버 모드 (1.5.5)
| 키 | 기본값 | 의미 |
|---|---|---|
| `cli_enabled` | 켜짐 | 이 창이 명령줄에 응답함 (권장) |
| `cli_achievements` | 켜짐 | 명령으로 도전 과제 해제를 시작할 수 있음 (매번 --yes 필요) |
| `server_start` | `playtime` | 서버 모드 시작 항목 `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | 시작할 때 Steam과 로그인을 기다리는 시간(분, 0 = 무제한) |
| `server_check_seconds` | 60 | Steam이 아직 실행 중인지 확인하는 간격(초, 0 = 안 함) |
| `server_status_minutes` | 30 | 로그에 상태를 기록하는 간격(분, 0 = 안 함) |
| `server_exit_when_done` | 꺼짐 | 할 일이 없으면 서버 모드 종료 |
| `server_remote` | 켜짐 | 서버 모드에서도 휴대폰 리모컨 사용 (켜져 있을 때) |
| `server_ai` | 켜짐 | 서버 모드에서도 AI 어시스턴트 사용 (켜져 있을 때) |

## 캐시
**모두 설정 → “캐시 및 Steam 카탈로그”에:** 보관함, 기록, 장터 가격, 게임 번들, ProtonDB, 클리어 시간, 도전 과제 달성률, 가족, 순위표, 핑, 이미지 옵션이 다른 페이지와 창에 흩어져 있었습니다. 이제 주제별로 정리되어 여기에 있으며, 설정한 값은 모두 그대로 유지됩니다. (2.4.3)

| 키 | 기본값 | 의미 |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = 메모리만, 시작할 때마다 새로 만듦 (1.3.1) |
| `catalog_memory` | `auto` | Steam 카탈로그를 RAM에 얼마나 둘지: `full` = 모두, `part` = 사용 중인 부분만, `auto` = 설치된 RAM에 따라 (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`: 이 GB 이상이면 모두 RAM에 보관 (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: 전체 데이터를 RAM에 두는 앱 수 (500–400000) |
| `cache_refresh` | `{}` | 캐시별 새로 고침 규칙: `auto`, `never` 또는 완성 후 N `minutes`/`hours`/`days`마다; 하한 60분(카탈로그, 프로필 확인, Free Packages) 또는 15분 (1.3.1) |
| `catalog_prices` | `false` | 카탈로그의 모든 유료 앱의 현재 가격과 역대 최저가 저장, 하루 최대 한 번 (1.3.1) |
| `profile_scan_scope` | `catalog` | Steam 프로필 확인 범위: `library` = 내 라이브러리만, `catalog` = 내 라이브러리 다음 Steam 카탈로그 나머지(권장). 답은 `cache_refresh` 와 관계없이 최소 7일 동안 유효 (1.4.6) |
| `profile_page_delay` | `2.0` | Steam 프로필 확인에서 두 상점 페이지 사이의 초, 1–60 (1.4.6) |

## 아이들 일정
| 키 | 기본값 | 의미 |
|---|---|---|
| `schedule_enabled` | `false` | 일정 켜기/끄기 (1.3.8) |
| `schedule_rules` | `[]` | 최대 50개 규칙: `name`, `enabled`, `action`(`allow`/`block`), `days`(0 = 월요일), `start`/`end`(`HH:MM`, 끝이 시작보다 이르면 자정을 넘김, 같으면 하루 종일), `modes`(`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until`(`YYYY-MM-DD[ HH:MM]`), `max_parallel`(0 = 그대로) |
| `schedule_modes` | `{}` | 기능별: `outside`(`pause`, `stop`, `ignore`)와 `auto_start` |
| `schedule_log` | `true` | 모든 전환을 로그에 기록 |
| `schedule_apply_parallel` | `true` | 규칙이 동시 게임 수를 줄일 수 있음 |

## 로그
| 키 | 기본값 | 의미 |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | 이 크기에서 로그 분할, 0 = 안 함 |
| `log_keep_files` | 3 | 보관할 이전 조각 수, 0 = 전부 |

## 통계 및 도전 과제 편집기 (1.3.7)
| 키 | 기본값 | 의미 |
|---|---|---|
| `stats_editor_enabled` | `true` | 통계 편집기 제공 (우클릭 → *통계 편집*) |
| `stats_confirm` | `always` | 저장 전 확인: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | 게임의 최소/최대 지키기 |
| `stats_respect_increment_only` | `true` | "증가만 가능" 지키기 (`false` = 경고만) |
| `stats_respect_max_change` | `true` | 게임이 저장당 허용하는 것보다 큰 변화 경고 |
| `stats_edit_protected` | `false` | 보호된 통계도 변경 |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | 보호된 통계 / 평균값 표시 |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | 이 비율 / 이 양 이상의 변경 시 경고, 0 = 안 함 |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | 저장 전 백업 / 게임당 보관할 백업 수, 0 = 모두 |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | *모두 초기화* 표시 / 도전 과제도 초기화 |
| `stats_save_wait_seconds` | 5 | Steam이 저장할 때까지 기다릴 초 |
| `stats_float_decimals` | 2 | 표시할 소수점 자릿수 |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | 해제·잠금 전 확인 / 전체 달성률 불러오기 |
| `achv_default_filter` | `all` | 열 때 필터: `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | 보호된 도전 과제도 변경 |
| `achv_allow_closed` | `false` | 없는 DLC와 보관된 도전 과제도 시도 (2.5.9) |
