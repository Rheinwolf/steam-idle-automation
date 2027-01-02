<div dir="rtl">

<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. ایک ساتھ 32 گیمز۔ محنت صفر۔" width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · **اردو** · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## کھیلے بغیر کھیل کا وقت جمع کریں

یہ پروگرام آپ کی Steam گیمز کے لیے کھیل کا وقت جمع کرتا ہے، **ایک ساتھ 32 تک اور ان میں سے ایک بھی چلائے بغیر**۔ آپ شروع پر کلک کرتے ہیں، کافی لینے جاتے ہیں، اور آپ کی لائبریری خود ہی آگے بڑھتی رہتی ہے۔

ساتھ میں اچیومنٹس، مفت گیمز، ٹریڈنگ کارڈز، اعداد و شمار اور فون کے لیے ایک ایپ بھی ہے۔ سب کچھ ایک اصلی ونڈو میں: نہ ٹرمینل، نہ کنفیگریشن فائلیں، نہ کمپیوٹر سائنس کی ڈگری۔

**[⬇️ ڈاؤن لوڈ](#ڈاؤن-لوڈ)** · **[🚀 پہلے قدم](https://github.com/Rheinwolf/steam-idle-automation/wiki/ur-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/ur-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **شروع کرنے سے پہلے ایک بار پڑھ لیں**
>
> **اسے کس نے بنایا۔** سارا کوڈ ایک AI (Claude) لکھتا ہے، ایک سطر بھی میری نہیں۔ خیالات، سہولتیں، ڈیزائن اور جانچ میری طرف سے ہیں۔ مجھے پروگرامنگ نہیں آتی، پھر بھی بے حد مزہ آتا ہے۔ یہ بات کھل کر اس لیے کہی ہے کہ آپ خود فیصلہ کر سکیں کہ پروگرام پر بھروسا کرنا ہے یا نہیں۔ پورا سورس کوڈ یہیں ہے اور کوئی بھی اسے جانچ سکتا ہے۔
>
> **یہ کیوں بنا۔** ایسے بہت سے ٹول زیادہ تر متن، ٹرمینل اور کنفیگریشن فائلوں پر مشتمل ہوتے ہیں۔ مجھے ایسا انٹرفیس چاہیے تھا جو سب کو فوراً سمجھ آئے، فون سے کنٹرول اور باقی ہر چیز کے ساتھ۔
>
> **Steam اس کے بارے میں کیا سوچتا ہے۔** کچھ اچھا نہیں۔ [Steam سبسکرائبر معاہدے](https://store.steampowered.com/subscriber_agreement/) کی شق 4 خودکار پروگراموں سے منع کرتی ہے اور جعلی کھیل کے وقت کو مثال کے طور پر بیان کرتی ہے۔ اس لیے Valve کسی اکاؤنٹ کو بغیر انتباہ کے بھی محدود یا بند کر سکتا ہے۔ الگ الگ گیمز کے اپنے اصول بھی ہو سکتے ہیں۔ لہٰذا پروگرام صرف **اپنے** اکاؤنٹ کے ساتھ استعمال کریں اور **ایسی گیمز کے ساتھ کبھی نہیں جن میں اینٹی چیٹ تحفظ ہو**: وہاں پابندی لگ سکتی ہے۔ اچیومنٹس کھولنا شروع سے بند رہتا ہے۔
>
> **ذمہ داری اور لائسنس۔** پروگرام آپ اپنی ذمہ داری پر استعمال کرتے ہیں، کوئی ضمانت نہیں۔ سورس کوڈ [MIT لائسنس](../../../LICENSE) کے تحت ہے: جب تک لائسنس کا متن ساتھ رہے، آپ اسے استعمال، تبدیل اور شیئر کر سکتے ہیں۔ تیار شدہ PC پروگرام پر اندر موجود ونڈو لائبریری کی وجہ سے GPLv3 لاگو ہے۔ اس منصوبے کا Valve Corporation سے کوئی تعلق نہیں۔ Steam اور Steam کا لوگو Valve Corporation کے ٹریڈ مارک ہیں۔
>
> **مدد کا دل سے خیر مقدم ہے۔** مجھے پروگرامنگ نہیں آتی، اس لیے ہر اشارہ دگنا قیمتی ہے: کوئی خرابی، کوئی خیال یا کوئی اٹ پٹا جملہ، کیونکہ ترجمے بھی AI ہی لکھتا ہے۔ تمام طریقے [کمیونٹی](#کمیونٹی) میں ہیں۔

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

## ڈاؤن لوڈ

| آپ کی ڈیوائس | [ریلیز صفحے](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) سے یہ فائل |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

پھر Steam چلائیں، پروگرام کھولیں اور **ٹیسٹ (2 min)** پر کلک کریں۔ اگر Steam کوئی چلتی گیم دکھائے تو سب ٹھیک ہے، اور باقی کام **▶ شروع** کر دیتا ہے۔ پروگرام آپ کا Steam پاس ورڈ کبھی نہیں پوچھتا۔

📖 [انسٹالیشن](https://github.com/Rheinwolf/steam-idle-automation/wiki/ur-Installation)

# یہ کیا کچھ کر سکتا ہے

<sub>تمام تصویروں کی گیمز، نام اور اعداد فرضی ہیں۔</sub>

## ⏱ کھیل کا وقت

ہدف آپ طے کرتے ہیں، پروگرام فہرست مکمل کرتا ہے: مقررہ گھنٹے، گیم ختم کرنے کا عام وقت، یا جب تک اس کی قیمت وصول نہ ہو جائے۔ آپ خود کوئی گیم شروع کریں تو یہ جگہ چھوڑ دیتا ہے۔

<img src="../../../docs/screenshots/ur/playtime.webp" alt="کھیل کا وقت" width="100%">

📖 [کھیل کا وقت](https://github.com/Rheinwolf/steam-idle-automation/wiki/ur-Playtime)

## 🏆 اچیومنٹس

دیکھیں کہ ہر گیم میں کیا باقی ہے اور چاہیں تو کھول دیں۔ رفتار اور ترتیب آپ طے کرتے ہیں، چاہیں تو اصل کھلاڑیوں کی طرح آرام سے، نہ کہ سب کچھ ایک سیکنڈ میں۔

<img src="../../../docs/screenshots/ur/achievements.webp" alt="اچیومنٹس" width="100%">

📖 [اچیومنٹس](https://github.com/Rheinwolf/steam-idle-automation/wiki/ur-Achievements)

## 🎁 مفت گیمز اور ٹریڈنگ کارڈز

مفت Steam پیکجز ڈھونڈتا ہے اور Steam کی حد کے اندر انہیں پس منظر میں لے لیتا ہے۔ Epic، GOG اور Prime کی مفت گیمز کی خبر دیتا ہے، اور چاہیں تو ٹریڈنگ کارڈز بھی ساتھ جمع کرتا ہے۔

<img src="../../../docs/screenshots/ur/free-packages.webp" alt="مفت گیمز اور ٹریڈنگ کارڈز" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/ur-Free-Packages)

## 📚 شرم کا ڈھیر

وہ سب جو آپ نے خریدا اور کبھی ہاتھ نہیں لگایا، اور اسے ختم کرنے کا درکار وقت۔ صرف اصل گھنٹے گنے جاتے ہیں، آئیڈل وقت نکال دیا جاتا ہے۔ خود کو دھوکا دینا ویسے بھی بے وقوفی ہوگی۔

<img src="../../../docs/screenshots/ur/library.webp" alt="شرم کا ڈھیر" width="100%">

## 🎲 گیم کی رات

نشان لگائیں کہ آج کون کھیل رہا ہے، اور دیکھیں کہ کون سی گیمز سب کے پاس ہیں، کس کے پاس کیا نہیں اور اس کی قیمت کیا ہے۔ اتفاق نہ ہو تو پروگرام قرعہ نکالتا ہے۔

<img src="../../../docs/screenshots/ur/friends.webp" alt="گیم کی رات" width="100%">

## 📊 اعداد و شمار

آپ کا کل کھیل کا وقت، آپ کا درجہ اور وہ دن جب آپ اگلے سنگ میل تک پہنچیں گے۔ یہیں سے سال کا جائزہ، کھیل کی ڈائری، رہ جانے والے DLC اور درجن بھر سے زیادہ دوسرے ٹول بھی کھلتے ہیں۔

<img src="../../../docs/screenshots/ur/statistics.webp" alt="اعداد و شمار" width="100%">

📖 [اضافی ٹولز](https://github.com/Rheinwolf/steam-idle-automation/wiki/ur-Extra-Tools)

## 📱 Android ایپ

صوفے سے سب کچھ دیکھیں اور چلائیں، گھر پر بھی اور باہر بھی، انکرپٹڈ اور بغیر اکاؤنٹ کے۔ ویجٹ، اطلاعات اور سال کے جائزے کے ساتھ؛ یہ خود کو اپ ڈیٹ بھی کر سکتی ہے۔

<img src="../../../docs/screenshots/ur/android.webp" alt="Android ایپ" width="100%">

📖 [فون ریموٹ](https://github.com/Rheinwolf/steam-idle-automation/wiki/ur-Phone-Remote)

## 🍏 iPhone، iPad اور Mac

**iPhone اور iPad:** Apple کے شیشے جیسے انداز میں ایک الگ ایپ، جس میں Android ایپ کی ہر چیز ہے، ساتھ میں Siri اور لائیو ایکٹیویٹی۔ یہ App Store میں نہیں ہے۔ اسے [Sideloadly](https://sideloadly.io/) اور اپنے مفت Apple ID سے انسٹال کریں؛ تب Apple اسے ایک بار میں 7 دن چلنے دیتا ہے اور Sideloadly اسے PC سے تازہ کر دیتا ہے۔ مفت Apple ID کے ساتھ ویجٹس اور اصل پش اطلاعات زیادہ تر بند رہتی ہیں۔

<img src="../../../docs/screenshots/ur/iphone.webp" alt="iPhone، iPad اور Mac" width="100%">

**Mac:** وہی پروگرام جو Windows پر ہے، Apple Silicon والے Mac کے لیے۔ پہلی بار دائیں کلک کر کے **کھولیں** چنیں، کیونکہ Apple اس ایپ کو نہیں جانتا۔ Mac پر Steam یہ نہیں بتاتا کہ آپ خود کون سی گیم کھیل رہے ہیں، اس لیے اس پر منحصر سہولتیں وہاں نہیں ہیں۔

## 🧭 براؤزر ایکسٹینشن

سیدھا Steam کے صفحوں پر دکھاتی ہے کہ گیم کہاں تک پہنچی، اس کی قیمت کیا ہے اور کیا وہ چل رہی ہے۔ وہیں سے شروع اور بند بھی کی جا سکتی ہے۔

<img src="../../../docs/screenshots/ur/browser.webp" alt="براؤزر ایکسٹینشن" width="100%">

## 🤖 AI معاونین

Claude، ChatGPT یا کسی اور سے پوچھیں: ”میری لائبریری کہاں تک پہنچی؟“ وہ تبھی پڑھ سکتے ہیں جب آپ اجازت دیں، اور کنٹرول صرف دوسری ہاں کے بعد ملتا ہے۔

<img src="../../../docs/screenshots/ur/assistants.webp" alt="AI معاونین" width="100%">

📖 [AI اسسٹنٹس (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/ur-AI-Assistants) · [کمانڈ لائن اور سرور موڈ](https://github.com/Rheinwolf/steam-idle-automation/wiki/ur-Command-Line-and-Server)

## 🎨 شکل و صورت

دس ڈیزائن یا آپ کے اپنے رنگ، 1,800 سے زیادہ فونٹ، 41 زبانیں اور 3 بولیاں۔ لو جرمن بھی شامل ہے، کیونکہ ایسا ہو سکتا تھا۔

<img src="../../../docs/screenshots/ur/designs.webp" alt="شکل و صورت" width="100%">

## 🔑 کیا مجھے API کلید چاہیے؟

نہیں۔ کلید کے بغیر پروگرام آپ کی لائبریری سیدھا Steam سے پڑھتا ہے۔ [مفت کلید](https://steamcommunity.com/dev/apikey) کے ساتھ اسے آپ کی دوسری ڈیوائسز کے گھنٹے بھی معلوم ہوتے ہیں، بشرطیکہ آپ کی گیمز کی تفصیلات عوامی ہوں۔

📖 [API کلید کے ساتھ یا بغیر؟](https://github.com/Rheinwolf/steam-idle-automation/wiki/ur-Getting-Started#api-کلید-کے-ساتھ-یا-بغیر) · [ڈیٹا اور رازداری](https://github.com/Rheinwolf/steam-idle-automation/wiki/ur-Data-and-Privacy)

# سب کچھ کیسے شروع ہوا

پہلا ورژن متن کی بالکل ایک سطر تھا۔ یہ 13 دسمبر 2026 کی بات ہے۔

**0.0.6 · پہلی اصلی ونڈو** · 13 دسمبر، 2026

<img src="../../../docs/history/v0.0.6.webp" alt="پہلی اصلی ونڈو" width="100%">

**0.6.5 · فون ایپ** · 19 دسمبر، 2026

<img src="../../../docs/history/v0.6.5.webp" alt="فون ایپ" width="100%">

**1.5.8 · نئی ونڈو** · 22 دسمبر، 2026

<img src="../../../docs/history/v1.5.8.webp" alt="نئی ونڈو" width="100%">

**3.6.8 · Discord سرور بھی بتاتا ہے** · 31 دسمبر، 2026

<img src="../../../docs/history/v3.6.8.webp" alt="Discord سرور بھی بتاتا ہے" width="100%">

**📜 [تمام بڑی اپ ڈیٹس اور تصویروں کے ساتھ پوری کہانی](HISTORY.md)** · [روڈ میپ](ROADMAP.md) · [تبدیلیاں](CHANGELOG.md)

# کمیونٹی

**[💬 Discord سرور پر آئیں](https://discord.gg/tMVYPW7TgJ)**: سوالوں، خرابیوں اور خواہشوں کے لیے فورم، اور آپ کی زبان میں ہر اپ ڈیٹ۔

| 🐞 [بگ کی اطلاع دیں](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [آئیڈیا تجویز کریں](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [ترجمہ درست کریں](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [گفتگو شروع کریں](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [عام سوالات اور مسائل کا حل](https://github.com/Rheinwolf/steam-idle-automation/wiki/ur-FAQ) | 🆘 [مدد اور رابطہ](SUPPORT.md) |

[ضابطۂ اخلاق](CODE_OF_CONDUCT.md) لاگو ہے۔ مختصراً: اچھے سے پیش آئیں۔

# ڈویلپرز کے لیے

| 🛠️ [حصہ ڈالیں](CONTRIBUTING.md) | 📘 [ڈویلپر گائیڈ](https://github.com/Rheinwolf/steam-idle-automation/wiki/ur-Developer-Guide) | 🔌 [Remote API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [سیکیورٹی پالیسی](SECURITY.md) |
| ✍️ [کوڈ دستخط کی پالیسی](CODE_SIGNING.md) | ♿ [سب کے لیے رسائی](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/ur-Home) |

# لائسنس

[MIT](../../../LICENSE) – اس README کے ترجمے سہولت کے لیے ہیں؛ معتبر انگریزی ورژن ہے۔

تیار شدہ Python پروگرام میں PySide6 (LGPLv3) اور PySide6-Fluent-Widgets (GPLv3) بھی شامل ہیں، اس لیے وہ GPLv3 کی شرائط پر آگے دیا جاتا ہے۔ اس ریپوزٹری کا سورس کوڈ MIT رہتا ہے۔ QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT)۔ RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT)۔

<sub>یہ ایک ترجمہ ہے۔ معتبر انگریزی ورژن ہے۔</sub>

</div>
