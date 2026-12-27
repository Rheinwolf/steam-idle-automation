# योगदान

> 🌍 [English](../../../CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · **हिन्दी**

> ℹ️ यह एक अनुवाद है। अंग्रेज़ी संस्करण ही मान्य है।

मदद करना चाहने के लिए धन्यवाद! हर बग रिपोर्ट, विचार, अनुवाद और pull request का स्वागत है।

## बग रिपोर्ट करें या फ़ीचर माँगें
1. [support@rheinwolf.net](mailto:support@rheinwolf.net) पर लिखें कि क्या हुआ या आप क्या चाहते हैं।
2. प्रोग्राम (Python या फ़ोन ऐप), संस्करण और अपना सिस्टम बताएँ।
3. हो सके तो `Documents/Steam Idle Automation` से `steam_idle.log` जोड़ें – **पहले API कुंजियाँ, कुकीज़ और पासवर्ड हटा दें।**

सुरक्षा समस्याएँ कभी सामान्य संदेश या सार्वजनिक pull request में न डालें: देखें [SECURITY.md](SECURITY.md)।

## बदलाव करें
1. रिपॉज़िटरी को fork करें और `main` से एक branch बनाएँ।
2. टेस्ट चलाएँ:
   - Python: `python -m unittest discover -s tests` (नए टेस्ट `unittest.TestCase` के रूप में)।
   - फ़ोन ऐप: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`।
3. `CHANGELOG.md` / `CHANGELOG-Python.md` / `CHANGELOG-Mobile.md` में एक प्रविष्टि जोड़ें।
4. pull request खोलें और टेम्पलेट भरें।

## प्रोजेक्ट के नियम
- **भाषा:** कोड, टिप्पणियाँ और दस्तावेज़ अंग्रेज़ी में। टेक्स्ट और दस्तावेज़ 16 अनुवादों (`docs/i18n/<भाषा>/`) में भी हैं; उन्हें अपडेट करें या pull request में लिखें कि वे अभी बाकी हैं।
- **संस्करण संख्या:** `main` पर हर बदलाव एक संस्करण है और उसका नंबर उसकी गिनती है: 306वाँ 3.0.6 है, 1648वाँ 16.4.8। Pull request का नंबर भी वही होता है, इसलिए उसे तभी खोलें जब उसकी बारी हो।
- **केवल अपना खाता:** दूसरों के खातों, मल्टीप्लेयर धोखे या एंटी-चीट बायपास के लिए कोई फ़ीचर नहीं।
- **उपलब्धियाँ डिफ़ॉल्ट रूप से बंद रहती हैं।**
- **रिपॉज़िटरी में कोई रहस्य नहीं:** कुंजियाँ, कुकीज़, पासवर्ड या साइनिंग फ़ाइलें कभी commit न करें।

## आचार संहिता
भाग लेकर आप [आचार संहिता](CODE_OF_CONDUCT.md) स्वीकार करते हैं।
