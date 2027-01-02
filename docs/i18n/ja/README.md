<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 本のゲームを同時に。手間はゼロ。" width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · **日本語** · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## 遊ばずにプレイ時間を貯める

このプログラムは Steam ゲームのプレイ時間を貯めます。**最大 32 本を同時に、しかも 1 本も起動せずに**。「開始」を押してコーヒーを淹れに行くだけで、ライブラリがひとりでに進みます。

さらに実績、無料ゲーム、トレーディングカード、統計、スマホアプリも付いています。すべてがちゃんとしたウィンドウの中にあります。ターミナルも設定ファイルも、情報工学の学位もいりません。

**[⬇️ ダウンロード](#ダウンロード)** · **[🚀 はじめに](https://github.com/Rheinwolf/steam-idle-automation/wiki/ja-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/ja-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **始める前に一度だけお読みください**
>
> **誰が作ったのか。** コードはすべて AI（Claude）が書いていて、私が書いた行は 1 行もありません。アイデア、機能、デザイン、テストは私の担当です。プログラミングはできませんが、それでもものすごく楽しんでいます。信頼するかどうかをご自身で決められるように、正直にお伝えします。ソースコードはすべてここにあり、誰でも確認できます。
>
> **なぜ作ったのか。** 似たツールの多くは、文字とターミナルと設定ファイルでできています。私は、誰でもすぐに分かる画面と、スマホからの操作など必要なものが一通りそろったものが欲しかったのです。
>
> **Steam はどう思っているか。** 良くは思っていません。[Steam 利用規約](https://store.steampowered.com/subscriber_agreement/)の第 4 条は自動化プログラムを禁じ、偽のプレイ時間を例に挙げています。そのため Valve は、予告なしにアカウントを制限または停止することがあります。ゲームごとに独自の規則がある場合もあります。必ず**自分の**アカウントだけで使い、**アンチチート保護のあるゲームでは絶対に使わないでください**。そこでは BAN につながるおそれがあります。実績の解除は初期状態でオフです。
>
> **責任とライセンス。** ご利用は自己責任で、保証はありません。ソースコードは [MIT ライセンス](../../../LICENSE)です。ライセンス文を添えておけば、使用、変更、配布ができます。完成版の PC プログラムは、中に含まれるウィンドウライブラリのため GPLv3 です。このプロジェクトは Valve Corporation とは関係ありません。Steam と Steam ロゴは Valve Corporation の商標です。
>
> **ご協力は大歓迎です。** 私はプログラミングができないので、どんな指摘も 2 倍ありがたいです。不具合、アイデア、ぎこちない文など、何でもどうぞ。翻訳も AI が書いています。連絡方法は [コミュニティ](#コミュニティ) にまとめてあります。

<!-- badges:start -->
[![Build](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/release.yml?branch=main&label=Build&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/release.yml?query=branch%3Amain)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/tests.yml?branch=main&label=Tests&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/tests.yml?query=branch%3Amain)
[![Updated](https://img.shields.io/github/last-commit/Rheinwolf/steam-idle-automation/main?label=Updated&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/commits/main)
[![Downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![License](https://img.shields.io/github/license/Rheinwolf/steam-idle-automation?label=License&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/blob/main/LICENSE)

[![Languages](https://img.shields.io/badge/Languages-41-blue?logo=googletranslate&logoColor=white)](https://github.com/Rheinwolf/steam-idle-automation/tree/main/docs/i18n)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20Android%20%7C%20iOS-8a2be2)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Wiki](https://img.shields.io/badge/Read-wiki-ff69b4?logo=github)](https://github.com/Rheinwolf/steam-idle-automation/wiki)

[![Stable](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?label=Stable&logo=github&color=blue)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: released](https://img.shields.io/github/release-date/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/latest/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)

[![Newest build](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?include_prereleases&sort=semver&label=Newest%20build&logo=github&color=orange)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: released](https://img.shields.io/github/release-date-pre/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: downloads](https://img.shields.io/github/downloads-pre/Rheinwolf/steam-idle-automation/latest/total?sort=semver&label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
<!-- badges:end -->

## ダウンロード

| お使いの機器 | [リリースページ](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)のこのファイル |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

次に Steam を起動し、プログラムを開いて **テスト（2 分）** を押します。Steam にゲームがプレイ中と表示されれば準備完了、あとは **▶ 開始** がやってくれます。プログラムが Steam のパスワードを尋ねることはありません。

📖 [インストール](https://github.com/Rheinwolf/steam-idle-automation/wiki/ja-Installation)

# できること

<sub>すべての画像に出てくるゲーム、名前、数字は架空のものです。</sub>

## ⏱ プレイ時間

目標を決めれば、プログラムがリストを順に片付けます。決まった時間、一般的なクリア時間、または値段の元が取れるまで。自分でゲームを始めると、場所を空けてくれます。

<img src="../../../docs/screenshots/ja/playtime.webp" alt="プレイ時間" width="100%">

📖 [プレイ時間](https://github.com/Rheinwolf/steam-idle-automation/wiki/ja-Playtime)

## 🏆 実績

各ゲームに何が足りないかを確認し、望むなら解除できます。速さも順番も自由。1 秒で全部ではなく、本物のプレイヤーのようにのんびり進めることもできます。

<img src="../../../docs/screenshots/ja/achievements.webp" alt="実績" width="100%">

📖 [実績](https://github.com/Rheinwolf/steam-idle-automation/wiki/ja-Achievements)

## 🎁 無料ゲームとトレーディングカード

無料の Steam パッケージを見つけ、Steam の制限の範囲内で裏で受け取ります。Epic、GOG、Prime の無料ゲームはお知らせし、希望すればトレーディングカードも一緒に集めます。

<img src="../../../docs/screenshots/ja/free-packages.webp" alt="無料ゲームとトレーディングカード" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/ja-Free-Packages)

## 📚 積みゲーの山

買ったまま一度も触っていないものすべてと、クリアに必要な時間。数えるのは本当に遊んだ時間だけで、放置分は差し引きます。自分をごまかしても仕方ありませんから。

<img src="../../../docs/screenshots/ja/library.webp" alt="積みゲーの山" width="100%">

## 🎲 ゲームナイト

今夜遊ぶ人にチェックを入れると、全員が持っているゲーム、誰に何が足りないか、いくらかかるかが分かります。決まらなければプログラムがくじを引きます。

<img src="../../../docs/screenshots/ja/friends.webp" alt="ゲームナイト" width="100%">

## 📊 統計

合計プレイ時間、順位、そして次の節目に届く日。ここから年間まとめ、プレイ日記、足りない DLC など、十数種類のツールも開けます。

<img src="../../../docs/screenshots/ja/statistics.webp" alt="統計" width="100%">

📖 [追加ツール](https://github.com/Rheinwolf/steam-idle-automation/wiki/ja-Extra-Tools)

## 📱 Android アプリ

ソファからすべてを見て操作。家でも外でも、暗号化され、アカウントも不要です。ウィジェット、通知、年間まとめ付きで、更新も自分でできます。

<img src="../../../docs/screenshots/ja/android.webp" alt="Android アプリ" width="100%">

📖 [スマホリモコン](https://github.com/Rheinwolf/steam-idle-automation/wiki/ja-Phone-Remote)

## 🍏 iPhone、iPad、Mac

**iPhone と iPad:** Apple のガラス風デザインの専用アプリです。Android アプリで見られるものはすべてあり、Siri とライブアクティビティにも対応しています。App Store にはありません。[Sideloadly](https://sideloadly.io/) と無料の Apple ID でインストールします。Apple はその場合 7 日間ずつの利用を許可し、Sideloadly が PC から更新します。無料の Apple ID では、ウィジェットと本物のプッシュ通知はたいてい使えません。

<img src="../../../docs/screenshots/ja/iphone.webp" alt="iPhone、iPad、Mac" width="100%">

**Mac:** Windows と同じプログラムで、Apple Silicon の Mac 用です。Apple がこのアプリを知らないため、初回だけ右クリックして **開く** を選びます。Mac では Steam が、自分で遊んでいるゲームを教えてくれないので、それを待つ機能はありません。

## 🧭 ブラウザー拡張機能

Steam のページ上に、ゲームの進み具合、価値、実行中かどうかを直接表示します。開始と停止もそこからできます。

<img src="../../../docs/screenshots/ja/browser.webp" alt="ブラウザー拡張機能" width="100%">

## 🤖 AI アシスタント

Claude や ChatGPT などに「ライブラリはどこまで進んだ？」と聞いてみてください。読み取れるのはあなたがオンにしてから、操作は 2 回目の「はい」の後だけです。

<img src="../../../docs/screenshots/ja/assistants.webp" alt="AI アシスタント" width="100%">

📖 [AIアシスタント（MCP）](https://github.com/Rheinwolf/steam-idle-automation/wiki/ja-AI-Assistants) · [コマンドラインとサーバーモード](https://github.com/Rheinwolf/steam-idle-automation/wiki/ja-Command-Line-and-Server)

## 🎨 見た目

10 種類のデザインか好きな色、1,800 以上のフォント、41 の言語と 3 つの方言。低地ドイツ語まであります。できたからです。

<img src="../../../docs/screenshots/ja/designs.webp" alt="見た目" width="100%">

## 🔑 API キーは必要ですか？

いいえ。キーがなくても、プログラムは Steam からライブラリを直接読み取ります。[無料のキー](https://steamcommunity.com/dev/apikey)があり、ゲームの詳細が公開されていれば、ほかの機器での時間も分かります。

📖 [API キーあり？なし？](https://github.com/Rheinwolf/steam-idle-automation/wiki/ja-Getting-Started#api-キーありなし) · [データとプライバシー](https://github.com/Rheinwolf/steam-idle-automation/wiki/ja-Data-and-Privacy)

# すべての始まり

最初のバージョンは、たった 1 行の文字でした。2026 年 12 月 13 日のことです。

**0.0.6 · 最初の本物のウィンドウ** · 2026年12月13日

<img src="../../../docs/history/v0.0.6.webp" alt="最初の本物のウィンドウ" width="100%">

**0.6.5 · スマホアプリ** · 2026年12月19日

<img src="../../../docs/history/v0.6.5.webp" alt="スマホアプリ" width="100%">

**1.5.8 · 新しいウィンドウ** · 2026年12月22日

<img src="../../../docs/history/v1.5.8.webp" alt="新しいウィンドウ" width="100%">

**3.6.8 · Discord サーバーも語り出す** · 2026年12月31日

<img src="../../../docs/history/v3.6.8.webp" alt="Discord サーバーも語り出す" width="100%">

**📜 [大きな更新と画像でたどる物語のすべて](HISTORY.md)** · [ロードマップ](ROADMAP.md) · [変更履歴](CHANGELOG.md)

# コミュニティ

**[💬 Discord サーバーへどうぞ](https://discord.gg/tMVYPW7TgJ)**: 質問、不具合、要望のフォーラムと、あなたの言語で届くすべての更新情報。

| 🐞 [不具合を報告](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [アイデアを提案](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [翻訳を直す](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [ディスカッションを始める](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [FAQ とトラブルシューティング](https://github.com/Rheinwolf/steam-idle-automation/wiki/ja-FAQ) | 🆘 [ヘルプとお問い合わせ](SUPPORT.md) |

[行動規範](CODE_OF_CONDUCT.md)が適用されます。短く言うと、親切に。

# 開発者向け

| 🛠️ [貢献ガイド](CONTRIBUTING.md) | 📘 [開発者ガイド](https://github.com/Rheinwolf/steam-idle-automation/wiki/ja-Developer-Guide) | 🔌 [Remote API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [セキュリティポリシー](SECURITY.md) |
| ✍️ [コード署名ポリシー](CODE_SIGNING.md) | ♿ [アクセシビリティ](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/ja-Home) |

# ライセンス

[MIT](../../../LICENSE) – 法的拘束力を持つのは英語のライセンス文のみです。

配布用の Python プログラムには PySide6 (LGPLv3) と PySide6-Fluent-Widgets (GPLv3) も含まれるため、GPLv3 の条件で配布されます。このリポジトリのソースコードは MIT のままです。 QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).

<sub>これは翻訳です。英語版が正式なものです。</sub>
