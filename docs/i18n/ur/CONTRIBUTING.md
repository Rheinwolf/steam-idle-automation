# حصہ ڈالیں

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · **اردو** · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ یہ ایک ترجمہ ہے۔ معتبر انگریزی ورژن ہی ہے۔

مدد کرنے کا ارادہ رکھنے پر شکریہ! خرابی کی ہر اطلاع، ہر خیال اور ہر ترجمہ خوش آمدید۔

## خرابی کی اطلاع دیں یا کوئی خصوصیت مانگیں
1. فارم بھریں: [خرابی کی اطلاع دیں](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) یا [خیال تجویز کریں](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml)۔ GitHub اکاؤنٹ نہیں؟ [support@rheinwolf.net](mailto:support@rheinwolf.net) پر لکھیں۔
2. بتائیں کہ کون سا پروگرام ہے (Python یا فون ایپ)، اس کا ورژن اور آپ کا سسٹم۔
3. ہو سکے تو `Documents/Steam Idle Automation` سے `steam_idle.log` ساتھ لگائیں – **پہلے API کلیدیں، کوکیز اور پاس ورڈ ہٹا دیں۔**

سیکیورٹی کے مسائل کبھی عام پیغام یا عوامی پوسٹ میں نہ لکھیں: دیکھیں [SECURITY.md](SECURITY.md)۔

## تبدیلی کریں
اس ریپوزٹری میں پل ریکویسٹ صرف مینٹینر کھول سکتا ہے، کیونکہ ہر پل ریکویسٹ کا نمبر ایک ورژن نمبر ہے۔ آپ پھر بھی اپنی کاپی میں کوڈ بدل کر دکھا سکتے ہیں:
1. ریپوزٹری کو فورک کریں اور `main` سے ایک برانچ بنائیں۔
2. ٹیسٹ چلائیں:
   - Python: `python -m unittest discover -s tests` (نئے ٹیسٹ `unittest.TestCase` کے طور پر لکھیں)۔
   - فون ایپ: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`۔
3. اپنی برانچ کا لنک پوسٹ کریں: [گفتگو شروع کریں](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general)۔

## پروجیکٹ کے قواعد
- **زبان:** کوڈ، تبصرے اور دستاویزات انگریزی میں۔ صارف کو نظر آنے والے متن اور دستاویزات 40 ترجموں میں بھی موجود ہیں (`docs/i18n/<lang>/`)؛ براہ کرم انہیں اپ ڈیٹ کریں یا اپنی پوسٹ میں لکھیں کہ یہ ابھی باقی ہے۔
- **ورژن نمبر:** `main` پر ہر تبدیلی ایک ورژن ہے، اور اس کا نمبر گنتی ہے: 306ویں 3.0.6 ہے، 1648ویں 16.4.8۔ پل ریکویسٹ کا نمبر بھی یہی ہوتا ہے، اس لیے مینٹینر اسے تبھی کھولتا ہے جب اسی کی باری ہو۔
- **صرف آپ کا اپنا اکاؤنٹ:** دوسروں کے اکاؤنٹس، ملٹی پلیئر میں دھوکے یا اینٹی چیٹ سے بچنے کے لیے کوئی خصوصیت نہیں۔
- **اچیومنٹس ڈیفالٹ میں بند رہتے ہیں۔**
- **ریپوزٹری میں کوئی راز نہیں:** کلیدیں، کوکیز، پاس ورڈ یا دستخط کی فائلیں کبھی کمٹ نہ کریں۔

## ضابطہ اخلاق
حصہ لے کر آپ [ضابطہ اخلاق](CODE_OF_CONDUCT.md) سے اتفاق کرتے ہیں۔
