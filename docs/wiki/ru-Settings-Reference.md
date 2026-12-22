# Справочник настроек

Все настройки хранятся в `config.json` в папке данных и общие для обеих программ. Имя в `code` – это ключ в файле.

На широком экране страница настроек показывает группы максимум в трёх колонках: Python/Tkinter примерно от 2100 px ширины окна (две от 1300 px), Flutter/Dart примерно от 1900 px ширины страницы (две от 1150 px). Узкие окна остаются в одну колонку.

## Общее
| Ключ | По умолчанию | Значение |
|---|---|---|
| `api_key` | пусто | ключ Steam Web API (необязательно, 32 символа) |
| `steam_id` | авто | ваш 17-значный SteamID64 |
| `language` | авто | язык программы: пусто = язык системы (иначе английский) или один из `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi`; с 3.8.6 Flutter тоже знает все 17 и переключается сразу; действует после перезапуска (3.8.3, Flutter 3.8.6) |
| `language_fallback` | `en` | Flutter (3.8.6): ещё не переведённые тексты показываются на `en` (рекомендуется) или `de` (немецкий оригинал) |
| `text_direction` | `auto` | Flutter (3.8.6): `auto` = арабский справа налево (рекомендуется), `ltr` = всегда слева направо, `rtl` = всегда справа налево |
| `number_format` | `auto` | Flutter (3.8.6): `auto` = как в языке (рекомендуется), `comma` = 1.234,5, `point` = 1,234.5 |
| `store_language` | `auto` | Flutter (3.8.6): данные магазина Steam (жанры, названия) на языке приложения (`auto`, рекомендуется) или всегда `english`; хинди всегда получает английский |
| `steam_path` | авто | папка Steam |
| `steam_library` | `steamclient` | `steamclient` = собственная `steamclient64.dll` от Steam (рекомендуется); `game` = отладка: `steam_api64.dll` какой-нибудь игры, иначе библиотека Steam. Старое `auto` становится `steamclient` |
| `check_updates` | вкл | искать новый релиз при запуске |
| `update_auto_download` | вкл | скачивать обновление в фоне; ⟳ Update now ставит его за секунды (3.6.8) |
| `update_unfinished` | `previous` | Если новейшая версия ещё собирается: `previous` = Взять последнюю готовую (рекомендуется), `wait` = Ждать новейшую версию, `early` = Взять, как только появится файл для этого ПК (4.1.4) |
| `update_check_hours` / `update_pending_minutes` | 6 / 15 | Искать обновления каждые (часы) / Пока версия собирается, проверять каждые (минуты) (4.1.4) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | Язык списка изменений ("" = Как в программе) / Список изменений: показывать также другую программу и приложение для телефона / Список изменений: показывать также строки о новых тестах (4.1.4) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | Запущенная вами программа установки может обновить работающую программу: игры продолжают работать, программа перезапустится сама. Выключено: программа установки спрашивает и сначала закрывает программу, как раньше. Игры тогда останавливаются. / Ждать программу установки не дольше (минуты), 1–60 (4.1.6) |
| `autostart` | выкл | запускать вместе с ПК (одна запись автозагрузки на версию) |
| `autostart_resume` | вкл | после перезагрузки продолжать запущенные режимы |
| `autostart_minimized` | вкл | запускать свёрнутым при автозапуске |
| `autostart_delay` | 60 | секунды ожидания после входа перед продолжением (0–900); также ждёт Steam |
| `close_action` | спрашивать | что делает X окна: `ask` (спрашивать), `tray` (работать дальше у часов) или `quit` (выйти) |
| `minimize_to_tray` | выкл. | кнопка «Свернуть» тоже прячет окно у часов |
| `remember_window` | вкл. | открывать на том же мониторе, в том же месте и размере, развёрнутым/на весь экран, как в прошлый раз |
| `ui_window` | `qt` | Python (4.0.1): какое окно открывается, `qt` (новое, рекомендуется) или `classic` |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (4.0.1): оформление, свои цвета и бегущий свет (место, вид, цвета, скорость, ширина …) |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (4.0.1): плавная прокрутка, остановка на целых строках, строк за щелчок колеса, высота строки, размер текста |
| `qt_scroll_style` / `qt_row_cache` | `direct` / вкл | Python: Характер скольжения: `direct` = Сразу начинает, мягко останавливается (рекомендуется), `soft` = Мягко начинает и останавливается / Держать нарисованные строки наготове (плавнее прокрутка, рекомендуется) (4.1.5) |
| `test_appid` | 480 | игра для кнопки теста |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | вкл / выкл / выкл | Спрашивать перед переходом / Показывать имена для входа / Разрешить и аккаунты без запомненного входа (Steam спросит пароль) |
| `account_after` | `none` (`same`, `last`) | Аккаунты Steam – После перехода: `none` = Ничего не запускать, `same` = Продолжить то, что работало, `last` = Запустить то, что последним работало на этом аккаунте |
| `account_parts` | `lists, free, targets, library` | Отдельно для каждого аккаунта: `lists` = Завершённые игры, `free` = История Free Packages, `targets` = Настройки времени игры и достижений, `library` = Исключения и фильтры библиотеки |
| `account_start_steam` / `account_silent` / `account_go_online` | вкл / вкл / вкл | Затем снова запустить Steam / Запускать Steam свёрнутым / Отключать автономный режим Steam для аккаунта |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | выкл / 60 / 120 / 10 | Принудительно завершить Steam, если он не закрывается (облачные сохранения могут быть неполными) / Сколько секунд ждать закрытия Steam / Сколько секунд ждать входа / Сколько копий хранить (0 = все) |
| `shots_show` | `all` | Скриншоты: `all` = Все изображения, `local` = Только незагруженные, `uploaded` = Только загруженные, `unlisted` = Только те, которых нет в списке Steam |
| `shots_sort` | `newest` | Скриншоты – Порядок: `newest` = Сначала новые, `oldest` = Сначала старые, `largest` = Сначала большие, `smallest` = Сначала маленькие |
| `shots_double` / `workshop_double` | `open` / `web` | Двойной щелчок: `open` = Открыть, `folder` = Открыть папку, `steam` = Менеджер скриншотов Steam / `web` = Страница Мастерской, `steam` = Открыть в Steam, `folder` = Открыть папку |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / вкл / выкл | Ширина превью в пикселях / Читать при открытии страницы / Показывать все аккаунты Steam на этом ПК |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / вкл / вкл | Экспорт: `zip` = Один файл ZIP, `folder` = Папка / Называть файлы по игре и дате / Отдельная папка для каждой игры |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Добавление изображений: `file` = Использовать дату файла, `now` = Использовать сегодняшнюю дату / Качество JPG в процентах / Длинная сторона в пикселях (0 = сколько позволяет Steam) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Папка резервных копий / Сколько копий хранить (0 = все) |
| `workshop_show` / `workshop_titles` | `all` / вкл | Мастерская: `all` = Все предметы, `outdated` = Только ждущие обновления, `problems` = Только с проблемой, `orphan` = Только неустановленные игры / Спрашивать у Steam названия и новейшие версии |
| `event_mode` | `remind` (`off`, `auto`) | События Steam – Что приложению разрешено: `off` = Ничего, `remind` = Только напоминать (ничего не меняет в Steam), `auto` = Самому проходить список и забирать бесплатные предметы |
| `event_queue_type` | `new` (`soon`, `releases`) | События Steam – Какой список: `new` = Новое для вас, `soon` = Скоро выйдет, `releases` = Все новинки |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | вкл / выкл / вкл / вкл / вкл | События Steam – Проходить список рекомендаций, когда распродажа что-то за это даёт / И без распродажи (ничего не даёт) / Забирать бесплатный стикер дня, если он есть в распродаже / Сообщение на этом ПК / Сообщение на телефоне |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | События Steam – Часов между проверками [1–48] / Не раньше этого часа (0–23) [0–23] / Не больше списков в день [1–10] / Пауза на игру в секундах [1–60] / Объявлять за столько дней (0 = только в начале) [0–14] / Предупреждать за столько дней до конца (0 = никогда) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | События Steam – Сообщать о: `sale` = Начало большой распродажи, `open` = Предметы, которые сегодня ещё не получены, `ending` = Конец распродажи с неполученными предметами, `awards` = Steam Awards, `nextfest` = Next Fest с бесплатными демоверсиями, `fest` = Тематические фестивали |

