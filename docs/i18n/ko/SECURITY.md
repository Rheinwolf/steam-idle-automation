# 보안 정책

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · **한국어** · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ 이 문서는 번역본입니다. 영어 원문이 기준입니다.

## 지원 버전
보안 수정은 **최신 릴리스**에만 제공됩니다. 신고 전에 업데이트하세요 – PC 프로그램과 휴대폰 앱은 스스로 업데이트를 확인합니다.

| 버전 | 지원 |
|---|---|
| 최신 3.x 릴리스 | ✅ |
| 이전 릴리스 | ❌ |

## 취약점 신고
**보안 문제로 공개 이슈를 열지 마세요.**

1. [Security 탭](https://github.com/Rheinwolf/steam-idle-automation/security)으로 가서 **Report a vulnerability**를 누르세요(비공개 신고, 관리자만 볼 수 있음).
2. 영향을 받는 대상(프로그램, 버전, 시스템), 재현 방법, 공격자가 할 수 있는 일을 설명하세요.
3. 실제 API 키, Steam 쿠키, 비밀번호는 절대 포함하지 마세요.

## 그다음
- **7일** 안에 첫 답변을 받습니다.
- 확인된 문제는 가능한 한 빨리 새 릴리스에서 고치며, 심각한 문제가 먼저입니다.
- 원하면 변경 기록에 이름이 실립니다.
- 공개적으로 이야기하기 전에 고칠 수 있는 적절한 시간을 주세요.

## 특히 민감한 부분
- Free Packages용 **Steam 로그인 쿠키**(Windows 자격 증명 관리자에 저장).
- `config.json`의 **Steam Web API 키**.
- **휴대폰 리모컨:** 로컬 웹 서버, 페어링 코드, TLS 인증서와 피닝.
- `steam_api64.dll` / `steamclient64.dll`을 불러오는 **worker 프로세스**.
- **업데이트 확인과 설치 프로그램.**

## 범위 밖
- 누군가 이미 PC나 Windows 계정을 장악하고 있어야 하는 문제.
- Steam 자체의 규칙이나 제한(예: 무료 라이선스 한도).
- 우리가 배포하지 않는 Steam, Windows 또는 다른 소프트웨어의 버그.
