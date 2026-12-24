# المساهمة

> 🌍 [English](../../../CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · **العربية** · [हिन्दी](../hi/CONTRIBUTING.md)

> ℹ️ هذه ترجمة. النسخة الإنجليزية هي المعتمدة.

شكرًا لرغبتك في المساعدة! نرحّب بكل بلاغ عن خطأ وكل فكرة وترجمة وطلب دمج.

## الإبلاغ عن خطأ أو طلب ميزة
1. ابحث أولًا في [البلاغات الموجودة](https://github.com/Rheinwolf/steam-idle-automation/issues).
2. افتح بلاغًا جديدًا باستخدام نموذج **Bug report** أو **Feature request**.
3. اذكر البرنامج (Python/Tkinter أو Flutter/Dart أو تطبيق الهاتف) والإصدار ونظامك.
4. أرفق إن أمكن الملف `steam_idle.log` من `المستندات/Steam Idle Automation` – **احذف أولًا مفاتيح API وملفات تعريف الارتباط وكلمات المرور.**

مشكلات الأمان لا تُنشر أبدًا في بلاغ عام: راجع [SECURITY.md](SECURITY.md).

## إجراء تغيير
1. انسخ المستودع (Fork) وأنشئ فرعًا من `main`.
2. حافظ على تطابق برنامجَي سطح المكتب: الميزة في `src/steam_idle/` تحتاج عادة إلى مثيلها في `flutter_preview/lib/`.
3. شغّل الاختبارات:
   - Python: `python -m unittest discover -s tests` (اكتب الاختبارات الجديدة كـ `unittest.TestCase`).
   - Flutter: `cd flutter_preview && flutter test`.
   - تطبيق الهاتف: `cd mobile && flutter test`.
4. أضف سطرًا إلى `CHANGELOG-Python.md` / `CHANGELOG-Flutter.md` / `CHANGELOG-Mobile.md`.
5. افتح طلب دمج واملأ القالب.

## قواعد المشروع
- **اللغة:** الشيفرة والتعليقات والوثائق بالإنجليزية. توجد النصوص والوثائق أيضًا في 16 ترجمة (`docs/i18n/<اللغة>/`)؛ حدّثها أو اذكر في طلب الدمج أنها ما زالت ناقصة.
- **أرقام الإصدارات:** رقم واحد مشترك لكل البرامج، دون أجزاء من رقمين (بعد 3.2.9 يأتي 3.3.0). الإصلاحات الصغيرة ترفع الجزء الأخير فقط.
- **حسابك فقط:** لا ميزات لحسابات الآخرين أو للغش في الألعاب الجماعية أو لتجاوز مكافحة الغش.
- **الإنجازات تبقى معطّلة افتراضيًا.**
- **لا أسرار في المستودع:** لا ترفع أبدًا مفاتيح أو ملفات تعريف ارتباط أو كلمات مرور أو ملفات توقيع.

## مدونة السلوك
بمشاركتك فإنك توافق على [مدونة السلوك](CODE_OF_CONDUCT.md).