## Библиотека
| Ключ | По умолчанию | Значение |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_extra` | вкл | что считается библиотекой |
| `extra_appids` | пусто | AppID, добавленные вручную |
| `excluded` | игры с античитом | никогда не запускаются |
| `auto_refresh_minutes` | 3 | перезагружать библиотеку во время работы, 0 = выкл |
| `watch_for_new_games` | вкл | режим ожидания вместо завершения |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | вкл / вкл / вкл | Картинки игр – Показывать картинки в списке библиотеки / Искать картинки новых игр в Steam / Заполнять пробелы из SteamGridDB (4.1.1) |
| `sgdb_key` | пусто | Ключ SteamGridDB. Бесплатно: войдите там через Steam и скопируйте ключ со страницы API. Он хранится в зашифрованном виде. |
| `pic_sgdb_style` | `any` | Стиль картинок SteamGridDB: `any` = С лучшей оценкой, любой стиль, `alternate` = Другой арт, `blurred` = Размытый фон, `white_logo` = Белый логотип, `material` = Плоский и простой, `no_logo` = Без логотипа |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | выкл. / выкл. | Разрешить шуточные картинки / Разрешить картинки с пометкой 18+ |
| `pic_retry_days` | 14 | Искать недостающие картинки снова через (дней), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | вкл / вкл / 64 | Python: После запуска загружать все сохранённые картинки в память (рекомендуется) / В фоне загружать из Steam недостающие картинки всей библиотеки (рекомендуется) / Память для картинок (МБ, рекомендуется 64), 16–1024 (4.1.5) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | вкл / вкл / вкл / вкл / вкл | Семья Steam (одолженные игры) (4.1.2) – Читать семью Steam / Семья (одолженные) / Показывать и доступные игры, в которые я никогда не играл / Показывать столбец «Владелец» в библиотеке / Читать, кто, во что и когда играл |
| `family_idle` / `family_achievements` | выкл / выкл | Запускать одолженные игры (время игры) / Открывать достижения в одолженных играх |
| `family_quiet_days` | 14 | Не трогать игру, если другие играли в неё за последние … дней (0 = выкл.) [0–365] |
| `family_min_copies` | 1 | Только игры, которых у семьи не меньше … экземпляров [1–6] |
| `family_max_parallel` | 0 | Одолженных игр одновременно (0 = без отдельного предела) [0–32] |
| `family_guard_own_days` | 0 | Не трогать и мои общие игры, если другие играли в них за последние … дней (0 = выкл.) [0–365] |
| `family_skip_members` | пусто | Никогда не запускать игры этих людей (Имена или SteamID64 через запятую) |
| `family_refresh_hours` | 24 | Спрашивать Steam снова через … часов [1–720] |

## Игровое время
| Ключ | По умолчанию | Значение |
|---|---|---|
| `skip_above_hours` | 100 | целевое время, 0 = без цели |
| `hours_per_game` | 12 | верхний предел за проход, 0 = нет |
| `max_parallel` | 30 | игр одновременно (1–32) |
| `slot_share` | выкл | Использовать свободные места достижений для времени игры |
| `slot_share_total` | 32 | Места для обоих режимов вместе (1–32) |
| `slot_share_pick` | `most_left` | Какая игра уступает место: `most_left` = Дальше всех от цели / `least_left` = Ближе всех к цели / `newest` = Запущена последней / `longest_run` = Работает дольше всех |
| `slot_share_same_game` | вкл | Если ожидающая игра сама сейчас запущена, она использует своё место |
| `slot_share_resume` | `first` | Приостановленные игры продолжаются: `first` = первыми, раньше всех остальных / `queue` = в обычном порядке |
| `slot_share_batch` | 1 | Уступать место, когда ждёт столько игр |
| `slot_share_wait_minutes` | 60 | … или после стольких минут ожидания (0 = никогда) |
| `slot_share_keep_minutes` | 5 | Не приостанавливать игры, которые закончатся через (минут) |
| `slot_share_min_run_minutes` | 0 | Каждая игра работает не менее (минут) |
| `slot_share_return_seconds` | 30 | Вернуть место через (секунд) |
| `slot_share_slow_minutes` | 30 | Открытие считается медленным от (минут на игру) |
| `slot_share_slow_max` | 0 | Медленных открытий одновременно (0 = без отдельного предела) |
| `playtime_order` | `least_left` | порядок |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / пусто | цель «цена за час» |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | время прохождения как цель (4.0.7) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | доступ к IGDB, столбец библиотеки, дней до нового запроса к IGDB (4.0.7) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | вкл / 14 / 2.0 | защита возврата |
| `licence_check` / `licence_retry_days` | вкл / 7 | Пропускать игры без лицензии / Снова спросить Steam через (дней) [1–365] (4.1.8) |
| `pause_when_playing` / `pause_ignore` | вкл / пусто | пауза, пока вы играете |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | вкл / `pause` (`notify`) / `playtime, achievements, cards` | Игра на другом устройстве |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | Секунд между проверками / Минут ожидания после окончания игры / Продолжить через столько минут без ответа (0 = ждать дальше) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | вкл / вкл / выкл / пусто | Спрашивать мои устройства в сети Steam (вход в Steam) / Спрашивать профиль Steam (ключ Web API) / Учитывать и игры не из Steam (только список устройств) / Устройства, которые не учитываются |

## Достижения
| Ключ | По умолчанию | Значение |
|---|---|---|
| `achievements_max_parallel` | 1 | игр одновременно |
| `achievements_max` | 0 | максимум на игру, 0 = все |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | пауза между достижениями |
| `achievements_natural` | выкл | сначала частые |
| `ach_pace_mode` | `manual` | Порядок и паузы: `manual` = Вручную (своя пауза в секундах) / `global` = По мировому проценту получения / `friend` = Как в открытом профиле друга |
| `ach_pace_basis` | `game` | Время задаётся как `game` = часы на игру / `achievement` = минут на достижение в среднем |
| `ach_pace_hours` | 10 | Часов на все достижения игры |
| `ach_pace_minutes` | 15 | Минут на достижение (в среднем) |
| `ach_pace_even_share` | 25 | Доля времени, распределённая поровну (%) |
| `ach_pace_jitter` | 30 | Случайное отклонение каждой паузы (± %) |
| `ach_pace_min_gap_seconds` | 20 | Самая короткая пауза (секунды) |
| `ach_pace_max_gap_minutes` | 180 | Самая длинная пауза (минуты, 0 = без ограничения) |
| `ach_pace_first_delay_minutes` | 5 | Ожидание перед первым достижением (минуты) |
| `ach_pace_friend` | – | Друг (SteamID64, ссылка на профиль или имя в ссылке) |
| `ach_pace_friend_speed` | 1 | Скорость (2 = вдвое быстрее друга) |
| `ach_pace_missing` | `global` | Достижения, которых нет у друга: `global` = открыть потом по мировому проценту / `skip` = оставить закрытыми |
| `ach_pace_fallback` | `global` | Если в профиле нет данных об игре: `global` = использовать мировой процент / `skip` = не трогать игру |
| `ach_fast_*` | `effort`, 0, 0, 0 … | Самые быстрые 100 %: порядок (`effort`, `rarest`, `open`, `progress`, `hours`), максимум оставшихся достижений, наименьший процент, наименьший прогресс, какие игры пропускать, вес редких |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | Как долго действуют мировые проценты, сколько игр читать одновременно, пауза между запросами |
| `ach_guide_*` | `steam` | Поиск руководств: сайт (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), свой адрес, дополнительные слова, точная фраза, порядок в Steam |
| `ach_chart_*` | 90, `day`, `auto` | Диаграмма: период в днях (0 = всё), столбец на `day`/`week`/`month`/`year`, источник, логарифмическая шкала, нарастающий итог |
| `ach_count_library` | вкл. | считать все достижения библиотеки |
| `ach_count_steam` | вкл. | считать как профиль Steam (3.5.2) |
| `catalog_cache` | выкл. | кэшировать ответы для каждого приложения Steam, а не только вашей библиотеки (3.6.2) |
| `cache_dir` | пусто | отдельная папка для всех кэшей; пусто = `<папка данных>\cache` (3.6.2) |
| `achievements_order` | `progress` | порядок |

## Free Packages
| Ключ | По умолчанию | Значение |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | вкл/выкл/вкл/вкл/выкл/выкл | типы |
| `free_only_achievements` / `free_only_trading_cards` | вкл / выкл | возможности |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | вкл | проверки перед получением |
| `free_only_wishlist` / `free_only_promos` | выкл | сузить выбор |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | вкл / вкл / вкл / выкл | Окно 🔄 Перезагрузка: что удаляется (последний выбор запоминается) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | лимит активаций Steam |
| `free_max_item_rejections` | 3 | автопропуск после N отказов, 0 = никогда |
| `free_request_delay` | 1.5 | секунд между запросами |
| `free_include_playtests` / `free_playtest_request` | выкл / выкл | плейтесты как тип; запрашивать доступ к закрытым |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / выкл / вкл | минимальная оценка в %, минимальное число обзоров, оставлять игры без обзоров, учитывать оценку основной игры |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / any | ID меток Steam: нужные / ненужные; `any` (одна) или `all` (все) |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / any / выкл / вкл | номера языков Steam; `any` или `all`, только с полной озвучкой, оставлять игры без данных |
| `free_pause_when_playing` / `free_pause_resume_minutes` | вкл / 0 | пауза получения, пока вы играете; дополнительные минуты после закрытия игры |
| `free_watch_hours` / `free_watch_claim` | 0 / вкл | наблюдатель |
| `pipeline_loop` | вкл | непрерывный цикл: следующие пакеты после ожидания (остальные шаги конвейера удалены в 3.4.8) |

## Инструменты
| Ключ | По умолчанию | Значение |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | коллекционные карточки |
| `cards_order` | fewest_drops | Порядок: `fewest_drops` сначала с наименьшим остатком карточек, `most_drops` сначала с наибольшим остатком карточек, `least_played` сначала наименее сыгранные, `most_played` сначала наиболее сыгранные, `name` по названию, `appid` по AppID, `random` случайно (4.0.4) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Разогрев: сначала запускать вместе игры, где меньше этого числа часов (0 = выкл.) / Игр одновременно во время разогрева (4.0.4) |
| `market_sell_enabled` | off | Разрешить продажу (всегда с предпросмотром и вопросом) (4.0.4) |
| `market_strategy` | lowest | Правило цены: `lowest` как самое дешёвое предложение, `undercut` чуть ниже самого дешёвого предложения, `median` медиана последних продаж, `higher` большее из предложения и медианы (4.0.4) |
| `market_undercut` | 1 | Снизить на (сотые) (4.0.4) |
| `market_adjust_percent` | 0 | Повысить или понизить цену (%) (4.0.4) |
| `market_min_price` | 0.05 | Минимальная цена для покупателя (4.0.4) |
| `market_review_above` | 2 | Выше этой цены только по одному (0 = выкл.) (4.0.4) |
| `market_keep_copies` | 1 | Сколько экземпляров каждого предмета оставлять (4.0.4) |
| `market_keep_foil` | on | Никогда не продавать металлические карточки (4.0.4) |
| `market_kinds` | card | «Предложить» выбирает: `card` Карточка, `foil` Металлическая карточка, `booster` Набор карточек, `background` Фон, `emoticon` Смайлик, `gems` Самоцветы, `other` Другое (4.0.4) |
| `market_exclude` | "" | Никогда не продавать предметы этих игр (AppID) (4.0.4) |
| `market_daily_items` | 50 | Не больше штук в день (0 = без ограничения) (4.0.4) |
| `market_daily_value` | 0 | Не больше суммы в день (0 = без ограничения) (4.0.4) |
| `market_price_pause` | 4 | Пауза между ценами (секунды) (4.0.4) |
| `market_sell_pause` | 5 | Пауза между продажами (секунды) (4.0.4) |
| `market_backoff_minutes` | 5 | Ожидание после «слишком много запросов» (минуты) (4.0.4) |
| `market_price_hours` | 12 | Использовать цену в течение (часов) (4.0.4) |
| `market_currency` | 3 | Валюта, пока кошелёк неизвестен (4.0.4) |
| `market_destroy_enabled` | off | Разрешить самоцветы и значки (необратимо) (4.0.4) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / авто | сигнал скидки |
| `savegame_dir` / `savegame_keep` | папка данных / 10 | сохранения |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | savegames (Ludusavi, 3.8.2) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | редактор сохранений (3.8.4) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 Сохранения (3.9.0) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Сохранения понятным языком, меню читов и моды (4.0.0) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | порядок в коллекциях |
| `collections_auto_rules` | [] | свои автоправила для коллекций (3.9.6) |
| `collections_min_size` | 2 | наименьшая коллекция встроенных правил (3.9.6) |
| `cleanup_steam_leftovers` | вкл | остатки Steam |

## Пульт с телефона
| Ключ | По умолчанию | Значение |
|---|---|---|
| `remote_enabled` | выкл | вкл/выкл |
| `remote_port` | 8765 | порт |
| `remote_tls` | вкл | шифрование |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | обновление сертификата |

## ИИ-ассистенты (MCP)
| Ключ | По умолчанию | Значение |
|---|---|---|
| `ai_enabled` | выкл | ИИ-ассистенты вкл./выкл. |
| `ai_control` | выкл | разрешить управление (выкл. = только чтение) |
| `ai_port` | 8766 | порт (только 127.0.0.1) |
| `ai_key` | – | ключ интерфейса |
| `ai_blocked_tools` | `[]` | Что можно использовать ИИ: Снимите галочку, и ни одно ИИ-приложение этого больше не увидит. Все включены = рекомендуется. |
| `ai_max_page` | 200 | Максимум записей в ответе (10–1000) |
| `ai_lock_tries` | 10 | Неверных ключей до блокировки (3–100) |
| `ai_lock_seconds` | 60 | Время блокировки в секундах (10–3600) |
| `ai_plugin_link` | выкл | Расширение/плагин Claude само находит адрес и ключ (файл только для вашей учётной записи) |

## Командная строка и режим сервера (3.9.8)
| Ключ | По умолчанию | Значение |
|---|---|---|
| `cli_enabled` | вкл | Это окно отвечает командной строке (рекомендуется) |
| `cli_achievements` | вкл | Команды могут запускать открытие достижений (каждый раз только с --yes) |
| `server_start` | `playtime` | Режим сервера запускает `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Сколько минут ждать Steam и вход при запуске (0 = бесконечно) |
| `server_check_seconds` | 60 | Секунд между проверками, что Steam ещё работает (0 = никогда) |
| `server_status_minutes` | 30 | Минут между строками состояния в журнале (0 = никогда) |
| `server_exit_when_done` | выкл | Завершать режим сервера, когда делать больше нечего |
| `server_remote` | вкл | Режим сервера обслуживает и пульт в телефоне (если он включён) |
| `server_ai` | вкл | Режим сервера обслуживает и ИИ-ассистентов (если они включены) |

