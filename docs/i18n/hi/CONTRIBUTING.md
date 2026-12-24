# योगदान

> 🌍 [English](../../../CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · **हिन्दी**

> ℹ️ यह एक अनुवाद है। अंग्रेज़ी संस्करण ही मान्य है।

मदद करना चाहने के लिए धन्यवाद! हर बग रिपोर्ट, विचार, अनुवाद और pull request का स्वागत है।

## बग रिपोर्ट करें या फ़ीचर माँगें
1. पहले [मौजूदा issues](https://github.com/Rheinwolf/steam-idle-automation/issues) में खोजें।
2. **Bug report** या **Feature request** फ़ॉर्म से नया issue खोलें।
3. प्रोग्राम (Python/Tkinter, Flutter/Dart या फ़ोन ऐप), संस्करण और अपना सिस्टम बताएँ।
4. हो सके तो `Documents/Steam Idle Automation` से `steam_idle.log` जोड़ें – **पहले API कुंजियाँ, कुकीज़ और पासवर्ड हटा दें।**

सुरक्षा समस्याएँ कभी सार्वजनिक issue में न डालें: देखें [SECURITY.md](SECURITY.md)।

## बदलाव करें
1. रिपॉज़िटरी को fork करें और `main` से एक branch बनाएँ।
2. दोनों डेस्कटॉप प्रोग्राम एक जैसे रखें: `src/steam_idle/` में कोई फ़ीचर आमतौर पर `flutter_preview/lib/` में भी चाहिए।
3. टेस्ट चलाएँ:
   - Python: `python -m unittest discover -s tests` (नए टेस्ट `unittest.TestCase` के रूप में)।
   - Flutter: `cd flutter_preview && flutter test`।
   - फ़ोन ऐप: `cd mobile && flutter test`।
4. `CHANGELOG-Python.md` / `CHANGELOG-Flutter.md` / `CHANGELOG-Mobile.md` में एक प्रविष्टि जोड़ें।
5. pull request खोलें और टेम्पलेट भरें।

## प्रोजेक्ट के नियम
- **भाषा:** कोड, टिप्पणियाँ और दस्तावेज़ अंग्रेज़ी में। टेक्स्ट और दस्तावेज़ 16 अनुवादों (`docs/i18n/<भाषा>/`) में भी हैं; उन्हें अपडेट करें या pull request में लिखें कि वे अभी बाकी हैं।
- **संस्करण संख्या:** सभी प्रोग्रामों के लिए एक साझा संख्या, कोई दो-अंकीय भाग नहीं (3.2.9 के बाद 3.3.0)। छोटे सुधार केवल आखिरी भाग बढ़ाते हैं।
- **केवल अपना खाता:** दूसरों के खातों, मल्टीप्लेयर धोखे या एंटी-चीट बायपास के लिए कोई फ़ीचर नहीं।
- **उपलब्धियाँ डिफ़ॉल्ट रूप से बंद रहती हैं।**
- **रिपॉज़िटरी में कोई रहस्य नहीं:** कुंजियाँ, कुकीज़, पासवर्ड या साइनिंग फ़ाइलें कभी commit न करें।

## आचार संहिता
भाग लेकर आप [आचार संहिता](CODE_OF_CONDUCT.md) स्वीकार करते हैं।
