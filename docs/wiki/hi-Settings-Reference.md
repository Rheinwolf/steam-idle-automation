# सेटिंग्स संदर्भ

सारी सेटिंग्स डेटा फ़ोल्डर में `config.json` में रखी जाती हैं। `code` में लिखा नाम फ़ाइल की कुंजी है।

चौड़ी स्क्रीन पर सेटिंग्स पेज अपने समूह अधिकतम तीन कॉलम में दिखाता है: Python लगभग 2100 px विंडो-चौड़ाई से (1300 px से दो)। संकरी विंडो एक कॉलम में रहती हैं।

## सामान्य
| कुंजी | डिफ़ॉल्ट | अर्थ |
|---|---|---|
| `api_key` | ख़ाली | Steam Web API कुंजी (वैकल्पिक, 32 अक्षर) |
| `steam_id` | ऑटो | आपका 17 अंकों का SteamID64 |
| `language` | ऑटो | प्रोग्राम की भाषा: खाली = सिस्टम भाषा (वरना अंग्रेज़ी), या `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` में से एक; पुनः आरंभ के बाद लागू (3.8.3) |
| `steam_path` | ऑटो | Steam फ़ोल्डर |
| `steam_library` | `steamclient` | `steamclient` = Steam की अपनी `steamclient64.dll` (सुझाया गया); `game` = डिबग: किसी गेम की `steam_api64.dll`, नहीं तो Steam की अपनी। पुराना `auto` अब `steamclient` बन जाता है |
| `check_updates` | चालू | `update_mode` = `off`: फिर भी नए वर्ज़न खोजें और सिर्फ़ मुझे बताएँ |
| `update_mode` | `load` | स्वचालित अपडेट: `off` = बंद, `load` = केवल डाउनलोड करें और अपडेट तैयार होने पर बताएँ (अनुशंसित), `auto` = अपने आप इंस्टॉल करें, चल रहे गेम चलते रहें (4.2.0) |
| `update_check_start` / `update_check_plan` | true / `every` | प्रोग्राम शुरू होने पर अपडेट खोजें / चलते समय अपडेट खोजें: `every` = तय अंतराल पर बार-बार (अनुशंसित), `push` = नया संस्करण आते ही (पुश) (4.2.0, 4.2.8) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | कितनी देर में खोजें (1–999) / इकाई: `minutes` = मिनट, `hours` = घंटे, `days` = दिन, `weeks` = हफ़्ते, `months` = महीने (30 दिन) (4.2.0) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | पुश: सुरक्षा के लिए फिर भी इतने समय में खोजें (घंटे) / पुश: संदेश के बाद यादृच्छिक प्रतीक्षा, अधिकतम (सेकंड) (4.2.8) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | सही समय: `unused` = जब मैं कुछ देर से यह प्रोग्राम इस्तेमाल नहीं कर रहा हूँ (अनुशंसित), `away` = जब PC पर कोई न हो (न माउस, न कीबोर्ड), `no_games` = जब यहाँ कोई गेम न चल रहा हो, `start` = केवल प्रोग्राम शुरू होने के तुरंत बाद, `now` = डाउनलोड होते ही तुरंत / इतनी देर बिना इस्तेमाल के रुकें (मिनट) (4.2.0) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | केवल दिन के तय घंटों में इंस्टॉल करें / से (घंटा, 0 से 23) / तक (घंटा, 0 से 23) (4.2.0) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | इतने पहले बताएँ (सेकंड, 0 = बिल्कुल नहीं) / “बाद में” का मतलब: इतने घंटे बाद फिर / बाद में बताएँ कि क्या इंस्टॉल हुआ (4.2.0) |
| `qt_update_note` | `system` | अपडेट सूचनाएँ दिखाएँ: `system` = Windows सूचना के रूप में, `window` = प्रोग्राम विंडो में, `both` = दोनों. अगर Windows सूचना नहीं दिखाता (बंद, फ़ोकस सत्र), तो वह विंडो में दिखेगी। (4.7.3) |
| `qt_title_update` / `qt_title_log` | true / true | टाइटल बार में अपडेट बटन / टाइटल बार में बदलाव सूची बटन (4.7.3) |
| `qt_title_click` | `now` | “v… पर अपडेट करें” पर क्लिक: `now` = तुरंत अपडेट करता है, `window` = पहले दिखाता है कि नया क्या है (4.7.3) |
| `qt_update_card` | true | अपडेट के दौरान विंडो न होने पर छोटा कार्ड. बताता है कि अपडेट चल रहा है। विंडो छिपी या छोटी की गई हो तो नहीं दिखता। (4.7.3) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | केवल वे संस्करण इंस्टॉल करें जिन्हें आए कम से कम इतने घंटे हो गए हों / दो स्वचालित अपडेट के बीच कम से कम इतने घंटे का अंतर रखें (4.2.0) |
| `update_unfinished` | `previous` | जब सबसे नया संस्करण अभी बन रहा हो: `previous` = सबसे नया तैयार संस्करण लें (अनुशंसित), `wait` = सबसे नए संस्करण का इंतज़ार करें, `early` = इस PC की फ़ाइल आते ही लें (4.1.4) |
| `update_pending_minutes` | 15 | संस्करण बनते समय कितने मिनट में दोबारा देखें (4.1.4) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | बदलाव सूची की भाषा ("" = प्रोग्राम जैसी) / बदलाव सूची: फ़ोन ऐप भी दिखाएँ / बदलाव सूची: नए टेस्ट वाली पंक्तियाँ भी दिखाएँ (4.1.4) |
| `update_back_updates` | "stay" | वापसी के बाद स्वचालित अपडेट: `stay` = बंद, पर नए संस्करण की सूचना दें / `quiet` = बंद, नए संस्करण भी न खोजें / `keep` = जैसे हैं वैसे रखें (तुरंत फिर नया संस्करण ला सकता है) (4.6.3) |
| `update_back_backup` / `update_back_keep` | true / 5 | वापसी से पहले सेटिंग्स और सूचियों की प्रति बनाएँ / इनमें से कितनी प्रतियाँ रखें, 1–50 (4.6.3) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | आपका खुद चलाया हुआ Setup चलते प्रोग्राम को अपडेट कर सकता है: गेम चलते रहते हैं, प्रोग्राम अपने आप फिर शुरू होता है. बंद: Setup पहले की तरह पूछता है और पहले प्रोग्राम बंद करता है। तब गेम रुक जाते हैं। / Setup का अधिकतम इंतज़ार (मिनट), 1–60 (4.1.6) |
| `autostart` | बंद | PC के साथ शुरू करें (हर संस्करण के लिए एक साइन-इन प्रविष्टि) |
| `autostart_resume` | चालू | रीस्टार्ट के बाद चल रहे मोड जारी रखें |
| `autostart_minimized` | चालू | PC के साथ शुरू होने पर मिनिमाइज़ करके शुरू करें |
| `autostart_delay` | 60 | साइन-इन के बाद जारी रखने से पहले प्रतीक्षा के सेकंड (0–900); Steam का भी इंतज़ार करता है |
| `start_order` | `staged` | `staged` = पहले विंडो और अवलोकन, बाकी एक-एक करके, `together` = सब कुछ एक साथ (4.4.7) |
| `start_wait_seconds` | `3` | `staged`: अवलोकन आने के बाद प्रतीक्षा, सेकंड में (0–120) |
| `start_pause_seconds` | `2` | `staged`: दो हिस्सों के बीच सेकंड (0–60) |
| `start_limit_seconds` | `90` | `staged`: इतने सेकंड बाद अवलोकन के बिना आगे बढ़ें (10–600) |
| `close_action` | पूछें | विंडो का X क्या करे: `ask` (पूछें), `tray` (घड़ी के पास चलता रहे) या `quit` (बंद करें) |
| `minimize_to_tray` | बंद | मिनिमाइज़ बटन भी विंडो को घड़ी के पास छिपाता है |
| `tray_always` | चालू | प्रोग्राम चलने तक घड़ी के पास आइकन हमेशा दिखाएँ (4.3.0) |
| `remember_window` | चालू | पिछली बार की तरह उसी मॉनिटर, उसी जगह और आकार में, मैक्सिमाइज़/फ़ुलस्क्रीन खोलें |
| `stop_all_buttons` | `both` | विंडो के बटन (4.4.0): `both` = दोनों (अनुशंसित) / `stop` = केवल "सब कुछ रोकें" / `quit` = केवल "सब कुछ रोकें और बंद करें" / `none` = कोई नहीं (घड़ी के पास के मेनू में रहेंगे) |
| `stop_all_hold` | `manual` | इसके बाद अपने आप शुरू होना: `manual` = मेरे कुछ शुरू करने तक रुके रहें (अनुशंसित) / `minutes` = तय समय तक रुके रहें / `none` = तुरंत अनुमति (शेड्यूल फिर शुरू कर सकता है) |
| `stop_all_hold_minutes` | 60 | रुकने के मिनट |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | "सब कुछ रोकें" क्या-क्या रोकता है: `playtime` = खेल का समय / `achievements` = उपलब्धियाँ / `free` = Free Packages / `cards` = ट्रेडिंग कार्ड / `tools` = मार्केट, कुंजियाँ और लाइसेंस सफ़ाई / `events` = इवेंट सहायक / `pictures` = स्टोर की तस्वीरें लोड करना / `scans` = खोजें (कैटलॉग, मुफ़्त सूची, कीमतें, इच्छा-सूची) |
| `stop_all_ask` | `never` | रोकने से पहले पूछें: `never` = कभी नहीं, एक क्लिक काफ़ी है (अनुशंसित) / `running` = केवल जब कुछ चल रहा हो / `always` = हमेशा |
| `stop_quit_ask` | `never` | रोकने और बंद करने से पहले पूछें: `never` = कभी नहीं, एक क्लिक काफ़ी है (अनुशंसित) / `running` = केवल जब कुछ चल रहा हो / `always` = हमेशा |
| `stop_quit_wait_seconds` | 15 | गेम ठीक से बंद होने के लिए सेकंड |
| `stop_quit_resume` | चालू | अगला ऑटोस्टार्ट वही जारी रखता है जो चल रहा था |
| `stop_quit_server` | चालू | पृष्ठभूमि में चल रहा सर्वर मोड भी बंद करें |
| `ui_window` | `qt` | Python (4.0.1 से 4.6.9): कौन-सी विंडो खुलती थी। 4.7.0 से बेअसर, सिर्फ़ Qt विंडो है |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (4.0.1): डिज़ाइन, अपने रंग और घूमती रोशनी (जगह, शैली, रंग, गति, चौड़ाई …) |
| `rgb_sync` (4.5.2) | बंद | Python: पीसी की रोशनी को ऐप के साथ मिलाएँ. प्रायोगिक: असली RGB डिवाइस के साथ अभी जाँचा नहीं गया। आपके यहाँ चले या न चले, कृपया GitHub issue में हमें बताएँ। |
| `rgb_source` | `auto` | कनेक्शन: `auto` = अपने आप: OpenRGB, नहीं तो Windows, `openrgb` = केवल OpenRGB, `windows` = केवल Windows डायनामिक लाइटिंग |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | OpenRGB सर्वर का पता / OpenRGB सर्वर का पोर्ट |
| `rgb_effect` | `app` | प्रभाव: `app` = विंडो जैसा, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | रंग: `app` = विंडो जैसा, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | रोशनी कैसे फैले: `device` = हर डिवाइस पूरा चक्कर दिखाए, `chain` = एक रोशनी सभी डिवाइस से गुज़रे, `same` = सभी लैंप एक ही रंग में |
| `rgb_when` | `always` | पीसी कब चमके: `always` = हमेशा, `window` = केवल जब यह विंडो सबसे आगे हो, `games` = केवल जब गेम चल रहे हों |
| `rgb_brightness` | 100 | चमक (प्रतिशत), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | प्रति चक्कर सेकंड (0 = विंडो जैसा) / प्रति सेकंड चित्र (30 अनुशंसित) |
| `rgb_reverse` / `rgb_restore` | बंद / चालू | उल्टी दिशा में घूमे / बाद में पुरानी रोशनी लौटाएँ |
| `rgb_skip` | [] | शामिल डिवाइस: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (4.0.1): सहज स्क्रॉल, पूरी पंक्तियों पर रुकना, प्रति व्हील-चरण पंक्तियाँ, पंक्ति की ऊँचाई, टेक्स्ट का आकार |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (4.2.2): सूचियों और पूरी विंडो का ज़ूम प्रतिशत में, नामों वाला मेनू |
| `review_top` | 8 | साल का लेखा-जोखा: काम की सूची में गेम (3–12) (Python, 4.4.1) |
| `review_ach_runs` | चालू | साल का लेखा-जोखा: सिर्फ़ अचीवमेंट अनलॉक करने वाले रन भी गिनें (Python, 4.4.1) |
| `review_names` | चालू | साल का लेखा-जोखा: गेम के नाम दिखाएँ (सहेजे गए चित्रों में भी) (Python, 4.4.1) |
| `review_humor` | चालू | साल का लेखा-जोखा: हल्के मज़ाक वाला सिफ़ारिशी पत्र (Python, 4.4.1) |
| `review_animate` | चालू | साल का लेखा-जोखा: पन्ने और मुहर हिलते हुए दिखें (Python, 4.4.1) |
| `review_remind` | चालू | साल का लेखा-जोखा: नए साल के आसपास याद दिलाएँ (Python, 4.4.1) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / चालू | Python: स्क्रॉल का एहसास: `direct` = तुरंत शुरू, धीरे से रुकता है (अनुशंसित), `soft` = धीरे से शुरू और धीरे से रुकता है / बनी हुई पंक्तियाँ तैयार रखें (और स्मूद स्क्रॉल, अनुशंसित) (4.1.5) |
| `row_numbers` | चालू | Python: गेम सूचियों की पंक्तियों को नंबर दें (केवल स्क्रॉल करते समय सहारा, कुछ क्रमबद्ध नहीं करता) (4.1.9) |
| `test_appid` | 480 | टेस्ट बटन का गेम |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | चालू / बंद / बंद | बदलने से पहले पूछें / लॉगिन नाम दिखाएँ / बिना याद रखे लॉगिन वाले खाते भी चलने दें (Steam तब पासवर्ड पूछेगा) |
| `account_after` | `none` (`same`, `last`) | Steam खाते – बदलने के बाद: `none` = कुछ शुरू न करें, `same` = जो चल रहा था उसे जारी रखें, `last` = उस खाते पर जो आख़िर में चला था उसे शुरू करें |
| `account_parts` | `lists, free, targets, library` | हर खाते के लिए अलग: `lists` = पूरे हुए गेम, `free` = Free Packages का इतिहास, `targets` = खेल-समय और उपलब्धि सेटिंग्स, `library` = अपवाद और लाइब्रेरी फ़िल्टर |
| `account_start_steam` / `account_silent` / `account_go_online` | चालू / चालू / चालू | बाद में Steam फिर शुरू करें / Steam को छोटा करके शुरू करें / खाते के लिए Steam का ऑफ़लाइन मोड बंद करें |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | बंद / 60 / 120 / 10 | Steam बंद न हो तो ज़बरदस्ती समाप्त करें (क्लाउड सेव अधूरे रह सकते हैं) / Steam के बंद होने तक प्रतीक्षा के सेकंड / साइन-इन की प्रतीक्षा के सेकंड / कितने बैकअप रखें (0 = सभी) |
| `shots_show` | `all` | स्क्रीनशॉट: `all` = सभी तस्वीरें, `local` = केवल जो अपलोड नहीं हैं, `uploaded` = केवल अपलोड की हुई, `unlisted` = केवल जो Steam की सूची में नहीं हैं |
| `shots_sort` | `newest` | स्क्रीनशॉट – क्रम: `newest` = सबसे नई पहले, `oldest` = सबसे पुरानी पहले, `largest` = सबसे बड़ी पहले, `smallest` = सबसे छोटी पहले |
| `shots_double` / `workshop_double` | `open` / `web` | डबल-क्लिक: `open` = खोलें, `folder` = फ़ोल्डर खोलें, `steam` = Steam का स्क्रीनशॉट मैनेजर / `web` = वर्कशॉप पेज, `steam` = Steam में खोलें, `folder` = फ़ोल्डर खोलें |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / चालू / बंद | पूर्वावलोकन की चौड़ाई (पिक्सेल) / पेज खुलने पर पढ़ें / इस पीसी के सभी Steam खाते दिखाएँ |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / चालू / चालू | निर्यात: `zip` = एक ZIP फ़ाइल, `folder` = एक फ़ोल्डर / फ़ाइलों के नाम गेम और तारीख के अनुसार रखें / हर गेम का अलग फ़ोल्डर |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | तस्वीरें जोड़ना: `file` = फ़ाइल की तारीख इस्तेमाल करें, `now` = आज की तारीख इस्तेमाल करें / JPG गुणवत्ता (प्रतिशत) / सबसे लंबी भुजा पिक्सेल में (0 = जितना Steam अनुमति दे) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | बैकअप फ़ोल्डर / रखे जाने वाले बैकअप (0 = सभी) |
| `workshop_show` / `workshop_titles` | `all` / चालू | वर्कशॉप: `all` = सभी आइटम, `outdated` = केवल जिनका अपडेट बाकी है, `problems` = केवल जिनमें समस्या है, `orphan` = केवल इंस्टॉल न किए गए गेम / Steam से नाम और नवीनतम संस्करण पूछें |
| `event_mode` | `remind` (`off`, `auto`) | Steam इवेंट – ऐप क्या कर सकता है: `off` = कुछ नहीं, `remind` = सिर्फ़ याद दिलाए (Steam पर कुछ नहीं बदलता), `auto` = खुद कतार देखे और मुफ़्त आइटम ले |
| `event_queue_type` | `new` (`soon`, `releases`) | Steam इवेंट – कौन-सी कतार: `new` = आपके लिए नया, `soon` = जल्द आ रहा है, `releases` = सभी नई रिलीज़ |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | चालू / बंद / चालू / चालू / चालू | Steam इवेंट – जब सेल इसके बदले कुछ दे, तब डिस्कवरी कतार देखें / सेल के बिना भी (कुछ नहीं मिलता) / अगर सेल में हो, तो दिन का मुफ़्त स्टिकर लें / इस PC पर संदेश / फ़ोन पर संदेश |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Steam इवेंट – दो जाँचों के बीच घंटे [1–48] / दिन के इस घंटे से पहले नहीं (0–23) [0–23] / प्रतिदिन अधिकतम कतारें [1–10] / हर गेम पर विराम, सेकंड में [1–60] / इतने दिन पहले बताएँ (0 = सिर्फ़ शुरुआत पर) [0–14] / अंत से इतने दिन पहले चेताएँ (0 = कभी नहीं) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Steam इवेंट – इनके बारे में बताएँ: `sale` = बड़ी सेल की शुरुआत, `open` = आज बाकी आइटम, `ending` = बाकी आइटम वाली सेल का अंत, `awards` = Steam Awards, `nextfest` = मुफ़्त डेमो वाला Next Fest, `fest` = थीम वाले फ़ेस्ट |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | चालू / चालू / चालू | चौकीदार – खेल के समय पर नज़र रखें (अनुशंसित) / Steam समय न जोड़े तो बताएँ / ऐप और Steam के घंटे अलग हों तो बताएँ |
| `tripwire_minutes` | 120 | चौकीदार – चेतावनी से पहले बिना नए समय के मिनट (30–1440, अनुशंसित 120) |
| `tripwire_diff_hours` | 3 | चौकीदार – अनुमत अंतर घंटों में (0.5–100, अनुशंसित 3) |
| `tripwire_check_minutes` | 10 | चौकीदार – हर … मिनट में Steam से पूछें (5–120, अनुशंसित 10) |
| `tripwire_confirm` | 3 | चौकीदार – चेतावनी से पहले लगातार जाँचें (1–20, अनुशंसित 3) |
| `tripwire_repeat_hours` | 24 | चौकीदार – उसी समस्या की याद … घंटे बाद दिलाएँ (0 = कभी नहीं, अनुशंसित 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | चालू / चालू / चालू / चालू | चौकीदार – Steam की सामान्य देरी सीखें और ज़रूरत हो तो ज़्यादा रुकें (अनुशंसित) / फिर ठीक होने पर भी बताएँ / इस PC पर संदेश / फ़ोन पर संदेश |
| `tripwire_action` | `notify` (`restart`) | चौकीदार – जब कुछ गेम को समय न मिले: `notify` = केवल बताएँ (अनुशंसित), `restart` = बताएँ और इन गेम को एक बार फिर शुरू करें |
| `tripwire_ignore` | ख़ाली | चौकीदार – इन गेम को कभी न जाँचें (AppID, अल्पविराम से अलग) |

## लाइब्रेरी
| कुंजी | डिफ़ॉल्ट | अर्थ |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_extra` | चालू | क्या लाइब्रेरी माना जाए |
| `extra_appids` | ख़ाली | हाथ से जोड़े AppID |
| `excluded` | एंटी-चीट गेम | कभी शुरू नहीं होते |
| `auto_refresh_minutes` | 3 | चलते समय लाइब्रेरी फिर से लोड करें, 0 = बंद |
| `watch_for_new_games` | चालू | बंद होने के बजाय स्टैंडबाय |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | चालू / चालू / चालू | गेम की तस्वीरें – लाइब्रेरी सूची में तस्वीरें दिखाएँ / नए गेम की तस्वीर Steam पर खोजें / कमी SteamGridDB से पूरी करें (4.1.1) |
| `sgdb_key` | ख़ाली | SteamGridDB कुंजी. मुफ़्त: वहाँ Steam से साइन इन करें और API पेज से कुंजी कॉपी करें। यह एन्क्रिप्ट करके सहेजी जाती है। |
| `pic_sgdb_style` | `any` | SteamGridDB तस्वीरों की शैली: `any` = सबसे अच्छी रेटिंग, कोई भी शैली, `alternate` = दूसरी आर्टवर्क, `blurred` = धुंधली पृष्ठभूमि, `white_logo` = सफ़ेद लोगो, `material` = सपाट और सादा, `no_logo` = बिना लोगो |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | बंद / बंद | मज़ाकिया तस्वीरों की अनुमति दें / वयस्क चिह्नित तस्वीरों की अनुमति दें |
| `pic_retry_days` | 14 | गायब तस्वीरें फिर खोजें, इतने दिन बाद, 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | चालू / चालू / 256 | Python: शुरू होने के बाद सभी सहेजी गई तस्वीरें मेमोरी में लाएँ (अनुशंसित) / पूरी लाइब्रेरी की छूटी हुई तस्वीरें बैकग्राउंड में Steam से लाएँ (अनुशंसित) / तस्वीरों के लिए मेमोरी (MB, 256 अनुशंसित), 8–8192 (4.1.5, 4.1.7) |
| `pic_store_lists` | चालू | स्टोर खोज और Free Packages में भी तस्वीरें दिखाएँ (4.1.7) |
| `spic_on` / `spic_paused` | बंद / बंद | पूरे Steam स्टोर की तस्वीरें / आपने रोका है (4.1.7) |
| `spic_scope` | `store` | कौन सी तस्वीरें: `store` = पूरा स्टोर (पहले लाइब्रेरी और विशलिस्ट), `library` = केवल मेरी लाइब्रेरी, `wishlist` = केवल मेरी विशलिस्ट (4.1.7) |
| `spic_size` | `normal` | तस्वीर का आकार: `small` = छोटा, 231 x 87 (हर एक लगभग 12 KB), `normal` = सामान्य, 460 x 215 (हर एक लगभग 42 KB, अनुशंसित), `large` = बड़ा, 920 x 430 (हर एक लगभग 95 KB) (4.1.7) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | चालू / चालू / चालू / चालू / चालू / चालू | गेम की तस्वीरें / DLC की तस्वीरें / डेमो की तस्वीरें / सॉफ़्टवेयर की तस्वीरें / बाकी सब (साउंडट्रैक, वीडियो, मॉड, हार्डवेयर) / जो अभी रिलीज़ नहीं हुआ वह भी (4.1.7) |
| `spic_min_reviews` | 0 | केवल इतनी या अधिक समीक्षाओं वाले गेम (0 = सभी) (4.1.7) |
| `spic_folder` | "" | ये तस्वीरें कहाँ रहती हैं (4.1.7) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | इन तस्वीरों के लिए अधिकतम जगह (GB, 0 = कोई सीमा नहीं) / ड्राइव पर हमेशा इतनी जगह खाली रखें (GB) (4.1.7) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | एक साथ तस्वीरें (6 अनुशंसित) / प्रति सेकंड अधिकतम तस्वीरें (20 अनुशंसित, Steam के सर्वर पर कम बोझ) / गति सीमा (Mbit/s, 0 = कोई नहीं) (4.1.7) |
| `spic_when` | `always` | कब लाना है: `always` = हमेशा, बैकग्राउंड में (अनुशंसित), `idle` = केवल जब ऐप कुछ और न कर रहा हो, `window` = केवल तय घंटों में (4.1.7) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | से (घंटा, 0–23) / तक (घंटा, 0–23) (4.1.7) |
| `spic_pause_playing` / `spic_refresh_days` | चालू / 90 | मेरे खेलते समय रुकें (अनुशंसित) / बदली हुई तस्वीरें इतने दिन बाद देखें (0 = कभी नहीं) (4.1.7) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | चालू / चालू / चालू / चालू / चालू | Steam परिवार (उधार के गेम) (4.1.2) – Steam परिवार पढ़ें / परिवार (उधार) / वे उधार योग्य गेम भी दिखाएँ जो मैंने कभी नहीं खेले / लाइब्रेरी में "मालिक" कॉलम दिखाएँ / पढ़ें कि किसने कब क्या खेला |
| `family_idle` / `family_achievements` | बंद / बंद | उधार के गेम चलाएँ (खेल का समय) / उधार के गेम में उपलब्धियाँ अनलॉक करें |
| `family_quiet_days` | 14 | अगर दूसरों ने पिछले … दिनों में खेला हो तो गेम को न छेड़ें (0 = बंद) [0–365] |
| `family_min_copies` | 1 | केवल वे गेम जो परिवार के पास कम से कम … बार हैं [1–6] |
| `family_max_parallel` | 0 | एक साथ उधार के गेम (0 = अलग सीमा नहीं) [0–32] |
| `family_guard_own_days` | 0 | अगर दूसरों ने पिछले … दिनों में खेला हो तो मेरे साझा गेम भी न छेड़ें (0 = बंद) [0–365] |
| `family_skip_members` | ख़ाली | इन लोगों के गेम कभी न चलाएँ (नाम या SteamID64, अल्पविराम से अलग) |
| `family_refresh_hours` | 24 | Steam से … घंटे बाद फिर पूछें [1–720] |

## खेलने का समय
| कुंजी | डिफ़ॉल्ट | अर्थ |
|---|---|---|
| `skip_above_hours` | 100 | लक्ष्य प्लेटाइम, 0 = कोई लक्ष्य नहीं |
| `hours_per_game` | 12 | हर रन की ऊपरी सीमा, 0 = कोई नहीं |
| `max_parallel` | 30 | एक साथ गेम (1–32) |
| `slot_share` | बंद | खाली उपलब्धि जगहों का उपयोग खेल के समय के लिए करें |
| `slot_share_total` | 32 | दोनों मोड के लिए कुल जगहें (1–32) |
| `slot_share_pick` | `most_left` | कौन सा गेम जगह देता है: `most_left` = लक्ष्य से सबसे दूर / `least_left` = लक्ष्य के सबसे पास / `newest` = सबसे बाद में शुरू हुआ / `longest_run` = सबसे लंबे समय से चल रहा |
| `slot_share_same_game` | चालू | अगर इंतज़ार वाला गेम खुद चल रहा है, तो वह अपनी ही जगह लेता है |
| `playlist_active` | `""` | क्या चलेगा (4.5.1): `""` = पूरी लाइब्रेरी / `@paid` = केवल पेड गेम / `id` = प्लेलिस्ट |
| `playlists` | `[]` | प्लेलिस्ट: `name`, `games` (≤ 32), `goal` = `endless` (जब तक आप न रोकें) / `total` (जब तक हर गेम X घंटे न हो) / `each` (हर गेम X घंटे, फिर बंद) / `app` (सेटिंग का लक्ष्य), `hours`, `parallel` (एक साथ गेम (0 = अपने आप)), `order` = `list` (इस सूची जैसा) / `app` (लाइब्रेरी के ऊपर चुने अनुसार), `excluded` (बहिष्करण सूची के गेम भी चलाएँ) |
| `playlist_paid` | `goal: app` | केवल पेड गेम: `goal`, `hours`, `parallel`, `unsold` (वे गेम भी जो Steam अब नहीं बेचता (कीमत अज्ञात)) |
| `slot_share_resume` | `first` | रुके हुए गेम आगे चलते हैं: `first` = सबसे पहले, बाकी सब से पहले / `queue` = सामान्य क्रम में |
| `slot_share_batch` | 1 | इतने गेम इंतज़ार करें तब जगह दें |
| `slot_share_wait_minutes` | 60 | … या इतने मिनट इंतज़ार के बाद (0 = कभी नहीं) |
| `slot_share_keep_minutes` | 5 | इतने समय में पूरे होने वाले गेम न रोकें (मिनट) |
| `slot_share_min_run_minutes` | 0 | हर गेम कम से कम इतना चले (मिनट) |
| `slot_share_return_seconds` | 30 | जगह इतने समय बाद लौटाएँ (सेकंड) |
| `slot_share_slow_minutes` | 30 | अनलॉक इतने से धीमा माना जाए (प्रति गेम मिनट) |
| `slot_share_slow_max` | 0 | एक साथ धीमे अनलॉक (0 = अलग सीमा नहीं) |
| `playtime_order` | `least_left` | क्रम |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / ख़ाली | प्रति घंटा कीमत लक्ष्य |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | पूरा करने का समय लक्ष्य के रूप में (4.0.7) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | IGDB की पहुँच, लाइब्रेरी का कॉलम, IGDB से दोबारा पूछने तक के दिन (4.0.7) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | चालू / 14 / 2.0 | रिफ़ंड सुरक्षा |
| `licence_check` / `licence_retry_days` | चालू / 7 | बिना लाइसेंस वाले गेम छोड़ें / Steam से फिर पूछें (दिन बाद) [1–365] (4.1.8) |
| `dlc_check` | चालू | खाते में न होने वाले DLC की उपलब्धियाँ छोड़ें (4.8.3) |
| `dlc_archived` | चालू | संग्रहीत उपलब्धियाँ भी छोड़ें (4.8.3) |
| `dlc_button` | चालू | सूची के ऊपर "गायब DLC" दिखाएँ (4.8.3) |
| `dlc_prices` | चालू | गायब DLC की कीमत देखें (4.8.3) |
| `dlc_retry_days` | 7 | ऐसे गेम फिर जाँचें (दिनों बाद) (4.8.3) |
| `dlc_click_minutes` | 10 | Steam में DLC खोलने के बाद फिर जाँचें (मिनट) (4.8.3) |
| `dlc_price_hours` | 24 | गायब DLC की कीमतें रखें (घंटे) (4.8.3) |
| `pause_when_playing` / `pause_ignore` | चालू / ख़ाली | आप खेलें तो रुकें |
| `limit_watch` | चालू | जब मैं खुद गेम शुरू करूँ और Steam की सभी जगहें भरी हों तो बताएँ (4.4.2) |
| `limit_watch_action` | `room` | तब क्या होता है: `tell` = केवल बताएँ / `room` = बताएँ, और एक आइडल गेम जगह दे |
| `limit_watch_pick` | `most_left` | कौन सा गेम जगह देता है: `most_left` = लक्ष्य से सबसे दूर / `least_left` = लक्ष्य के सबसे पास / `newest` = सबसे बाद में शुरू हुआ / `longest_run` = सबसे लंबे समय से चल रहा |
| `limit_watch_total` | 32 | इतने से ज़्यादा गेम पर भरा माना जाए (1–32) |
| `limit_watch_seconds` | 5 | हर इतने सेकंड में जाँचें |
| `limit_watch_after_seconds` | 0 | जब मेरा गेम इतने सेकंड चल चुका हो तभी |
| `limit_watch_repeat_minutes` | 0 | हर इतने मिनट में याद दिलाएँ (0 = हर गेम पर एक बार) |
| `limit_watch_desktop` | चालू | इस PC पर सूचना |
| `limit_watch_phone` | चालू | फ़ोन ऐप में संदेश |
| `limit_watch_room_default` | चालू | `room` पर एक बार का बदलाव (4.6.0) हो चुका है |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | चालू / `pause` (`notify`) / `playtime, achievements, cards` | दूसरे डिवाइस पर खेलना |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | दो जाँचों के बीच सेकंड / गेम ख़त्म होने के बाद प्रतीक्षा के मिनट / बिना उत्तर इतने मिनट बाद जारी रखें (0 = प्रतीक्षा करते रहें) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | चालू / चालू / बंद / ख़ाली | मेरे साइन-इन Steam डिवाइस से पूछें (Steam लॉगिन) / Steam प्रोफ़ाइल से पूछें (Web API कुंजी) / Steam के बाहर के गेम भी गिनें (केवल डिवाइस सूची) / डिवाइस जो नहीं गिने जाते |
| `rank_card` | चालू | आँकड़ों के पेज पर रैंक शिकारी दिखाएँ (4.3.8) |
| `rank_view` | `all` | काउंटडाउन और लक्ष्य किसके लिए: `all` = सब कुछ / `paid` = केवल पेड गेम (4.8.7) |
| `rank_table` | चालू | "सब कुछ / केवल पेड गेम" तालिका दिखाएँ (4.8.7) |
| `rank_goal_mode` | `list` | लक्ष्य: `list` = सूची से / `step` = हर कुछ घंटों पर |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | लक्ष्यों की सूची. सेमीकोलन से अलग करें, 50k भी चलेगा। नाम देने पर वह प्रतिद्वंद्वी बनता है: Friend = 40k। प्रतिद्वंद्वी दोनों तरीकों में गिने जाते हैं। |
| `rank_step_hours` | 2000 | हर … घंटे पर एक लक्ष्य |
| `rank_step_rows` | 5 | कितने दिखाएँ |
| `rank_clock` | `seconds` | उलटी गिनती: `seconds` = सेकंड तक / `minutes` = मिनट तक / `days` = दिनों में |
| `rank_titles` | चालू | मेरी उपाधि दिखाएँ |
| `rank_pace` | `auto` | रफ़्तार: `auto` = अपने आप / `measured` = ऐप का माप / `two_weeks` = Steam के पिछले दो हफ़्ते / `plan` = सबसे अच्छी स्थिति (सभी जगहें चौबीसों घंटे) |
| `rank_window_days` | 7 | पिछले … दिनों का माप लें |
| `rank_min_hours` | 12 | … घंटे बाद माप पर भरोसा करें |
| `rank_history_days` | 0 | मापा गया इतिहास … दिन रखें. 0 = हमेशा। इतिहास हर घंटे एक संख्या है, बाद में हर दिन एक। |
| `rank_count_free` | चालू | मुफ़्त गेम गिनें |
| `rank_count_apps` | चालू | सॉफ़्टवेयर गिनें |
| `rank_count_family` | बंद | परिवार से उधार लिए गेम गिनें |
| `rank_paid_unsold` | बंद | जो गेम अब नहीं बिकते उन्हें पेड गिनें (4.8.7) |
| `rank_ladder` | बंद | मेरा स्थान Steam Ladder से पूछें. केवल आपकी Steam ID और कुंजी steamladder.com को भेजता है। ऊपर का सब कुछ इसके बिना भी चलता है। (4.5.5) |
| `ladder_key` | `""` | Steam Ladder कुंजी. steamladder.com पर आपके खाते से मिलती है। यह एन्क्रिप्ट करके सहेजी जाती है। |
| `rank_ladder_area` | `country` | प्रतिद्वंद्वी दिखाएँ: `country` = मेरे देश से / `world` = पूरी दुनिया से |
| `rank_ladder_hours` | 24 | … घंटे बाद फिर पूछें. 0 = केवल बटन से। Steam Ladder खुद लगभग हर 8 घंटे में अपडेट होता है। |
| `rank_ladder_rows` | 5 | कितने प्रतिद्वंद्वी दिखाएँ |

## उपलब्धियाँ
| कुंजी | डिफ़ॉल्ट | अर्थ |
|---|---|---|
| `achievements_max_parallel` | 1 | एक साथ गेम |
| `achievements_max` | 0 | हर गेम अधिकतम, 0 = सभी |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | उपलब्धियों के बीच विराम |
| `achievements_natural` | बंद | आम वाली पहले |
| `ach_pace_mode` | `manual` | क्रम और विराम: `manual` = मैनुअल (सेकंड में अपना विराम) / `global` = विश्वव्यापी अनलॉक दरों से / `friend` = किसी मित्र की सार्वजनिक प्रोफ़ाइल जैसा |
| `ach_pace_basis` | `game` | समय इस रूप में `game` = प्रति गेम घंटे / `achievement` = प्रति उपलब्धि औसत मिनट |
| `ach_pace_hours` | 10 | एक गेम की सभी उपलब्धियों के घंटे |
| `ach_pace_minutes` | 15 | प्रति उपलब्धि मिनट (औसत) |
| `ach_pace_even_share` | 25 | समय का बराबर बँटा हिस्सा (%) |
| `ach_pace_jitter` | 30 | हर विराम में यादृच्छिक बदलाव (± %) |
| `ach_pace_min_gap_seconds` | 20 | सबसे छोटा विराम (सेकंड) |
| `ach_pace_max_gap_minutes` | 180 | सबसे लंबा विराम (मिनट, 0 = कोई सीमा नहीं) |
| `ach_pace_first_delay_minutes` | 5 | पहली उपलब्धि से पहले प्रतीक्षा (मिनट) |
| `ach_pace_friend` | – | मित्र (SteamID64, प्रोफ़ाइल लिंक या कस्टम नाम) |
| `ach_pace_friend_speed` | 1 | गति (2 = मित्र से दोगुनी तेज़) |
| `ach_pace_missing` | `global` | मित्र के पास न होने वाली उपलब्धियाँ: `global` = बाद में विश्वव्यापी दर से अनलॉक करें / `skip` = लॉक ही रहने दें |
| `ach_pace_fallback` | `global` | जब प्रोफ़ाइल किसी गेम का कुछ न दिखाए: `global` = विश्वव्यापी दरें इस्तेमाल करें / `skip` = गेम को न छेड़ें |
| `ach_fast_*` | `effort`, 0, 0, 0 … | सबसे तेज़ 100 %: क्रम (`effort`, `rarest`, `open`, `progress`, `hours`), बची उपलब्धियों की अधिकतम संख्या, न्यूनतम दर, न्यूनतम प्रगति, कौन से गेम छोड़ने हैं, दुर्लभ का वज़न |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | दुनिया भर की दरें कितने दिन मान्य रहें, एक साथ पढ़े जाने वाले गेम, दो अनुरोधों के बीच विराम |
| `ach_guide_*` | `steam` | गाइड की खोज: साइट (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), अपना पता, अतिरिक्त शब्द, सटीक वाक्यांश, Steam पर क्रम |
| `ach_chart_*` | 90, `day`, `auto` | चार्ट: दिनों में अवधि (0 = सब), प्रति `day`/`week`/`month`/`year` एक बार, स्रोत, लघुगणकीय पैमाना, कुल जोड़ |
| `ach_count_library` | चालू | लाइब्रेरी की हर उपलब्धि गिनें |
| `ach_count_steam` | चालू | Steam प्रोफ़ाइल की तरह गिनें (3.5.2) |
| `ach_table_on` | चालू | उपलब्धियाँ टैब में "लाइब्रेरी, मुफ़्त पैकेज, पूरा Steam" तालिका दिखाएँ (4.6.4) |
| `ach_table_games` | चालू | गेम की संख्या वाला कॉलम (4.6.4) |
| `ach_table_have` | चालू | जो आपके पास पहले से है, उसका कॉलम (4.6.4) |
| `ach_table_gone` | बंद | वे गेम भी गिनें जो अब बिकते नहीं (4.6.4) |
| `ach_table_only_games` | बंद | "Steam के सभी गेम": केवल असली गेम, डेमो या सॉफ़्टवेयर नहीं (4.6.4) |
| `catalog_cache` | बंद | केवल आपकी लाइब्रेरी नहीं, Steam के हर ऐप के उत्तर कैश करें (3.6.2) |
| `cache_dir` | खाली | सभी कैश के लिए अलग फ़ोल्डर; खाली = `<डेटा फ़ोल्डर>\cache` (3.6.2) |
| `log_dir` | खाली | लॉग फ़ाइलों का अलग फ़ोल्डर; खाली = डेटा फ़ोल्डर (4.2.6) |
| `move_compare` | `content` | ले जाई गई कॉपी की तुलना: `content` (सामग्री) या `size` (आकार) (4.2.6) |
| `move_originals` | `delete` | ले जाने के बाद मूल फ़ाइलें: `delete` (हटाएँ) या `keep` (रखें) (4.2.6) |
| `connect_settings` | `old` | पुराना फ़ोल्डर जोड़ते समय किसकी सेटिंग्स मानी जाएँ: `old` (फ़ोल्डर की) या `new` (इस PC की) (4.5.8) |
| `achievements_order` | `progress` | क्रम |

## Free Packages
| कुंजी | डिफ़ॉल्ट | अर्थ |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | चालू/बंद/चालू/चालू/बंद/बंद | प्रकार |
| `free_only_achievements` / `free_only_trading_cards` | चालू / बंद | विशेषताएँ |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | चालू | लेने से पहले जाँच |
| `free_only_wishlist` / `free_only_promos` | बंद | दायरा सीमित करें |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | चालू / चालू / चालू / बंद | 🔄 रीलोड डायलॉग: क्या मिटता है (पिछला चुनाव याद रहता है) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | Steam की एक्टिवेशन सीमा |
| `free_max_item_rejections` | 3 | N इनकार के बाद अपने-आप छोड़ें, 0 = कभी नहीं |
| `free_request_delay` | 1.5 | अनुरोधों के बीच सेकंड |
| `free_include_playtests` / `free_playtest_request` | बंद / बंद | प्रकार के रूप में प्लेटेस्ट; बंद वालों का एक्सेस माँगें |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / बंद / चालू | % में न्यूनतम रेटिंग, समीक्षाओं की न्यूनतम संख्या, बिना समीक्षा वाले टाइटल रखें, मूल गेम की रेटिंग लें |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / any | चाहे / अनचाहे Steam टैग ID; `any` (कोई एक) या `all` (सभी) |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / any / बंद / चालू | Steam भाषा संख्याएँ; `any` या `all`, केवल पूरी आवाज़ के साथ, बिना जानकारी वाले टाइटल रखें |
| `free_pause_when_playing` / `free_pause_resume_minutes` | चालू / 0 | आपके खेलते समय लेना रोकें; गेम बंद होने के बाद अतिरिक्त मिनट |
| `free_watch_hours` / `free_watch_claim` | 0 / चालू | वॉचर |
| `free_live` / `free_live_minutes` | चालू / 5 | Steam की बदलाव सूची पढ़ना; दो बार देखने के बीच के मिनट (1–1440) |
| `free_live_first` / `free_live_tell` | all / all | क्या सबसे आगे आए / किसकी सूचना मिले: `all`, `timed` (केवल अंतिम तारीख वाले), `off` |
| `free_live_claim` | बंद | Free Packages न चल रहा हो तब भी खोजें तुरंत जोड़ना |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | चालू / 6 / 30 | जो पैकेज जारी नहीं हुए उन्हें याद रखना; हर … घंटे में दोबारा देखना; … दिन बाद खोज को भूल जाना |
| `free_live_catalog` | चालू | बदले हुए गेम Steam कैटलॉग में लिखना (`catalog_cache` ज़रूरी) |
| `free_dlc` | चालू | हर गेम के मुफ़्त DLC खोजें (4.8.4) |
| `free_dlc_own` | चालू | जो गेम पहले से हैं, वे भी (4.8.4) |
| `free_dlc_first` | new | कतार में सबसे आगे: `new` = अभी जोड़े गए गेम के DLC, `all` = सभी मुफ़्त DLC, `off` = कोई नहीं, सूची का क्रम रहे (4.8.4) |
| `free_dlc_claim` | new | "शुरू" के बिना जोड़ें: `new` = उनका गेम जुड़ते ही, `all` = सभी, `off` = कभी नहीं, केवल जब Free Packages चल रहा हो (4.8.4) |
| `free_dlc_always` | चालू | ऊपर DLC बंद हों तब भी (4.8.4) |
| `free_dlc_steam` | बंद | जो DLC केवल Steam ही जोड़ सकता है, उन्हें Steam में खोलें (4.8.4) |
| `free_dlc_tell` | चालू | मिलने पर बताएँ (4.8.4) |
| `free_dlc_days` | 14 | गेम को फिर देखें (दिन बाद) (4.8.4) |
| `free_dlc_pause_ms` | 1000 | दो अनुरोधों के बीच विराम (ms) (4.8.4) |
| `pipeline_loop` | चालू | लगातार लूप: कूलडाउन के बाद अगले पैकेज (बाकी पाइपलाइन चरण 3.4.8 में हटा दिए गए) |

## टूल
| कुंजी | डिफ़ॉल्ट | अर्थ |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | ट्रेडिंग कार्ड |
| `cards_order` | fewest_drops | क्रम: `fewest_drops` सबसे कम बचे ड्रॉप पहले, `most_drops` सबसे अधिक बचे ड्रॉप पहले, `least_played` सबसे कम खेले गए पहले, `most_played` सबसे अधिक खेले गए पहले, `name` नाम से, `appid` AppID से, `random` यादृच्छिक (4.0.4) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | वार्म-अप: पहले इतने घंटों से कम वाले गेम साथ चलाएँ (0 = बंद) / वार्म-अप में एक साथ गेम (4.0.4) |
| `market_sell_enabled` | off | बेचने की अनुमति दें (हमेशा पूर्वावलोकन और पुष्टि के साथ) (4.0.4) |
| `market_strategy` | lowest | मूल्य नियम: `lowest` सबसे सस्ते प्रस्ताव जितना, `undercut` सबसे सस्ते प्रस्ताव से थोड़ा कम, `median` हाल की बिक्री का माध्यक, `higher` प्रस्ताव और माध्यक में से अधिक (4.0.4) |
| `market_undercut` | 1 | इतना कम रखें (सौवाँ भाग) (4.0.4) |
| `market_adjust_percent` | 0 | मूल्य बढ़ाएँ या घटाएँ (%) (4.0.4) |
| `market_min_price` | 0.05 | ख़रीदार का न्यूनतम मूल्य (4.0.4) |
| `market_review_above` | 2 | इस मूल्य से ऊपर केवल एक-एक (0 = बंद) (4.0.4) |
| `market_keep_copies` | 1 | हर आइटम की रखी जाने वाली प्रतियाँ (4.0.4) |
| `market_keep_foil` | on | फ़ॉइल कार्ड कभी न बेचें (4.0.4) |
| `market_kinds` | card | “सुझाव दें” चुनता है: `card` कार्ड, `foil` फ़ॉइल कार्ड, `booster` बूस्टर पैक, `background` पृष्ठभूमि, `emoticon` इमोटिकॉन, `gems` रत्न, `other` अन्य (4.0.4) |
| `market_exclude` | "" | इन गेम के आइटम कभी न बेचें (AppID) (4.0.4) |
| `market_daily_items` | 50 | प्रतिदिन अधिकतम नग (0 = कोई सीमा नहीं) (4.0.4) |
| `market_daily_value` | 0 | प्रतिदिन अधिकतम राशि (0 = कोई सीमा नहीं) (4.0.4) |
| `market_price_pause` | 4 | मूल्यों के बीच विराम (सेकंड) (4.0.4) |
| `market_sell_pause` | 5 | बिक्री के बीच विराम (सेकंड) (4.0.4) |
| `market_backoff_minutes` | 5 | “बहुत अधिक अनुरोध” के बाद प्रतीक्षा (मिनट) (4.0.4) |
| `market_price_hours` | 12 | एक मूल्य का उपयोग (घंटे) (4.0.4) |
| `market_currency` | 3 | वॉलेट अज्ञात होने पर मुद्रा (4.0.4) |
| `market_destroy_enabled` | off | रत्न, बैज और बूस्टर पैक की अनुमति दें (वापस नहीं होगा) (4.0.4) |
| `market_orders_with_prices` | off | “मूल्य लाएँ” सबसे ऊँचा खरीद ऑर्डर भी पूछे (4.3.2) |
| `market_order_min_percent` | 70 | खरीद ऑर्डर को तभी बेचें जब वह सबसे सस्ते प्रस्ताव के इस हिस्से तक हो (%, 0 = हमेशा) (4.3.2) |
| `market_order_levels` | 1 | खरीद ऑर्डर के कितने मूल्य स्तर उपयोग हों (4.3.2) |
| `market_reprice_raise` | on | नए मूल्य अधिक भी हो सकते हैं (4.3.2) |
| `market_reprice_max_drop` | 50 | मूल्य कभी इससे अधिक न घटाएँ (%) (4.3.2) |
| `market_reprice_min_change` | 1 | इससे छोटे मूल्य बदलाव छोड़ें (सेंट) (4.3.2) |
| `market_reprice_min_days` | 0 | केवल कम से कम इतने दिन पुरानी लिस्टिंग (4.3.2) |
| `market_booster_keep` | 0 | हर गेम के बूस्टर पैक जो बंद रहें (4.3.2) |
| `market_booster_gems_keep` | 0 | बचाकर रखे जाने वाले रत्न (4.3.2) |
| `market_booster_untradable` | off | वे रत्न भी उपयोग करें जिनसे गैर-व्यापार योग्य पैक बनता है (4.3.2) |
| `market_booster_max` | 10 | एक बार में अधिकतम बूस्टर पैक (0 = कोई सीमा नहीं) (4.3.2) |
| `market_trade_bot` | on | ट्रेड बॉट पर मौजूद कम पड़ रहे कार्ड दिखाएँ (SteamCardExchange) (4.3.4) |
| `market_trade_filter` | all | बैज सूची दिखाती है: `all` सभी बैज, `some` केवल जिनके कार्ड बॉट के पास हैं, `complete` केवल जब बॉट के पास सभी कम पड़ रहे कार्ड हों (4.3.4) |
| `market_trade_max_missing` | 0 | इस फ़िल्टर के साथ: अधिकतम कम कार्ड (0 = कोई भी) (4.3.4) |
| `market_trade_max_credits` | 0 | इस फ़िल्टर के साथ: प्रति कार्ड अधिकतम क्रेडिट (0 = कोई भी) (4.3.4) |
| `market_trade_auto` | off | हर बार बैज लोड होने पर बॉट से भी पूछें (4.3.4) |
| `market_trade_details` | on | “छूटे हुए कार्ड” बॉट का गेम पेज भी पढ़ता है (4.3.4) |
| `market_trade_hours` | 6 | बॉट के स्टॉक का उपयोग (घंटे) (4.3.4) |
| `inventory_filter` | {} | फ़िल्टर (4.3.6) |
| `inventory_protect` | [] | सुरक्षित करें / सुरक्षा हटाएँ (4.3.6) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | “सब बेचें” में शामिल (4.3.6) |
| `inventory_keep_copies` | 0 | हर आइटम की रखी जाने वाली प्रतियाँ (4.3.6) |
| `inventory_keep_foil` | off | फ़ॉइल कार्ड कभी न बेचें (4.3.6) |
| `inventory_min_price` | 0.03 | ख़रीदार का न्यूनतम मूल्य (4.3.6) |
| `inventory_review_above` | 2.0 | इस मूल्य से ऊपर केवल एक-एक (0 = बंद) (4.3.6) |
| `inventory_daily_items` | 0 | प्रतिदिन अधिकतम नग (0 = कोई सीमा नहीं) (4.3.6) |
| `inventory_daily_value` | 0.0 | प्रतिदिन अधिकतम राशि (0 = कोई सीमा नहीं) (4.3.6) |
| `inventory_fresh_hours` | 6 | बेचने से पहले इससे पुराने मूल्य फिर पूछें (घंटे) (4.3.6) |
| `inventory_autoload` | on | यह पेज खुलने पर इन्वेंटरी लोड करें (4.3.6) |
| `inventory_autoprice` | off | लोड होते ही मूल्य लाएँ (4.3.6) |
| `inventory_skip_games` | "" | इन गेम की इन्वेंटरी लोड न करें (AppID) (4.3.6) |
| `inventory_load_pause` | 3.0 | दो इन्वेंटरी के बीच विराम (सेकंड) (4.3.6) |
| `inventory_double` | market | डबल-क्लिक (4.3.6) |
| `inventory_columns` | name, game, kind, count, net, total, state | कॉलम (4.3.6) |
| `inventory_old_prices` | on | नई कीमतें आने तक पुरानी कीमतें (धूसर) दिखाते रहें (4.7.6) |
| `inventory_worth` | on | दिन में एक बार लिखें कि इन्वेंटरी कितने की है (4.7.6) |
| `inventory_history_auto` | off | कीमतों के साथ इतिहास भी लोड करें (हर वस्तु पर एक सवाल और) (4.7.6) |
| `inventory_update_days` | 1 | मेरी वस्तुएँ (सामग्री और कीमतें) (4.8.2) |
| `inventory_history_hours` | 168 | इतिहास फिर पूछें इतने घंटे बाद (4.7.6) |
| `inventory_history_days` | 0 | हर वस्तु के इतिहास के इतने दिन रखें (0 = सब कुछ) (4.7.6) |
| `inventory_log_keep` | off | कितने समय तक रखें (4.7.8) |
| `inventory_log_own_days` | 60 | अपने दिनों की संख्या (पुरानी प्रविष्टियाँ हटा दी जाती हैं) (4.7.8) |
| `inventory_log_counts` | on | संख्या बदलने पर लिखें (4.7.8) |
| `inventory_log_prices` | on | कीमत बदलने पर लिखें (4.7.8) |
| `inventory_log_step` | change | कीमतों पर कितनी बारीकी से नज़र रखें (4.7.8) |
| `inventory_log_auto_hours` | 24 | इन्वेंटरी को अपने आप हर … घंटे में पढ़ें (0 = केवल “लोड करें” दबाने पर) (4.7.8) |
| `inventory_log_auto_prices` | off | तब कीमतें भी पूछें (हर वस्तु के लिए एक सवाल) (4.7.8) |
| `inventory_log_items` | {} | इस वस्तु को रखें (4.7.8) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / ऑटो | सेल अलार्म |
| `savegame_dir` / `savegame_keep` | डेटा फ़ोल्डर / 10 | सेवगेम |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | savegames (Ludusavi, 3.8.2) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | सेवगेम एडिटर (3.8.4) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 सेव गेम (3.9.0) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | सरल शब्दों में सेव फ़ाइलें, चीट मेनू और मॉड (4.0.0) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | कलेक्शन व्यवस्थित करें |
| `collections_auto_rules` | [] | संग्रहों के लिए अपने ऑटो नियम (3.9.6) |
| `collections_min_size` | 2 | अंतर्निहित नियमों का सबसे छोटा संग्रह (3.9.6) |
| `store_search_facts_limit` | 200 | स्टोर खोज में “पूरा करने का समय और ProtonDB लोड करें” के एक क्लिक पर पूछे जाने वाले गेम (4.3.3) |
| `proton_cache_days` | 30 | किसी गेम के लिए ProtonDB से दोबारा पूछने तक के दिन (4.3.3) |
| `proton_pause_ms` | 300 | ProtonDB से दो सवालों के बीच का विराम, मिलीसेकंड में (4.3.3) |
| `bundles_auto` | चालू | सूची पुरानी होने पर अपने आप अपडेट करें (4.5.4) |
| `bundles_cache_hours` | 24 | पुरानी मानें (घंटे बाद) (4.5.4) |
| `bundles_full_days` | 14 | सभी नंबर फिर से देखें (दिन बाद) (4.5.4) |
| `bundles_pause_ms` | 500 | दो सवालों के बीच विराम (ms) (4.5.4) |
| `bundles_limit` | 5000 | अधिकतम दिखाई गई पंक्तियाँ (0 = सभी, सुझाया 5000) (4.5.4) |
| `bundles_double` | store | डबल-क्लिक (4.5.4) |
| `cart_max_items` | 50 | प्रति क्लिक अधिकतम (4.5.4) |
| `cart_batch` | 10 | एक साथ भेजे गए (4.5.4) |
| `cart_pause_ms` | 1000 | दो खेपों के बीच विराम (ms) (4.5.4) |
| `cart_confirm` | चालू | पहले आज की कीमतों वाली सूची दिखाएँ (4.5.4) |
| `cart_warn_total` | 50 | इससे ऊपर फिर पूछें (€, 0 = कभी नहीं) (4.5.4) |
| `cart_unmark` | चालू | बाद में निशान हटाएँ (4.5.4) |
| `cart_open` | browser | इसके बाद (4.5.4) |
| `pkgs_on` | off | पूरा पैकेज कैटलॉग कैश करें (4.6.2) |
| `pkgs_scope` | hidden | दायरा (4.6.2) |
| `pkgs_stream` | चालू | बदले हुए पैकेज Steam की बदलाव सूची से ताज़ा करें (4.6.2) |
| `pkgs_minutes` | 5 | बदलाव सूची देखने का अंतराल (मिनट) (4.6.2) |
| `pkgs_full_days` | 30 | सब कुछ फिर से देखने का अंतराल (दिन) (4.6.2) |
| `pkgs_recent` | 100000 | छोटे दौर में सबसे नए पैकेज नंबर (4.6.2) |
| `pkgs_pause_ms` | 500 | दो सवालों के बीच विराम (ms) (4.6.2) |
| `pkgs_single` | off | पैक खोज में एक ही गेम वाले पैकेज भी दिखाएँ (4.6.2) |
| `mkt_on` | off | पूरा Steam बाज़ार कैश में रखें (4.7.6) |
| `mkt_scope` | all | क्या लोड करें (4.7.6) |
| `mkt_auto` | on | अपने आप अपडेट करें (4.7.6) |
| `mkt_days` | 7 | अपडेट का अंतराल (दिन) (4.7.6) |
| `mkt_pause` | 5 | दो सवालों के बीच विराम (सेकंड) (4.7.6) |
| `mkt_rest_minutes` | 5 | "बहुत ज़्यादा अनुरोध" के बाद विराम (मिनट, हर बार दोगुना) (4.7.6) |
| `mkt_only` | "" | केवल ये गेम (AppID) (4.7.6) |
| `mkt_skip` | "" | ये गेम छोड़ें (AppID) (4.7.6) |
| `mkt_points` | 60 | हर वस्तु की इतनी पुरानी कीमतें रखें (4.7.6) |
| `mkt_results` | 1000 | खोज में अधिकतम नतीजे (4.7.6) |
| `mkt_convert` | on | कीमतें मेरी मुद्रा में बदलें (4.7.6) |
| `mh_on` | off | हर वस्तु का कीमत इतिहास लोड करें (4.8.2) |
| `mh_scope` | all | क्या लोड करें (4.8.2) |
| `mh_own_first` | on | मेरी अपनी वस्तुएँ बाकी सब से पहले (4.8.2) |
| `mh_order` | offers | पहले क्या आए (4.8.2) |
| `mh_days` | 0 | Steam से इतिहास फिर से पूछें (4.8.2) |
| `mh_keep_days` | 0 | कितना इतिहास रखें (4.8.2) |
| `mh_min_offers` | 0 | केवल वे वस्तुएँ जिनके कम से कम इतने प्रस्ताव हों (4.8.2) |
| `mh_min_price` | 0.0 | केवल इस कीमत से शुरू होने वाली वस्तुएँ (अमेरिकी डॉलर) (4.8.2) |
| `mh_only` | "" | केवल ये गेम (AppID) (4.8.2) |
| `mh_skip` | "" | ये गेम छोड़ें (AppID) (4.8.2) |
| `mh_pause` | 8 | दो सवालों के बीच विराम (सेकंड) (4.8.2) |
| `mh_adapt` | on | "बहुत ज़्यादा अनुरोध" के बाद अपने आप धीमा हो (4.8.2) |
| `mh_rest_minutes` | 5 | "बहुत ज़्यादा अनुरोध" के बाद विराम (मिनट, हर बार दोगुना) (4.8.2) |
| `mh_cap_gb` | 10 | यह फ़ाइल अधिकतम इतनी बड़ी हो सकती है (GB) (4.8.2) |
| `mh_min_free_gb` | 5 | ड्राइव पर हमेशा इतनी जगह खाली रखें (GB) (4.8.2) |
| `cleanup_steam_leftovers` | चालू | Steam के बचे-खुचे |

## फ़ोन रिमोट
| कुंजी | डिफ़ॉल्ट | अर्थ |
|---|---|---|
| `remote_enabled` | बंद | चालू/बंद |
| `remote_port` | 8765 | पोर्ट |
| `remote_address` (4.6.6) | – | QR कोड का पता; खाली = पहला (घरेलू नेटवर्क) |
| `remote_tls` | चालू | एन्क्रिप्शन |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | सर्टिफ़िकेट नवीनीकरण |
| `remote_relay` (4.5.9) | off | घर से बाहर मेरी डाक पेटी से इस PC तक पहुँचें |
| `remote_relay_url` | – | डाक पेटी का पता |
| `remote_relay_access` / `remote_relay_key` | – | डाक पेटी की दो कुंजियाँ, एन्क्रिप्ट करके सहेजी गईं |
| `remote_relay_actions` | on | घर से बाहर भी नियंत्रण करें (बंद: केवल देखें) |
| `remote_relay_login` | on | घर से बाहर भी Steam साइन-इन |
| `remote_relay_log` | on | घर से बाहर भी लॉग दिखाएँ |
| `ping_keep` (4.7.2) | on | पिंग का इतिहास रखें |
| `ping_keep_days` | 365 | पिंग कितने दिन रखें. 0 = हमेशा। अधिक से अधिक सबसे नए 4,000 माप रखे जाते हैं। |
| `push_enabled` (4.3.1) | बंद | फ़ोन पर संदेश भेजें |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | क्या बताया जाए: `game` = कोई गेम लक्ष्य तक पहुँचा, `finished` = सब पूरा, `stopped` = काम बाकी रहते रुका, `standby` = नए गेम का इंतज़ार, `free` = नए मुफ़्त पैकेज जोड़े गए, `notice` = Steam इवेंट (सेल, स्टिकर, तारीखें), `offline` = अलार्म: PC तक पहुँच नहीं, `started` = कुछ शुरू हुआ |
| `push_topic` | – | निजी चैनल (पासवर्ड की तरह गुप्त रखें) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | ntfy सर्वर / एक्सेस टोकन (वैकल्पिक) |
| `push_offline_minutes` / `push_offline_running` | 30 / चालू | ऑफ़लाइन अलार्म इतनी देर बाद (मिनट) / ऑफ़लाइन अलार्म केवल कुछ चलते समय |
| `push_names` / `push_pc_name` | चालू / बंद | गेम के नाम बताएँ / इस PC का नाम बताएँ |
| `push_collect_minutes` | 5 | पूरे हुए गेम इकट्ठा करें (मिनट, 0 = तुरंत) |
| `push_priority` | 3 | महत्व (1 = बिना आवाज़, 5 = अत्यावश्यक) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | बंद / 22 / 8 | शांत समय: बिना आवाज़ आते हैं / शांति शुरू (बजे) / शांति समाप्त (बजे) |
| `push_alarm_loud` | बंद | ऑफ़लाइन अलार्म तब भी बज सकता है |
| `push_day_max` | 100 | प्रतिदिन अधिकतम संदेश |
| `push_click` | चालू | संदेश पर टैप करने से हमारा फ़ोन ऐप खुलता है |
| `phone_login` (4.4.6) | चालू | फ़ोन से Steam साइन-इन: फ़ोन से साइन-इन की अनुमति दें |
| `phone_login_keep` | चालू | यह साइन-इन एन्क्रिप्ट करके रखें और अपने-आप नवीनीकृत करें |
| `phone_login_notify` | चालू | साइन-इन की ज़रूरत होने पर फ़ोन को बताएँ |
| `phone_login_minutes` | 5 | पुष्टि की प्रतीक्षा (मिनट) (1–30) |
| `phone_login_name` | – | Steam में इस PC का दिखने वाला नाम (खाली = स्वचालित) |
| `morning_enabled` (4.3.9) | चालू | सुप्रभात रिपोर्ट: रिपोर्ट भेजें |
| `morning_hour` / `morning_minute` | 8 / 0 | घंटा (0–23) / मिनट (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | इन दिनों में |
| `morning_late_hours` | 6 | PC बंद था: इतने घंटे बाद तक भी भेजें (0 = केवल समय पर) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | इसमें क्या है: `hours` = खेले गए घंटे, `games` = सबसे अधिक घंटों वाले गेम, `free` = नए मुफ़्त गेम, `ach` = नई उपलब्धियाँ, `errors` = त्रुटियाँ, `now` = अभी क्या चल रहा है, `total` = कुल खेल समय, `joke` = अंत में एक चुटकी |
| `morning_top` | 3 | प्रति पंक्ति अधिकतम नाम |
| `morning_skip_empty` | बंद | कुछ न हुआ हो तो कुछ न भेजें |
| `morning_phone` / `morning_desktop` | चालू / बंद | फ़ोन पर संदेश / इस PC पर संदेश |
| `morning_push_names` | बंद | बाहरी पुश सर्वर (ntfy) से भी गेम के नाम भेजें |

## AI असिस्टेंट (MCP)
| कुंजी | डिफ़ॉल्ट | अर्थ |
|---|---|---|
| `ai_enabled` | बंद | AI असिस्टेंट चालू/बंद |
| `ai_control` | बंद | नियंत्रण की अनुमति (बंद = केवल पढ़ना) |
| `ai_port` | 8766 | पोर्ट (सिर्फ़ 127.0.0.1) |
| `ai_key` | – | इंटरफ़ेस की कुंजी |
| `ai_blocked_tools` | `[]` | AI क्या इस्तेमाल कर सकता है: निशान हटाएँ, फिर कोई AI ऐप उसे नहीं देखेगा। सब चुने हुए = अनुशंसित। |
| `ai_max_page` | 200 | हर जवाब में अधिकतम प्रविष्टियाँ (10–1000) |
| `ai_lock_tries` | 10 | लॉक होने तक ग़लत कुंजियाँ (3–100) |
| `ai_lock_seconds` | 60 | लॉक का समय, सेकंड में (10–3600) |
| `ai_plugin_link` | बंद | Claude एक्सटेंशन/प्लगइन पता और कुंजी खुद ढूँढे (फ़ाइल सिर्फ़ आपके उपयोगकर्ता खाते के लिए) |

## कमांड लाइन और सर्वर मोड (3.9.8)
| कुंजी | डिफ़ॉल्ट | अर्थ |
|---|---|---|
| `cli_enabled` | चालू | यह विंडो कमांड लाइन को जवाब देती है (अनुशंसित) |
| `cli_achievements` | चालू | कमांड उपलब्धियाँ अनलॉक करना शुरू कर सकते हैं (हर बार केवल --yes के साथ) |
| `server_start` | `playtime` | सर्वर मोड शुरू करता है `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | शुरू में Steam और लॉगिन की प्रतीक्षा, मिनट में (0 = हमेशा) |
| `server_check_seconds` | 60 | Steam अभी चालू है या नहीं, यह जाँचने का अंतराल, सेकंड में (0 = कभी नहीं) |
| `server_status_minutes` | 30 | लॉग में दो स्थिति पंक्तियों के बीच मिनट (0 = कभी नहीं) |
| `server_exit_when_done` | बंद | करने को कुछ न बचे तो सर्वर मोड बंद करें |
| `server_remote` | चालू | सर्वर मोड फ़ोन रिमोट भी चलाता है (अगर वह चालू है) |
| `server_ai` | चालू | सर्वर मोड AI सहायक भी चलाता है (अगर वे चालू हैं) |

## कैश
**सब कुछ सेटिंग → “कैश और Steam कैटलॉग” में:** इन्वेंटरी, इतिहास, मार्केट की कीमतें, गेम बंडल, ProtonDB, पूरा करने का समय, उपलब्धि दर, परिवार, रैंकिंग, पिंग और तस्वीरों के विकल्प दूसरे पेजों और विंडो में बिखरे थे। अब वे विषय के अनुसार यहाँ हैं; आपके सभी मान जैसे थे वैसे ही रहते हैं। (4.8.1)

| कुंजी | डिफ़ॉल्ट | अर्थ |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = सिर्फ़ मेमोरी, हर शुरुआत में दोबारा बनता है (3.7.4) |
| `catalog_memory` | `auto` | Steam कैटलॉग का कितना हिस्सा RAM में रहता है: `full` = सब कुछ, `part` = केवल सक्रिय हिस्सा, `auto` = लगी हुई RAM के अनुसार (4.4.5) |
| `catalog_memory_auto_gb` | `24` | `auto`: इतने GB से सब कुछ RAM में (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: जिन ऐप्स का पूरा डेटा RAM में रहता है (500–400000) |
| `cache_refresh` | `{}` | हर कैश का रीफ़्रेश नियम: `auto`, `never` या पूरा होने के बाद हर N `minutes`/`hours`/`days`; न्यूनतम 60 मिनट (कैटलॉग, प्रोफ़ाइल जाँच, Free Packages) या 15 मिनट (3.7.4) |
| `catalog_prices` | `false` | कैटलॉग के हर सशुल्क ऐप की मौजूदा और ऐतिहासिक न्यूनतम कीमत सहेजना, दिन में अधिकतम एक बार (3.7.4) |
| `profile_scan_scope` | `catalog` | Steam प्रोफ़ाइल जाँच किन गेम को कवर करती है: `library` = सिर्फ़ आपकी लाइब्रेरी, `catalog` = पहले आपकी लाइब्रेरी, फिर बाकी Steam कैटलॉग (अनुशंसित); `cache_refresh` चाहे जो कहे, जवाब कम से कम 7 दिन ताज़ा रहते हैं (3.8.9) |
| `profile_page_delay` | `2.0` | Steam प्रोफ़ाइल जाँच में दो स्टोर पेजों के बीच सेकंड, 1–60 (3.8.9) |

## आइडल शेड्यूल
| कुंजी | डिफ़ॉल्ट | अर्थ |
|---|---|---|
| `schedule_enabled` | `false` | शेड्यूल चालू/बंद (3.8.1) |
| `schedule_rules` | `[]` | 50 तक नियम: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = सोमवार), `start`/`end` (`HH:MM`, अंत शुरुआत से पहले = आधी रात के पार, बराबर = पूरा दिन), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`YYYY-MM-DD[ HH:MM]`), `max_parallel` (0 = बिना बदलाव) |
| `schedule_modes` | `{}` | हर फ़ंक्शन: `outside` (`pause`, `stop`, `ignore`) और `auto_start` |
| `schedule_log` | `true` | हर बदलाव लॉग में लिखें |
| `schedule_apply_parallel` | `true` | नियम एक साथ चलने वाले गेम घटा सकते हैं |

