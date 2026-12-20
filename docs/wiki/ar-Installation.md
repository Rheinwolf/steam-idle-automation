# التثبيت

## 1. اختر الملف الصحيح

افتح [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) ونزّل الملف المناسب لنظامك (`X.Y.Z` هو الإصدار):

| النظام | الملف | ما هو |
|---|---|---|
| Windows – البرنامجان | `SteamIdleAutomation-vX.Y.Z-Windows-Setup.exe` | مثبّت متحرك واحد للبرنامجين وللمعماريتين (x64/ARM64)، حدّد ما تريده |
| Linux – البرنامجان | `…-Linux-x86_64-Setup.run` / `…-Linux-arm64-Setup.run` | مُثبّت واحد للبرنامجين: `sh <الملف>`، اختر Python أو Flutter أو كليهما؛ يعرض التثبيت الجديد أو التحديث |
| macOS – البرنامجان | `…-macOS-Setup.dmg` | التطبيقان في صورة قرص واحدة: اسحب ما تريده إلى *التطبيقات* |
| Windows – Flutter | `…-Flutter-Dart-Setup.exe` / `…-Flutter-Dart-Portable.exe` | مثبّت / ملف واحد بلا تثبيت |
| Windows – Python | `…-Python-Tkinter-Setup.exe` / `…-Python-Tkinter-Portable.exe` | مثبّت / ملف واحد بلا تثبيت |
| Windows ARM64 (مثل Snapdragon) | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` | نافذة أصلية ARM64؛ جزء Steam يعمل في محاكاة x64 في Windows |
| macOS (Apple Silicon) | `…-Python-Tkinter-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` | اسحبه إلى *التطبيقات* / فك الضغط وشغّل |
| Linux x86_64 / Steam Deck | `…-linux-amd64.deb` و`…-linux-x86_64.tar.gz` و`…-linux-x86_64-Portable.AppImage` | حزمة / أرشيف مع `install.sh` / ملف واحد |
| Linux arm64 | نفسها مع `arm64` | |
| Android | `…-Android.apk` | تطبيق الهاتف، انظر [التحكم من الهاتف](ar-Phone-Remote) |
| iPhone | `…-iOS-unsigned.ipa` | ثبّته عبر Sideloadly |
| الشيفرة المصدرية | `steam-idle-automation-….zip` | شغّل بـ `start.bat` / `./start.sh` |

**Setup أم Portable؟** Setup = يُثبَّت كأي برنامج، مع اختصار في قائمة ابدأ وأداة إلغاء تثبيت. Portable = ملف واحد تضعه أينما شئت (وعلى ذاكرة USB أيضًا)؛ احذفه فيختفي.

## 2. التثبيت

- **Windows Setup:** انقر نقرًا مزدوجًا، ووافق على سؤال Windows (UAC)، وانقر *التالي* حتى *إنهاء*. تشغيل مُثبِّت أحدث لاحقًا يحدّث البرنامج ببساطة: يتخطى صفحتي الترخيص والمجلد ويعرض فقط *الاحتفاظ باختصار سطح المكتب* (محدد إذا كان الاختصار على سطح المكتب الآن – أزل التحديد لحذفه). إذا كان البرنامج يعمل، يسأل المُثبِّت أولًا ثم يغلقه (بلطف، وبالقوة بعد 6 ثوانٍ).
- **برنامج إعداد Windows (متحرك):** ‏`…-Windows-Setup.exe` يعرض لكل برنامج هل سيُثبَّت من جديد أم يُحدَّث، ويغلق البرنامج العامل أولًا، وينسخ مع قائمة ملفات مباشرة. إذا تعذّر تشغيل الحركة (أو مع `/VERYSILENT`) يعمل المعالج الكلاسيكي. كل الملفات الأخرى في الجدول – برامج الإعداد المنفردة، النسخ المحمولة، macOS، Linux – موجودة في `…-All-Files.zip` في صفحة الإصدار.
- **مُثبّت Linux ‏(.run):** `sh SteamIdleAutomation-vX.Y.Z-Linux-x86_64-Setup.run` (ARM64: `…-Linux-arm64-Setup.run`). يعرض لكل برنامج التثبيت الجديد أو التحديث، ويسأل عمّا تريده (نافذة أو قائمة نصية)، ويغلق البرنامج العامل أولًا ويثبّت في مجلد المنزل (دون `sudo`). دون أسئلة: `--yes --all` (أو `--python` / `--flutter`).
- **Windows Portable:** انقر نقرًا مزدوجًا على `.exe`. قد يحذّر SmartScreen («ناشر غير معروف») – *مزيد من المعلومات ← التشغيل على أي حال*.
- **macOS:** افتح `.dmg` واسحب التطبيق إلى *التطبيقات*. أول تشغيل: نقر بالزر الأيمن ← **فتح** (التطبيق غير موقّع من Apple). أو في الطرفية: `xattr -cr /Applications/SteamIdleAutomation.app`.
- **Linux .deb:** `sudo apt install ./SteamIdleAutomation-….deb`
- **Linux .tar.gz:** فك الضغط ثم `./install.sh` (لا حاجة إلى `sudo`).
- **Linux AppImage:** نفّذ `chmod +x` على الملف (أو *الخصائص ← السماح بالتنفيذ*) ثم انقر نقرًا مزدوجًا.

## 3. ما تحتاجه إلى جانب ذلك

- **عميل Steam** يعمل ومسجّل الدخول (للتشغيل الخامل والإنجازات).
- اختياري: **مفتاح Steam Web API** لأوقات لعب سحابية دقيقة – انظر [البداية](ar-Getting-Started).
- يُعثر على ملف مكتبة Steam (`steam_api64.dll` / `libsteam_api.dylib` / `libsteam_api.so`) **تلقائيًا** في ألعابك المثبتة. وإن لم يوجد أي منها، يستخدم البرنامج `steamclient64.dll` الخاص بـ Steam.

## التحديثات

يبحث كل برنامج عن إصدار أحدث عند التشغيل (يمكن تعطيله: `check_updates`). لا يعرض إلا تغييراته ولا ينزّل إلا Setup الخاص به.

**منذ 3.6.8 – تحديث خلال ثوانٍ بلا مثبّت:** يُنزَّل التحديث الذي يُعثر عليه في الخلفية (`…-Update.zip`، الإعداد `update_auto_download`). ثم يظهر **⟳ Update now**؛ نقرة واحدة تستبدل ملفات البرنامج وتعيد تشغيل التطبيق خلال ثوانٍ. تستمر ألعاب وقت اللعب والإنجازات الجارية ويتولاها الإصدار الجديد. تنتقل النسخة المحمولة عند أول تحديث إلى مجلد `Steam Idle Automation (Python)` / `(Flutter)` بجوارها. أما النسخة المثبتة لكل المستخدمين (Program Files)، والنسخة التي تحفظ بياناتها بجوار البرنامج مباشرة، والنسخة المشغّلة من الشيفرة المصدرية فتواصل استخدام Setup أو صفحة التنزيل.

## إلغاء التثبيت

Windows: *الإعدادات ← التطبيقات ← Steam Idle Automation (…) ← إلغاء التثبيت*. تبقى إعداداتك وتقدّمك في `المستندات/Steam Idle Automation`؛ احذف هذا المجلد يدويًا إن أردت إزالة كل شيء.
