<div dir="rtl">

<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 لعبة في آن واحد. دون أي عناء." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · **العربية** · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## اجمع وقت اللعب دون أن تلعب

يجمع هذا البرنامج وقت اللعب لألعابك على Steam، **حتى 32 لعبة في آن واحد ودون تشغيل أي منها**. تضغط على بدء، وتحضر لنفسك قهوة، ومكتبتك تنجز نفسها بنفسها.

ومعه الإنجازات والألعاب المجانية وبطاقات التبادل والإحصاءات وتطبيق للهاتف. كل ذلك في نافذة حقيقية: لا سطر أوامر، ولا ملفات إعداد، ولا شهادة في علوم الحاسوب.

**[⬇️ التنزيل](#التنزيل)** · **[🚀 البداية](https://github.com/Rheinwolf/steam-idle-automation/wiki/ar-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/ar-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **اقرأ هذا مرة واحدة قبل أن تبدأ**
>
> **من صنع هذا.** ذكاء اصطناعي (Claude) يكتب الشيفرة كلها، وليس فيها سطر واحد مني. مني الأفكار والوظائف والتصميم والتجربة. لا أجيد البرمجة، ومع ذلك أستمتع بها كثيرًا. أقول هذا صراحةً لتقرر بنفسك هل تثق بالبرنامج. الشيفرة المصدرية كاملة هنا ويمكن للجميع فحصها.
>
> **لماذا وُجد.** كثير من الأدوات المشابهة عبارة عن نصوص وسطر أوامر وملفات إعداد. أردت واجهة يفهمها الجميع فورًا، مع تحكم من الهاتف وكل ما يلزم.
>
> **ما رأي Steam فيه.** ليس جيدًا. يحظر القسم 4 من [اتفاقية مشترك Steam](https://store.steampowered.com/subscriber_agreement/) البرامج الآلية ويذكر وقت اللعب المزيف مثالًا. لذلك يجوز لشركة Valve تقييد حساب أو إغلاقه، حتى دون إنذار. وقد تكون لبعض الألعاب قواعدها الخاصة. لذا استخدم البرنامج مع حسابك **أنت** فقط، **وأبدًا مع ألعاب فيها حماية من الغش**: فقد يؤدي ذلك فيها إلى الحظر. فتح الإنجازات متوقف افتراضيًا.
>
> **المسؤولية والرخصة.** تستخدم البرنامج على مسؤوليتك، ولا يوجد أي ضمان. الشيفرة المصدرية برخصة [MIT](../../../LICENSE): يمكنك استخدامها وتعديلها ومشاركتها ما دام نص الرخصة مرفقًا. أما برنامج الحاسوب الجاهز فيخضع لرخصة GPLv3 بسبب مكتبة النوافذ داخله. هذا المشروع غير تابع لشركة Valve Corporation. ‏Steam وشعار Steam علامتان تجاريتان لشركة Valve Corporation.
>
> **المساعدة مرحّب بها جدًا.** لأنني لا أجيد البرمجة، تُحسب كل ملاحظة مرتين: خطأ أو فكرة أو جملة ركيكة، فالذكاء الاصطناعي يكتب الترجمات أيضًا. كل الطرق في قسم [المجتمع](#المجتمع).

<!-- badges:start -->
[![Build](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/release.yml?branch=main&label=Build&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/release.yml?query=branch%3Amain)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/tests.yml?branch=main&label=Tests&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/tests.yml?query=branch%3Amain)
[![Updated](https://img.shields.io/github/last-commit/Rheinwolf/steam-idle-automation/main?label=Updated&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/commits/main)
[![Downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![License](https://img.shields.io/github/license/Rheinwolf/steam-idle-automation?label=License&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/blob/main/LICENSE)

[![Languages](https://img.shields.io/badge/Languages-41-blue?logo=googletranslate&logoColor=white)](https://github.com/Rheinwolf/steam-idle-automation/tree/main/docs/i18n)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20Android%20%7C%20iOS-8a2be2)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Wiki](https://img.shields.io/badge/Read-wiki-ff69b4?logo=github)](https://github.com/Rheinwolf/steam-idle-automation/wiki)

[![Stable](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?label=Stable&logo=github&color=blue)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: released](https://img.shields.io/github/release-date/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/latest/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)

[![Newest build](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?include_prereleases&sort=semver&label=Newest%20build&logo=github&color=orange)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: released](https://img.shields.io/github/release-date-pre/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: downloads](https://img.shields.io/github/downloads-pre/Rheinwolf/steam-idle-automation/latest/total?sort=semver&label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
<!-- badges:end -->

## التنزيل

| جهازك | هذا الملف من [صفحة الإصدارات](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

بعدها شغّل Steam وافتح البرنامج واضغط على **اختبار (دقيقتان)**. إذا أظهر Steam لعبة قيد التشغيل فكل شيء يعمل، و**▶ بدء** يتولى الباقي. لا يطلب البرنامج كلمة مرور Steam أبدًا.

📖 [التثبيت](https://github.com/Rheinwolf/steam-idle-automation/wiki/ar-Installation)

# ماذا يستطيع أن يفعل

<sub>الألعاب والأسماء والأرقام في كل الصور من نسج الخيال.</sub>

## ⏱ وقت اللعب

أنت تحدد الهدف والبرنامج ينجز القائمة: ساعات ثابتة، أو الوقت المعتاد لإنهاء اللعبة، أو حتى تستحق ثمنها. وإذا شغّلت لعبة بنفسك أفسح لها المكان.

<img src="../../../docs/screenshots/ar/playtime.webp" alt="وقت اللعب" width="100%">

📖 [وقت اللعب](https://github.com/Rheinwolf/steam-idle-automation/wiki/ar-Playtime)

## 🏆 الإنجازات

اعرف ما ينقص كل لعبة وافتحه إن أردت. أنت تحدد السرعة والترتيب، وإن شئت بهدوء اللاعبين الحقيقيين بدلًا من كل شيء في ثانية.

<img src="../../../docs/screenshots/ar/achievements.webp" alt="الإنجازات" width="100%">

📖 [الإنجازات](https://github.com/Rheinwolf/steam-idle-automation/wiki/ar-Achievements)

## 🎁 ألعاب مجانية وبطاقات تبادل

يجد حزم Steam المجانية ويحصل عليها في الخلفية ضمن حد Steam. ويخبرك بالألعاب المجانية على Epic وGOG وPrime، ويجمع بطاقات التبادل معها إن أردت.

<img src="../../../docs/screenshots/ar/free-packages.webp" alt="ألعاب مجانية وبطاقات تبادل" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/ar-Free-Packages)

## 📚 كومة العار

كل ما اشتريته ولم تلمسه قط، مع الوقت الذي تحتاجه لإنهائه. تُحسب الساعات الحقيقية فقط، أما التشغيل الخامل فيُخصم. فخداع النفس سخيف على أي حال.

<img src="../../../docs/screenshots/ar/library.webp" alt="كومة العار" width="100%">

## 🎲 ليلة الألعاب

حدّد من يلعب الليلة وسترى الألعاب التي تملكونها جميعًا، وما ينقص كل واحد، وكم يكلف. وإن لم تتفقوا أجرى البرنامج قرعة.

<img src="../../../docs/screenshots/ar/friends.webp" alt="ليلة الألعاب" width="100%">

## 📊 الإحصاءات

وقت لعبك الإجمالي وترتيبك واليوم الذي تبلغ فيه المرحلة التالية. ومن هنا تفتح أيضًا حصاد العام ويوميات اللعب والمحتويات الإضافية الناقصة وأكثر من اثنتي عشرة أداة أخرى.

<img src="../../../docs/screenshots/ar/statistics.webp" alt="الإحصاءات" width="100%">

📖 [أدوات إضافية](https://github.com/Rheinwolf/steam-idle-automation/wiki/ar-Extra-Tools)

## 📱 تطبيق Android

شاهد كل شيء وتحكم فيه من الأريكة، في البيت وخارجه، مشفّرًا ودون حساب. مع أداة للشاشة الرئيسية وإشعارات وحصاد العام، ويستطيع تحديث نفسه.

<img src="../../../docs/screenshots/ar/android.webp" alt="تطبيق Android" width="100%">

📖 [التحكم من الهاتف](https://github.com/Rheinwolf/steam-idle-automation/wiki/ar-Phone-Remote)

## 🍏 iPhone وiPad وMac

**iPhone وiPad:** تطبيق مستقل بمظهر Apple الزجاجي، فيه كل ما يعرضه تطبيق Android، إضافة إلى Siri والأنشطة المباشرة. ليس متوفرًا في App Store. تثبّته بواسطة [Sideloadly](https://sideloadly.io/) وحساب Apple المجاني؛ عندها تسمح له Apple بالعمل 7 أيام في كل مرة، ويجدده Sideloadly من الحاسوب. ومع حساب Apple المجاني تبقى الأدوات والإشعارات الفورية الحقيقية متوقفة غالبًا.

<img src="../../../docs/screenshots/ar/iphone.webp" alt="iPhone وiPad وMac" width="100%">

**Mac:** البرنامج نفسه كما في Windows، لأجهزة Mac بمعالج Apple Silicon. عند التشغيل الأول انقر مرة بالزر الأيمن واختر **فتح**، لأن Apple لا تعرف التطبيق. وعلى Mac لا يكشف Steam اللعبة التي تلعبها بنفسك، لذلك تغيب هناك الوظائف التي تعتمد على ذلك.

## 🧭 إضافة المتصفح

تعرض مباشرة على صفحات Steam مدى تقدم اللعبة وقيمتها وهل هي قيد التشغيل. ويمكنك التشغيل والإيقاف من هناك أيضًا.

<img src="../../../docs/screenshots/ar/browser.webp" alt="إضافة المتصفح" width="100%">

## 🤖 مساعدو الذكاء الاصطناعي

اسأل Claude أو ChatGPT أو غيرهما: «إلى أين وصلت مكتبتي؟» لا يمكنهم القراءة إلا بعد أن تفعّل ذلك، ولا التحكم إلا بموافقة ثانية.

<img src="../../../docs/screenshots/ar/assistants.webp" alt="مساعدو الذكاء الاصطناعي" width="100%">

📖 [مساعدو الذكاء الاصطناعي (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/ar-AI-Assistants) · [سطر الأوامر ووضع الخادم](https://github.com/Rheinwolf/steam-idle-automation/wiki/ar-Command-Line-and-Server)

## 🎨 المظهر

عشرة تصاميم أو ألوانك الخاصة، وأكثر من 1800 خط، و41 لغة و3 لهجات. ومنها الألمانية الدنيا، لأن ذلك كان ممكنًا.

<img src="../../../docs/screenshots/ar/designs.webp" alt="المظهر" width="100%">

## 🔑 هل أحتاج إلى مفتاح API؟

لا. دون مفتاح يقرأ البرنامج مكتبتك مباشرة من Steam. ومع [المفتاح المجاني](https://steamcommunity.com/dev/apikey) يعرف أيضًا ساعات أجهزتك الأخرى إذا كانت تفاصيل ألعابك عامة.

📖 [بمفتاح API أم بدونه؟](https://github.com/Rheinwolf/steam-idle-automation/wiki/ar-Getting-Started#بمفتاح-api-أم-بدونه) · [البيانات والخصوصية](https://github.com/Rheinwolf/steam-idle-automation/wiki/ar-Data-and-Privacy)

# كيف بدأ كل شيء

كان الإصدار الأول سطرًا واحدًا من النص بالضبط. كان ذلك في 13 ديسمبر 2026.

**0.0.6 · أول نافذة حقيقية** · 13 ديسمبر 2026

<img src="../../../docs/history/v0.0.6.webp" alt="أول نافذة حقيقية" width="100%">

**0.6.5 · تطبيق الهاتف** · 19 ديسمبر 2026

<img src="../../../docs/history/v0.6.5.webp" alt="تطبيق الهاتف" width="100%">

**1.5.8 · النافذة الجديدة** · 22 ديسمبر 2026

<img src="../../../docs/history/v1.5.8.webp" alt="النافذة الجديدة" width="100%">

**3.6.8 · خادم Discord يروي أيضًا** · 31 ديسمبر 2026

<img src="../../../docs/history/v3.6.8.webp" alt="خادم Discord يروي أيضًا" width="100%">

**📜 [القصة كاملة مع كل التحديثات الكبيرة والصور](HISTORY.md)** · [خارطة الطريق](ROADMAP.md) · [سجل التغييرات](CHANGELOG.md)

# المجتمع

**[💬 انضم إلى خادم Discord](https://discord.gg/tMVYPW7TgJ)**: منتديات للأسئلة والأخطاء والأمنيات، وكل تحديث بلغتك.

| 🐞 [الإبلاغ عن خطأ](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [اقتراح فكرة](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [تصحيح ترجمة](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [بدء نقاش](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [الأسئلة الشائعة وحل المشكلات](https://github.com/Rheinwolf/steam-idle-automation/wiki/ar-FAQ) | 🆘 [المساعدة والتواصل](SUPPORT.md) |

تسري [مدونة السلوك](CODE_OF_CONDUCT.md). باختصار: كن لطيفًا.

# للمطورين

| 🛠️ [المساهمة](CONTRIBUTING.md) | 📘 [دليل المطوّر](https://github.com/Rheinwolf/steam-idle-automation/wiki/ar-Developer-Guide) | 🔌 [Remote API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [سياسة الأمان](SECURITY.md) |
| ✍️ [سياسة توقيع الشيفرة](CODE_SIGNING.md) | ♿ [إمكانية الوصول](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/ar-Home) |

# الترخيص

[MIT](../../../LICENSE) – النص الإنجليزي للترخيص هو وحده الملزم قانونيًا.

يحتوي برنامج Python الجاهز أيضًا على PySide6 ‏(LGPLv3) وPySide6-Fluent-Widgets ‏(GPLv3)، ولذلك يُوزَّع وفق شروط GPLv3. تبقى الشيفرة المصدرية في هذا المستودع برخصة MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).

<sub>هذه ترجمة. النسخة الإنجليزية هي المرجع.</sub>

</div>
