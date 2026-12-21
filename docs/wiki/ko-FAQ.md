# FAQ 및 문제 해결

## 질문

**밴당할 수 있나요?**
아이들 자체는 Steam이 보기에 백그라운드에서 실행되는 게임과 똑같습니다. Valve의 VAC는 멀티플레이 치트 방지용입니다 – 그래서 안티치트 게임은 기본값으로 제외됩니다. 도전 과제 달성은 일부 게임의 규칙에 어긋날 수 있습니다. 본인 계정으로만, 본인 책임하에 사용하세요.

**게임이 설치되어 있어야 하나요?**
아니요. 쓸모 있는 건 설치된 게임 *하나*뿐인데, 그 게임의 `steam_api64.dll`을 빌려 쓰기 때문입니다 – 3.1.7부터는 그것조차 필요 없습니다(Steam 자체의 `steamclient64.dll`).

**그동안 평소처럼 게임할 수 있나요?**
네. 3.1.6부터 직접 플레이하는 동안 아이들이 일시 정지됩니다. 친구들에게는 아이들 중인 게임이 "플레이 중"으로 보일 수 있습니다.

**왜 30개이고 더 많지 않나요?**
Steam은 계정당 동시에 32개를 허용합니다. 30개면 직접 쓸 여유가 남습니다.

**PC를 계속 켜 둬야 하나요?**
네, 플레이 시간은 프로그램이 실행되는 동안에만 쌓입니다. 언제든 멈추고 이어 가세요 – 진행 상황은 저장됩니다.

**Python인가요 Flutter인가요?**
기능은 같습니다. Flutter가 더 모던해 보이고(Windows 전용), Python은 macOS와 Linux에서도 돌아갑니다. 설정을 공유하므로 바꿔 쓸 수 있습니다.

**닫았더니 프로그램이 어디로 갔나요?**
*창 X 버튼: 시계 옆에서 계속 실행*이면 아이들을 계속하며 작업 표시줄 오른쪽 아래 알림 영역에 작은 아이콘으로 남습니다(^ 화살표 안에 있을 수 있음). 클릭하면 개요가 보이고, 메뉴에서 창을 다시 열거나 *종료*합니다. *설정 → 기타*에서 바꿀 수 있습니다.

**버그 / 보안 문제를 찾았어요.**
버그: [이슈](https://github.com/Rheinwolf/steam-idle-automation/issues/new/choose)를 여세요. 보안 문제는 비공개로 신고하세요. [보안 정책](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/ko/SECURITY.md) 참고.

**Claude, ChatGPT 등 AI에게 진행 상황을 물어볼 수 있나요?**
네: *설정 → AI 어시스턴트(MCP)*, [AI 어시스턴트](ko-AI-Assistants) 참고.

**프로그램은 어떤 언어를 지원하나요?**
Python 프로그램은 17개 언어를 지원합니다: 영어, 독일어, 프랑스어, 스페인어, 이탈리아어, 포르투갈어(브라질), 네덜란드어, 폴란드어, 러시아어, 우크라이나어, 터키어, 일본어, 중국어(간체·번체), 한국어, 아랍어, 힌디어 (3.8.3). *설정 → 언어: Auto / System*이면 Windows 표시 언어를 따르고, 그 언어가 없으면 영어를 씁니다. 변경은 다시 시작한 후 적용됩니다. 3.8.6부터 Flutter 프로그램도 같은 17개 언어를 지원합니다. 여기서는 바꾸면 바로 적용되고, *고급*에서 아직 번역되지 않은 텍스트의 대체 언어, 텍스트 방향, 숫자 형식, Steam 상점 데이터의 언어를 설정합니다.

## 문제

| 문제 | 해결 |
|---|---|
| 테스트해도 Steam에 아무것도 안 보임 | Steam이 실행 중이고 로그인했나요? 같은 Windows 사용자인가요? 📜 로그 탭을 보세요. |
| "Steam init failed"(종료 코드 3) | Steam이 실행 중이 아니거나, 이 게임이 거부합니다(일부 게임). 건너뜁니다. |
| "DLL 문제"(종료 코드 2) | Steam의 `steamclient64.dll`을 찾지 못함 → 설정에서 Steam 폴더를 확인하거나, `steam_library`를 `game`으로 바꾸고 작은 Steam 게임을 아무거나 설치하세요. |
| 전부가 아니라 약 600개만 보임 | 2.8.1 이상으로 업데이트(Steam의 새 appinfo 샤드). 완전한 정확도를 원하면 API 키를 추가하세요. |
| 플레이 시간이 너무 높아 보임 | 표시만의 문제 – 3.2.3에서 수정됨. Steam 자체 숫자가 맞습니다. |
| Free Packages: "rate limited" | Steam 한도(90분에 약 30). 프로그램이 알아서 기다립니다. |
| Free Packages: HTTP 403 | 계정/지역에서 차단된 패키지라 건너뜁니다. *전부* 실패하면: 다시 로그인하세요. |
| 로그인 창이 바로 닫힘 | Edge/Chrome 업데이트. 다시 시도하거나 다른 브라우저를 쓰세요. |
| 휴대폰이 연결되지 않음 | 같은 Wi-Fi? 방화벽 허용? 리모컨 켜짐? 올바른 주소(127.0.0.1 아님)? 외출 중: Tailscale. |
| 브라우저가 인증서 경고 | 정상입니다(자체 서명 인증서). 한 번 계속하세요. |
| Defender / SmartScreen / 백신이 경고함("Trojan", "Wacatac") | 오탐입니다. 프로그램은 코드 서명이 없고 PyInstaller로 패키징되어 있습니다. 공식 Releases 페이지에서만 받고 표시된 SHA-256과 비교하세요. 그런 다음 Windows 보안에서 *허용*하고 [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission)에 신고하세요(*Incorrectly detected*). |
| macOS: "앱이 손상됨" | `xattr -cr /Applications/SteamIdleAutomation.app` |

## 로그

📜 로그 탭 → *로그 파일 열기*. 모든 단계를 보려면 수준을 *전부*(`debug_log_level: all`)로 설정하세요. 비밀 정보는 자동으로 숨겨지므로 로그 일부를 [issue](https://github.com/Rheinwolf/steam-idle-automation/issues)에 공유해도 됩니다.
