# অবদান রাখা

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · **বাংলা** · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ এটি একটি অনুবাদ। ইংরেজি সংস্করণটিই চূড়ান্ত।

সাহায্য করতে চাওয়ার জন্য ধন্যবাদ! প্রতিটি বাগ রিপোর্ট, ভাবনা ও অনুবাদ স্বাগত।

## বাগ জানান বা ফিচার চান
1. ফর্মটি পূরণ করুন: [বাগ জানান](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) বা [ভাবনা জানান](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml)। GitHub অ্যাকাউন্ট নেই? [support@rheinwolf.net](mailto:support@rheinwolf.net)-এ লিখুন।
2. কোন প্রোগ্রাম (Python না ফোন অ্যাপ), কোন সংস্করণ আর আপনার সিস্টেম কী তা জানান।
3. পারলে `Documents/Steam Idle Automation` থেকে `steam_idle.log` জুড়ে দিন – **আগে API কী, কুকি ও পাসওয়ার্ড সরিয়ে নিন।**

নিরাপত্তার সমস্যা কখনও সাধারণ মেসেজ বা পাবলিক পোস্টে লিখবেন না: দেখুন [SECURITY.md](SECURITY.md)।

## পরিবর্তন করুন
এই রিপোজিটরিতে পুল রিকোয়েস্ট শুধু রক্ষণাবেক্ষণকারী খুলতে পারেন, কারণ প্রতিটি পুল রিকোয়েস্টের নম্বরই একটি সংস্করণ নম্বর। তবু আপনি নিজের কপিতে কোড বদলে তা দেখাতে পারেন:
1. রিপোজিটরিটি ফর্ক করুন আর `main` থেকে একটি ব্রাঞ্চ তৈরি করুন।
2. পরীক্ষাগুলো চালান:
   - Python: `python -m unittest discover -s tests` (নতুন পরীক্ষা `unittest.TestCase` হিসেবে লিখুন)।
   - ফোন অ্যাপ: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`।
3. আপনার ব্রাঞ্চের লিংক পোস্ট করুন: [আলোচনা শুরু করুন](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general)।

## প্রজেক্টের নিয়ম
- **ভাষা:** কোড, মন্তব্য ও ডকুমেন্টেশন ইংরেজিতে। ব্যবহারকারীর দেখা লেখা ও ডকুমেন্টেশন আরও 40টি অনুবাদে আছে (`docs/i18n/<lang>/`); অনুগ্রহ করে সেগুলোও আপডেট করুন, বা আপনার পোস্টে বলুন যে সেগুলো এখনও বাকি।
- **সংস্করণ নম্বর:** `main`-এর প্রতিটি পরিবর্তন একটি সংস্করণ, আর তার নম্বর হলো গণনা: 306তমটি 3.0.6, 1648তমটি 16.4.8। পুল রিকোয়েস্টের নম্বরও একই, তাই এর পালা এলে তবেই রক্ষণাবেক্ষণকারী এটি খোলেন।
- **শুধু নিজের অ্যাকাউন্ট:** অন্যের অ্যাকাউন্ট, মাল্টিপ্লেয়ার চিট বা অ্যান্টি-চিট এড়ানোর কোনো ফিচার নয়।
- **অ্যাচিভমেন্ট শুরুতে বন্ধই থাকে।**
- **রিপোজিটরিতে গোপন কিছু নয়:** কী, কুকি, পাসওয়ার্ড বা সাইনিং ফাইল কখনও কমিট করবেন না।

## আচরণবিধি
অংশ নিলে আপনি [আচরণবিধি](CODE_OF_CONDUCT.md) মেনে নিচ্ছেন।
