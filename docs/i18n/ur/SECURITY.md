# سیکیورٹی پالیسی

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · **اردو** · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ یہ ایک ترجمہ ہے۔ معتبر انگریزی ورژن ہی ہے۔

## معاون ورژن
سیکیورٹی کی درستیاں صرف **تازہ ترین ریلیز** کو ملتی ہیں۔ اطلاع دینے سے پہلے براہ کرم اپ ڈیٹ کریں – PC پروگرام اور فون ایپ اپ ڈیٹس خود تلاش کرتے ہیں۔

| ورژن | معاون |
|---|---|
| تازہ ترین 3.x ریلیز | ✅ |
| پرانی ریلیزیں | ❌ |

## کمزوری کی اطلاع دیں
**براہ کرم سیکیورٹی کے مسائل کے لیے عوامی ایشو نہ کھولیں۔**

1. [Security ٹیب](https://github.com/Rheinwolf/steam-idle-automation/security) پر جائیں اور **Report a vulnerability** پر کلک کریں (نجی رپورٹ، صرف مینٹینر اسے دیکھتا ہے)۔
2. بتائیں کہ کیا متاثر ہے (پروگرام، ورژن، سسٹم)، مسئلہ دوبارہ کیسے پیدا ہوتا ہے اور حملہ آور کیا کر سکتا ہے۔
3. اپنی اصلی API کلید، Steam کوکیز یا پاس ورڈ کبھی شامل نہ کریں۔

## آگے کیا ہوتا ہے
- آپ کو **7 دن** کے اندر پہلا جواب ملتا ہے۔
- تصدیق شدہ مسائل جلد از جلد نئی ریلیز میں ٹھیک کیے جاتے ہیں؛ سنگین مسائل پہلے۔
- اگر آپ چاہیں تو تبدیلیوں کی فہرست میں آپ کا نام لکھا جاتا ہے۔
- عوامی طور پر بات کرنے سے پہلے براہ کرم ہمیں مسئلہ ٹھیک کرنے کے لیے مناسب وقت دیں۔

## خاص طور پر حساس حصے
- Free Packages کے لیے **Steam لاگ ان کوکیز** (Windows Credential Manager میں محفوظ)۔
- `config.json` میں **Steam Web API کلید**۔
- **فون ریموٹ:** مقامی ویب سرور، جوڑنے کا کوڈ، TLS سرٹیفکیٹ اور اس کی پننگ۔
- **ورکر پروسیس** جو `steam_api64.dll` / `steamclient64.dll` لوڈ کرتے ہیں۔
- **اپ ڈیٹ کی جانچ اور انسٹالر۔**

## دائرے سے باہر
- وہ مسائل جن کے لیے کسی کا پہلے ہی آپ کے PC یا Windows اکاؤنٹ پر قابو ہونا ضروری ہو۔
- Steam کے اپنے قواعد یا حدیں (مثلاً مفت لائسنس کی حد)۔
- Steam، Windows یا کسی اور سافٹ ویئر کی خرابیاں جو ہم ساتھ نہیں دیتے۔
