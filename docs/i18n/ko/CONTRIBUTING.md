# 기여 안내

> 🌍 [English](../../../CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · **한국어** · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md)

> ℹ️ 이 문서는 번역본입니다. 영어 원문이 기준입니다.

도와주셔서 감사합니다! 모든 버그 신고, 아이디어, 번역, 풀 리퀘스트를 환영합니다.

## 버그 신고 또는 기능 요청
1. 무슨 일이 있었는지 또는 원하는 점을 [support@rheinwolf.net](mailto:support@rheinwolf.net) 로 보내 주세요.
2. 프로그램(Python 또는 휴대폰 앱), 버전, 시스템을 적어 주세요.
3. 가능하면 `문서/Steam Idle Automation`의 `steam_idle.log`를 첨부하세요 – **먼저 API 키, 쿠키, 비밀번호를 지우세요.**

보안 문제는 절대 일반 메시지나 공개 pull request에 올리지 마세요: [SECURITY.md](SECURITY.md) 참고.

## 변경하기
1. 저장소를 포크하고 `main`에서 브랜치를 만드세요.
2. 테스트를 실행하세요:
   - Python: `python -m unittest discover -s tests` (새 테스트는 `unittest.TestCase`로).
   - 휴대폰 앱: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. `CHANGELOG.md` / `CHANGELOG-Python.md` / `CHANGELOG-Mobile.md`에 항목을 추가하세요.
4. 풀 리퀘스트를 열고 템플릿을 채우세요.

## 프로젝트 규칙
- **언어:** 코드, 주석, 문서는 영어로. 텍스트와 문서는 16개 번역(`docs/i18n/<언어>/`)도 있습니다. 함께 고치거나, 아직 필요하다고 풀 리퀘스트에 적어 주세요.
- **버전 번호:** `main`의 변경 하나가 버전 하나이고, 번호는 순서입니다. 306번째는 3.0.6, 1648번째는 16.4.8입니다. Pull request도 같은 번호를 쓰므로 다음 차례가 되었을 때만 여세요.
- **본인 계정만:** 다른 사람 계정, 멀티플레이 부정행위, 안티치트 우회를 위한 기능은 없습니다.
- **도전 과제는 기본적으로 꺼져 있습니다.**
- **저장소에 비밀 정보 금지:** 키, 쿠키, 비밀번호, 서명 파일은 절대 커밋하지 마세요.

## 행동 강령
참여하면 [행동 강령](CODE_OF_CONDUCT.md)에 동의하는 것입니다.
