# 貢献ガイド

> 🌍 [English](../../../CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · **日本語** · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md)

> ℹ️ これは翻訳です。英語版が正式なものとなります。

手伝ってくれてありがとうございます！ バグ報告、アイデア、翻訳、プルリクエストはどれも歓迎です。

## バグ報告や機能の要望
1. まず[既存の issue](https://github.com/Rheinwolf/steam-idle-automation/issues) を検索してください。
2. **Bug report** または **Feature request** フォームで新しい issue を作ってください。
3. プログラム（Python/Tkinter、Flutter/Dart、スマホアプリ）、バージョン、お使いのシステムを書いてください。
4. 可能なら `ドキュメント/Steam Idle Automation` の `steam_idle.log` を添付してください – **先に API キー、Cookie、パスワードを消してください。**

セキュリティ問題は公開 issue に書かないでください：[SECURITY.md](SECURITY.md) を参照。

## 変更を加える
1. リポジトリをフォークし、`main` からブランチを作ります。
2. 2 つのデスクトッププログラムをそろえてください：`src/steam_idle/` の機能は、たいてい `flutter_preview/lib/` にも必要です。
3. テストを実行します：
   - Python: `python -m unittest discover -s tests`（新しいテストは `unittest.TestCase` で）。
   - Flutter: `cd flutter_preview && flutter test`。
   - スマホアプリ: `cd mobile && flutter test`。
4. `CHANGELOG-Python.md` / `CHANGELOG-Flutter.md` / `CHANGELOG-Mobile.md` に記載を追加します。
5. プルリクエストを作り、テンプレートを埋めます。

## プロジェクトのルール
- **言語:** コード、コメント、ドキュメントは英語。テキストとドキュメントは 16 の翻訳（`docs/i18n/<言語>/`）もあります。更新するか、まだ必要だとプルリクエストに書いてください。
- **バージョン番号:** すべてのプログラムで共通の 1 つの番号。2 桁の部分はなし（3.2.9 の次は 3.3.0）。小さな修正は最後の部分だけを上げます。
- **自分のアカウントのみ:** 他人のアカウント、マルチプレイでの不正、アンチチート回避のための機能はなし。
- **実績は初期設定でオフのまま。**
- **リポジトリに秘密情報を入れない:** キー、Cookie、パスワード、署名ファイルは決してコミットしないでください。

## 行動規範
参加することで[行動規範](CODE_OF_CONDUCT.md)に同意したことになります。
