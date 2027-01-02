# コード署名ポリシー

> 🌍 [English](../../CODE_SIGNING.md) · [Deutsch](../de/CODE_SIGNING.md) · [Français](../fr/CODE_SIGNING.md) · [Español](../es/CODE_SIGNING.md) · [Italiano](../it/CODE_SIGNING.md) · [Português (BR)](../pt-BR/CODE_SIGNING.md) · [Nederlands](../nl/CODE_SIGNING.md) · [Polski](../pl/CODE_SIGNING.md) · [Русский](../ru/CODE_SIGNING.md) · [Українська](../uk/CODE_SIGNING.md) · [Türkçe](../tr/CODE_SIGNING.md) · **日本語** · [简体中文](../zh-CN/CODE_SIGNING.md) · [繁體中文](../zh-TW/CODE_SIGNING.md) · [한국어](../ko/CODE_SIGNING.md) · [العربية](../ar/CODE_SIGNING.md) · [हिन्दी](../hi/CODE_SIGNING.md) · [Bahasa Indonesia](../id/CODE_SIGNING.md) · [Tiếng Việt](../vi/CODE_SIGNING.md) · [ไทย](../th/CODE_SIGNING.md) · [বাংলা](../bn/CODE_SIGNING.md) · [اردو](../ur/CODE_SIGNING.md) · [Español (Latinoamérica)](../es-419/CODE_SIGNING.md) · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · [Čeština](../cs/CODE_SIGNING.md) · [Magyar](../hu/CODE_SIGNING.md) · [Română](../ro/CODE_SIGNING.md) · [Svenska](../sv/CODE_SIGNING.md) · [Ελληνικά](../el/CODE_SIGNING.md) · [Български](../bg/CODE_SIGNING.md) · [Dansk](../da/CODE_SIGNING.md) · [Suomi](../fi/CODE_SIGNING.md) · [Norsk bokmål](../nb/CODE_SIGNING.md) · [Hrvatski](../hr/CODE_SIGNING.md) · [Slovenčina](../sk/CODE_SIGNING.md) · [Lietuvių](../lt/CODE_SIGNING.md) · [Slovenščina](../sl/CODE_SIGNING.md) · [Latviešu](../lv/CODE_SIGNING.md) · [Eesti](../et/CODE_SIGNING.md) · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ これは翻訳です。英語版が正式です。

**Free code signing provided by [SignPath.io](https://about.signpath.io/), certificate by [SignPath Foundation](https://signpath.org/).**

**状況:** SignPath Foundation への申請中です。承認されるまで、Windows 用ファイルはまだ署名されていません。

## 署名の対象

このリポジトリ自身のソースコードから GitHub Actions がビルドした Windows 用ファイルのみ: Python の Portable `.exe` とセットアップ、そしてコンボセットアップ。個人の PC でビルドしたものは署名せず、他者のファイルをこのプロジェクトが署名することはありません。

## チームの役割

- **コミッター兼レビュアー:** [Rheinwolf](https://github.com/Rheinwolf)（オーナー）。他の人の変更はマージ前にレビューします。
- **承認者:** [Rheinwolf](https://github.com/Rheinwolf)。署名リクエストはすべて手動で承認します。
- アクセス権を持つ全員が GitHub と SignPath で多要素認証を使います。

## プライバシー

このプログラムは、ユーザーまたはインストール・操作する人が明示的に求めない限り、他のネットワークシステムに情報を送信しません。役割上 Steam（ストア、コミュニティ、Web API）と通信し、有効にした場合のみ IsThereAnyDeal（価格）と GitHub（更新確認）と通信します。テレメトリーはありません。

## 問題の報告

署名済みファイルがすべきでない動作をしたら、[セキュリティポリシー](SECURITY.md) に従ってください。
