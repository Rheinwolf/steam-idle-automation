# 기여 안내

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · **한국어** · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ 이 문서는 번역본입니다. 영어 원문이 기준입니다.

도와주셔서 감사합니다! 모든 버그 신고, 아이디어, 번역을 환영합니다.

## 버그 신고 또는 기능 요청
1. 양식을 작성해 주세요: [오류 신고](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) 또는 [아이디어 제안](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). GitHub 계정이 없다면 [support@rheinwolf.net](mailto:support@rheinwolf.net) 로 보내 주세요.
2. 프로그램(Python 또는 휴대폰 앱), 버전, 시스템을 적어 주세요.
3. 가능하면 `문서/Steam Idle Automation`의 `steam_idle.log`를 첨부하세요 – **먼저 API 키, 쿠키, 비밀번호를 지우세요.**

보안 문제는 절대 일반 메시지나 공개 게시물에 올리지 마세요: [SECURITY.md](SECURITY.md) 참고.

## 변경하기
이 저장소에서는 풀 리퀘스트 번호가 곧 버전 번호이므로 관리자만 풀 리퀘스트를 열 수 있습니다. 그래도 자신의 복사본에서 코드를 바꾸고 보여 줄 수 있습니다:
1. 저장소를 포크하고 `main`에서 브랜치를 만드세요.
2. 테스트를 실행하세요:
   - Python: `python -m unittest discover -s tests` (새 테스트는 `unittest.TestCase`로).
   - 휴대폰 앱: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. 브랜치 링크를 올려 주세요: [토론 시작](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## 프로젝트 규칙
- **언어:** 코드, 주석, 문서는 영어로. 텍스트와 문서는 40개 번역(`docs/i18n/<언어>/`)도 있습니다. 함께 고치거나, 아직 필요하다고 게시물에 적어 주세요.
- **버전 번호:** `main`의 변경 하나가 버전 하나이고, 번호는 순서입니다. 306번째는 3.0.6, 1648번째는 16.4.8입니다. Pull request도 같은 번호를 쓰므로 관리자가 다음 차례가 되었을 때만 엽니다.
- **본인 계정만:** 다른 사람 계정, 멀티플레이 부정행위, 안티치트 우회를 위한 기능은 없습니다.
- **도전 과제는 기본적으로 꺼져 있습니다.**
- **저장소에 비밀 정보 금지:** 키, 쿠키, 비밀번호, 서명 파일은 절대 커밋하지 마세요.

## 행동 강령
참여하면 [행동 강령](CODE_OF_CONDUCT.md)에 동의하는 것입니다.
