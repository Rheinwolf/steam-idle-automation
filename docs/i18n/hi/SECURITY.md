# सुरक्षा नीति

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · **हिन्दी** · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ यह एक अनुवाद है। अंग्रेज़ी संस्करण ही मान्य है।

## समर्थित संस्करण
सुरक्षा सुधार केवल **नवीनतम रिलीज़** को मिलते हैं। रिपोर्ट करने से पहले अपडेट करें – PC प्रोग्राम और फ़ोन ऐप खुद अपडेट जाँचते हैं।

| संस्करण | समर्थित |
|---|---|
| नवीनतम 3.x रिलीज़ | ✅ |
| पुरानी रिलीज़ | ❌ |

## कमज़ोरी की रिपोर्ट करें
**कृपया सुरक्षा समस्याओं के लिए सार्वजनिक issue न खोलें।**

1. [Security टैब](https://github.com/Rheinwolf/steam-idle-automation/security) पर जाएँ और **Report a vulnerability** पर क्लिक करें (निजी रिपोर्ट, केवल मेंटेनर देखते हैं)।
2. बताएँ कि क्या प्रभावित है (प्रोग्राम, संस्करण, सिस्टम), इसे कैसे दोहराया जाए और हमलावर क्या कर सकता है।
3. अपनी असली API कुंजी, Steam कुकीज़ या पासवर्ड कभी शामिल न करें।

## आगे क्या होता है
- **7 दिनों** के भीतर पहला जवाब मिलता है।
- पुष्ट समस्याएँ जल्द से जल्द नई रिलीज़ में ठीक की जाती हैं, गंभीर पहले।
- चाहें तो चेंजलॉग में आपका नाम दिया जाता है।
- सार्वजनिक रूप से बात करने से पहले हमें ठीक करने के लिए उचित समय दें।

## विशेष रूप से संवेदनशील हिस्से
- Free Packages के लिए **Steam लॉगिन कुकीज़** (Windows क्रेडेंशियल मैनेजर में सहेजी गई)।
- `config.json` में **Steam Web API कुंजी**।
- **फ़ोन रिमोट:** लोकल वेब सर्वर, पेयरिंग कोड, TLS सर्टिफ़िकेट और पिनिंग।
- `steam_api64.dll` / `steamclient64.dll` लोड करने वाली **worker प्रक्रियाएँ**।
- **अपडेट जाँच और इंस्टॉलर।**

## दायरे से बाहर
- ऐसी समस्याएँ जिनके लिए किसी का पहले से आपके PC या Windows खाते पर नियंत्रण होना ज़रूरी है।
- Steam के अपने नियम या सीमाएँ (जैसे मुफ़्त लाइसेंस की सीमा)।
- Steam, Windows या ऐसे अन्य सॉफ़्टवेयर के बग जो हम नहीं देते।