## लॉग
| कुंजी | डिफ़ॉल्ट | अर्थ |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | इस आकार पर लॉग बाँटें, 0 = कभी नहीं |
| `log_keep_files` | 3 | रखे जाने वाले पुराने हिस्से, 0 = सभी |

## आँकड़े और अचीवमेंट संपादक (3.8.0)
| कुंजी | डिफ़ॉल्ट | अर्थ |
|---|---|---|
| `stats_editor_enabled` | `true` | आँकड़े संपादक दिखाएँ (राइट-क्लिक → *आँकड़े संपादित करें*) |
| `stats_confirm` | `always` | सहेजने से पहले पूछें: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | गेम की न्यूनतम/अधिकतम सीमा मानें |
| `stats_respect_increment_only` | `true` | “केवल बढ़ सकता है” मानें (`false` = केवल चेतावनी) |
| `stats_respect_max_change` | `true` | गेम द्वारा हर सेव में अनुमत से बड़ी छलांग पर चेतावनी |
| `stats_edit_protected` | `false` | संरक्षित आँकड़े फिर भी बदलें |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | संरक्षित आँकड़े / औसत दिखाएँ |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | इतने प्रतिशत / इतनी मात्रा के बदलाव से चेतावनी, 0 = कभी नहीं |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | सहेजने से पहले बैकअप / हर गेम के बैकअप, 0 = सभी |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | *सब रीसेट करें* दिखाएँ / अचीवमेंट भी रीसेट करें |
| `stats_save_wait_seconds` | 5 | Steam के सहेजने तक प्रतीक्षा के सेकंड |
| `stats_float_decimals` | 2 | दिखाए जाने वाले दशमलव अंक |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | अनलॉक/लॉक से पहले पूछें / वैश्विक प्रतिशत लोड करें |
| `achv_default_filter` | `all` | खोलते समय फ़िल्टर: `all` / `unlocked` / `locked` |
| `achv_allow_protected` | `false` | संरक्षित अचीवमेंट फिर भी बदलें |
