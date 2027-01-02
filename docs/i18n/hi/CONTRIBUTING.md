# योगदान

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · **हिन्दी** · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ यह एक अनुवाद है। अंग्रेज़ी संस्करण ही मान्य है।

मदद करना चाहने के लिए धन्यवाद! हर बग रिपोर्ट, विचार और अनुवाद का स्वागत है।

## बग रिपोर्ट करें या फ़ीचर माँगें
1. फ़ॉर्म भरें: [गड़बड़ी बताएँ](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) या [सुझाव दें](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml)। GitHub खाता नहीं है? [support@rheinwolf.net](mailto:support@rheinwolf.net) पर लिखें।
2. प्रोग्राम (Python या फ़ोन ऐप), संस्करण और अपना सिस्टम बताएँ।
3. हो सके तो `Documents/Steam Idle Automation` से `steam_idle.log` जोड़ें – **पहले API कुंजियाँ, कुकीज़ और पासवर्ड हटा दें।**

सुरक्षा समस्याएँ कभी सामान्य संदेश या सार्वजनिक पोस्ट में न डालें: देखें [SECURITY.md](SECURITY.md)।

## बदलाव करें
इस रिपॉज़िटरी में pull request केवल मेंटेनर खोल सकता है, क्योंकि हर pull request का नंबर एक संस्करण संख्या है। फिर भी आप अपनी कॉपी में कोड बदलकर उसे दिखा सकते हैं:
1. रिपॉज़िटरी को fork करें और `main` से एक branch बनाएँ।
2. टेस्ट चलाएँ:
   - Python: `python -m unittest discover -s tests` (नए टेस्ट `unittest.TestCase` के रूप में)।
   - फ़ोन ऐप: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`।
3. अपनी branch का लिंक पोस्ट करें: [चर्चा शुरू करें](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general)।

## प्रोजेक्ट के नियम
- **भाषा:** कोड, टिप्पणियाँ और दस्तावेज़ अंग्रेज़ी में। टेक्स्ट और दस्तावेज़ 40 अनुवादों (`docs/i18n/<भाषा>/`) में भी हैं; उन्हें अपडेट करें या अपनी पोस्ट में लिखें कि वे अभी बाकी हैं।
- **संस्करण संख्या:** `main` पर हर बदलाव एक संस्करण है और उसका नंबर उसकी गिनती है: 306वाँ 3.0.6 है, 1648वाँ 16.4.8। Pull request का नंबर भी वही होता है, इसलिए मेंटेनर उसे तभी खोलता है जब उसकी बारी हो।
- **केवल अपना खाता:** दूसरों के खातों, मल्टीप्लेयर धोखे या एंटी-चीट बायपास के लिए कोई फ़ीचर नहीं।
- **उपलब्धियाँ डिफ़ॉल्ट रूप से बंद रहती हैं।**
- **रिपॉज़िटरी में कोई रहस्य नहीं:** कुंजियाँ, कुकीज़, पासवर्ड या साइनिंग फ़ाइलें कभी commit न करें।

## आचार संहिता
भाग लेकर आप [आचार संहिता](CODE_OF_CONDUCT.md) स्वीकार करते हैं।
