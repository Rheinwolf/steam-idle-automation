<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 게임 32개를 한 번에. 수고는 제로." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · **한국어** · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## 플레이하지 않고 플레이 시간 모으기

이 프로그램은 Steam 게임의 플레이 시간을 모읍니다. **한 번에 최대 32개까지, 단 하나도 실행하지 않고요**. 시작을 누르고 커피를 가져오면 라이브러리가 알아서 진행됩니다.

여기에 도전 과제, 무료 게임, 트레이딩 카드, 통계, 휴대폰 앱이 더해집니다. 모든 것이 제대로 된 창 안에 있습니다. 터미널도, 설정 파일도, 컴퓨터공학 학위도 필요 없습니다.

**[⬇️ 다운로드](#다운로드)** · **[🚀 시작하기](https://github.com/Rheinwolf/steam-idle-automation/wiki/ko-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/ko-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **시작하기 전에 한 번만 읽어 주세요**
>
> **누가 만들었나.** 코드는 모두 AI(Claude)가 작성하며, 제가 쓴 줄은 하나도 없습니다. 아이디어, 기능, 디자인, 테스트는 제 몫입니다. 저는 프로그래밍을 못하지만 그래도 정말 즐겁습니다. 프로그램을 믿을지 직접 판단하실 수 있도록 솔직하게 말씀드립니다. 전체 소스 코드가 여기 있으니 누구나 확인할 수 있습니다.
>
> **왜 만들었나.** 비슷한 도구는 대부분 텍스트, 터미널, 설정 파일로 되어 있습니다. 저는 누구나 바로 이해하는 화면과 휴대폰 리모컨까지 갖춘 프로그램을 원했습니다.
>
> **Steam은 어떻게 생각하나.** 좋게 보지 않습니다. [Steam 이용자 약관](https://store.steampowered.com/subscriber_agreement/) 제4조는 자동화 프로그램을 금지하며 가짜 플레이 시간을 예로 듭니다. 따라서 Valve는 경고 없이도 계정을 제한하거나 닫을 수 있습니다. 게임마다 자체 규칙이 있을 수도 있습니다. 그러니 반드시 **본인** 계정으로만 사용하고, **안티치트 보호가 있는 게임에는 절대 사용하지 마세요**. 그런 게임에서는 차단될 수 있습니다. 도전 과제 잠금 해제는 기본적으로 꺼져 있습니다.
>
> **책임과 라이선스.** 사용에 따른 책임은 본인에게 있으며 보증은 없습니다. 소스 코드는 [MIT 라이선스](../../../LICENSE)입니다. 라이선스 전문을 함께 두면 사용, 수정, 공유할 수 있습니다. 완성된 PC 프로그램은 안에 든 창 라이브러리 때문에 GPLv3가 적용됩니다. 이 프로젝트는 Valve Corporation과 관련이 없습니다. Steam과 Steam 로고는 Valve Corporation의 상표입니다.
>
> **도움은 언제나 환영합니다.** 제가 프로그래밍을 못하기 때문에 모든 의견이 두 배로 소중합니다. 오류든, 아이디어든, 어색한 문장이든요. 번역도 AI가 씁니다. 모든 방법은 [커뮤니티](#커뮤니티)에 있습니다.

<!-- badges:start -->
[![Build](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/release.yml?branch=main&label=Build&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/release.yml?query=branch%3Amain)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/tests.yml?branch=main&label=Tests&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/tests.yml?query=branch%3Amain)
[![Updated](https://img.shields.io/github/last-commit/Rheinwolf/steam-idle-automation/main?label=Updated&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/commits/main)
[![Downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![License](https://img.shields.io/github/license/Rheinwolf/steam-idle-automation?label=License&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/blob/main/LICENSE)

[![Languages](https://img.shields.io/badge/Languages-41-blue?logo=googletranslate&logoColor=white)](https://github.com/Rheinwolf/steam-idle-automation/tree/main/docs/i18n)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20Android%20%7C%20iOS-8a2be2)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Wiki](https://img.shields.io/badge/Read-wiki-ff69b4?logo=github)](https://github.com/Rheinwolf/steam-idle-automation/wiki)

[![Stable](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?label=Stable&logo=github&color=blue)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: released](https://img.shields.io/github/release-date/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/latest/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)

[![Newest build](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?include_prereleases&sort=semver&label=Newest%20build&logo=github&color=orange)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: released](https://img.shields.io/github/release-date-pre/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: downloads](https://img.shields.io/github/downloads-pre/Rheinwolf/steam-idle-automation/latest/total?sort=semver&label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
<!-- badges:end -->

## 다운로드

| 사용하는 기기 | [릴리스 페이지](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)의 이 파일 |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

그런 다음 Steam을 실행하고 프로그램을 열어 **테스트 (2분)**를 누르세요. Steam에 게임이 실행 중으로 보이면 모두 정상이고, 나머지는 **▶ 시작**이 처리합니다. 프로그램은 Steam 비밀번호를 절대 묻지 않습니다.

📖 [설치](https://github.com/Rheinwolf/steam-idle-automation/wiki/ko-Installation)

# 할 수 있는 일

<sub>모든 그림의 게임, 이름, 숫자는 지어낸 것입니다.</sub>

## ⏱ 플레이 시간

목표를 정하면 프로그램이 목록을 차례로 처리합니다. 정해진 시간, 일반적인 클리어 시간, 또는 가격만큼 본전을 뽑을 때까지요. 직접 게임을 시작하면 자리를 비켜 줍니다.

<img src="../../../docs/screenshots/ko/playtime.webp" alt="플레이 시간" width="100%">

📖 [플레이 시간](https://github.com/Rheinwolf/steam-idle-automation/wiki/ko-Playtime)

## 🏆 도전 과제

게임마다 무엇이 남았는지 보고, 원하면 잠금을 해제하세요. 속도와 순서는 직접 정합니다. 1초 만에 전부가 아니라 실제 플레이어처럼 느긋하게 할 수도 있습니다.

<img src="../../../docs/screenshots/ko/achievements.webp" alt="도전 과제" width="100%">

📖 [도전 과제](https://github.com/Rheinwolf/steam-idle-automation/wiki/ko-Achievements)

## 🎁 무료 게임과 트레이딩 카드

무료 Steam 패키지를 찾아 Steam의 한도 안에서 백그라운드로 받습니다. Epic, GOG, Prime의 무료 게임은 알려 주고, 원하면 트레이딩 카드도 함께 모읍니다.

<img src="../../../docs/screenshots/ko/free-packages.webp" alt="무료 게임과 트레이딩 카드" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/ko-Free-Packages)

## 📚 쌓아 둔 게임 더미

사 놓고 한 번도 건드리지 않은 모든 게임과 끝내는 데 필요한 시간입니다. 실제로 플레이한 시간만 세고, 방치한 시간은 뺍니다. 자신을 속여 봐야 소용없으니까요.

<img src="../../../docs/screenshots/ko/library.webp" alt="쌓아 둔 게임 더미" width="100%">

## 🎲 게임의 밤

오늘 함께할 사람을 체크하면 모두가 가진 게임, 누구에게 무엇이 없는지, 얼마가 드는지 보입니다. 의견이 갈리면 프로그램이 제비를 뽑습니다.

<img src="../../../docs/screenshots/ko/friends.webp" alt="게임의 밤" width="100%">

## 📊 통계

총 플레이 시간, 순위, 다음 목표에 도달하는 날. 여기서 연간 결산, 플레이 일지, 빠진 DLC와 그 밖의 도구 십여 개도 열 수 있습니다.

<img src="../../../docs/screenshots/ko/statistics.webp" alt="통계" width="100%">

📖 [추가 도구](https://github.com/Rheinwolf/steam-idle-automation/wiki/ko-Extra-Tools)

## 📱 Android 앱

소파에 앉아 모든 것을 보고 조작하세요. 집에서도 밖에서도, 암호화되고 계정도 필요 없습니다. 위젯, 알림, 연간 결산이 있고 스스로 업데이트할 수 있습니다.

<img src="../../../docs/screenshots/ko/android.webp" alt="Android 앱" width="100%">

📖 [휴대폰 리모컨](https://github.com/Rheinwolf/steam-idle-automation/wiki/ko-Phone-Remote)

## 🍏 iPhone, iPad, Mac

**iPhone과 iPad:** Apple의 유리 디자인을 적용한 전용 앱입니다. Android 앱에 있는 모든 것에 Siri와 실시간 현황까지 더했습니다. App Store에는 없습니다. [Sideloadly](https://sideloadly.io/)와 무료 Apple 계정으로 설치하며, Apple은 한 번에 7일씩 실행을 허용하고 Sideloadly가 PC에서 갱신합니다. 무료 Apple 계정에서는 위젯과 진짜 푸시 알림이 대부분 작동하지 않습니다.

<img src="../../../docs/screenshots/ko/iphone.webp" alt="iPhone, iPad, Mac" width="100%">

**Mac:** Windows와 같은 프로그램이며 Apple Silicon Mac용입니다. Apple이 이 앱을 모르기 때문에 처음 한 번은 오른쪽 클릭 후 **열기**를 선택하세요. Mac에서는 Steam이 직접 플레이 중인 게임을 알려 주지 않아 이를 기다리는 기능이 없습니다.

## 🧭 브라우저 확장 프로그램

Steam 페이지에서 바로 게임의 진행 정도, 가치, 실행 여부를 보여 줍니다. 시작과 중지도 거기서 할 수 있습니다.

<img src="../../../docs/screenshots/ko/browser.webp" alt="브라우저 확장 프로그램" width="100%">

## 🤖 AI 도우미

Claude, ChatGPT 등에게 물어보세요. “내 라이브러리는 얼마나 진행됐어?” 직접 켜야만 읽을 수 있고, 조작은 두 번째로 허락해야만 가능합니다.

<img src="../../../docs/screenshots/ko/assistants.webp" alt="AI 도우미" width="100%">

📖 [AI 어시스턴트 (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/ko-AI-Assistants) · [명령줄 및 서버 모드](https://github.com/Rheinwolf/steam-idle-automation/wiki/ko-Command-Line-and-Server)

## 🎨 모양

열 가지 디자인이나 나만의 색, 1,800개가 넘는 글꼴, 41개 언어와 3개 방언. 저지 독일어도 있습니다. 할 수 있었으니까요.

<img src="../../../docs/screenshots/ko/designs.webp" alt="모양" width="100%">

## 🔑 API 키가 필요한가요?

아니요. 키가 없어도 프로그램이 Steam에서 라이브러리를 직접 읽습니다. [무료 키](https://steamcommunity.com/dev/apikey)가 있고 게임 세부 정보가 공개되어 있으면 다른 기기의 시간도 알 수 있습니다.

📖 [API 키, 있어야 하나요?](https://github.com/Rheinwolf/steam-idle-automation/wiki/ko-Getting-Started#api-키-있어야-하나요) · [데이터와 개인정보](https://github.com/Rheinwolf/steam-idle-automation/wiki/ko-Data-and-Privacy)

# 모든 것의 시작

첫 버전은 정확히 한 줄의 글이었습니다. 2026년 12월 13일의 일입니다.

**0.0.6 · 첫 번째 진짜 창** · 2026년 12월 13일

<img src="../../../docs/history/v0.0.6.webp" alt="첫 번째 진짜 창" width="100%">

**0.6.5 · 휴대폰 앱** · 2026년 12월 19일

<img src="../../../docs/history/v0.6.5.webp" alt="휴대폰 앱" width="100%">

**1.5.8 · 새로운 창** · 2026년 12월 22일

<img src="../../../docs/history/v1.5.8.webp" alt="새로운 창" width="100%">

**3.6.8 · Discord 서버도 함께 이야기하다** · 2026년 12월 31일

<img src="../../../docs/history/v3.6.8.webp" alt="Discord 서버도 함께 이야기하다" width="100%">

**📜 [큰 업데이트와 그림이 모두 담긴 전체 이야기](HISTORY.md)** · [로드맵](ROADMAP.md) · [변경 내역](CHANGELOG.md)

# 커뮤니티

**[💬 Discord 서버에 놀러 오세요](https://discord.gg/tMVYPW7TgJ)**: 질문, 오류, 바라는 점을 위한 포럼과 여러분의 언어로 올라오는 모든 업데이트.

| 🐞 [오류 신고](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [아이디어 제안](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [번역 고치기](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [토론 시작](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [FAQ 및 문제 해결](https://github.com/Rheinwolf/steam-idle-automation/wiki/ko-FAQ) | 🆘 [도움말 및 문의](SUPPORT.md) |

[행동 강령](CODE_OF_CONDUCT.md)이 적용됩니다. 짧게 말하면, 친절하게 대해 주세요.

# 개발자용

| 🛠️ [기여 안내](CONTRIBUTING.md) | 📘 [개발자 가이드](https://github.com/Rheinwolf/steam-idle-automation/wiki/ko-Developer-Guide) | 🔌 [Remote API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [보안 정책](SECURITY.md) |
| ✍️ [코드 서명 정책](CODE_SIGNING.md) | ♿ [접근성](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/ko-Home) |

# 라이선스

[MIT](../../../LICENSE) – 법적 효력은 영어 라이선스 원문에만 있습니다.

패키지로 제공되는 Python 프로그램에는 PySide6 (LGPLv3)와 PySide6-Fluent-Widgets (GPLv3)도 포함되어 있어 GPLv3 조건으로 배포됩니다. 이 저장소의 소스 코드는 계속 MIT입니다. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).

<sub>이 문서는 번역본입니다. 영어판이 기준입니다.</sub>
