# المساهمة

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · **العربية** · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ هذه ترجمة. النسخة الإنجليزية هي المعتمدة.

شكرًا لرغبتك في المساعدة! نرحّب بكل بلاغ عن خطأ وكل فكرة وترجمة.

## الإبلاغ عن خطأ أو طلب ميزة
1. املأ النموذج: [الإبلاغ عن خطأ](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) أو [اقتراح فكرة](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). ليس لديك حساب GitHub؟ اكتب إلى [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. اذكر البرنامج (Python أو تطبيق الهاتف) والإصدار ونظامك.
3. أرفق إن أمكن الملف `steam_idle.log` من `المستندات/Steam Idle Automation` – **احذف أولًا مفاتيح API وملفات تعريف الارتباط وكلمات المرور.**

مشكلات الأمان لا تُكتب أبدًا في رسالة عادية أو في منشور عام: راجع [SECURITY.md](SECURITY.md).

## إجراء تغيير
في هذا المستودع لا يفتح طلبات الدمج إلا المشرف، لأن رقم كل طلب دمج هو رقم إصدار. ومع ذلك يمكنك تعديل الشيفرة في نسختك الخاصة وعرضها:
1. انسخ المستودع (Fork) وأنشئ فرعًا من `main`.
2. شغّل الاختبارات:
   - Python: `python -m unittest discover -s tests` (اكتب الاختبارات الجديدة كـ `unittest.TestCase`).
   - تطبيق الهاتف: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. انشر رابط فرعك: [بدء نقاش](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## قواعد المشروع
- **اللغة:** الشيفرة والتعليقات والوثائق بالإنجليزية. توجد النصوص والوثائق أيضًا في 40 ترجمة (`docs/i18n/<اللغة>/`)؛ حدّثها أو اذكر في منشورك أنها ما زالت ناقصة.
- **أرقام الإصدارات:** كل تغيير على `main` هو إصدار واحد ورقمه هو ترتيبه: رقم 306 هو 3.0.6 ورقم 1648 هو 16.4.8. يحمل طلب السحب الرقم نفسه، فلا يفتحه المشرف إلا عندما يحين دوره.
- **حسابك فقط:** لا ميزات لحسابات الآخرين أو للغش في الألعاب الجماعية أو لتجاوز مكافحة الغش.
- **الإنجازات تبقى معطّلة افتراضيًا.**
- **لا أسرار في المستودع:** لا ترفع أبدًا مفاتيح أو ملفات تعريف ارتباط أو كلمات مرور أو ملفات توقيع.

## مدونة السلوك
بمشاركتك فإنك توافق على [مدونة السلوك](CODE_OF_CONDUCT.md).
