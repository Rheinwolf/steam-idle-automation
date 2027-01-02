# セキュリティポリシー

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · **日本語** · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ これは翻訳です。英語版が正式なものとなります。

## サポート対象のバージョン
セキュリティ修正を受けるのは**最新リリース**だけです。報告の前に更新してください – PC プログラムとスマホアプリは自分で更新を確認します。

| バージョン | サポート |
|---|---|
| 最新の 3.x リリース | ✅ |
| 古いリリース | ❌ |

## 脆弱性の報告
**セキュリティ問題のために公開 issue を作らないでください。**

1. [Security タブ](https://github.com/Rheinwolf/steam-idle-automation/security)を開き、**Report a vulnerability** をクリックします（非公開の報告で、メンテナーだけが見られます）。
2. 影響を受けるもの（プログラム、バージョン、システム）、再現方法、攻撃者に何ができるかを書いてください。
3. 本物の API キー、Steam の Cookie、パスワードは決して含めないでください。

## その後の流れ
- **7 日以内**に最初の返信があります。
- 確認された問題はできるだけ早く新しいリリースで修正します。重大なものが優先です。
- 希望すれば変更履歴にお名前を載せます。
- 公に話す前に、修正のための妥当な時間をください。

## 特に注意が必要な部分
- Free Packages 用の **Steam ログイン Cookie**（Windows 資格情報マネージャーに保存）。
- `config.json` 内の **Steam Web API キー**。
- **スマホリモコン:** ローカル Web サーバー、ペアリングコード、TLS 証明書とピン留め。
- `steam_api64.dll` / `steamclient64.dll` を読み込む **worker プロセス**。
- **更新チェックとインストーラー。**

## 対象外
- すでに誰かがあなたの PC や Windows アカウントを支配していることが前提の問題。
- Steam 自身のルールや制限（例：無料ライセンスの上限）。
- 私たちが配布していない Steam、Windows、その他のソフトウェアのバグ。
