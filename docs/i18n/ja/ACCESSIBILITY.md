# アクセシビリティ

> 🌍 [English](../../ACCESSIBILITY.md) · [Deutsch](../de/ACCESSIBILITY.md) · [Français](../fr/ACCESSIBILITY.md) · [Español](../es/ACCESSIBILITY.md) · [Italiano](../it/ACCESSIBILITY.md) · [Português (BR)](../pt-BR/ACCESSIBILITY.md) · [Nederlands](../nl/ACCESSIBILITY.md) · [Polski](../pl/ACCESSIBILITY.md) · [Русский](../ru/ACCESSIBILITY.md) · [Українська](../uk/ACCESSIBILITY.md) · [Türkçe](../tr/ACCESSIBILITY.md) · **日本語** · [简体中文](../zh-CN/ACCESSIBILITY.md) · [繁體中文](../zh-TW/ACCESSIBILITY.md) · [한국어](../ko/ACCESSIBILITY.md) · [العربية](../ar/ACCESSIBILITY.md) · [हिन्दी](../hi/ACCESSIBILITY.md) · [Bahasa Indonesia](../id/ACCESSIBILITY.md) · [Tiếng Việt](../vi/ACCESSIBILITY.md) · [ไทย](../th/ACCESSIBILITY.md) · [বাংলা](../bn/ACCESSIBILITY.md) · [اردو](../ur/ACCESSIBILITY.md) · [Español (Latinoamérica)](../es-419/ACCESSIBILITY.md) · [Português (Portugal)](../pt-PT/ACCESSIBILITY.md) · [Bahasa Melayu](../ms/ACCESSIBILITY.md) · [Čeština](../cs/ACCESSIBILITY.md) · [Magyar](../hu/ACCESSIBILITY.md) · [Română](../ro/ACCESSIBILITY.md) · [Svenska](../sv/ACCESSIBILITY.md) · [Ελληνικά](../el/ACCESSIBILITY.md) · [Български](../bg/ACCESSIBILITY.md) · [Dansk](../da/ACCESSIBILITY.md) · [Suomi](../fi/ACCESSIBILITY.md) · [Norsk bokmål](../nb/ACCESSIBILITY.md) · [Hrvatski](../hr/ACCESSIBILITY.md) · [Slovenčina](../sk/ACCESSIBILITY.md) · [Lietuvių](../lt/ACCESSIBILITY.md) · [Slovenščina](../sl/ACCESSIBILITY.md) · [Latviešu](../lv/ACCESSIBILITY.md) · [Eesti](../et/ACCESSIBILITY.md) · [Gaeilge](../ga/ACCESSIBILITY.md)

> ℹ️ これは翻訳です。英語版が正式なものとなります。

誰もが Steam Idle Automation を使えるようにしたいと考えています。

## 取り組み
- **色:** 文字のコントラストが強いダークデザイン。
- **キーボード:** 主な機能はキーボードで操作できます（Tab、Enter、スペース、表では矢印キー）。
- **わかりやすい文章:** 短く平易な言葉と、マウスを重ねたときの説明。
- **言語:** プログラム、セットアップ、スマホアプリ、ドキュメントは 41 言語。
- **拡大縮小:** Windows、macOS、Linux の表示倍率に従います。
- **スマホアプリ:** Android と iPhone のシステム文字サイズに従います。

## 対応環境
- Windows 10/11、macOS 14 以降（Apple Silicon）、Linux（x86_64、arm64）。
- スマホアプリは Android 7 以降と iPhone（iOS 15 以降）。

## 既知の制限
- Python プログラムには複数の明るいデザインと暗いデザインがあり、文字の大きさも調整できます。スクリーンリーダー（NVDA、JAWS、ナレーター、VoiceOver）との相性は、まだ体系的にテストしていません。
- 大きな表はスクリーンリーダーでは使いにくいです。
- 一部の状態色（緑/赤）は、色覚の多様性に配慮して横の文字と合わせて見る必要があります。

## バリアの報告
**Bug report** フォームで issue を作り、`accessibility` という言葉を入れてください。プログラム、支援技術、何が起きたかを書いてください。バリアはバグとして扱います。
