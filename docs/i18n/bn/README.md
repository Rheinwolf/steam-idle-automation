<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. একসঙ্গে ৩২টি গেম। শূন্য পরিশ্রম।" width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · **বাংলা** · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## না খেলেই খেলার সময় জমান

এই প্রোগ্রাম আপনার Steam গেমগুলোর জন্য খেলার সময় জমায়, **একসঙ্গে সর্বোচ্চ ৩২টি, আর একটিও চালু না করে**। আপনি শুরু চাপেন, কফি আনতে যান, আর লাইব্রেরি নিজে নিজেই এগোতে থাকে।

সঙ্গে আছে অ্যাচিভমেন্ট, ফ্রি গেম, ট্রেডিং কার্ড, পরিসংখ্যান আর ফোনের জন্য একটি অ্যাপ। সবই একটি সত্যিকারের উইন্ডোতে: টার্মিনাল নেই, কনফিগারেশন ফাইল নেই, কম্পিউটার বিজ্ঞানের ডিগ্রিও লাগে না।

**[⬇️ ডাউনলোড](#ডাউনলোড)** · **[🚀 শুরু করা](https://github.com/Rheinwolf/steam-idle-automation/wiki/bn-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/bn-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **শুরু করার আগে একবার পড়ে নিন**
>
> **কে বানিয়েছে।** পুরো কোড লেখে একটি AI (Claude), একটি লাইনও আমার নয়। ভাবনা, ফিচার, ডিজাইন আর পরীক্ষা আমার। আমি প্রোগ্রামিং জানি না, তবু দারুণ আনন্দ পাই। খোলাখুলি বলছি, যাতে প্রোগ্রামটিকে বিশ্বাস করবেন কি না তা আপনি নিজেই ঠিক করতে পারেন। পুরো সোর্স কোড এখানেই আছে, যে কেউ যাচাই করতে পারে।
>
> **কেন এটি আছে।** এমন অনেক টুল মূলত লেখা, টার্মিনাল আর কনফিগারেশন ফাইল। আমি এমন একটি ইন্টারফেস চেয়েছিলাম যা সবাই সঙ্গে সঙ্গে বোঝে, ফোন থেকে নিয়ন্ত্রণসহ সবকিছু নিয়ে।
>
> **Steam কী ভাবে।** ভালো কিছু নয়। [Steam সাবস্ক্রাইবার চুক্তির](https://store.steampowered.com/subscriber_agreement/) ধারা ৪ স্বয়ংক্রিয় প্রোগ্রাম নিষিদ্ধ করে এবং ভুয়া খেলার সময়কে উদাহরণ হিসেবে উল্লেখ করে। তাই Valve কোনো সতর্কতা ছাড়াও অ্যাকাউন্ট সীমিত বা বন্ধ করতে পারে। আলাদা গেমেরও নিজস্ব নিয়ম থাকতে পারে। তাই প্রোগ্রামটি শুধু **নিজের** অ্যাকাউন্টে ব্যবহার করুন এবং **অ্যান্টি-চিট সুরক্ষা আছে এমন গেমে কখনও নয়**: সেখানে ব্যান হতে পারে। অ্যাচিভমেন্ট আনলক করা শুরু থেকেই বন্ধ থাকে।
>
> **দায় ও লাইসেন্স।** প্রোগ্রামটি আপনি নিজের ঝুঁকিতে ব্যবহার করেন, কোনো ওয়ারেন্টি নেই। সোর্স কোড [MIT লাইসেন্সের](../../../LICENSE) অধীনে: লাইসেন্সের লেখা সঙ্গে থাকলে আপনি এটি ব্যবহার, পরিবর্তন ও শেয়ার করতে পারেন। ভেতরের উইন্ডো লাইব্রেরির কারণে তৈরি PC প্রোগ্রামটি GPLv3-এর অধীনে। এই প্রকল্প Valve Corporation-এর সঙ্গে যুক্ত নয়। Steam ও Steam লোগো Valve Corporation-এর ট্রেডমার্ক।
>
> **সাহায্য খুবই স্বাগত।** আমি প্রোগ্রামিং জানি না বলে প্রতিটি পরামর্শের দাম দ্বিগুণ: একটি বাগ, একটি ভাবনা বা একটি বেখাপ্পা বাক্য, কারণ অনুবাদও AI লেখে। সব উপায় আছে [কমিউনিটি](#কমিউনিটি) অংশে।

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

## ডাউনলোড

| আপনার ডিভাইস | [রিলিজ পাতা](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) থেকে এই ফাইল |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

এরপর Steam চালু করুন, প্রোগ্রাম খুলুন আর **টেস্ট (2 মিনিট)** চাপুন। Steam যদি চলমান গেম দেখায়, তাহলে সব ঠিক আছে, বাকিটা **▶ শুরু** করে দেয়। প্রোগ্রাম কখনও আপনার Steam পাসওয়ার্ড চায় না।

📖 [ইনস্টলেশন](https://github.com/Rheinwolf/steam-idle-automation/wiki/bn-Installation)

# এটি কী কী পারে

<sub>সব ছবির গেম, নাম ও সংখ্যা বানানো।</sub>

## ⏱ খেলার সময়

লক্ষ্য ঠিক করেন আপনি, প্রোগ্রাম তালিকা শেষ করে: নির্দিষ্ট ঘণ্টা, গেম শেষ করার সাধারণ সময়, অথবা দাম উসুল না হওয়া পর্যন্ত। আপনি নিজে কোনো গেম চালু করলে এটি জায়গা ছেড়ে দেয়।

<img src="../../../docs/screenshots/bn/playtime.webp" alt="খেলার সময়" width="100%">

📖 [খেলার সময়](https://github.com/Rheinwolf/steam-idle-automation/wiki/bn-Playtime)

## 🏆 অ্যাচিভমেন্ট

প্রতিটি গেমে কী বাকি আছে দেখুন, আর চাইলে আনলক করুন। গতি ও ক্রম আপনার হাতে, চাইলে এক সেকেন্ডে সব নয়, সত্যিকারের খেলোয়াড়ের মতো ধীরেসুস্থে।

<img src="../../../docs/screenshots/bn/achievements.webp" alt="অ্যাচিভমেন্ট" width="100%">

📖 [অ্যাচিভমেন্ট](https://github.com/Rheinwolf/steam-idle-automation/wiki/bn-Achievements)

## 🎁 ফ্রি গেম ও ট্রেডিং কার্ড

ফ্রি Steam প্যাকেজ খুঁজে বের করে আর Steam-এর সীমার মধ্যে পেছনে পেছনে নিয়ে নেয়। Epic, GOG ও Prime-এর ফ্রি গেমের খবর দেয়, চাইলে ট্রেডিং কার্ডও সঙ্গে জোগাড় করে।

<img src="../../../docs/screenshots/bn/free-packages.webp" alt="ফ্রি গেম ও ট্রেডিং কার্ড" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/bn-Free-Packages)

## 📚 লজ্জার পাহাড়

যা কিনেছেন কিন্তু কখনও ছুঁয়ে দেখেননি, আর শেষ করতে যত সময় লাগবে। শুধু আসল ঘণ্টা গোনা হয়, আইডল সময় বাদ যায়। নিজেকে ঠকানো এমনিতেই বোকামি।

<img src="../../../docs/screenshots/bn/library.webp" alt="লজ্জার পাহাড়" width="100%">

## 🎲 গেমের আসর

আজ কে কে খেলছে টিক দিন, আর দেখুন কোন গেম সবার আছে, কার কী নেই আর দাম কত। একমত হতে না পারলে প্রোগ্রাম লটারি করে।

<img src="../../../docs/screenshots/bn/friends.webp" alt="গেমের আসর" width="100%">

## 📊 পরিসংখ্যান

আপনার মোট খেলার সময়, আপনার অবস্থান আর যেদিন পরের মাইলফলকে পৌঁছাবেন। এখান থেকেই বছরের পর্যালোচনা, খেলার ডায়েরি, বাকি থাকা DLC আর এক ডজনেরও বেশি টুল খোলা যায়।

<img src="../../../docs/screenshots/bn/statistics.webp" alt="পরিসংখ্যান" width="100%">

📖 [বাড়তি টুল](https://github.com/Rheinwolf/steam-idle-automation/wiki/bn-Extra-Tools)

## 📱 Android অ্যাপ

সোফায় বসেই সব দেখুন ও চালান, ঘরে বা পথে, এনক্রিপ্ট করা আর অ্যাকাউন্ট ছাড়াই। উইজেট, নোটিফিকেশন আর বছরের পর্যালোচনাসহ; নিজে নিজে আপডেটও হতে পারে।

<img src="../../../docs/screenshots/bn/android.webp" alt="Android অ্যাপ" width="100%">

📖 [ফোন রিমোট](https://github.com/Rheinwolf/steam-idle-automation/wiki/bn-Phone-Remote)

## 🍏 iPhone, iPad ও Mac

**iPhone ও iPad:** Apple-এর কাচের মতো চেহারার আলাদা একটি অ্যাপ, Android অ্যাপে যা আছে সবই আছে, সঙ্গে Siri ও লাইভ অ্যাক্টিভিটি। এটি App Store-এ নেই। [Sideloadly](https://sideloadly.io/) ও আপনার ফ্রি Apple ID দিয়ে ইনস্টল করুন; Apple তখন একবারে ৭ দিন চলতে দেয়, আর Sideloadly PC থেকে নবায়ন করে। ফ্রি Apple ID-তে উইজেট ও আসল পুশ নোটিফিকেশন সাধারণত বন্ধ থাকে।

<img src="../../../docs/screenshots/bn/iphone.webp" alt="iPhone, iPad ও Mac" width="100%">

**Mac:** Windows-এর একই প্রোগ্রাম, Apple Silicon-এর Mac-এর জন্য। প্রথমবার ডান ক্লিক করে **খুলুন** বেছে নিন, কারণ Apple অ্যাপটিকে চেনে না। Mac-এ Steam জানায় না আপনি নিজে কোন গেম খেলছেন, তাই যেসব ফিচার তার অপেক্ষায় থাকে সেগুলো সেখানে নেই।

## 🧭 ব্রাউজার এক্সটেনশন

Steam-এর পাতাতেই দেখায় একটি গেম কত দূর এগিয়েছে, তার দাম কত আর সেটি চলছে কি না। সেখান থেকেই শুরু ও বন্ধ করা যায়।

<img src="../../../docs/screenshots/bn/browser.webp" alt="ব্রাউজার এক্সটেনশন" width="100%">

## 🤖 AI সহকারী

Claude, ChatGPT বা অন্য কাউকে জিজ্ঞেস করুন: “আমার লাইব্রেরি কত দূর?” আপনি চালু করলেই তারা পড়তে পারে, আর নিয়ন্ত্রণ করতে পারে শুধু দ্বিতীয়বার সম্মতি দিলে।

<img src="../../../docs/screenshots/bn/assistants.webp" alt="AI সহকারী" width="100%">

📖 [AI সহকারী (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/bn-AI-Assistants) · [কমান্ড লাইন ও সার্ভার মোড](https://github.com/Rheinwolf/steam-idle-automation/wiki/bn-Command-Line-and-Server)

## 🎨 চেহারা

দশটি ডিজাইন বা আপনার নিজের রং, ১,৮০০-র বেশি ফন্ট, ৪১টি ভাষা ও ৩টি উপভাষা। লো জার্মানও আছে, কারণ করা সম্ভব ছিল।

<img src="../../../docs/screenshots/bn/designs.webp" alt="চেহারা" width="100%">

## 🔑 আমার কি API কী লাগবে?

না। কী ছাড়াই প্রোগ্রাম আপনার লাইব্রেরি সরাসরি Steam থেকে পড়ে। [ফ্রি কী](https://steamcommunity.com/dev/apikey) থাকলে এটি আপনার অন্য ডিভাইসের ঘণ্টাও জানে, যদি আপনার গেমের বিবরণ সবার জন্য খোলা থাকে।

📖 [API কী-সহ না ছাড়া?](https://github.com/Rheinwolf/steam-idle-automation/wiki/bn-Getting-Started#api-কী-সহ-না-ছাড়া) · [ডেটা ও গোপনীয়তা](https://github.com/Rheinwolf/steam-idle-automation/wiki/bn-Data-and-Privacy)

# যেভাবে সব শুরু হলো

প্রথম সংস্করণ ছিল ঠিক এক লাইন লেখা। দিনটি ছিল ১৩ ডিসেম্বর ২০২৬।

**0.0.6 · প্রথম সত্যিকারের উইন্ডো** · 13 ডিসেম্বর, 2026

<img src="../../../docs/history/v0.0.6.webp" alt="প্রথম সত্যিকারের উইন্ডো" width="100%">

**0.6.5 · ফোনের অ্যাপ** · 19 ডিসেম্বর, 2026

<img src="../../../docs/history/v0.6.5.webp" alt="ফোনের অ্যাপ" width="100%">

**1.5.8 · নতুন উইন্ডো** · 22 ডিসেম্বর, 2026

<img src="../../../docs/history/v1.5.8.webp" alt="নতুন উইন্ডো" width="100%">

**3.6.8 · Discord সার্ভারও গল্প বলে** · 31 ডিসেম্বর, 2026

<img src="../../../docs/history/v3.6.8.webp" alt="Discord সার্ভারও গল্প বলে" width="100%">

**📜 [সব বড় আপডেট ও ছবিসহ পুরো গল্প](HISTORY.md)** · [রোডম্যাপ](ROADMAP.md) · [পরিবর্তনের তালিকা](CHANGELOG.md)

# কমিউনিটি

**[💬 Discord সার্ভারে আসুন](https://discord.gg/tMVYPW7TgJ)**: প্রশ্ন, বাগ ও ইচ্ছার জন্য ফোরাম, সঙ্গে আপনার ভাষায় প্রতিটি আপডেট।

| 🐞 [বাগ জানান](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [আইডিয়া দিন](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [অনুবাদ ঠিক করুন](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [আলোচনা শুরু করুন](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [প্রশ্নোত্তর ও সমস্যার সমাধান](https://github.com/Rheinwolf/steam-idle-automation/wiki/bn-FAQ) | 🆘 [সাহায্য ও যোগাযোগ](SUPPORT.md) |

[আচরণবিধি](CODE_OF_CONDUCT.md) প্রযোজ্য। সংক্ষেপে: ভালো ব্যবহার করুন।

# ডেভেলপারদের জন্য

| 🛠️ [অবদান রাখা](CONTRIBUTING.md) | 📘 [ডেভেলপার গাইড](https://github.com/Rheinwolf/steam-idle-automation/wiki/bn-Developer-Guide) | 🔌 [Remote API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [নিরাপত্তা নীতি](SECURITY.md) |
| ✍️ [কোড সাইনিং নীতি](CODE_SIGNING.md) | ♿ [ব্যবহারযোগ্যতা সবার জন্য](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/bn-Home) |

# লাইসেন্স

[MIT](../../../LICENSE) – এই README-র অনুবাদ দেওয়া হয়েছে সুবিধার জন্য; ইংরেজি সংস্করণটিই চূড়ান্ত।

তৈরি Python প্রোগ্রামে PySide6 (LGPLv3) ও PySide6-Fluent-Widgets (GPLv3)-ও আছে, তাই তা GPLv3-এর শর্তে দেওয়া হয়। এই রিপোজিটরির সোর্স কোড MIT-ই থাকে। QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT)। RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT)।

<sub>এটি একটি অনুবাদ। ইংরেজি সংস্করণটিই চূড়ান্ত।</sub>
