# 貢献ガイド

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · **日本語** · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ これは翻訳です。英語版が正式なものとなります。

手伝ってくれてありがとうございます！ バグ報告、アイデア、翻訳はどれも歓迎です。

## バグ報告や機能の要望
1. フォームに記入してください：[不具合を報告](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml)、または[アイデアを提案](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml)。GitHub アカウントがない場合は [support@rheinwolf.net](mailto:support@rheinwolf.net) まで送ってください。
2. プログラム（Python、スマホアプリ）、バージョン、お使いのシステムを書いてください。
3. 可能なら `ドキュメント/Steam Idle Automation` の `steam_idle.log` を添付してください – **先に API キー、Cookie、パスワードを消してください。**

セキュリティ問題は通常のメッセージや公開の投稿に書かないでください：[SECURITY.md](SECURITY.md) を参照。

## 変更を加える
このリポジトリでは、プルリクエストの番号がそのままバージョン番号になるため、プルリクエストを開けるのは管理者だけです。それでも、自分のコピーでコードを変更して見せることはできます：
1. リポジトリをフォークし、`main` からブランチを作ります。
2. テストを実行します：
   - Python: `python -m unittest discover -s tests`（新しいテストは `unittest.TestCase` で）。
   - スマホアプリ: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`。
3. 自分のブランチへのリンクを投稿してください：[ディスカッションを始める](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general)。

## プロジェクトのルール
- **言語:** コード、コメント、ドキュメントは英語。テキストとドキュメントは 40 の翻訳（`docs/i18n/<言語>/`）もあります。更新するか、まだ必要だと投稿に書いてください。
- **バージョン番号：** `main` の変更 1 つが 1 つのバージョンで、番号は何番目かを表します。306 番目は 3.0.6、1648 番目は 16.4.8 です。プルリクエストも同じ番号なので、管理者が次の順番になってから開きます。
- **自分のアカウントのみ:** 他人のアカウント、マルチプレイでの不正、アンチチート回避のための機能はなし。
- **実績は初期設定でオフのまま。**
- **リポジトリに秘密情報を入れない:** キー、Cookie、パスワード、署名ファイルは決してコミットしないでください。

## 行動規範
参加することで[行動規範](CODE_OF_CONDUCT.md)に同意したことになります。
