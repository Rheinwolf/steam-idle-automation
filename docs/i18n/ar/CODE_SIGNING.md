# سياسة توقيع الشيفرة

> 🌍 [English](../../CODE_SIGNING.md) · [Deutsch](../de/CODE_SIGNING.md) · [Français](../fr/CODE_SIGNING.md) · [Español](../es/CODE_SIGNING.md) · [Italiano](../it/CODE_SIGNING.md) · [Português (BR)](../pt-BR/CODE_SIGNING.md) · [Nederlands](../nl/CODE_SIGNING.md) · [Polski](../pl/CODE_SIGNING.md) · [Русский](../ru/CODE_SIGNING.md) · [Українська](../uk/CODE_SIGNING.md) · [Türkçe](../tr/CODE_SIGNING.md) · [日本語](../ja/CODE_SIGNING.md) · [简体中文](../zh-CN/CODE_SIGNING.md) · [繁體中文](../zh-TW/CODE_SIGNING.md) · [한국어](../ko/CODE_SIGNING.md) · **العربية** · [हिन्दी](../hi/CODE_SIGNING.md) · [Bahasa Indonesia](../id/CODE_SIGNING.md) · [Tiếng Việt](../vi/CODE_SIGNING.md) · [ไทย](../th/CODE_SIGNING.md) · [বাংলা](../bn/CODE_SIGNING.md) · [اردو](../ur/CODE_SIGNING.md) · [Español (Latinoamérica)](../es-419/CODE_SIGNING.md) · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · [Čeština](../cs/CODE_SIGNING.md) · [Magyar](../hu/CODE_SIGNING.md) · [Română](../ro/CODE_SIGNING.md) · [Svenska](../sv/CODE_SIGNING.md) · [Ελληνικά](../el/CODE_SIGNING.md) · [Български](../bg/CODE_SIGNING.md) · [Dansk](../da/CODE_SIGNING.md) · [Suomi](../fi/CODE_SIGNING.md) · [Norsk bokmål](../nb/CODE_SIGNING.md) · [Hrvatski](../hr/CODE_SIGNING.md) · [Slovenčina](../sk/CODE_SIGNING.md) · [Lietuvių](../lt/CODE_SIGNING.md) · [Slovenščina](../sl/CODE_SIGNING.md) · [Latviešu](../lv/CODE_SIGNING.md) · [Eesti](../et/CODE_SIGNING.md) · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ هذه ترجمة. النسخة الإنجليزية هي المعتمدة.

**Free code signing provided by [SignPath.io](https://about.signpath.io/), certificate by [SignPath Foundation](https://signpath.org/).**

**الحالة:** طلب الانضمام إلى SignPath Foundation قيد المراجعة. حتى تتم الموافقة لا تكون ملفات Windows موقّعة بعد.

## ما الذي يُوقَّع

فقط ملفات Windows التي يبنيها GitHub Actions من الشيفرة المصدرية لهذا المستودع: ملفات ‎`.exe`‎ المحمولة وبرامج التثبيت لـ Python وبرنامج التثبيت المجمّع. لا يُوقَّع أي شيء بُني على حاسوب شخصي، ولا يوقّع هذا المشروع ملفات الآخرين أبدًا.

## أدوار الفريق

- **المساهمون والمراجعون:** [Rheinwolf](https://github.com/Rheinwolf) (المالك). تُراجَع تغييرات الآخرين قبل دمجها.
- **المعتمِدون:** [Rheinwolf](https://github.com/Rheinwolf). يُعتمد كل طلب توقيع يدويًا.
- كل من لديه صلاحية يستخدم المصادقة متعددة العوامل على GitHub وSignPath.

## الخصوصية

لا ينقل هذا البرنامج أي معلومات إلى أنظمة شبكية أخرى ما لم يطلب ذلك صراحةً المستخدم أو من يثبّته أو يشغّله. يتواصل مع Steam (المتجر، المجتمع، Web API) لأن هذه وظيفته، ومع IsThereAnyDeal (الأسعار) وGitHub (فحص التحديثات) فقط إذا فعّلتها. لا قياس عن بُعد.

## الإبلاغ عن مشكلة

هل يفعل ملف موقّع شيئًا لا ينبغي له؟ يُرجى اتباع [سياسة الأمان](SECURITY.md).
