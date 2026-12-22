# 설치

## 1. 알맞은 파일 고르기

[Releases](https://github.com/Rheinwolf/steam-idle-automation/releases)를 열고 시스템에 맞는 파일을 다운로드하세요(`X.Y.Z`는 버전):

| 시스템 | 파일 | 설명 |
|---|---|---|
| Windows – 두 프로그램 | `SteamIdleAutomation-vX.Y.Z-Windows-Setup.exe` | 두 프로그램과 두 아키텍처(x64/ARM64)를 위한 애니메이션 설치 프로그램 하나, 원하는 것을 체크 |
| Linux – 두 프로그램 | `…-Linux-Setup.run` | 두 프로그램용 Setup 하나: `sh <파일>`, Python, Flutter 또는 둘 다 선택; 새로 설치/업데이트 표시; 애니메이션, x86_64/ARM64 자동 선택 |
| macOS – 두 프로그램 | `…-macOS-Setup.dmg` | 두 앱을 디스크 이미지 하나에: 원하는 앱을 *응용 프로그램*으로 끌어 놓기 |
| Windows – Flutter | `…-Flutter-Dart-Setup.exe` / `…-Flutter-Dart-Portable.exe` | 설치 프로그램 / 설치 없는 단일 파일 |
| Windows – Python | `…-Python-Tkinter-Setup.exe` / `…-Python-Tkinter-Portable.exe` | 설치 프로그램 / 설치 없는 단일 파일 |
| Windows ARM64(예: Snapdragon) | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` | 창은 네이티브 ARM64, Steam 부분은 Windows의 x64 에뮬레이션에서 실행 |
| macOS (Apple Silicon) | `…-Python-Tkinter-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` | *응용 프로그램*으로 드래그 / 압축 해제 후 실행 |
| Linux x86_64 / Steam Deck | `…-linux-amd64.deb`, `…-linux-x86_64.tar.gz`, `…-linux-x86_64-Portable.AppImage` | 패키지 / `install.sh`가 든 압축 파일 / 단일 파일 |
| Linux arm64 | 같은 파일의 `arm64` 버전 | |
| Android | `…-Android.apk` | 휴대폰 앱, [휴대폰 리모컨](ko-Phone-Remote) 참고 |
| iPhone | `…-iOS-unsigned.ipa` | Sideloadly로 설치 |
| 소스 코드 | `steam-idle-automation-….zip` | `start.bat` / `./start.sh`로 실행 |

**Setup 아니면 Portable?** Setup = 다른 프로그램처럼 설치되며 시작 메뉴 항목과 제거 프로그램이 있습니다. Portable = 어디에든(USB 메모리에도) 둘 수 있는 단일 파일. 지우면 끝입니다.

## 2. 설치

- **Windows 설치 프로그램:** 두 번 클릭하고 Windows 확인(UAC)을 승인한 뒤 *마침*까지 *다음*을 클릭합니다. 나중에 더 새로운 설치 프로그램을 실행하면 그대로 업데이트됩니다. 라이선스와 폴더 페이지는 건너뛰고 *바탕 화면 바로 가기 유지*만 표시합니다(지금 바로 가기가 바탕 화면에 있으면 체크됨 – 해제하면 삭제). 프로그램이 실행 중이면 설치 프로그램이 먼저 묻고 종료합니다(부드럽게, 6초 뒤에는 강제로).
- **Windows 설치 프로그램(애니메이션):** `…-Windows-Setup.exe`는 프로그램마다 새로 설치인지 업데이트인지 보여 주고, 실행 중인 프로그램을 먼저 종료한 뒤 실시간 파일 목록과 함께 복사합니다. 애니메이션을 시작할 수 없으면(또는 `/VERYSILENT`) 기존 마법사가 실행됩니다. 표의 다른 모든 파일(개별 설치 프로그램, 포터블, macOS, Linux)은 릴리스 페이지의 `…-All-Files.zip`에 있습니다.
- **더 깔끔한 릴리스 페이지 (3.9.4):** 플랫폼마다 한 줄에 Setup 칸과 Portable 칸이 있습니다. 두 프로그램이 모두 들어 있는 `…-Portable.zip`이 플랫폼마다 새로 생겼습니다. Mac 및 iPhone 파일은 릴리스 후에 추가됩니다.
- **Linux Setup(.run):** `sh SteamIdleAutomation-vX.Y.Z-Linux-Setup.run`. 4.0.3부터 x86_64와 ARM64가 한 파일이며 Windows와 같은 애니메이션 창이 열립니다. 데스크톱이 없거나 창을 열 수 없으면 간단한 메뉴가 묻습니다(`--classic`은 항상 이 메뉴 사용). 프로그램마다 새로 설치/업데이트를 보여 주고, 무엇을 설치할지 묻고(창 또는 텍스트 메뉴), 실행 중인 프로그램을 먼저 닫은 뒤 홈 폴더에 설치합니다(`sudo` 불필요). 질문 없이: `--yes --all`(또는 `--python` / `--flutter`).
- **Windows Portable:** `.exe`를 더블클릭. SmartScreen이 경고할 수 있습니다("알 수 없는 게시자") – *추가 정보 → 실행*.
- **macOS:** `.dmg`를 열고 앱을 *응용 프로그램*으로 드래그. 첫 실행: 오른쪽 클릭 → **열기**(Apple 서명이 없음). 또는 터미널에서: `xattr -cr /Applications/SteamIdleAutomation.app`.
- **Linux .deb:** `sudo apt install ./SteamIdleAutomation-….deb`
- **Linux .tar.gz:** 압축을 풀고 `./install.sh` (`sudo` 불필요).
- **Linux AppImage:** 파일에 `chmod +x` (또는 *속성 → 실행 허용*) 후 더블클릭.

## 3. 그 밖에 필요한 것

- 실행 중이고 로그인된 **Steam 클라이언트**(아이들과 도전 과제용).
- 선택: 정확한 클라우드 플레이 시간을 위한 **Steam Web API 키** – [시작하기](ko-Getting-Started) 참고.
- 프로그램은 Steam 자체 `steamclient64.dll`(`steamclient.so` / `steamclient.dylib`)을 **자동으로** 사용합니다. 게임을 설치할 필요가 없습니다. 게임의 `steam_api64.dll`은 설정의 디버그 옵션일 뿐입니다.

## 업데이트

각 프로그램은 시작할 때 새 릴리스를 확인합니다(끌 수 있음: `check_updates`). 먼저 두 프로그램의 공통 변경 사항을, 그다음 자체 변경 사항을 보여 주며 자신의 파일만 내려받습니다.

**3.6.8부터 – 설치 프로그램 없이 몇 초 만에 업데이트:** 찾은 업데이트는 백그라운드에서 내려받습니다(`…-Update.zip`, 설정 `update_mode`). 그러면 **⟳ Update now**가 나타나고, 클릭 한 번으로 프로그램 파일을 교체해 몇 초 안에 앱을 다시 시작합니다. 실행 중인 플레이 시간 및 업적 게임은 계속 실행되며 새 버전이 이어받습니다. 포터블 사본은 첫 업데이트 때 옆의 `Steam Idle Automation (Python)` / `(Flutter)` 폴더로 옮겨집니다.

**3.9.3부터 – 모든 사용자용으로 설치한 경우(Program Files)에도:** Windows가 프로그램의 변경을 허용할지 한 번 묻습니다. *예*를 누르면 Setup 없이, 게임이 계속 실행되는 상태로 똑같이 업데이트됩니다. 데이터가 프로그램 바로 옆에 있는 사본과 소스에서 실행하는 사본은 계속 Setup이나 다운로드 페이지를 사용합니다.

**4.2.0 – 휴대폰 같은 자동 업데이트:** **세 단계:** 끄기, 내려받기만 하고 알림(지금까지와 같음), 스스로 설치. 실행 중인 게임은 계속 돌아갑니다. 창은 몇 초 동안 사라졌다가 있던 자리로 돌아오며, 숨겨져 있었다면 숨겨진 채로 남습니다. **적당한 순간:** 자동 설치는 한동안 프로그램을 쓰지 않을 때까지 기다립니다. PC 앞에 아무도 없을 때, 실행 중인 게임이 없을 때, 시작 직후에만, 또는 즉시로도 고를 수 있고 특정 시간대로 제한할 수도 있습니다. 먼저 *나중에* 버튼이 있는 알림이 나오며, 실패한 버전을 스스로 다시 시도하는 일은 없습니다. **언제, 얼마나 자주 찾는지:** 매분부터 몇 달에 한 번까지, 또는 정해진 요일과 시각에. 간격이 짧으면 최신 버전의 번호만 읽으므로 GitHub 제한에 걸리지 않습니다. **더 이상 Windows 질문 없음:** 모든 사용자용으로 설치했다면 설정에서 업데이트를 한 번만 허용하면 됩니다. 그러면 Windows 작업 스케줄러의 작업이 단 한 가지만 합니다. 이 프로그램의 완성된 최신 버전을 GitHub에서 내려받아 확인하고 교체합니다. 허용은 언제든 거둘 수 있고, 프로그램 자체는 계속 관리자 권한 없이 실행됩니다. **마지막 클릭:** 4.2.0으로 넘어가는 단계에는 아직 직접 클릭이 필요합니다. 모든 옵션은 `config.json`에 있습니다(`update_mode`, `update_check_*`, `update_install_when` 등).

**4.1.6 – 게임이 실행되는 동안 설치 프로그램으로 업데이트:** **게임은 계속 실행됩니다:** 게임이 실행 중일 때 새 Windows 또는 Linux 설치 프로그램을 시작할 수 있습니다. 프로그램은 게임을 넘겨주고 창만 닫으며, 설치 프로그램이 파일을 교체하면 새 버전으로 스스로 돌아와 게임을 다시 넘겨받습니다. **안전한 되돌림:** 프로그램이 응답하지 않거나 창이 두 개 열려 있으면 이전처럼 설치 프로그램이 묻고 먼저 프로그램을 닫습니다. 설치가 취소되거나 비정상 종료되어도 프로그램은 돌아옵니다. **다음 업데이트부터:** 실행 중인 프로그램이 4.1.6 이상이어야 합니다. 설치 프로그램으로 4.1.6으로 올릴 때는 마지막으로 한 번 닫힙니다.

**4.1.4 – 전체 변경 기록을 볼 수 있는 업데이트 창:** 빈 업데이트는 이제 없습니다: 새 릴리스는 Windows 파일보다 10~30분 먼저 GitHub에 올라옵니다. 그동안 프로그램은 다운로드 페이지만 보여 줄 수 있었습니다. 이제는 가장 최근에 완성된 버전을 받고, 더 새로운 버전을 만드는 중이라고 알리며, 스스로 다시 확인합니다. 모든 버전이 담긴 큰 창: 현재 버전 이후의 모든 버전이 먼저, 그 아래에 이전 버전이 나오며 검색할 수 있습니다. 업데이트가 없어도 열립니다(설정의 "변경 기록"). 사용 중인 언어로: 텍스트는 GitHub의 번역된 변경 기록에서 가져오며, 번역이 없으면 영어로 나옵니다. 캐시 폴더에 저장되어 오프라인에서도 읽을 수 있습니다.

## 제거

Windows: *설정 → 앱 → Steam Idle Automation (…) → 제거*. `문서/Steam Idle Automation`의 설정과 진행 상황은 남습니다. 모두 지우려면 그 폴더를 직접 삭제하세요.
