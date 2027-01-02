# دليل المطوّر

## بنية المستودع

| المسار | المحتوى |
|---|---|
| `src/steam_idle/` | برنامج Python/Qt ‏(`app.py` الواجهة، `scheduler.py`، `worker.py` + `steamworks.py` / `steamclient.py` = لعبة واحدة، `library.py`، `freepackages.py`، أدوات …) |
| `mobile/` | تطبيق الهاتف (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | اختبارات Python ‏(`unittest`)، مكتبات Steam وهمية بلغة C |
| `packaging/` | سكربتات PyInstaller/Inno Setup، أدوات مساعدة للبناء |
| `docs/` | ‏`REMOTE_API.md`، الترجمات في `docs/i18n/<lang>/`، **هذا الويكي في `docs/wiki/`** |
| `.github/workflows/` | ‏`tests.yml`، `mac-files.yml`، `retry-macs.yml`، `release.yml`، `deploy.yml`، `audit.yml`، `wiki.yml` |

## التشغيل والاختبار

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: the GUI
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI uses unittest – write tests as unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

يطبع العامل `STATUS starting|achievements|running|finished|stopped|error`؛ رموز الخروج `0` انتهى/أُوقف، `2` مشكلة مكتبة، `3` Steam init failed.

## قواعد المشروع

- كل شيء **بالإنجليزية**، إضافة إلى 40 ترجمة: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- رقم إصدار مشترك واحد في `VERSION` و`src/steam_idle/__init__.py` و`mobile/ios-native/project.yml`. لا أجزاء من رقمين أبدًا (لا 2.10.0)؛ الأشياء الصغيرة = خطوة تصحيح.
- كل إصدار: إدخالات في `CHANGELOG.md` و`CHANGELOG-Python.md` (و`CHANGELOG-Mobile.md` إن تغيّر تطبيق الهاتف) إضافة إلى ترجماتها الـ 40.
- يستخدم المستودع **معرّفات كائنات SHA-256**: لا يعمل `actions/checkout`، وتستخدم سير العمل `git init --object-format=sha256`.
- احفظ ملفات البيانات عبر **safe_store** فقط (`src/steam_idle/safe_store.py`): ملف مؤقت فريد، فحص، `.bak`، قفل ودمج عندما تحفظ عدة برامج (النافذة، وضع الخادم). بيانات اختبار مشتركة: `tests/fixtures/shared/`.

## الإصدار

كل دفع إلى `main` يبني إصدارًا واحدًا `v<VERSION>`: ‏Windows Setup/Portable، وmacOS ‏`.dmg`/Portable، وLinux ‏`.AppImage`/`.tar.gz`/`.deb` ‏(x86_64 + arm64)، وAndroid ‏`.apk`، وiOS ‏`.ipa` غير موقّع، وZIP للمصدر وحزمة Docker على GHCR. تُضاف ملفات Mac وiPhone بعد الإصدار (`mac-files.yml`).

لا يُبنى الإصدار إلا بعد نجاح مهمة `verify` (`python -m unittest`).

## SQLite (1.3.3)

يستخدم البرنامج إصدار SQLite المثبّت في `third_party/sqlite` (يحفظ `VERSION.json` الإصدار وقيمة SHA3-256 لكل ملف من sqlite.org). يأخذ بناء Windows لتطبيق Python ملف `sqlite3.dll` الرسمي من ذلك الإصدار. تصبح مهمة CI *SQLite is the newest release* حمراء عند صدور نسخة أحدث على sqlite.org: شغّل `python packaging/sqlite_latest.py --update` ثم أرسل `third_party/sqlite`.

## ذاكرة Free Packages حسب النوع (1.3.4)

يجري بحث المتجر مرة لكل نوع محتوى (`stream_all_kinds` / `FreeScanOptions.onlyKind`)، والأنواع المعروضة أولًا؛ ويُطبَّق الفلتر عند العرض (`cached_kinds_view` / `filterAndSort`). ينفّذ `cache_store` عملية `wal_checkpoint` سلبية بعد كل حفظ و`TRUNCATE` عند الإغلاق؛ ويعدّ `info()` جزء `items` إدخالات وكل الصفوف حجمًا.

## مثبّت المعاينة لكل طلب سحب (1.3.5)

يبني `.github/workflows/preview-setup.yml` مثبّت x64، ثم الملف المشترك `…-Windows-Setup.exe` عبر `installer_combo.iss` (من دون برامج ARM64، إذ لا يضيفها السكربت إلا إن وُجدت)، ويشغّل الاختبار الذاتي لنافذة المثبّت ويرفعه كأثر باسم `preview-windows-setup` (يُحفظ 7 أيام). ويلغي أي دفع أحدث إلى طلب السحب نفسه البناء الأقدم.

## إضافة لغة (3.6.0)

كل نصوص تطبيق سطح المكتب في `languages/<code>.json`، ملف لكل لغة، مرتبة حسب الموضوع. لا تحتاج اللغة الجديدة إلى أي برمجة:

1. `python packaging/languages.py new <code> <الاسم> <الاسم بالإنجليزية>` ينشئ الملف بالنصوص الإنجليزية. يذكر سطره الأول اسم اللغة وما تسميها به الأنظمة، ولا توجد قائمة أخرى (3.6.5).
2. ترجم واترك كل ما بين `{الأقواس المعقوفة}` كما هو. `python packaging/languages.py open <code>` يعرض ما ينقص.
3. `python packaging/languages.py write` ثم `check`. هذا يضيف اللغة إلى برامج التثبيت أيضًا.
4. تطبيقات الهاتف وإضافة المتصفح والملحقات وهذا الويكي وREADME وسجلات التغييرات جزء من ذلك أيضًا. يعرض `python packaging/language_complete.py <code>` ما ينقص؛ ولا تصدر لغة إلا عندما لا ينقصها شيء. اللهجة وحدها (`dialect_of`) تستغني عن الويكي وسجلات التغييرات والسؤال في الـ Setup. وليس لها README خاص بها أيضًا: يعرّف بها README لغتها في بضعة أسطر، وتروي صفحة الويكي `<اللغة>-Dialects` الباقي.

## إبقاء هذا الويكي محدّثًا

يعيش الويكي في **`docs/wiki/`** داخل المستودع. ينسخه سير العمل `wiki.yml` إلى ويكي GitHub مع كل دفع إلى `main` يمسّ `docs/wiki/`. **لا تحرّر الصفحات على موقع الويكي** – فهي تُستبدل.

- الصفحات الإنجليزية: `docs/wiki/<Page>.md`
- الترجمات: `docs/wiki/<lang>-<Page>.md` (يجب أن تكون أسماء صفحات الويكي فريدة)
- كل تغيير في ميزة أو إعداد ← حدّث الصفحة الإنجليزية **و**الترجمات الـ 40 في طلب السحب نفسه.
- يتحقق `tests/test_wiki.py` من وجود كل صفحة بجميع اللغات الـ 41 ومن أن روابط الويكي تشير إلى صفحات موجودة.
