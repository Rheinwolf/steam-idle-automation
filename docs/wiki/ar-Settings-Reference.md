# مرجع الإعدادات

تُحفظ كل الإعدادات في `config.json` داخل مجلد البيانات. الاسم في `code` هو المفتاح في الملف.

على الشاشة العريضة تعرض صفحة الإعدادات مجموعاتها في حتى ثلاثة أعمدة: Python من نحو 2100 بكسل لعرض النافذة (عمودان من 1300 بكسل). النوافذ الأضيق تبقى بعمود واحد.

## عام
| المفتاح | الافتراضي | المعنى |
|---|---|---|
| `api_key` | فارغ | مفتاح Steam Web API (اختياري، 32 حرفًا) |
| `steam_id` | تلقائي | ‏SteamID64 الخاص بك المكوّن من 17 رقمًا |
| `language` | تلقائي | لغة البرنامج: فارغ = لغة النظام (وإلا الإنجليزية)، أو إحدى `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi`؛ يسري بعد إعادة التشغيل (3.8.3) |
| `steam_path` | تلقائي | مجلد Steam |
| `steam_library` | `steamclient` | ‏`steamclient` = ملف `steamclient64.dll` الخاص بـ Steam (موصى به)؛ `game` = تصحيح: ملف `steam_api64.dll` من إحدى الألعاب، وإلا مكتبة Steam. القيمة القديمة `auto` تصبح `steamclient` |
| `check_updates` | مفعّل | `update_mode` = `off`: البحث عن إصدارات جديدة مع ذلك وإخباري فقط |
| `update_mode` | `load` | التحديثات التلقائية: `off` = متوقفة, `load` = التنزيل فقط وإخباري عندما يصبح التحديث جاهزًا (موصى به), `auto` = التثبيت تلقائيًا مع استمرار الألعاب قيد التشغيل (4.2.0) |
| `update_check_start` / `update_check_plan` | true / `every` | البحث عن تحديثات عند بدء البرنامج / أثناء التشغيل، البحث عن تحديثات: `every` = بشكل متكرر بفاصل زمني (موصى به), `push` = فور صدور إصدار جديد (إشعار فوري) (4.2.0, 4.2.8) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | البحث كل (1–999) / الوحدة: `minutes` = دقائق, `hours` = ساعات, `days` = أيام, `weeks` = أسابيع, `months` = أشهر (30 يومًا) (4.2.0) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | الإشعار الفوري: للاحتياط، البحث رغم ذلك كل (ساعات) / الإشعار الفوري: بعد الرسالة، انتظار وقت عشوائي لا يتجاوز (ثوانٍ) (4.2.8) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | اللحظة المناسبة: `unused` = عندما لا أستخدم هذا البرنامج لفترة (موصى به), `away` = عندما لا يكون أحد أمام الحاسوب (لا فأرة ولا لوحة مفاتيح), `no_games` = عندما لا تعمل أي لعبة هنا, `start` = بعد بدء البرنامج مباشرة فقط, `now` = فور اكتمال التنزيل / الانتظار هذه المدة دون استخدام (بالدقائق) (4.2.0) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | التثبيت في ساعات محددة من اليوم فقط / من (الساعة، 0 إلى 23) / إلى (الساعة، 0 إلى 23) (4.2.0) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | الإشعار قبل هذه المدة (بالثواني، 0 = دون إشعار) / «لاحقًا» تعني: مجددًا بعد (ساعات) / إخباري بعد ذلك بما تم تثبيته (4.2.0) |
| `qt_update_note` | `system` | عرض إشعارات التحديث: `system` = كإشعار من Windows, `window` = في نافذة البرنامج, `both` = كلاهما. إذا احتفظ Windows بالإشعار لنفسه (معطّل أو جلسة تركيز) فسيظهر في النافذة. (4.7.3) |
| `qt_title_update` / `qt_title_log` | true / true | زر التحديث في شريط العنوان / زر سجل التغييرات في شريط العنوان (4.7.3) |
| `qt_title_click` | `now` | النقر على «التحديث إلى v…»: `now` = يحدّث فورًا, `window` = يعرض الجديد أولًا (4.7.3) |
| `qt_update_card` | true | بطاقة صغيرة أثناء غياب النافذة بسبب التحديث. تخبرك بأن التحديث جارٍ. لا تظهر إذا كانت النافذة مخفية أو مصغّرة. (4.7.3) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | تثبيت الإصدارات التي مضى على صدورها هذا الوقت على الأقل (ساعات) / ترك هذا الوقت على الأقل بين تحديثين تلقائيين (ساعات) (4.2.0) |
| `update_unfinished` | `previous` | عندما يكون أحدث إصدار قيد الإنشاء: `previous` = خذ أحدث إصدار مكتمل (موصى به), `wait` = انتظر أحدث إصدار, `early` = خذه فور توفر ملف هذا الحاسوب (4.1.4) |
| `update_pending_minutes` | 15 | أثناء إنشاء إصدار، التحقق كل (دقائق) (4.1.4) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | لغة سجل التغييرات ("" = مثل البرنامج) / سجل التغييرات: عرض تطبيق الهاتف أيضًا / سجل التغييرات: عرض الأسطر الخاصة بالاختبارات الجديدة أيضًا (4.1.4) |
| `update_back_updates` | "stay" | التحديثات التلقائية بعد الرجوع: `stay` = متوقفة، مع إبلاغي بالإصدارات الجديدة / `quiet` = متوقفة، دون البحث عن إصدارات جديدة / `keep` = تركها كما هي (قد تعيد الإصدار الأحدث فورًا) (4.6.3) |
| `update_back_backup` / `update_back_keep` | true / 5 | نسخ الإعدادات والقوائم قبل الرجوع / عدد النسخ المحفوظة, 1–50 (4.6.3) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | السماح لبرنامج الإعداد الذي تشغّله بنفسك بتحديث البرنامج أثناء عمله: تستمر الألعاب ويعيد البرنامج تشغيل نفسه. إيقاف: يسأل برنامج الإعداد ويغلق البرنامج أولًا كما كان من قبل، وعندها تتوقف الألعاب. / أقصى مدة لانتظار برنامج الإعداد (دقائق), 1–60 (4.1.6) |
| `autostart` | معطّل | التشغيل مع الحاسوب (إدخال تسجيل دخول واحد لكل إصدار) |
| `autostart_resume` | مفعّل | بعد إعادة التشغيل، متابعة الأوضاع التي كانت تعمل |
| `autostart_minimized` | مفعّل | التشغيل مصغّرًا عند التشغيل مع الحاسوب |
| `autostart_delay` | 60 | ثوانٍ للانتظار بعد تسجيل الدخول قبل المتابعة (0–900)؛ ينتظر Steam أيضًا |
| `start_order` | `staged` | `staged` = النافذة والنظرة العامة أولاً والباقي بالتتابع، `together` = كل شيء دفعة واحدة (4.4.7) |
| `start_wait_seconds` | `3` | `staged`: ثواني الانتظار بعد ظهور النظرة العامة (0–120) |
| `start_pause_seconds` | `2` | `staged`: الثواني بين جزأين (0–60) |
| `start_limit_seconds` | `90` | `staged`: المتابعة بدون النظرة العامة بعد هذا العدد من الثواني (10–600) |
| `close_action` | اسأل | ما يفعله زر X في النافذة: `ask` (اسأل)، `tray` (يواصل العمل بجانب الساعة) أو `quit` (إنهاء) |
| `minimize_to_tray` | إيقاف | زر التصغير يُخفي النافذة أيضًا بجانب الساعة |
| `tray_always` | مفعّل | إظهار الأيقونة بجانب الساعة دائمًا ما دام البرنامج يعمل (4.3.0) |
| `remember_window` | تشغيل | الفتح على الشاشة نفسها وفي المكان والحجم نفسيهما، مكبّرة/ملء الشاشة كما في المرة السابقة |
| `stop_all_buttons` | `both` | الأزرار في النافذة (4.4.0): `both` = كلاهما (موصى به) / `stop` = «إيقاف كل شيء» فقط / `quit` = «إيقاف كل شيء والخروج» فقط / `none` = لا شيء (تبقى في القائمة بجانب الساعة) |
| `stop_all_hold` | `manual` | البدء التلقائي بعد ذلك: `manual` = تتوقف حتى أبدأ شيئًا بنفسي (موصى به) / `minutes` = تتوقف لمدة محددة / `none` = مسموحة فورًا (قد يعيد الجدول التشغيل) |
| `stop_all_hold_minutes` | 60 | دقائق التوقف |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | ما الذي يوقفه «إيقاف كل شيء»: `playtime` = وقت اللعب / `achievements` = الإنجازات / `free` = Free Packages / `cards` = بطاقات التبادل / `tools` = السوق والمفاتيح وتنظيف التراخيص / `events` = مساعد الفعاليات / `pictures` = تحميل صور المتجر / `scans` = عمليات البحث (الكتالوج، القائمة المجانية، الأسعار، الأمنيات) |
| `stop_all_ask` | `never` | السؤال قبل الإيقاف: `never` = أبدًا، نقرة واحدة تكفي (موصى به) / `running` = فقط عند وجود شيء قيد التشغيل / `always` = دائمًا |
| `stop_quit_ask` | `never` | السؤال قبل الإيقاف والخروج: `never` = أبدًا، نقرة واحدة تكفي (موصى به) / `running` = فقط عند وجود شيء قيد التشغيل / `always` = دائمًا |
| `stop_quit_wait_seconds` | 15 | الثواني المتاحة لإنهاء الألعاب بشكل سليم |
| `stop_quit_resume` | تشغيل | يتابع البدء التلقائي التالي ما كان يعمل |
| `stop_quit_server` | تشغيل | إنهاء وضع الخادم في الخلفية أيضًا |
| `ui_window` | `qt` | Python (من 4.0.1 إلى 4.6.9): أي نافذة كانت تُفتح. بلا تأثير منذ 4.7.0، توجد نافذة Qt فقط |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (4.0.1): التصميم وألوانك الخاصة والضوء الدوّار (المكان والنمط والألوان والسرعة والعرض …) |
| `rgb_sync` (4.5.2) | معطّل | Python: مزامنة إضاءة الحاسوب مع التطبيق. تجريبي: لم يُختبر بعد مع أجهزة RGB حقيقية. سواء عمل لديك أم لا، أخبرنا من فضلك عبر Issue على GitHub. |
| `rgb_source` | `auto` | الاتصال: `auto` = تلقائي: OpenRGB وإلا Windows, `openrgb` = OpenRGB فقط, `windows` = الإضاءة الديناميكية في Windows فقط |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | عنوان خادم OpenRGB / منفذ خادم OpenRGB |
| `rgb_effect` | `app` | التأثير: `app` = كما في النافذة, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | الألوان: `app` = كما في النافذة, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | كيف يتوزع الضوء: `device` = كل جهاز يعرض دورة كاملة, `chain` = ضوء واحد يمر عبر كل الأجهزة, `same` = كل المصابيح باللون نفسه |
| `rgb_when` | `always` | متى يضيء الحاسوب: `always` = دائمًا, `window` = فقط ما دامت هذه النافذة في المقدمة, `games` = فقط أثناء تشغيل الألعاب |
| `rgb_brightness` | 100 | السطوع (بالمئة), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | الثواني لكل دورة (0 = كما في النافذة) / الصور في الثانية (يوصى بـ 30) |
| `rgb_reverse` / `rgb_restore` | معطّل / مفعّل | الدوران بالعكس / استعادة الإضاءة السابقة بعد ذلك |
| `rgb_skip` | [] | الأجهزة المشاركة: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (4.0.1): التمرير السلس، التوقف عند صفوف كاملة، عدد الصفوف لكل نقرة عجلة، ارتفاع الصف، حجم النص |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (4.2.2): تكبير القوائم والنافذة كلها بالنسبة المئوية، قائمة بالأسماء |
| `review_top` | 8 | حصاد العام: عدد الألعاب في قائمة المهام (3–12) (Python, 4.4.1) |
| `review_ach_runs` | مفعّل | حصاد العام: احتساب الجلسات التي تفتح الإنجازات فقط (Python, 4.4.1) |
| `review_names` | مفعّل | حصاد العام: إظهار أسماء الألعاب (وفي الصور المحفوظة أيضًا) (Python, 4.4.1) |
| `review_humor` | مفعّل | حصاد العام: توصية بروح الدعابة (Python, 4.4.1) |
| `review_animate` | مفعّل | حصاد العام: حركة الصفحات والختم (Python, 4.4.1) |
| `review_remind` | مفعّل | حصاد العام: التذكير به قرب رأس السنة (Python, 4.4.1) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / مفعّل | Python: إحساس الانزلاق: `direct` = يبدأ فورًا وينتهي بلطف (موصى به), `soft` = يبدأ وينتهي بلطف / إبقاء الصفوف المرسومة جاهزة (تمرير أكثر سلاسة، موصى به) (4.1.5) |
| `row_numbers` | مفعّل | Python: ترقيم صفوف قوائم الألعاب (للاسترشاد أثناء التمرير فقط، لا يرتّب شيئًا) (4.1.9) |
| `test_appid` | 480 | لعبة زر الاختبار |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | مفعّل / معطّل / معطّل | السؤال قبل التبديل / إظهار أسماء تسجيل الدخول / السماح أيضًا بالحسابات دون دخول محفوظ (سيطلب Steam كلمة المرور) |
| `account_after` | `none` (`same`, `last`) | حسابات Steam – بعد التبديل: `none` = عدم بدء أي شيء, `same` = متابعة ما كان يعمل, `last` = بدء آخر ما عمل على ذلك الحساب |
| `account_parts` | `lists, free, targets, library` | منفصل لكل حساب: `lists` = الألعاب المكتملة, `free` = سجل Free Packages, `targets` = إعدادات وقت اللعب والإنجازات, `library` = الاستثناءات ومرشحات المكتبة |
| `account_start_steam` / `account_silent` / `account_go_online` | مفعّل / مفعّل / مفعّل | تشغيل Steam مجددًا بعد ذلك / تشغيل Steam مصغّرًا / إيقاف وضع عدم الاتصال في Steam للحساب |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | معطّل / 60 / 120 / 10 | إنهاء Steam بالقوة إذا لم يُغلق (قد تكون الحفظات السحابية ناقصة) / ثواني الانتظار حتى يُغلق Steam / ثواني انتظار تسجيل الدخول / عدد النسخ المحفوظة (0 = الكل) |
| `shots_show` | `all` | لقطات الشاشة: `all` = كل الصور, `local` = غير المرفوعة فقط, `uploaded` = المرفوعة فقط, `unlisted` = غير الموجودة في قائمة Steam فقط |
| `shots_sort` | `newest` | لقطات الشاشة – الترتيب: `newest` = الأحدث أولًا, `oldest` = الأقدم أولًا, `largest` = الأكبر أولًا, `smallest` = الأصغر أولًا |
| `shots_double` / `workshop_double` | `open` / `web` | النقر المزدوج: `open` = فتح, `folder` = فتح المجلد, `steam` = مدير لقطات الشاشة في Steam / `web` = صفحة الورشة, `steam` = فتح في Steam, `folder` = فتح المجلد |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / مفعّل / معطّل | عرض المعاينة بالبكسل / القراءة عند فتح الصفحة / عرض كل حسابات Steam على هذا الجهاز |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / مفعّل / مفعّل | التصدير: `zip` = ملف ZIP واحد, `folder` = مجلد / تسمية الملفات حسب اللعبة والتاريخ / مجلد لكل لعبة |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | إضافة الصور: `file` = استخدام تاريخ الملف, `now` = استخدام تاريخ اليوم / جودة JPG بالنسبة المئوية / الضلع الأطول بالبكسل (0 = أقصى ما يسمح به Steam) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | مجلد النسخ الاحتياطية / عدد النسخ المحفوظة (0 = الكل) |
| `workshop_show` / `workshop_titles` | `all` / مفعّل | الورشة: `all` = كل العناصر, `outdated` = ما ينتظر تحديثًا فقط, `problems` = ما فيه مشكلة فقط, `orphan` = الألعاب غير المثبَّتة فقط / سؤال Steam عن الأسماء وأحدث الإصدارات |
| `event_mode` | `remind` (`off`, `auto`) | فعاليات Steam – ما يُسمح للتطبيق بفعله: `off` = لا شيء, `remind` = التذكير فقط (لا يغيّر شيئًا في Steam), `auto` = تصفح القائمة وأخذ العناصر المجانية تلقائيًا |
| `event_queue_type` | `new` (`soon`, `releases`) | فعاليات Steam – أي قائمة: `new` = جديد لك, `soon` = قريبًا, `releases` = كل الإصدارات الجديدة |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | مفعّل / معطّل / مفعّل / مفعّل / مفعّل | فعاليات Steam – تصفح قائمة الاكتشاف عندما تمنح التخفيضات شيئًا مقابل ذلك / حتى بدون تخفيضات (لا يمنح شيئًا) / أخذ الملصق المجاني لليوم إن وُجد في التخفيضات / رسالة على هذا الكمبيوتر / رسالة على الهاتف |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | فعاليات Steam – الساعات بين كل تحقق وآخر [1–48] / ليس قبل هذه الساعة من اليوم (0–23) [0–23] / أقصى عدد قوائم في اليوم [1–10] / التوقف لكل لعبة بالثواني [1–60] / الإعلان قبل هذا العدد من الأيام (0 = عند البداية فقط) [0–14] / التنبيه قبل النهاية بهذا العدد من الأيام (0 = أبدًا) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | فعاليات Steam – أخبرني عن: `sale` = بداية تخفيضات كبيرة, `open` = عناصر لم تؤخذ اليوم بعد, `ending` = نهاية تخفيضات مع عناصر متبقية, `awards` = جوائز Steam, `nextfest` = مهرجان Next Fest مع عروض تجريبية مجانية, `fest` = المهرجانات الموضوعية |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | مفعّل / مفعّل / مفعّل | سلك الإنذار – مراقبة وقت اللعب (موصى به) / نبّهني إذا لم يُضف Steam وقت لعب / نبّهني إذا اختلفت الساعات بين التطبيق وSteam |
| `tripwire_minutes` | 120 | سلك الإنذار – دقائق بلا وقت جديد قبل التنبيه (30–1440، الموصى به 120) |
| `tripwire_diff_hours` | 3 | سلك الإنذار – الفرق المسموح بالساعات (0.5–100، الموصى به 3) |
| `tripwire_check_minutes` | 10 | سلك الإنذار – سؤال Steam كل … دقيقة (5–120، الموصى به 10) |
| `tripwire_confirm` | 3 | سلك الإنذار – فحوص متتالية قبل التنبيه (1–20، الموصى به 3) |
| `tripwire_repeat_hours` | 24 | سلك الإنذار – التذكير بالمشكلة نفسها بعد … ساعة (0 = أبدًا، الموصى به 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | مفعّل / مفعّل / مفعّل / مفعّل | سلك الإنذار – تعلّم تأخر Steam المعتاد والانتظار أطول عند الحاجة (موصى به) / نبّهني أيضًا عند عودة كل شيء إلى طبيعته / رسالة على هذا الكمبيوتر / رسالة على الهاتف |
| `tripwire_action` | `notify` (`restart`) | سلك الإنذار – عندما لا تحصل ألعاب معينة على وقت: `notify` = التنبيه فقط (موصى به), `restart` = التنبيه وإعادة تشغيل هذه الألعاب مرة واحدة |
| `tripwire_ignore` | فارغ | سلك الإنذار – عدم فحص هذه الألعاب أبدًا (أرقام AppID مفصولة بفواصل) |

## المكتبة
| المفتاح | الافتراضي | المعنى |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_extra` | مفعّل | ما يُعدّ مكتبة |
| `extra_appids` | فارغ | أرقام AppID مضافة يدويًا |
| `excluded` | ألعاب الحماية من الغش | لا تُشغَّل أبدًا |
| `auto_refresh_minutes` | 3 | إعادة تحميل المكتبة أثناء التشغيل، 0 = معطّل |
| `watch_for_new_games` | مفعّل | وضع الانتظار بدل الإنهاء |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | مفعّل / مفعّل / مفعّل | صور الألعاب – عرض الصور في قائمة المكتبة / البحث في Steam عن صور الألعاب الأحدث / سد النقص من SteamGridDB (4.1.1) |
| `sgdb_key` | فارغ | مفتاح SteamGridDB. مجاني: سجّل الدخول هناك عبر Steam وانسخ المفتاح من صفحة API. يُحفظ مشفرًا. |
| `pic_sgdb_style` | `any` | نمط صور SteamGridDB: `any` = الأعلى تقييمًا بأي نمط, `alternate` = رسم آخر, `blurred` = خلفية ضبابية, `white_logo` = شعار أبيض, `material` = مسطح وبسيط, `no_logo` = بدون شعار |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | معطّل / معطّل | السماح بالصور الهزلية / السماح بالصور المصنفة للبالغين |
| `pic_retry_days` | 14 | إعادة البحث عن الصور الناقصة بعد (أيام), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | مفعّل / مفعّل / 256 | Python: تحميل كل الصور المحفوظة إلى الذاكرة بعد البدء (موصى به) / جلب الصور الناقصة للمكتبة كلها من Steam في الخلفية (موصى به) / ذاكرة الصور (ميغابايت، 256 موصى به), 8–8192 (4.1.5, 4.1.7) |
| `pic_store_lists` | مفعّل | عرض الصور أيضًا في بحث المتجر وFree Packages (4.1.7) |
| `spic_on` / `spic_paused` | معطّل / معطّل | صور متجر Steam بالكامل / أوقفته مؤقتًا (4.1.7) |
| `spic_scope` | `store` | أي الصور: `store` = المتجر كله (المكتبة وقائمة الرغبات أولًا), `library` = مكتبتي فقط, `wishlist` = قائمة رغباتي فقط (4.1.7) |
| `spic_size` | `normal` | حجم الصور: `small` = صغير، 231 x 87 (نحو 12 كيلوبايت للصورة), `normal` = عادي، 460 x 215 (نحو 42 كيلوبايت للصورة، موصى به), `large` = كبير، 920 x 430 (نحو 95 كيلوبايت للصورة) (4.1.7) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | مفعّل / مفعّل / مفعّل / مفعّل / مفعّل / مفعّل | صور الألعاب / صور المحتوى الإضافي (DLC) / صور النسخ التجريبية / صور البرامج / كل ما عدا ذلك (الموسيقى والفيديو والتعديلات والأجهزة) / وما لم يصدر بعد أيضًا (4.1.7) |
| `spic_min_reviews` | 0 | فقط الألعاب التي لها هذا العدد من المراجعات على الأقل (0 = الكل) (4.1.7) |
| `spic_folder` | "" | مكان حفظ هذه الصور (4.1.7) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | أقصى مساحة لهذه الصور (غيغابايت، 0 = بلا حد) / اترك دائمًا مساحة فارغة على القرص (غيغابايت) (4.1.7) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | عدد الصور في الوقت نفسه (6 موصى به) / أقصى عدد صور في الثانية (20 موصى به، يخفف عن خوادم Steam) / حد السرعة (ميغابت/ث، 0 = بلا حد) (4.1.7) |
| `spic_when` | `always` | متى يتم التحميل: `always` = دائمًا في الخلفية (موصى به), `idle` = فقط عندما لا يفعل التطبيق شيئًا آخر, `window` = في ساعات محددة فقط (4.1.7) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | من (الساعة، 0–23) / إلى (الساعة، 0–23) (4.1.7) |
| `spic_pause_playing` / `spic_refresh_days` | مفعّل / 90 | إيقاف مؤقت أثناء لعبي (موصى به) / البحث عن الصور المتغيرة بعد (أيام، 0 = أبدًا) (4.1.7) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | مفعّل / مفعّل / مفعّل / مفعّل / مفعّل | عائلة Steam (الألعاب المستعارة) (4.1.2) – قراءة عائلة Steam / العائلة (مستعارة) / عرض الألعاب القابلة للاستعارة التي لم ألعبها قط أيضًا / إظهار عمود «المالك» في المكتبة / قراءة من لعب ماذا ومتى |
| `family_idle` / `family_achievements` | معطّل / معطّل | تشغيل الألعاب المستعارة (وقت اللعب) / فتح الإنجازات في الألعاب المستعارة |
| `family_quiet_days` | 14 | عدم المساس باللعبة إذا لعبها آخرون في آخر … يوم (0 = إيقاف) [0–365] |
| `family_min_copies` | 1 | فقط الألعاب التي تملك العائلة منها … نسخة على الأقل [1–6] |
| `family_max_parallel` | 0 | الألعاب المستعارة في الوقت نفسه (0 = بلا حد خاص) [0–32] |
| `family_guard_own_days` | 0 | عدم المساس بألعابي المشتركة أيضًا إذا لعبها آخرون في آخر … يوم (0 = إيقاف) [0–365] |
| `family_skip_members` | فارغ | عدم تشغيل ألعاب هؤلاء الأشخاص أبدًا (أسماء أو SteamID64 مفصولة بفواصل) |
| `family_refresh_hours` | 24 | سؤال Steam مجددًا بعد … ساعة [1–720] |

## وقت اللعب
| المفتاح | الافتراضي | المعنى |
|---|---|---|
| `skip_above_hours` | 100 | وقت اللعب المستهدف، 0 = بلا هدف |
| `hours_per_game` | 12 | الحد الأعلى لكل تشغيل، 0 = بلا حد |
| `max_parallel` | 30 | ألعاب في آن واحد (1–32) |
| `slot_share` | معطّل | استخدام أماكن الإنجازات الفارغة لوقت اللعب |
| `slot_share_total` | 32 | الأماكن للوضعين معًا (1–32) |
| `slot_share_pick` | `most_left` | أي لعبة تفسح المكان: `most_left` = الأبعد عن هدفها / `least_left` = الأقرب إلى هدفها / `newest` = آخر لعبة بدأت / `longest_run` = الأطول تشغيلًا |
| `slot_share_same_game` | مفعّل | إذا كانت اللعبة المنتظرة قيد التشغيل فإنها تستخدم مكانها |
| `playlist_active` | `""` | ما الذي يعمل (4.5.1): `""` = المكتبة كلها / `@paid` = الألعاب المدفوعة فقط / `id` = قوائم التشغيل |
| `playlists` | `[]` | قوائم التشغيل: `name`, `games` (≤ 32), `goal` = `endless` (حتى توقفها) / `total` (حتى تبلغ كل لعبة X ساعة) / `each` (X ساعة لكل لعبة ثم توقف) / `app` (الهدف من الإعدادات), `hours`, `parallel` (ألعاب في الوقت نفسه (0 = تلقائي)), `order` = `list` (كما في هذه القائمة) / `app` (كما اختير فوق المكتبة), `excluded` (شغّل أيضًا ألعاب قائمة الاستثناء) |
| `playlist_paid` | `goal: app` | الألعاب المدفوعة فقط: `goal`, `hours`, `parallel`, `unsold` (أيضًا الألعاب التي لم يعد Steam يبيعها (السعر مجهول)) |
| `slot_share_resume` | `first` | متابعة الألعاب المتوقفة: `first` = أولًا قبل كل الألعاب الأخرى / `queue` = بالترتيب العادي |
| `slot_share_batch` | 1 | إفساح المكان عند انتظار هذا العدد من الألعاب |
| `slot_share_wait_minutes` | 60 | … أو بعد هذا العدد من دقائق الانتظار (0 = أبدًا) |
| `slot_share_keep_minutes` | 5 | عدم إيقاف الألعاب التي تنتهي خلال (دقائق) |
| `slot_share_min_run_minutes` | 0 | تشغيل كل لعبة على الأقل (دقائق) |
| `slot_share_return_seconds` | 30 | إعادة المكان بعد (ثوانٍ) |
| `slot_share_slow_minutes` | 30 | يُعد الفتح بطيئًا بدءًا من (دقائق لكل لعبة) |
| `slot_share_slow_max` | 0 | عمليات الفتح البطيئة معًا (0 = بلا حد خاص) |
| `playtime_order` | `least_left` | الترتيب |
| `target_mode` | `hours` | ‏`hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | ‏`regular` / 0.00 / 0 / `DE` / فارغ | هدف سعر الساعة |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | وقت الإنهاء كهدف (4.0.7) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | الوصول إلى IGDB، عمود المكتبة، الأيام حتى سؤال IGDB مجددًا (4.0.7) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | مفعّل / 14 / 2.0 | حماية الاسترداد |
| `licence_check` / `licence_retry_days` | مفعّل / 7 | تخطّي الألعاب التي بلا رخصة / اسأل Steam مجددًا بعد (أيام) [1–365] (4.1.8) |
| `dlc_check` | مفعّل | تخطي إنجازات محتويات DLC غير الموجودة في الحساب (4.8.3) |
| `dlc_archived` | مفعّل | تخطي الإنجازات المؤرشفة أيضًا (4.8.3) |
| `dlc_button` | مفعّل | إظهار "محتويات DLC الناقصة" فوق القائمة (4.8.3) |
| `dlc_prices` | مفعّل | البحث عن أسعار محتويات DLC الناقصة (4.8.3) |
| `dlc_retry_days` | 7 | إعادة فحص هذه الألعاب بعد (أيام) (4.8.3) |
| `dlc_click_minutes` | 10 | إعادة الفحص بعد فتح DLC في Steam (دقائق) (4.8.3) |
| `dlc_price_hours` | 24 | الاحتفاظ بأسعار محتويات DLC الناقصة (ساعات) (4.8.3) |
| `pause_when_playing` / `pause_ignore` | مفعّل / فارغ | إيقاف مؤقت أثناء لعبك |
| `limit_watch` | مفعّل | أخبرني عندما أشغّل لعبة بنفسي وتكون كل أماكن Steam مشغولة (4.4.2) |
| `limit_watch_action` | `room` | ماذا يحدث عندئذ: `tell` = إخباري فقط / `room` = إخباري، وتفسح لعبة خاملة المكان |
| `limit_watch_pick` | `most_left` | أي لعبة تفسح المكان: `most_left` = الأبعد عن هدفها / `least_left` = الأقرب إلى هدفها / `newest` = آخر لعبة بدأت / `longest_run` = الأطول تشغيلًا |
| `limit_watch_total` | 32 | يُعد ممتلئًا فوق هذا العدد من الألعاب (1–32) |
| `limit_watch_seconds` | 5 | التحقق كل (ثانية) |
| `limit_watch_after_seconds` | 0 | فقط بعد أن تعمل لعبتي هذه المدة (ثوانٍ) |
| `limit_watch_repeat_minutes` | 0 | تذكير كل (دقيقة، 0 = مرة لكل لعبة) |
| `limit_watch_desktop` | مفعّل | إشعار على هذا الكمبيوتر |
| `limit_watch_phone` | مفعّل | رسالة في تطبيق الهاتف |
| `limit_watch_room_default` | مفعّل | تم التحويل لمرة واحدة إلى `room` (4.6.0) |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | مفعّل / `pause` (`notify`) / `playtime, achievements, cards` | اللعب على جهاز آخر |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | الثواني بين كل فحصين / دقائق الانتظار بعد انتهاء اللعبة / المتابعة بعد هذا العدد من الدقائق دون رد (0 = مواصلة الانتظار) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | مفعّل / مفعّل / معطّل / فارغ | سؤال أجهزة Steam المسجّلة لدي (تسجيل دخول Steam) / سؤال ملف Steam الشخصي (مفتاح Web API) / احتساب الألعاب من خارج Steam أيضًا (قائمة الأجهزة فقط) / أجهزة لا تُحسب |
| `rank_card` | مفعّل | إظهار صياد الترتيب في صفحة الإحصاءات (4.3.8) |
| `rank_view` | `all` | العد التنازلي والأهداف لـ: `all` = الكل / `paid` = الألعاب المدفوعة فقط (4.8.7) |
| `rank_table` | مفعّل | إظهار جدول «الكل / الألعاب المدفوعة فقط» (4.8.7) |
| `rank_goal_mode` | `list` | الأهداف: `list` = من قائمة / `step` = كل عدد من الساعات |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | قائمة الأهداف. مفصولة بفاصلة منقوطة، ويمكن كتابة 50k. مع اسم يصبح منافسًا: Friend = 40k. المنافسون يُحتسبون في الوضعين. |
| `rank_step_hours` | 2000 | هدف كل … ساعة |
| `rank_step_rows` | 5 | كم هدفًا يظهر |
| `rank_clock` | `seconds` | العد التنازلي: `seconds` = حتى الثانية / `minutes` = حتى الدقيقة / `days` = بالأيام |
| `rank_titles` | مفعّل | إظهار لقبي |
| `rank_pace` | `auto` | الوتيرة: `auto` = تلقائي / `measured` = قياس التطبيق / `two_weeks` = آخر أسبوعين حسب Steam / `plan` = أفضل حالة (كل الأماكن على مدار الساعة) |
| `rank_window_days` | 7 | القياس على آخر … يومًا |
| `rank_min_hours` | 12 | الوثوق بالقياس بعد … ساعة |
| `rank_history_days` | 0 | الاحتفاظ بالسجل المقاس … يومًا. 0 = إلى الأبد. السجل رقم واحد كل ساعة، ثم رقم واحد كل يوم. |
| `rank_count_free` | مفعّل | احتساب الألعاب المجانية |
| `rank_count_apps` | مفعّل | احتساب البرامج |
| `rank_count_family` | معطّل | احتساب ألعاب العائلة المستعارة |
| `rank_paid_unsold` | معطّل | احتساب الألعاب التي لم تعد تُباع كألعاب مدفوعة (4.8.7) |
| `rank_ladder` | معطّل | سؤال Steam Ladder عن مركزي. يرسل معرّف Steam ومفتاحك إلى steamladder.com ولا شيء غير ذلك. كل ما سبق يعمل بدونه. (4.5.5) |
| `ladder_key` | `""` | مفتاح Steam Ladder. يأتي من حسابك على steamladder.com. يُحفظ مشفّرًا. |
| `rank_ladder_area` | `country` | إظهار المنافسين من: `country` = بلدي / `world` = العالم كله |
| `rank_ladder_hours` | 24 | السؤال مجددًا بعد … ساعة. 0 = بالزر فقط. يحدّث Steam Ladder نفسه كل 8 ساعات تقريبًا. |
| `rank_ladder_rows` | 5 | كم منافسًا يظهر |

## الإنجازات
| المفتاح | الافتراضي | المعنى |
|---|---|---|
| `achievements_max_parallel` | 1 | ألعاب في آن واحد |
| `achievements_max` | 0 | الحد الأقصى لكل لعبة، 0 = الكل |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | التوقف بين الإنجازات |
| `achievements_natural` | معطّل | الشائعة أولًا |
| `ach_pace_mode` | `manual` | الترتيب والفواصل: `manual` = يدوي (فاصل بالثواني) / `global` = حسب نسب الفتح العالمية / `friend` = مثل ملف عام لصديق |
| `ach_pace_basis` | `game` | يُحدَّد الوقت كـ `game` = ساعات لكل لعبة / `achievement` = متوسط الدقائق لكل إنجاز |
| `ach_pace_hours` | 10 | الساعات لكل إنجازات اللعبة |
| `ach_pace_minutes` | 15 | الدقائق لكل إنجاز (متوسط) |
| `ach_pace_even_share` | 25 | نسبة الوقت الموزعة بالتساوي (%) |
| `ach_pace_jitter` | 30 | تغيّر عشوائي لكل فاصل (± %) |
| `ach_pace_min_gap_seconds` | 20 | أقصر فاصل (ثوانٍ) |
| `ach_pace_max_gap_minutes` | 180 | أطول فاصل (دقائق، 0 = بلا حد) |
| `ach_pace_first_delay_minutes` | 5 | الانتظار قبل أول إنجاز (دقائق) |
| `ach_pace_friend` | – | الصديق (SteamID64 أو رابط الملف أو الاسم المخصص) |
| `ach_pace_friend_speed` | 1 | السرعة (2 = ضعف سرعة الصديق) |
| `ach_pace_missing` | `global` | إنجازات لا يملكها الصديق: `global` = افتحها لاحقًا حسب النسبة العالمية / `skip` = اتركها مقفلة |
| `ach_pace_fallback` | `global` | عندما لا يعرض الملف شيئًا عن لعبة: `global` = استخدم النسب العالمية / `skip` = اترك اللعبة كما هي |
| `ach_fast_*` | `effort`, 0, 0, 0 … | أسرع 100 %: الترتيب (`effort`، `rarest`، `open`، `progress`، `hours`)، أقصى عدد للإنجازات المتبقية، أدنى نسبة، أدنى تقدّم، الألعاب المستبعدة، وزن الإنجازات النادرة |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | مدة صلاحية النسب العالمية، عدد الألعاب المقروءة معًا، التوقف بين طلبين |
| `ach_guide_*` | `steam` | البحث عن الأدلة: الموقع (`steam`، `google`، `duckduckgo`، `bing`، `youtube`، `custom`)، عنوان خاص، كلمات إضافية، عبارة مطابقة، الترتيب في Steam |
| `ach_chart_*` | 90, `day`, `auto` | الرسم البياني: الفترة بالأيام (0 = الكل)، عمود لكل `day`/`week`/`month`/`year`، المصدر، مقياس لوغاريتمي، المجموع التراكمي |
| `ach_count_library` | مفعّل | عدّ كل إنجازات المكتبة |
| `ach_count_steam` | مفعّل | العدّ كما في ملف Steam (3.5.2) |
| `ach_table_on` | مفعّل | إظهار جدول «المكتبة، الحزم المجانية، كل Steam» في تبويب الإنجازات (4.6.4) |
| `ach_table_games` | مفعّل | عمود بعدد الألعاب (4.6.4) |
| `ach_table_have` | مفعّل | عمود بما لديك بالفعل (4.6.4) |
| `ach_table_gone` | معطّل | احتساب الألعاب التي لم تعد تُباع أيضًا (4.6.4) |
| `ach_table_only_games` | معطّل | «كل الألعاب على Steam»: ألعاب حقيقية فقط، بلا نسخ تجريبية أو برامج (4.6.4) |
| `catalog_cache` | معطّل | تخزين النتائج مؤقتًا لكل تطبيق على Steam، لا لمكتبتك فقط (3.6.2) |
| `cache_dir` | فارغ | مجلد خاص لكل الذاكرات المؤقتة؛ فارغ = `<مجلد البيانات>\cache` (3.6.2) |
| `log_dir` | فارغ | مجلد خاص بملفات السجل؛ فارغ = مجلد البيانات (4.2.6) |
| `move_compare` | `content` | طريقة مقارنة النسخة المنقولة: `content` (المحتوى) أو `size` (الحجم) (4.2.6) |
| `move_originals` | `delete` | الأصول بعد النقل: `delete` (حذف) أو `keep` (إبقاء) (4.2.6) |
| `connect_settings` | `old` | أي الإعدادات تُعتمد عند ربط مجلد قديم: `old` (إعدادات المجلد) أو `new` (إعدادات هذا الحاسوب) (4.5.8) |
| `achievements_order` | `progress` | الترتيب |

## Free Packages
| المفتاح | الافتراضي | المعنى |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | مفعّل/معطّل/مفعّل/مفعّل/معطّل/معطّل | الأنواع |
| `free_only_achievements` / `free_only_trading_cards` | مفعّل / معطّل | الخصائص |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | مفعّل | فحوصات قبل الحصول |
| `free_only_wishlist` / `free_only_promos` | معطّل | تضييق الاختيار |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | مفعّل / مفعّل / مفعّل / معطّل | نافذة 🔄 إعادة التحميل: ما الذي يُحذف (يُحفظ آخر اختيار) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | حد التفعيل في Steam |
| `free_max_item_rejections` | 3 | تخطٍّ تلقائي بعد N رفضات، 0 = أبدًا |
| `free_request_delay` | 1.5 | ثوانٍ بين الطلبات |
| `free_include_playtests` / `free_playtest_request` | معطّل / معطّل | اختبارات اللعب كنوع؛ طلب الوصول إلى المغلقة |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / معطّل / مفعّل | الحد الأدنى للتقييم بالنسبة المئوية، أقل عدد من المراجعات، إبقاء العناوين بلا مراجعات، استخدام تقييم اللعبة الأساسية |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / any | معرّفات وسوم Steam المرغوبة / غير المرغوبة؛ `any` (أحدها) أو `all` (كلها) |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / any / معطّل / مفعّل | أرقام لغات Steam؛ `any` أو `all`، مع الصوت الكامل فقط، إبقاء العناوين بلا بيانات |
| `free_pause_when_playing` / `free_pause_resume_minutes` | مفعّل / 0 | إيقاف الاسترداد أثناء لعبك؛ دقائق إضافية بعد إغلاق اللعبة |
| `free_watch_hours` / `free_watch_claim` | 0 / مفعّل | المراقب |
| `free_live` / `free_live_minutes` | مفعّل / 5 | قراءة قائمة تغييرات Steam؛ الدقائق بين نظرتين (1–1440) |
| `free_live_first` / `free_live_tell` | all / all | ما ينتقل إلى المقدمة / ما يُبلَّغ عنه: `all`، `timed` (فقط ما له تاريخ انتهاء)، `off` |
| `free_live_claim` | معطّل | إضافة ما يُعثر عليه فورًا حتى لو كان Free Packages متوقفًا |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | مفعّل / 6 / 30 | تذكّر الحزم التي لم تصدر بعد؛ إعادة فحصها كل … ساعة؛ نسيان ما عُثر عليه بعد … يومًا |
| `free_live_catalog` | مفعّل | كتابة الألعاب المتغيّرة في كتالوج Steam (يتطلب `catalog_cache`) |
| `free_dlc` | مفعّل | البحث عن محتويات DLC مجانية لكل لعبة (4.8.4) |
| `free_dlc_own` | مفعّل | أيضًا الألعاب التي تملكها (4.8.4) |
| `free_dlc_first` | new | في مقدمة قائمة الانتظار: `new` = محتويات DLC للألعاب المضافة للتو, `all` = كل محتويات DLC المجانية, `off` = لا شيء، الإبقاء على ترتيب القائمة (4.8.4) |
| `free_dlc_claim` | new | الإضافة دون «ابدأ»: `new` = مباشرة بعد إضافة لعبتها, `all` = كلها, `off` = أبدًا، فقط أثناء عمل Free Packages (4.8.4) |
| `free_dlc_always` | مفعّل | حتى لو كانت محتويات DLC معطلة أعلاه (4.8.4) |
| `free_dlc_steam` | معطّل | فتح محتويات DLC التي لا يضيفها إلا Steam نفسه في Steam (4.8.4) |
| `free_dlc_tell` | مفعّل | إعلامي عند العثور عليها (4.8.4) |
| `free_dlc_days` | 14 | إعادة فحص اللعبة بعد (أيام) (4.8.4) |
| `free_dlc_pause_ms` | 1000 | التوقف بين طلبين (مللي ثانية) (4.8.4) |
| `pipeline_loop` | مفعّل | الحلقة المستمرة: الحزم التالية بعد الانتظار (أُزيلت خطوات السلسلة الأخرى في 3.4.8) |

## الأدوات
| المفتاح | الافتراضي | المعنى |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | بطاقات التداول |
| `cards_order` | fewest_drops | الترتيب: `fewest_drops` الأقل بطاقات متبقية أولًا, `most_drops` الأكثر بطاقات متبقية أولًا, `least_played` الأقل لعبًا أولًا, `most_played` الأكثر لعبًا أولًا, `name` حسب الاسم, `appid` حسب AppID, `random` عشوائي (4.0.4) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | الإحماء: شغّل أولًا معًا الألعاب التي تقل عن هذا العدد من الساعات (0 = متوقف) / الألعاب المتزامنة أثناء الإحماء (4.0.4) |
| `market_sell_enabled` | off | السماح بالبيع (دائمًا مع معاينة وسؤال) (4.0.4) |
| `market_strategy` | lowest | قاعدة السعر: `lowest` مثل أرخص عرض, `undercut` أقل قليلًا من أرخص عرض, `median` وسيط المبيعات الأخيرة, `higher` الأعلى بين العرض والوسيط (4.0.4) |
| `market_undercut` | 1 | خفض السعر بمقدار (أجزاء المئة) (4.0.4) |
| `market_adjust_percent` | 0 | رفع السعر أو خفضه (%) (4.0.4) |
| `market_min_price` | 0.05 | أدنى سعر يدفعه المشتري (4.0.4) |
| `market_review_above` | 2 | فوق هذا السعر واحدًا واحدًا فقط (0 = متوقف) (4.0.4) |
| `market_keep_copies` | 1 | عدد النسخ التي تبقى من كل عنصر (4.0.4) |
| `market_keep_foil` | on | عدم بيع البطاقات اللامعة أبدًا (4.0.4) |
| `market_kinds` | card | «اقتراح» يختار: `card` بطاقة, `foil` بطاقة لامعة, `booster` حزمة بطاقات, `background` خلفية, `emoticon` رمز تعبيري, `gems` جواهر, `other` أخرى (4.0.4) |
| `market_exclude` | "" | عدم بيع عناصر هذه الألعاب أبدًا (AppID) (4.0.4) |
| `market_daily_items` | 50 | أقصى عدد قطع يوميًا (0 = بلا حد) (4.0.4) |
| `market_daily_value` | 0 | أقصى مبلغ يوميًا (0 = بلا حد) (4.0.4) |
| `market_price_pause` | 4 | الفاصل بين الأسعار (ثوانٍ) (4.0.4) |
| `market_sell_pause` | 5 | الفاصل بين عمليات البيع (ثوانٍ) (4.0.4) |
| `market_backoff_minutes` | 5 | الانتظار بعد «طلبات كثيرة جدًا» (دقائق) (4.0.4) |
| `market_price_hours` | 12 | مدة استخدام السعر (ساعات) (4.0.4) |
| `market_currency` | 3 | العملة ما دامت المحفظة غير معروفة (4.0.4) |
| `market_destroy_enabled` | off | السماح بالجواهر والشارات وحزم البطاقات (لا يمكن التراجع) (4.0.4) |
| `market_orders_with_prices` | off | «جلب الأسعار» يسأل أيضًا عن أعلى طلب شراء (4.3.2) |
| `market_order_min_percent` | 70 | البيع لطلب شراء فقط ابتداءً من هذه النسبة من أرخص عرض (%، 0 = دائمًا) (4.3.2) |
| `market_order_levels` | 1 | عدد مستويات أسعار طلبات الشراء المستخدمة (4.3.2) |
| `market_reprice_raise` | on | يمكن أن تكون الأسعار الجديدة أعلى أيضًا (4.3.2) |
| `market_reprice_max_drop` | 50 | عدم خفض السعر أبدًا بأكثر من (%) (4.3.2) |
| `market_reprice_min_change` | 1 | تجاهل تغييرات السعر الأصغر (سنت) (4.3.2) |
| `market_reprice_min_days` | 0 | فقط العروض التي مضى عليها هذا العدد من الأيام على الأقل (4.3.2) |
| `market_booster_keep` | 0 | حزم كل لعبة التي تبقى مغلقة (4.3.2) |
| `market_booster_gems_keep` | 0 | الجواهر التي يُحتفظ بها (4.3.2) |
| `market_booster_untradable` | off | استخدام الجواهر التي تعطي حزمة غير قابلة للتبادل أيضًا (4.3.2) |
| `market_booster_max` | 10 | أقصى عدد حزم تُنشأ دفعة واحدة (0 = بلا حد) (4.3.2) |
| `market_trade_bot` | on | عرض البطاقات الناقصة لدى بوت التبادل (SteamCardExchange) (4.3.4) |
| `market_trade_filter` | all | تعرض قائمة الشارات: `all` كل الشارات, `some` فقط ما له بطاقات لدى البوت, `complete` فقط إذا كانت كل البطاقات الناقصة لدى البوت (4.3.4) |
| `market_trade_max_missing` | 0 | مع هذا المرشح: أقصى عدد للبطاقات الناقصة (0 = لا يهم) (4.3.4) |
| `market_trade_max_credits` | 0 | مع هذا المرشح: أقصى رصيد لكل بطاقة (0 = لا يهم) (4.3.4) |
| `market_trade_auto` | off | سؤال البوت عند كل تحميل للشارات (4.3.4) |
| `market_trade_details` | on | «البطاقات الناقصة» يقرأ أيضًا صفحة اللعبة لدى البوت (4.3.4) |
| `market_trade_hours` | 6 | مدة استخدام مخزون البوت (ساعات) (4.3.4) |
| `inventory_filter` | {} | تصفية (4.3.6) |
| `inventory_protect` | [] | حماية / إلغاء الحماية (4.3.6) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | «بيع الكل» يشمل (4.3.6) |
| `inventory_keep_copies` | 0 | عدد النسخ التي تبقى من كل عنصر (4.3.6) |
| `inventory_keep_foil` | off | عدم بيع البطاقات اللامعة أبدًا (4.3.6) |
| `inventory_min_price` | 0.03 | أدنى سعر يدفعه المشتري (4.3.6) |
| `inventory_review_above` | 2.0 | فوق هذا السعر واحدًا واحدًا فقط (0 = متوقف) (4.3.6) |
| `inventory_daily_items` | 0 | أقصى عدد قطع يوميًا (0 = بلا حد) (4.3.6) |
| `inventory_daily_value` | 0.0 | أقصى مبلغ يوميًا (0 = بلا حد) (4.3.6) |
| `inventory_fresh_hours` | 6 | قبل البيع، إعادة طلب الأسعار الأقدم من (ساعات) (4.3.6) |
| `inventory_autoload` | on | تحميل المخزون عند فتح هذه الصفحة (4.3.6) |
| `inventory_autoprice` | off | جلب الأسعار مباشرة بعد التحميل (4.3.6) |
| `inventory_skip_games` | "" | عدم تحميل مخزونات هذه الألعاب (AppID) (4.3.6) |
| `inventory_load_pause` | 3.0 | الفاصل بين مخزونين (ثوانٍ) (4.3.6) |
| `inventory_double` | market | النقر المزدوج (4.3.6) |
| `inventory_columns` | name, game, kind, count, net, total, state | الأعمدة (4.3.6) |
| `inventory_old_prices` | on | الاستمرار في عرض الأسعار القديمة (بالرمادي) حتى تتوفر الجديدة (4.7.6) |
| `inventory_worth` | on | تدوين قيمة المخزون مرة في اليوم (4.7.6) |
| `inventory_history_auto` | off | تحميل السجل مع الأسعار (سؤال إضافي لكل عنصر) (4.7.6) |
| `inventory_update_days` | 1 | عناصري (المحتوى والأسعار) (4.8.2) |
| `inventory_history_hours` | 168 | السؤال عن السجل مجددًا بعد (ساعات) (4.7.6) |
| `inventory_history_days` | 0 | أيام السجل المحفوظة لكل عنصر (0 = الكل) (4.7.6) |
| `inventory_log_keep` | off | مدة الحفظ (4.7.8) |
| `inventory_log_own_days` | 60 | عدد أيام من اختيارك (تُحذف القيود الأقدم) (4.7.8) |
| `inventory_log_counts` | on | التدوين عند تغيّر العدد (4.7.8) |
| `inventory_log_prices` | on | التدوين عند تغيّر السعر (4.7.8) |
| `inventory_log_step` | change | مدى دقة متابعة الأسعار (4.7.8) |
| `inventory_log_auto_hours` | 24 | قراءة المخزون تلقائيًا كل … ساعة (0 = فقط عند الضغط على «تحميل») (4.7.8) |
| `inventory_log_auto_prices` | off | السؤال عن الأسعار أيضًا حينها (سؤال واحد لكل عنصر) (4.7.8) |
| `inventory_log_items` | {} | حفظ هذا العنصر (4.7.8) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / تلقائي | تنبيه التخفيضات |
| `savegame_dir` / `savegame_keep` | مجلد البيانات / 10 | حفظ الألعاب |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | savegames (Ludusavi, 3.8.2) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | محرّر ملفات الحفظ (3.8.4) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 ملفات الحفظ (3.9.0) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | ملفات حفظ بنص واضح وقائمة غش وتعديلات (4.0.0) |
| `collections_rules` / `collections_prefix` | ‏`tag`, `playtime` / `SIA · ` | ترتيب المجموعات |
| `collections_auto_rules` | [] | قواعد تلقائية خاصة بالمجموعات (3.9.6) |
| `collections_min_size` | 2 | أصغر مجموعة للقواعد المدمجة (3.9.6) |
| `store_search_facts_limit` | 200 | عدد الألعاب المستعلم عنها بنقرة واحدة على «تحميل أوقات الإنهاء وProtonDB» في بحث المتجر (4.3.3) |
| `proton_cache_days` | 30 | الأيام قبل سؤال ProtonDB مجددًا عن لعبة (4.3.3) |
| `proton_pause_ms` | 300 | التوقف بين سؤالين لـ ProtonDB بالمللي ثانية (4.3.3) |
| `bundles_auto` | مفعّل | التحديث تلقائيًا عندما تصبح القائمة قديمة (4.5.4) |
| `bundles_cache_hours` | 24 | قديمة بعد (ساعات) (4.5.4) |
| `bundles_full_days` | 14 | المرور على كل الأرقام من جديد بعد (أيام) (4.5.4) |
| `bundles_pause_ms` | 500 | فاصل بين سؤالين (مللي ثانية) (4.5.4) |
| `bundles_limit` | 5000 | أقصى عدد للصفوف المعروضة (0 = الكل، الموصى به 5000) (4.5.4) |
| `bundles_double` | store | النقر المزدوج (4.5.4) |
| `cart_max_items` | 50 | الحد الأقصى لكل نقرة (4.5.4) |
| `cart_batch` | 10 | تُرسل معًا (4.5.4) |
| `cart_pause_ms` | 1000 | فاصل بين دفعتين (مللي ثانية) (4.5.4) |
| `cart_confirm` | مفعّل | إظهار القائمة بأسعار اليوم أولًا (4.5.4) |
| `cart_warn_total` | 50 | السؤال مرة أخرى فوق (€، 0 = أبدًا) (4.5.4) |
| `cart_unmark` | مفعّل | إزالة العلامات بعد ذلك (4.5.4) |
| `cart_open` | browser | بعد ذلك (4.5.4) |
| `pkgs_on` | off | تخزين كتالوج الحزم كله مؤقتًا (4.6.2) |
| `pkgs_scope` | hidden | النطاق (4.6.2) |
| `pkgs_stream` | مفعّل | تحديث الحزم المتغيّرة من قائمة تغييرات Steam (4.6.2) |
| `pkgs_minutes` | 5 | النظر في قائمة التغييرات كل (دقائق) (4.6.2) |
| `pkgs_full_days` | 30 | المرور على كل شيء من جديد بعد (أيام) (4.6.2) |
| `pkgs_recent` | 100000 | أحدث أرقام الحزم في الجولة القصيرة (4.6.2) |
| `pkgs_pause_ms` | 500 | فاصل بين سؤالين (مللي ثانية) (4.6.2) |
| `pkgs_single` | off | إظهار الحزم ذات اللعبة الواحدة أيضًا في البحث عن الحزم (4.6.2) |
| `mkt_on` | off | إبقاء سوق Steam كله في الذاكرة المؤقتة (4.7.6) |
| `mkt_scope` | all | ما يُحمَّل (4.7.6) |
| `mkt_auto` | on | التحديث تلقائيًا (4.7.6) |
| `mkt_days` | 7 | التحديث كل (أيام) (4.7.6) |
| `mkt_pause` | 5 | الفاصل بين سؤالين (ثوانٍ) (4.7.6) |
| `mkt_rest_minutes` | 5 | الاستراحة بعد «طلبات كثيرة جدًا» (دقائق، تتضاعف كل مرة) (4.7.6) |
| `mkt_only` | "" | هذه الألعاب فقط (AppID) (4.7.6) |
| `mkt_skip` | "" | تجاوز هذه الألعاب (AppID) (4.7.6) |
| `mkt_points` | 60 | الأسعار السابقة المحفوظة لكل عنصر (4.7.6) |
| `mkt_results` | 1000 | أقصى عدد نتائج يعرضه البحث (4.7.6) |
| `mkt_convert` | on | تحويل الأسعار إلى عملتي (4.7.6) |
| `mh_on` | off | تحميل سجل أسعار جميع العناصر (4.8.2) |
| `mh_scope` | all | ما يُحمَّل (4.8.2) |
| `mh_own_first` | on | عناصري قبل كل شيء آخر (4.8.2) |
| `mh_order` | offers | ما يأتي أولًا (4.8.2) |
| `mh_days` | 0 | سؤال Steam عن السجل مرة أخرى (4.8.2) |
| `mh_keep_days` | 0 | مقدار السجل المحفوظ (4.8.2) |
| `mh_min_offers` | 0 | فقط العناصر التي لها هذا العدد من العروض على الأقل (4.8.2) |
| `mh_min_price` | 0.0 | فقط العناصر بدءًا من هذا السعر (دولار أمريكي) (4.8.2) |
| `mh_only` | "" | هذه الألعاب فقط (AppID) (4.8.2) |
| `mh_skip` | "" | تجاوز هذه الألعاب (AppID) (4.8.2) |
| `mh_pause` | 8 | الفاصل بين سؤالين (ثوانٍ) (4.8.2) |
| `mh_adapt` | on | التباطؤ تلقائيًا بعد "طلبات كثيرة جدًا" (4.8.2) |
| `mh_rest_minutes` | 5 | الاستراحة بعد «طلبات كثيرة جدًا» (دقائق، تتضاعف كل مرة) (4.8.2) |
| `mh_cap_gb` | 10 | أقصى حجم لهذا الملف (غيغابايت) (4.8.2) |
| `mh_min_free_gb` | 5 | اترك دائمًا مساحة فارغة على القرص (غيغابايت) (4.8.2) |
| `cleanup_steam_leftovers` | مفعّل | بقايا Steam |

## التحكم من الهاتف
| المفتاح | الافتراضي | المعنى |
|---|---|---|
| `remote_enabled` | معطّل | تفعيل/تعطيل |
| `remote_port` | 8765 | المنفذ |
| `remote_address` (4.6.6) | – | العنوان في رمز QR؛ فارغ = الأول (الشبكة المنزلية) |
| `remote_tls` | مفعّل | التشفير |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | ‏`start` / 30 / `days` | تجديد الشهادة |
| `remote_relay` (4.5.9) | off | الاتصال بهذا الحاسوب خارج المنزل عبر صندوق بريدي |
| `remote_relay_url` | – | عنوان صندوق البريد |
| `remote_relay_access` / `remote_relay_key` | – | مفتاحا صندوق البريد، محفوظان مشفّرين |
| `remote_relay_actions` | on | التحكم خارج المنزل أيضًا (متوقف: مشاهدة فقط) |
| `remote_relay_login` | on | تسجيل الدخول إلى Steam خارج المنزل أيضًا |
| `remote_relay_log` | on | عرض السجل خارج المنزل أيضًا |
| `ping_keep` (4.7.2) | on | حفظ سجل البينغ |
| `ping_keep_days` | 365 | مدة حفظ البينغ (أيام). 0 = دائمًا. يُحفظ أحدث 4000 قياس على الأكثر. |
| `push_enabled` (4.3.1) | معطّل | إرسال الرسائل إلى الهاتف |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | ما الذي يُبلَّغ عنه: `game` = بلغت لعبة هدفها, `finished` = اكتمل كل شيء, `stopped` = توقف وما زال هناك عمل, `standby` = بانتظار ألعاب جديدة, `free` = أُضيفت حزم مجانية جديدة, `notice` = فعاليات Steam (تخفيضات، ملصقات، مواعيد), `offline` = إنذار: لم يعد الوصول إلى الحاسوب ممكنًا, `started` = بدأ تشغيل شيء ما |
| `push_topic` | – | قناة خاصة (أبقها سرية مثل كلمة المرور) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | خادم ntfy / رمز الوصول (اختياري) |
| `push_offline_minutes` / `push_offline_running` | 30 / مفعّل | إنذار الانقطاع بعد (دقائق) / إنذار الانقطاع فقط أثناء عمل شيء ما |
| `push_names` / `push_pc_name` | مفعّل / معطّل | ذكر أسماء الألعاب / ذكر اسم هذا الحاسوب |
| `push_collect_minutes` | 5 | تجميع الألعاب المكتملة لمدة (دقائق، 0 = فورًا) |
| `push_priority` | 3 | الأهمية (1 = بلا صوت، 5 = عاجل) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | معطّل / 22 / 8 | ساعات الهدوء: تصل بلا صوت / الهدوء من (الساعة) / الهدوء حتى (الساعة) |
| `push_alarm_loud` | معطّل | يمكن لإنذار الانقطاع أن يرن حتى حينها |
| `push_day_max` | 100 | أقصى عدد رسائل في اليوم |
| `push_click` | مفعّل | النقر على رسالة يفتح تطبيقنا على الهاتف |
| `phone_login` (4.4.6) | مفعّل | تسجيل الدخول إلى Steam بالهاتف: السماح بتسجيل الدخول بالهاتف |
| `phone_login_keep` | مفعّل | حفظ تسجيل الدخول هذا مشفّرًا وتجديده تلقائيًا |
| `phone_login_notify` | مفعّل | إبلاغ الهاتف عند الحاجة إلى تسجيل الدخول |
| `phone_login_minutes` | 5 | انتظار التأكيد (دقائق) (1–30) |
| `phone_login_name` | – | الاسم الذي يعرضه Steam لهذا الحاسوب (فارغ = تلقائي) |
| `morning_enabled` (4.3.9) | مفعّل | تقرير الصباح: إرسال التقرير |
| `morning_hour` / `morning_minute` | 8 / 0 | الساعة (0–23) / الدقيقة (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | في هذه الأيام |
| `morning_late_hours` | 6 | كان الحاسوب مطفأً: أرسله حتى هذا العدد من الساعات لاحقًا (0 = في الموعد فقط) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | محتوى التقرير: `hours` = ساعات اللعب, `games` = الألعاب الأكثر ساعات, `free` = الألعاب المجانية الجديدة, `ach` = الإنجازات الجديدة, `errors` = الأخطاء, `now` = ما يعمل الآن, `total` = إجمالي وقت اللعب, `joke` = تعليق ختامي |
| `morning_top` | 3 | أقصى عدد للأسماء في السطر |
| `morning_skip_empty` | معطّل | لا ترسل شيئًا إذا لم يحدث شيء |
| `morning_phone` / `morning_desktop` | مفعّل / معطّل | رسالة على الهاتف / رسالة على هذا الحاسوب |
| `morning_push_names` | معطّل | إرسال أسماء الألعاب أيضًا عبر خادم الإشعارات الخارجي (ntfy) |

## مساعدو الذكاء الاصطناعي (MCP)
| المفتاح | الافتراضي | المعنى |
|---|---|---|
| `ai_enabled` | معطّل | تشغيل/إيقاف مساعدي الذكاء الاصطناعي |
| `ai_control` | معطّل | السماح بالتحكم (إيقاف = قراءة فقط) |
| `ai_port` | 8766 | المنفذ (127.0.0.1 فقط) |
| `ai_key` | – | مفتاح الواجهة |
| `ai_blocked_tools` | `[]` | ما الذي يجوز للذكاء الاصطناعي استخدامه: أزل العلامة فلا يراه أي تطبيق ذكاء اصطناعي بعد ذلك. الكل محدد = موصى به. |
| `ai_max_page` | 200 | أقصى عدد من العناصر في الإجابة (10–1000) |
| `ai_lock_tries` | 10 | المفاتيح الخاطئة حتى القفل (3–100) |
| `ai_lock_seconds` | 60 | مدة القفل بالثواني (10–3600) |
| `ai_plugin_link` | معطّل | دع إضافة/ملحق Claude يجد العنوان والمفتاح بنفسه (ملف خاص بحساب المستخدم لديك فقط) |

## سطر الأوامر ووضع الخادم (3.9.8)
| المفتاح | الافتراضي | المعنى |
|---|---|---|
| `cli_enabled` | مفعّل | تستجيب هذه النافذة لسطر الأوامر (موصى به) |
| `cli_achievements` | مفعّل | يمكن للأوامر بدء فتح الإنجازات (في كل مرة مع --yes فقط) |
| `server_start` | `playtime` | يبدأ وضع الخادم `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | دقائق انتظار Steam وتسجيل الدخول عند البدء (0 = بلا نهاية) |
| `server_check_seconds` | 60 | الثواني بين فحصين لوجود Steam (0 = أبدًا) |
| `server_status_minutes` | 30 | الدقائق بين سطرَي حالة في السجل (0 = أبدًا) |
| `server_exit_when_done` | معطّل | إنهاء وضع الخادم عندما لا يبقى ما يُفعل |
| `server_remote` | مفعّل | يخدم وضع الخادم أيضًا التحكم بالهاتف (إذا كان مفعّلًا) |
| `server_ai` | مفعّل | يخدم وضع الخادم أيضًا مساعدي الذكاء الاصطناعي (إذا كانوا مفعّلين) |

## الذاكرة المؤقتة
**كل شيء في الإعدادات ← «ذاكرة التخزين المؤقت وكتالوج Steam»:** كانت خيارات المخزون والسجل وأسعار السوق وحزم الألعاب وProtonDB ومدة الإنهاء ونسب الإنجازات والعائلة ولوحات الصدارة وقياسات الاتصال والصور موزعة على صفحات ونوافذ أخرى. أصبحت الآن هنا مرتبة حسب الموضوع، وتبقى كل قيمك كما كانت. (4.8.1)

| المفتاح | الافتراضي | المعنى |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`، `memory` = الذاكرة فقط، يُعاد بناؤها عند كل تشغيل (3.7.4) |
| `catalog_memory` | `auto` | مقدار كتالوج Steam الموجود في الذاكرة: `full` = كل شيء، `part` = الجزء النشط فقط، `auto` = حسب الذاكرة المركّبة (4.4.5) |
| `catalog_memory_auto_gb` | `24` | `auto`: كل شيء في الذاكرة ابتداءً من هذا العدد من الغيغابايت (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: عدد التطبيقات التي تبقى بياناتها الكاملة في الذاكرة (500–400000) |
| `cache_refresh` | `{}` | قاعدة تحديث لكل ذاكرة: `auto` أو `never` أو كل N `minutes`/`hours`/`days` بعد الاكتمال؛ حد أدنى 60 دقيقة (الكتالوج، فحص الملف الشخصي، Free Packages) أو 15 دقيقة (3.7.4) |
| `catalog_prices` | `false` | حفظ السعر الحالي وأدنى سعر تاريخي لكل تطبيق مدفوع في الكتالوج، مرة يوميًا على الأكثر (3.7.4) |
| `profile_scan_scope` | `catalog` | الألعاب التي يشملها فحص ملف Steam الشخصي: `library` = مكتبتك فقط، `catalog` = مكتبتك أولًا ثم بقية كتالوج Steam (موصى به)؛ تبقى الإجابات حديثة 7 أيام على الأقل مهما قال `cache_refresh` (3.8.9) |
| `profile_page_delay` | `2.0` | الثواني بين صفحتين من المتجر في فحص ملف Steam الشخصي، 1–60 (3.8.9) |

## جداول التشغيل
| المفتاح | الافتراضي | المعنى |
|---|---|---|
| `schedule_enabled` | `false` | تشغيل/إيقاف الجداول (3.8.1) |
| `schedule_rules` | `[]` | حتى 50 قاعدة: `name`، `enabled`، `action` (`allow`/`block`)، `days` (0 = الاثنين)، `start`/`end` (`HH:MM`، النهاية قبل البداية = بعد منتصف الليل، متساويان = طوال اليوم)، `modes` (`playtime`، `achievements`، `cards`، `free`)، `date_from`/`date_until` (`YYYY-MM-DD[ HH:MM]`)، `max_parallel` (0 = دون تغيير) |
| `schedule_modes` | `{}` | لكل وظيفة: `outside` (`pause`، `stop`، `ignore`) و`auto_start` |
| `schedule_log` | `true` | كتابة كل تبديل في السجل |
| `schedule_apply_parallel` | `true` | يمكن للقواعد خفض عدد الألعاب في الوقت نفسه |

## السجل
| المفتاح | الافتراضي | المعنى |
|---|---|---|
| `debug_log_level` | `important` | ‏`off` / `important` / `all` |
| `log_rotate_mb` | 10 | تقسيم السجل عند هذا الحجم، 0 = أبدًا |
| `log_keep_files` | 3 | عدد الأجزاء القديمة المحفوظة، 0 = الكل |

## محرر الإحصاءات والإنجازات (3.8.0)
| المفتاح | الافتراضي | المعنى |
|---|---|---|
| `stats_editor_enabled` | `true` | عرض محرر الإحصاءات (نقر أيمن ← *تعديل الإحصاءات*) |
| `stats_confirm` | `always` | السؤال قبل الحفظ: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | الالتزام بالحد الأدنى/الأقصى للعبة |
| `stats_respect_increment_only` | `true` | الالتزام بـ«تزداد فقط» (`false` = تحذير فقط) |
| `stats_respect_max_change` | `true` | التحذير من قفزات أكبر مما تسمح به اللعبة في كل حفظ |
| `stats_edit_protected` | `false` | تغيير الإحصاءات المحمية رغم ذلك |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | عرض الإحصاءات المحمية / المتوسطات |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | التحذير من تغيير بهذه النسبة / بهذا المقدار، 0 = أبدًا |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | نسخ احتياطي قبل الحفظ / عدد النسخ لكل لعبة، 0 = الكل |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | عرض *إعادة تعيين الكل* / إعادة تعيين الإنجازات أيضًا |
| `stats_save_wait_seconds` | 5 | ثوانٍ للانتظار حتى يحفظ Steam |
| `stats_float_decimals` | 2 | عدد المنازل العشرية المعروضة |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | السؤال قبل الفتح/القفل / تحميل النسب العالمية |
| `achv_default_filter` | `all` | عامل التصفية عند الفتح: `all` / `unlocked` / `locked` |
| `achv_allow_protected` | `false` | تغيير الإنجازات المحمية رغم ذلك |
