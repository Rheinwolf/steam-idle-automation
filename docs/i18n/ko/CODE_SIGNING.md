# 코드 서명 정책

> 🌍 [English](../../CODE_SIGNING.md) · [Deutsch](../de/CODE_SIGNING.md) · [Français](../fr/CODE_SIGNING.md) · [Español](../es/CODE_SIGNING.md) · [Italiano](../it/CODE_SIGNING.md) · [Português (BR)](../pt-BR/CODE_SIGNING.md) · [Nederlands](../nl/CODE_SIGNING.md) · [Polski](../pl/CODE_SIGNING.md) · [Русский](../ru/CODE_SIGNING.md) · [Українська](../uk/CODE_SIGNING.md) · [Türkçe](../tr/CODE_SIGNING.md) · [日本語](../ja/CODE_SIGNING.md) · [简体中文](../zh-CN/CODE_SIGNING.md) · [繁體中文](../zh-TW/CODE_SIGNING.md) · **한국어** · [العربية](../ar/CODE_SIGNING.md) · [हिन्दी](../hi/CODE_SIGNING.md) · [Bahasa Indonesia](../id/CODE_SIGNING.md) · [Tiếng Việt](../vi/CODE_SIGNING.md) · [ไทย](../th/CODE_SIGNING.md) · [বাংলা](../bn/CODE_SIGNING.md) · [اردو](../ur/CODE_SIGNING.md) · [Español (Latinoamérica)](../es-419/CODE_SIGNING.md) · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · [Čeština](../cs/CODE_SIGNING.md) · [Magyar](../hu/CODE_SIGNING.md) · [Română](../ro/CODE_SIGNING.md) · [Svenska](../sv/CODE_SIGNING.md) · [Ελληνικά](../el/CODE_SIGNING.md) · [Български](../bg/CODE_SIGNING.md) · [Dansk](../da/CODE_SIGNING.md) · [Suomi](../fi/CODE_SIGNING.md) · [Norsk bokmål](../nb/CODE_SIGNING.md) · [Hrvatski](../hr/CODE_SIGNING.md) · [Slovenčina](../sk/CODE_SIGNING.md) · [Lietuvių](../lt/CODE_SIGNING.md) · [Slovenščina](../sl/CODE_SIGNING.md) · [Latviešu](../lv/CODE_SIGNING.md) · [Eesti](../et/CODE_SIGNING.md) · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ 이 문서는 번역본입니다. 영어판이 기준입니다.

**Free code signing provided by [SignPath.io](https://about.signpath.io/), certificate by [SignPath Foundation](https://signpath.org/).**

**상태:** SignPath Foundation 신청이 진행 중입니다. 승인될 때까지 Windows 파일은 아직 서명되지 않습니다.

## 서명 대상

이 저장소 자체 소스 코드로 GitHub Actions가 빌드한 Windows 파일만: Python의 Portable `.exe`와 설치 프로그램, 그리고 콤보 설치 프로그램. 개인 컴퓨터에서 빌드한 것은 서명하지 않으며, 이 프로젝트는 다른 사람의 파일을 절대 서명하지 않습니다.

## 팀 역할

- **커미터 및 리뷰어:** [Rheinwolf](https://github.com/Rheinwolf)(소유자). 다른 사람의 변경은 병합 전에 검토합니다.
- **승인자:** [Rheinwolf](https://github.com/Rheinwolf). 모든 서명 요청은 직접 승인합니다.
- 접근 권한이 있는 모든 사람은 GitHub와 SignPath에서 다단계 인증을 사용합니다.

## 개인정보

이 프로그램은 사용자나 설치·운영하는 사람이 명시적으로 요청하지 않는 한 다른 네트워크 시스템에 정보를 보내지 않습니다. 본래 기능 때문에 Steam(상점, 커뮤니티, Web API)과 통신하고, 켰을 때만 IsThereAnyDeal(가격)과 GitHub(업데이트 확인)와 통신합니다. 원격 측정은 없습니다.

## 문제 신고

서명된 파일이 해서는 안 될 일을 하나요? [보안 정책](SECURITY.md)을 따라 주세요.