## Кэши
| Ключ | По умолчанию | Значение |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = только память, заново после каждого запуска (3.7.4) |
| `cache_refresh` | `{}` | правило обновления для каждого кэша: `auto`, `never` или каждые N `minutes`/`hours`/`days`, когда готов; нижняя граница 60 мин (каталог, проверка профиля, Free Packages) или 15 мин (3.7.4) |
| `catalog_prices` | `false` | хранить текущую и исторически минимальную цену каждого платного приложения каталога, не чаще раза в день (3.7.4) |
| `profile_scan_scope` | `catalog` | какие игры охватывает проверка профиля Steam: `library` = только твоя библиотека, `catalog` = сначала библиотека, затем остальной каталог Steam (рекомендуется); ответы остаются свежими не меньше 7 дней, что бы ни говорил `cache_refresh` (3.8.9) |
| `profile_page_delay` | `2.0` | секунды между двумя страницами магазина при проверке профиля Steam, 1–60 (3.8.9) |

## Расписания айдла
| Ключ | По умолчанию | Значение |
|---|---|---|
| `schedule_enabled` | `false` | расписания вкл./выкл. (3.8.1) |
| `schedule_rules` | `[]` | до 50 правил: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = понедельник), `start`/`end` (`HH:MM`, конец раньше начала = через полночь, равны = весь день), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`ГГГГ-ММ-ДД[ ЧЧ:ММ]`), `max_parallel` (0 = без изменений) |
| `schedule_modes` | `{}` | по функциям: `outside` (`pause`, `stop`, `ignore`) и `auto_start` |
| `schedule_log` | `true` | писать каждое переключение в журнал |
| `schedule_apply_parallel` | `true` | правила могут уменьшать число игр одновременно |

