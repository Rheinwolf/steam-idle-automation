<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. एक साथ 32 गेम। मेहनत शून्य।" width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · **हिन्दी** · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## बिना खेले खेल का समय जुटाएँ

यह प्रोग्राम आपके Steam गेम के लिए खेल का समय जुटाता है, **एक साथ 32 तक और उनमें से एक भी चलाए बिना**। आप शुरू करें पर क्लिक करते हैं, कॉफ़ी लेने जाते हैं, और आपकी लाइब्रेरी अपने आप पूरी होती जाती है।

साथ में उपलब्धियाँ, मुफ़्त गेम, ट्रेडिंग कार्ड, आँकड़े और फ़ोन के लिए एक ऐप भी है। सब कुछ एक असली विंडो में: न टर्मिनल, न कॉन्फ़िगरेशन फ़ाइलें, न कंप्यूटर साइंस की डिग्री।

**[⬇️ डाउनलोड](#डाउनलोड)** · **[🚀 शुरुआत](https://github.com/Rheinwolf/steam-idle-automation/wiki/hi-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/hi-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **शुरू करने से पहले इसे एक बार पढ़ लें**
>
> **इसे किसने बनाया।** सारा कोड एक AI (Claude) लिखता है, एक भी लाइन मेरी नहीं है। विचार, सुविधाएँ, डिज़ाइन और जाँच मेरी ओर से हैं। मुझे प्रोग्रामिंग नहीं आती, फिर भी इसमें बहुत मज़ा आता है। यह बात खुलकर इसलिए बताई है ताकि आप ख़ुद तय कर सकें कि प्रोग्राम पर भरोसा करना है या नहीं। पूरा सोर्स कोड यहीं है और कोई भी उसे जाँच सकता है।
>
> **यह क्यों बना।** ऐसे ज़्यादातर टूल टेक्स्ट, टर्मिनल और कॉन्फ़िगरेशन फ़ाइलों से बने होते हैं। मुझे ऐसा इंटरफ़ेस चाहिए था जिसे हर कोई तुरंत समझ ले, साथ में फ़ोन से नियंत्रण और बाकी सब कुछ।
>
> **Steam इसके बारे में क्या सोचता है।** कुछ अच्छा नहीं। [Steam सब्सक्राइबर एग्रीमेंट](https://store.steampowered.com/subscriber_agreement/) की धारा 4 स्वचालित प्रोग्राम पर रोक लगाती है और नकली खेल समय को उदाहरण के रूप में गिनाती है। इसलिए Valve बिना चेतावनी के भी किसी खाते को सीमित या बंद कर सकता है। अलग-अलग गेम के अपने नियम भी हो सकते हैं। इसलिए प्रोग्राम केवल **अपने** खाते के साथ इस्तेमाल करें और **ऐसे गेम के साथ कभी नहीं जिनमें एंटी-चीट सुरक्षा हो**: वहाँ बैन लग सकता है। उपलब्धियाँ अनलॉक करना शुरू से बंद रहता है।
>
> **ज़िम्मेदारी और लाइसेंस।** प्रोग्राम आप अपने जोखिम पर इस्तेमाल करते हैं, कोई गारंटी नहीं है। सोर्स कोड [MIT लाइसेंस](../../../LICENSE) के तहत है: जब तक लाइसेंस का पाठ साथ रहे, आप उसे इस्तेमाल कर सकते, बदल सकते और बाँट सकते हैं। तैयार PC प्रोग्राम पर अंदर मौजूद विंडो लाइब्रेरी के कारण GPLv3 लागू होता है। यह प्रोजेक्ट Valve Corporation से जुड़ा नहीं है। Steam और Steam लोगो Valve Corporation के ट्रेडमार्क हैं।
>
> **मदद का दिल से स्वागत है।** मुझे प्रोग्रामिंग नहीं आती, इसलिए हर सुझाव दोगुना क़ीमती है: कोई गड़बड़ी, कोई विचार या कोई अटपटा वाक्य, क्योंकि अनुवाद भी AI ही लिखता है। सारे रास्ते [समुदाय](#समुदाय) में हैं।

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

## डाउनलोड

| आपका डिवाइस | [रिलीज़ पेज](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) से यह फ़ाइल |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

फिर Steam चलाएँ, प्रोग्राम खोलें और **टेस्ट (2 मि.)** पर क्लिक करें। अगर Steam कोई चलता हुआ गेम दिखाए, तो सब ठीक है और बाकी काम **▶ शुरू करें** कर देता है। प्रोग्राम आपका Steam पासवर्ड कभी नहीं पूछता।

📖 [इंस्टॉलेशन](https://github.com/Rheinwolf/steam-idle-automation/wiki/hi-Installation)

# यह क्या-क्या कर सकता है

<sub>सभी तस्वीरों के गेम, नाम और संख्याएँ काल्पनिक हैं।</sub>

## ⏱ खेलने का समय

लक्ष्य आप तय करते हैं, प्रोग्राम सूची पूरी करता है: तय घंटे, गेम पूरा करने का सामान्य समय, या जब तक उसकी क़ीमत वसूल न हो जाए। आप ख़ुद कोई गेम शुरू करें, तो यह जगह छोड़ देता है।

<img src="../../../docs/screenshots/hi/playtime.webp" alt="खेलने का समय" width="100%">

📖 [खेलने का समय](https://github.com/Rheinwolf/steam-idle-automation/wiki/hi-Playtime)

## 🏆 उपलब्धियाँ

देखें कि हर गेम में क्या बाकी है, और चाहें तो उसे अनलॉक करें। रफ़्तार और क्रम आप तय करते हैं, चाहें तो असली खिलाड़ियों जितने आराम से, न कि सब कुछ एक सेकंड में।

<img src="../../../docs/screenshots/hi/achievements.webp" alt="उपलब्धियाँ" width="100%">

📖 [उपलब्धियाँ](https://github.com/Rheinwolf/steam-idle-automation/wiki/hi-Achievements)

## 🎁 मुफ़्त गेम और ट्रेडिंग कार्ड

मुफ़्त Steam पैकेज ढूँढता है और Steam की सीमा के अंदर उन्हें पीछे-पीछे ले लेता है। Epic, GOG और Prime के मुफ़्त गेम की ख़बर देता है, और चाहें तो ट्रेडिंग कार्ड भी साथ जुटा लेता है।

<img src="../../../docs/screenshots/hi/free-packages.webp" alt="मुफ़्त गेम और ट्रेडिंग कार्ड" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/hi-Free-Packages)

## 📚 शर्म का ढेर

वह सब जो आपने ख़रीदा और कभी छुआ नहीं, और उसे पूरा करने में लगने वाला समय। सिर्फ़ असली घंटे गिने जाते हैं, आइडल समय घटा दिया जाता है। ख़ुद को धोखा देना वैसे भी बेवकूफ़ी होगी।

<img src="../../../docs/screenshots/hi/library.webp" alt="शर्म का ढेर" width="100%">

## 🎲 गेम नाइट

टिक करें कि आज कौन खेल रहा है, और देखें कि कौन से गेम सबके पास हैं, किसके पास क्या नहीं है और उसकी क़ीमत क्या है। सहमति न बने तो प्रोग्राम पर्ची निकालता है।

<img src="../../../docs/screenshots/hi/friends.webp" alt="गेम नाइट" width="100%">

## 📊 आँकड़े

आपका कुल खेल समय, आपकी रैंक और वह दिन जब आप अगले पड़ाव पर पहुँचेंगे। यहीं से साल का लेखा-जोखा, खेल डायरी, छूटे हुए DLC और दर्जन भर से ज़्यादा दूसरे टूल भी खुलते हैं।

<img src="../../../docs/screenshots/hi/statistics.webp" alt="आँकड़े" width="100%">

📖 [अतिरिक्त टूल](https://github.com/Rheinwolf/steam-idle-automation/wiki/hi-Extra-Tools)

## 📱 Android ऐप

सोफ़े से सब कुछ देखें और चलाएँ, घर पर भी और बाहर भी, एन्क्रिप्टेड और बिना खाते के। विजेट, सूचनाओं और साल के लेखे-जोखे के साथ; यह ख़ुद को अपडेट भी कर सकता है।

<img src="../../../docs/screenshots/hi/android.webp" alt="Android ऐप" width="100%">

📖 [फ़ोन रिमोट](https://github.com/Rheinwolf/steam-idle-automation/wiki/hi-Phone-Remote)

## 🍏 iPhone, iPad और Mac

**iPhone और iPad:** Apple के काँच जैसे रूप में एक अलग ऐप, जिसमें Android ऐप की हर चीज़ है, साथ में Siri और लाइव ऐक्टिविटी। यह App Store में नहीं है। इसे [Sideloadly](https://sideloadly.io/) और अपने मुफ़्त Apple ID से इंस्टॉल करें; तब Apple इसे एक बार में 7 दिन चलने देता है और Sideloadly PC से इसे नया कर देता है। मुफ़्त Apple ID के साथ विजेट और असली पुश सूचनाएँ ज़्यादातर बंद रहती हैं।

<img src="../../../docs/screenshots/hi/iphone.webp" alt="iPhone, iPad और Mac" width="100%">

**Mac:** Windows वाला ही प्रोग्राम, Apple Silicon वाले Mac के लिए। पहली बार राइट-क्लिक करके **खोलें** चुनें, क्योंकि Apple इस ऐप को नहीं जानता। Mac पर Steam नहीं बताता कि आप ख़ुद कौन सा गेम खेल रहे हैं, इसलिए उस पर निर्भर सुविधाएँ वहाँ नहीं हैं।

## 🧭 ब्राउज़र एक्सटेंशन

सीधे Steam के पेज पर दिखाता है कि गेम कितना आगे है, उसकी क़ीमत क्या है और क्या वह चल रहा है। वहीं से शुरू और बंद भी कर सकते हैं।

<img src="../../../docs/screenshots/hi/browser.webp" alt="ब्राउज़र एक्सटेंशन" width="100%">

## 🤖 AI सहायक

Claude, ChatGPT या किसी और से पूछें: “मेरी लाइब्रेरी कहाँ तक पहुँची?” वे तभी पढ़ सकते हैं जब आप इसे चालू करें, और नियंत्रण दूसरी हाँ के बाद ही मिलता है।

<img src="../../../docs/screenshots/hi/assistants.webp" alt="AI सहायक" width="100%">

📖 [AI असिस्टेंट (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/hi-AI-Assistants) · [कमांड लाइन और सर्वर मोड](https://github.com/Rheinwolf/steam-idle-automation/wiki/hi-Command-Line-and-Server)

## 🎨 रूप-रंग

दस डिज़ाइन या आपके अपने रंग, 1,800 से ज़्यादा फ़ॉन्ट, 41 भाषाएँ और 3 बोलियाँ। लो जर्मन भी शामिल है, क्योंकि यह हो सकता था।

<img src="../../../docs/screenshots/hi/designs.webp" alt="रूप-रंग" width="100%">

## 🔑 क्या मुझे API कुंजी चाहिए?

नहीं। बिना कुंजी के प्रोग्राम आपकी लाइब्रेरी सीधे Steam से पढ़ता है। [मुफ़्त कुंजी](https://steamcommunity.com/dev/apikey) के साथ इसे आपके दूसरे डिवाइस के घंटे भी पता होते हैं, बशर्ते आपके गेम की जानकारी सार्वजनिक हो।

📖 [API कुंजी के साथ या बिना?](https://github.com/Rheinwolf/steam-idle-automation/wiki/hi-Getting-Started#api-कुंजी-के-साथ-या-बिना) · [डेटा और गोपनीयता](https://github.com/Rheinwolf/steam-idle-automation/wiki/hi-Data-and-Privacy)

# सब कुछ कैसे शुरू हुआ

पहला संस्करण टेक्स्ट की ठीक एक लाइन था। वह दिन था 13 दिसंबर 2026।

**0.0.6 · पहली असली विंडो** · 13 दिसंबर 2026

<img src="../../../docs/history/v0.0.6.webp" alt="पहली असली विंडो" width="100%">

**0.6.5 · फ़ोन ऐप** · 19 दिसंबर 2026

<img src="../../../docs/history/v0.6.5.webp" alt="फ़ोन ऐप" width="100%">

**1.5.8 · नई विंडो** · 22 दिसंबर 2026

<img src="../../../docs/history/v1.5.8.webp" alt="नई विंडो" width="100%">

**3.6.8 · Discord सर्वर भी बताता है** · 31 दिसंबर 2026

<img src="../../../docs/history/v3.6.8.webp" alt="Discord सर्वर भी बताता है" width="100%">

**📜 [सभी बड़े अपडेट और तस्वीरों के साथ पूरी कहानी](HISTORY.md)** · [रोडमैप](ROADMAP.md) · [परिवर्तन लॉग](CHANGELOG.md)

# समुदाय

**[💬 Discord सर्वर पर आएँ](https://discord.gg/tMVYPW7TgJ)**: सवालों, गड़बड़ियों और इच्छाओं के लिए फ़ोरम, और आपकी भाषा में हर अपडेट।

| 🐞 [गड़बड़ी बताएँ](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [सुझाव दें](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [अनुवाद सुधारें](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [चर्चा शुरू करें](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [FAQ और समस्या निवारण](https://github.com/Rheinwolf/steam-idle-automation/wiki/hi-FAQ) | 🆘 [सहायता और संपर्क](SUPPORT.md) |

[आचार संहिता](CODE_OF_CONDUCT.md) लागू है। संक्षेप में: अच्छे से पेश आएँ।

# डेवलपर के लिए

| 🛠️ [योगदान](CONTRIBUTING.md) | 📘 [डेवलपर गाइड](https://github.com/Rheinwolf/steam-idle-automation/wiki/hi-Developer-Guide) | 🔌 [Remote API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [सुरक्षा नीति](SECURITY.md) |
| ✍️ [कोड साइनिंग नीति](CODE_SIGNING.md) | ♿ [सुगम्यता](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/hi-Home) |

# लाइसेंस

[MIT](../../../LICENSE) – केवल अंग्रेज़ी लाइसेंस पाठ ही कानूनी रूप से बाध्यकारी है।

तैयार Python प्रोग्राम में PySide6 (LGPLv3) और PySide6-Fluent-Widgets (GPLv3) भी शामिल हैं, इसलिए वह GPLv3 की शर्तों पर वितरित होता है। इस रिपॉज़िटरी का स्रोत कोड MIT ही रहता है। QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).

<sub>यह एक अनुवाद है। अंग्रेज़ी संस्करण ही मान्य है।</sub>
