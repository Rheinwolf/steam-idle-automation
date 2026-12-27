# 명령줄 및 서버 모드 ⌨️

텍스트 명령으로 모든 것을 시작, 중지, 확인하거나 홈 서버 등에서 창 없이 프로그램을 실행할 수 있습니다. 그곳에서 Steam이 실행 중이고 로그인되어 있어야 합니다. 이 컴퓨터의 내 사용자 계정만 사용할 수 있습니다.

창을 자동차의 계기판이라고 생각하세요. 명령줄은 리모컨 키이고, 서버 모드는 계기판이 없는 같은 엔진입니다.

> Python 프로그램만 해당(1.5.5부터), Windows, macOS, Linux. 설정과 진행 상황은 창과 같습니다.

## 명령은 어디에 있나요?

*설정 → 명령줄 및 서버 모드*에 내 컴퓨터에 맞는 정확한 줄이 표시됩니다. 일반적으로:

| | 명령 |
|---|---|
| Windows (프로그램 폴더 안) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (소스 코드에서) | `python -m steam_idle.cli status` |

## 명령

| 명령 | 하는 일 |
|---|---|
| `steam-idle status` | 실행 중인 항목, 진행 정도, 완료 시점을 표시 |
| `steam-idle start playtime` | 플레이 시간 시작 |
| `steam-idle start achievements --yes` | 도전 과제 해제 시작, `--yes`가 있을 때만 |
| `steam-idle stop` | 한 기능 또는 전체 중지 |
| `steam-idle game 220` | 게임 하나를 시작하거나, 실행 중이면 중지 |
| `steam-idle slots 10` | 게임 10개를 동시에 실행 |
| `steam-idle list` | 게임 목록. `running`, `open`, `done`, `checked`도 가능 |
| `steam-idle log` | 최근 로그 표시 |
| `steam-idle remote on` | 휴대폰 리모컨을 켜고 주소, 코드, QR 코드를 표시 |
| `steam-idle relay show` | 밖에서 쓰는 휴대폰 리모컨: `setup`, `test`, `on`, `off`, `remove`도 있음 |
| `steam-idle relay pair` (2.7.2) | 어디서나 휴대폰을 페어링하는 QR 코드(`--no-qr`: 링크만) |
| `steam-idle notify-test` | Discord, Telegram, Home Assistant 또는 내 주소로 테스트 메시지 보내기(`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | 페어링된 휴대폰을 보여 줍니다. 한 대에는 `role`, `rename`, `remove`도 쓸 수 있습니다 |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | 설정 목록을 보거나 하나를 변경 |
| `steam-idle check` | Steam, 로그인, 데이터 폴더 확인 |
| `steam-idle quit` | 서버 모드를 끝내고 게임을 깔끔하게 종료 |

`--json`은 스크립트용 답을 출력하고, `--help`는 각 명령을 설명합니다.

## 스크립트용 종료 코드

| 코드 | 의미 |
|---|---|
| 0 | 완료 |
| 1 | 거부되었거나 오류 발생 |
| 2 | 잘못된 명령 |
| 3 | 창도 서버 모드도 실행 중이 아님 |
| 4 | Steam이 없거나 아무도 로그인하지 않음 |
| 5 | 프로그램이 이미 실행 중 |

## 서버 모드: 창이 전혀 없음

이 컴퓨터에서 Steam이 열려 있고 로그인되어 있어야 합니다. 그다음:

```bash
steam-idle serve playtime
```

나머지는 모두 설정에서 가져옵니다. 한 번만 쓰는 옵션은 `steam-idle serve --help`에 나옵니다. Steam이 닫히거나 로그아웃되면 서버는 일시 정지했다가 이후 저절로 계속합니다. *Ctrl+C* 또는 `steam-idle quit`으로 깔끔하게 끝냅니다.

`steam-idle serve playtime --playlist "Name"` 이름으로 플레이리스트를 시작합니다. `paid`는 유료 게임만, `library`는 전체 라이브러리입니다. (2.0.8) `free`는 무료 게임만, `free-first`와 `paid-first`는 한 종류씩 차례로 실행합니다. `touch`는 모든 게임을 몇 분씩 실행합니다. (3.0.3)

Linux에서 자동 시작: 아래 내용을 `~/.config/systemd/user/steam-idle.service`로 저장한 뒤 `systemctl --user enable --now steam-idle`을 실행하세요.

```ini
[Unit]
Description=Steam Idle Automation

[Service]
ExecStart=%h/.local/bin/steam-idle serve playtime
Restart=on-failure
TimeoutStopSec=60

[Install]
WantedBy=default.target
```

## Docker 🐳

1. [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml)을 내려받고 `docker compose up -d`로 시작합니다.
2. `docker compose logs`에 브라우저 창의 비밀번호가 나옵니다.
3. `http://localhost:6080/vnc.html`을 열고 Steam 설치에 동의한 뒤 "로그인 정보 저장"을 켜고 직접 로그인합니다. 프로그램은 이 단계를 절대 대신하지 않으며 비밀번호를 절대 보지 않습니다.
4. 이제부터는 저절로 작동합니다. 확인: `docker compose exec steam-idle steam-idle status`.
5. 업데이트: `docker compose pull && docker compose up -d`. Steam, 로그인, 진행 상황은 볼륨에 남습니다.

## 안 되는 것

- **실제 계정으로는 테스트하지 않음:** 시작, Steam 창, 로그인 페이지, 정상 종료는 컨테이너에서 테스트했습니다. 개발자의 테스트 기기에 Steam 계정이 없어 컨테이너 안에서의 로그인과 방치는 테스트하지 못했습니다.
- Steam 없이는 아무것도 되지 않습니다. 서버에서도 Steam이 실행 중이고 로그인되어 있어야 합니다. 가끔 Steam이 다시 로그인을 요구하면 3단계를 반복하세요.
- Free Packages와 트레이딩 카드는 브라우저 로그인을 사용하므로 창이 필요합니다.
- 이미지는 x86-64 프로세서가 필요합니다. 라즈베리 파이에서는 실행되지 않습니다.
- Steam은 자체 샌드박스를 만들기 때문에 컨테이너에 `seccomp=unconfined`가 필요합니다(Ubuntu 24.04에서는 `apparmor=unconfined`도). 그만큼 컨테이너의 벽이 조금 얇아집니다.

## 안전

- 이 컴퓨터와 내 사용자 계정만 명령줄을 사용할 수 있습니다.
- 도전 과제 해제에는 매번 `--yes`가 필요하며, 설정에서 완전히 금지할 수 있습니다.
- 포트 6080을 절대 인터넷에 열지 마세요. 들어온 사람은 내 Steam 계정 앞에 앉게 됩니다. 다른 컴퓨터에서는 `ssh -L 6080:localhost:6080 user@server`를 사용하세요.
- 키와 비밀번호는 절대 표시되지 않습니다. `steam-idle config set KEY --stdin`으로 입력하면 명령 기록에도 남지 않습니다.
