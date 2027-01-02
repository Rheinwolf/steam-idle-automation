# Steam Idle Automation – উইকি

> 🌍 **ভাষা:** [English](Home) · [Deutsch](de-Home) · [Français](fr-Home) · [Español](es-Home) · [Italiano](it-Home) · [Português (BR)](pt-BR-Home) · [Nederlands](nl-Home) · [Polski](pl-Home) · [Русский](ru-Home) · [Українська](uk-Home) · [Türkçe](tr-Home) · [日本語](ja-Home) · [简体中文](zh-CN-Home) · [繁體中文](zh-TW-Home) · [한국어](ko-Home) · [العربية](ar-Home) · [हिन्दी](hi-Home) · [Bahasa Indonesia](id-Home) · [Tiếng Việt](vi-Home) · [ไทย](th-Home) · **বাংলা** · [اردو](ur-Home) · [Español (Latinoamérica)](es-419-Home) · [Português (Portugal)](pt-PT-Home) · [Bahasa Melayu](ms-Home) · [Čeština](cs-Home) · [Magyar](hu-Home) · [Română](ro-Home) · [Svenska](sv-Home) · [Ελληνικά](el-Home) · [Български](bg-Home) · [Dansk](da-Home) · [Suomi](fi-Home) · [Norsk bokmål](nb-Home) · [Hrvatski](hr-Home) · [Slovenčina](sk-Home) · [Lietuvių](lt-Home) · [Slovenščina](sl-Home) · [Latviešu](lv-Home) · [Eesti](et-Home) · [Gaeilge](ga-Home)

Steam Idle Automation **আপনার নিজের** Steam লাইব্রেরির গেমগুলো একে একে সামলায়: খেলার সময় জমায়, চাইলে অ্যাচিভমেন্ট আনলক করে, ফ্রি Steam প্যাকেজ নেয় আর ট্রেডিং কার্ড জোগাড় করে – আসল গেম চালু না করেই। Steam শুধু একটি ছোট অদৃশ্য সহায়ক প্রসেস দেখে, যে নাকি নিজেই গেমটি।

একে ভদ্র এক বদলি ভাবুন: ঘড়ি চালু রাখতে সে গেমের আসনে বসে থাকে, কিন্তু গেমটিকে কখনও ছোঁয় না।

## আমার কোন পেজ দরকার?

| আমি চাই … | পেজ |
|---|---|
| প্রোগ্রাম ডাউনলোড ও ইনস্টল করতে | [ইনস্টলেশন](bn-Installation) |
| প্রথমবার চালু করতে | [শুরু করা](bn-Getting-Started) |
| খেলার সময় জমাতে | [খেলার সময়](bn-Playtime) |
| অ্যাচিভমেন্ট আনলক করতে | [অ্যাচিভমেন্ট](bn-Achievements) |
| ফ্রি গেম ও লাইসেন্স নিতে | [Free Packages](bn-Free-Packages) |
| কার্ড, উইশলিস্ট, কী, সেভগেম, ডিস্কের জায়গা … ব্যবহার করতে | [বাড়তি টুল](bn-Extra-Tools) |
| ফোন থেকে পিসি নিয়ন্ত্রণ করতে | [ফোন রিমোট](bn-Phone-Remote) |
| আমার Steam Deck-এ আইডলের অবস্থা দেখতে | [Steam Deck](bn-Phone-Remote#steam-deck-435) |
| AI অ্যাপ (Claude, ChatGPT …) থেকে প্রোগ্রামকে জিজ্ঞেস বা নিয়ন্ত্রণ করতে | [AI সহকারী (MCP)](bn-AI-Assistants) |
| কমান্ড লিখে চালাতে বা উইন্ডো ছাড়া সার্ভারে চালাতে | [কমান্ড লাইন ও সার্ভার মোড](bn-Command-Line-and-Server) |
| একটি সেটিং খুঁজে দেখতে | [সেটিংসের তালিকা](bn-Settings-Reference) |
| প্রোগ্রাম কোন কোন ফাইল লেখে জানতে | [ডেটা ও গোপনীয়তা](bn-Data-and-Privacy) |
| সমস্যা মেটাতে | [প্রশ্নোত্তর ও সমস্যার সমাধান](bn-FAQ) |
| কোড বানাতে বা বদলাতে | [ডেভেলপার গাইড](bn-Developer-Guide) |

## পিসির জন্য একটিই প্রোগ্রাম

Steam Idle Automation Windows, macOS ও Linux-এর জন্য **একটিই প্রোগ্রাম**, সব জায়গায় একই উইন্ডো।

**পিসির Flutter প্রোগ্রামের পথ শেষ:** তার শেষ সংস্করণ v2.2.8, আর সেটি [নিজের একটি পেজে](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8) পাওয়া যায়। ইনস্টল করা কপি চলতে থাকবে, তবে আর আপডেট পাবে না। সেটিংস ও অগ্রগতি দুটোর একই: এই রিলিজের প্রোগ্রাম ইনস্টল করুন আর যেখানে ছিলেন সেখান থেকেই চালান। ফোনের অ্যাপগুলো থাকছে, প্রতিটি রিলিজের সঙ্গেই আসে।

## জরুরি

- শুধু **আপনার নিজের** Steam অ্যাকাউন্টের জন্য।
- অ্যান্টি-চিট থাকা গেম (CS2, Dota 2, PUBG, Rust …) কখনও আইডল করবেন না। ডিফল্ট হিসেবে সেগুলো বাদ তালিকায় থাকে।
- অ্যাচিভমেন্ট ডিফল্ট হিসেবে **বন্ধ**।
- প্রোগ্রামের কখনও আপনার Steam পাসওয়ার্ড লাগে না।

## আরও
- [README](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/bn/README.md) – সব ফিচার বিস্তারিত
- [ডাউনলোড (সর্বশেষ রিলিজ)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
- [আচরণবিধি](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/bn/CODE_OF_CONDUCT.md) · [অবদান রাখা](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/bn/CONTRIBUTING.md) · [নিরাপত্তা নীতি](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/bn/SECURITY.md) · [প্রবেশযোগ্যতা](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/bn/ACCESSIBILITY.md) · [সাহায্য](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/bn/SUPPORT.md)

*এই উইকি রিপোজিটরির `docs/wiki/`-এ রাখা হয় আর প্রতিটি পরিবর্তনের সঙ্গে নিজে থেকেই প্রকাশিত হয়। বর্তমান সংস্করণ: দেখুন [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases)।*
