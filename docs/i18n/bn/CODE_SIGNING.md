# কোড সাইনিং নীতি

> 🌍 [English](../../CODE_SIGNING.md) · [Deutsch](../de/CODE_SIGNING.md) · [Français](../fr/CODE_SIGNING.md) · [Español](../es/CODE_SIGNING.md) · [Italiano](../it/CODE_SIGNING.md) · [Português (BR)](../pt-BR/CODE_SIGNING.md) · [Nederlands](../nl/CODE_SIGNING.md) · [Polski](../pl/CODE_SIGNING.md) · [Русский](../ru/CODE_SIGNING.md) · [Українська](../uk/CODE_SIGNING.md) · [Türkçe](../tr/CODE_SIGNING.md) · [日本語](../ja/CODE_SIGNING.md) · [简体中文](../zh-CN/CODE_SIGNING.md) · [繁體中文](../zh-TW/CODE_SIGNING.md) · [한국어](../ko/CODE_SIGNING.md) · [العربية](../ar/CODE_SIGNING.md) · [हिन्दी](../hi/CODE_SIGNING.md) · [Bahasa Indonesia](../id/CODE_SIGNING.md) · [Tiếng Việt](../vi/CODE_SIGNING.md) · [ไทย](../th/CODE_SIGNING.md) · **বাংলা** · [اردو](../ur/CODE_SIGNING.md) · [Español (Latinoamérica)](../es-419/CODE_SIGNING.md) · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · [Čeština](../cs/CODE_SIGNING.md) · [Magyar](../hu/CODE_SIGNING.md) · [Română](../ro/CODE_SIGNING.md) · [Svenska](../sv/CODE_SIGNING.md) · [Ελληνικά](../el/CODE_SIGNING.md) · [Български](../bg/CODE_SIGNING.md) · [Dansk](../da/CODE_SIGNING.md) · [Suomi](../fi/CODE_SIGNING.md) · [Norsk bokmål](../nb/CODE_SIGNING.md) · [Hrvatski](../hr/CODE_SIGNING.md) · [Slovenčina](../sk/CODE_SIGNING.md) · [Lietuvių](../lt/CODE_SIGNING.md) · [Slovenščina](../sl/CODE_SIGNING.md) · [Latviešu](../lv/CODE_SIGNING.md) · [Eesti](../et/CODE_SIGNING.md) · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ এটি একটি অনুবাদ। ইংরেজি সংস্করণটিই চূড়ান্ত।

**বিনামূল্যে কোড সাইনিং দেয় [SignPath.io](https://about.signpath.io/), সার্টিফিকেট [SignPath Foundation](https://signpath.org/)-এর।**

**অবস্থা:** SignPath Foundation-এ করা আবেদন এখনও ঝুলে আছে। অনুমোদন না পাওয়া পর্যন্ত Windows ফাইলগুলো সাইন করা নেই।

## কী কী সাইন হয়

শুধু সেই Windows ফাইল, যেগুলো GitHub Actions এই রিপোজিটরির নিজের সোর্স কোড থেকে তৈরি করে: Python Portable `.exe` ফাইল ও সেটআপ আর কম্বো সেটআপ। ব্যক্তিগত কম্পিউটারে তৈরি কিছুই সাইন হয় না, আর অন্যের বানানো ফাইল এই প্রজেক্ট কখনও সাইন করে না।

## দলের ভূমিকা

- **কমিটার ও রিভিউয়ার:** [Rheinwolf](https://github.com/Rheinwolf) (মালিক)। অন্য কারও পরিবর্তন মার্জের আগে দেখে নেওয়া হয়।
- **অনুমোদনকারী:** [Rheinwolf](https://github.com/Rheinwolf)। প্রতিটি সাইনিং অনুরোধ হাতে অনুমোদন করা হয়।
- যাঁদের প্রবেশাধিকার আছে তাঁরা সবাই GitHub ও SignPath-এ বহু-ধাপ যাচাইকরণ ব্যবহার করেন।

## গোপনীয়তা

ব্যবহারকারী বা যিনি প্রোগ্রামটি ইনস্টল বা পরিচালনা করেন তিনি নির্দিষ্টভাবে না চাইলে এই প্রোগ্রাম অন্য কোনো নেটওয়ার্কযুক্ত সিস্টেমে কোনো তথ্য পাঠাবে না। এটি Steam-এর (স্টোর, কমিউনিটি, Web API) সঙ্গে কথা বলে কারণ সেটাই এর কাজ, আর IsThereAnyDeal (দাম) ও GitHub-এর (আপডেট খোঁজা) সঙ্গে শুধু আপনি চালু করলে। কোনো টেলিমেট্রি নেই।

## সমস্যা জানান

সাইন করা কোনো ফাইল এমন কিছু করছে যা করা উচিত নয়? অনুগ্রহ করে [নিরাপত্তা নীতি](SECURITY.md) অনুসরণ করুন।
