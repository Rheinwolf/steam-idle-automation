# कोड साइनिंग नीति

> 🌍 [English](../../CODE_SIGNING.md) · [Deutsch](../de/CODE_SIGNING.md) · [Français](../fr/CODE_SIGNING.md) · [Español](../es/CODE_SIGNING.md) · [Italiano](../it/CODE_SIGNING.md) · [Português (BR)](../pt-BR/CODE_SIGNING.md) · [Nederlands](../nl/CODE_SIGNING.md) · [Polski](../pl/CODE_SIGNING.md) · [Русский](../ru/CODE_SIGNING.md) · [Українська](../uk/CODE_SIGNING.md) · [Türkçe](../tr/CODE_SIGNING.md) · [日本語](../ja/CODE_SIGNING.md) · [简体中文](../zh-CN/CODE_SIGNING.md) · [繁體中文](../zh-TW/CODE_SIGNING.md) · [한국어](../ko/CODE_SIGNING.md) · [العربية](../ar/CODE_SIGNING.md) · **हिन्दी** · [Bahasa Indonesia](../id/CODE_SIGNING.md) · [Tiếng Việt](../vi/CODE_SIGNING.md) · [ไทย](../th/CODE_SIGNING.md) · [বাংলা](../bn/CODE_SIGNING.md) · [اردو](../ur/CODE_SIGNING.md) · [Español (Latinoamérica)](../es-419/CODE_SIGNING.md) · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · [Čeština](../cs/CODE_SIGNING.md) · [Magyar](../hu/CODE_SIGNING.md) · [Română](../ro/CODE_SIGNING.md) · [Svenska](../sv/CODE_SIGNING.md) · [Ελληνικά](../el/CODE_SIGNING.md) · [Български](../bg/CODE_SIGNING.md) · [Dansk](../da/CODE_SIGNING.md) · [Suomi](../fi/CODE_SIGNING.md) · [Norsk bokmål](../nb/CODE_SIGNING.md) · [Hrvatski](../hr/CODE_SIGNING.md) · [Slovenčina](../sk/CODE_SIGNING.md) · [Lietuvių](../lt/CODE_SIGNING.md) · [Slovenščina](../sl/CODE_SIGNING.md) · [Latviešu](../lv/CODE_SIGNING.md) · [Eesti](../et/CODE_SIGNING.md) · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ यह अनुवाद है। अंग्रेज़ी संस्करण मान्य है।

**Free code signing provided by [SignPath.io](https://about.signpath.io/), certificate by [SignPath Foundation](https://signpath.org/).**

**स्थिति:** SignPath Foundation में आवेदन चल रहा है। मंज़ूरी तक Windows फ़ाइलें अभी साइन नहीं हैं।

## क्या साइन होता है

सिर्फ़ वे Windows फ़ाइलें जिन्हें GitHub Actions इस रिपॉज़िटरी के अपने सोर्स कोड से बनाता है: Python की Portable `.exe` और Setup, तथा Combo Setup। निजी कंप्यूटर पर बनी कोई चीज़ साइन नहीं होती, और यह प्रोजेक्ट दूसरों की फ़ाइलें कभी साइन नहीं करता।

## टीम की भूमिकाएँ

- **कमिटर और समीक्षक:** [Rheinwolf](https://github.com/Rheinwolf) (मालिक)। दूसरों के बदलाव मर्ज से पहले जाँचे जाते हैं।
- **स्वीकृतिकर्ता:** [Rheinwolf](https://github.com/Rheinwolf)। हर साइनिंग अनुरोध हाथ से स्वीकृत होता है।
- पहुँच वाले सभी लोग GitHub और SignPath पर मल्टी-फ़ैक्टर ऑथेंटिकेशन इस्तेमाल करते हैं।

## गोपनीयता

यह प्रोग्राम किसी अन्य नेटवर्क सिस्टम को कोई जानकारी नहीं भेजता, जब तक उपयोगकर्ता या इसे इंस्टॉल/चलाने वाला व्यक्ति स्पष्ट रूप से न कहे। यह अपने काम के लिए Steam (स्टोर, कम्युनिटी, Web API) से बात करता है, और सिर्फ़ चालू करने पर IsThereAnyDeal (कीमतें) और GitHub (अपडेट जाँच) से। कोई टेलीमेट्री नहीं।

## समस्या बताएँ

कोई साइन की हुई फ़ाइल ऐसा कुछ करती है जो उसे नहीं करना चाहिए? कृपया [सुरक्षा नीति](SECURITY.md) देखें।
