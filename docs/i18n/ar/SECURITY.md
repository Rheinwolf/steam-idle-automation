# سياسة الأمان

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · **العربية** · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ هذه ترجمة. النسخة الإنجليزية هي المعتمدة.

## الإصدارات المدعومة
لا يحصل على إصلاحات الأمان سوى **أحدث إصدار**. حدّث قبل الإبلاغ – يبحث برنامج الحاسوب وتطبيق الهاتف عن التحديثات بنفسيهما.

| الإصدار | مدعوم |
|---|---|
| أحدث إصدار 3.x | ✅ |
| الإصدارات الأقدم | ❌ |

## الإبلاغ عن ثغرة
**من فضلك لا تفتح بلاغًا عامًا لمشكلات الأمان.**

1. اذهب إلى [تبويب Security](https://github.com/Rheinwolf/steam-idle-automation/security) واضغط **Report a vulnerability** (بلاغ خاص لا يراه إلا المشرف).
2. صف ما الذي يتأثر (البرنامج، الإصدار، النظام)، وكيف تُعاد المشكلة، وما الذي يمكن أن يفعله المهاجم.
3. لا ترفق أبدًا مفتاح API الحقيقي أو ملفات تعريف ارتباط Steam أو كلمات المرور.

## ماذا يحدث بعد ذلك
- تتلقى أول رد خلال **7 أيام**.
- تُصلح المشكلات المؤكدة بأسرع ما يمكن في إصدار جديد، والخطيرة أولًا.
- يُذكر اسمك في سجل التغييرات إن رغبت.
- امنحنا وقتًا معقولًا للإصلاح قبل الحديث عن المشكلة علنًا.

## مناطق حساسة بشكل خاص
- **ملفات تعريف ارتباط تسجيل الدخول إلى Steam** لميزة Free Packages (محفوظة في مدير بيانات الاعتماد في Windows).
- **مفتاح Steam Web API** في `config.json`.
- **التحكم عن بُعد بالهاتف:** خادم ويب محلي، رمز الاقتران، شهادة TLS والتثبيت (Pinning).
- **عمليات worker** التي تحمّل `steam_api64.dll` / `steamclient64.dll`.
- **فحص التحديثات وبرامج التثبيت.**

## خارج النطاق
- المشكلات التي تتطلب أن يكون شخص ما مسيطرًا أصلًا على حاسوبك أو حساب Windows.
- قواعد Steam أو حدوده الخاصة (مثل حد التراخيص المجانية).
- الأخطاء في Steam أو Windows أو برامج أخرى لا نوزّعها.
