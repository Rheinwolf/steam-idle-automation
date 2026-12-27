# سطر الأوامر ووضع الخادم ⌨️

ابدأ كل شيء وأوقفه وراقبه بأوامر نصية، أو دع البرنامج يعمل دون نافذة، مثلًا على خادم منزلي. يجب أن يكون Steam قيد التشغيل هناك ومسجَّل الدخول. لا يستطيع استخدام ذلك إلا هذا الكمبيوتر وحساب المستخدم الخاص بك.

تخيّل النافذة كلوحة عدادات السيارة. سطر الأوامر هو مفتاح التحكم عن بُعد، ووضع الخادم هو المحرك نفسه من دون لوحة عدادات.

> برنامج Python فقط (منذ 1.5.5)، على Windows وmacOS وLinux. الإعدادات والتقدم هي نفسها كما في النافذة.

## أين الأمر؟

يعرض *الإعدادات → سطر الأوامر ووضع الخادم* السطر الدقيق لجهازك. وبشكل عام:

| | الأمر |
|---|---|
| Windows (في مجلد البرنامج) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (من الشيفرة المصدرية) | `python -m steam_idle.cli status` |

## الأوامر

| الأمر | ماذا يفعل |
|---|---|
| `steam-idle status` | يعرض ما يعمل ومدى تقدمه ومتى ينتهي |
| `steam-idle start playtime` | يبدأ وقت اللعب |
| `steam-idle start achievements --yes` | يبدأ فتح الإنجازات، فقط مع `--yes` |
| `steam-idle stop` | يوقف وظيفة واحدة أو كل شيء |
| `steam-idle game 220` | يشغّل لعبة واحدة، أو يوقفها إن كانت تعمل |
| `steam-idle slots 10` | 10 ألعاب في الوقت نفسه |
| `steam-idle list` | يسرد الألعاب؛ وأيضًا `running` و`open` و`done` و`checked` |
| `steam-idle log` | يعرض أحدث أسطر السجل |
| `steam-idle remote on` | يشغّل التحكم من الهاتف ويعرض العنوان والرمز ورمز QR |
| `steam-idle relay show` | التحكم من الهاتف خارج المنزل: وكذلك `setup` و`test` و`on` و`off` و`remove` |
| `steam-idle relay pair` (2.7.2) | رمز QR يقرن هاتفًا من أي مكان (`--no-qr`: الرابط فقط) |
| `steam-idle notify-test` | رسالة اختبار إلى Discord أو Telegram أو Home Assistant أو عنوانك الخاص (`discord` و`telegram` و`home` و`web`) |
| `steam-idle phones` | يعرض الهواتف المقترنة؛ ولهاتف واحد أيضًا `role` و`rename` و`remove` |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | يسرد الإعدادات أو يغيّر أحدها |
| `steam-idle check` | يفحص Steam وتسجيل الدخول ومجلد البيانات |
| `steam-idle quit` | ينهي وضع الخادم ويغلق ألعابه بشكل سليم |

يطبع `--json` الإجابة للنصوص البرمجية، ويشرح `--help` كل أمر.

## رموز الخروج للنصوص البرمجية

| الرمز | المعنى |
|---|---|
| 0 | تم |
| 1 | رُفض أو حدث خطأ |
| 2 | أمر خاطئ |
| 3 | لا النافذة ولا وضع الخادم يعمل |
| 4 | Steam غير موجود أو لم يسجّل أحد الدخول |
| 5 | البرنامج يعمل بالفعل |

## وضع الخادم: بلا أي نافذة

يجب أن يكون Steam مفتوحًا ومسجّل الدخول على هذا الحاسوب. ثم:

```bash
steam-idle serve playtime
```

كل ما عدا ذلك يأتي من الإعدادات؛ ويسرد `steam-idle serve --help` خيارات التشغيل لمرة واحدة. إذا أُغلق Steam أو سُجّل الخروج منه، يتوقف الخادم مؤقتًا ثم يتابع من تلقاء نفسه. ينهيه *Ctrl+C* أو `steam-idle quit` بشكل سليم.

`steam-idle serve playtime --playlist "Name"` يشغّل قائمة باسمها. `paid` يأخذ الألعاب المدفوعة فقط و`library` المكتبة كلها. (2.0.8) `free` يأخذ الألعاب المجانية فقط، و`free-first` و`paid-first` نوعًا بعد الآخر. `touch` يشغّل كل لعبة بضع دقائق. (3.0.3)

التشغيل التلقائي على Linux: احفظ هذا باسم `~/.config/systemd/user/steam-idle.service` ثم نفّذ `systemctl --user enable --now steam-idle`.

```ini
[Unit]
Description=Steam Idle Automation

[Service]
ExecStart=%h/.local/bin/steam-idle serve playtime
Restart=on-failure
TimeoutStopSec=60

[Install]
WantedBy=default.target
```

## Docker 🐳

1. نزّل [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) وشغّله بالأمر `docker compose up -d`.
2. يعرض `docker compose logs` كلمة مرور نافذة المتصفح.
3. افتح `http://localhost:6080/vnc.html` ووافق على تثبيت Steam وسجّل الدخول بنفسك مع «تذكرني». لا ينفّذ البرنامج هذه الخطوات نيابةً عنك أبدًا ولا يرى كلمة مرورك أبدًا.
4. بعد ذلك يعمل من تلقاء نفسه. للمتابعة: `docker compose exec steam-idle steam-idle status`.
5. التحديث: `docker compose pull && docker compose up -d`. يبقى Steam وتسجيل الدخول والتقدم في وحدة التخزين.

## ما لا يعمل

- **لم يُختبر بحساب حقيقي:** اختُبر في الحاوية التشغيل ونافذة Steam وصفحة تسجيل الدخول والإيقاف السليم. أما تسجيل الدخول وجمع الوقت فيها فلم يُختبرا، لأن جهاز الاختبار لدى المطورين ليس عليه حساب Steam.
- لا شيء يعمل من دون Steam: يجب أن يعمل Steam وأن يكون مسجّل الدخول، على الخادم أيضًا. أحيانًا يطلب Steam تسجيل الدخول من جديد؛ عندها كرّر الخطوة 3.
- تحتاج Free Packages وبطاقات التبادل إلى النافذة، لأنها تستخدم تسجيل دخول في المتصفح.
- تحتاج الصورة إلى معالج x86-64. ولا تعمل على Raspberry Pi.
- يبني Steam صندوق عزل خاصًا به، لذلك تحتاج الحاوية إلى `seccomp=unconfined` (وعلى Ubuntu 24.04 أيضًا `apparmor=unconfined`). وهذا يجعل جدران الحاوية أرقّ قليلًا.

## الأمان

- هذا الحاسوب وحسابك وحدهما يمكنهما استخدام سطر الأوامر.
- يتطلب فتح الإنجازات `--yes` في كل مرة، ويمكن منعه تمامًا في الإعدادات.
- لا تفتح المنفذ 6080 للإنترنت أبدًا: من يدخل يجلس أمام حسابك على Steam. من حاسوب آخر استخدم `ssh -L 6080:localhost:6080 user@server`.
- لا تُعرض المفاتيح وكلمات المرور أبدًا. أدخلها بالأمر `steam-idle config set KEY --stdin` حتى لا تبقى في سجل الأوامر.
