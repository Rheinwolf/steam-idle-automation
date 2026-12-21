# دليل المطوّر

## بنية المستودع

| المسار | المحتوى |
|---|---|
| `src/steam_idle/` | برنامج Python/Tkinter ‏(`app.py` الواجهة، `scheduler.py`، `worker.py` + `steamworks.py` / `steamclient.py` = لعبة واحدة، `library.py`، `freepackages.py`، أدوات …) |
| `flutter_preview/` | برنامج Flutter/Dart ‏(`lib/main.dart`، `lib/core/*`، عامل Dart ‏`bin/steam_worker.dart`) |
| `mobile/` | تطبيق الهاتف (Flutter، Android + iOS) |
| `tests/` | اختبارات Python ‏(`unittest`)، مكتبات Steam وهمية بلغة C |
| `packaging/` | سكربتات PyInstaller/Inno Setup، أدوات مساعدة للبناء |
| `docs/` | ‏`REMOTE_API.md`، الترجمات في `docs/i18n/<lang>/`، **هذا الويكي في `docs/wiki/`** |
| `.github/workflows/` | ‏`tests.yml`، `mac-files.yml`، `retry-macs.yml`، `release.yml`، `deploy.yml`، `wiki.yml` |

## التشغيل والاختبار

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: the GUI
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI uses unittest – write tests as unittest.TestCase
cd flutter_preview && flutter test
```

يطبع العامل `STATUS starting|achievements|running|finished|stopped|error`؛ رموز الخروج `0` انتهى/أُوقف، `2` مشكلة مكتبة، `3` Steam init failed.

## قواعد المشروع

- كل شيء **بالإنجليزية**، إضافة إلى 16 ترجمة: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi`.
- يحصل **البرنامجان** على كل ميزة (تكافؤ الميزات).
- رقم إصدار مشترك واحد في `VERSION` و`src/steam_idle/__init__.py` و`flutter_preview/pubspec.yaml` و`mobile/pubspec.yaml` و`kAppVersion` في `flutter_preview/lib/main.dart` و`mobile/lib/version.dart`. لا أجزاء من رقمين أبدًا (لا 2.10.0)؛ الأشياء الصغيرة = خطوة تصحيح.
- كل إصدار: إدخالات في `CHANGELOG-Python.md` و`CHANGELOG-Flutter.md` (و`CHANGELOG-Mobile.md` إن تغيّر تطبيق الهاتف) إضافة إلى ترجماتها الـ 16.
- يستخدم المستودع **معرّفات كائنات SHA-256**: لا يعمل `actions/checkout`، وتستخدم سير العمل `git init --object-format=sha256`.
- احفظ ملفات البيانات عبر **safe_store** فقط (`src/steam_idle/safe_store.py` / `flutter_preview/lib/core/safe_store.dart`): ملف مؤقت فريد، فحص، `.bak`، قفل ودمج عندما يحفظ البرنامجان. بيانات اختبار مشتركة للتطبيقين: `tests/fixtures/shared/`.

## الإصدار

كل دفع إلى `main` يبني إصدارًا واحدًا `v<VERSION>`: ‏Windows Setup/Portable للبرنامجين + Combo Setup، وmacOS ‏`.dmg`/Portable، وLinux ‏`.AppImage`/`.tar.gz`/`.deb` ‏(x86_64 + arm64)، وAndroid ‏`.apk`، وiOS ‏`.ipa` غير موقّع، وZIP للمصدر وحزمة Docker على GHCR. تُضاف ملفات Mac وiPhone بعد الإصدار (`mac-files.yml`).

لا يُبنى الإصدار إلا بعد نجاح مهمة `verify` (جميع اختبارات Python وFlutter بالإضافة إلى `flutter analyze`).

## SQLite (3.7.6)

يستخدم البرنامجان إصدار SQLite المثبّت في `third_party/sqlite` (يحفظ `VERSION.json` الإصدار وقيمة SHA3-256 لكل ملف من sqlite.org). يبني تطبيق Flutter الملف `sqlite3.c` عبر قسم `hooks` في `flutter_preview/pubspec.yaml`، ويأخذ بناء Windows لتطبيق Python ملف `sqlite3.dll` الرسمي من ذلك الإصدار. تصبح مهمة CI *SQLite is the newest release* حمراء عند صدور نسخة أحدث على sqlite.org: شغّل `python packaging/sqlite_latest.py --update` ثم أرسل `third_party/sqlite`. لا يُحفظ `sqlite3.c` و`sqlite3.h` في git (لأن ماسحات الشيفرة ستعدّ شيفرة SQLite شيفرتنا): يقوم `python packaging/sqlite_latest.py --fetch` بتنزيلهما والتحقق منهما مقابل SHA3-256 المثبّت قبل كل بناء لـ Flutter – شغّله مرة واحدة محليًا أيضًا.

## ذاكرة Free Packages حسب النوع (3.7.7)

يجري بحث المتجر مرة لكل نوع محتوى (`stream_all_kinds` / `FreeScanOptions.onlyKind`)، والأنواع المعروضة أولًا؛ ويُطبَّق الفلتر عند العرض (`cached_kinds_view` / `filterAndSort`). ينفّذ `cache_store` عملية `wal_checkpoint` سلبية بعد كل حفظ و`TRUNCATE` عند الإغلاق؛ ويعدّ `info()` جزء `items` إدخالات وكل الصفوف حجمًا.

## مثبّت المعاينة لكل طلب سحب (3.7.8)

يبني `.github/workflows/preview-setup.yml` مثبّتي Python وFlutter لمعمارية x64 بالتوازي، ثم الملف المشترك `…-Windows-Setup.exe` عبر `installer_combo.iss` (من دون برامج ARM64، إذ لا يضيفها السكربت إلا إن وُجدت)، ويشغّل الاختبار الذاتي لنافذة المثبّت ويرفعه كأثر باسم `preview-windows-setup` (يُحفظ 7 أيام). ويلغي أي دفع أحدث إلى طلب السحب نفسه البناء الأقدم.

## إبقاء هذا الويكي محدّثًا

يعيش الويكي في **`docs/wiki/`** داخل المستودع. ينسخه سير العمل `wiki.yml` إلى ويكي GitHub مع كل دفع إلى `main` يمسّ `docs/wiki/`. **لا تحرّر الصفحات على موقع الويكي** – فهي تُستبدل.

- الصفحات الإنجليزية: `docs/wiki/<Page>.md`
- الترجمات: `docs/wiki/<lang>-<Page>.md` (يجب أن تكون أسماء صفحات الويكي فريدة)
- كل تغيير في ميزة أو إعداد ← حدّث الصفحة الإنجليزية **و**الترجمات الـ 16 في طلب السحب نفسه.
- يتحقق `tests/test_wiki.py` من وجود كل صفحة بجميع اللغات الـ 17 ومن أن روابط الويكي تشير إلى صفحات موجودة.
