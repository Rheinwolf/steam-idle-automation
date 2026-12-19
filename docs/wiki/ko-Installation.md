# 설치

## 1. 알맞은 파일 고르기

[Releases](https://github.com/Rheinwolf/steam-idle-automation/releases)를 열고 시스템에 맞는 파일을 다운로드하세요(`X.Y.Z`는 버전):

| 시스템 | 파일 | 설명 |
|---|---|---|
| Windows – 두 프로그램 | `SteamIdleAutomation-vX.Y.Z-Combo-Setup.exe` | 둘을 위한 설치 프로그램 하나, 원하지 않는 것은 체크 해제 |
| Windows – Flutter | `…-Flutter-Dart-Setup.exe` / `…-Flutter-Dart-Portable.exe` | 설치 프로그램 / 설치 없는 단일 파일 |
| Windows – Python | `…-Python-Tkinter-Setup.exe` / `…-Python-Tkinter-Portable.exe` | 설치 프로그램 / 설치 없는 단일 파일 |
| macOS (Apple Silicon) | `…-Python-Tkinter-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` | *응용 프로그램*으로 드래그 / 압축 해제 후 실행 |
| Linux x86_64 / Steam Deck | `…-linux-amd64.deb`, `…-linux-x86_64.tar.gz`, `…-linux-x86_64-Portable.AppImage` | 패키지 / `install.sh`가 든 압축 파일 / 단일 파일 |
| Linux arm64 | 같은 파일의 `arm64` 버전 | |
| Android | `…-Android.apk` | 휴대폰 앱, [휴대폰 리모컨](ko-Phone-Remote) 참고 |
| iPhone | `…-iOS-unsigned.ipa` | Sideloadly로 설치 |
| 소스 코드 | `steam-idle-automation-….zip` | `start.bat` / `./start.sh`로 실행 |

**Setup 아니면 Portable?** Setup = 다른 프로그램처럼 설치되며 시작 메뉴 항목과 제거 프로그램이 있습니다. Portable = 어디에든(USB 메모리에도) 둘 수 있는 단일 파일. 지우면 끝입니다.

## 2. 설치

- **Windows Setup:** 더블클릭, Windows 확인 창(UAC) 승인, *마침*까지 *다음* 클릭. 나중에 새 Setup을 실행하면 프로그램만 업데이트되며 라이선스·폴더·바로가기 페이지는 건너뜁니다.
- **Windows Portable:** `.exe`를 더블클릭. SmartScreen이 경고할 수 있습니다("알 수 없는 게시자") – *추가 정보 → 실행*.
- **macOS:** `.dmg`를 열고 앱을 *응용 프로그램*으로 드래그. 첫 실행: 오른쪽 클릭 → **열기**(Apple 서명이 없음). 또는 터미널에서: `xattr -cr /Applications/SteamIdleAutomation.app`.
- **Linux .deb:** `sudo apt install ./SteamIdleAutomation-….deb`
- **Linux .tar.gz:** 압축을 풀고 `./install.sh` (`sudo` 불필요).
- **Linux AppImage:** 파일에 `chmod +x` (또는 *속성 → 실행 허용*) 후 더블클릭.

## 3. 그 밖에 필요한 것

- 실행 중이고 로그인된 **Steam 클라이언트**(아이들과 도전 과제용).
- 선택: 정확한 클라우드 플레이 시간을 위한 **Steam Web API 키** – [시작하기](ko-Getting-Started) 참고.
- Steam 라이브러리 파일(`steam_api64.dll` / `libsteam_api.dylib` / `libsteam_api.so`)은 설치된 게임에서 **자동으로** 찾습니다. 하나도 없으면 Steam 자체의 `steamclient64.dll`을 사용합니다.

## 업데이트

각 프로그램은 시작할 때 새 릴리스를 확인합니다(끌 수 있음: `check_updates`). 자신의 변경 사항만 보여 주고 자신의 Setup만 다운로드합니다.

## 제거

Windows: *설정 → 앱 → Steam Idle Automation (…) → 제거*. `문서/Steam Idle Automation`의 설정과 진행 상황은 남습니다. 모두 지우려면 그 폴더를 직접 삭제하세요.