## Журнал
| Ключ | По умолчанию | Значение |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | делить журнал при этом размере, 0 = никогда |
| `log_keep_files` | 3 | хранить старых частей, 0 = все |

## Редактор статистики и достижений (3.8.0)
| Ключ | По умолчанию | Значение |
|---|---|---|
| `stats_editor_enabled` | `true` | предлагать редактор статистики (правый клик → *Редактировать статистику*) |
| `stats_confirm` | `always` | спрашивать перед сохранением: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | соблюдать мин./макс. игры |
| `stats_respect_increment_only` | `true` | соблюдать «может только расти» (`false` = только предупреждать) |
| `stats_respect_max_change` | `true` | предупреждать о скачках больше, чем игра допускает за сохранение |
| `stats_edit_protected` | `false` | всё равно менять защищённую статистику |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | показывать защищённую статистику / средние |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | предупреждать от изменения на столько процентов / на эту величину, 0 = никогда |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | копия перед сохранением / копий на игру, 0 = все |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | показывать *Сбросить всё* / сбрасывать и достижения |
| `stats_save_wait_seconds` | 5 | секунды ожидания, пока Steam сохранит |
| `stats_float_decimals` | 2 | отображаемые знаки после запятой |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | спрашивать перед разблокировкой/блокировкой / загружать глобальные проценты |
| `achv_default_filter` | `all` | фильтр при открытии: `all` / `unlocked` / `locked` |
| `achv_allow_protected` | `false` | всё равно менять защищённые достижения |
