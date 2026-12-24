# 기여 안내

> 🌍 [English](../../../CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · **한국어** · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md)

> ℹ️ 이 문서는 번역본입니다. 영어 원문이 기준입니다.

도와주셔서 감사합니다! 모든 버그 신고, 아이디어, 번역, 풀 리퀘스트를 환영합니다.

## 버그 신고 또는 기능 요청
1. 먼저 [기존 이슈](https://github.com/Rheinwolf/steam-idle-automation/issues)를 검색하세요.
2. **Bug report** 또는 **Feature request** 양식으로 새 이슈를 여세요.
3. 프로그램(Python/Tkinter, Flutter/Dart 또는 휴대폰 앱), 버전, 시스템을 적어 주세요.
4. 가능하면 `문서/Steam Idle Automation`의 `steam_idle.log`를 첨부하세요 – **먼저 API 키, 쿠키, 비밀번호를 지우세요.**

보안 문제는 절대 공개 이슈에 올리지 마세요: [SECURITY.md](SECURITY.md) 참고.

## 변경하기
1. 저장소를 포크하고 `main`에서 브랜치를 만드세요.
2. 두 데스크톱 프로그램을 같게 유지하세요: `src/steam_idle/`의 기능은 보통 `flutter_preview/lib/`에도 필요합니다.
3. 테스트를 실행하세요:
   - Python: `python -m unittest discover -s tests` (새 테스트는 `unittest.TestCase`로).
   - Flutter: `cd flutter_preview && flutter test`.
   - 휴대폰 앱: `cd mobile && flutter test`.
4. `CHANGELOG-Python.md` / `CHANGELOG-Flutter.md` / `CHANGELOG-Mobile.md`에 항목을 추가하세요.
5. 풀 리퀘스트를 열고 템플릿을 채우세요.

## 프로젝트 규칙
- **언어:** 코드, 주석, 문서는 영어로. 텍스트와 문서는 16개 번역(`docs/i18n/<언어>/`)도 있습니다. 함께 고치거나, 아직 필요하다고 풀 리퀘스트에 적어 주세요.
- **버전 번호:** 모든 프로그램이 하나의 번호를 공유하며, 두 자리 부분은 없습니다(3.2.9 다음은 3.3.0). 작은 수정은 마지막 자리만 올립니다.
- **본인 계정만:** 다른 사람 계정, 멀티플레이 부정행위, 안티치트 우회를 위한 기능은 없습니다.
- **도전 과제는 기본적으로 꺼져 있습니다.**
- **저장소에 비밀 정보 금지:** 키, 쿠키, 비밀번호, 서명 파일은 절대 커밋하지 마세요.

## 행동 강령
참여하면 [행동 강령](CODE_OF_CONDUCT.md)에 동의하는 것입니다.
