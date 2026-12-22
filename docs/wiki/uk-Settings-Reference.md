# Довідник налаштувань

Усі налаштування зберігаються в `config.json` у папці даних і спільні для обох програм. Назва в `code` – це ключ у файлі.

На широкому екрані сторінка налаштувань показує групи щонайбільше в трьох колонках: Python/Tkinter приблизно від 2100 px ширини вікна (дві від 1300 px), Flutter/Dart приблизно від 1900 px ширини сторінки (дві від 1150 px). Вужчі вікна лишаються в одну колонку.

## Загальне
| Ключ | Типово | Значення |
|---|---|---|
| `api_key` | порожньо | ключ Steam Web API (необов'язково, 32 символи) |
| `steam_id` | авто | ваш 17-значний SteamID64 |
| `language` | авто | мова програми: порожньо = мова системи (інакше англійська) або одна з `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi`; з 3.8.6 Flutter теж знає всі 17 і перемикається одразу; діє після перезапуску (3.8.3, Flutter 3.8.6) |
| `language_fallback` | `en` | Flutter (3.8.6): ще не перекладені тексти показуються `en` (рекомендовано) або `de` (німецький оригінал) |
| `text_direction` | `auto` | Flutter (3.8.6): `auto` = арабська справа наліво (рекомендовано), `ltr` = завжди зліва направо, `rtl` = завжди справа наліво |
| `number_format` | `auto` | Flutter (3.8.6): `auto` = як у мові (рекомендовано), `comma` = 1.234,5, `point` = 1,234.5 |
| `store_language` | `auto` | Flutter (3.8.6): дані крамниці Steam (жанри, назви) мовою застосунку (`auto`, рекомендовано) або завжди `english`; гінді завжди отримує англійську |
| `steam_path` | авто | папка Steam |
| `steam_library` | `steamclient` | `steamclient` = власна `steamclient64.dll` від Steam (рекомендовано); `game` = налагодження: `steam_api64.dll` якоїсь гри, інакше бібліотека Steam. Старе `auto` стає `steamclient` |
| `check_updates` | увімк. | шукати новий реліз під час запуску |
| `update_auto_download` | увімк. | завантажувати оновлення у фоні; ⟳ Update now ставить його за секунди (3.6.8) |
| `update_unfinished` | `previous` | Якщо найновіша версія ще збирається: `previous` = Узяти останню готову (рекомендовано), `wait` = Чекати на найновішу версію, `early` = Узяти, щойно з'явиться файл для цього ПК (4.1.4) |
| `update_check_hours` / `update_pending_minutes` | 6 / 15 | Шукати оновлення кожні (години) / Поки версія збирається, перевіряти кожні (хвилини) (4.1.4) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | Мова списку змін ("" = Як у програмі) / Список змін: показувати також іншу програму й застосунок для телефону / Список змін: показувати також рядки про нові тести (4.1.4) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | Запущена вами програма встановлення може оновити працюючу програму: ігри працюють далі, програма перезапуститься сама. Вимкнено: програма встановлення запитує і спочатку закриває програму, як раніше. Ігри тоді зупиняються. / Чекати на програму встановлення не довше (хвилини), 1–60 (4.1.6) |
| `autostart` | вимк. | запускати разом із ПК (один запис автозапуску на версію) |
| `autostart_resume` | увімк. | після перезапуску продовжувати режими, що працювали |
| `autostart_minimized` | увімк. | запускати згорнутим під час автозапуску |
| `autostart_delay` | 60 | секунди очікування після входу перед продовженням (0–900); також чекає на Steam |
| `close_action` | питати | що робить X вікна: `ask` (питати), `tray` (працювати далі біля годинника) або `quit` (вийти) |
| `minimize_to_tray` | вимк. | кнопка «Згорнути» теж ховає вікно біля годинника |
| `remember_window` | увімк. | відкривати на тому ж моніторі, в тому ж місці й розмірі, розгорнутим/на весь екран, як минулого разу |
| `ui_window` | `qt` | Python (4.0.1): яке вікно відкривається, `qt` (нове, рекомендовано) або `classic` |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (4.0.1): оформлення, власні кольори й рухоме світло (місце, стиль, кольори, швидкість, ширина …) |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (4.0.1): плавне прокручування, зупинка на цілих рядках, рядків за крок коліщатка, висота рядка, розмір тексту |
| `qt_scroll_style` / `qt_row_cache` | `direct` / увімк. | Python: Характер ковзання: `direct` = Одразу починає, м'яко зупиняється (рекомендовано), `soft` = М'яко починає і зупиняється / Тримати намальовані рядки напоготові (плавніше прокручування, рекомендовано) (4.1.5) |
| `test_appid` | 480 | гра для кнопки тесту |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | увімк. / вимк. / вимк. | Запитувати перед переходом / Показувати імена для входу / Дозволити й акаунти без запам'ятаного входу (Steam запитає пароль) |
| `account_after` | `none` (`same`, `last`) | Акаунти Steam – Після переходу: `none` = Нічого не запускати, `same` = Продовжити те, що працювало, `last` = Запустити те, що останнім працювало на цьому акаунті |
| `account_parts` | `lists, free, targets, library` | Окремо для кожного акаунта: `lists` = Завершені ігри, `free` = Історія Free Packages, `targets` = Налаштування часу гри й досягнень, `library` = Винятки та фільтри бібліотеки |
| `account_start_steam` / `account_silent` / `account_go_online` | увімк. / увімк. / увімк. | Потім знову запустити Steam / Запускати Steam згорнутим / Вимикати автономний режим Steam для акаунта |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | вимк. / 60 / 120 / 10 | Примусово завершити Steam, якщо він не закривається (хмарні збереження можуть бути неповними) / Скільки секунд чекати на закриття Steam / Скільки секунд чекати на вхід / Скільки копій зберігати (0 = усі) |
| `shots_show` | `all` | Скриншоти: `all` = Усі зображення, `local` = Лише невивантажені, `uploaded` = Лише вивантажені, `unlisted` = Лише ті, яких немає у списку Steam |
| `shots_sort` | `newest` | Скриншоти – Порядок: `newest` = Спершу нові, `oldest` = Спершу старі, `largest` = Спершу великі, `smallest` = Спершу малі |
| `shots_double` / `workshop_double` | `open` / `web` | Подвійне клацання: `open` = Відкрити, `folder` = Відкрити теку, `steam` = Менеджер скриншотів Steam / `web` = Сторінка Майстерні, `steam` = Відкрити у Steam, `folder` = Відкрити теку |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / увімк. / вимк. | Ширина перегляду в пікселях / Читати під час відкриття сторінки / Показувати всі акаунти Steam на цьому ПК |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / увімк. / увімк. | Експорт: `zip` = Один файл ZIP, `folder` = Тека / Називати файли за грою та датою / Окрема тека для кожної гри |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Додавання зображень: `file` = Використовувати дату файлу, `now` = Використовувати сьогоднішню дату / Якість JPG у відсотках / Довша сторона в пікселях (0 = скільки дозволяє Steam) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Тека резервних копій / Скільки копій зберігати (0 = усі) |
| `workshop_show` / `workshop_titles` | `all` / увімк. | Майстерня: `all` = Усі предмети, `outdated` = Лише ті, що чекають оновлення, `problems` = Лише з проблемою, `orphan` = Лише невстановлені ігри / Запитувати у Steam назви й найновіші версії |
| `event_mode` | `remind` (`off`, `auto`) | Події Steam – Що дозволено застосунку: `off` = Нічого, `remind` = Лише нагадувати (нічого не змінює у Steam), `auto` = Самостійно проходити чергу й забирати безкоштовні предмети |
| `event_queue_type` | `new` (`soon`, `releases`) | Події Steam – Яка черга: `new` = Нове для вас, `soon` = Незабаром, `releases` = Усі новинки |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | увімк. / вимк. / увімк. / увімк. / увімк. | Події Steam – Проходити чергу відкриттів, коли розпродаж щось за це дає / Також без розпродажу (нічого не дає) / Забирати безкоштовний стікер дня, якщо він є в розпродажі / Повідомлення на цьому ПК / Повідомлення на телефоні |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Події Steam – Годин між перевірками [1–48] / Не раніше цієї години (0–23) [0–23] / Щонайбільше черг на день [1–10] / Пауза на гру в секундах [1–60] / Оголошувати за стільки днів (0 = лише на початку) [0–14] / Попереджати за стільки днів до кінця (0 = ніколи) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Події Steam – Повідомляти про: `sale` = Початок великого розпродажу, `open` = Предмети, які сьогодні ще не отримано, `ending` = Кінець розпродажу з неотриманими предметами, `awards` = Steam Awards, `nextfest` = Next Fest із безкоштовними демоверсіями, `fest` = Тематичні фестивалі |

## Бібліотека
| Ключ | Типово | Значення |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_extra` | увімк. | що вважається бібліотекою |
| `extra_appids` | порожньо | AppID, додані вручну |
| `excluded` | ігри з античитом | ніколи не запускаються |
| `auto_refresh_minutes` | 3 | перезавантажувати бібліотеку під час роботи, 0 = вимк. |
| `watch_for_new_games` | увімк. | режим очікування замість завершення |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | увімк. / увімк. / увімк. | Зображення ігор – Показувати зображення у списку бібліотеки / Шукати зображення новіших ігор у Steam / Заповнювати прогалини зі SteamGridDB (4.1.1) |
| `sgdb_key` | порожньо | Ключ SteamGridDB. Безкоштовно: увійдіть там через Steam і скопіюйте ключ зі сторінки API. Він зберігається зашифрованим. |
| `pic_sgdb_style` | `any` | Стиль зображень SteamGridDB: `any` = З найкращою оцінкою, будь-який стиль, `alternate` = Інша графіка, `blurred` = Розмитий фон, `white_logo` = Білий логотип, `material` = Плаский і простий, `no_logo` = Без логотипа |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | вимк. / вимк. | Дозволити жартівливі зображення / Дозволити зображення з позначкою 18+ |
| `pic_retry_days` | 14 | Шукати відсутні зображення знову через (днів), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | увімк. / увімк. / 256 | Python: Після запуску завантажувати всі збережені зображення в пам'ять (рекомендовано) / У фоні завантажувати зі Steam відсутні зображення всієї бібліотеки (рекомендовано) / Пам'ять для зображень (МБ, рекомендовано 256), 8–8192 (4.1.5, 4.1.7) |
| `pic_store_lists` | увімк. | Показувати зображення й у пошуку крамницею, і у Free Packages (4.1.7) |
| `spic_on` / `spic_paused` | вимк. / вимк. | Зображення всієї крамниці Steam / Призупинено вами (4.1.7) |
| `spic_scope` | `store` | Які зображення: `store` = Уся крамниця (спершу бібліотека й список бажаного), `library` = Лише моя бібліотека, `wishlist` = Лише мій список бажаного (4.1.7) |
| `spic_size` | `normal` | Розмір зображень: `small` = Малий, 231 x 87 (близько 12 КБ), `normal` = Звичайний, 460 x 215 (близько 42 КБ, рекомендовано), `large` = Великий, 920 x 430 (близько 95 КБ) (4.1.7) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | увімк. / увімк. / увімк. / увімк. / увімк. / увімк. | Зображення ігор / Зображення DLC / Зображення демоверсій / Зображення програм / Усе інше (саундтреки, відео, моди, пристрої) / Також іще не випущене (4.1.7) |
| `spic_min_reviews` | 0 | Лише ігри щонайменше з такою кількістю рецензій (0 = усі) (4.1.7) |
| `spic_folder` | "" | Де лежать ці зображення (4.1.7) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | Місце під ці зображення, не більше (ГБ, 0 = без межі) / Завжди лишати вільним на диску (ГБ) (4.1.7) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | Зображень одночасно (рекомендовано 6) / Зображень за секунду, не більше (рекомендовано 20, береже сервери Steam) / Обмеження швидкості (Мбіт/с, 0 = немає) (4.1.7) |
| `spic_when` | `always` | Коли завантажувати: `always` = Завжди, у фоні (рекомендовано), `idle` = Лише коли застосунок нічим іншим не зайнятий, `window` = Лише у певні години (4.1.7) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | З (година, 0–23) / До (година, 0–23) (4.1.7) |
| `spic_pause_playing` / `spic_refresh_days` | увімк. / 90 | Пауза, поки я граю (рекомендовано) / Шукати змінені зображення через (днів, 0 = ніколи) (4.1.7) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | увімк. / увімк. / увімк. / увімк. / увімк. | Родина Steam (позичені ігри) (4.1.2) – Читати родину Steam / Родина (позичені) / Показувати й доступні ігри, у які я ніколи не грав / Показувати стовпець «Власник» у бібліотеці / Читати, хто, у що і коли грав |
| `family_idle` / `family_achievements` | вимк. / вимк. | Запускати позичені ігри (час гри) / Відкривати досягнення в позичених іграх |
| `family_quiet_days` | 14 | Не чіпати гру, якщо інші грали в неї за останні … днів (0 = вимк.) [0–365] |
| `family_min_copies` | 1 | Лише ігри, яких у родини щонайменше … примірників [1–6] |
| `family_max_parallel` | 0 | Позичених ігор одночасно (0 = без окремої межі) [0–32] |
| `family_guard_own_days` | 0 | Не чіпати й мої спільні ігри, якщо інші грали в них за останні … днів (0 = вимк.) [0–365] |
| `family_skip_members` | порожньо | Ніколи не запускати ігри цих людей (Імена або SteamID64 через кому) |
| `family_refresh_hours` | 24 | Питати Steam знову через … годин [1–720] |

## Ігровий час
| Ключ | Типово | Значення |
|---|---|---|
| `skip_above_hours` | 100 | цільовий час, 0 = без цілі |
| `hours_per_game` | 12 | верхня межа за прохід, 0 = немає |
| `max_parallel` | 30 | ігор одночасно (1–32) |
| `slot_share` | вимк. | Використовувати вільні місця досягнень для часу гри |
| `slot_share_total` | 32 | Місця для обох режимів разом (1–32) |
| `slot_share_pick` | `most_left` | Яка гра поступається місцем: `most_left` = Найдалі від цілі / `least_left` = Найближче до цілі / `newest` = Запущена останньою / `longest_run` = Працює найдовше |
| `slot_share_same_game` | увімк. | Якщо гра, що чекає, сама зараз запущена, вона використовує своє місце |
| `slot_share_resume` | `first` | Призупинені ігри продовжуються: `first` = першими, раніше за всі інші / `queue` = у звичайному порядку |
| `slot_share_batch` | 1 | Поступатися місцем, коли чекає стільки ігор |
| `slot_share_wait_minutes` | 60 | … або після стількох хвилин очікування (0 = ніколи) |
| `slot_share_keep_minutes` | 5 | Не призупиняти ігри, що закінчаться за (хвилин) |
| `slot_share_min_run_minutes` | 0 | Кожна гра працює щонайменше (хвилин) |
| `slot_share_return_seconds` | 30 | Повернути місце через (секунд) |
| `slot_share_slow_minutes` | 30 | Відкриття вважається повільним від (хвилин на гру) |
| `slot_share_slow_max` | 0 | Повільних відкриттів одночасно (0 = без окремої межі) |
| `playtime_order` | `least_left` | порядок |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / порожньо | ціль «ціна за годину» |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | час проходження як ціль (4.0.7) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | доступ до IGDB, стовпець бібліотеки, днів до нового запиту до IGDB (4.0.7) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | увімк. / 14 / 2.0 | захист повернення |
| `licence_check` / `licence_retry_days` | увімк. / 7 | Пропускати ігри без ліцензії / Знову запитати Steam через (днів) [1–365] (4.1.8) |
| `pause_when_playing` / `pause_ignore` | увімк. / порожньо | пауза, поки ви граєте |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | увімк. / `pause` (`notify`) / `playtime, achievements, cards` | Гра на іншому пристрої |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | Секунд між перевірками / Хвилин очікування після завершення гри / Продовжити через стільки хвилин без відповіді (0 = чекати далі) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | увімк. / увімк. / вимк. / порожньо | Питати мої пристрої в мережі Steam (вхід у Steam) / Питати профіль Steam (ключ Web API) / Враховувати й ігри не зі Steam (лише список пристроїв) / Пристрої, які не враховуються |

## Досягнення
| Ключ | Типово | Значення |
|---|---|---|
| `achievements_max_parallel` | 1 | ігор одночасно |
| `achievements_max` | 0 | максимум на гру, 0 = усі |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | пауза між досягненнями |
| `achievements_natural` | вимк. | спершу поширені |
| `ach_pace_mode` | `manual` | Порядок і паузи: `manual` = Вручну (власна пауза в секундах) / `global` = За світовим відсотком отримання / `friend` = Як у відкритому профілі друга |
| `ach_pace_basis` | `game` | Час задається як `game` = години на гру / `achievement` = хвилин на досягнення в середньому |
| `ach_pace_hours` | 10 | Годин на всі досягнення гри |
| `ach_pace_minutes` | 15 | Хвилин на досягнення (у середньому) |
| `ach_pace_even_share` | 25 | Частка часу, розподілена порівну (%) |
| `ach_pace_jitter` | 30 | Випадкове відхилення кожної паузи (± %) |
| `ach_pace_min_gap_seconds` | 20 | Найкоротша пауза (секунди) |
| `ach_pace_max_gap_minutes` | 180 | Найдовша пауза (хвилини, 0 = без обмеження) |
| `ach_pace_first_delay_minutes` | 5 | Очікування перед першим досягненням (хвилини) |
| `ach_pace_friend` | – | Друг (SteamID64, посилання на профіль або ім'я в посиланні) |
| `ach_pace_friend_speed` | 1 | Швидкість (2 = удвічі швидше за друга) |
| `ach_pace_missing` | `global` | Досягнення, яких немає в друга: `global` = відкрити потім за світовим відсотком / `skip` = залишити закритими |
| `ach_pace_fallback` | `global` | Якщо в профілі немає даних про гру: `global` = використати світовий відсоток / `skip` = не чіпати гру |
| `ach_fast_*` | `effort`, 0, 0, 0 … | Найшвидші 100 %: порядок (`effort`, `rarest`, `open`, `progress`, `hours`), максимум невідкритих досягнень, найменший відсоток, найменший прогрес, які ігри пропускати, вага рідкісних |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | Як довго чинні світові відсотки, скільки ігор читати одночасно, пауза між запитами |
| `ach_guide_*` | `steam` | Пошук посібників: сайт (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), власна адреса, додаткові слова, точна фраза, порядок у Steam |
| `ach_chart_*` | 90, `day`, `auto` | Діаграма: період у днях (0 = усе), стовпчик на `day`/`week`/`month`/`year`, джерело, логарифмічна шкала, наростаючий підсумок |
| `ach_count_library` | увімк. | рахувати всі досягнення бібліотеки |
| `ach_count_steam` | увімк. | рахувати як профіль Steam (3.5.2) |
| `catalog_cache` | вимк. | кешувати відповіді для кожного застосунку Steam, а не лише вашої бібліотеки (3.6.2) |
| `cache_dir` | порожньо | окрема тека для всіх кешів; порожньо = `<тека даних>\cache` (3.6.2) |
| `achievements_order` | `progress` | порядок |

## Free Packages
| Ключ | Типово | Значення |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | увімк./вимк./увімк./увімк./вимк./вимк. | типи |
| `free_only_achievements` / `free_only_trading_cards` | увімк. / вимк. | можливості |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | увімк. | перевірки перед отриманням |
| `free_only_wishlist` / `free_only_promos` | вимк. | звузити вибір |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | увімк. / увімк. / увімк. / вимк. | Вікно 🔄 Перезавантаження: що видаляється (останній вибір запам'ятовується) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | ліміт активацій Steam |
| `free_max_item_rejections` | 3 | автопропуск після N відмов, 0 = ніколи |
| `free_request_delay` | 1.5 | секунд між запитами |
| `free_include_playtests` / `free_playtest_request` | вимк. / вимк. | плейтести як тип; запитувати доступ до закритих |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / вимк. / увімк. | мінімальна оцінка у %, мінімальна кількість рецензій, залишати ігри без рецензій, враховувати оцінку основної гри |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / any | ID міток Steam: бажані / небажані; `any` (одна) або `all` (усі) |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / any / вимк. / увімк. | номери мов Steam; `any` або `all`, лише з повним озвученням, залишати ігри без даних |
| `free_pause_when_playing` / `free_pause_resume_minutes` | увімк. / 0 | пауза отримання, поки ви граєте; додаткові хвилини після закриття гри |
| `free_watch_hours` / `free_watch_claim` | 0 / увімк. | спостерігач |
| `pipeline_loop` | увімк. | безперервний цикл: наступні пакети після очікування (інші кроки конвеєра видалено в 3.4.8) |

## Інструменти
| Ключ | Типово | Значення |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | колекційні картки |
| `cards_order` | fewest_drops | Порядок: `fewest_drops` спершу з найменшим залишком карток, `most_drops` спершу з найбільшим залишком карток, `least_played` спершу найменше зіграні, `most_played` спершу найбільше зіграні, `name` за назвою, `appid` за AppID, `random` випадково (4.0.4) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Розігрів: спершу запускати разом ігри, де менше стільки годин (0 = вимк.) / Ігор одночасно під час розігріву (4.0.4) |
| `market_sell_enabled` | off | Дозволити продаж (завжди з переглядом і запитанням) (4.0.4) |
| `market_strategy` | lowest | Правило ціни: `lowest` як найдешевша пропозиція, `undercut` трохи нижче найдешевшої пропозиції, `median` медіана останніх продажів, `higher` більше з пропозиції та медіани (4.0.4) |
| `market_undercut` | 1 | Знизити на (соті) (4.0.4) |
| `market_adjust_percent` | 0 | Підвищити або знизити ціну (%) (4.0.4) |
| `market_min_price` | 0.05 | Найнижча ціна для покупця (4.0.4) |
| `market_review_above` | 2 | Понад цю ціну лише по одному (0 = вимк.) (4.0.4) |
| `market_keep_copies` | 1 | Скільки примірників кожного предмета залишати (4.0.4) |
| `market_keep_foil` | on | Ніколи не продавати металеві картки (4.0.4) |
| `market_kinds` | card | «Запропонувати» вибирає: `card` Картка, `foil` Металева картка, `booster` Набір карток, `background` Тло, `emoticon` Смайлик, `gems` Самоцвіти, `other` Інше (4.0.4) |
| `market_exclude` | "" | Ніколи не продавати предмети цих ігор (AppID) (4.0.4) |
| `market_daily_items` | 50 | Не більше штук на день (0 = без обмеження) (4.0.4) |
| `market_daily_value` | 0 | Не більше суми на день (0 = без обмеження) (4.0.4) |
| `market_price_pause` | 4 | Пауза між цінами (секунди) (4.0.4) |
| `market_sell_pause` | 5 | Пауза між продажами (секунди) (4.0.4) |
| `market_backoff_minutes` | 5 | Очікування після «забагато запитів» (хвилини) (4.0.4) |
| `market_price_hours` | 12 | Використовувати ціну протягом (годин) (4.0.4) |
| `market_currency` | 3 | Валюта, поки гаманець невідомий (4.0.4) |
| `market_destroy_enabled` | off | Дозволити самоцвіти та значки (незворотно) (4.0.4) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / авто | сигнал знижки |
| `savegame_dir` / `savegame_keep` | папка даних / 10 | збереження |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | savegames (Ludusavi, 3.8.2) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | редактор збережень (3.8.4) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 Збереження (3.9.0) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Збереження зрозумілою мовою, меню читів і моди (4.0.0) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | порядок у колекціях |
| `collections_auto_rules` | [] | власні автоправила для колекцій (3.9.6) |
| `collections_min_size` | 2 | найменша колекція вбудованих правил (3.9.6) |
| `cleanup_steam_leftovers` | увімк. | залишки Steam |

## Пульт з телефона
| Ключ | Типово | Значення |
|---|---|---|
| `remote_enabled` | вимк. | увімк./вимк. |
| `remote_port` | 8765 | порт |
| `remote_tls` | увімк. | шифрування |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | оновлення сертифіката |

## ШІ-асистенти (MCP)
| Ключ | Типово | Значення |
|---|---|---|
| `ai_enabled` | вимк. | ШІ-асистенти увімк./вимк. |
| `ai_control` | вимк. | дозволити керування (вимк. = лише читання) |
| `ai_port` | 8766 | порт (лише 127.0.0.1) |
| `ai_key` | – | ключ інтерфейсу |
| `ai_blocked_tools` | `[]` | Що може використовувати ШІ: Зніміть позначку, і жоден ШІ-застосунок цього більше не побачить. Усі ввімкнені = рекомендовано. |
| `ai_max_page` | 200 | Найбільше записів у відповіді (10–1000) |
| `ai_lock_tries` | 10 | Неправильних ключів до блокування (3–100) |
| `ai_lock_seconds` | 60 | Час блокування в секундах (10–3600) |
| `ai_plugin_link` | вимк. | Розширення/плагін Claude саме знаходить адресу й ключ (файл лише для вашого облікового запису) |

## Командний рядок і режим сервера (3.9.8)
| Ключ | Типово | Значення |
|---|---|---|
| `cli_enabled` | увімк. | Це вікно відповідає командному рядку (рекомендовано) |
| `cli_achievements` | увімк. | Команди можуть запускати відкриття досягнень (щоразу лише з --yes) |
| `server_start` | `playtime` | Режим сервера запускає `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Скільки хвилин чекати на Steam і вхід під час запуску (0 = безкінечно) |
| `server_check_seconds` | 60 | Секунд між перевірками, що Steam ще працює (0 = ніколи) |
| `server_status_minutes` | 30 | Хвилин між рядками стану в журналі (0 = ніколи) |
| `server_exit_when_done` | вимк. | Завершувати режим сервера, коли робити більше нічого |
| `server_remote` | увімк. | Режим сервера обслуговує і пульт у телефоні (якщо його ввімкнено) |
| `server_ai` | увімк. | Режим сервера обслуговує і ШІ-асистентів (якщо їх увімкнено) |

## Кеші
| Ключ | Типово | Значення |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = лише пам'ять, заново після кожного запуску (3.7.4) |
| `cache_refresh` | `{}` | правило оновлення для кожного кешу: `auto`, `never` або кожні N `minutes`/`hours`/`days`, коли готовий; нижня межа 60 хв (каталог, перевірка профілю, Free Packages) або 15 хв (3.7.4) |
| `catalog_prices` | `false` | зберігати поточну й історично найнижчу ціну кожного платного застосунку каталогу, не частіше разу на день (3.7.4) |
| `profile_scan_scope` | `catalog` | які ігри охоплює перевірка профілю Steam: `library` = лише твоя бібліотека, `catalog` = спершу бібліотека, потім решта каталогу Steam (рекомендовано); відповіді лишаються свіжими щонайменше 7 днів, хай що каже `cache_refresh` (3.8.9) |
| `profile_page_delay` | `2.0` | секунди між двома сторінками крамниці під час перевірки профілю Steam, 1–60 (3.8.9) |

## Розклади айдлу
| Ключ | Типово | Значення |
|---|---|---|
| `schedule_enabled` | `false` | розклади увімк./вимк. (3.8.1) |
| `schedule_rules` | `[]` | до 50 правил: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = понеділок), `start`/`end` (`HH:MM`, кінець раніше початку = через північ, однакові = весь день), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`РРРР-ММ-ДД[ ГГ:ХХ]`), `max_parallel` (0 = без змін) |
| `schedule_modes` | `{}` | по функціях: `outside` (`pause`, `stop`, `ignore`) і `auto_start` |
| `schedule_log` | `true` | писати кожне перемикання в журнал |
| `schedule_apply_parallel` | `true` | правила можуть зменшувати кількість ігор одночасно |

