# <img src="../../../assets/icon.png" alt="" width="64" align="center"> Steam Idle Automation

> [!IMPORTANT]
> **이 앱이 만들어지는 방식**
>
> 모든 코드는 AI(Claude)가 작성했습니다. 저는 단 한 줄도 직접 쓰지 않았습니다. 아이디어, 기능, 디자인은 제 것입니다.
>
> 저는 프로그래밍을 할 줄 모르지만, 이 앱을 개발하고 테스트하는 일이 정말 즐겁습니다.
>
> 왜 만들었을까요? 비슷한 도구는 대부분 텍스트, 터미널, 설정 파일 위주입니다. 저는 누구나 이해할 수 있는 제대로 된 화면과 휴대폰 원격 제어까지 모두 갖춘 앱을 원했습니다.
>
> **여러분의 도움을 진심으로 환영합니다!** 오류를 찾았거나 아이디어가 있거나 더 나은 표현을 알고 계신가요? 번역도 AI가 작성하므로 여러분의 언어로 된 수정 제안이 큰 도움이 됩니다. [Discord 서버](https://discord.gg/tMVYPW7TgJ)나 [도움말 및 문의](SUPPORT.md)에 있는 방법으로 알려 주세요. 어떤 도움이든 기쁘게 받겠습니다.
>
> **🐞 [오류 신고](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) · 💡 [아이디어 제안](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) · 🌍 [번역 고치기](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) · 💬 [토론 시작](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general)**

<!-- badges:start -->
[![Build](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/release.yml?branch=main&label=Build&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/release.yml?query=branch%3Amain)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/tests.yml?branch=main&label=Tests&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/tests.yml?query=branch%3Amain)
[![Updated](https://img.shields.io/github/last-commit/Rheinwolf/steam-idle-automation/main?label=Updated&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/commits/main)
[![Downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![License](https://img.shields.io/github/license/Rheinwolf/steam-idle-automation?label=License&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/blob/main/LICENSE)

[![Languages](https://img.shields.io/badge/Languages-22-blue?logo=googletranslate&logoColor=white)](https://github.com/Rheinwolf/steam-idle-automation/tree/main/docs/i18n)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20Android%20%7C%20iOS-8a2be2)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Wiki](https://img.shields.io/badge/Read-wiki-ff69b4?logo=github)](https://github.com/Rheinwolf/steam-idle-automation/wiki)

[![Stable](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?label=Stable&logo=github&color=blue)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: released](https://img.shields.io/github/release-date/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/latest/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)

[![Newest build](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?include_prereleases&sort=semver&label=Newest%20build&logo=github&color=orange)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: released](https://img.shields.io/github/release-date-pre/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: downloads](https://img.shields.io/github/downloads-pre/Rheinwolf/steam-idle-automation/latest/total?sort=semver&label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
<!-- badges:end -->

> 🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · **한국어** · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md)

> ℹ️ 이 문서는 번역본입니다. 영어 원문이 기준입니다.

**본인의** Steam 라이브러리를 위한 GUI 기반 올인원 도구 모음입니다. 플레이 시간을 쌓고, 원하는 속도로 업적을 해제하며(선택 사항, 기본값은 꺼짐), 무료 Steam 패키지를 받고, 그 밖에도 다양한 Steam 도우미 기능을 제공합니다. 게임을 실제로 실행하지 않고, 터미널도 필요 없으며, 설정 파일을 직접 편집할 필요도 없습니다. Windows, macOS(Apple Silicon), Linux용 하나의 프로그램이며, 선택 사항인 휴대폰 리모컨(Android/iOS)이 있습니다.

> ✅ **최신 릴리스 ([GitHub Releases](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)) – Windows x64, macOS Apple Silicon (ARM64), Linux x86_64 및 Linux ARM64.** 4개 플랫폼용 네이티브 패키지(Windows `.exe`, macOS ARM64 `.dmg`, Linux `.tar.gz` + `.deb`), 로컬/Web API 라이브러리, 플레이 시간·도전 과제(7가지 정렬)·미니 브라우저 Free Packages 및 공유 폴더 `Documents/Steam Idle Automation`을 지원합니다.

<!-- tour:start -->
## 📸 안을 들여다보기

<a href="../../../docs/screenshots/ko/playtime.webp"><img src="../../../docs/screenshots/ko/playtime.webp" alt="플레이타임" width="100%"></a>

**플레이타임:** 최대 30개의 게임이 동시에 실행됩니다. 초록색 줄은 실행 중이고, 막대는 목표까지 얼마나 남았는지, 위쪽 타일은 언제 모두 끝나는지 알려 줍니다.

<table>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/ko/achievements.webp"><img src="../../../docs/screenshots/ko/achievements.webp" alt="도전 과제" width="100%"></a><br>
<b>도전 과제</b><br>
게임마다 도전 과제가 몇 개 남았는지 볼 수 있습니다. 잠금 해제는 기본적으로 꺼져 있으며, 속도와 순서는 직접 정합니다.
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/ko/free-packages.webp"><img src="../../../docs/screenshots/ko/free-packages.webp" alt="무료 패키지" width="100%"></a><br>
<b>무료 패키지</b><br>
무료 Steam 패키지를 찾아 Steam의 한도 안에서 백그라운드로 받습니다. 무엇을 받을지는 오른쪽 필터가 정합니다.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/ko/statistics.webp"><img src="../../../docs/screenshots/ko/statistics.webp" alt="통계" width="100%"></a><br>
<b>통계</b><br>
총 플레이타임과 다음 목표까지의 카운트다운, 등급, 예상 달성일을 보여 줍니다.
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/ko/designs.webp"><img src="../../../docs/screenshots/ko/designs.webp" alt="디자인" width="100%"></a><br>
<b>디자인</b><br>
준비된 디자인 10가지 또는 나만의 색상. 한 번 클릭하면 창이 바로 바뀝니다.
</td>
</tr>
</table>

<sub>그림을 클릭하면 크게 볼 수 있습니다. 그림 속 게임과 숫자는 지어낸 것입니다.</sub>
<!-- tour:end -->

## PC용 프로그램은 하나

Steam Idle Automation은 Windows, macOS, Linux용 **하나의 프로그램**이며 어디서나 같은 창을 씁니다.

| | 🐍 **Steam Idle Automation** |
|---|---|
| Windows | `…-Setup.exe` / `…-Portable.exe` |
| Windows ARM64 | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` |
| macOS | `…-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` |
| Linux | `…-linux-….tar.gz` / `.deb` / `-Portable.AppImage` |
| 변경 내역 | [CHANGELOG.md](CHANGELOG.md) · [CHANGELOG-Python.md](CHANGELOG-Python.md) |

2.7.0까지의 버전이 업데이트를 찾을 수 있도록 두 업데이트 파일 `…-Python-Tkinter-…-Update.zip`에만 옛 이름이 남아 있습니다. Tkinter 자체는 2.2.8부터 없습니다.

**🧩 시스템마다 하나의 Setup:** Windows `…-Windows-Setup.exe`(애니메이션, x64/ARM64 자동 선택), Linux `…-Linux-Setup.run`(애니메이션, x86_64/ARM64 자동 선택, `sh <파일>`로 실행), macOS `…-macOS-Setup.dmg`. 위 표의 모든 개별 파일(Setup, Portable, 패키지)은 릴리스 페이지의 `…-All-Files.zip`에 있습니다.

**🎒 Linux와 Mac용 포터블:** `…-linux-x86_64-Portable.AppImage`(또는 `-arm64-`)는 파일 하나입니다. 실행 가능하게 만들고(`chmod +x` 또는 *속성 → 실행 허용*) 더블클릭하면 끝, 설치가 필요 없습니다. Mac에서는 `…-macos-arm64-Portable.zip`의 압축을 풀고 `SteamIdleAutomation.app`을 실행하세요(처음에는 Apple 서명이 없으므로 오른쪽 클릭 → **열기**).

프로그램이 스스로 업데이트를 찾습니다. 1.2.5부터 Setup 없이 몇 초 만에 업데이트됩니다. `…-Update.zip`을 백그라운드에서 내려받고, **⟳ Update now**를 누르면 게임이 계속 실행되는 동안 교체합니다.

**PC용 Flutter 프로그램은 종료되었습니다:** 마지막 버전은 v2.2.8이며 [전용 페이지](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8)에서 계속 받을 수 있습니다. 설치된 프로그램은 계속 작동하지만 더 이상 업데이트를 받지 않습니다. 설정과 진행 상황은 공유되므로 이 릴리스의 프로그램을 설치하고 이어서 쓰면 됩니다. 휴대폰 앱은 유지되며 모든 릴리스에 포함됩니다.

## 주요 기능

- Steam Web API(`IPlayerService/GetOwnedGames`, 플레이한 무료 게임 포함)를 통해 전체 Steam 라이브러리를 불러옵니다.
- 게임마다 보이지 않는 백그라운드 프로세스를 시작합니다. 이 프로세스는 `steam_api64.dll`(`ctypes`를 통한 Steamworks Flat API)로 게임의 AppID를 사용해 Steam에 등록되므로, Steam은 게임을 "실행 중"으로 표시하고 플레이 시간을 집계합니다.
- **선택 사항:** 게임의 모든 도전 과제를 달성 처리합니다(**기본값: 꺼짐**).
- 각 게임을 설정 가능한 시간(기본값: 12시간) 동안 실행한 뒤 정상적으로 종료합니다.
- 최대 30개 게임 동시 실행(Steam 제한은 32개), 변경 가능.
- 이미 완료한 게임(진행 상황이 저장되므로 중단 후 나중에 이어서 할 수 있음), 플레이 시간 한도를 넘은 게임, 제외 목록(기본값: CS2, Dota 2, TF2, PUBG, Apex 레전드, Rust, 레인보우 식스 시즈, GTA V 등 멀티플레이/안티치트 게임)을 건너뜁니다.
- 실시간 로그 창, 상태 표시줄, `config.json`에 설정 저장, `start.bat` 더블 클릭으로 실행.

## 요구 사항

- Windows 10 또는 11
- [Python 3.10 이상](https://www.python.org/downloads/)(설치 시 **"Add python.exe to PATH"** 체크)
- 실행 중이며 로그인된 Steam 클라이언트
- Steam Web API 키와 SteamID64(아래 참고)
- `steam_api64.dll` 사본(아래 참고 – Valve 소유이므로 이 저장소에는 **포함되어 있지 않습니다**)

## 로컬 모드(API 키 없음) vs Steam Web API 키

| 항목 | ⚡ 로컬 Steam 클라이언트만 사용(키 없음) | ✔ Steam Web API 키 + 로컬 캐시 *(권장)* |
|---|---|---|
| **설정** | 설정 불필요 – 즉시 시작, `loginusers.vdf`에서 계정 자동 감지 | <https://steamcommunity.com/dev/apikey>에서 무료 키 발급 |
| **비공개 Steam 프로필** | ✅ 게임 세부 정보가 비공개여도 작동 | ❌ *게임 세부 정보 → 공개* 필요 |
| **라이브러리 완성도** | 로컬 캐시된 보유·무료 게임, 앱 및 도구(`packageinfo.vdf` / `appinfo.vdf`) | 전체 Web API + 로컬 캐시 결합(누락 없음) |
| **플레이 시간 정확도** | **이 PC**에 동기화된 로컬 플레이 시간(`localconfig.vdf`) | ✅ 모든 PC / Steam Deck 기준 정확한 **클라우드 플레이 시간** |
| **사전 도전 과제 수** | `appcache/stats/*.bin`에 캐시된 게임만 표시(그 외 `?`) | ✅ 모든 게임의 정확한 `달성 / 전체`(약 3초), 100% 완료 게임 자동 건너뜀 |
| **아이들링 및 달성 해제** | ✅ 100% 동일(실행 중인 Steam 클라이언트 + `steam_api64.dll`) | ✅ 100% 동일(실행 중인 Steam 클라이언트 + `steam_api64.dll`) |

## 설치(단계별)

1. **다운로드:** 프로젝트 페이지에서 초록색 **Code** 버튼 → **Download ZIP**을 클릭하거나, [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases)에서 최신 ZIP을 내려받아 원하는 폴더에 압축을 풉니다.
2. **`steam_api64.dll` 준비:** Steam 라이브러리 폴더(예: `C:\Program Files (x86)\Steam\steamapps\common`)를 열고, 설치된 아무 게임 폴더에서 `steam_api64.dll`을 찾아 도구 폴더(`start.bat` 옆)에 **복사**합니다.
3. **API 키 발급:** <https://steamcommunity.com/dev/apikey>를 열고 로그인한 뒤, 도메인 이름에 `localhost`를 입력하고 약관에 동의한 후 **등록**을 클릭합니다. 키는 비밀로 유지하세요.
4. **SteamID64 확인:** Steam 클라이언트 오른쪽 위의 이름 → **계정 세부 정보**를 클릭합니다. `7656119…`로 시작하는 17자리 숫자가 SteamID64입니다.
5. **실행:** `start.bat`을 더블 클릭합니다. API 키와 SteamID64를 입력하고 **Test (2 min)**를 클릭해 Steam이 게임을 실행 중으로 표시하는지 확인한 다음, **Show list**로 처리할 게임과 소요 시간을 확인하고, 마지막으로 **Start**를 클릭합니다. 창은 언제든 닫을 수 있으며, 실행 중인 게임은 정상적으로 종료되고 다음 실행 시 중단한 곳부터 이어서 진행합니다. 인터페이스 없이 빠르게 테스트하려면 계속 `test_worker.bat`을 사용할 수 있습니다.

## 📱 휴대폰 리모컨 (0.5.7 신규)

휴대폰 브라우저에서 프로그램을 제어하세요 – 앱 스토어도, 계정도, 클라우드도 필요 없습니다.

1. **PC에서:** *설정 → 휴대폰 리모컨 → 켜기*. QR 코드와 8자리 페어링 코드가 나타납니다.
2. **휴대폰에서 (같은 Wi-Fi):** 카메라로 QR 코드를 스캔합니다. 처음 실행할 때 Windows가 방화벽을 물으면 *액세스 허용*을 클릭하세요.
3. **앱처럼:** iPhone: *공유 → 홈 화면에 추가*; Android: *앱 설치*.

진행률과 남은 시간이 담긴 개요, ⏱ 플레이 시간·🏆 도전 과제·🎁 Free Packages 시작/정지, 검색이 되는 목록, 한 번의 탭으로 개별 게임 제어, 동시 실행 게임 수, 로그와 알림(게임이 목표 도달, 패키지 추가, 실행 완료)을 사용할 수 있습니다.

- **외출 중:** PC와 휴대폰에 [Tailscale](https://tailscale.com/)을 설치하고 *Tailscale*로 표시된 주소(100.x.x.x)를 사용하세요.
- **보안:** 기본값은 꺼짐. 모든 요청에 페어링 코드가 필요하고, 10번 틀리면 해당 주소가 1분간 잠기며, *새 코드*는 모든 휴대폰의 연결을 끊습니다. 도전 과제는 휴대폰에서 확인한 뒤에만 시작됩니다.
- **암호화(0.7.7 신규):** 연결은 PC가 직접 만든 인증서를 쓰는 HTTPS이며, 앱이 QR 코드로 지문을 확인하므로 중간의 누구도 엿듣거나 PC를 사칭할 수 없습니다. *새 인증서*: *안 함*, *시작할 때마다*, *X일/주마다* – 페어링된 휴대폰이 스스로 넘겨받습니다. 브라우저는 인증서마다 한 번 경고합니다(자체 서명). 정상입니다.
- **개발자:** 향후 네이티브 앱용 API는 [docs/REMOTE_API.md](../../REMOTE_API.md)에 설명되어 있습니다.

### 📱 Android 및 iPhone용 휴대폰 앱 (0.6.5 신규)

브라우저 페이지 대신 진짜 앱 – 같은 기능에 QR 스캐너, 여러 PC, 백그라운드 알림이 더해졌습니다. 휴대폰마다 네이티브 앱: Android는 구글의 Material 3 Expressive와 Kotlin, iPhone은 Liquid Glass와 SwiftUI(`mobile/`)를 사용하며, 모든 릴리스에 PC 프로그램과 같은 버전 번호로 포함됩니다.

- **Android:** 릴리스에서 `SteamIdleAutomation-vX.Y.Z-Android.apk`를 내려받아 열고 *알 수 없는 앱 설치*를 한 번 허용하세요. 업데이트는 이전 버전 위에 설치됩니다.
- **iPhone:** `SteamIdleAutomation-vX.Y.Z-iOS-unsigned.ipa`를 내려받아 [Sideloadly](https://sideloadly.io/)와 본인 Apple ID(무료)로 설치하세요. Apple은 이런 앱을 7일 동안 실행하도록 허용하며, Sideloadly가 PC에서 실행 중이면 자동으로 갱신합니다.
- **페어링:** PC에서 *설정 → 휴대폰 리모컨*을 켜고, 앱에서 *PC 추가 → QR 코드 스캔*을 누르세요.
- **알림 – 휴대폰 앱에서 바로 (2.3.7):** 휴대폰 앱이 PC와 자체 연결을 유지합니다. 집에서는 직접, 밖에서는 내 우편함을 통해 연결됩니다. 이를 위해 Android에 작은 무음 알림이 표시되며 숨길 수 있습니다. 무엇을 알릴지 고를 수 있습니다. 실제 푸시에는 유료 Apple 개발자 계정과 내 Cloudflare 우편함에 넣을 키가 필요합니다. 그때까지는 앱이 언제 확인할지 iOS가 정하므로 알림이 늦을 수 있습니다.
- **휴대폰으로 푸시 메시지 (1.8.8):** 게임이 목표에 도달했거나, 모두 끝났거나, 무언가 멈췄거나, 새 무료 패키지가 추가되면 이제 밖에서도 휴대폰 앱을 켜 두지 않고 메시지를 받습니다. Apple은 Sideloadly로 설치한 앱에 푸시를 허용하지 않으므로 무료 앱 *ntfy*(iPhone 및 Android)가 메시지를 받습니다. 켜고, ntfy에 비공개 채널을 한 번 입력하고, 테스트를 보내면 됩니다.

## 🤖 AI 어시스턴트 (MCP) (1.1.0 신규)

목록을 클릭하며 다니는 대신 AI에게 물어보세요: *“내 라이브러리는 얼마나 진행됐어?”*, *“거의 끝난 게임 10개는?”*, *“Free Packages가 왜 일시 정지됐어?”*, *“가격 목표는 어떻게 작동해?”* – 허용하면 *“플레이 시간 멈춰”*도 됩니다.

이 프로그램은 **MCP**(Model Context Protocol)를 사용합니다. Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio 등 많은 앱이 이해하는 개방형 표준입니다. 모든 AI에 인터페이스 하나 – 따로 만들 필요가 없습니다.

1. *설정 → AI 어시스턴트(MCP) → AI 어시스턴트 허용.*
2. **Claude 연결** → **Claude에서 확장 프로그램 열기**을(를) 클릭하고 Claude에서 *설치*를 확인하세요. 다른 AI 앱: **다른 AI 앱…**에서 앱을 고르고 표시된 텍스트를 복사하세요.
3. 창에 램프 세 개가 있으며, Claude가 연결되면 세 번째가 초록색이 됩니다. Claude에게 물어보세요: *"내 Steam 라이브러리는 얼마나 진행됐어?"*

- **항상 (읽기 전용):** 세 모드의 상태와 남은 시간 · 큰 목록(수천 개 게임)을 이름·상태·진행률·시간·남은 도전 과제로 검색 · 목록 통계 · 모든 목록에서 게임 찾기 · 로그(비밀 정보 제거) · 이벤트(실행 완료, 목표 도달, 패키지 추가) · 22개 언어로 된 이 설명서.
- **「제어 허용」 시에만:** 플레이 시간·도전 과제·Free Packages 시작/중지 · 라이브러리 다시 불러오기 · 동시 게임 수 · 게임 하나 시작/중지. 도전 과제는 채팅에서 당신의 *예*가 추가로 필요합니다: AI가 먼저 물어봐야 합니다.
- **기본값은 꺼짐.** 제어는 별도의 두 번째 스위치입니다(한 번 확인).
- **127.0.0.1에서만** 대기 – 네트워크나 인터넷에서는 접근할 수 없습니다.
- Steam Web API 키, 로그인 쿠키, 휴대폰 코드나 그 비밀 값은 절대 넘기지 않습니다. 로그 줄은 필터링됩니다.
- 📖 [Wiki: AI 어시스턴트 (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/ko-AI-Assistants) · [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md) · [Claude plugin](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin)

## ⌨️ 명령줄 및 서버 모드 (1.5.5 신규)

텍스트 명령으로 모든 것을 시작, 중지, 확인하거나 홈 서버 등에서 창 없이 프로그램을 실행할 수 있습니다. 그곳에서 Steam이 실행 중이고 로그인되어 있어야 합니다. 이 컴퓨터의 내 사용자 계정만 사용할 수 있습니다.

```bash
steam-idle status
steam-idle start playtime
steam-idle serve playtime
```

- **Docker 이미지:** `ghcr.io/rheinwolf/steam-idle-automation:server`에는 Steam과 로그인용 브라우저 창이 들어 있습니다. 로그인은 직접 합니다. 컨테이너 안에서의 로그인과 방치는 아직 실제 계정으로 테스트하지 않았습니다.
- 📖 [Wiki: 명령줄 및 서버 모드](https://github.com/Rheinwolf/steam-idle-automation/wiki/ko-Command-Line-and-Server)

## 로드맵

| 버전 | 내용 | 상태 |
|---|---|---|
| 0.0.1 | 첫 커밋: README가 담긴 저장소 | ✅ |
| 0.0.2 | 프로젝트 골격, 라이선스, 문서, 번역 | ✅ |
| 0.0.3 | 수정: SHA-256 저장소용 릴리스 워크플로 | ✅ |
| 0.0.4 | 백그라운드 워커(`ctypes`를 통한 `steam_api64.dll`, 여러 SDK 버전 지원, 선택적 도전 과제) | ✅ |
| 0.0.5 | Tkinter GUI, 라이브러리 불러오기, 필터, 대기열, 진행 파일, `start.bat` | ✅ |
| 0.0.6 | 실시간 개요를 갖춘 현대적인 다크 인터페이스: 실행 중인 게임, 남은 시간, 진행 막대 | ✅ |
| 0.0.7 | 목표 플레이 시간: 각 게임은 목표를 살짝 넘길 때까지만 실행, 짧은 것부터 | ✅ |
| 0.0.8 | ‘업적만’ 모드: 플레이 시간을 쌓지 않고 업적 해제 | ✅ |
| 0.0.9 | 라이브러리 전체: 무료 라이선스, 설치된 앱/도구, 직접 입력한 AppID, 필터, 라이브러리 전체 진행률 | ✅ |
| 0.1.0 | 전체 로컬 Steam 라이브러리(`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), `steam_api64.dll` 자동 탐색, 포터블 및 설치형 `.exe` | ✅ |
| 0.1.1 | 수정: GitHub Actions의 Windows 릴리스 간단 테스트 | ✅ |
| 0.1.2 | 수정: Steam SDK 1.35–1.49 DLL에서 도전 과제(ISteamClient 사용) | ✅ |
| 0.1.3 | 도전 과제 속도 조절(게임당 최대 개수 + 초 간격) 및 선택 가능한 공유 데이터 폴더(`Documents\Steam Idle Automation`) | ✅ |
| 0.1.4 | 전체 도전 과제 개요(`해제됨 / 전체`, 진행률 막대, 미완료/완료 게임, 실시간 업데이트) | ✅ |
| 0.1.5 | 현재 모드를 아는 시작 버튼, 도전 과제 속도 미리 보기 | ✅ |
| 0.1.6 | 도전 과제 전용 동시 실행 게임 수 설정(기본 1), 플레이 시간과 독립 | ✅ |
| 0.1.7 | 선택적 API 키(즉시 실행 로컬 Steam 모드 + 장단점 비교, 키 입력 시 하이브리드 유지) | ✅ |
| 0.1.8 | 미설치 게임의 Steam 잔여물 자동 정리(빈 `shadercache` 및 레지스트리), UI 안내 및 원클릭 Steam 재시작 | ✅ |
| 0.1.9 | **🎁 무료 패키지 및 자동 파이프라인:** 상세 검색·필터(전체 / 데모 제외 / 도전 과제 / SteamDB 가져오기) → 추가(백그라운드 50/시간 루프) → 새로고침 → 도전 과제 → 플레이 시간 | ✅ |
| 0.2.0 | **🎁 무료 패키지 실시간 개요 & 도전 과제 많은 순 정렬:** 6열 실시간 표(사유/세부정보), `🏆 도전 과제 많은 순`, CookieJar 수정, 세션 확인 및 정확한 쿨다운 감지 | ✅ |
| 0.2.1 | **🎁 개요 내 Free Packages 통합, 설정 정리 및 쿨다운 자동 테스트:** 개요 안의 컴팩트 뷰(`⏱` / `🏆` / `🎁`), 세션·파이프라인을 설정으로 이동, 60초마다 자동 해제 확인 및 처음부터 누락 없이 재시작 | ✅ |
| 0.2.2 | **공유 32슬롯 풀, 독립 시작/중지, `0 = 끄기`/무한 모드 및 모든 Free Packages 실시간 스트리밍 + 캐시:** 플레이타임·도전과제·Free Packages 개별 제어(`32/32` 경고 포함), 기타 탭의 기존 도전과제 체크 제거, `x/50` 제한 없이 전 항목 실시간 정렬 및 `free_cache.json` 캐시 | ✅ |
| 0.2.3 | **3개 모든 모드의 학습형 ETA (`eta_stats.json`):** 플레이타임·도전과제·Free Packages의 남은 시간 및 완료 예정 시각 표시(수 시간~수일간의 실제 리듬을 학습해 점점 정확해짐) + 라이브 스캔 ETA | ✅ |
| 0.2.4 | **가상화 전체 목록 테이블(`VirtualTable`, 66,000+행 60 FPS):** 450행 제한 제거 – `#` 순번 열과 실시간 범위로 모든 Free Packages 스크롤 + 라이브러리 테이블 가상화 및 `packageinfo.vdf` 캐시 | ✅ |
| 0.2.5 | **자동 새로고침(시작 및 실행 중) + 대기 모드:** 시작 시 항상 갱신, 실행 중 주기적 갱신(기본 3분) 및 Free Packages 수령 시 자동 깨우기, 완료 후 수동 중지 전까지 **⏸ Standby** 대기 | ✅ |
| 0.2.6 | **중단 없는 100% Free Packages 스캐너:** 실시간 카운트다운 `HTTP 429` 자동 재개·적응형 속도 조절 및 `5xx` / `IncompleteRead` / 중간 빈 페이지 자동 재시도로 10,000~66,000+개 끝까지 스캔 | ✅ |
| 0.2.7 | **행 강조 + 더블클릭 Steam 열기, 워커 UTF-8 수정 및 100% 스캔:** 클릭 시 행 강조·더블클릭으로 Steam 이동, `cp1252` 충돌 수정, 중복 없는 결정적 `Released_DESC` 스캔 + 비차단 세션 만료 경고 | ✅ |
| 0.2.8 | **내장 Steam 미니 브라우저 로그인 및 24시간 자동 갱신(`steam_login.py`):** 원클릭 `🌐 Steam Login`으로 F12 없이 `sessionid` + `steamLoginSecure` 자동 수집 + 백그라운드 24시간 자동 갱신 | ✅ |
| 0.2.9 | **미니 브라우저 Windows 11 Edge 수정:** 호환 계층 재실행 조기 취소(`--edge-skip-compat-layer-relaunch`) 해결, CDP 추적·`Browser.close` 깔끔 종료 및 Steam 홈 이동 | ✅ |
| 0.3.0 | **설정 가능한 연속 디버그 로깅 (`debug_log.py`):** 3단계(**끔** / **중요 항목만** / **전체 상세**, `worker --debug`·HTTP/CDP/풀/크래시 포함), 재시작마다 빈 줄로 구분되는 단일 `steam_idle.log`, 민감 정보 자동 마스킹 및 **📜 로그** 도구 모음 | ✅ |
| 0.3.1 | **쿨다운 안전 3회 거부 자동 건너뛰기 및 클릭 가능한 «건너뜀 ↗» 상세 창:** 지역 제한/오류 패키지를 쿨다운 외 3회 확인 거부 시 자동 건너뛰고(순환 테스트) 사유를 `claimed_free.json`에 저장하며 **추가됨** 아래 **`X 건너뜀 ↗`** 클릭으로 필터·검색·Steam 열기·**↻ 재시도** 지원 | ✅ |
| 0.3.2 | **항상 보이는 크고 선명한 스크롤바:** 25,000~100,000+ 행에서도 최소 10% 손잡이 높이(`virtual_table.py`), 약 19px 고대비 상시 표시 스타일 및 **📜 로그** 탭 상시 스크롤바 | ✅ |
| 0.3.3 | **우클릭 수동 건너뛰기 메뉴:** **🎁 Free Packages** 행 우클릭으로 건너뛰기/취소, Steam 열기, ID 복사 지원 — 쿨다운 중에도 즉시 반영되며 **`X 건너뜀 ↗`**에 **👤 수동 건너뜀**으로 표시 | ✅ |
| 0.3.4 | **연속 3+ 차단 패키지 클러스터 대응 전체 목록 무작위 검증:** 3회 연속 `HTTP 500` 후 쿨다운 진입 전 전체 목록에서 최대 2개의 새 무작위 패키지 검증(10+ 연속 차단 게임도 멈추지 않고 자동 스킵, 쿨다운 프로브도 무작위) | ✅ |
| 0.3.5 | 실패한 무작위 확인은 원래 자리로 돌아감(멈춘 초록색 행 없음), 더 알아보기 쉬운 표 색상 | ✅ |
| 0.3.6 | 도전 과제 순서 선택(7가지 모드 + 실시간 섞기) | ✅ |
| 0.3.7 | 도전 과제 표가 시작 대기열과 1:1로 일치, 우클릭 "다시 확인" | ✅ |
| 0.3.8 | 크로스플랫폼 안정 버전: Windows x64, macOS Apple Silicon, Linux x86_64 및 ARM64 | ✅ |
| 0.3.9 | 어두운 Windows 제목 표시줄, 깔끔한 드롭다운, 우클릭으로 개별 항목 시작/받기 | ✅ |
| 0.4.0 | Free Packages가 새 게임을 플레이 시간과 도전 과제로 실시간 전달 | ✅ |
| 0.4.1 | 수정: 최대화한 창을 닫아도 뒤에 있는 창이 클릭되지 않음 | ✅ |
| 0.4.2 | 새 에디션: 네이티브 Flutter/Dart 데스크톱 앱 | ✅ |
| 0.4.3 | Flutter 에디션: Python 앱의 모든 기능과 회귀 테스트 | ✅ |
| 0.4.4 | Flutter 에디션: 모든 설정, 표지 캐시, 전체 디버그 로그, Windows 설치 프로그램 | ✅ |
| 0.4.5 | Free Packages: 실시간 통계, 그 자리에서 스캔 설정, 8가지 정렬 | ✅ |
| 0.4.6 | Free Packages 목록 수정: 도전 과제, 정렬, 일시 정지 이유, 이름, AppID, 선택 | ✅ |
| 0.4.7 | Flutter: 저장만 되던 설정이 이제 실제로 작동, 안전 확인 질문, "목록 보기"와 "세션 테스트" | ✅ |
| 0.4.8 | Flutter: 우클릭 메뉴, 전체 건너뜀 목록, 설명 문구, 전용 데이터 폴더, 상점 스캔 순서 | ✅ |
| 0.4.9 | 영어와 독일어 Flutter 앱(언어 전환 포함) | ✅ |
| 0.5.0 | Python 앱: Free Packages 목록 순서, 상태 탭, 클릭 가능한 타일 | ✅ |
| 0.5.1 | Steam이 거부하는 게임은 도전 과제 실행 중 건너뜀 | ✅ |
| 0.5.2 | Python과 Flutter용 별도 설치 프로그램, 올바른 버전 표시 | ✅ |
| 0.5.3 | Python/Tkinter와 Flutter/Dart가 두 개의 독립 프로그램으로 | ✅ |
| 0.5.4 | 라이브러리 전체를 다시 찾음(Steam의 새 분할 appinfo 캐시) | ✅ |
| 0.5.5 | 플레이 시간 순서(남은 시간이 적은 것부터)와 목표에서 확실한 정지 | ✅ |
| 0.5.6 | 시작 순서대로 하나의 목록, 도전 과제 탭, Flutter Portable을 하나의 EXE로 | ✅ |
| 0.5.7 | 📱 두 프로그램 모두를 위한 휴대폰 리모컨 | ✅ |
| 0.5.8 | 두 프로그램용 콤보 Setup, 모든 Setup이 업데이터 역할도 함 | ✅ |
| 0.5.9 | 모든 표 열에 검색 상자 | ✅ |
| 0.6.0 | Steam의 실제 무료 라이선스 한도, HTTP 403 수정, 84개 결과 코드 전체 | ✅ |
| 0.6.1 | Linux(AppImage)와 macOS(ZIP)용 포터블 버전 | ✅ |
| 0.6.2 | Steam 계정의 보유 게임, 받기 전 사전 확인, 무시/찜 목록 필터 | ✅ |
| 0.6.3 | 보호된 도전 과제는 건너뜀, 환불 보호 | ✅ |
| 0.6.4 | Steam 로그인 쿠키를 Windows 자격 증명 관리자에 저장 | ✅ |
| 0.6.5 | 📱 Android와 iPhone용 휴대폰 앱 | ✅ |
| 0.6.6 | Free Packages: 무료 배포만, 체험판은 정말로 끔 | ✅ |
| 0.6.7 | 게임별 도전 과제 보기: 도전 과제를 하나씩 달성하거나 잠금 | ✅ |
| 0.6.8 | 자연스러운 달성: 흔한 것부터, 무작위 휴식 | ✅ |
| 0.6.9 | 감시 모드: 기간 한정 무료 배포를 자동으로 받음 | ✅ |
| 0.7.0 | 무료 라이선스 정리 | ✅ |
| 0.7.1 | 트레이딩 카드 모으기 | ✅ |
| 0.7.2 | 직접 플레이하는 동안 아이들 일시 정지 | ✅ |
| 0.7.3 | Steam 자체의 steamclient64.dll 사용 | ✅ |
| 0.7.4 | 여러 Steam 키를 한 번에 등록 | ✅ |
| 0.7.5 | 찜 목록과 할인 알림 | ✅ |
| 0.7.6 | 디스크 공간과 설치 | ✅ |
| 0.7.7 | 암호화된 휴대폰 리모컨(인증서 고정 TLS) | ✅ |
| 0.7.8 | 세이브 파일 관리자 | ✅ |
| 0.7.9 | 실행 중인 게임에 현재 실행이 두 번 표시되지 않음 | ✅ |
| 0.8.0 | 선택형 라이브러리 정리, 더 똑똑한 무료 라이선스 정리 | ✅ |
| 0.8.1 | 당신의 리듬을 배우는 다단계 남은 시간 예측 | ✅ |
| 0.8.2 | 검증된 라이브러리의 인증서(자체 암호화 없음) | ✅ |
| 0.8.3 | 아이들 목표 "시간당 가격" | ✅ |
| 0.8.4 | 검증된 업데이트, 더 안전한 리모컨, 코드 스캔 검토 | ✅ |
| 0.8.5 | 계정 가치가 포함된 통계 대시보드 | ✅ |
| 0.8.6 | 커뮤니티 규칙, 템플릿, 17개 언어 위키 | ✅ |
| 0.8.7 | 완전한 위키: 17개 언어로 12페이지 | ✅ |
| 0.8.8 | 위키를 잠시 되돌림 | ✅ |
| 0.8.9 | 인터넷 장애 후에도 Free Packages 계속 진행 | ✅ |
| 0.9.0 | 완전한 위키: 17개 언어로 12페이지 | ✅ |
| 0.9.1 | PC와 함께 자동 시작, 재시작 후 이어서, 휴대폰 오프라인 알림 | ✅ |
| 0.9.2 | 본편 없는 DLC와 모드를 인식 | ✅ |
| 0.9.3 | 무료 본편 우선, 유료 게임 건너뜀, "건너뛴 항목 다시 시도" 수정 | ✅ |
| 0.9.4 | 보호된 도전 과제 다시 시도, Free Packages 다시 불러오기 대화 상자 | ✅ |
| 0.9.5 | Free Packages 캐시를 읽기 쉽게 저장(한 줄에 하나) | ✅ |
| 0.9.6 | 보호된 도전 과제를 전용 탭의 메뉴에서 다시 시도 | ✅ |
| 0.9.7 | 검색 중에도 정직한 카운터, 대화 상자가 앱 창 위에 열림 | ✅ |
| 0.9.8 | 무료 라이선스가 없는 모든 상점 페이지에 명확한 이유 | ✅ |
| 0.9.9 | Setup이 실행 중인 프로그램을 먼저 닫고, 바탕 화면 바로 가기를 유지, Design Alpha 디자인 | ✅ |
| 1.0.0 | 앞서 해보기 인식, 활성화 한도는 Steam이 결정 | ✅ |
| 1.0.1 | Design Alpha Setup이 복사 중인 파일 목록을 실시간 표시 | ✅ |
| 1.0.2 | 두 앱 모두 충돌에 안전한 저장, 릴리스 게이트 | ✅ |
| 1.0.3 | 패키지를 목록에 표시된 순서대로 받음 | ✅ |
| 1.0.4 | 모든 릴리스가 자신을 시작한 커밋을 정확히 빌드 | ✅ |
| 1.0.5 | Steam 한도에서 잘못된 "세션 만료"가 더 이상 없음 | ✅ |
| 1.0.6 | 넓은 화면에서 설정 페이지를 최대 3열로 표시 | ✅ |
| 1.0.7 | 세 가지 모드 모두의 전체 남은 시간 | ✅ |
| 1.0.8 | 결합 목표, 실행 중 목표를 실시간으로 변경 | ✅ |
| 1.0.9 | Steam 프로필과 같은 도전 과제 수(끌 수 있음) | ✅ |
| 1.1.0 | 🤖 AI 어시스턴트(MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … 가 프로그램을 읽고 (선택적으로) 제어 가능 | ✅ |
| 1.1.1 | "Claude Desktop 연결"이 새 Claude 데이터 폴더를 찾음 | ✅ |
| 1.1.2 | 시계 옆에서 계속 실행(개요가 있는 트레이 아이콘), 창 위치 기억 | ✅ |
| 1.1.3 | Steam 프로필 확인을 설정에서 설명하고 다시 시작 가능, 프로필 숫자 수정 | ✅ |
| 1.1.4 | 로드맵이 다시 완전해짐, 모든 릴리스가 GitHub 배포가 됨 | ✅ |
| 1.1.5 | 자체 부트로더와 파일 정보(게시자 Rheinwolf)를 갖춘 Windows .exe, Defender 오탐 감소 | ✅ |
| 1.1.6 | 모든 릴리스가 패키지도 갖추고, 이전 릴리스도 배포로 기록됨 | ✅ |
| 1.1.7 | 모든 JSON 파일을 읽기 쉽게 A–Z / 0–∞ 순으로 정렬, 새 항목은 제자리에 | ✅ |
| 1.1.8 | 두 프로그램 모두 네이티브 Windows ARM64 다운로드 제공(Steam 워커는 x64 유지) | ✅ |
| 1.1.9 | Steam 카탈로그 전체 캐시(업데이트 / 다시 만들기)와 캐시 전용 폴더 | ✅ |
| 1.2.0 | 카탈로그가 모든 앱(체험판, DLC, 모드 …)을 상점 정보와 통계 창과 함께 색인 | ✅ |
| 1.2.1 | 하나의 공통 변경 기록: 공통 변경은 한 번만 | ✅ |
| 1.2.2 | Windows로 암호화한 페어링, 일회용 코드, PC 다시 찾기, 직접 정한 TOTP 비밀번호, 앱 시작 화면 | ✅ |
| 1.2.3 | Flutter 수정: 이전 설정 암호화가 더 이상 config.json을 막지 않음 | ✅ |
| 1.2.4 | 두 프로그램을 위한 애니메이션 Windows 설치 프로그램 하나 (x64/ARM64), 개별 파일은 ZIP 하나에 | ✅ |
| 1.2.5 | 설치 프로그램 없이 몇 초 만에 업데이트: 백그라운드 다운로드, 클릭 한 번, 게임은 계속 | ✅ |
| 1.2.6 | Flutter 프로그램 Linux·macOS 지원, Linux(.run)와 macOS(.dmg)용 Setup 각각 하나 | ✅ |
| 1.2.7 | Steam 로그인이 업데이트 후에도 유지, 로그인 창을 닫아도 버튼이 멈추지 않음 | ✅ |
| 1.2.8 | Steam 프로필 확인이 다시 전체 카탈로그 대상 (수 먼저, 429는 늦춤) | ✅ |
| 1.2.9 | 어디서나 Steam 자체 steamclient64.dll이 기본값(게임 DLL = 디버그 옵션) | ✅ |
| 1.3.0 | 모든 배포가 자신의 버전을 표시, 빠짐 없음 | ✅ |
| 1.3.1 | 모든 캐시를 하나의 SQLite 파일로 (steam_cache.db), 설정에서 캐시 관리 | ✅ |
| 1.3.2 | 1.3.1의 완전한 Windows 릴리스(Flutter 테스트를 Windows에서도 실행) | ✅ |
| 1.3.3 | 두 프로그램 모두 항상 최신 SQLite, 캐시 관리에 버전 표시 | ✅ |
| 1.3.4 | 캐시 관리 실시간·정확, 모든 종류를 담는 Free Packages 캐시 | ✅ |
| 1.3.5 | 풀 리퀘스트마다 미리보기 Windows 설치 프로그램 (릴리스 전 테스트) | ✅ |
| 1.3.6 | 모든 시스템에서 모든 비밀 정보 AES-256 암호화 + 이사 패키지 (Argon2id) | ✅ |
| 1.3.7 | 통계 및 도전 과제 편집기 (SAM/SGI처럼 값 변경, 백업, 20개 옵션) | ✅ |
| 1.3.8 | 아이들 일정: 각 기능이 돌아가는 시간(규칙, 기능별, 기간) | ✅ |
| 1.3.9 | Ludusavi 데이터베이스의 Steam Cloud 밖 세이브 위치 | ✅ |
| 1.4.0 | Python 화면 17개 언어 지원, 시스템 언어를 따름 | ✅ |
| 1.4.1 | 세이브 편집기(JSON/INI/XML/plist/SQLite/레지스트리/16진수, 변경 전마다 백업, 22개 옵션) | ✅ |
| 1.4.2 | Liquid Glass(iOS 26)를 지원하는 네이티브 iPhone 앱, 새 앱 아이콘, 디자인 옵션 26개 | ✅ |
| 1.4.3 | Flutter 화면 17개 언어 지원, 시스템 언어를 따름 | ✅ |
| 1.4.4 | 수정: Python 버전에서 "업데이트 확인"을 누르면 창이 멈춤 | ✅ |
| 1.4.5 | 수정: Free Packages가 더 이상 출시되지 않은("출시 예정") 게임을 표시하지 않음 | ✅ |
| 1.4.6 | 캐시와 Steam 카탈로그를 한곳에, 프로필 확인이 더 이상 라이브러리부터 다시 시작하지 않음 | ✅ |
| 1.4.7 | 전용 세이브 탭: 라이브러리 전체 검색, 한 번의 클릭으로 세이브 편집·백업·열기; 오른쪽 클릭 → 세이브 편집 | ✅ |
| 1.4.8 | 수정: 대화 상자 뒤의 창도 마우스 휠로 스크롤되던 문제 | ✅ |
| 1.4.9 | 상점 검색 탭: Steam 카탈로그 전체, 필터, 프리셋, 보유 게임 숨기기 | ✅ |
| 1.5.0 | 업데이트 창에 공통 변경 사항 표시, 모든 사용자 설치에서도 원클릭 업데이트 | ✅ |
| 1.5.1 | Free Packages: 평가, 태그, 언어 세부 필터, 플레이테스트, 플레이 중 일시 정지 | ✅ |
| 1.5.2 | 다른 기기(예: Steam Deck)에서 플레이하는 동안 아이들 일시 정지 | ✅ |
| 1.5.3 | 규칙에 따라 저절로 채워지는 컬렉션(데모, 100 %, 장르, 태그, 평가 등), 미리보기와 백업 포함 | ✅ |
| 1.5.4 | 실제 플레이 같은 해제 속도: 전 세계 해제율 또는 친구의 공개 프로필에서 가져온 순서와 간격 | ✅ |
| 1.5.5 | 명령줄과 창 없는 서버 모드, 그리고 Steam이 포함된 Docker 이미지 | ✅ |
| 1.5.6 | Flutter 프로그램에도 AI 도우미; 모든 릴리스에 진짜 Claude 플러그인; 램프가 있는 연결 창 | ✅ |
| 1.5.7 | 알아보기 쉬운 세이브, 20개 게임용 치트 메뉴, 자체 GitHub 저장소의 모드(오프라인 게임만) | ✅ |
| 1.5.8 | 디자인, 회전하는 빛, 부드러운 스크롤을 갖춘 새 Python 창 (Qt), 기존 창도 계속 사용 가능 | ✅ |
| 1.5.9 | 비밀번호 없이 내 Steam 계정 전환, 계정마다 자체 목록과 설정 | ✅ |
| 1.6.0 | Linux용 애니메이션 Setup 하나로: 두 프로그램, x86_64와 ARM64를 한 파일에 | ✅ |
| 1.6.1 | 트레이딩 카드, 보관함, 커뮤니티 장터를 한 창에: 가격, 보석 가치, 부족한 카드, 내가 동의해야만 판매 | ✅ |
| 1.6.2 | Steam 이벤트 도우미: 할인이 무료로 주는 것, 남은 것, 날짜와 알림, 원하면 맞춤 대기열까지 | ✅ |
| 1.6.3 | 스크린샷 관리(백업, 복원, 내보내기, 추가)와 창작마당 파일, 제거한 게임의 찌꺼기 포함 | ✅ |
| 1.6.4 | 방치 목표 “게임을 깨는 데 필요한 시간만큼”(IGDB 또는 직접 입력한 시간)과 라이브러리 열 | ✅ |
| 1.6.5 | 라이브러리에서 가장 빠른 100 %, 도전 과제별 공략 검색, 해제 기록 차트 | ✅ |
| 1.6.6 | 비어 있는 도전 과제 자리를 플레이 시간에 사용 | ✅ |
| 1.6.7 | Flutter 프로그램: 업데이트 직후 바로 사용 가능, 실행 중인 게임 계속 표시, 올바른 모니터에서 창 열림 | ✅ |
| 1.6.8 | 빠진 게임 이미지를 Steam과 SteamGridDB에서 채우기, Python 라이브러리 목록에 이미지 | ✅ |
| 1.6.9 | Steam 가족: 소유자가 표시된 빌린 게임과 신중한 방치 규칙 | ✅ |
| 1.7.0 | 모든 새 기능을 함께 테스트: 공유 자리, 작은 창, 남아 있던 독일어 텍스트 수정 | ✅ |
| 1.7.1 | 전체 변경 기록을 내 언어로 보여 주는 업데이트 창, 완성되지 않은 릴리스는 건너뜀 | ✅ |
| 1.7.2 | 새 창: 부드러운 스크롤, 기다림 없는 필터, 미리 불러온 이미지, 창을 바꿔도 게임이 계속 실행됨 | ✅ |
| 1.7.3 | 게임이 실행되는 동안 설치 프로그램으로 업데이트 | ✅ |
| 1.7.4 | 원하면 Steam 상점 전체의 이미지를 미리 불러오기: 크기를 먼저 측정, 일시 중지와 계속 | ✅ |
| 1.7.5 | 라이선스가 없는 게임은 계속 열림으로 남지 않고 확인됨으로 처리 | ✅ |
| 1.7.6 | 모든 게임 목록 맨 왼쪽에 행 번호, 스크롤할 때 위치 확인용 | ✅ |
| 1.7.7 | 자동 업데이트: 끄기, 내려받기만 또는 스스로 설치, 찾는 시간도 직접 정하고 Windows 질문도 없음 | ✅ |
| 1.7.8 | Steam 이미지 서버 이전 후에도 상점 이미지를 다시 불러오고, 오류에 진짜 이유를 표시 | ✅ |
| 1.7.9 | 정돈되고 간결한 새 창: 독립된 메뉴 항목, 가운데 설정, 목록과 창의 확대/축소 | ✅ |
| 1.8.0 | 자동 업데이트가 더 이상 Free Packages를 기다리지 않으며, Free Packages는 이후 멈춘 곳에서 이어짐 | ✅ |
| 1.8.1 | Steam 로그인을 저장하지 않아도 업데이트 후 Free Packages가 이어짐 | ✅ |
| 1.8.2 | 플레이 시간을 한 번만 계산: 업데이트, 중지, 일시정지 후에도 올바른 시간 | ✅ |
| 1.8.3 | 모든 폴더를 하나의 개요에서: 각각 원하는 위치로, 안전하게 복사하고 비교해 이동 | ✅ |
| 1.8.4 | 새 무료 패키지가 Steam 변경 목록에서 실시간으로 들어와 대기열 맨 앞에 섭니다 | ✅ |
| 1.8.5 | 업데이트를 찾는 대신 푸시로 알림 받기, 고정 확인 시각은 제거 | ✅ |
| 1.8.6 | 업데이트 후 창이 최소화되어 있었더라도 최대화된 상태로 원래 모니터에 돌아옴 | ✅ |
| 1.8.7 | 프로그램이 실행되는 동안 시계 옆 아이콘이 항상 있음 | ✅ |
| 1.8.8 | 앱을 닫아도 휴대폰으로 오는 푸시 메시지와 PC가 조용해지면 울리는 알람 | ✅ |
| 1.8.9 | 카드 장터: 최고 구매 주문, 내 판매 등록의 새 가격, 부스터 팩 만들기와 열기, 커뮤니티 로그인 수리 | ✅ |
| 1.9.0 | 상점 검색과 모음집 규칙에 클리어 시간, Steam Deck, ProtonDB, 템플릿 “마스터함”과 “중단함” | ✅ |
| 1.9.1 | SteamCardExchange 봇이 가진 없는 카드를 배지에 링크와 함께 표시(거래 제안은 보내지 않음) | ✅ |
| 1.9.2 | Steam Deck: Decky 플러그인이 게임 모드에서 방치 상태를 보여 주고 PC를 시작하거나 중지 | ✅ |
| 1.9.3 | 기본 페이지가 된 보관함: 거르고, 보호하고, 쓰지 않는 것을 모두 판매 | ✅ |
| 1.9.4 | 감시선: Steam이 플레이 시간을 더하지 않거나 시간이 다르면 앱이 스스로 알아챔 | ✅ |
| 1.9.5 | 통계 페이지의 순위 사냥꾼: 총 플레이 시간, 다음 목표까지 실시간 카운트다운, 나만의 칭호 | ✅ |
| 1.9.6 | 매일 아침 휴대폰으로 보고서: 어제 이후의 시간, 새 무료 게임, 도전 과제, 오류 | ✅ |
| 1.9.7 | 버튼 하나로 모두 중지, 다른 버튼은 프로그램까지 완전히 종료 | ✅ |
| 1.9.8 | 올해 돌아보기: 시간, 근무, 추천서가 담긴 내 PC의 인사 기록, 기록된 데이터만 사용 | ✅ |
| 1.9.9 | 직접 33번째 게임을 시작하면 알림, 방치 중인 게임이 자리를 내줄 수 있음 | ✅ |
| 2.0.0 | Steam 로그인이 제때 자동 갱신되고, 만료되면 Free Packages만 대기 | ✅ |
| 2.0.1 | 클래식 창에도 랭킹 헌터, 어디서나 같은 총 플레이 시간, Steam 한도를 내 언어로 설명 | ✅ |
| 2.0.2 | 메모리 대폭 절약: Steam 카탈로그가 RAM에 한 번만, 원하면 사용 중인 부분만 남습니다 | ✅ |
| 2.0.3 | 휴대폰에서 Steam 로그인: 한 번 누르면 Steam 앱이 열리고 Free Packages가 계속됩니다 | ✅ |
| 2.0.4 | Python 프로그램의 더 빠른 시작: 창, 개요, 실행 중인 게임 먼저, 나머지는 하나씩 | ✅ |
| 2.0.5 | iPhone 앱: 모든 카드와 게임이 페이지를 열고, iOS 27 디자인, 실시간 현황, 위젯, Siri. Android에도 같은 페이지 | ✅ |
| 2.0.6 | iPhone 앱 이름이 이제 *Idle Remote*, PC 없는 데모, TestFlight와 AltStore PAL 준비 | ✅ |
| 2.0.7 | Python 프로그램의 부드러운 새 창: 디자인, 페이지, 목록이 바로 반응하고 실행 중인 게임은 초록색으로 표시 | ✅ |
| 2.0.8 | 멈출 때까지 실행되는 최대 32개 게임의 플레이리스트와 유료 게임만 모드 | ✅ |
| 2.0.9 | PC 조명(RGB): 키보드, 마우스, 팬이 창의 회전 조명을 보여 줌 | ✅ |
| 2.1.0 | 플레이 시간 목록에 전체, 남음, 완료, 건너뜀 탭 추가, 항상 실시간 | ✅ |
| 2.1.1 | 새 게임당 가격으로 저렴한 게임 패키지를 검색하고, 표시한 게임을 한꺼번에 Steam 장바구니에 담기 | ✅ |
| 2.1.2 | 랭킹 헌터에 Steam Ladder: 세계, 지역, 국가에서의 내 순위와 다음에 앞지를 사람 | ✅ |
| 2.1.3 | 폴더 이동: 막대가 계속 움직임; 창은 프로그램이 있는 곳에 열림; 전체 변경 기록을 오프라인으로 | ✅ |
| 2.1.4 | 모든 창이 함께 쓰는 이미지 저장소; 게임 목록, 찜 목록, 보관함, 가격이 시작 직후 표시; 모든 캐시를 한 표에 | ✅ |
| 2.1.5 | Windows를 새로 설치한 뒤 예전 데이터 폴더 연결: 알아보고 합치며 아무것도 덮어쓰지 않음 | ✅ |
| 2.1.6 | 밖에서 VPN 없이 휴대폰 리모컨: 자신의 무료 Cloudflare 계정에 있는 우편함을 통해; Tailscale도 단계별 도움말과 함께 계속 선택 가능 | ✅ |
| 2.1.7 | 직접 게임을 시작하면 방치 중인 게임이 스스로 자리를 내주어 32개 유지, 업데이트 후 33개 문제 해결 | ✅ |
| 2.1.8 | 실행 중 도전 과제를 한 번만 계산, 플레이 시간과 상태 줄이 열린 보기에 맞음, 클래식 창이 끊김 없이 그려짐 | ✅ |
| 2.1.9 | 패키지 카탈로그: Steam의 모든 패키지를 캐시 데이터베이스에 저장하고 Steam의 변경 목록으로 최신 상태 유지 | ✅ |
| 2.2.0 | 변경 기록: 완성되지 않은 버전이 표시되고, 이전의 어떤 버전으로도 되돌릴 수 있음 | ✅ |
| 2.2.1 | 도전 과제 탭의 표: 라이브러리, 무료 패키지, Steam의 모든 게임과 각각 Steam 프로필이 세는 수 | ✅ |
| 2.2.2 | 휴대폰 리모컨: 주소 목록에서 Cloudflare의 역할과 설정 여부를 알려 줌 | ✅ |
| 2.2.3 | 휴대폰 리모컨: 집과 밖을 카드 하나로, 고정 주소, 사용 중인 길 표시 | ✅ |
| 2.2.4 | 휴대폰 앱: 기본 PC로 바로 열림, 목록 끄기 가능, 연결 경로 표시 | ✅ |
| 2.2.5 | 새 README: 배지, 앱 아이콘과 그림 | ✅ |
| 2.2.6 | 휴대폰 앱: PC까지 왕복 밀리초를 보여 주는 핑 버튼, 앱 버전을 탭하면 변경 내역 | ✅ |
| 2.2.7 | 공유 자리: 목표에서 가장 먼 게임이 일시 정지하고, 거의 끝난 게임은 다시 시작한 뒤에도 기다리지 않음 | ✅ |
| 2.2.8 | PC 프로그램의 창은 Qt 창 하나뿐; 클래식 창과 PC용 Flutter 프로그램은 작별 릴리스로 공개 | ✅ |
| 2.2.9 | PC용 프로그램은 하나, 1부: Flutter 프로그램은 더 이상 빌드되지 않습니다 | ✅ |
| 2.3.0 | PC용 프로그램은 하나, 2부: 소스 코드 삭제 | ✅ |
| 2.3.1 | PC용 프로그램은 하나, 3부: 나머지 삭제 | ✅ |
| 2.3.2 | PC용 프로그램은 하나: Flutter 프로그램은 더 이상 포함되지 않고 휴대폰 앱은 유지 | ✅ |
| 2.3.3 | 핑 기록: 모든 측정을 양방향으로 PC에 보관하고 휴대폰 앱에 표시 | ✅ |
| 2.3.4 | README의 새 그림: PC용 프로그램은 하나 | ✅ |
| 2.3.5 | 눈에 잘 띄는 업데이트: 제목 표시줄 버튼, 카운트다운이 있는 Windows 알림, 창이 없는 동안의 카드 | ✅ |
| 2.3.6 | 일상 사용에서 발견한 문제: 사용 중인 파일, Steam이 거부하는 게임, 장터 로그인 | ✅ |
| 2.3.7 | ntfy 없이 휴대폰 앱에서 바로 알림: Android는 즉시, iPhone은 준비됨 | ✅ |
| 2.3.8 | 보관함을 계속 저장: 내용, 가격, 가격 변화, 원하면 Steam 장터 전체까지 | ✅ |
| 2.3.9 | 변경 내역을 열 때 창이 더 이상 멈추지 않습니다 | ✅ |
| 2.4.0 | 보관함 아이템별 기록: 몇 개 있었고 얼마였는지, 그리고 언제였는지 | ✅ |
| 2.4.1 | 이름은 이제 둘뿐: 데스크톱 앱과 휴대폰 앱 | ✅ |
| 2.4.2 | 보관함을 불러오는 동안 창이 더 이상 멈추지 않고, Steam 장터는 무엇을 기다리는지 알려 줍니다 | ✅ |
| 2.4.3 | 앱 전체의 모든 캐시 설정이 설정의 한곳에 정리되었습니다 | ✅ |
| 2.4.4 | 원하면 Steam 장터의 모든 아이템 가격 기록을 저장하고, 내 아이템과 전체 장터의 업데이트 주기를 따로 설정 | ✅ |
| 2.4.5 | 없는 DLC의 도전 과제가 더 이상 실행을 막지 않으며, 나머지가 어느 DLC에 있고 얼마인지 보여 줍니다 | ✅ |
| 2.4.6 | Free Packages가 모든 게임의 무료 DLC를 찾아 바로 뒤이어 추가합니다 | ✅ |
| 2.4.7 | Free Packages가 다시 올바르게 셉니다: 이미 목록에 있는 패키지가 더는 “아직 불러오지 않음”으로 나오지 않습니다 | ✅ |
| 2.4.8 | 휴대폰 앱: 미니 터미널이 된 로그 | ✅ |
| 2.4.9 | 랭킹 헌터: 유료 게임만 비교, iPhone에서 실시간 시간 표시 | ✅ |
| 2.5.0 | Android 앱: Pixel 스타일로 처음부터 새로 제작 | ✅ |
| 2.5.1 | 인터넷 끊김: 게임은 계속 실행되고, 이후 앱이 Steam과 비교하며, 휴대폰의 안내판이 결과를 보여 줍니다 | ✅ |
| 2.5.2 | Android 앱이 변경 기록 바로 옆에서 스스로 업데이트하고, iPhone 앱은 새 버전을 알려 줍니다 | ✅ |
| 2.5.3 | 멈춤 감소: Free Packages, 인벤토리, 통계가 더 이상 창을 붙잡지 않습니다 | ✅ |
| 2.5.4 | 실제 프로필에 따른 해제 속도: 여러 프로필, 게임별 미리보기와 전용 프로필, 조용한 밤 | ✅ |
| 2.5.5 | Steam 외 게임의 세이브와 Windows 레지스트리 세이브의 더 안전한 백업 | ✅ |
| 2.5.6 | 번개 시작: 개요가 준비되는 즉시 창이 열리고, 다른 페이지는 한가할 때 이어집니다 | ✅ |
| 2.5.7 | 휴대폰 관리: 페어링된 모든 휴대폰 목록, 휴대폰별 권한(보기 전용, 제어, 관리자), 한 대씩 로그아웃 | ✅ |
| 2.5.8 | PC와 휴대폰 사이의 메신저: 개인 채팅과 그룹 채팅, 종단 간 암호화 | ✅ |
| 2.5.9 | 막대와 개별 목표가 있는 도전 과제 세트, 수동 해제도 달성할 수 없는 것은 건너뜁니다 | ✅ |
| 2.6.0 | Discord, Telegram, Home Assistant 또는 내 주소로 알림, 각각 알림 종류 선택과 테스트 버튼 제공 | ✅ |
| 2.6.1 | Steam 장터 아이템 관심 목록, PC와 휴대폰으로 가격 알림 | ✅ |
| 2.6.2 | 창을 열거나 닫을 때 드물게 발생하던 충돌 해결 | ✅ |
| 2.6.3 | iPhone 앱: 데모에서 메신저가 작동하고, 키체인이 닫혀 있으면 알려 줌 | ✅ |
| 2.6.4 | Epic, GOG, Prime Gaming의 무료 게임을 종료일과 스토어 링크와 함께 보여 주고 알림 | ✅ |
| 2.6.5 | 남는 트레이딩 카드를 친구와 일대일로 교환 | ✅ |
| 2.6.6 | 자폭 모드: 라이브러리 전체를 한꺼번에 | ✅ |
| 2.6.7 | 수정: 설정의 잘못된 제목 | ✅ |
| 2.6.8 | 연간 결산에 Steam Replay 페이지: 앱의 숫자 옆에 Steam이 집계한 숫자 | ✅ |
| 2.6.9 | 수정: Mac의 자폭 모드 | ✅ |
| 2.7.0 | 수정: Windows 작업 표시줄과 시작 메뉴에 항목 하나만 | ✅ |
| 2.7.1 | 수정: 이미 끝난 프로그램 때문에 Setup이 포기하지 않습니다 | ✅ |
| 2.7.2 | 어디서나 휴대폰 페어링: 모바일 데이터로도, VPN을 켠 채로도 | ✅ |
| 2.7.3 | iPhone이 자기 이름을 표시하고, 고른 소수점 자릿수가 어디서나 적용됩니다 | ✅ |
| 2.7.4 | 휴대폰의 로그가 실시간이며 원하는 만큼 길게 | ✅ |
| 2.7.5 | Android 앱: 이전 버전으로 돌아가기와 새 이름 | ✅ |
| 2.7.6 | 총 플레이 시간을 소수점 20자리까지, 아토초까지 나누어 표시 | ✅ |
| 2.7.7 | 이제 휴대폰에서도 연간 결산을 볼 수 있습니다 | ✅ |
| 2.7.8 | Steam 페이지에서 게임이 어디까지 왔는지 보여 주는 브라우저 확장 프로그램 | ✅ |
| 2.7.9 | 아이들 중에는 PC가 잠들지 않고, 모두 끝나면 절전으로 들어갈 수 있습니다 | ✅ |
| 2.8.0 | 주사위가 내 라이브러리에서 오늘 할 게임을 골라 줍니다 | ✅ |
| 2.8.1 | 출시 달력이 찜 목록의 게임이 언제 나오는지 보여 줍니다 | ✅ |
| 2.8.2 | 휴대폰 앱: Android 7.0에서 GitHub에 다시 연결 | ✅ |
| 2.8.3 | 휴대폰 앱: 로그를 불러오는 중에 더 이상 끊기지 않습니다 | ✅ |
| 2.8.4 | 랭킹 헌터: 깔끔한 카운트다운, 두 번째 목표, 일 단위 합계 | ✅ |
| 2.8.5 | 인터넷 끊김을 확인 처리하고 기록을 보고, 모든 IP 주소까지 | ✅ |
| 2.8.6 | 감시선: 얼마나 부족한지, 원인과 해결 방법 | ✅ |
| 2.8.7 | 휴대폰 앱: Android 휴대폰이 모델명을 표시합니다 | ✅ |
| 2.8.8 | 휴대폰이 다른 휴대폰을 연결할 수 있음 | ✅ |
| 2.8.9 | 휴대폰 리모컨: 모든 것을 한눈에 보이는 한 페이지에, QR 코드도 하나로 | ✅ |
| 2.9.0 | Android 앱: PC 없는 데모, Google Play 준비 완료 | ✅ |
| 2.9.1 | 설정 도우미: 가장 중요한 설정을 단계별로 | ✅ |
| 2.9.2 | 순위 사냥꾼: 상위 100위보다 훨씬 아래에서도 다음 순위를 모두 표시 | ✅ |
| 2.9.3 | 휴대폰 앱: 긴 값이 더 이상 글자를 짓누르지 않음 | ✅ |
| 2.9.4 | 휴대폰 목록: Android 보안 업데이트는 얼마나 오래되었을까? | ✅ |
| 2.9.5 | 메신저: 모든 기기에서 같은 설정 | ✅ |
| 2.9.6 | 알림: 29개 대신 하나로, 설정도 깔끔하게 | ✅ |
| 2.9.7 | 메신저뿐 아니라 모든 기기에서 같은 설정 | ✅ |
| 2.9.8 | 프로그램 설정을 휴대폰에서 | ✅ |
| 2.9.9 | 휴대폰 앱: 데모가 더 이상 실제 PC와 섞이지 않음 | ✅ |
| 3.0.0 | Steam Ladder를 한 번의 탭으로 다시 조회, 휴대폰과 PC에서 | ✅ |
| 3.0.1 | 순위 사냥꾼: 순위와 시간을 한 목록에, 숫자 카드를 맨 위에 | ✅ |
| 3.0.2 | 자폭 모드: 설치된 게임을 진짜로 실행, 휴대폰에서는 시작할 수 없음 | ✅ |
| 3.0.3 | 무료 게임과 유료 게임을 차례로 실행하고, 첫 목록도 직접 선택 | ✅ |
| 3.0.4 | 남은 트레이딩 카드를 한 번에, 카드가 도착하면 알림 | ✅ |
| 3.0.5 | 모든 모드에서 같은 크기의 목록, 그리고 온전한 행만 | ✅ |
| 3.0.6 | 변경마다 번호 하나, 그리고 도움말 및 문의 페이지 | ✅ |
| 3.0.7 | 총 플레이 시간이 목표에 도달하면 작은 축하, PC와 휴대폰에서 | ✅ |
| 3.0.8 | 한 게임의 플레이 시간 순위 따라잡기 계산기 | ✅ |
| 3.0.9 | 방치에 드는 전기 요금 | ✅ |
| 3.1.0 | Android: 홈 화면 위젯 | ✅ |
| 3.1.1 | PC에게 할 일을 말하세요: 휴대폰 앱의 음성 명령 | ✅ |
| 3.1.2 | 내 플레이 시간을 Steam 친구들과 비교 | ✅ |
| 3.1.3 | iPhone: 위젯이 Android를 따라잡았습니다 | ✅ |
| 3.1.4 | Android와 iPhone 앱이 같은 수준으로 | ✅ |
| 3.1.5 | 휴대폰 설정을 새로 정리, 처음부터 어디서나 똑같이 | ✅ |
| 3.1.6 | 바로 모두 바꾸는 대신 저장 버튼 | ✅ |
| 3.1.7 | 플레이 시간을 전용 페이지에서 블록으로 구성 | ✅ |
| 3.1.8 | 보안 경고를 점검하고 취약점을 수정 | ✅ |
| 3.1.9 | 플레이 시간 계획과 휴대폰 앱 수정 | ✅ |
| 3.2.0 | 잃어버린 100 %: 새 도전 과제가 생긴 완료 게임 | ✅ |
| 3.2.1 | 휴대폰에서도 친구와 플레이 시간 비교 | ✅ |
| 3.2.2 | 모든 목록에서 게임을 하나씩 숨기기 | ✅ |
| 3.2.3 | 브라우저 확장 프로그램: 상점 페이지에 가격과 역대 최저가 | ✅ |
| 3.2.4 | 내 게임의 소식과 패치 노트 | ✅ |
| 3.2.5 | 인벤토리 전체를 원하는 속도로 판매 | ✅ |
| 3.2.6 | 도전 과제를 Steam 친구들과 비교 | ✅ |
| 3.2.7 | 부족한 트레이딩 카드를 한 번에 구매 | ✅ |
| 3.2.8 | 판매, 친구, 소식, 숨긴 게임 수정 | ✅ |
| 3.2.9 | 친구에게 숨기기 | ✅ |
| 3.3.0 | 지불한 가격 | ✅ |
| 3.3.1 | 카드 지킴이 | ✅ |
| 3.3.2 | 카드 지킴이, 정지, 계정 전환 수정 | ✅ |
| 3.3.3 | 찜 목록을 위한 희망 가격 | ✅ |
| 3.3.4 | 세이브 파일이 저절로 백업됩니다 | ✅ |
| 3.3.5 | 내 Steam 레벨과 가장 싸게 올리는 길 | ✅ |
| 3.3.6 | 더 안전한 세이브 백업, 희망 가격과 Steam 레벨 수정 | ✅ |
| 3.3.7 | Steam 점검은 Steam이 무언가를 바꾸면 알아챕니다 | ✅ |
| 3.3.8 | 스크린샷이 저절로 내 폴더에 들어옵니다 | ✅ |
| 3.3.9 | 더 안전한 스크린샷 사본과 더 조심스러운 Steam 점검 | ✅ |
| 3.4.0 | 드라이브가 가득 찼을 때 지워도 되는 게임 | ✅ |
| 3.4.1 | 실제로 플레이한 것만 적는 일기 | ✅ |
| 3.4.2 | “공간 확보”와 “플레이 일기”의 숫자가 같아지고, 묻지 않고는 아무것도 사라지지 않습니다 | ✅ |
| 3.4.3 | 가장 희귀한 도전 과제를 모은 트로피 진열장 | ✅ |
| 3.4.4 | 쌓아 둔 게임 더미 줄이기 | ✅ |
| 3.4.5 | “트로피 진열장”은 도전 과제 모드 없이도 채워지고, “쌓아 둔 게임 더미”는 실제 속도를 압니다 | ✅ |
| 3.4.6 | Steam 다운로드를 한눈에 | ✅ |
| 3.4.7 | 더 이상 살 수 없는 내 게임 보기 | ✅ |
| 3.4.8 | 다운로드 후에는 방치가 항상 돌아오고, “모두 중지”가 Steam에 보내는 모든 질문에 닿습니다 | ✅ |
| 3.4.9 | 내 게임에 어떤 DLC가 없고 얼마인지 보기 | ✅ |
| 3.5.0 | 모든 게임의 시작 옵션을 보고, 바꾸고, 되찾기 | ✅ |
| 3.5.1 | 시작 옵션은 온전하게, 비밀번호는 숨긴 채로, 빠지는 DLC도 없습니다 | ✅ |
| 3.5.2 | 지금 내 게임을 몇 명이 하고 있는지 | ✅ |
| 3.5.3 | Steam 클라우드의 저장 데이터를 보고 PC로 복사하기 | ✅ |
| 3.5.4 | Steam 클라우드가 정말로 복사되고, 플레이어 수는 평소 수준을 압니다 | ✅ |
| 3.5.5 | 모든 게임에 나만의 메모, 평점, 상태 | ✅ |
| 3.5.6 | 다른 상점의 게임을 Steam과 비교 | ✅ |
| 3.5.7 | 메모는 덮어쓰이지 않고, 어떤 런처도 게임을 잃지 않습니다 | ✅ |
| 3.5.8 | 게임과 함께 시작하고 끝나는 프로그램 | ✅ |
| 3.5.9 | 창작마당 모드 지켜보고 보관하기 | ✅ |
| 3.6.0 | 언어마다 따로 된 파일 | ✅ |
| 3.6.1 | 원하는 글꼴로: 60종 포함, 1,800종 이상은 클릭 한 번으로 | ✅ |
| 3.6.2 | 언어는 그대로, 분리한 드라이브의 모드도 그대로, 프로그램은 확실하게 시작 | ✅ |
| 3.6.3 | 새로운 언어 다섯 가지: 인도네시아어, 베트남어, 태국어, 벵골어, 우르두어 | ✅ |
| 3.6.4 | 브라우저 확장 프로그램: Steam 페이지에 장터 가치 표시 | ✅ |
| 3.6.5 | 언어와 글꼴은 이제 폴더로만 정해집니다 | ✅ |
| 3.6.6 | 글꼴 주사위: 몇 분, 몇 시간, 며칠, 몇 주, 몇 달마다 다른 글꼴 | ✅ |

## 커뮤니티

[행동 강령](CODE_OF_CONDUCT.md) · [기여 안내](CONTRIBUTING.md) · [보안 정책](SECURITY.md) · [코드 서명](CODE_SIGNING.md) · [접근성](ACCESSIBILITY.md) · [지원](SUPPORT.md) · [위키](https://github.com/Rheinwolf/steam-idle-automation/wiki/ko-Home)

## 면책 조항

이 프로젝트는 **본인의** Steam 계정에서만 사용하도록 만들어졌습니다. 플레이 시간 방치 누적과 도전 과제 달성 처리는 Steam 구독자 계약의 취지와 개별 게임의 규칙에 어긋날 수 있습니다. 안티치트 보호가 있는 게임에서는 절대 사용하지 마세요. 사용에 따른 책임은 본인에게 있습니다. 이 프로젝트는 Valve Corporation과 관련이 없습니다. Steam 및 Steam 로고는 Valve Corporation의 상표입니다.

## 라이선스

[MIT](../../../LICENSE) – 법적 효력은 영어 라이선스 원문에만 있습니다.

패키지로 제공되는 Python 프로그램에는 PySide6 (LGPLv3)와 PySide6-Fluent-Widgets (GPLv3)도 포함되어 있어 GPLv3 조건으로 배포됩니다. 이 저장소의 소스 코드는 계속 MIT입니다. QR: [qrcodegen](../../../third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
