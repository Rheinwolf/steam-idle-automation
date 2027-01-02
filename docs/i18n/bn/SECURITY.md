# নিরাপত্তা নীতি

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · **বাংলা** · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ এটি একটি অনুবাদ। ইংরেজি সংস্করণটিই চূড়ান্ত।

## সমর্থিত সংস্করণ
নিরাপত্তার সংশোধন পায় শুধু **সর্বশেষ রিলিজ**। জানানোর আগে আপডেট করে নিন – পিসির প্রোগ্রাম ও ফোন অ্যাপ নিজে থেকেই আপডেট খোঁজে।

| সংস্করণ | সমর্থিত |
|---|---|
| সর্বশেষ 3.x রিলিজ | ✅ |
| পুরোনো রিলিজ | ❌ |

## দুর্বলতা জানান
**অনুগ্রহ করে নিরাপত্তার সমস্যার জন্য পাবলিক ইস্যু খুলবেন না।**

1. [Security ট্যাবে](https://github.com/Rheinwolf/steam-idle-automation/security) যান আর **Report a vulnerability** ক্লিক করুন (গোপন রিপোর্ট, শুধু রক্ষণাবেক্ষণকারী দেখেন)।
2. কী প্রভাবিত হচ্ছে (প্রোগ্রাম, সংস্করণ, সিস্টেম), কীভাবে আবার ঘটানো যায় আর একজন আক্রমণকারী কী করতে পারে তা লিখুন।
3. আপনার আসল API কী, Steam কুকি বা পাসওয়ার্ড কখনও দেবেন না।

## এরপর যা হয়
- **7 দিনের** মধ্যে প্রথম উত্তর পাবেন।
- নিশ্চিত হওয়া সমস্যা যত দ্রুত সম্ভব নতুন রিলিজে ঠিক করা হয়; গুরুতরগুলো আগে।
- চাইলে পরিবর্তনের তালিকায় আপনার নাম উল্লেখ করা হবে।
- প্রকাশ্যে বলার আগে সমস্যাটি ঠিক করার জন্য আমাদের যুক্তিসঙ্গত সময় দিন।

## বিশেষভাবে সংবেদনশীল জায়গা
- Free Packages-এর জন্য **Steam লগইন কুকি** (Windows Credential Manager-এ রাখা)।
- `config.json`-এ **Steam Web API কী**।
- **ফোন রিমোট:** লোকাল ওয়েব সার্ভার, পেয়ারিং কোড, TLS সার্টিফিকেট ও পিনিং।
- **ওয়ার্কার প্রসেস**, যেগুলো `steam_api64.dll` / `steamclient64.dll` লোড করে।
- **আপডেট খোঁজা ও ইনস্টলার।**

## আওতার বাইরে
- এমন সমস্যা যার জন্য আগে থেকেই আপনার পিসি বা Windows অ্যাকাউন্টের নিয়ন্ত্রণ থাকা লাগে।
- Steam-এর নিজের নিয়ম বা সীমা (যেমন ফ্রি লাইসেন্সের সীমা)।
- Steam, Windows বা অন্য যে সফটওয়্যার আমরা দিই না, তার বাগ।