## Журнал
| Ключ | Типово | Значення |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | ділити журнал при цьому розмірі, 0 = ніколи |
| `log_keep_files` | 3 | зберігати старих частин, 0 = усі |

## Редактор статистики й досягнень (3.8.0)
| Ключ | Типово | Значення |
|---|---|---|
| `stats_editor_enabled` | `true` | пропонувати редактор статистики (правий клік → *Редагувати статистику*) |
| `stats_confirm` | `always` | питати перед збереженням: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | дотримуватися мін./макс. гри |
| `stats_respect_increment_only` | `true` | дотримуватися «може лише зростати» (`false` = лише попереджати) |
| `stats_respect_max_change` | `true` | попереджати про стрибки, більші, ніж гра дозволяє за збереження |
| `stats_edit_protected` | `false` | однаково змінювати захищену статистику |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | показувати захищену статистику / середні |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | попереджати від зміни на стільки відсотків / на цю величину, 0 = ніколи |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | копія перед збереженням / копій на гру, 0 = усі |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | показувати *Скинути все* / скидати й досягнення |
| `stats_save_wait_seconds` | 5 | секунди очікування, доки Steam збереже |
| `stats_float_decimals` | 2 | показані знаки після коми |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | питати перед розблокуванням/блокуванням / завантажувати глобальні відсотки |
| `achv_default_filter` | `all` | фільтр при відкритті: `all` / `unlocked` / `locked` |
| `achv_allow_protected` | `false` | однаково змінювати захищені досягнення |
