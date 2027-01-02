# Ayarlar başvurusu

Tüm ayarlar veri klasöründeki `config.json` içinde saklanır. `code` içindeki ad dosyadaki anahtardır.

Geniş bir ekranda Ayarlar sayfası gruplarını en fazla üç sütunda gösterir: Python yaklaşık 2100 px pencere genişliğinden itibaren (1300 px'ten itibaren iki). Daha dar pencereler tek sütunda kalır.

## Genel
| Anahtar | Varsayılan | Anlamı |
|---|---|---|
| `api_key` | boş | Steam Web API anahtarı (isteğe bağlı, 32 karakter) |
| `steam_id` | otomatik | 17 haneli SteamID64'ünüz |
| `language` | otomatik | program dili: boş = sistem dili (değilse İngilizce) ya da şunlardan biri: `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga`; yeniden başlatmadan sonra geçerli (1.4.0) |
| `language_autofetch` | açık | Eksik dilleri otomatik indir. Seçilen dil, güncellemeden sonra eskiyen dil ve bunu isteyen telefonun dili. Kapalıysa yalnızca siz istediğinizde. (3.6.0) |
| `setup_show` | `first` | Kurulum asistanını göster: `first` (Yalnızca ilk seferde), `always` (Her başlatmada), `never` (Asla). En önemli ayarları adım adım gezer. Bilgisayarla birlikte başlarken ve güncellemeden sonra asla kendiliğinden açılmaz. (2.9.1) |
| `steam_path` | otomatik | Steam klasörü |
| `steam_library` | `steamclient` | `steamclient` = Steam'in kendi `steamclient64.dll` dosyası (önerilen); `game` = hata ayıklama: bir oyunun `steam_api64.dll` dosyası, yoksa Steam'inki. Eski `auto` değeri `steamclient` olur |
| `check_updates` | açık | `update_mode` = `off`: Yine de yeni sürümleri ara ve yalnızca haber ver |
| `update_mode` | `load` | Otomatik güncellemeler: `off` = Kapalı, `load` = Yalnızca indir ve güncelleme hazır olunca haber ver (önerilir), `auto` = Kendiliğinden kur, çalışan oyunlar devam etsin (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | Program başlarken güncelleme ara / Çalışırken güncelleme ara: `every` = Belirli aralıklarla (önerilir), `push` = Yeni sürüm çıkar çıkmaz (push) (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | Arama aralığı (1–999) / Birim: `minutes` = dakika, `hours` = saat, `days` = gün, `weeks` = hafta, `months` = ay (30 gün) (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | Push: güvenlik için yine de arama aralığı (saat) / Push: mesajdan sonra rastgele bekleme, en fazla (saniye) (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | Uygun an: `unused` = Bu programı bir süre kullanmadığımda (önerilir), `away` = Bilgisayar başında kimse yokken (fare ve klavye boşta), `no_games` = Burada hiçbir oyun çalışmıyorken, `start` = Yalnızca program başladıktan hemen sonra, `now` = İndirilir indirilmez / Kullanılmadan bu kadar bekle (dakika) (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | Yalnızca günün belirli saatlerinde kur / Başlangıç (saat, 0-23) / Bitiş (saat, 0-23) (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | Bu kadar önce haber ver (saniye, 0 = hiç) / “Sonra” şu demek: şu kadar sonra yeniden (saat) / Sonrasında neyin kurulduğunu söyle (1.7.7) |
| `qt_update_note` | `system` | Güncelleme bildirimlerini göster: `system` = Windows bildirimi olarak, `window` = Program penceresinde, `both` = İkisi de. Windows bildirimi göstermezse (kapalı, odak oturumu), pencerede görünür. (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | Başlık çubuğunda güncelleme düğmesi / Başlık çubuğunda değişiklikler düğmesi (2.3.5) |
| `qt_title_click` | `now` | “v… sürümüne geç” tıklanınca: `now` = Hemen günceller, `window` = Önce yenilikleri gösterir (2.3.5) |
| `qt_update_card` | true | Pencere güncelleme için kaybolduğunda küçük kart. Güncellemenin sürdüğünü söyler. Pencere gizli veya simge durumundaysa gösterilmez. (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | Yalnızca en az bu kadar süredir yayında olan sürümleri kur (saat) / İki otomatik güncelleme arasında en az bu kadar süre bırak (saat) (1.7.7) |
| `update_unfinished` | `previous` | En yeni sürüm hâlâ hazırlanıyorsa: `previous` = Tamamlanmış en yeni sürümü al (önerilen), `wait` = En yeni sürümü bekle, `early` = Bu bilgisayarın dosyası gelir gelmez al (1.7.1) |
| `update_pending_minutes` | 15 | Sürüm hazırlanırken yeniden bakma aralığı (dakika) (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | Değişiklik günlüğünün dili ("" = Programla aynı) / Değişiklik günlüğü: telefon uygulamasını da göster / Değişiklik günlüğü: yeni testlerle ilgili satırları da göster (1.7.1) |
| `update_back_updates` | "stay" | Eski sürüme dönüşten sonra otomatik güncellemeler: `stay` = Kapalı, ama yeni sürümleri haber ver / `quiet` = Kapalı, yeni sürüm de aranmasın / `keep` = Olduğu gibi bırak (hemen yeni sürüme geri çekebilir) (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | Eski sürüme dönmeden önce ayarları ve listeleri kopyala / Bu kopyalardan kaç tane saklansın, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | Sizin başlattığınız kurulum, programı çalışırken güncelleyebilir: oyunlar sürer, program kendiliğinden yeniden başlar. Kapalı: kurulum eskisi gibi sorar ve önce programı kapatır. O zaman oyunlar durur. / Kurulum için en fazla bekleme (dakika), 1–60 (1.7.3) |
| `autostart` | kapalı | bilgisayarla birlikte başlat (sürüm başına bir oturum açma kaydı) |
| `autostart_resume` | açık | yeniden başlatmadan sonra çalışan modlara devam et |
| `autostart_minimized` | açık | bilgisayarla başlarken simge durumunda başlat |
| `autostart_delay` | 60 | devam etmeden önce oturum açtıktan sonra beklenecek saniye (0–900); Steam'i de bekler |
| `start_order` | `staged` | `staged` = önce pencere ve genel bakış, gerisi sırayla, `together` = hepsi birden (2.0.4) |
| `start_wait_seconds` | `3` | `staged`: genel bakış geldikten sonra beklenecek saniye (0–120) |
| `start_pause_seconds` | `2` | `staged`: iki bölüm arasındaki saniye (0–60) |
| `start_limit_seconds` | `90` | `staged`: bu kadar saniye sonra genel bakış olmadan devam et (10–600) |
| `start_pages` | `quiet` | Genel bakışın ardındaki sayfalar: `quiet` = Başlangıçtan sonra sakin bir anda hazırla (önerilir) · `needed` = Yalnızca ben açınca (bellek tasarrufu) · `together` = Hepsi pencere görünmeden önce (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: Sonraki sayfadan önce farenin durma süresi (saniye) (0–30) (2.5.6) |
| `close_action` | sor | pencerenin X'i ne yapar: `ask` (sor), `tray` (saatin yanında çalışmaya devam) veya `quit` (çık) |
| `minimize_to_tray` | kapalı | Simge durumuna küçült düğmesi de pencereyi saatin yanına gizler |
| `tray_always` | açık | Program çalıştığı sürece saatin yanındaki simgeyi her zaman göster (1.8.7) |
| `tray_keep_shown` | açık | Simgeyi görev çubuğu ayarlarında açık tut (2.7.0) |
| `remember_window` | açık | son seferki gibi aynı monitörde, aynı yerde ve boyutta, büyütülmüş/tam ekran açılır |
| `stop_all_buttons` | `both` | Penceredeki düğmeler (1.9.7): `both` = İkisi de (önerilen) / `stop` = Yalnızca "Her şeyi durdur" / `quit` = Yalnızca "Her şeyi durdur ve çık" / `none` = Hiçbiri (saatin yanındaki menüde kalır) |
| `stop_all_hold` | `manual` | Sonrasında otomatik başlatmalar: `manual` = Ben bir şey başlatana kadar beklesin (önerilen) / `minutes` = Belirli bir süre beklesin / `none` = Hemen serbest (bir zamanlama yeniden başlatabilir) |
| `stop_all_hold_minutes` | 60 | Bekleme dakikası |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | "Her şeyi durdur" neyi durdurur: `playtime` = Oyun süresi / `achievements` = Başarımlar / `free` = Free Packages / `cards` = Takas kartları / `tools` = Pazar, anahtarlar ve lisans temizliği / `events` = Etkinlik yardımcısı / `pictures` = Mağaza resimlerinin yüklenmesi / `scans` = Aramalar (katalog, ücretsiz liste, fiyatlar, istek listesi) |
| `stop_all_ask` | `never` | Durdurmadan önce sor: `never` = Asla, tek tık yeter (önerilen) / `running` = Yalnızca bir şey çalışıyorsa / `always` = Her zaman |
| `stop_quit_ask` | `never` | Durdurup çıkmadan önce sor: `never` = Asla, tek tık yeter (önerilen) / `running` = Yalnızca bir şey çalışıyorsa / `always` = Her zaman |
| `stop_quit_wait_seconds` | 15 | Oyunların düzgün kapanması için saniye |
| `stop_quit_resume` | açık | Sonraki otomatik başlatma çalışanlara devam eder |
| `stop_quit_server` | açık | Arka plandaki sunucu modunu da kapat |
| `ui_window` | `qt` | Python (1.5.8 – 2.2.7): hangi pencerenin açıldığı. 2.2.8'dan beri etkisiz, yalnızca Qt penceresi var |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8): tasarım, kendi renklerin ve dolaşan ışık (yer, tür, renkler, hız, genişlik …) |
| `rgb_sync` (2.0.9) | kapalı | Python: PC aydınlatmasını uygulamayla eşitle. Deneysel: henüz gerçek RGB cihazlarla denenmedi. Sende çalışsa da çalışmasa da lütfen bir GitHub issue ile bize yaz. |
| `rgb_source` | `auto` | Bağlantı: `auto` = Otomatik: OpenRGB, yoksa Windows, `openrgb` = Yalnızca OpenRGB, `windows` = Yalnızca Windows dinamik aydınlatması |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | OpenRGB sunucusunun adresi / OpenRGB sunucusunun bağlantı noktası |
| `rgb_effect` | `app` | Efekt: `app` = Penceredeki gibi, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | Renkler: `app` = Penceredeki gibi, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | Işığın dağılımı: `device` = Her cihaz tam bir tur gösterir, `chain` = Tek bir ışık tüm cihazlardan geçer, `same` = Tüm lambalar aynı renkte |
| `rgb_when` | `always` | PC ne zaman ışıldasın: `always` = Her zaman, `window` = Yalnızca bu pencere öndeyken, `games` = Yalnızca oyunlar çalışırken |
| `rgb_brightness` | 100 | Parlaklık (yüzde), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | Tur başına saniye (0 = penceredeki gibi) / Saniyedeki görüntü (30 önerilir) |
| `rgb_reverse` / `rgb_restore` | kapalı / açık | Ters yönde dönsün / Sonra eski aydınlatmayı geri getir |
| `rgb_skip` | [] | Katılan cihazlar: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8): akıcı kaydırma, tam satırlarda durma, tekerlek adımı başına satır, satır yüksekliği, yazı boyutu |
| `qt_font` | `""` | Yazı tipleri – Metnin yazı tipi (3.6.1) |
| `qt_font_title` | `""` | Yazı tipleri – Başlıkların yazı tipi (3.6.1) |
| `qt_font_list` | `""` | Yazı tipleri – Listelerin yazı tipi (3.6.1) |
| `qt_font_mono` | `""` | Yazı tipleri – Kod ve rakamların yazı tipi (3.6.1) |
| `font_folders` | `[]` | Yazı tipleri – Kendi klasörlerim (3.6.1) |
| `font_web` | açık | Yazı tipleri – Yüklenebilen özgür yazı tiplerini göster (3.6.1) |
| `font_shuffle` | `false` | Yazı tipleri – Yazı tipini rastgele değiştir (3.6.6) |
| `font_shuffle_every` | `1` | Yazı tipleri – Değişim aralığı (3.6.6) |
| `font_shuffle_unit` | `"days"` | Yazı tipleri – Birim (3.6.6) |
| `font_shuffle_from` | `"program"` | Yazı tipleri – Hangi yazı tiplerinden (3.6.6) |
| `font_shuffle_parts` | `"one"` | Yazı tipleri – Ne değişsin (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | Yazı tipleri – Hangi türler (3.6.6) |
| `font_shuffle_start` | `false` | Yazı tipleri – Programın her açılışında da (3.6.6) |
| `font_shuffle_fair` | `true` | Yazı tipleri – Hepsine sıra gelmeden hiçbiri iki kez gelmesin (3.6.6) |
| `font_shuffle_tell` | `true` | Yazı tipleri – Şimdi hangi yazı tipi olduğunu kısaca söyle (3.6.6) |
| `font_favourites` | `[]` | Yazı tipleri – Favoriler (3.6.6) |
| `font_sample` | `""` | Yazı tipleri – Deneme metnin (3.6.6) |
| `font_sample_size` | `22` | Yazı tipleri – Deneme metnin (px) (3.6.6) |
| `font_sample_list` | `false` | Yazı tipleri – Listede de (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9): listelerin ve tüm pencerenin yüzde olarak yakınlaştırması, adlı menü |
| `qt_zoom_snap` | `true` | Yakınlaştırma adımları tam satırlara oturur (önerilir) (3.0.5) |
| `qt_zoom_rows` | `1` | Yakınlaştırma adımı başına satır farkı (1 önerilir), 1–5 (3.0.5) |
| `review_top` | 8 | Yılın özeti: Görev listesindeki oyunlar (3–12) (Python, 1.9.8) |
| `review_ach_runs` | açık | Yılın özeti: Yalnızca başarım açan çalışmaları say (Python, 1.9.8) |
| `review_names` | açık | Yılın özeti: Oyun adlarını göster (kaydedilen resimlerde de) (Python, 1.9.8) |
| `review_humor` | açık | Yılın özeti: Esprili referans mektubu (Python, 1.9.8) |
| `review_animate` | açık | Yılın özeti: Sayfalar ve damga hareketli (Python, 1.9.8) |
| `review_remind` | açık | Yılın özeti: Yılbaşı civarında hatırlat (Python, 1.9.8) |
| `review_steam` | açık | Yılın özeti: Steam Replay sayılarını gösteren sayfa. Yılın özetini açtığında Replay’ini Steam’den ister. Hiçbir şey kaydedilmez. (2.6.8) |
| `review_steam_compare` | açık | Yılın özeti: Uygulamanın sayılarını yanında göster (2.6.8) |
| `review_steam_months` | açık | Yılın özeti: Aylık saatler, Steam’in sayımı (2.6.8) |
| `review_steam_top` | 5 | Yılın özeti: En çok oynananlar, Steam’in sayımı (0–10) (2.6.8) |
| `review_steam_open` | `browser` | Yılın özeti: Steam’in sayfasını aç: `browser` = tarayıcıda, `steam` = Steam’de (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / açık | Python: Kayma hissi: `direct` = Hemen başlar, yumuşak biter (önerilir), `soft` = Yumuşak başlar ve biter / Çizilen satırları hazır tut (daha akıcı kaydırma, önerilir) (1.7.2) |
| `row_numbers` | açık | Python: Oyun listelerinin satırlarını numaralandır (yalnızca kaydırırken yol gösterir, sıralama yapmaz) (1.7.6) |
| `test_appid` | 480 | test düğmesi için oyun |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | açık / kapalı / kapalı | Geçmeden önce sor / Giriş adlarını göster / Girişi hatırlanmayan hesaplara da izin ver (Steam parolayı sorar) |
| `account_after` | `none` (`same`, `last`) | Steam hesapları – Geçişten sonra: `none` = Hiçbir şey başlatma, `same` = Önceden çalışanlara devam et, `last` = O hesapta son çalışanı başlat |
| `account_parts` | `lists, free, targets, library` | Her hesap için ayrı: `lists` = Tamamlanan oyunlar, `free` = Free Packages geçmişi, `targets` = Oynama süresi ve başarım ayarları, `library` = Hariç tutulanlar ve kütüphane filtreleri |
| `account_start_steam` / `account_silent` / `account_go_online` | açık / açık / açık | Sonra Steam'i yeniden başlat / Steam'i simge durumunda başlat / Hesap için Steam'in çevrimdışı modunu kapat |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | kapalı / 60 / 120 / 10 | Kapanmazsa Steam'i zorla sonlandır (bulut kayıtları eksik kalabilir) / Steam'in kapanması için beklenecek saniye / Giriş için beklenecek saniye / Saklanacak yedek sayısı (0 = hepsi) |
| `shots_show` | `all` | Ekran görüntüleri: `all` = Tüm resimler, `local` = Yalnızca yüklenmemiş olanlar, `uploaded` = Yalnızca yüklenmiş olanlar, `unlisted` = Yalnızca Steam'in listesinde olmayanlar |
| `shots_sort` | `newest` | Ekran görüntüleri – Sıralama: `newest` = Önce en yeni, `oldest` = Önce en eski, `largest` = Önce en büyük, `smallest` = Önce en küçük |
| `shots_double` / `workshop_double` | `open` / `web` | Çift tıklama: `open` = Aç, `folder` = Klasörü aç, `steam` = Steam'in ekran görüntüsü yöneticisi / `web` = Atölye sayfası, `steam` = Steam'de aç, `folder` = Klasörü aç |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / açık / kapalı | Önizleme genişliği (piksel) / Sayfa açılınca oku / Bu bilgisayardaki tüm Steam hesaplarını göster |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / açık / açık | Dışa aktarma: `zip` = Tek ZIP dosyası, `folder` = Klasör / Dosyaları oyuna ve tarihe göre adlandır / Her oyun için ayrı klasör |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Resim ekleme: `file` = Dosyanın tarihini kullan, `now` = Bugünün tarihini kullan / JPG kalitesi (yüzde) / En uzun kenar (piksel, 0 = Steam'in izin verdiği kadar) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Yedek klasörü / Saklanacak yedek sayısı (0 = hepsi) |
| `workshop_show` / `workshop_titles` | `all` / açık | Atölye: `all` = Tüm öğeler, `outdated` = Yalnızca güncelleme bekleyenler, `problems` = Yalnızca sorunlu olanlar, `orphan` = Yalnızca yüklü olmayan oyunlar / Adları ve en yeni sürümleri Steam'e sor |
| `event_mode` | `remind` (`off`, `auto`) | Steam etkinlikleri – Uygulama ne yapabilir: `off` = Hiçbir şey, `remind` = Yalnızca hatırlat (Steam'de hiçbir şeyi değiştirmez), `auto` = Kuyruğu kendisi gezsin ve ücretsiz öğeleri alsın |
| `event_queue_type` | `new` (`soon`, `releases`) | Steam etkinlikleri – Hangi kuyruk: `new` = Sizin için yeni, `soon` = Yakında, `releases` = Tüm yeni çıkanlar |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | açık / kapalı / açık / açık / açık | Steam etkinlikleri – İndirim bunun için bir şey veriyorsa keşif kuyruğunu gez / İndirim yokken de (bir şey kazandırmaz) / İndirimde varsa günün ücretsiz çıkartmasını al / Bu bilgisayarda ileti / Telefonda ileti |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Steam etkinlikleri – İki denetim arasındaki saat [1–48] / Günün bu saatinden önce değil (0–23) [0–23] / Günde en fazla kuyruk [1–10] / Oyun başına saniye olarak ara [1–60] / Şu kadar gün önce duyur (0 = yalnızca başlangıçta) [0–14] / Bitişten şu kadar gün önce uyar (0 = asla) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Steam etkinlikleri – Şunları bildir: `sale` = Büyük bir indirimin başlangıcı, `open` = Bugün hâlâ açık olan öğeler, `ending` = Açık öğeleri olan bir indirimin sonu, `awards` = Steam Awards, `nextfest` = Ücretsiz demolarla Next Fest, `fest` = Temalı festivaller |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | açık / açık / açık / açık / açık | Diğer mağazalardaki ücretsiz oyunlar – Diğer mağazalardaki ücretsiz oyunlara bak / Duyurulan oyun başladıktan kısa süre sonra yeniden bak / Duyurulan oyunları da göster / Bu bilgisayarda ileti / Telefonda ileti |
| `gw_stores` | `epic, gog, prime` | Diğer mağazalardaki ücretsiz oyunlar – Mağazalar: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | Diğer mağazalardaki ücretsiz oyunlar – Bildirilecekler: `new` = yeni ücretsiz oyunlar, `ending` = yakında biten teklifler, `next` = duyurulan oyunlar |
| `gw_hours` / `gw_end_hours` | 6 / 6 | Diğer mağazalardaki ücretsiz oyunlar – Bakma aralığı (saat) [1–168] / "Yakında bitiyor" sınırı (bitişten önce saat) [1–72] |
| `gw_prime_days` | 34 | Diğer mağazalardaki ücretsiz oyunlar – Prime oyunlarını listede tut (gün) [7–120]. Amazon yalnızca oyunun başladığı günü belirtir, bitişi asla. Bu kadar gün sonra oyun listeden çıkar; yine de hâlâ alınabilir olabilir. |
| `gw_extras` / `gw_hide_done` | kapalı / kapalı | Diğer mağazalardaki ücretsiz oyunlar – Ücretsiz ek içerikleri de göster (DLC) / Zaten sahip olduklarımı gizle |
| `gw_country` | – | Diğer mağazalardaki ücretsiz oyunlar – Mağaza ülkesi. İki harf, para birimini belirler (DE = euro). |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | açık / açık / açık / açık | Çıkış takvimi – İstek listesindeki çıkış tarihlerini takip et / Planlanan çıkış saatinden kısa süre sonra yeniden bak / Bu bilgisayarda ileti / Telefonda ileti |
| `cal_tell` | `soon, out, moved, dated` | Çıkış takvimi – Bildirilecekler: `soon` = Çıkışı yakın, `out` = Çıktı, `moved` = Tarih değişti, `dated` = Tarih açıklandı |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | Çıkış takvimi – Bu kadar gün önce hatırlat [1–60] / Ek hatırlatma, gün önce (0 = yok) [0–180] / Hatırlatmalar şu saatten önce olmasın [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | açık / açık / açık / açık | Çıkış takvimi – DLC, film müziği ve yazılımlar da / Erken erişim çıkışları da / Yalnızca ayı, çeyreği ya da yılı belli olan oyunlar da / Hiç tarihi olmayan oyunlar da |
| `cal_hours` / `cal_past_days` | 12 / 30 | Çıkış takvimi – Bakma aralığı (saat) [1–168] / Çıkan oyunları şu kadar gün daha göster [0–365] |
| `cal_view` | `month` | Çıkış takvimi – Takvim şöyle açılır: `month` = Ay, `list` = Liste |
| `cal_week` | `auto` | Çıkış takvimi – Hafta şu günle başlar: `auto` = Sistemdeki gibi, `monday` = Pazartesi, `sunday` = Pazar |
| `gn_on` | açık | Oyunlarının haberleri – Oyunlarımın haberlerini topla (3.2.4) |
| `gn_games` | `all` | Oyunlarının haberleri – Bakılacak oyunlar: `all` = kütüphanedeki tüm oyunlar / `played` = oynadığım oyunlar / `recent` = son iki haftanın oyunları (3.2.4) |
| `gn_notify` | `star` | Oyunlarının haberleri – Haberlerini bildir: `off` = hiçbir oyunun / `star` = yıldızlı oyunların / `recent` = son iki haftanın ve yıldızlı oyunların / `played` = oynadığım tüm oyunların / `all` = tüm oyunların (3.2.4) |
| `gn_tell` | `patch, news` | Oyunlarının haberleri – Bildirilecekler: `patch` = Yama notları / `news` = Haberler / `press` = Basın (3.2.4) |
| `gn_hours_recent` | 6 | Oyunlarının haberleri – Yıldızlı ve son iki haftanın oyunları: her (saat) [1–168] (3.2.4) |
| `gn_hours_played` | 24 | Oyunlarının haberleri – Oynadığım diğer oyunlar: her (saat) [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | Oyunlarının haberleri – Geri kalan hepsi: her (saat) [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | Oyunlarının haberleri – Steam'e saatte en fazla soru [10–1200] (3.2.4) |
| `gn_pause` | 2 | Oyunlarının haberleri – İki soru arasındaki ara (saniye) [1–60] (3.2.4) |
| `gn_each` | 5 | Oyunlarının haberleri – Oyun başına en yeni yazılar [1–20] (3.2.4) |
| `gn_keep_days` | 90 | Oyunlarının haberleri – Yazılar listeden şu kadar sonra çıkar (gün) [7–730] (3.2.4) |
| `gn_bundle` | 60 | Oyunlarının haberleri – Haberleri tek mesajda topla (dakika, 0 = hemen) [0–1440] (3.2.4) |
| `gn_press` | kapalı | Oyunlarının haberleri – Basın yazıları da (3.2.4) |
| `gn_guess` | açık | Oyunlarının haberleri – "Update 1.2" gibi başlıklar Steam işareti olmasa da yama notu sayılır (3.2.4) |
| `gn_translate` | açık | Oyunlarının haberleri – Varsa çevrilmiş metni göster (3.2.4) |
| `gn_open_reads` | açık | Oyunlarının haberleri – Açmak yazıyı okundu sayar (3.2.4) |
| `gn_unread` | kapalı | Oyunlarının haberleri – Yalnızca okunmamışlarla başla (3.2.4) |
| `gn_view` | `all` | Oyunlarının haberleri – İlk gösterilecek: `all` = Tümü / `patch` = Yama notları / `news` = Haberler / `press` = Basın (3.2.4) |
| `gn_desktop` | açık | Oyunlarının haberleri – Bu bilgisayarda ileti (3.2.4) |
| `gn_phone` | açık | Oyunlarının haberleri – Telefonda ileti (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | açık / açık / açık | Tuzak teli – Oyun süresini izle (önerilir) / Steam oyun süresi eklemezse haber ver / Uygulama ve Steam farklı saat gösterirse haber ver |
| `tripwire_minutes` | 120 | Tuzak teli – Uyarıdan önce yeni süre olmadan geçen dakika (30–1440, önerilen 120) |
| `tripwire_diff_hours` | 3 | Tuzak teli – İzin verilen saat farkı (0,5–100, önerilen 3) |
| `tripwire_check_minutes` | 10 | Tuzak teli – Steam'e … dakikada bir sor (5–120, önerilen 10) |
| `tripwire_confirm` | 3 | Tuzak teli – Uyarıdan önce art arda kontrol (1–20, önerilen 3) |
| `tripwire_repeat_hours` | 24 | Tuzak teli – Aynı sorunu … saat sonra yeniden hatırlat (0 = asla, önerilen 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | açık / açık / açık / açık | Tuzak teli – Steam'in olağan gecikmesini öğren, gerekirse daha uzun bekle (önerilir) / Düzeldiğinde de haber ver / Bu bilgisayarda ileti / Telefonda ileti |
| `tripwire_restart` | açık | Tuzak teli – Steam'in artık saymadığı oyunu kapatıp yeniden başlat (2.8.6) |
| `tripwire_catch_up` | açık | Tuzak teli – Steam'de eksik olan süreyi telafi et (2.8.6) |
| `tripwire_tries` | 2 | Tuzak teli – Uygulama vazgeçmeden önce oyun başına deneme (2.8.6) |
| `tripwire_done_minutes` | 30 | Tuzak teli – Biten oyunlar: izin verilen fark (dakika) (2.8.6) |
| `tripwire_ignore` | boş | Tuzak teli – Bu oyunları hiç kontrol etme (virgülle ayrılmış AppID) |
| `dice_state` | `any` | Bugün ne oynasam? – Hangi oyunlar (2.8.0): `any` = hepsi, `new` = hiç doğru dürüst oynanmamış, `started` = başlanmış, `forgotten` = unutulmuş |
| `dice_players` | `any` | Bugün ne oynasam? – Kim oynuyor: `any` = fark etmez, `solo` = tek başına, `coop` = birlikte (eşli), `couch` = aynı koltukta, `multi` = çok oyunculu |
| `dice_installed` / `dice_genres` | `any` / `[]` | Bugün ne oynasam? – Kurulu: `any`, `yes`, `no` / Oyun türü |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | Bugün ne oynasam? – En fazla … saatte biter [0–500] / En az … saatte biter [0–500] / En az % … olumlu inceleme [0–100]; 0 = fark etmez |
| `dice_count` | 1 | Bugün ne oynasam? – Atış başına oyun [1–6] |
| `dice_weight` | `equal` | Bugün ne oynasam? – Daha sık çıkar: `equal` = hepsi eşit, `new` = az oynanmış, `reviews` = iyi puanlı, `short` = çabuk biten, `forgotten` = uzun süredir oynanmamış |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | Bugün ne oynasam? – “Hiç oynanmamış” sınırı: … saat [0–100] / “Unutulmuş”: … gün oynanmayınca [1–3650] / Son … öneriyi tekrarlama [0–500] |
| `dice_real` / `dice_free` / `dice_family` | açık / açık / açık | Bugün ne oynasam? – Yalnızca gerçek oynamayı say: bu uygulamanın biriktirdiği süreyi düş / Ücretsiz oyunlar da / Steam ailesindeki oyunlar da |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | kapalı / kapalı / kapalı / kapalı / kapalı / açık | Bugün ne oynasam? – Programlar da / Araçlar da / Demolar da / Müzikler ve diğer ekler de / Bilgisi eksik oyunlar da / Zarı yuvarla |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | Yakalama hesaplayıcısı – Günlük saatlerim (3.0.8): `nonstop` = gece gündüz, `weeks` = son iki haftadaki gibi, `own` = kendi sayım [1–24] |
| `chase_lead` | 1 | Yakalama hesaplayıcısı – Geçilmiş sayılmak için gereken fark (saat) |
| `chase_still` / `chase_same` / `chase_nonstop` | açık / açık / açık | Yakalama hesaplayıcısı – Bu durumları göster: Durursa / Böyle devam ederse / 7/24 çalıştırırsa |
| `chase_sort` | `hours` | Yakalama hesaplayıcısı – Sıra: `hours` = önce en çok saat, `soon` = önce en erken geçilecek |
| `chase_refresh_hours` | 12 | Yakalama hesaplayıcısı – Herkese açık profilleri … saat sonra yeniden oku (0 = yalnızca düğmeyle) |
| `chase_game` / `chase_rivals` | 0 / `{}` | Yakalama hesaplayıcısı – Oyun ara (AppID) / Oyuncu |
| `dice_conds` / `dice_match` | `[]` / `all` | Bugün ne oynasam? – Kendi koşullarım / Bir oyun şunları karşılarsa uyar:: `all` = tüm koşullar, `any` = en az bir koşul |
| `dice_never` / `dice_last` | `[]` / `[]` | Bugün ne oynasam? – Asla önerilmeyenler (AppIDs) / Son … öneriyi tekrarlama (AppIDs) |
| `awake_on` | açık | Bilgisayar uykusu – Bir şey çalışırken bilgisayarı uyanık tut (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | Bilgisayar uykusu – Şunlar için uyanık tut: `playtime` = Oynama süresi, `achievements` = Başarımlar, `free` = Ücretsiz paketler, `cards` = Kart toplama |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | kapalı / açık / kapalı / kapalı | Bilgisayar uykusu – Ekranı da açık tut / Bir şey yalnızca beklerken de (kendi oyununuz, zamanlama, internet, Steam) / Yalnızca yeni oyun beklerken de / Pilde de |
| `awake_battery_min` | 30 | Bilgisayar uykusu – Pilde yalnızca şuna kadar (yüzde) [5–100] |
| `inv_on` | kapalı | Arkadaşlara görünmez – Oyunlar çalışırken beni arkadaşlardan gizle (3.2.9) |
| `inv_status` | `invisible` | Arkadaşlara görünmez – Bu sıradaki durum: `invisible` = Görünmez, sohbet çalışır (önerilen) / `offline` = Çevrimdışı, sohbet yok (3.2.9) |
| `inv_after` | `before` | Arkadaşlara görünmez – Sonraki durum: `before` = Önceki gibi (önerilen) / `online` = Çevrimiçi / `away` = Dışarıda / `busy` = Meşgul / `nothing` = Gizli kal (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | Arkadaşlara görünmez – Şunlarda gizle: `playtime` = Oynama süresi / `achievements` = Başarımlar / `cards` = Kart toplama (3.2.9) |
| `inv_paused` | açık | Arkadaşlara görünmez – Duraklatmalarda da gizli kal (3.2.9) |
| `inv_own` | kapalı | Arkadaşlara görünmez – Kendim oynarken beni göster (3.2.9) |
| `inv_delay` | 60 | Arkadaşlara görünmez – Son oyundan sonra dönüş (saniye) [0–3600] (3.2.9) |
| `inv_respect` | açık | Arkadaşlara görünmez – Bu arada durumumu değiştirdiysem dokunma (3.2.9) |
| `inv_strict` | kapalı | Arkadaşlara görünmez – Oyunları yalnızca gizlendiğimde başlat (3.2.9) |
| `inv_window` | kapalı | Arkadaşlara görünmez – Yalnızca belirli saatlerde (3.2.9) |
| `inv_from` | 8 | Arkadaşlara görünmez – Başlangıç (saat) [0–23] (3.2.9) |
| `inv_to` | 18 | Arkadaşlara görünmez – Bitiş (saat) [0–23] (3.2.9) |
| `inv_tell` | `trouble` | Arkadaşlara görünmez – Bilgisayar ve telefonda bildirim: `trouble` = Yalnızca sorun olursa / `all` = Her seferinde / `none` = Hiçbir zaman (3.2.9) |
| `after_action` | `none` | Bilgisayar uykusu – Her şey bitince: `none` = Açık kalsın, `sleep` = Uyku, `hibernate` = Hazırda beklet, `shutdown` = Kapat |
| `after_parts` | `playtime, achievements, free, cards` | Bilgisayar uykusu – Şunlar bitmiş olmalı |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | Bilgisayar uykusu – Fare ve klavyeye dokunulmayan süre (dakika, 0 = bakma) [0–240] / İptal için geri sayım (saniye) [30–3600] / "Sonra" bekleme süresi (dakika) [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | kapalı / açık / kapalı | Bilgisayar uykusu – Zamanlama saatlerinin sonu bitmiş sayılır / Başka bir program bilgisayarı uyanık tutarken bekle (film, indirme) / Her seferinde (yoksa yalnızca bir kez, sonra yine açık kalır) |
| `after_window` / `after_from` / `after_to` | kapalı / 22 / 7 | Bilgisayar uykusu – Yalnızca belirli saatlerde / Başlangıç (saat) / Bitiş (saat) |
| `after_desktop` / `after_phone` | açık / açık | Bilgisayar uykusu – Bu bilgisayarda ileti / Telefonda ileti |
| `cost_on` | açık | Elektrik maliyeti – Elektrik maliyetini göster (3.0.9) |
| `cost_watts` | 60 | Elektrik maliyeti – Idle sırasında bilgisayarın tüketimi (watt) [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | Elektrik maliyeti – kWh başına fiyat [0–10000] / Para birimi (3.0.9) |
| `cost_anyway` | `never` | Elektrik maliyeti – Bilgisayar zaten açık olur muydu?: `never` = Hayır, yalnızca idle için çalışıyor, `hours` = Evet, belirli saatlerde, `always` = Evet, her zaman (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | Elektrik maliyeti – Zaten açık, başlangıç (saat) / Zaten açık, bitiş (saat) (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | Elektrik maliyeti – Şu günlerde: `0` = Pzt, `1` = Sal, `2` = Çar, `3` = Per, `4` = Cum, `5` = Cmt, `6` = Paz (3.0.9) |
| `cost_extra_watts` | 5 | Elektrik maliyeti – Bilgisayar zaten açıkken idle'ın ek tüketimi (watt) [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | Elektrik maliyeti – Neler sayılır: `playtime` = Oynama süresi, `achievements` = Başarımlar (3.0.9) |
| `cost_main` | `month` | Elektrik maliyeti – Büyük sayı: `today` = Bugün, `week` = Son 7 gün, `month` = Bu ay, `year` = Bu yıl, `all` = Kaydedilenlerin tümü (3.0.9) |
| `cost_night` | kapalı | Elektrik maliyeti – Belirli saatlerde ikinci fiyat (gece tarifesi) (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | Elektrik maliyeti – kWh başına ikinci fiyat [0–10000] / İkinci fiyat başlangıcı (saat) / İkinci fiyat bitişi (saat) (3.0.9) |
| `net_watch` | açık | İnternet kesintisi – İnternetin kesildiğini fark et (önerilir) (2.5.1) |
| `net_check_minutes` | 1 | İnternet kesintisi – İnterneti her … dakikada bir denetle (1–60, önerilen 1) (2.5.1) |
| `net_compare` | açık | İnternet kesintisi – Sonra Steam ile karşılaştır (önerilir) (2.5.1) |
| `net_compare_minutes` | 120 | İnternet kesintisi – Steam'in bildirmesi için dakika (30–720, önerilen 120) (2.5.1) |
| `net_catch_up` | açık | İnternet kesintisi – Eksik oyun süresini ve başarımları telafi et (önerilir) (2.5.1) |
| `net_min_minutes` | 2 | İnternet kesintisi – Yalnızca şu kadar dakikadan uzun kesintileri bildir (0–120, önerilen 2) (2.5.1) |
| `net_note_back` | açık | İnternet kesintisi – İnternet gelince haber ver (önerilir) (2.5.1) |
| `net_note_result` | açık | İnternet kesintisi – Karşılaştırma sonucunu bildir (önerilir) (2.5.1) |
| `net_board` | açık | İnternet kesintisi – Sonucu telefon uygulamasında bir kez göster (önerilir) (2.5.1) |
| `net_desktop` | açık | İnternet kesintisi – Bu bilgisayarda ileti (2.5.1) |
| `net_phone` | açık | İnternet kesintisi – Telefonda ileti (2.5.1) |
| `net_keep` | açık | İnternet kesintisi – İnternet kesintilerinin geçmişini sakla. Her kesinti; başlangıcı, bitişi, süresi ve Steam karşılaştırmasının sonucuyla bu PC'nin önbellek veritabanına yazılır. PC ve telefon bunu "İnternet ve IP adresleri" altında gösterir. (2.8.5) |
| `net_keep_days` | 365 | İnternet kesintisi – Kesintileri sakla (gün). 0 = süresiz. En fazla en yeni 5.000 kesinti saklanır. (2.8.5) |
| `net_keep_short` | açık | İnternet kesintisi – Bildirimsiz kısa kesintileri de kaydet (2.8.5) |
| `net_public_ip` | açık | İnternet kesintisi – İnternetteki adresi öğren. Bu PC'nin hangi adresten geldiğini Cloudflare'e sorar; yalnızca biri PC'de veya telefonda genel bakışa baktığında. Başka bir şey gönderilmez. (2.8.5) |

## Kütüphane
| Anahtar | Varsayılan | Anlamı |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | açık | kütüphane sayılanlar |
| `include_demos` | kapalı | Demolar. Kapalı: nasıl başlatılırsa başlatılsın hiçbir demo oynama süresi almaz. Neyin demo olduğunu adı değil, Steam'in kendisi söyler. (4.0.6) |
| `include_unclear` | kapalı | Steam'in tanımlamadığı ürünler. Steam bunların demo olup olmadığını söylemiyor. Bu kapalı olduğu sürece oynama süresi almazlar. (4.0.6) |
| `extra_appids` | boş | elle eklenen AppID'ler |
| `excluded` | hile korumalı oyunlar | asla başlatılmaz |
| `hidden_games` | `[]` | Gizli oyunlar (AppIDs) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | Şuralarda gizle: `library` = Oynama süresi ve başarımlar, `tools` = İstatistikler, raporlar ve araçlar, `files` = Kayıtlar, ekran görüntüleri ve Atölye, `phone` = Telefon uygulamaları, ses ve yapay zekâ (3.2.2) |
| `hide_running` | off | Gizli bir oyunu çalıştığı sürece göster (3.2.2) |
| `hide_alone` | off | Gizli oyunlarda saat kazanma ve başarım açma (3.2.2) |
| `hide_sums` | on | Gizli oyunları toplamlara ve ilerlemeye kat (3.2.2) |
| `hide_note` | on | Listenin altında kaç oyunun gizli olduğunu göster (3.2.2) |
| `auto_refresh_minutes` | 3 | çalışırken kütüphaneyi yeniden yükle, 0 = kapalı |
| `watch_for_new_games` | açık | bitirmek yerine bekleme modu |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | açık / açık / açık | Oyun resimleri – Kütüphane listesinde resimleri göster / Yeni oyunların resmini Steam'de ara / Eksikleri SteamGridDB'den tamamla (1.6.8) |
| `sgdb_key` | boş | SteamGridDB anahtarı. Ücretsiz: orada Steam ile giriş yapın ve anahtarı API sayfasından kopyalayın. Şifreli olarak saklanır. |
| `pic_sgdb_style` | `any` | SteamGridDB resimlerinin tarzı: `any` = En yüksek puanlı, her tarz, `alternate` = Farklı görsel, `blurred` = Bulanık arka plan, `white_logo` = Beyaz logo, `material` = Düz ve sade, `no_logo` = Logosuz |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | kapalı / kapalı | Şaka resimlerine izin ver / Yetişkin olarak işaretlenen resimlere izin ver |
| `pic_retry_days` | 14 | Eksik resimleri yeniden arama süresi (gün), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | açık / açık / 256 | Python: Başlangıçtan sonra kayıtlı tüm resimleri belleğe al (önerilir) / Tüm kütüphanenin eksik resimlerini arka planda Steam'den al (önerilir) / Resimler için bellek (MB, 256 önerilir), 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | açık | Mağaza aramasında ve Free Packages'ta da resimleri göster (1.7.4) |
| `spic_on` / `spic_paused` | kapalı / kapalı | Tüm Steam mağazasının resimleri / Sizin tarafınızdan duraklatıldı (1.7.4) |
| `spic_scope` | `store` | Hangi resimler: `store` = Tüm mağaza (önce kütüphane ve istek listesi), `library` = Yalnızca kütüphanem, `wishlist` = Yalnızca istek listem (1.7.4) |
| `spic_size` | `normal` | Resim boyutu: `small` = Küçük, 231 x 87 (her biri yaklaşık 12 KB), `normal` = Normal, 460 x 215 (her biri yaklaşık 42 KB, önerilir), `large` = Büyük, 920 x 430 (her biri yaklaşık 95 KB) (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | açık / açık / açık / açık / açık / açık | Oyunların resimleri / DLC resimleri / Demoların resimleri / Yazılımların resimleri / Diğer her şey (müzikler, videolar, modlar, donanım) / Henüz çıkmamış olanlar da (1.7.4) |
| `spic_min_reviews` | 0 | Yalnızca en az bu kadar incelemesi olan oyunlar (0 = hepsi) (1.7.4) |
| `spic_folder` | "" | Bu resimlerin yeri (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | Bu resimler için en fazla yer (GB, 0 = sınırsız) / Sürücüde her zaman boş kalsın (GB) (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | Aynı anda yüklenen resim (6 önerilir) / Saniyede en fazla resim (20 önerilir, Steam sunucularını yormaz) / Hız sınırı (Mbit/sn, 0 = yok) (1.7.4) |
| `spic_when` | `always` | Ne zaman yüklensin: `always` = Her zaman, arka planda (önerilir), `idle` = Yalnızca uygulama başka bir şey yapmıyorken, `window` = Yalnızca belirli saatlerde (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | Başlangıç (saat, 0–23) / Bitiş (saat, 0–23) (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | açık / 90 | Ben oynarken duraklat (önerilir) / Değişen resimlere şu kadar gün sonra bak (0 = asla) (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | açık / açık / açık / açık / açık | Steam ailesi (ödünç oyunlar) (1.6.9) – Steam ailesini oku / Aile (ödünç) / Hiç oynamadığım ödünç alınabilir oyunları da listele / Kütüphanede "Sahibi" sütununu göster / Kimin neyi ne zaman oynadığını oku |
| `family_idle` / `family_achievements` | kapalı / kapalı | Ödünç oyunları çalıştır (oyun süresi) / Ödünç oyunlarda başarımları aç |
| `family_quiet_days` | 14 | Başkaları son … günde oynadıysa oyuna dokunma (0 = kapalı) [0–365] |
| `family_min_copies` | 1 | Yalnızca ailenin en az … kez sahip olduğu oyunlar [1–6] |
| `family_max_parallel` | 0 | Aynı anda ödünç oyun (0 = ayrı sınır yok) [0–32] |
| `family_guard_own_days` | 0 | Başkaları son … günde oynadıysa kendi paylaşılan oyunlarıma da dokunma (0 = kapalı) [0–365] |
| `family_skip_members` | boş | Bu kişilerin oyunlarını asla çalıştırma (Adlar veya SteamID64, virgülle ayrılmış) |
| `family_refresh_hours` | 24 | Steam'e … saat sonra yeniden sor [1–720] |

## Oyun süresi
| Anahtar | Varsayılan | Anlamı |
|---|---|---|
| `skip_above_hours` | 100 | hedef oyun süresi, 0 = hedef yok |
| `hours_per_game` | 12 | çalışma başına üst sınır, 0 = yok |
| `max_parallel` | 30 | aynı anda oyun (1–32) |
| `slot_share` | kapalı | Boş başarım yerlerini oyun süresi için kullan |
| `slot_share_total` | 32 | İki mod için toplam yer (1–32) |
| `slot_share_pick` | `most_left` | Hangi oyun yer açar: `most_left` = Hedefine en uzak olan / `least_left` = Hedefine en yakın olan / `newest` = En son başlatılan / `longest_run` = En uzun süredir çalışan |
| `slot_share_same_game` | açık | Bekleyen oyun zaten çalışıyorsa kendi yerini kullanır |
| `playlist_active` | `""` | Ne çalışsın (2.0.8): `""` = Tüm kütüphane / `@paid` = Yalnızca ücretli oyunlar / `@free` = Yalnızca ücretsiz oyunlar / `@free_first` = Önce ücretsiz, sonra ücretli oyunlar / `@paid_first` = Önce ücretli, sonra ücretsiz oyunlar / `@touch` = Her oyunu birkaç dakika oyna (3.0.3) / `id` = Oynatma listeleri |
| `playlists` | `[]` | Oynatma listeleri: `name`, `games` (≤ 32), `goal` = `endless` (siz durdurana kadar) / `total` (her oyun X saate ulaşana kadar) / `each` (oyun başına X saat, sonra dur) / `app` (ayarlardaki hedef), `hours`, `parallel` (Aynı anda oyun (0 = otomatik)), `order` = `list` (bu listedeki gibi) / `app` (kütüphanenin üstünde seçildiği gibi), `excluded` (Hariç tutulan oyunları da çalıştır) |
| `playlist_paid` | `goal: app` | Yalnızca ücretli oyunlar: `goal`, `hours`, `parallel`, `unsold` (Steam'in artık satmadığı oyunlar da (fiyatı bilinmiyor)) |
| `playlist_split` | `goal: app` | Önce ücretsiz, sonra ücretli oyunlar / Önce ücretli, sonra ücretsiz oyunlar / Yalnızca ücretsiz oyunlar: `goal`, `hours`, `parallel`, `fill` (Alttaki tablo üsttekinin boş bıraktığı yerleri kullanabilir), `unknown` (Fiyatı olmayan oyunlar), `family` (Aileden ödünç alınan oyunlar) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | Her oyunu birkaç dakika oyna: Oyun başına dakika, 1–600 (3.0.3) |
| `touch_games` | `all` | Hangi oyunlar: `all` = Tüm oyunlar birlikte / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | Ek dakika, 0–30. Steam tam dakikaları ve biraz gecikmeyle sayar. Küçük bir payla hedefe kesin ulaşılır. (3.0.3) |
| `touch_parallel` | `0` | Her oyunu birkaç dakika oyna: Aynı anda oyun (0 = otomatik), 0–32 (3.0.3) |
| `run_save_restart` | `all` | Oyunlar çalışırken kaydedince: `all` = Tüm oyunları durdur, sonra yeniden başla / `needed` = Yalnızca süresi değişen oyunları yeniden başlat. Kaydet düğmesi olan ayarlar için geçerlidir. Geçen süre her durumda sayılır. (3.1.6) |
| `plan_active` | `""` | Hangi plan çalışsın: `id` (3.1.7) |
| `plans` | `[]` | Bir plan, art arda çalışan bloklardan oluşur. Her blok hangi oyunların, ne kadar ve hangi sırayla çalışacağını söyler. `name`, `blocks`: `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | Bir görünümün ilk listesi: `all` = Tümü / `open` = Açık / `done` = Bitti / `skipped` = Atlananlar (3.0.3) |
| `list_start_when` | `switch` | Ne zaman seçilsin: `switch` = Bir görünüme her geçişte / `start` = Yalnızca program açılışında, sonra her görünüm listesini hatırlar (3.0.3) |
| `list_start_playtime` | `""` | Bir görünümün ilk listesi – Oynama süresi: `""` = Tüm görünümlerle aynı (3.0.3) |
| `list_start_achievements` | `""` | Bir görünümün ilk listesi – Başarımlar: `""` = Tüm görünümlerle aynı / `checked` = Denetlenen (3.0.3) |
| `list_start_free` | `""` | Bir görünümün ilk listesi – Ücretsiz paketler: `""` = Tüm görünümlerle aynı (3.0.3) |
| `slot_share_resume` | `first` | Duraklatılan oyunların devamı: `first` = önce, diğerlerinden önce / `queue` = normal sırayla |
| `slot_share_batch` | 1 | Bu kadar oyun beklediğinde yer aç |
| `slot_share_wait_minutes` | 60 | … veya bu kadar dakika bekledikten sonra (0 = asla) |
| `slot_share_keep_minutes` | 5 | Şu sürede bitecek oyunları duraklatma (dakika) |
| `slot_share_min_run_minutes` | 0 | Her oyun en az şu kadar çalışsın (dakika) |
| `slot_share_return_seconds` | 30 | Yeri şu süre sonra geri ver (saniye) |
| `slot_share_slow_minutes` | 30 | Açma şu süreden itibaren yavaş sayılır (oyun başına dakika) |
| `slot_share_slow_max` | 0 | Aynı anda yavaş açma (0 = ek sınır yok) |
| `playtime_order` | `least_left` | sıra |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / boş | saat başına fiyat hedefi |
| `paid_on` | kapalı | Ödenen fiyatlar – Satın alma geçmişini kendiliğinden oku (3.3.0) |
| `paid_days` | 1 | Ödenen fiyatlar – Şu kadar gün sonra yeniden oku [1–30] (3.3.0) |
| `paid_else` | `regular` | Ödenen fiyatlar – Satın alması bilinmeyen oyunlar: `regular` = Normal Steam fiyatını kullan / `current` = Bugünkü Steam fiyatını kullan / `none` = Dışarıda bırak (3.3.0) |
| `paid_split` | `price` | Ödenen fiyatlar – Tek alışverişte birden çok oyun: `price` = Normal fiyatlara göre böl / `even` = Eşit böl (3.3.0) |
| `paid_dlc` | kapalı | Ödenen fiyatlar – DLC ve müzikleri oyunun fiyatına ekle (3.3.0) |
| `paid_gifts` | açık | Ödenen fiyatlar – Başkalarına hediyeleri harcama say (3.3.0) |
| `paid_ingame` | açık | Ödenen fiyatlar – Oyun içi alışverişleri harcama say (3.3.0) |
| `paid_guard` | açık | Ödenen fiyatlar – İade koruması gerçek satın alma gününden sayar (3.3.0) |
| `paid_tell` | `deadline, cheaper` | Ödenen fiyatlar – Bildirilecekler: `deadline` = İade süresi yakında bitiyor / `cheaper` = Hâlâ iade edebileceğim bir oyun ucuzladı (3.3.0) |
| `paid_tell_days` | 2 | Ödenen fiyatlar – Süre bitmeden kaç gün önce haber ver [1–13] (3.3.0) |
| `paid_cheaper` | 20 | Ödenen fiyatlar – Yüzde kaç ucuzlayınca haber ver [1–90] (3.3.0) |
| `paid_desktop` | açık | Ödenen fiyatlar – Bu bilgisayarda ileti (3.3.0) |
| `paid_phone` | açık | Ödenen fiyatlar – Telefonda ileti (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | hedef olarak bitirme süresi (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | IGDB erişimi, kütüphane sütunu, IGDB'ye yeniden sorulana kadar geçen gün (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | açık / 14 / 2.0 | iade koruması |
| `licence_check` / `licence_retry_days` | açık / 7 | Lisansı olmayan oyunları atla / Steam'e yeniden sorma süresi (gün) [1–365] (1.7.5) |
| `dlc_check` | açık | Hesapta olmayan DLC'lerin başarımlarını atla (2.4.5) |
| `dlc_archived` | açık | Arşivlenmiş başarımları da atla (2.4.5) |
| `dlc_button` | açık | Listenin üstünde "Eksik DLC'ler" göster (2.4.5) |
| `dlc_prices` | açık | Eksik DLC'lerin fiyatına bak (2.4.5) |
| `dlc_retry_days` | 7 | Bu oyunları yeniden kontrol et (gün sonra) (2.4.5) |
| `dlc_click_minutes` | 10 | Steam'de DLC açıldıktan sonra yeniden kontrol et (dakika) (2.4.5) |
| `dlc_price_hours` | 24 | Eksik DLC fiyatlarını sakla (saat) (2.4.5) |
| `achs_on` | açık | Başarımlar penceresinde "Setler" sayfası (2.5.9) |
| `achs_run` | açık | Otomatik çalışma hedeflere uyar (2.5.9) |
| `achs_goal` | 100 | Set başına hedef (%) (2.5.9) |
| `achs_goal_dlc` | 100 | DLC seti başına hedef (%) (2.5.9) |
| `achs_pick` | common | %100 altında hangileri önce: `common` = Önce en yaygın olanlar (önerilen), `rare` = Önce en nadir olanlar, `order` = Oyunun sırasıyla, `random` = Rastgele (2.5.9) |
| `achs_sort` | steam | Setlerin sırası: `steam` = Steam'deki gibi, `name` = Ada göre, `least` = Önce en az ilerleyen, `most` = Önce en çok ilerleyen, `size` = Önce en büyük set (2.5.9) |
| `achs_show` | all | İlk gösterilen setler: `all` = Tüm setler, `open` = Yapılacaklar, `done` = Hedefinde, `closed` = Ulaşılamaz (2.5.9) |
| `achs_single` | açık | Tek setli oyunlarda da (2.5.9) |
| `achs_column` | açık | Başarım listesinde "Set" sütunu (2.5.9) |
| `achs_english` | kapalı | Set adları İngilizce (2.5.9) |
| `pause_when_playing` / `pause_ignore` | açık / boş | siz oynarken duraklat |
| `limit_watch` | açık | Kendim bir oyun başlattığımda tüm Steam yerleri doluysa bildir (1.9.9) |
| `limit_watch_action` | `room` | O zaman ne olur: `tell` = Yalnızca bildir / `room` = Bildir ve bekleyen bir oyun yer açsın |
| `limit_watch_pick` | `most_left` | Hangi oyun yer açar: `most_left` = Hedefine en uzak olan / `least_left` = Hedefine en yakın olan / `newest` = En son başlatılan / `longest_run` = En uzun süredir çalışan |
| `limit_watch_total` | 32 | Bu sayının üzerinde dolu sayılır (1–32) |
| `limit_watch_seconds` | 5 | Kontrol aralığı (saniye) |
| `limit_watch_after_seconds` | 0 | Ancak oyunum bu kadar çalışınca (saniye) |
| `limit_watch_repeat_minutes` | 0 | Yeniden hatırlat (dakika, 0 = oyun başına bir kez) |
| `limit_watch_desktop` | açık | Bu bilgisayarda bildirim |
| `limit_watch_phone` | açık | Telefon uygulamasında ileti |
| `limit_watch_room_default` | açık | `room` ayarına bir kerelik geçiş (2.1.7) yapıldı |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | açık / `pause` (`notify`) / `playtime, achievements, cards` | Başka bir cihazda oynama |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | İki denetim arasındaki saniye / Oyun bittikten sonra beklenecek dakika / Yanıtsız geçen bu kadar dakikadan sonra devam et (0 = beklemeyi sürdür) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | açık / açık / kapalı / boş | Oturum açık Steam cihazlarıma sor (Steam girişi) / Steam profiline sor (Web API anahtarı) / Steam dışı oyunları da say (yalnızca cihaz listesi) / Sayılmayan cihazlar |
| `rank_card` | açık | Sıralama avcısını istatistik sayfasında göster (1.9.5) |
| `rank_cards_first` | açık | Sayı kartlarını sıralama avcısının üstünde göster (3.0.1) |
| `rank_view` | `all` | Geri sayım ve hedefler: `all` = Tümü / `paid` = Yalnızca ücretli oyunlar / `known` = Steam'in saydığı (2.4.9) |
| `rank_table` | açık | “Tümü / yalnızca ücretli oyunlar” tablosunu göster (2.4.9) |
| `rank_goal_mode` | `list` | Hedefler: `list` = listeden / `step` = belirli saatte bir |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | Hedef listesi. Noktalı virgülle ayrılır, 50k da olur. Ad verirsen rakip olur: Arkadaş = 40k. Rakipler iki kipte de sayılır. |
| `rank_step_hours` | 2000 | Her … saatte bir hedef |
| `rank_step_rows` | 5 | Kaç tanesi gösterilsin |
| `rank_far_goal` | 100000 | Yanında ikinci hedef, saat olarak (0–100000000). Sonraki aşamanın geri sayımının yanında, kendi geri sayımı olan uzak bir hedef. 0 kapatır; ulaşılınca kaybolur. |
| `rank_stripes` | `rows` | Sıra ve hedef listesini dönüşümlü renklendir: `rows` = iki satırda bir / `columns` = iki sütunda bir / `both` = satırlar ve sütunlar / `off` = hiç (3.0.1) |
| `rank_clock` | `seconds` | Geri sayım: `seconds` = saniyesine kadar / `minutes` = dakikasına kadar / `days` = gün olarak |
| `rank_titles` | açık | Unvanımı göster |
| `rank_decimals` | 3 | Toplam oyun süresinin ondalık basamakları (0–20). İstatistik sayfasındaki ve telefon uygulamasındaki büyük sayı için; küçük kartlar kısa kalır. Steam yalnızca dakikaları sayar, daha ince olan her şeyi program canlı sayar. Saati nanosaniyede biter: altındaki ps, fs ve as tamamen gösteridir. |
| `rank_split` | açık | 4 basamaktan itibaren saat, dakika, saniye, milisaniye vb. olarak böl |
| `rank_live_rate` | 10 | Bölünmüşken saniyedeki güncelleme sayısı (1–30) |
| `rank_days` | `total` | Toplam oynama süresini altında güne çevir: `total` = Ondalıklı gün (730,4 gün) / `split` = Gün, saat, dakika ve saniye / `off` = Kapalı |
| `rank_pace` | `auto` | Tempo: `auto` = otomatik / `measured` = uygulamanın ölçtüğü / `two_weeks` = Steam'e göre son iki hafta / `plan` = en iyi durum (tüm yerler gece gündüz) |
| `rank_window_days` | 7 | Son … günü ölç |
| `rank_min_hours` | 12 | Ölçüme … saat sonra güven |
| `rank_history_days` | 0 | Ölçülen geçmişi … gün sakla. 0 = sonsuza dek. Geçmiş saatte bir sayıdır, sonra günde bir. |
| `rank_count_free` | açık | Ücretsiz oyunları say |
| `rank_count_apps` | açık | Programları say |
| `rank_count_tools` | açık | Araçları say (4.0.6) |
| `rank_count_family` | kapalı | Aileden ödünç alınan oyunları say |
| `rank_paid_unsold` | kapalı | Artık satılmayan oyunları ücretli say (2.4.9) |
| `rank_ladder` | kapalı | Yerimi Steam Ladder'a sor. Steam kimliğini ve anahtarını steamladder.com'a gönderir, başka hiçbir şey göndermez. Yukarıdakilerin hepsi onsuz da çalışır. (2.1.2) |
| `ladder_key` | `""` | Steam Ladder anahtarı. steamladder.com hesabından gelir. Şifrelenmiş olarak saklanır. |
| `rank_ladder_area` | `country` | Rakipleri göster: `country` = ülkemden / `region` = bölgemden (3.0.0) / `world` = tüm dünyadan |
| `rank_ladder_minutes` | 10 | Steam Ladder verilerini her … dakikada bir yeniden yükle. 0 = yalnızca düğmeyle. (3.0.0) |
| `rank_ladder_rows` | 5 | Kaç rakip gösterilsin |
| `rank_ladder_patron` | kapalı | Steam Ladder'ın Patreon destekçisiyim. Steam Ladder o zaman profilini her saat kendiliğinden günceller. Uygulama bunu artık başlatmaz, yalnızca sayıları yükler. (4.0.7) |
| `rank_ladder_refresh` | açık | Sormadan önce Steam Ladder profilimi yeniden okusun. Yoksa sıran eski saatlere dayanabilir. En fazla 4 saatte bir. (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | Saatlerimi her … saatte bir yeniden okut. Gece yarısından sayılan sabit saatlerde. 4 = saat 0, 4, 8, 12, 16 ve 20'de. Steam Ladder reddederse uygulama her dakika yeniden dener. (3.0.0) |
| `rank_places` | açık | Sıradaki yerleri göster, ilk 100'ün çok altında olsa bile (2.9.2) |
| `rank_place_rows` | 5 | Kaç sıradaki yer gösterilsin (2.9.2) |
| `rank_place_step` | 0 | Yerler arasındaki adım. 1 = her bir sıra. 0 = otomatik: sırana uyan yuvarlak sayılar. (2.9.2) |
| `rank_place_since` | `day` | Sıramı şununla karşılaştır: `day` = bir önceki gün, `week` = bir hafta önce, `month` = bir ay önce, `start` = ilk bakış (2.9.2) |
| `party_on` | açık | Toplam oynama süresi bir hedefe ulaşınca kutla (3.0.7) |
| `party_goals` | `20000` | Kutlanacak hedefler. Hedefleri ; ile ayır, istersen ad ver: 20k; Yarı yol = 50000 (3.0.7) |
| `party_source` | `own` | Kutlanacaklar: `own` = yalnızca bu hedefler / `countdown` = geri sayımın hedefleri / `both` = ikisi de (3.0.7) |
| `party_view` | `all` | Sayılan toplam: `all` = Tümü / `paid` = Yalnızca ücretli oyunlar / `known` = Steam'in saydığı (3.0.7) |
| `party_late_days` | 7 | Kutlamayı en fazla … gün sonra telafi et. Uygulama kutlayamadan önce ulaşılan hedefler için. 0 = hiçbir zaman. (3.0.7) |
| `party_show` | `note` | Bilgisayarda: `note` = düğmeli küçük bir bildirim / `open` = pencere öndeyse hemen resim / `off` = hiçbir şey, yalnızca istatistiklerde bir satır (3.0.7) |
| `party_animate` | açık | Biraz konfeti yağdır (3.0.7) |
| `party_wait_play` | açık | Ben oynarken bekle (3.0.7) |
| `party_quiet` | açık | Sessiz saatlerde bekle (3.0.7) |
| `party_quiet_from` | 22 | Sessizlik başlangıcı (saat) (3.0.7) |
| `party_quiet_to` | 8 | Sessizlik bitişi (saat) (3.0.7) |
| `party_phone` | açık | Telefon uygulamasına da haber ver (3.0.7) |
| `party_humor` | açık | Sayının altında esprili bir cümle (3.0.7) |
| `party_pic_form` | `wide` | Biçim: `wide` = geniş (1920 × 1080) / `square` = kare (1080 × 1080) / `story` = dikey (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | Renkler: `auto` = pencere gibi / `dark` = koyu / `light` = açık (3.0.7) |
| `party_pic_name` | – | Resimdeki ad. Adsız bir resim için boş bırak. (3.0.7) |
| `party_pic_date` | açık | Resimde tarih (3.0.7) |
| `party_pic_days` | açık | Resimde aralıksız gün sayısı (3.0.7) |
| `party_pic_games` | açık | Resimde oyun sayısı (3.0.7) |

## Başarımlar
| Anahtar | Varsayılan | Anlamı |
|---|---|---|
| `achievements_max_parallel` | 1 | aynı anda oyun |
| `achievements_max` | 0 | oyun başına en fazla, 0 = hepsi |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | başarımlar arası duraklama |
| `achievements_natural` | kapalı | önce yaygın olanlar |
| `ach_pace_mode` | `manual` | Sıra ve aralar: `manual` = Elle (saniye olarak kendi aran) / `global` = Dünya geneli açılma oranlarına göre / `friend` = Bir arkadaşın herkese açık profili gibi |
| `ach_pace_basis` | `game` | Süre şu şekilde verilir `game` = oyun başına saat / `achievement` = başarım başına ortalama dakika |
| `ach_pace_hours` | 10 | Bir oyunun tüm başarımları için saat |
| `ach_pace_minutes` | 15 | Başarım başına dakika (ortalama) |
| `ach_pace_even_share` | 25 | Eşit dağıtılan süre payı (%) |
| `ach_pace_jitter` | 30 | Her aranın rastgele sapması (± %) |
| `ach_pace_min_gap_seconds` | 20 | En kısa ara (saniye) |
| `ach_pace_max_gap_minutes` | 180 | En uzun ara (dakika, 0 = sınırsız) |
| `ach_pace_first_delay_minutes` | 5 | İlk başarımdan önce bekleme (dakika) |
| `ach_pace_friend` | – | Arkadaş (SteamID64, profil bağlantısı veya özel ad) |
| `ach_pace_friend_speed` | 1 | Hız (2 = arkadaştan iki kat hızlı) |
| `ach_pace_missing` | `global` | Arkadaşta olmayan başarımlar: `global` = sonra dünya oranına göre aç / `blend` = araya, dünya oranının uyduğu yere koy / `skip` = kilitli bırak |
| `ach_pace_fallback` | `global` | Profil bir oyun için bir şey göstermiyorsa: `global` = dünya oranlarını kullan / `skip` = oyuna dokunma |
| `ach_pace_more` | – | Başka profiller (virgülle ayrılmış) (2.5.4) |
| `ach_pace_pick` | `first` | Birden çok profil varsa: `first` = uyan ilk profili al / `most` = en çok başarımı olan profili al (2.5.4) |
| `ach_pace_take` | `both` | Profilden al: `both` = sıra ve aralar / `order` = yalnızca sıra (2.5.4) |
| `ach_pace_stretch` | `speed` | Bir oyunun süresi: `speed` = profildeki gibi, hıza göre değişir / `total` = aşağıda ayarlanan süreye uzat veya kısalt (2.5.4) |
| `ach_pace_min_cover` | 20 | Profilde saati belli olması gereken başarımlar (%, 0 = fark etmez) (2.5.4) |
| `ach_pace_max_bulk` | 50 | Daha fazlası bir anda geldiyse profili atla (%, 100 = asla) (2.5.4) |
| `ach_pace_keep_days` | 30 | Şablonları sakla (gün, 0 = her seferinde Steam'e sor) (2.5.4) |
| `ach_pace_night` | kapalı | Gece hiçbir şey açma (2.5.4) |
| `ach_pace_night_from` | 23 | Sessizlik başlangıcı (saat) (2.5.4) |
| `ach_pace_night_to` | 7 | Sessizlik bitişi (saat) (2.5.4) |
| `ach_pace_night_spread` | 45 | Geceden sonra rastgele en çok … dakika sonra devam et (2.5.4) |
| `ach_pace_games` | – | Bu oyun için ayrı profil (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | En hızlı %100: sıralama (`effort`, `rarest`, `open`, `progress`, `hours`), en fazla açık kalan başarım, en düşük oran, en düşük ilerleme, dışarıda kalan oyunlar, nadir olanların ağırlığı |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | Dünya geneli oranların ne kadar geçerli kaldığı, aynı anda okunan oyunlar, iki istek arasındaki ara |
| `ach_guide_*` | `steam` | Rehber arama: site (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), kendi adresin, ek kelimeler, tam ifade, Steam'deki sıralama |
| `ach_chart_*` | 90, `day`, `auto` | Grafik: gün olarak dönem (0 = tümü), `day`/`week`/`month`/`year` başına çubuk, kaynak, logaritmik ölçek, birikimli toplam |
| `ach_count_library` | açık | kütüphanedeki tüm başarımları say |
| `ach_count_steam` | açık | Steam profili gibi say (1.0.9) |
| `ach_table_on` | açık | Başarımlar sekmesinde "kütüphane, ücretsiz paketler, tüm Steam" tablosunu göster (2.2.1) |
| `ach_table_games` | açık | Oyun sayısı sütunu (2.2.1) |
| `ach_table_have` | açık | Sende olanlar sütunu (2.2.1) |
| `ach_table_gone` | kapalı | Artık satılmayan oyunları da say (2.2.1) |
| `ach_table_only_games` | kapalı | "Steam'deki tüm oyunlar": yalnızca gerçek oyunlar, demo ve yazılım yok (2.2.1) |
| `perfect_on` | `true` | %100 olan oyunları takip et (3.2.0) |
| `perfect_hours` | `12` | Bakma aralığı (saat) (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | Bildirilecekler: `new` Yeni başarımlar eklendi / `gone` Başarımlar sıfırlandı / `back` Bir oyun yeniden %100 oldu (3.2.0) |
| `perfect_min` | `1` | En az bu kadar yeni başarımda haber ver (1–100) (3.2.0) |
| `perfect_again` | `"run"` | Başarım modu yenileri ne zaman açsın: `run` Bir sonraki çalışmasında / `wait` Ancak birkaç gün sonra / `hand` Yalnızca ben söyleyince (3.2.0) |
| `perfect_wait_days` | `7` | Bu kadar gün bekle (1–90) (3.2.0) |
| `perfect_family` | `false` | Steam ailesinden ödünç oyunlar da (3.2.0) |
| `perfect_keep_days` | `365` | Yeniden %100 olan oyunları listede tut (gün) (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | Bu bilgisayarda ileti (3.2.0) |
| `perfect_phone` | `true` | Telefonda ileti (3.2.0) |
| `catalog_cache` | kapalı | yalnızca kütüphanen için değil, Steam'deki her uygulama için yanıtları önbelleğe alır (1.1.9) |
| `cache_dir` | boş | tüm önbellekler için ayrı klasör; boş = `<veri klasörü>\cache` (1.1.9) |
| `log_dir` | boş | günlük dosyaları için ayrı klasör; boş = veri klasörü (1.8.3) |
| `move_compare` | `content` | taşınan kopya nasıl karşılaştırılır: `content` (içerik) veya `size` (boyut) (1.8.3) |
| `move_originals` | `delete` | taşımadan sonra asıllar: `delete` (sil) veya `keep` (sakla) (1.8.3) |
| `connect_settings` | `old` | eski bir klasör bağlanırken kimin ayarları geçerli: `old` (klasörünki) veya `new` (bu PC'ninki) (2.1.5) |
| `achievements_order` | `progress` | sıra |

## Free Packages
| Anahtar | Varsayılan | Anlamı |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | açık/kapalı/açık/açık/kapalı/kapalı | türler |
| `free_only_achievements` / `free_only_trading_cards` | açık / kapalı | özellikler |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | açık | almadan önce kontroller |
| `free_only_wishlist` / `free_only_promos` | kapalı | daraltma |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | açık / açık / açık / kapalı | 🔄 Yeniden yükle penceresi: neyin silineceği (son seçim hatırlanır) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | Steam'in aktivasyon sınırı |
| `free_random_checks` | 2 | bir retten sonra karar veren rastgele paketler, 0 = biri geçene kadar |
| `free_request_delay` | 1.5 | istekler arası saniye |
| `free_include_playtests` / `free_playtest_request` | kapalı / kapalı | tür olarak playtestler; kapalı olanlara erişim iste |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / kapalı / açık | % olarak en düşük puan, en az inceleme sayısı, incelemesiz oyunları tut, ana oyunun puanını kullan |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / any | istenen / istenmeyen Steam etiket kimlikleri; `any` (biri) veya `all` (hepsi) |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / any / kapalı / açık | Steam dil numaraları; `any` veya `all`, yalnızca tam seslendirmeli, bilgisi olmayanları tut |
| `free_pause_when_playing` / `free_pause_resume_minutes` | açık / 0 | siz oynarken almayı duraklat; oyun kapandıktan sonraki ek dakikalar |
| `free_watch_hours` / `free_watch_claim` | 0 / açık | gözcü |
| `free_live` / `free_live_minutes` | açık / 5 | Steam'in değişiklik listesini okuma; iki bakış arasındaki dakika (1–1440) |
| `free_live_first` / `free_live_tell` | all / all | neyin başa geçeceği / neyin bildirileceği: `all`, `timed` (yalnızca bitiş tarihi olanlar), `off` |
| `free_live_claim` | kapalı | Free Packages çalışmıyorken bile bulguları hemen ekleme |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | açık / 6 / 30 | henüz çıkmamış paketleri hatırlama; onlara her … saatte bir yeniden bakma; bir bulguyu … gün sonra unutma |
| `free_live_catalog` | açık | değişen oyunları Steam kataloğuna yaz (`catalog_cache` gerekir) |
| `free_dlc` | açık | Her oyunun ücretsiz DLC'lerini ara (2.4.6) |
| `free_dlc_own` | açık | Zaten sahip olduğun oyunlar da (2.4.6) |
| `free_dlc_first` | new | Sıranın başına: `new` = Yeni eklenen oyunların DLC'leri, `all` = Tüm ücretsiz DLC'ler, `off` = Hiçbiri, listenin sırası kalsın (2.4.6) |
| `free_dlc_claim` | new | "Başlat" olmadan ekle: `new` = Oyunları eklendikten hemen sonra, `all` = Hepsi, `off` = Asla, yalnızca Free Packages çalışırken (2.4.6) |
| `free_dlc_always` | açık | Yukarıda DLC'ler kapalı olsa bile (2.4.6) |
| `free_dlc_steam` | kapalı | Yalnızca Steam'in ekleyebildiği DLC'leri Steam'de aç (2.4.6) |
| `free_dlc_tell` | açık | Bulununca haber ver (2.4.6) |
| `free_dlc_days` | 14 | Bir oyuna yeniden bak (gün) (2.4.6) |
| `free_dlc_pause_ms` | 1000 | İki sorgu arası bekleme (ms) (2.4.6) |
| `pipeline_loop` | açık | sürekli döngü: beklemeden sonra sıradaki paketler (diğer ardışık düzen adımları 1.0.5’de kaldırıldı) |

## Araçlar
| Anahtar | Varsayılan | Anlamı |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | koleksiyon kartları |
| `cards_order` | fewest_drops | Sıra: `fewest_drops` önce en az kart kalanlar, `most_drops` önce en çok kart kalanlar, `least_played` önce en az oynananlar, `most_played` önce en çok oynananlar, `name` ada göre, `appid` AppID'ye göre, `random` rastgele (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Isınma: önce bu saatin altındaki oyunları birlikte çalıştır (0 = kapalı) / Isınmada aynı anda çalışan oyun (1.6.1) |
| `cards_mode` | `sweep` | Koleksiyon kartları – Nasıl: `sweep` = Tek seferde (önerilen) / `all` = Hepsi aynı anda / `own` = Kendi değerlerim (3.0.4) |
| `cards_sweep_hours` | 3.0 | Koleksiyon kartları – Bir oyunun önce ihtiyaç duyduğu saat (3.0.4) |
| `cards_quick_minutes` | 5 | Koleksiyon kartları – Yeni kartlara bakma aralığı (dakika) (3.0.4) |
| `cards_skip_hours` | 6.0 | Koleksiyon kartları – Kartsız kaç saat sonra diğerleri öne geçer (3.0.4) |
| `cards_hold_others` | açık | Koleksiyon kartları – Bu sırada Oynama süresi ve Başarımları duraklat (3.0.4) |
| `cards_tell` | `card` | Koleksiyon kartları – Telefona bildirim: `card` = her kartta / `game` = biten her oyunda / `end` = yalnızca hepsi bitince / `off` = asla (3.0.4) |
| `cw_on` | kapalı | Kart nöbetçisi – Kalan kartları kendiliğinden ara (3.3.1) |
| `cw_hours` | 12 | Kart nöbetçisi – Şu kadar saatte bir bak [1–168] (3.3.1) |
| `cw_do` | `start` | Kart nöbetçisi – Kart kaldığında: `start` = Topla / `tell` = Yalnızca haber ver (3.3.1) |
| `cw_which` | `all` | Kart nöbetçisi – Hangi kartlar sayılır: `all` = Kalan tüm kartlar / `new` = Yalnızca son bakıştan beri eklenenler (3.3.1) |
| `cw_only` | kapalı | Kart nöbetçisi – Yalnızca yeni kartı olan oyunlar (3.3.1) |
| `cw_min` | 1 | Kart nöbetçisi – Ancak bu kadar kart olunca başla [1–100] (3.3.1) |
| `cw_busy` | `now` | Kart nöbetçisi – Oyun süresi veya başarımlar çalışıyorsa: `now` = Kartları yine de başlat / `wait` = Bitmelerini bekle (3.3.1) |
| `cw_refund` | açık | Kart nöbetçisi – Hâlâ iade edilebilen oyunlara dokunma (3.3.1) |
| `cw_desktop` | açık | Kart nöbetçisi – Bu bilgisayarda ileti (3.3.1) |
| `cw_phone` | açık | Kart nöbetçisi – Telefonda ileti (3.3.1) |
| `market_sell_enabled` | off | Satışa izin ver (her zaman önizleme ve soruyla) (1.6.1) |
| `market_strategy` | lowest | Fiyat kuralı: `lowest` en ucuz teklifle aynı, `undercut` en ucuz teklifin hemen altı, `median` son satışların medyanı, `higher` teklif ve medyanın yüksek olanı (1.6.1) |
| `market_undercut` | 1 | Şu kadar altına in (kuruş) (1.6.1) |
| `market_adjust_percent` | 0 | Fiyatı artır veya düşür (%) (1.6.1) |
| `market_min_price` | 0.05 | Alıcının ödeyeceği en düşük fiyat (1.6.1) |
| `market_review_above` | 2 | Bu fiyatın üstünde yalnızca tek tek (0 = kapalı) (1.6.1) |
| `market_keep_copies` | 1 | Her eşyadan kalacak kopya (1.6.1) |
| `market_keep_foil` | on | Parlak kartları asla satma (1.6.1) |
| `market_kinds` | card | “Öner” şunları seçer: `card` Kart, `foil` Parlak kart, `booster` Destek paketi, `background` Arka plan, `emoticon` İfade, `gems` Mücevher, `other` Diğer (1.6.1) |
| `market_exclude` | "" | Bu oyunların eşyalarını asla satma (AppID) (1.6.1) |
| `market_daily_items` | 50 | Günde en fazla adet (0 = sınırsız) (1.6.1) |
| `market_daily_value` | 0 | Günde en fazla tutar (0 = sınırsız) (1.6.1) |
| `market_price_pause` | 4 | Fiyatlar arası bekleme (saniye) (1.6.1) |
| `market_sell_pause` | 10 | Satışlar arası bekleme (saniye) (1.6.1) |
| `market_sell_block` | 0 | Bu kadar eşyadan sonra uzun mola (0 = asla) (3.2.5) |
| `market_sell_rest` | 5 | Bu molanın süresi (dakika) (3.2.5) |
| `market_sell_waiting` | 0 | Bu kadar ilan onaysızken bekle (0 = kontrol etme) (3.2.5) |
| `market_sell_order` | `list` | Satış sırası: `list` = listedeki gibi, `dear` = önce en pahalı, `cheap` = önce en ucuz, `game` = oyun oyun (3.2.5) |
| `market_backoff_minutes` | 5 | “Çok fazla istek” sonrası bekleme (dakika) (1.6.1) |
| `market_price_hours` | 12 | Bir fiyatı kullanma süresi (saat) (1.6.1) |
| `market_currency` | 3 | Cüzdan bilinmiyorken para birimi (1.6.1) |
| `market_destroy_enabled` | off | Mücevher, rozet ve destelere izin ver (geri alınamaz) (1.6.1) |
| `market_orders_with_prices` | off | “Fiyatları al” en yüksek alım emrini de sorar (1.8.9) |
| `market_order_min_percent` | 70 | Alım emrine yalnızca en ucuz teklifin bu oranından itibaren sat (%, 0 = her zaman) (1.8.9) |
| `market_order_levels` | 1 | Alım emirlerinin kaç fiyat basamağı kullanılsın (1.8.9) |
| `market_reprice_raise` | on | Yeni fiyatlar daha yüksek de olabilir (1.8.9) |
| `market_reprice_max_drop` | 50 | Bir fiyatı asla şundan fazla düşürme (%) (1.8.9) |
| `market_reprice_min_change` | 1 | Daha küçük fiyat değişikliklerini atla (kuruş) (1.8.9) |
| `market_reprice_min_days` | 0 | Yalnızca en az bu kadar günlük ilanlar (1.8.9) |
| `market_booster_keep` | 0 | Her oyundan kapalı kalacak desteler (1.8.9) |
| `market_booster_gems_keep` | 0 | Saklanacak mücevher (1.8.9) |
| `market_booster_untradable` | off | Takas edilemeyen deste veren mücevherleri de kullan (1.8.9) |
| `market_booster_max` | 10 | Tek seferde en fazla deste (0 = sınırsız) (1.8.9) |
| `market_trade_bot` | on | Takas botundaki eksik kartları göster (SteamCardExchange) (1.9.1) |
| `market_trade_filter` | all | Rozet listesi şunları gösterir: `all` tüm rozetler, `some` yalnızca takas botunda kartı olanlar, `complete` yalnızca bot tüm eksik kartlara sahipse (1.9.1) |
| `market_trade_max_missing` | 0 | Bu filtreyle: en fazla eksik kart (0 = fark etmez) (1.9.1) |
| `market_trade_max_credits` | 0 | Bu filtreyle: kart başına en fazla kredi (0 = fark etmez) (1.9.1) |
| `market_trade_auto` | off | Rozetler her yüklendiğinde takas botuna sor (1.9.1) |
| `market_trade_details` | on | “Eksik kartlar” botun oyun sayfasını da okur (1.9.1) |
| `market_trade_hours` | 6 | Botun stokunu kullanma süresi (saat) (1.9.1) |
| `inventory_filter` | {} | Filtre (1.9.3) |
| `inventory_protect` | [] | Koru / korumayı kaldır (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | “Her şeyi sat” şunları içerir (1.9.3) |
| `inventory_keep_copies` | 0 | Her eşyadan kalacak kopya (1.9.3) |
| `inventory_keep_foil` | off | Parlak kartları asla satma (1.9.3) |
| `inventory_min_price` | 0.03 | Alıcının ödeyeceği en düşük fiyat (1.9.3) |
| `inventory_review_above` | 2.0 | Bu fiyatın üstünde yalnızca tek tek (0 = kapalı) (1.9.3) |
| `inventory_daily_items` | 0 | Günde en fazla adet (0 = sınırsız) (1.9.3) |
| `inventory_daily_value` | 0.0 | Günde en fazla tutar (0 = sınırsız) (1.9.3) |
| `inventory_fresh_hours` | 6 | Satıştan önce şundan eski fiyatları yeniden sor (saat) (1.9.3) |
| `inventory_autoload` | on | Bu sayfa açılınca envanteri yükle (1.9.3) |
| `inventory_autoprice` | off | Yüklemeden hemen sonra fiyatları al (1.9.3) |
| `inventory_skip_games` | "" | Bu oyunların envanterlerini yükleme (AppID) (1.9.3) |
| `inventory_load_pause` | 3.0 | İki envanter arasındaki bekleme (saniye) (1.9.3) |
| `inventory_double` | market | Çift tıklama (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | Sütunlar (1.9.3) |
| `inventory_old_prices` | on | Yenisi gelene kadar eski fiyatları (gri) göster (2.3.8) |
| `inventory_worth` | on | Envanterin değerini günde bir kez yaz (2.3.8) |
| `inventory_history_auto` | off | Geçmişi fiyatlarla birlikte yükle (eşya başına bir soru daha) (2.3.8) |
| `inventory_update_days` | 1 | Eşyalarım (içerik ve fiyatlar) (2.4.4) |
| `inventory_history_hours` | 168 | Fiyat geçmişini şu kadar saat sonra yeniden sor (2.3.8) |
| `inventory_history_days` | 0 | Eşya başına saklanacak geçmiş günü (0 = tümü) (2.3.8) |
| `inventory_log_keep` | off | Ne kadar saklansın (2.4.0) |
| `inventory_log_own_days` | 60 | Kendi gün sayın (daha eski kayıtlar silinir) (2.4.0) |
| `inventory_log_counts` | on | Adet değişince yaz (2.4.0) |
| `inventory_log_prices` | on | Fiyat değişince yaz (2.4.0) |
| `inventory_log_step` | change | Fiyatlar ne kadar yakından izlensin (2.4.0) |
| `inventory_log_auto_hours` | 24 | Envanteri kendiliğinden … saatte bir oku (0 = yalnızca Yükle’ye basınca) (2.4.0) |
| `inventory_log_auto_prices` | off | O zaman fiyatları da sor (eşya başına bir soru) (2.4.0) |
| `inventory_log_items` | {} | Bu eşyayı sakla (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / otomatik | indirim alarmı |
| `wp_scope` | `all` | İstek listesi ve indirim alarmı – Şunları haber ver: `all` = listedeki tüm oyunlar / `own` = yalnızca kendi istek fiyatı olan oyunlar (3.3.3) |
| `wp_low` | `off` | İstek listesi ve indirim alarmı – Tüm oyunlar: en düşük fiyatta da: `off` = hayır / `match` = ulaşıldığında / `new` = yalnızca altına inildiğinde (3.3.3) |
| `wp_ends` | 0 | İstek listesi ve indirim alarmı – Bir teklif bitmeden … saat önce hatırlat (0 = hayır) [0–168] (3.3.3) |
| `wp_desktop` | açık | İstek listesi ve indirim alarmı – Bu bilgisayarda ileti (3.3.3) |
| `wp_phone` | açık | İstek listesi ve indirim alarmı – Telefonda ileti (3.3.3) |
| `savegame_dir` / `savegame_keep` | veri klasörü / 10 | oyun kayıtları |
| `asv_on` | kapalı | Oyun kayıtlarını otomatik yedekle – Oyundan sonra yedekle (3.3.4) |
| `asv_keep` | 5 | Oyun kayıtlarını otomatik yedekle – Oyun başına otomatik yedek (0 = hepsi) [0–999] (3.3.4) |
| `asv_scope` | `all` | Oyun kayıtlarını otomatik yedekle – Hangi oyunlar: `all` = Oynadıklarımın hepsi / `only` = Yalnızca listedekiler / `except` = Listedekiler dışında hepsi (3.3.4) |
| `asv_games` | `[]` | Oyun kayıtlarını otomatik yedekle – Oyun listesi (AppID) (3.3.4) |
| `asv_wait` | 20 | Oyun kayıtlarını otomatik yedekle – Oyun kapandıktan sonra beklenecek saniye [5–600] (3.3.4) |
| `asv_start` | kapalı | Oyun kayıtlarını otomatik yedekle – Oyun başlarken de yedekle (3.3.4) |
| `asv_every` | 0 | Oyun kayıtlarını otomatik yedekle – Oynarken de, her … dakikada bir (0 = hayır) [0–240] (3.3.4) |
| `asv_min` | 0 | Oyun kayıtlarını otomatik yedekle – Yalnızca en az … dakika oynandıysa [0–120] (3.3.4) |
| `asv_days` | 0 | Oyun kayıtlarını otomatik yedekle – Otomatik yedekleri … gün sonra sil (0 = asla) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | Oyun kayıtlarını otomatik yedekle – Kayıtları … MB'tan büyük oyunları atla [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | Oyun kayıtlarını otomatik yedekle – Tüm otomatik yedekler için yer, MB (0 = sınırsız) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | Oyun kayıtlarını otomatik yedekle – Otomatik yedekler hakkında bildirimler: `trouble` = Yalnızca bir sorun olursa / `all` = Her yedekten sonra / `none` = Asla (3.3.4) |
| `asv_desktop` | açık | Oyun kayıtlarını otomatik yedekle – Bu bilgisayarda ileti (3.3.4) |
| `asv_phone` | açık | Oyun kayıtlarını otomatik yedekle – Telefonda ileti (3.3.4) |
| `lv_on` | kapalı | Steam seviyesi – Seviyeme düzenli olarak bak (3.3.5) |
| `lv_hours` | 12 | Steam seviyesi – Bakma aralığı (saat) [1–168] (3.3.5) |
| `lv_goal` | `next` | Steam seviyesi – Hedef: `next` = Bir sonraki seviye / `ten` = Sonraki tam onluk (yeni vitrin) / `own` = Kendi seçtiğim seviye (3.3.5) |
| `lv_own` | 100 | Steam seviyesi – Hedefim: seviye [1–5000] (3.3.5) |
| `lv_badge` | 5 | Steam seviyesi – Rozetleri bu seviyeye kadar yap [1–5] (3.3.5) |
| `lv_foil` | kapalı | Steam seviyesi – Parlak rozetler de (pahalı) (3.3.5) |
| `lv_skip_drops` | açık | Steam seviyesi – Hâlâ ücretsiz kart düşüren oyunları atla (3.3.5) |
| `lv_step` | 0 | Steam seviyesi – Bir rozet seviyesi için en fazla (0 = sınır yok) [0–1000] (3.3.5) |
| `lv_budget` | 0 | Steam seviyesi – Toplamda en fazla (0 = sınır yok) [0–100000] (3.3.5) |
| `lv_sets` | 10 | Steam seviyesi – Bir seferde bu kadar set hesapla [1–200] (3.3.5) |
| `lv_tell` | `up` | Steam seviyesi – Bana haber ver: `up` = Her yeni seviyede / `goal` = Yalnızca kendi hedefime ulaşınca / `none` = Hiçbir zaman (3.3.5) |
| `lv_desktop` | açık | Steam seviyesi – Bu bilgisayarda ileti (3.3.5) |
| `lv_phone` | açık | Steam seviyesi – Telefonda ileti (3.3.5) |
| `sc_on` | kapalı | Steam kontrolü – Steam'i düzenli kontrol et (3.3.7) |
| `sc_tell` | `changed` | Steam kontrolü – Bildirilecekler: `changed` = Yalnızca Steam bir şey değiştirince / `all` = Oturum süresi dolunca, anahtar yanlışsa veya arızada da / `none` = Hiçbir zaman (3.3.7) |
| `sc_hours` | 24 | Steam kontrolü – Bakma aralığı (saat) [1–336] (3.3.7) |
| `sc_sure` | 2 | Steam kontrolü – Ancak art arda bu kadar kontrolden sonra bildir [1–5] (3.3.7) |
| `sc_well` | açık | Steam kontrolü – Yeniden çalışınca da haber ver (3.3.7) |
| `sc_pause` | 1 | Steam kontrolü – İki soru arasındaki ara (saniye) [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Steam kontrolü – Bir yanıt şundan itibaren yavaş sayılır (saniye, 0 = hiç) [0–60] (3.3.7) |
| `sc_probes` | `all` | Steam kontrolü – Steam'e ne sorulsun: `price` = Mağaza fiyatları / `dlcs` = Bir oyunun DLC'leri (3.4.9) / `details` = Bir oyunun ayrıntıları / `page` = Bir oyunun mağaza sayfası / `search` = Ücretsiz oyun araması / `tags` = Etiket adları / `rare` = Başarımların nadirliği / `sets` = Setleriyle başarım listesi / `news` = Bir oyunun haberleri / `players` = Bir oyunu kaç kişi oynuyor (3.5.2) / `mods` = Atölye modlarının sürümleri (3.5.9) / `servers` = Steam sunucu listesi / `market` = Pazar fiyatları / `library` = Oyunlarınız ve saatleri / `counts` = Oyun başına başarımlarınız / `trophies` = Başarımlarınızın nadirliği (3.4.3) / `level` = Seviyeniz ve rozetleriniz / `profile` = Profiliniz / `wishes` = İstek listeniz / `friends` = Arkadaş listeniz / `owned` = Hesabınızın sahip oldukları / `licences` = Lisanslarınız / `history` = Satın alma geçmişiniz / `cloud` = Steam Cloud'daki dosyalar (3.5.3) / `badges` = Kartlı rozet sayfanız / `inventory` = Envanteriniz / `wallet` = Cüzdanınızın para birimi ve ücretleri / `listings` = Pazardaki tekliflerin / `boosters` = Takviye paketi oluşturma sayfası / `family` = Steam aileniz / `devices` = Steam'de oturum açmış cihazlar (3.3.7) |
| `sc_desktop` | açık | Steam kontrolü – Bu bilgisayarda ileti (3.3.7) |
| `sc_phone` | açık | Steam kontrolü – Telefonda ileti (3.3.7) |
| `ssg_on` | kapalı | Ekran görüntülerini otomatik kopyala – Yeni ekran görüntülerini kendiliğinden kopyala (3.3.8) |
| `ssg_dir` | `""` | Ekran görüntülerini otomatik kopyala – Kopyaların klasörü. Boş = Resimlerinizdeki “Steam-Screenshots”. Bulutunuzun eşitlediği bir klasör seçerseniz (örneğin Proton Drive veya OneDrive) resimler kendiliğinden oraya da gider. (3.3.8) |
| `ssg_layout` | `game` | Ekran görüntülerini otomatik kopyala – Kopyaların düzeni: `game` = Oyun başına bir klasör / `game_year` = Oyun, içinde yıl / `year_game` = Yıl, içinde oyun / `month` = Ay başına bir klasör / `flat` = Hepsi tek klasörde (3.3.8) |
| `ssg_scope` | `all` | Ekran görüntülerini otomatik kopyala – Hangi oyunlar: `all` = Oynadıklarımın hepsi / `only` = Yalnızca listedekiler / `except` = Listedekiler dışında hepsi (3.3.8) |
| `ssg_games` | `[]` | Ekran görüntülerini otomatik kopyala – Oyun listesi (AppID) (3.3.8) |
| `ssg_play` | açık | Ekran görüntülerini otomatik kopyala – Bir oyunu kapattığımda bak (3.3.8) |
| `ssg_wait` | 10 | Ekran görüntülerini otomatik kopyala – Oyun kapandıktan sonra beklenecek saniye [5–600] (3.3.8) |
| `ssg_every` | 60 | Ekran görüntülerini otomatik kopyala – Ayrıca her … dakikada bir bak (0 = hayır) [0–1440] (3.3.8) |
| `ssg_start` | açık | Ekran görüntülerini otomatik kopyala – Program başladıktan sonra da bak (3.3.8) |
| `ssg_past` | açık | Ekran görüntülerini otomatik kopyala – Eski resimleri de kopyala (3.3.8) |
| `ssg_readable` | açık | Ekran görüntülerini otomatik kopyala – Dosyaları oyuna ve tarihe göre adlandır (3.3.8) |
| `ssg_hidden` | kapalı | Ekran görüntülerini otomatik kopyala – Gizli oyunların resimlerini de kopyala (3.3.8) |
| `ssg_accounts` | kapalı | Ekran görüntülerini otomatik kopyala – Bu PC'deki tüm Steam hesaplarının resimleri (3.3.8) |
| `ssg_free_mb` | 1000 | Ekran görüntülerini otomatik kopyala – Sürücüde en az … MB boş bırak (0 = bakma) [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | Ekran görüntülerini otomatik kopyala – Kopyalanan ekran görüntüleri için bildirimler: `trouble` = Yalnızca bir sorun olursa / `all` = Bir şey kopyalandığında her zaman / `none` = Asla (3.3.8) |
| `ssg_desktop` | açık | Ekran görüntülerini otomatik kopyala – Bu bilgisayarda ileti (3.3.8) |
| `ssg_phone` | açık | Ekran görüntülerini otomatik kopyala – Telefonda ileti (3.3.8) |
| `room_on` | kapalı | Dolu sürücülerde yer aç – Sürücüleri izle ve biri dolmak üzereyken haber ver (3.4.0) |
| `room_mode` | `gb` | Dolu sürücülerde yer aç – Bir sürücü ne zaman dolmak üzere sayılır: `gb` = belirli bir GB altında / `percent` = sürücünün bir oranının altında (3.4.0) |
| `room_gb` | 50 | Dolu sürücülerde yer aç – … GB boş alanın altında haber ver [1–100000] (3.4.0) |
| `room_percent` | 10 | Dolu sürücülerde yer aç – Yüzde … boş alanın altında haber ver [1–90] (3.4.0) |
| `room_goal` | 100 | Dolu sürücülerde yer aç – Sonunda boş olması gereken GB [1–100000]. Program yalnızca bunun için gereken kadar oyunu işaretler. Küçük sürücülerde en fazla yüzde 90 ister. (3.4.0) |
| `room_order` | `mix` | Dolu sürücülerde yer aç – Önce öner: `mix` = Büyük ve uzun süredir oynanmamış / `old` = En uzun süredir oynanmamış / `size` = En büyükler / `hours` = En az kendi saatiniz olanlar (3.4.0) |
| `room_real` | açık | Dolu sürücülerde yer aç – Önce idle süremi düş. Yalnızca bu programın not ettiği oturumlar düşülebilir. Bu seçenek olmadan dün idle edilen oyun dün oynanmış sayılır. (3.4.0) |
| `room_rest` | 90 | Dolu sürücülerde yer aç – Son … günde gerçekten oynanan oyunlar kalsın (0 = fark etmez) [0–3650] (3.4.0) |
| `room_fresh` | 14 | Dolu sürücülerde yer aç – Denenmemiş oyunlar yükleme veya güncellemeden sonra … gün kalsın [0–365] (3.4.0) |
| `room_hours` | 0 | Dolu sürücülerde yer aç – En az … saat oynadığım oyunlar kalsın (0 = fark etmez) [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | Dolu sürücülerde yer aç – … MB altındaki oyunları önerme [0–1000000] (3.4.0) |
| `room_leftovers` | açık | Dolu sürücülerde yer aç – Önce Steam'in unuttuklarını say. Artık yüklü olmayan oyunların gölgelendirici önbelleği, Atölye dosyaları ve indirmeleri. Kalıntılar sekmesinden geri dönüşüm kutusuna gider, böylece daha az oyun gitmek zorunda kalır. (3.4.0) |
| `room_never` | `[]` | Dolu sürücülerde yer aç – Bu oyunları asla önerme. Virgülle ayrılmış AppID'ler. Penceredeki listede ve telefon uygulamasında bunun için bir düğme var. (3.4.0) |
| `room_skip` | `""` | Dolu sürücülerde yer aç – Bu sürücülere dokunma. Örneğin D: veya /media/games; birden fazlasını noktalı virgülle ayırın. (3.4.0) |
| `room_every` | 60 | Dolu sürücülerde yer aç – Her … dakikada bir bak [5–1440] (3.4.0) |
| `room_again` | 7 | Dolu sürücülerde yer aç – … gün sonra yeniden hatırlat (0 = yalnızca bir kez) [0–365] (3.4.0) |
| `room_desktop` | açık | Dolu sürücülerde yer aç – Bu bilgisayarda ileti (3.4.0) |
| `room_phone` | açık | Dolu sürücülerde yer aç – Telefonda ileti (3.4.0) |
| `diary_on` | açık | Oyun günlüğü – Günlük tut (3.4.1) |
| `diary_min` | 3 | Oyun günlüğü – Daha kısa oturumlar sayılmaz (dakika) [0–120] (3.4.1) |
| `diary_gap` | 10 | Oyun günlüğü – … dakikaya kadar ara aynı oturum sayılır [0–240]. Yeniden başlatma veya çökme için. Aranın kendisi sayılmaz. (3.4.1) |
| `diary_break` | 0 | Oyun günlüğü – … dakika sonra mola hatırlat (0 = hiç) [0–1440] (3.4.1) |
| `diary_limit` | 0 | Oyun günlüğü – Bir günde … dakika oynadığımda haber ver (0 = hiç) [0–1440] (3.4.1) |
| `diary_report` | `none` | Oyun günlüğü – Özet gönder: `none` = Hiçbir zaman / `week` = Her hafta, pazartesi / `month` = Her ay, ayın ilk günü (3.4.1) |
| `diary_max` | 24 | Oyun günlüğü – Daha uzun oturumlar sayılmaz (saat) [0–168]. Biri oyunu kapatmayı unutmuş. 0 = her oturum sayılır. (3.4.1) |
| `diary_day` | 0 | Oyun günlüğü – Gün saat …'de başlar [0–12]. 5 seçilirse, dörde kadar süren bir oyun gecesi önceki akşama yazılır. (3.4.1) |
| `diary_never` | `[]` | Oyun günlüğü – Günlüğe yazma. Virgülle ayrılmış AppID'ler: örneğin bütün gün açık duran Steam programları. (3.4.1) |
| `diary_keep` | 0 | Oyun günlüğü – Oturumları … gün sonra unut [0–36500]. 0 = hep sakla. Unutulan geri getirilemez. (3.4.1) |
| `diary_break_again` | 30 | Oyun günlüğü – … ve her … dakikada bir yeniden (0 = yalnızca bir kez) [0–1440] (3.4.1) |
| `diary_hour` | 9 | Oyun günlüğü – Özet saat …'den önce gelmesin [0–23] (3.4.1) |
| `diary_desktop` | açık | Oyun günlüğü – Bu bilgisayarda ileti (3.4.1) |
| `diary_phone` | açık | Oyun günlüğü – Telefonda ileti (3.4.1) |
| `trophy_own` | kapalı | Kupa dolabı – Yalnızca bu programın yardımı olmayan oyunlar. Başarım modunun çalıştığı veya tamamladığı her oyunu, programın hatırladığı kadarıyla dışarıda bırakır. (3.4.3) |
| `trophy_on` | kapalı | Kupa dolabı – Yenilerini kendiliğinden ara (3.4.3) |
| `trophy_hours` | 24 | Kupa dolabı – Her … saatte bir bak [1–336] (3.4.3) |
| `trophy_tell` | `none` | Kupa dolabı – Nadir bir tane gelince bildir: `none` = Hiçbir zaman / `own` = Yalnızca bu programın yardımı olmayan oyunlar / `all` = Tüm oyunlar (3.4.3) |
| `trophy_rare` | 5 | Kupa dolabı – Bildirim için nadir: oyuncuların en çok %…'i [0.1–50] (3.4.3) |
| `trophy_secret` | açık | Kupa dolabı – Gizli başarımların metnini göster (3.4.3) |
| `trophy_zero` | açık | Kupa dolabı – %0,0 olan başarımları say. Steam, başarım yepyeni olduğunda veya sayıları bozuk olduğunda da %0,0 yazar. (3.4.3) |
| `trophy_per_game` | 0 | Kupa dolabı – Listede oyun başına en çok … [0–50]. 0 = her oyunun en nadir 50'si. Toplamlar her zaman hepsini sayar. (3.4.3) |
| `trophy_most` | 0 | Kupa dolabı – …'den çok başarımı olan oyunları çıkar [0–10000]. 0 = sınır yok. Bazı oyunlar binlercesini bedavaya dağıtır. (3.4.3) |
| `trophy_skip` | `[]` | Kupa dolabı – Bu oyunları çıkar. Virgülle ayrılmış AppID'ler. Ne listede ne de toplamlarda sayılırlar. (3.4.3) |
| `trophy_days` | 30 | Kupa dolabı – Yüzdeleri … gün sonra yeniden oku [1–365]. Arada yalnızca yeni başarımı olan oyunlar sorulur. Büyük bir kütüphanede bu çok bekleme kazandırır. (3.4.3) |
| `trophy_batch` | 50 | Kupa dolabı – Steam'e sorgu başına oyun [5–100] (3.4.3) |
| `trophy_pause` | 1 | Kupa dolabı – İki sorgu arası bekleme, saniye [0.5–30] (3.4.3) |
| `trophy_desktop` | açık | Kupa dolabı – Bu bilgisayarda ileti (3.4.3) |
| `trophy_phone` | açık | Kupa dolabı – Telefonda ileti (3.4.3) |
| `pile_on` | açık | Utanç yığını – Yığını takip et. Günde birkaç kez bakar ve grafik ile bildirimler için günde bir kez yığının yüksekliğini not eder. Bunun için Steam'e hiçbir şey sorulmaz. (3.4.4) |
| `pile_touch` | 15 | Utanç yığını – Gerçekte … dakikadan az oynanan = hiç dokunulmamış [0–600] (3.4.4) |
| `pile_rest` | 60 | Utanç yığını – … gün oynanmazsa yarım kalmış sayılır [1–3650] (3.4.4) |
| `pile_time` | `main` | Utanç yığını – Hangi bitirme süresi sayılsın: `main` = Hikâye (önerilen) / `extra` = Hikâye ve ekstralar / `full` = Her şey (%100). Yoksa en yakın olan kullanılır. Kendi girdiğin süreler her zaman önceliklidir. (3.4.4) |
| `pile_done` | 100 | Utanç yığını – Bitirme süresinin % … kadarından itibaren bitmiş [10–500]. Steam jeneriği görüp görmediğini söylemez, bu yüzden saatler yetmek zorunda. Bir oyun yanlışsa listede elle ayarla. (3.4.4) |
| `pile_full` | açık | Utanç yığını – Tüm başarımlar = ustalaşılmış. Yalnızca kendin açtıysan. Bu programın başarım açtığı oyunlar da hiç oynamadığın oyunlar da sayılmaz. (3.4.4) |
| `pile_guess` | 0 | Utanç yığını – Süresi bilinmeyen oyunlar: … saat varsay (0 = açık bırak) [0–1000]. Kalan süre ve "bitmiş" için geçerlidir. Bu süreler ~ ile işaretlenir. (3.4.4) |
| `pile_igdb` | açık | Utanç yığını – Eksik süreleri IGDB'ye sor. Yalnızca kendi ücretsiz IGDB anahtarınla; kütüphanedeki bitirme süreleriyle aynı anahtar. Onsuz yalnızca kayıtlı ve kendi sürelerin sayılır. (3.4.4) |
| `pile_going` | açık | Utanç yığını – Şu an oynadıklarım da yığında olsun (3.4.4) |
| `pile_free` | kapalı | Utanç yığını – Ücretsiz oyunları say (3.4.4) |
| `pile_family` | kapalı | Utanç yığını – Steam ailesinden ödünç alınan oyunları say (3.4.4) |
| `pile_never` | `[]` | Utanç yığını – Yığına koyma. Virgülle ayrılmış AppID'ler: örneğin performans testleri ve araçlar. (3.4.4) |
| `pile_order` | `near` | Utanç yığını – Sırada ne bitirilsin: `near` = Önce en çok ilerlenen / `short` = Önce en çabuk biten / `old` = Önce en uzun süredir bekleyen / `long` = Önce en uzun olan (3.4.4) |
| `pile_next_max` | 0 | Utanç yığını – Yalnızca en fazla … saati kalan oyunları öner (0 = hepsi) [0–10000] (3.4.4) |
| `pile_pace` | 0 | Utanç yığını – Haftada … saat oynuyorum (0 = hesapla) [0–168]. Oyun günlüğünden, günlük henüz yeniyse Steam'deki son iki haftadan hesaplanır. Idle oynamak değildir. (3.4.4) |
| `pile_pace_days` | 30 | Utanç yığını – Son … günden hesapla [7–365] (3.4.4) |
| `pile_cheer` | kapalı | Utanç yığını – Bir oyunu bitirdiğimde haber ver (3.4.4) |
| `pile_report` | `none` | Utanç yığını – Özet gönder: `none` = Hiçbir zaman / `week` = Her hafta, pazartesi / `month` = Her ay, ayın ilk günü (3.4.4) |
| `pile_hour` | 9 | Utanç yığını – Özet saat …'den önce gelmesin [0–23] (3.4.4) |
| `pile_desktop` | açık | Utanç yığını – Bu bilgisayarda ileti (3.4.4) |
| `pile_phone` | açık | Utanç yığını – Telefonda ileti (3.4.4) |
| `gone_on` | açık | Artık satılmıyor – Mağazayı kendiliğinden izle. Bir oyunun kaybolduğu gün ancak böyle bilinir. Her 200 oyun için Steam'e bir soru gider, anahtar ve oturum gerekmez. (3.4.7) |
| `gone_tell` | `none` | Artık satılmıyor – Bildirim gönder: `none` = Hiçbir zaman / `gone` = Bir oyun kaybolunca / `both` = Biri kaybolunca veya geri gelince (3.4.7) |
| `gone_order` | `newest` | Artık satılmıyor – Listenin sırası: `newest` = En son kaybolan önce / `name` = Ada göre / `hours` = En çok oynanan önce (3.4.7) |
| `gone_wishes` | kapalı | Artık satılmıyor – İstek listemi de izle. Oradan kaybolanı Steam'den artık hiç satın alamazsın. Bu oyunlar listede kalple işaretlidir. (3.4.7) |
| `gone_elsewhere` | açık | Artık satılmıyor – Başka bir ülkede hâlâ satılıyor mu diye bak. Eksik oyunları ABD mağazasına sorar (ABD'de İngiltere mağazasına). Orada satılanlar listede "ülkende yok" diye geçer. Ülken, istek listesi için ayarlanandır. (3.4.7) |
| `gone_apps` / `gone_tools` | kapalı / kapalı | Artık satılmıyor – Programlar da / Araçlar da (4.0.6) |
| `gone_demos` | kapalı | Artık satılmıyor – Demolar ve test sürümleri de. Bunlar hiç tek başına satılmadı. Mağaza sayfası yoksa ne olduğunu yalnızca ad söyler, örneğin "Playtest" veya "Demo". (4.0.6) |
| `gone_family` | kapalı | Artık satılmıyor – Steam ailesinden ödünç alınan oyunları say (3.4.7) |
| `gone_sure` | 12 | Artık satılmıyor – … saat sonra hâlâ yoksa say [0–72]. Steam mağazasının ara sıra kötü günü olur. 0 = ilk bakış yeterlidir. (3.4.7) |
| `gone_hours` | 24 | Artık satılmıyor – Her … saatte bir bak [6–336] (3.4.7) |
| `gone_batch` | 200 | Artık satılmıyor – Steam'e sorgu başına oyun [20–200] (3.4.7) |
| `gone_pause` | 2 | Artık satılmıyor – İki sorgu arası bekleme, saniye [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | Artık satılmıyor – Bu oyunları çıkar. Virgülle ayrılmış AppID'ler. Ne listede ne de toplamlarda sayılırlar. (3.4.7) |
| `gone_desktop` | açık | Artık satılmıyor – Bu bilgisayarda ileti (3.4.7) |
| `gone_phone` | açık | Artık satılmıyor – Telefonda ileti (3.4.7) |
| `addon_on` | açık | Oyunlarının DLC'leri – Fiyatları kendiliğinden güncel tut. Her 200 oyun ve her 200 DLC için Steam'e bir soru, anahtar veya giriş gerekmez. (3.4.9) |
| `addon_tell` | `none` | Oyunlarının DLC'leri – Bildirim gönder: `none` = Hiçbir zaman / `sale` = Eksik bir DLC indirime girince / `new` = Yeni bir DLC çıkınca / `both` = İkisi de (3.4.9) |
| `addon_cut` | 50 | Oyunlarının DLC'leri – Bu indirimden itibaren, % [1–100] (3.4.9) |
| `addon_max` | 0 | Oyunlarının DLC'leri – Yalnızca bu fiyata kadar (0 = fark etmez) [0–1000]. Mağazanın para biriminde. Yalnızca bildirimler için geçerlidir, liste her zaman her şeyi gösterir. (3.4.9) |
| `addon_order` | `cut` | Oyunlarının DLC'leri – Listenin sırası: `cut` = Önce en büyük indirim / `price` = Önce en ucuz / `name` = Ada göre / `game` = Oyuna göre / `newest` = Önce en yeni (3.4.9) |
| `addon_games_order` | `near` | Oyunlarının DLC'leri – Oyunların sırası: `near` = Önce en az eksiği olan / `cost` = Önce tamamlaması en ucuz olan / `name` = Ada göre / `hours` = En çok oynanan önce (3.4.9) |
| `addon_music` | açık | Oyunlarının DLC'leri – Oyun müziklerini say (3.4.9) |
| `addon_soon` | kapalı | Oyunlarının DLC'leri – Duyurulan DLC'leri de göster (3.4.9) |
| `addon_off` | kapalı | Oyunlarının DLC'leri – Satın alınamayan DLC'leri de göster. Asla eksik sayılmazlar, yoksa kimse bir oyunu tamamlayamazdı. (3.4.9) |
| `addon_family` | kapalı | Oyunlarının DLC'leri – Steam ailesinden ödünç alınan oyunları say (3.4.9) |
| `addon_played` | 0 | Oyunlarının DLC'leri – Yalnızca en az … saat oynananlar [0–10000] (3.4.9) |
| `addon_hours` | 24 | Oyunlarının DLC'leri – Her … saatte bir bak [6–336] (3.4.9) |
| `addon_days` | 7 | Oyunlarının DLC'leri – Her … günde bir yeni DLC ara [1–90] (3.4.9) |
| `addon_batch` | 200 | Oyunlarının DLC'leri – Steam'e sorgu başına oyun [20–200] (3.4.9) |
| `addon_pause` | 2 | Oyunlarının DLC'leri – İki sorgu arası bekleme, saniye [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | Oyunlarının DLC'leri – Bu oyunları çıkar. Oyunların veya tek tek DLC'lerin AppID'leri, virgülle ayrılmış. Ne listede ne de toplamlarda sayılırlar. (3.4.9) |
| `addon_desktop` | açık | Oyunlarının DLC'leri – Bu bilgisayarda ileti (3.4.9) |
| `addon_phone` | açık | Oyunlarının DLC'leri – Telefonda ileti (3.4.9) |
| `lo_on` | açık | Başlatma seçenekleri – Kendiliğinden bak. Bu bilgisayardaki tek dosyayı okur. Steam'e hiçbir şey sorulmaz. (3.5.0) |
| `lo_auto` | açık | Başlatma seçenekleri – Değişiklikleri Steam kapanır kapanmaz yaz. Kapalı: “Şimdi yaz”a basana kadar beklerler. Steam bunun için asla kapatılmaz. (3.5.0) |
| `lo_notice` | açık | Başlatma seçenekleri – Bu programın dışında değişenleri not et. Bu olmadan Steam'in unuttuğu hiçbir şey geri getirilemez. (3.5.0) |
| `lo_order` | `name` | Başlatma seçenekleri – Listenin sırası: `name` = Ada göre / `hours` = En çok oynanan önce / `changed` = Son değişen önce (3.5.0) |
| `lo_minutes` | 60 | Başlatma seçenekleri – Her … dakikada bir bak [5–1440] (3.5.0) |
| `lo_wait` | 10 | Başlatma seçenekleri – Steam kapandıktan sonra … saniye bekle [0–120] (3.5.0) |
| `lo_hints` | açık | Başlatma seçenekleri – Hataya benzeyeni söyle. Kapanmamış tırnak, iki kez yazılmış sözcük, eksik %command%. Yalnızca ipucu: bir oyunun ne anladığını yalnızca o bilir. (3.5.0) |
| `lo_tools` | kapalı | Başlatma seçenekleri – Kütüphanende olmayanlar da. İade edilen oyunlar ve araçlar seçeneklerini çoğu zaman geride bırakır. Steam burada yalnızca numaralarını verir. (3.5.0) |
| `lo_keep` | 365 | Başlatma seçenekleri – Değişiklikleri … gün sakla (0 = süresiz) [0–3650] (3.5.0) |
| `lo_backups` | 10 | Başlatma seçenekleri – Steam dosyasının kopyaları [1–50]. Her yazmadan önce bir tane yapılır. Sayı aşılırsa en eskisi silinir. (3.5.0) |
| `lo_desktop` | açık | Başlatma seçenekleri – Bu bilgisayarda ileti (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | Başlatma seçenekleri – Şablon olarak kaydet (3.5.0) |
| `players_on` | açık | Oyuncu sayıları – Kendiliğinden bak. Steam her soruda tek bir oyun için yanıt verir. Bu yüzden büyük bir kütüphane, anahtar veya oturum olmadan güne yayılan küçük parçalar hâlinde sorulur. (3.5.2) |
| `players_hours` | 24 | Oyuncu sayıları – Her … saatte bir bak [3–336] (3.5.2) |
| `players_tell` | `none` | Oyuncu sayıları – Bildirim gönder: `none` = Hiçbir zaman / `wake` = Bir oyun uyandığında / `fall` = Bir oyun uykuya daldığında / `both` = İkisi de (3.5.2) |
| `players_order` | `most` | Oyuncu sayıları – Listenin sırası: `most` = En çok oyuncu önce / `least` = En az oyuncu önce / `change` = En büyük fark önce / `name` = Ada göre / `hours` = En çok oynanan önce (3.5.2) |
| `players_tiny` | 20 | Oyuncu sayıları – Neredeyse kimse: … oyuncudan az [2–1000] (3.5.2) |
| `players_big` | 10000 | Oyuncu sayıları – Kalabalık: … oyuncudan itibaren [100–1000000] (3.5.2) |
| `players_rise` | 200 | Oyuncu sayıları – Uyanıyor: olağandan en az % … fazla [20–5000] (3.5.2) |
| `players_fall` | 70 | Oyuncu sayıları – Uykuya dalıyor: olağandan en az % … az [20–95] (3.5.2) |
| `players_least` | 50 | Oyuncu sayıları – … ve en az bu kadar oyuncu [1–100000]. Yoksa bir oyuncudan dörde çıkmak % 300'lük bir akın sayılırdı. (3.5.2) |
| `players_days` | 14 | Oyuncu sayıları – Olağan, son … günün ortancasıdır [3–60]. Programın bir oyun için neyin olağan olduğunu söyleyebilmesi için kendi kayıtlarından üç gün gerekir. (3.5.2) |
| `players_sure` | 3 | Oyuncu sayıları – Ancak … saat sonra da öyleyse sayılır [0–72]. Sabahın dördünde her oyun sessizdir. 0 = ilk bakış sayılır. (3.5.2) |
| `players_played` | kapalı | Oyuncu sayıları – Yalnızca oynadığım oyunlar (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | kapalı / kapalı / kapalı | Oyuncu sayıları – Programlar da / Araçlar da / Demolar da (4.0.6) |
| `players_family` | açık | Oyuncu sayıları – Steam ailesinden ödünç alınan oyunları say (3.5.2) |
| `players_skip` | `[]` | Oyuncu sayıları – Bu oyunları çıkar. Virgülle ayrılmış AppID'ler. Ne listede ne de toplamlarda sayılırlar. (3.5.2) |
| `players_batch` | 200 | Oyuncu sayıları – Her bakışta oyun sayısı [20–2000]. Otomatik bakış bu kadar oyunu sorar, sonrakiler 15 dakika sonra gelir. Düğme hepsini sorar. (3.5.2) |
| `players_pause` | 1.5 | Oyuncu sayıları – İki sorgu arası bekleme, saniye [0.5–30] (3.5.2) |
| `players_keep` | 60 | Oyuncu sayıları – Günlük sayıları … gün sakla [7–365] (3.5.2) |
| `players_desktop` | açık | Oyuncu sayıları – Bu bilgisayarda ileti (3.5.2) |
| `players_phone` | açık | Oyuncu sayıları – Telefonda ileti (3.5.2) |
| `cl_on` | açık | Steam Cloud'daki kayıtlar – Listeyi güncel tut. Ücretsiz paketlerin web oturumunu ve her seferinde Steam'e tek bir soruyu gerektirir. (3.5.3) |
| `cl_days` | 3 | Steam Cloud'daki kayıtlar – Her … günde bir bak [1–90] (3.5.3) |
| `cl_copy` | kapalı | Steam Cloud'daki kayıtlar – Yeni ve değişen dosyaları kendiliğinden kopyala. İlk seferde uzun sürebilir: her oyun bir soru, her dosya bir indirme demektir. (3.5.3) |
| `cl_dir` | `""` | Steam Cloud'daki kayıtlar – Kopyaların klasörü. Boş = belgelerinizdeki “Steam-Cloud”. Her oyun kendi klasörünü alır. (3.5.3) |
| `cl_scope` | `all` | Steam Cloud'daki kayıtlar – Hangi oyunlar: `all` = Bulutta dosyası olan tümü / `only` = Yalnızca listedekiler / `except` = Listedekiler dışında hepsi / `absent` = Yalnızca bu bilgisayarda yüklü olmayanlar (3.5.3) |
| `cl_games` | `[]` | Steam Cloud'daki kayıtlar – Oyun listesi (AppID). Virgülle ayrılmış sayılar, örneğin 620, 440. AppID mağaza sayfasının adresindedir. (3.5.3) |
| `cl_hidden` | kapalı | Steam Cloud'daki kayıtlar – Gizli oyunların dosyalarını da kopyala. O zaman adları bir klasörün üstünde herkese görünür. (3.5.3) |
| `cl_keep` | 3 | Steam Cloud'daki kayıtlar – Her dosyanın saklanacak eski sürümleri [0–50]. Oyunun “_old” klasöründe dururlar. 0 = yeni sürüm eskisinin yerini alır. (3.5.3) |
| `cl_recheck` | 14 | Steam Cloud'daki kayıtlar – Her oyuna … gün sonra yeniden bak [1–365]. Steam'in listesi yalnızca sayıyı ve yuvarlanmış boyutu gösterir. Büyümeden değişen bir dosya da böyle bulunur. (3.5.3) |
| `cl_file_mb` | 500 | Steam Cloud'daki kayıtlar – … MB'tan büyük dosyaları atla [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Steam Cloud'daki kayıtlar – Sürücüde en az … MB boş bırak (0 = bakma) [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Steam Cloud'daki kayıtlar – İki sorgu arası bekleme, saniye [0.5–30] (3.5.3) |
| `cl_order` | `size` | Steam Cloud'daki kayıtlar – Listenin sırası: `size` = Önce en büyükler / `name` = Ada göre / `files` = Önce en çok dosyası olanlar / `copied` = Önce son kopyalananlar (3.5.3) |
| `cl_tell` | `trouble` | Steam Cloud'daki kayıtlar – Kopyalanan dosyalar hakkında iletiler: `trouble` = Yalnızca bir sorun olursa / `all` = Bir şey kopyalandığında her zaman / `none` = Asla (3.5.3) |
| `cl_desktop` | açık | Steam Cloud'daki kayıtlar – Bu bilgisayarda ileti (3.5.3) |
| `cl_phone` | açık | Steam Cloud'daki kayıtlar – Telefonda ileti (3.5.3) |
| `jot_tell` | `none` | Oyun notları – Hatırlat: `none` = Hiçbir zaman / `start` = Bir oyun başladığında / `stop` = Bir oyun kapandığında / `both` = İkisi de. Oyun başlarken notu görünür, sonunda nerede kaldığın sorulur. Bu programın açık tuttuğu oyunlar sayılmaz. (3.5.5) |
| `jot_scale` | `stars` | Oyun notları – Puan türü: `stars` = Beş yıldız, yarımlarla / `ten` = 1 - 10 / `hundred` = 1 - 100 (3.5.5) |
| `jot_order` | `changed` | Oyun notları – Listenin sırası: `changed` = Son değişenler önce / `name` = Ada göre / `rating` = En yüksek puan önce / `hours` = En çok oynanan önce (3.5.5) |
| `jot_pinned` | kapalı | Oyun notları – Yalnızca sabitlenen oyunları hatırlat (3.5.5) |
| `jot_known` | kapalı | Oyun notları – Sonunda yalnızca oyunun zaten notu varsa sor (3.5.5) |
| `jot_after` | 10 | Oyun notları – Yalnızca bu kadar dakika oynadıktan sonra sor [0–600] (3.5.5) |
| `jot_again` | 60 | Oyun notları – Aynı notu en erken … dakika sonra yeniden göster [0–1440] (3.5.5) |
| `jot_show` | 300 | Oyun notları – Bildirimde notun karakter sayısı [20–1000] (3.5.5) |
| `jot_never` | `[]` | Oyun notları – Bu oyunları asla hatırlatma (virgülle ayrılmış AppID'ler) (3.5.5) |
| `jot_desktop` | açık | Oyun notları – Bu bilgisayarda ileti (3.5.5) |
| `jot_phone` | kapalı | Oyun notları – Telefonda ileti. Bildirim oyunun adını ve bir not olduğunu söyler. Yazdıkların içinde yer almaz. (3.5.5) |
| `shops_on` | kapalı | Diğer mağazalardaki oyunlar – Listeleri kendiliğinden oku. Yalnızca bildirimler için gerekir. Kapalıyken dosyalar sayfayı açtığında okunur. (3.5.6) |
| `shops_hours` | 24 | Diğer mağazalardaki oyunlar – Her … saatte bir bak [1–336] (3.5.6) |
| `shops_tell` | `none` | Diğer mağazalardaki oyunlar – Bildirim gönder: `none` = Hiçbir zaman / `double` = Bir oyuna iki kez sahip olduğumda / `wish` = İstediğim oyun başka yerde zaten bendeyse / `both` = İkisi de (3.5.6) |
| `shops_order` | `name` | Diğer mağazalardaki oyunlar – Listenin sırası: `name` = Ada göre / `shop` = Mağazaya göre / `hours` = En çok oynanan önce (3.5.6) |
| `shops_epic` | açık | Diğer mağazalardaki oyunlar – Epic Games Launcher. Kurulu oyunlarını, genellikle Epic kitaplığının kalanını da bilir. (3.5.6) |
| `shops_galaxy` | açık | Diğer mağazalardaki oyunlar – GOG Galaxy (3.5.6) |
| `shops_linked` | açık | Diğer mağazalardaki oyunlar – GOG Galaxy'ye bağlı olanlar da. Galaxy'de Epic, Xbox, Ubisoft veya başkalarını bağladıysan onların oyunları da listelenir. Steam dışarıda kalır. (3.5.6) |
| `shops_heroic` | açık | Diğer mağazalardaki oyunlar – Heroic Games Launcher. Epic, GOG ve Amazon'u bilir, Linux ve Mac'te de. (3.5.6) |
| `shops_amazon` | açık | Diğer mağazalardaki oyunlar – Amazon Games (3.5.6) |
| `shops_loose` | açık | Diğer mağazalardaki oyunlar – Karşılaştırırken sürümü yok say. Adın ardındaki "Ultimate Edition" veya "GOTY" sayılmaz. Böyle eşleşmeler "muhtemelen" ile işaretlenir. Remaster'lar ayrı oyun kalır. (3.5.6) |
| `shops_family` | kapalı | Diğer mağazalardaki oyunlar – Steam ailesinden ödünç alınan oyunları say (3.5.6) |
| `shops_wishes` | açık | Diğer mağazalardaki oyunlar – Steam istek listemle karşılaştır. İstek listesinin bu programın en son okuduğu hâlini kullanır; bunun için Steam'e sorulmaz. (3.5.6) |
| `shops_apart` | `[]` | Diğer mağazalardaki oyunlar – Bu oyunları asla karşılaştırma. Aralarında virgül olan adlar; yalnızca tesadüfen aynı adı taşıyan oyunlar için. Listede sağ tık da aynısını yapar. (3.5.6) |
| `shops_desktop` | açık | Diğer mağazalardaki oyunlar – Bu bilgisayarda ileti (3.5.6) |
| `shops_phone` | açık | Diğer mağazalardaki oyunlar – Telefonda ileti (3.5.6) |
| `comp_on` | açık | Oyunların için programlar – Programları kendiliğinden başlat ve kapat. Kapalı: artık hiçbir şey başlamaz. Şu an açık olan, oyundan sonra yine kapatılır. (3.5.8) |
| `comp_linger` | 15 | Oyunların için programlar – Oyundan sonra bekle (saniye) [0–600]. Oyun bu sürede çöker ya da yeniden başlarsa programlar açık kalır. (3.5.8) |
| `comp_grace` | 10 | Oyunların için programlar – Kapanma süresi (saniye) [1–120]. Sonrasında kapanmamış sayılır. Zorla kapatma yalnızca programda seçtiysen yapılır. (3.5.8) |
| `comp_keep` | 100 | Oyunların için programlar – Geçmişteki kayıtlar (0 = yok) [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | Oyunların için programlar – Bildirim gönder: `none` = Hiçbir zaman / `trouble` = Yalnızca bir sorun olursa / `all` = Her başlatma ve kapatmada (3.5.8) |
| `comp_never` | `[]` | Oyunların için programlar – Hiç program başlatmayan oyunlar (virgülle ayrılmış AppID'ler) (3.5.8) |
| `comp_desktop` | açık | Oyunların için programlar – Bu bilgisayarda ileti (3.5.8) |
| `comp_phone` | kapalı | Oyunların için programlar – Telefonda ileti (3.5.8) |
| `mods_on` | açık | Atölye modları – Modlarımı izle. Her 100 mod için Steam'e bir soru, anahtar ve oturum gerekmez. (3.5.9) |
| `mods_hours` | 12 | Atölye modları – Her … saatte bir bak [1–336] (3.5.9) |
| `mods_fresh` | 14 | Atölye modları – … gün boyunca yeni güncellenmiş sayılır [1–365] (3.5.9) |
| `mods_sure` | 6 | Atölye modları – Kaybolan modu ancak … saat sonra bildir [0–72]. O zamana kadar ikinci bir bakış da aynısını söylemelidir. Bazı yapımcılar bir modu yalnızca üzerinde çalışırken kısa süre gizler. (3.5.9) |
| `mods_skip` | `[]` | Atölye modları – Bu oyunların modlarını dışarıda bırak. Virgülle ayrılmış sayılar, örneğin 620, 440. AppID mağaza sayfasının adresindedir. (3.5.9) |
| `mods_copy` | kapalı | Atölye modları – Yeni ve değişen modları kendiliğinden kopyala. Modların kendisi kadar yer daha gerekir. Ne kadar olduğunu liste gösterir. (3.5.9) |
| `mods_dir` | `` | Atölye modları – Kopyaların klasörü. Boş = belgelerinizdeki “Steam-Workshop”. İçinde her oyun için, onun içinde de her mod için bir klasör. (3.5.9) |
| `mods_scope` | `all` | Atölye modları – Hangi oyunların modları kopyalansın: `all` = Modu olan tüm oyunlar / `only` = Yalnızca listedekiler / `except` = Listedekiler dışında hepsi (3.5.9) |
| `mods_games` | `[]` | Atölye modları – Oyun listesi (AppID). Virgülle ayrılmış sayılar, örneğin 620, 440. AppID mağaza sayfasının adresindedir. (3.5.9) |
| `mods_gone_only` | kapalı | Atölye modları – Yalnızca kaybolan modları kopyala. Çok yer kazandırır, ama Steam daha hızlı davranıp program fark etmeden dosyaları silebilir. (3.5.9) |
| `mods_hidden` | kapalı | Atölye modları – Gizli oyunların modlarını da kopyala. O zaman adları bir klasörün üstünde herkese görünür. (3.5.9) |
| `mods_keep` | 1 | Atölye modları – Her modun saklanacak eski sürümleri [0–20]. Oyunun “_old” klasöründedirler: bir güncelleme kaydınızı bozarsa geri dönüş yolu. 0 = yeni sürüm eskisinin yerini alır. (3.5.9) |
| `mods_item_mb` | 5000 | Atölye modları – … MB'tan büyük modları atla [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | Atölye modları – Sürücüde en az … MB boş bırak (0 = bakma) [0–1000000] (3.5.9) |
| `mods_order` | `state` | Atölye modları – Listenin sırası: `state` = Önce ilgi isteyenler / `changed` = Son değişenler önce / `name` = Ada göre / `game` = Oyuna göre / `size` = Önce en büyükler (3.5.9) |
| `mods_tell` | `none` | Atölye modları – Modlarla ilgili bildirimler: `none` = Hiçbir zaman / `gone` = Yalnızca biri kaybolunca / `update` = Yalnızca güncellemelerde / `both` = Her ikisinde (3.5.9) |
| `mods_desktop` | açık | Atölye modları – Bu bilgisayarda ileti (3.5.9) |
| `mods_phone` | açık | Atölye modları – Telefonda ileti (3.5.9) |
| `dl_on` | açık | Steam indirmeleri – Steam'in indirmelerini takip et. Steam'in bu bilgisayara zaten yazdıklarını okur ve bitenlerin listesini tutar. Bunun için Steam'e çevrim içi hiçbir şey sorulmaz. (3.4.6) |
| `dl_yield` | kapalı | Steam indirmeleri – Idle, indirmelere yol versin. Yalnızca Steam, idle yüzünden bir indirmeyi beklettiğinde. Oyun süresi, başarımlar ve kartlar her şey inene kadar duraklar, sonra kendiliğinden devam eder. Steam'de oyun sırasında indirmeye izin verirsen buna gerek yoktur. (3.4.6) |
| `dl_power` | `wait` | Steam indirmeleri – İndirmeler ve bilgisayarın uykusu: `off` = Birbiriyle ilgisi yok / `wait` = Her şey inene kadar bilgisayar uyanık kalır (önerilir) / `alone` = … ve yalnızca indirmeler de sonunda kapatabilir. Sonunda ne olacağını “Bilgisayar uykusu” altında sen belirlersin; orada bir şey seçilmediği sürece bilgisayar yalnızca uyanık kalır. Duraklattığın veya Steam'in sonraya planladığı indirmeler sayılmaz. (3.4.6) |
| `dl_tell` | `none` | Steam indirmeleri – Bir şey bitince haber ver: `none` = Hiçbir zaman / `each` = Her oyun / `all` = Her şey inince bir kez (3.4.6) |
| `dl_held` | kapalı | Steam indirmeleri – Steam bir indirmeyi beklettiğinde haber ver (3.4.6) |
| `dl_unit` | `bytes` | Steam indirmeleri – Hızı şu birimle göster: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Steam indirmeleri – … dakika bekletilince harekete geç [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Steam indirmeleri – En fazla … dakika yol ver [5–1440]. Sonra idle devam eder ve yalnızca başka bir indirme için yeniden yol verir. Yol verildiği hâlde hiçbir şey inmezse 15 dakika sonra devam eder. (3.4.6) |
| `dl_yield_from` | 0 | Steam indirmeleri – Yalnızca saat …'den itibaren yol ver [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Steam indirmeleri – … saat …'e kadar [0–23]. Aynı saat iki kez yazılırsa tüm gün demektir. (3.4.6) |
| `dl_every` | 15 | Steam indirmeleri – Bekleyen bir şey varken: … saniyede bir bak [5–600] (3.4.6) |
| `dl_calm` | 60 | Steam indirmeleri – Yoksa: … saniyede bir bak [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Steam indirmeleri – Yalnızca … MB'tan itibaren haber ver [0–1000000] (3.4.6) |
| `dl_tools` | kapalı | Steam indirmeleri – Steam'in kendi araçlarını say (Proton, yeniden dağıtılabilirler) (3.4.6) |
| `dl_never` | `[]` | Steam indirmeleri – Bu oyunları yok say. Virgülle ayrılmış AppID'ler. Ne gösterilir ne bildirilir ve idle onlara yol vermez. (3.4.6) |
| `dl_keep` | 365 | Steam indirmeleri – Listeyi … gün sakla (0 = sonsuza dek) [0–3650] (3.4.6) |
| `dl_desktop` | açık | Steam indirmeleri – Bu bilgisayarda ileti (3.4.6) |
| `dl_phone` | açık | Steam indirmeleri – Telefonda ileti (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | oyun kayıtları (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | Onların kayıtlarını da ara (önerilir) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | Steam'e kendi eklediğin oyunlar (2.5.5) |
| `savegame_nonsteam_hidden` | true | Steam'de gizlenenler de (2.5.5) |
| `savegame_nonsteam_unknown` | true | Kayıt yeri bilinmese de göster (2.5.5) |
| `savegame_nonsteam_match` | folder | Veritabanında bul (2.5.5) |
| `savegame_nonsteam_steam_places` | false | Yalnızca Steam sürümüne ait yerleri de denetle (2.5.5) |
| `savegame_nonsteam_folders` | [] | Diğer oyunların klasörleri (; ile ayrılmış) (2.5.5) |
| `savegame_own_games` | [] | Kendi oyunların (2.5.5) |
| `savegame_registry_machine` | true | PC'deki tüm kullanıcıların anahtarları da (geri yükleme yönetici hakkı ister) (2.5.5) |
| `savegame_registry_mode` | merge | Geri yüklerken (2.5.5) |
| `savegame_registry_max_kb` | 10240 | Güvenlik freni – oyun başına en çok KB (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | kayıt düzenleyici (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 Kayıtlar (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Anlaşılır oyun kayıtları, hile menüsü ve modlar (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | koleksiyonları düzenleme |
| `collections_auto_rules` | [] | koleksiyonlar için kendi otomatik kuralların (1.5.3) |
| `collections_min_size` | 2 | yerleşik kuralların en küçük koleksiyonu (1.5.3) |
| `store_search_facts_limit` | 200 | mağaza aramasında “Bitirme sürelerini ve ProtonDB'yi yükle” düğmesine bir tıklamayla sorulan oyun sayısı (1.9.0) |
| `proton_cache_days` | 30 | ProtonDB'ye bir oyunun yeniden sorulmasına kadar geçen gün (1.9.0) |
| `proton_pause_ms` | 300 | ProtonDB'ye iki soru arasındaki bekleme, milisaniye (1.9.0) |
| `bundles_auto` | açık | Liste eskiyince otomatik güncelle (2.1.1) |
| `bundles_cache_hours` | 24 | Şu kadar saat sonra eski (2.1.1) |
| `bundles_full_days` | 14 | Tüm numaraları şu kadar gün sonra yeniden tara (2.1.1) |
| `bundles_pause_ms` | 500 | İki soru arasındaki ara (ms) (2.1.1) |
| `bundles_limit` | 5000 | En fazla gösterilen satır (0 = hepsi, önerilen 5000) (2.1.1) |
| `bundles_double` | store | Çift tık (2.1.1) |
| `cart_max_items` | 50 | Tıklama başına en fazla (2.1.1) |
| `cart_batch` | 10 | Birlikte gönderilen (2.1.1) |
| `cart_pause_ms` | 1000 | İki gönderim arasındaki ara (ms) (2.1.1) |
| `cart_confirm` | açık | Önce bugünkü fiyatlarla listeyi göster (2.1.1) |
| `cart_warn_total` | 50 | Şu tutarın üstünde bir kez daha sor (€, 0 = hiç) (2.1.1) |
| `cart_unmark` | açık | Sonra işaretleri kaldır (2.1.1) |
| `cart_open` | browser | Sonrasında (2.1.1) |
| `pkgs_on` | off | Tüm paket kataloğunu önbelleğe al (2.1.9) |
| `pkgs_scope` | hidden | Kapsam (2.1.9) |
| `pkgs_stream` | açık | Değişen paketleri Steam'in değişiklik listesinden yenile (2.1.9) |
| `pkgs_minutes` | 5 | Değişiklik listesine bakma aralığı (dakika) (2.1.9) |
| `pkgs_full_days` | 30 | Hepsini baştan geçme aralığı (gün) (2.1.9) |
| `pkgs_recent` | 100000 | Kısa turdaki en yeni paket numaraları (2.1.9) |
| `pkgs_pause_ms` | 500 | İki soru arasındaki ara (ms) (2.1.9) |
| `pkgs_single` | off | Paket aramasında tek oyunlu paketleri de göster (2.1.9) |
| `mkt_on` | off | Tüm Steam pazarını önbellekte tut (2.3.8) |
| `mkt_scope` | all | Ne yüklensin (2.3.8) |
| `mkt_auto` | on | Otomatik güncelle (2.3.8) |
| `mkt_days` | 7 | Güncelleme aralığı (gün) (2.3.8) |
| `mkt_pause` | 5 | İki soru arasındaki ara (saniye) (2.3.8) |
| `mkt_rest_minutes` | 5 | "Çok fazla istek" sonrası ara (dakika, her seferinde ikiye katlanır) (2.3.8) |
| `mkt_only` | "" | Yalnızca bu oyunlar (AppID) (2.3.8) |
| `mkt_skip` | "" | Bu oyunları atla (AppID) (2.3.8) |
| `mkt_points` | 60 | Eşya başına saklanacak önceki fiyat (2.3.8) |
| `mkt_results` | 1000 | En fazla gösterilecek sonuç (2.3.8) |
| `mkt_convert` | on | Fiyatları para birimime çevir (2.3.8) |
| `mh_on` | off | Tüm eşyaların fiyat geçmişini yükle (2.4.4) |
| `mh_scope` | all | Ne yüklensin (2.4.4) |
| `mh_own_first` | on | Kendi eşyalarım her şeyden önce (2.4.4) |
| `mh_order` | offers | Önce ne gelsin (2.4.4) |
| `mh_days` | 0 | Bir geçmiş Steam’e yeniden sorulsun (2.4.4) |
| `mh_keep_days` | 0 | Ne kadar geçmiş saklansın (2.4.4) |
| `mh_min_offers` | 0 | Yalnızca en az bu kadar teklifi olan eşyalar (2.4.4) |
| `mh_min_price` | 0.0 | Yalnızca bu fiyattan başlayan eşyalar (ABD doları) (2.4.4) |
| `mh_only` | "" | Yalnızca bu oyunlar (AppID) (2.4.4) |
| `mh_skip` | "" | Bu oyunları atla (AppID) (2.4.4) |
| `mh_pause` | 8 | İki soru arasındaki ara (saniye) (2.4.4) |
| `mh_adapt` | on | “Çok fazla istek” sonrasında kendiliğinden yavaşla (2.4.4) |
| `mh_rest_minutes` | 5 | "Çok fazla istek" sonrası ara (dakika, her seferinde ikiye katlanır) (2.4.4) |
| `mh_cap_gb` | 10 | Bu dosya en fazla bu kadar büyüsün (GB) (2.4.4) |
| `mh_min_free_gb` | 5 | Sürücüde her zaman boş kalsın (GB) (2.4.4) |
| `swap_need` | missing | Kart takası – Aldığın (2.6.5) |
| `swap_fair` | missing | Kart takası – Karşı tarafın aldığı (2.6.5) |
| `swap_keep` | 1 | Kart takası – Her karttan sende kalacak adet (2.6.5) |
| `swap_max` | 20 | Kart takası – Teklif başına en çok bu kadar takas (0 = hepsi) (2.6.5) |
| `swap_foil` | on | Kart takası – Parlak kartları da takas et (yalnızca parlak karşılığı parlak) (2.6.5) |
| `swap_skip_full` | on | Kart takası – En üst seviyedeki rozetleri atla (2.6.5) |
| `swap_keep_theirs` | 1 | Kart takası – Her karttan karşı tarafta kalacak adet (2.6.5) |
| `swap_max_loss` | 0.0 | Kart takası – Kartın en çok bu kadar daha değerli olabilir (0 = fark etmez) (2.6.5) |
| `swap_skip_games` | – | Kart takası – Bu oyunları atla (AppID) (2.6.5) |
| `swap_remember_days` | 3 | Kart takası – Açılan teklifin kartlarını bu kadar gün ayır (0 = hayır) (2.6.5) |
| `swap_most` | 50 | Kart takası – Arama başına en çok bu kadar kişi (0 = hepsi) (2.6.5) |
| `swap_pause` | 8 | Kart takası – İki soru arasındaki ara (saniye) (2.6.5) |
| `swap_login` | off | Kart takası – Kendi oturumunla oku (yalnızca arkadaşlara açık envanterleri de gösterir) (2.6.5) |
| `swap_fill` | on | Kart takası – Kartları takas sayfasının bağlantısında belirt (2.6.5) |
| `swap_only` | off | Kart takası – Yalnızca uyan takası olan kişileri göster (2.6.5) |
| `swap_hours` | 12 | Kart takası – Arkadaş kartları bu kadar saat güncel sayılır (2.6.5) |
| `swap_people` | [] | Kart takası – Kişi ekle (2.6.5) |
| `swap_hidden` | [] | Kart takası – Bu kişiye hiç sorma (2.6.5) |
| `buy_goal` | `set` | Eksik kartları satın al – Hedef: `set` = her seti bir kez tamamla / `level` = seçilen rozet seviyesine kadar (4.0.1) |
| `buy_level` | 5 | Eksik kartları satın al – Bu rozet seviyesine kadar kart topla [1–5] (3.2.7) |
| `buy_foil` | kapalı | Eksik kartları satın al – Parlak rozetler de (pahalı) (3.2.7) |
| `buy_min_have` | 1 | Eksik kartları satın al – Yalnızca en az bu kadar farklı kartı olan setler (0 = hiç başlanmamışlar da) [0–20] (3.2.7) |
| `buy_min_share` | 0 | Eksik kartları satın al – Yalnızca en az bu yüzdede tamamlanmış setler [0–100] (3.2.7) |
| `buy_min_hours` | 0 | Eksik kartları satın al – Yalnızca en az bu kadar saat oynanmış oyunlar [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | Eksik kartları satın al – Bir seferde bu kadar set (0 = tümü) [0–500] (3.2.7) |
| `buy_order` | `fewest` | Eksik kartları satın al – Önce hangi setler: `fewest` = en az eksik kart / `cheap` = en ucuz / `played` = önce en çok oynananlar / `name` = ada göre (3.2.7) |
| `buy_max_card` | 0 | Eksik kartları satın al – İçinde bundan pahalı kart olan setleri atla (0 = sınır yok) [0–1000] (3.2.7) |
| `buy_max_set` | 0 | Eksik kartları satın al – Toplamı bundan pahalı setleri atla (0 = sınır yok) [0–10000] (3.2.7) |
| `buy_budget` | 0 | Eksik kartları satın al – Bir seferde bu tutarı aşma (0 = sınır yok) [0–100000] (3.2.7) |
| `buy_skip_drops` | kapalı | Eksik kartları satın al – Hâlâ ücretsiz kart düşüren oyunları atla (3.2.7) |
| `buy_skip_games` | – | Eksik kartları satın al – Bu oyunları atla (AppID) (3.2.7) |
| `buy_again_days` | 1 | Eksik kartları satın al – Steam'de açılan bir seti bu kadar gün yeniden önerme [0–60] (3.2.7) |
| `buy_per_page` | 15 | Eksik kartları satın al – Bir Steam sayfasındaki farklı kart sayısı [1–100] (3.2.7) |
| `buy_open` | açık | Eksik kartları satın al – Sayfa açılınca eskimiş olanları oku (3.2.7) |
| `buy_pause` | 3 | Eksik kartları satın al – İki soru arasındaki ara (saniye) [1–60] (3.2.7) |
| `buy_hours` | 6 | Eksik kartları satın al – Kartlar ve fiyatlar bu kadar saat güncel sayılır [1–720] (3.2.7) |
| `buy_all` | açık | Eksik kartları satın al – Uyan tüm setlerin fiyatlarını arka planda yavaş yavaş oku (3.9.8) |
| `buy_all_pause` | 8 | Eksik kartları satın al – Arka planda iki soru arasındaki ara (saniye) [3–120] (3.9.8) |
| `buy_all_days` | 7 | Eksik kartları satın al – Fiyatları arka planda bu kadar gün sonra yeniden oku [1–90] (3.9.8) |
| `fc_by` | `total` | Arkadaşlarla karşılaştır – Sıralama ölçüsü: `total` = tüm saatler / `recent` = son iki hafta (3.1.2) |
| `fc_view` | `friends` | Arkadaşlarla karşılaştır – İlk gösterilecek: `friends` = Arkadaşlar / `together` = Bir arkadaş / `games` = Oyun oyun (3.1.2) |
| `fc_open` | açık | Arkadaşlarla karşılaştır – Sayfa açılınca eskimiş olanları oku (3.1.2) |
| `fc_free` | açık | Arkadaşlarla karşılaştır – Oynanmış ücretsiz oyunları da say (3.1.2) |
| `fc_private` | açık | Arkadaşlarla karşılaştır – Saatleri görünmeyen arkadaşları da göster (3.1.2) |
| `fc_played` | kapalı | Arkadaşlarla karşılaştır – Yalnızca ikisinin de oynadığı oyunlar (3.1.2) |
| `fc_min_hours` | 0 | Arkadaşlarla karşılaştır – Oyunlar: yalnızca şu saatten itibaren (0 = hepsi) [0–10000] (3.1.2) |
| `fc_skip_games` | – | Arkadaşlarla karşılaştır – Bu oyunları atla (AppID) (3.1.2) |
| `fc_most` | 0 | Arkadaşlarla karşılaştır – Bir seferde en fazla bu kadar arkadaş (0 = hepsi) [0–2000] (3.1.2) |
| `fc_pause` | 1 | Arkadaşlarla karşılaştır – İki soru arasındaki ara (saniye) [0–60] (3.1.2) |
| `fc_hours` | 24 | Arkadaşlarla karşılaştır – Arkadaşların saatleri şu kadar saat güncel sayılır [1–720] (3.1.2) |
| `fc_hidden` | [] | Arkadaşlarla karşılaştır – Bu kişiye hiç sorma (3.1.2) |
| `ng_kind` | `any` | Oyun gecesi – Neler yapılabilir: `any` = Tüm çok oyunculu oyunlar / `online` = Çevrimiçi / `coop` = Birlikte (eşli) / `versus` = Birbirine karşı / `couch` = Aynı kanepede / `lan` = Yerel ağda (3.6.7) |
| `ng_show` | `any` | Oyun gecesi – Kimde var: `any` = Mümkün olan her şey / `all` = Herkeste var / `share` = Bir kopya yeter / `buy` = Birinde yok (3.6.7) |
| `ng_sort` | `played` | Oyun gecesi – Sıralama: `played` = Birlikte en çok saat / `fresh` = Önce az oynananlar / `liked` = Önce en iyi incelemeler / `name` = Ada göre / `price` = Önce en ucuz (3.6.7) |
| `ng_played` | `any` | Oyun gecesi – Şimdiye kadar oynanan: `any` = Yeni ve bilinen / `new` = Herkes için yeni / `known` = Herkes biliyor (3.6.7) |
| `ng_missing` | 1 | Oyun gecesi – Oyun en fazla bu kadar kişide yoksa satın almayı öner (0 = asla) [0–10] (3.6.7) |
| `ng_price` | 0 | Oyun gecesi – Kişi başı bu fiyata kadar satın almayı öner (0 = fark etmez) [0–500] (3.6.7) |
| `ng_reviews` | 0 | Oyun gecesi – İncelemeler: en az yüzde bu kadarı olumlu (0 = fark etmez) [0–100] (3.6.7) |
| `ng_share` | açık | Oyun gecesi – Bir kopyanın yettiği Remote Play Together oyunlarını say (3.6.7) |
| `ng_free` | açık | Oyun gecesi – Birinin henüz eklemesi gereken ücretsiz oyunları göster (3.6.7) |
| `ng_most` | 2000 | Oyun gecesi – Mağazaya en fazla bu kadar oyun sor [100–20000] (3.6.7) |
| `ng_open` | açık | Oyun gecesi – Grup değişir değişmez eksikleri oku (3.6.7) |
| `ng_names` | açık | Oyun gecesi – Kopyalanan metinde oyunun kimde olmadığını söyle (3.6.7) |
| `ng_skip` | – | Oyun gecesi – Bu oyunları atla (AppID) (3.6.7) |
| `ng_hours` | 24 | Oyun gecesi – Mağaza bilgileri bu kadar saat geçerlidir [1–168] (3.6.7) |
| `fa_by` | `unlocked` | Başarımları karşılaştır – Sıralama ölçüsü: `unlocked` = açılan başarımlar / `perfect` = %100 olan oyunlar / `average` = ortalama ilerleme (3.2.6) |
| `fa_view` | `friends` | Başarımları karşılaştır – İlk gösterilecek: `friends` = Arkadaşlar / `together` = Bir arkadaş / `games` = Oyun oyun (3.2.6) |
| `fa_show` | `all` | Başarımları karşılaştır – Tek arkadaşta göster: `all` = tüm oyunlar / `theirs` = arkadaşında daha fazla / `mine` = sende daha fazla (3.2.6) |
| `fa_open` | açık | Başarımları karşılaştır – Sayfa açılınca eskimiş olanları oku (3.2.6) |
| `fa_secret` | kapalı | Başarımları karşılaştır – Gizli başarımların metnini göster (3.2.6) |
| `fa_started` | kapalı | Başarımları karşılaştır – Yalnızca ikinizin de başladığı oyunlar (3.2.6) |
| `fa_min_total` | 0 | Başarımları karşılaştır – Oyunlar: yalnızca bu kadar başarımdan itibaren (0 = hepsi) [0–5000] (3.2.6) |
| `fa_unplayed` | kapalı | Başarımları karşılaştır – Oynanmamış oyunları da sor (Steam'e daha çok istek) (3.2.6) |
| `fa_most` | 0 | Başarımları karşılaştır – Bir seferde en fazla bu kadar arkadaş (0 = hepsi) [0–2000] (3.2.6) |
| `fa_pause` | 1 | Başarımları karşılaştır – İki soru arasındaki ara (saniye) [0–60] (3.2.6) |
| `fa_single` | 50 | Başarımları karşılaştır – Steam yalnızca oyun oyun yanıt verirse: arkadaş başına en fazla bu kadar oyun (0 = hiç) [0–500] (3.2.6) |
| `fa_hours` | 72 | Başarımları karşılaştır – Arkadaşların başarımları bu kadar saat güncel sayılır [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | Kendini imha modu – Güvenlik sayacı (saniye, en az 120) (2.6.6) |
| `boom_what` | `idle` | Kendini imha modu – İmha türü. "Gerçekten" şu demek: Steam oyunu, Oyna'ya tıklamışsınız gibi başlatır. Programlar, araçlar, güncelleme bekleyen oyunlar ve korumaların dışladığı her şey dışarıda kalır. Başka bir başlatıcıyla çalışan oyunları kendiniz kapatmanız gerekebilir. `idle` = Tüm kütüphane boşta çalışır / `real` = Yüklü tüm oyunlar, gerçekten / `both` = İkisi de: yüklüler gerçekten, kalanı boşta (3.0.2) |
| `boom_phone` | off | Kendini imha modu – Telefonlar bu modu başlatabilir. Kapalı (önerilir): hiçbir telefon başlatamaz, yönetici telefonu bile. Durdurmak her zaman çalışır. Yalnızca burada, bilgisayarda değiştirilebilir. (3.0.2) |
| `boom_real_pause` | 5.0 | Kendini imha modu – Gerçek oyunlar: iki oyun arası (saniye) (3.0.2) |
| `boom_real_max` | 0 | Kendini imha modu – Gerçek oyunlar: en fazla (0 = hepsi) (3.0.2) |
| `boom_real_grace` | 10 | Kendini imha modu – Gerçek oyunlar: kendiliğinden kapanma süresi (saniye) (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | Kendini imha modu – Neler başlar (2.6.6) |
| `boom_excluded` | off | Kendini imha modu – Hariç tutulan oyunları da başlat (2.6.6) |
| `boom_wave` | 10 | Kendini imha modu – Dalga başına oyun (2.6.6) |
| `boom_wave_pause` | 1.0 | Kendini imha modu – İki dalga arası (saniye) (2.6.6) |
| `boom_minutes` | 0 | Kendini imha modu – Şu süre sonra bitir (dakika, 0 = ben durdurana dek) (2.6.6) |
| `boom_min_free_mb` | 0 | Kendini imha modu – Acil fren: şunun altında bitir (MB boş bellek, 0 = kapalı) (2.6.6) |
| `boom_low_priority` | on | Kendini imha modu – İşlemciyi önce Windows'a ve kayda bırak (2.6.6) |
| `boom_resume` | on | Kendini imha modu – Sonra önceki çalışmaya devam et (2.6.6) |
| `boom_backup` | on | Kendini imha modu – Başlamadan önce ayarları ve veritabanlarını yedekle (2.6.6) |
| `boom_beat_seconds` | 1.0 | Kendini imha modu – Kayıt: durumu şu aralıkla yaz (saniye) (2.6.6) |
| `boom_keep_logs` | 10 | Kendini imha modu – Saklanacak kayıt sayısı (2.6.6) |
| `mw_on` | on | Fiyat alarmı – İzleme listesindeki fiyatları denetle (önerilir) (2.6.1) |
| `mw_minutes` | 30 | Fiyat alarmı – Şu kadar dakikada bir denetle (2.6.1) |
| `mw_desktop` | on | Fiyat alarmı – Bu bilgisayarda ileti (2.6.1) |
| `mw_phone` | on | Fiyat alarmı – Telefonda ileti (2.6.1) |
| `mw_quiet` | off | Fiyat alarmı – Sessiz saatler: bu sürede alarm yok (2.6.1) |
| `mw_quiet_from` | 22 | Fiyat alarmı – Sessizlik başlangıcı (saat) (2.6.1) |
| `mw_quiet_to` | 8 | Fiyat alarmı – Sessizlik bitişi (saat) (2.6.1) |
| `mw_quiet_do` | later | Fiyat alarmı – Sessiz saatlerdeki alarmlar (2.6.1) |
| `mw_new_drop` | 10 | Fiyat alarmı – Bu kadar % düşünce haber ver (0 = hayır) (2.6.1) |
| `mw_new_rise` | 0 | Fiyat alarmı – Bu kadar % yükselince haber ver (0 = hayır) (2.6.1) |
| `mw_new_days` | 7 | Fiyat alarmı – Değişim şu süre içinde sayılır (2.6.1) |
| `mw_new_once` | off | Fiyat alarmı – Yalnızca bir kez haber ver, sonra kapat (2.6.1) |
| `mw_source` | lowest | Fiyat alarmı – Hangi fiyat geçerli (2.6.1) |
| `mw_confirm` | 1 | Fiyat alarmı – Yalnızca art arda bu kadar denetimden sonra haber ver (2.6.1) |
| `mw_rearm` | 3 | Fiyat alarmı – Fiyat bu kadar % geri dönünce yeniden hazır (2.6.1) |
| `mw_more` | 10 | Fiyat alarmı – Fiyat bir bu kadar % daha değişirse yeniden haber ver (0 = hayır) (2.6.1) |
| `mw_repeat_hours` | 0 | Fiyat alarmı – Sürdükçe şu kadar saatte bir hatırlat (0 = hayır) (2.6.1) |
| `mw_min_sold` | 0 | Fiyat alarmı – Yalnızca 24 saatte en az bu kadar satıldıysa haber ver (2.6.1) |
| `mw_pause` | 8 | Fiyat alarmı – İki soru arasındaki ara (saniye) (2.6.1) |
| `mw_adapt` | on | Fiyat alarmı – “Çok fazla istek” sonrasında kendiliğinden yavaşla (2.6.1) |
| `mw_rest_minutes` | 5 | Fiyat alarmı – "Çok fazla istek" sonrası ara (dakika, her seferinde ikiye katlanır) (2.6.1) |
| `mw_log_most` | 200 | Fiyat alarmı – Saklanacak geçmiş alarm sayısı (2.6.1) |
| `cleanup_steam_leftovers` | açık | Steam artıkları |

## Telefon kumandası
| Anahtar | Varsayılan | Anlamı |
|---|---|---|
| `remote_enabled` | kapalı | aç/kapat |
| `remote_port` | 8765 | port |
| `remote_address` (2.2.3) | – | QR kodundaki adres; boş = ilki (ev ağı) |
| `remote_tls` | açık | şifreleme |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | sertifika yenileme |
| `remote_relay` (2.1.6) | off | Evde ve dışarıda |
| `remote_relay_url` | – | Posta kutusunun adresi |
| `remote_relay_access` / `remote_relay_key` | – | Posta kutusunun iki anahtarı, şifreli saklanır |
| `remote_relay_actions` | on | Dışarıdayken de kumanda et (kapalı: yalnızca bak) |
| `remote_relay_login` | on | Dışarıdayken de Steam girişi |
| `remote_relay_log` | on | Günlüğü dışarıdayken de göster |
| `remote_phones` (2.5.7) | – | Eşleştirilmiş telefonlar, anahtarları ve yetkileriyle; şifreli saklanır |
| `remote_new_role` | `control` | Yeni eşleştirilen telefonların hakları (`read`, `control`) |
| `remote_relay_admin` | açık | Yönetici telefonlar dışarıdayken de telefonları yönetebilir |
| `remote_control_login` | açık | “Kumanda” hakkı olan telefonlar Steam'de oturum da açabilir |
| `remote_control_settings` (2.9.8) | açık | “Kumanda” hakkı olan telefonlar programın ayarlarını değiştirebilir. Erişim, oturum açma ve diğer hizmetlerle ilgili sayfalar her zaman yönetici telefonu ister. |
| `remote_sync_phones` (3.1.5) | açık | Ayarları değiştirebilen eşleştirilmiş telefonlar bu bilgisayarın ayarlarını paylaşır |
| `remote_friends` (3.2.1) | `all` | Telefonlar arkadaş karşılaştırmasını görebilir: `all` = Tüm eşleştirilmiş telefonlar / `control` = Yalnızca “Kumanda” veya “Yönetici” hakkı olan telefonlar / `admin` = Yalnızca yönetici telefonlar / `off` = Hiçbir telefon, yalnızca bu PC. Arkadaşlarının adları ve saatleri bu durumda bu PC'den telefona gider, her zaman şifreli hat üzerinden. Telefon hiçbirini kaydetmez. |
| `remote_friend_achievements` (3.2.6) | `same` | Telefonlar başarım karşılaştırmasını görebilir: `same` = Saatlerdeki gibi / `all` = Tüm eşleştirilmiş telefonlar / `control` = Yalnızca “Kumanda” veya “Yönetici” hakkı olan telefonlar / `admin` = Yalnızca yönetici telefonlar / `off` = Hiçbir telefon, yalnızca bu PC. Arkadaşlarının adları ve başarımları bu durumda bu PC'den telefona gider, her zaman şifreli hat üzerinden. Steam ikisini de zaten herkese gösterir, telefon da hiçbirini kaydetmez. |
| `remote_night` (3.6.7) | `same` | Telefonlar oyun gecesini görebilir: `same` = Saatlerdeki gibi / `all` = Tüm eşleştirilmiş telefonlar / `control` = Yalnızca “Kumanda” veya “Yönetici” hakkı olan telefonlar / `admin` = Yalnızca yönetici telefonlar / `off` = Hiçbir telefon, yalnızca bu PC. O zaman arkadaşlarının adları ve sahip oldukları oyunlar bu bilgisayardan telefona, her zaman şifreli hattan gider. Steam ikisini de zaten herkese gösterir ve telefon hiçbirini saklamaz. |
| `remote_paid` (3.3.0) | `admin` | Ödenen fiyatları hangi telefonlar görebilir: `all` = Tüm eşleştirilmiş telefonlar / `control` = Yalnızca “Kumanda” veya “Yönetici” hakkı olan telefonlar / `admin` = Yalnızca yönetici telefonlar / `off` = Hiçbir telefon, yalnızca bu PC. Ne aldığınız ve ne ödediğiniz bu PC'den o telefonlara yalnızca şifreli hat üzerinden gider. Ödeme bilgileri okunmaz ve gönderilmez. |
| `remote_wishes` (3.3.3) | `all` | İstek listesini hangi telefonlar görebilir: `all` = Tüm eşleştirilmiş telefonlar / `control` = Yalnızca “Kumanda” veya “Yönetici” hakkı olan telefonlar / `admin` = Yalnızca yönetici telefonlar / `off` = Hiçbir telefon, yalnızca bu PC. Liste, fiyatlar ve istekleriniz bu PC'den o telefonlara yalnızca şifreli hat üzerinden gider. Bir isteği yalnızca kontrol edebilen telefon değiştirebilir. |
| `remote_saves` (3.3.4) | `all` | Oyun kaydı yedeklerini hangi telefonlar görebilir: `all` = Tüm eşleştirilmiş telefonlar / `control` = Yalnızca “Kumanda” veya “Yönetici” hakkı olan telefonlar / `admin` = Yalnızca yönetici telefonlar / `off` = Hiçbir telefon, yalnızca bu PC. Bu telefonlara yalnızca oyunların adları ile yedeklerin tarihi ve boyutu gider, asla bir dosya gitmez. Kontrol edebilen bir telefon yedekleme de başlatabilir. |
| `remote_level` (3.3.5) | `all` | Steam seviyesini hangi telefonlar görebilir: `all` = Tüm eşleştirilmiş telefonlar / `control` = Yalnızca “Kumanda” veya “Yönetici” hakkı olan telefonlar / `admin` = Yalnızca yönetici telefonlar / `off` = Hiçbir telefon, yalnızca bu PC. Bu telefonlara seviyen, XP'n ve en ucuz yolun rozetleri gider. Kontrol edebilen bir telefon PC'nin Steam'e yeniden sormasını da sağlayabilir. |
| `remote_steam_check` (3.3.7) | `all` | Telefonlar Steam kontrolünü görebilir: `all` = Tüm eşleştirilmiş telefonlar / `control` = Yalnızca “Kumanda” veya “Yönetici” hakkı olan telefonlar / `admin` = Yalnızca yönetici telefonlar / `off` = Hiçbir telefon, yalnızca bu PC. Sayfa yalnızca hangi yanıtların beklendiği gibi olduğunu gösterir, içeriklerini asla göstermez. |
| `remote_shots` (3.3.8) | `all` | Kaç ekran görüntüsü olduğunu hangi telefonlar görebilir: `all` = Tüm eşleştirilmiş telefonlar / `control` = Yalnızca “Kumanda” veya “Yönetici” hakkı olan telefonlar / `admin` = Yalnızca yönetici telefonlar / `off` = Hiçbir telefon, yalnızca bu PC. Bu telefonlara yalnızca oyun adları, sayılar, tarihler ve boyutlar gider. Kontrol edebilen bir telefon yeni resimleri kopyalatabilir de. |
| `remote_shot_pics` (3.3.8) | `off` | Ekran görüntülerinin küçük resimlerini hangi telefonlar görebilir: `all` = Tüm eşleştirilmiş telefonlar / `control` = Yalnızca “Kumanda” veya “Yönetici” hakkı olan telefonlar / `admin` = Yalnızca yönetici telefonlar / `off` = Hiçbir telefon, yalnızca bu PC. Siz açana kadar kapalıdır, çünkü ekran görüntülerinde sohbetler veya adlar görünebilir. Yalnızca Steam'in yaklaşık 200 piksel genişliğindeki küçük önizlemesi, şifreli bağlantıyla ve ancak uygulamada bir oyunu açtığınızda gönderilir. Telefon bunu saklamaz. |
| `remote_room` (3.4.0) | `all` | Sürücüleri ve yüklü oyunları kim görür: `all` = Tüm eşleştirilmiş telefonlar / `control` = Yalnızca “Kumanda” veya “Yönetici” hakkı olan telefonlar / `admin` = Yalnızca yönetici telefonlar / `off` = Hiçbir telefon, yalnızca bu PC. Telefon her sürücünün kısa adını, boş alanı ve her oyun için adı, boyutu, kendi saatlerinizi, son oynamayı ve kayıt yedeğinin yaşını alır. Klasör yok. Telefondan hiçbir şey kaldırılamaz. |
| `remote_diary` (3.4.1) | `all` | Oyun günlüğünü kim görür: `all` = Tüm eşleştirilmiş telefonlar / `control` = Yalnızca “Kumanda” veya “Yönetici” hakkı olan telefonlar / `admin` = Yalnızca yönetici telefonlar / `off` = Hiçbir telefon, yalnızca bu PC. Telefon, hangi oyunu ne zaman ve ne kadar oynadığını ve kütüphanenin gerçek saatlerini alır. Telefondan hiçbir şey değiştirilemez veya silinemez. |
| `remote_trophies` (3.4.3) | `all` | Telefonlarda kupa dolabı: `all` = Tüm eşleştirilmiş telefonlar / `control` = Yalnızca “Kumanda” veya “Yönetici” hakkı olan telefonlar / `admin` = Yalnızca yönetici telefonlar / `off` = Hiçbir telefon, yalnızca bu PC. Telefon en nadir başarımlarının adlarını oyunlarıyla, puanları ve toplamları alır. Gizlenen oyunlar dışarıda kalır. |
| `remote_pile` (3.4.4) | `all` | Utanç yığınını kim görür: `all` = Tüm eşleştirilmiş telefonlar / `control` = Yalnızca “Kumanda” veya “Yönetici” hakkı olan telefonlar / `admin` = Yalnızca yönetici telefonlar / `off` = Hiçbir telefon, yalnızca bu PC. Telefon oyunlarının adlarını durumlarıyla, kendi saatlerini, bitirme süresini ve en son ne zaman gerçekten oynadığını alır. Bir oyunun durumunu da ayarlayabilir. |
| `remote_gone` (3.4.7) | `all` | Artık satılmayan oyunlar telefonlarda: `all` = Tüm eşleştirilmiş telefonlar / `control` = Yalnızca “Kumanda” veya “Yönetici” hakkı olan telefonlar / `admin` = Yalnızca yönetici telefonlar / `off` = Hiçbir telefon, yalnızca bu PC. Telefon bu oyunların adlarını, ne zamandan beri olmadıklarını ve senin saatlerini alır; istersen istek listendekileri de. Gizli oyunlar gönderilmez. |
| `remote_addons` (3.4.9) | `all` | Oyunlarının DLC'leri telefonlarda: `all` = Tüm eşleştirilmiş telefonlar / `control` = Yalnızca “Kumanda” veya “Yönetici” hakkı olan telefonlar / `admin` = Yalnızca yönetici telefonlar / `off` = Hiçbir telefon, yalnızca bu PC. Telefon eksik DLC'lerin adlarını ve fiyatlarını, ayrıca her oyunda kaç DLC'n olduğunu alır. Gizli oyunlar gönderilmez. |
| `remote_launch` (3.5.0) | `control` | Telefonlarda başlatma seçenekleri: `all` = Tüm eşleştirilmiş telefonlar / `control` = Yalnızca “Kumanda” veya “Yönetici” hakkı olan telefonlar / `admin` = Yalnızca yönetici telefonlar / `off` = Hiçbir telefon, yalnızca bu PC. Yalnızca okumak için: bir başlatma seçeneği her programı çalıştırabilir, bu yüzden yalnızca bilgisayarda değiştirilir. Parolalar ve anahtarlar karartılır, gizli oyunlar gönderilmez. |
| `remote_players` (3.5.2) | `all` | Telefonlarda oyuncu sayıları: `all` = Tüm eşleştirilmiş telefonlar / `control` = Yalnızca “Kumanda” veya “Yönetici” hakkı olan telefonlar / `admin` = Yalnızca yönetici telefonlar / `off` = Hiçbir telefon, yalnızca bu PC. Telefon oyunlarının adlarını, kaç kişinin oynadığını ve kendi saatlerini alır. Gizli oyunlar dışarıda kalır. |
| `remote_cloud` (3.5.3) | `all` | Telefonlarda Steam Cloud: `all` = Tüm eşleştirilmiş telefonlar / `control` = Yalnızca “Kumanda” veya “Yönetici” hakkı olan telefonlar / `admin` = Yalnızca yönetici telefonlar / `off` = Hiçbir telefon, yalnızca bu PC. Telefonlar oyunları dosya sayısı ve boyutuyla görür, dosya adlarını veya içeriğini asla görmez. Kopyalar her zaman bilgisayara gider. Gizli oyunlar gönderilmez. |
| `remote_jotter` (3.5.5) | `control` | Telefonlarda oyun notları: `all` = Tüm eşleştirilmiş telefonlar / `control` = Yalnızca “Kumanda” veya “Yönetici” hakkı olan telefonlar / `admin` = Yalnızca yönetici telefonlar / `off` = Hiçbir telefon, yalnızca bu PC. Telefon yazdığın her şeyi, puanlarını, durumları ve saatlerini her zaman şifreli olarak alır. Hiçbirini saklamaz. Kontrol izni olan telefonlar yazabilir de. Gizli oyunlar dışarıda kalır. |
| `remote_shops` (3.5.6) | `all` | Telefonlarda diğer mağazaların oyunları: `all` = Tüm eşleştirilmiş telefonlar / `control` = Yalnızca “Kumanda” veya “Yönetici” hakkı olan telefonlar / `admin` = Yalnızca yönetici telefonlar / `off` = Hiçbir telefon, yalnızca bu PC. Telefon adları, mağazaları, oyunun kurulu olup olmadığını, saatlerini ve Steam eşleşmesini alır. Asla klasör almaz. Gizli oyunlar dışarıda kalır. |
| `remote_companions` (3.5.8) | `control` | Telefonlarda oyun programları: `all` = Tüm eşleştirilmiş telefonlar / `control` = Yalnızca “Kumanda” veya “Yönetici” hakkı olan telefonlar / `admin` = Yalnızca yönetici telefonlar / `off` = Hiçbir telefon, yalnızca bu PC. Telefon programların adlarını, açık olup olmadıklarını ve son olanları görür, asla dosya ya da klasör görmez. Kontrol izni olan telefonlar bir programı açıp kapatabilir (ayar olarak), ekleyemez ve başlatamaz. |
| `remote_mods` (3.5.9) | `all` | Telefonlarda Atölye modları: `all` = Tüm eşleştirilmiş telefonlar / `control` = Yalnızca “Kumanda” veya “Yönetici” hakkı olan telefonlar / `admin` = Yalnızca yönetici telefonlar / `off` = Hiçbir telefon, yalnızca bu PC. Telefonlar modları durumu ve boyutuyla görür, bu bilgisayarın klasörlerini asla görmez. Kopyalar her zaman bilgisayarda kalır. Gizli oyunlar gizli kalır. |
| `remote_downloads` (3.4.6) | `all` | Steam'in indirmelerini kim görür: `all` = Tüm eşleştirilmiş telefonlar / `control` = Yalnızca “Kumanda” veya “Yönetici” hakkı olan telefonlar / `admin` = Yalnızca yönetici telefonlar / `off` = Hiçbir telefon, yalnızca bu PC. Telefon, Steam'in indirdiği ve indirmiş olduğu şeylerin adını ve boyutunu, hızı ve idle'ın yol verip vermediğini alır. Klasör yok. Kontrol izni olan bir telefon idle'a yol verdirebilir veya devam ettirebilir. |
| `remote_read_log` | açık | “Yalnızca bakma” hakkı olan telefonlar günlüğü görebilir |
| `remote_phone_note` | açık | Bir telefon eşleştirilince bu bilgisayarda bildirim göster |
| `remote_away_days` | 0 | Bu kadar gün görülmeyen telefonları çıkar (0 = asla) |
| `remote_patch_show` (2.9.4) | açık | Android telefonlarda güvenlik güncellemesinin tarihini göster |
| `remote_patch_days` | 90 | Bu kadar günden eski güvenlik güncellemelerini işaretle (0 = asla) |
| `remote_relay_pair` (2.7.2) | açık | Yeni telefonları posta kutusu üzerinden eşleştir |
| `remote_invite_minutes` | 10 | Her yerden eşleştirme: QR kodunun süresi (dakika) |
| `remote_invite_phones` | 1 | Her yerden eşleştirme: bir QR kodunun aldığı telefon sayısı |
| `chat_on` (2.5.8) | açık | Bu PC ile telefonlar arasında mesajlaşma |
| `chat_between` | açık | Telefonlar birbirine yazabilir |
| `chat_read_only` | açık | Yalnızca bakabilen telefonlar yazabilir |
| `chat_road` | açık | Dışarıda da, Cloudflare posta kutunuz üzerinden |
| `chat_receipts` | açık | Okuduklarımı diğerlerine göster |
| `chat_sound` | açık | Yeni mesajda ses |
| `chat_secret` | kapalı | Yeni mesajları ört (çok gizli) |
| `chat_enter` | açık | Enter gönderir, Shift + Enter yeni satır açar |
| `chat_note` | `name` | Yeni mesaj bildirimi (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | Yeni mesajlar okunduktan sonra kendini imha eder (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | Bu cihazdaki mesajları silme süresi (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | Teslim edilmeyen mesajlar bekler (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | Yeni mektup anahtarı (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | Tüm cihazlarda aynı ayarlar: Mesajlaşmadan paylaşılanlar (`note` = Yeni mesaj bildirimi, `receipts` = Okuduklarımı diğerlerine göster, `secret` = Yeni mesajları ört (çok gizli), `burn` = Yeni mesajlar okunduktan sonra kendini imha eder, `keep` = Bu cihazdaki mesajları silme süresi, `keys` = Yeni mektup anahtarı, `groups` = Grupları her cihazdan değiştir) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | Tüm cihazlarda aynı ayarlar: Diğer ayarlardan paylaşılanlar (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | on | Ping geçmişini sakla |
| `ping_keep_days` | 365 | Ping'leri sakla (gün). 0 = süresiz. En fazla en yeni 4.000 ölçüm saklanır. |
| `nb_way` (2.9.6) | `calm` | İleti ne zaman gelsin? `calm` = Birleşik, yeni bir şey gelmeyince (önerilir), `every` = Birleşik, sabit aralıklarla, `daily` = Birleşik, günde bir kez, `each` = Hemen, her biri ayrı (çok sayıda ileti) |
| `nb_kinds` | `free, game` | Neler birleştirilir: `free` = Yeni ücretsiz paketler eklendi, `game` = Bir oyun hedefine ulaştı, `other` = Diğer her şey (Steam etkinlikleri, fiyatlar, internet kesintisi…) |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | Yeni bir şey gelmeyen süre (dakika) / Ama en fazla bekle (dakika) |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | Aralık (dakika) / Saat kaçta (0–23) |
| `nb_names` | 5 | Adı yazılacak paket veya oyun sayısı (0 = yalnızca sayı) |
| `nb_ver_way` (4.0.2) | `pace` | Bu programın yeni sürümleri: `pace` = İlki hemen, sonrakiler toplu (önerilen), `daily` = Birleşik, günde bir kez, `each` = Hemen, her biri ayrı (çok sayıda ileti) |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | Sonraki bildirim en erken (saat) sonra / Saat kaçta (0–23) |
| `push_enabled` (1.8.8) | kapalı | Telefona ileti gönder |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | Neler bildirilsin: `game` = Bir oyun hedefine ulaştı, `finished` = Her şey bitti, `stopped` = İş bitmeden durdu, `standby` = Yeni oyunlar bekleniyor, `free` = Yeni ücretsiz paketler eklendi, `notice` = Steam etkinlikleri (indirimler, çıkartmalar, tarihler), `offline` = Alarm: bilgisayara ulaşılamıyor, `started` = Bir şey başlatıldı |
| `push_topic` | – | Özel kanal (parola gibi gizli tutun) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | ntfy sunucusu / Erişim anahtarı (isteğe bağlı) |
| `push_offline_minutes` / `push_offline_running` | 30 / açık | Çevrimdışı alarmı şu süre sonra (dakika) / Çevrimdışı alarmı yalnızca bir şey çalışırken |
| `push_names` / `push_pc_name` | açık / kapalı | Oyun adlarını yaz / Bu bilgisayarın adını yaz |
| `push_collect_minutes` | 5 | Biten oyunları topla (dakika, 0 = hemen bildir) |
| `push_priority` | 3 | Önem (1 = sessiz, 5 = acil) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | kapalı / 22 / 8 | Sessiz saatler: sessizce gelir / Sessizlik başlangıcı (saat) / Sessizlik bitişi (saat) |
| `push_alarm_loud` | kapalı | Çevrimdışı alarmı o zaman da çalabilir |
| `push_day_max` | 100 | Günde en fazla ileti |
| `push_click` | açık | İletiye dokunmak telefon uygulamamızı açar |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | kapalı | Discord, Telegram ve daha fazlasına bildirim – Bildirimleri buraya gönder (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | Neler bildirilsin: `game` = Bir oyun hedefine ulaştı, `finished` = Her şey bitti, `stopped` = İş bitmeden durdu, `standby` = Yeni oyunlar bekleniyor, `free` = Yeni ücretsiz paketler eklendi, `event` = Steam etkinlikleri (indirimler, çıkartmalar, tarihler), `check` = Tuzak teli: oyun süresini izle, `limit` = Tüm Steam yerleri dolu, `net` = İnternet kesintisi, `morning` = Günaydın raporu, `price` = Fiyat alarmı, `giveaway` = Diğer mağazalardaki ücretsiz oyunlar, `release` = Çıkış takvimi, `news` = Oyunlarının haberleri, `power` = Bilgisayar uykusu, `started` = Bir şey başlatıldı, `paid` = Ödenen fiyatlar (3.3.0), `cards` = Kart nöbetçisi (3.3.1), `wish` = İstek listesi ve indirim alarmı (3.3.3), `saves` = Oyun kayıtlarını otomatik yedekle (3.3.4), `level` = Steam seviyesi (3.3.5), `steam` = Steam kontrolü (3.3.7), `shots` = Ekran görüntülerini otomatik kopyala (3.3.8), `room` = Dolu sürücülerde yer aç (3.4.0), `diary` = Oyun günlüğü (3.4.1), `trophy` = Kupa dolabı (3.4.3), `pile` = Utanç yığını (3.4.4), `download` = Steam indirmeleri (3.4.6), `gone` = Artık satılmıyor (3.4.7), `addon` = Oyunlarının DLC'leri (3.4.9), `players` = Oyuncu sayıları (3.5.2), `cloud` = Steam Cloud'daki kayıtlar (3.5.3), `mods` = Atölye modları (3.5.9), `shops` = Diğer mağazalardaki oyunlar (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | açık | Oyun adlarını yaz |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | kapalı | Her zaman sessiz gelsin |
| `out_discord_url` / `out_discord_card` | – / açık | Discord: Webhook URL'si (gizli tutun) / Düz metin yerine renkli kart olarak |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: Botunuzun belirteci / Sohbet numarası veya @kanal / Grup konusu (numara, 0 = yok) |
| `out_home_way` | `panel` | Home Assistant: Geliş biçimi: `panel` = Home Assistant içinde not, `notify` = Bir cihaza ileti (notify), `event` = Otomasyonlar için olay, `webhook` = Webhook (belirteçsiz) |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Home Assistant adresi / Uzun ömürlü erişim belirteci / Hizmet, örneğin mobile_app_telefonum / Webhook kimliği (gizli tutun) |
| `out_web_url` / `out_web_token` | – | Kendi adresiniz (webhook): Adres (https://…) / Erişim belirteci (isteğe bağlı, Bearer olarak gider) |
| `out_web_form` | `json` | Biçim: `json` = Tüm ayrıntılarla JSON, `slack` = Slack (Mattermost, Rocket.Chat da), `text` = Düz metin |
| `out_home_alive` / `out_web_alive` | 0 | Yaşam belirtisi aralığı (dakika, 0 = yok) |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | kapalı / 22 / 8 | Sessiz saatler: sessizce gelir / Sessizlik başlangıcı (saat) / Sessizlik bitişi (saat) |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / kapalı / 200 | Biten oyunları topla (dakika, 0 = hemen bildir) / Bu bilgisayarın adını yaz / Günde en fazla ileti |
| `phone_login` (2.0.3) | açık | Telefonla Steam girişi: Telefonla girişe izin ver |
| `phone_login_keep` | açık | Bu girişi şifreli sakla ve kendiliğinden yenile |
| `phone_login_notify` | açık | Giriş gerektiğinde telefona haber ver |
| `phone_login_screen` | açık | QR kodunu bilgisayar ekranında göster |
| `phone_login_warn` | açık | Giriş artık kendiliğinden yenilenemiyorsa erkenden uyar |
| `phone_login_minutes` | 5 | Onayı bekle (dakika) (1–30) |
| `phone_login_name` | – | Steam'in bu bilgisayar için gösterdiği ad (boş = otomatik) |
| `morning_enabled` (1.9.6) | açık | Günaydın raporu: Raporu gönder |
| `morning_hour` / `morning_minute` | 8 / 0 | Saat (0–23) / Dakika (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | Şu günlerde |
| `morning_late_hours` | 6 | Bilgisayar kapalıydı: en fazla bu kadar saat sonra yine de gönder (0 = yalnızca zamanında) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | İçinde ne var: `hours` = Oynanan saatler, `games` = En çok saat alan oyunlar, `free` = Yeni ücretsiz oyunlar, `ach` = Yeni başarımlar, `errors` = Hatalar, `now` = Şu anda ne çalışıyor, `total` = Toplam oynama süresi, `joke` = Sonda bir espri |
| `morning_top` | 3 | Satır başına en fazla ad |
| `morning_skip_empty` | kapalı | Hiçbir şey olmadıysa gönderme |
| `morning_phone` / `morning_desktop` | açık / kapalı | Telefona mesaj / Bu bilgisayarda mesaj |
| `morning_push_names` | kapalı | Oyun adlarını da yabancı push sunucusu (ntfy) üzerinden gönder |

## Yapay zekâ asistanları (MCP)
| Anahtar | Varsayılan | Anlamı |
|---|---|---|
| `ai_enabled` | kapalı | yapay zekâ asistanları açık/kapalı |
| `ai_control` | kapalı | kontrole izin ver (kapalı = salt okunur) |
| `ai_port` | 8766 | port (yalnızca 127.0.0.1) |
| `ai_key` | – | arayüz anahtarı |
| `ai_blocked_tools` | `[]` | Bir yapay zekâ neleri kullanabilir: İşareti kaldırın, hiçbir yapay zekâ uygulaması onu artık görmez. Hepsi işaretli = önerilen. |
| `ai_max_page` | 200 | Yanıt başına en çok kayıt (10–1000) |
| `ai_lock_tries` | 10 | Kilitlenene kadar yanlış anahtar (3–100) |
| `ai_lock_seconds` | 60 | Kilit süresi, saniye (10–3600) |
| `ai_plugin_link` | kapalı | Claude uzantısı/eklentisi adresi ve anahtarı kendisi bulsun (yalnızca kullanıcı hesabınıza ait bir dosya) |

## Tarayıcı uzantısı (2.7.8)

Tarayıcınızdaki Steam sayfalarında bir oyunun burada ne durumda olduğunu gösterir: saat, hedef, başarımlar, çalışıyor mu. Tek tıkla başlatır veya durdurur.

| Anahtar | Varsayılan | Anlamı |
|---|---|---|
| `browser_enabled` | kapalı | Tarayıcı uzantısına izin ver |
| `browser_control` | açık | Uzantı oyunları başlatıp durdurabilir. Kapalı: yalnızca bakar. Başarım açamaz ve hariç tuttuğunuz oyunlar hariç kalır. |
| `browser_port` | 8767 | port (yalnızca 127.0.0.1) |
| `browser_key` | – | arayüz anahtarı |
| `browser_lock_tries` | 10 | Kilitlenene kadar yanlış anahtar (3–100) |
| `browser_lock_seconds` | 60 | Kilit süresi, saniye (10–3600) |

## Komut satırı ve sunucu modu (1.5.5)
| Anahtar | Varsayılan | Anlamı |
|---|---|---|
| `cli_enabled` | açık | Bu pencere komut satırına yanıt verir (önerilir) |
| `cli_achievements` | açık | Komutlar başarım açmayı başlatabilir (her seferinde yalnızca --yes ile) |
| `server_start` | `playtime` | Sunucu modu şunu başlatır `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Başlangıçta Steam ve oturum için beklenecek dakika (0 = sınırsız) |
| `server_check_seconds` | 60 | Steam'in hâlâ açık olup olmadığını kontrol aralığı, saniye (0 = asla) |
| `server_status_minutes` | 30 | Günlükteki iki durum satırı arasındaki dakika (0 = asla) |
| `server_exit_when_done` | kapalı | Yapacak bir şey kalmayınca sunucu modunu bitir |
| `server_remote` | açık | Sunucu modu telefon kumandasını da sunar (açıksa) |
| `server_ai` | açık | Sunucu modu yapay zekâ asistanlarını da sunar (açıksa) |

## Önbellekler
**Hepsi Ayarlar → “Önbellek ve Steam kataloğu” altında:** Envanter, geçmiş, pazar fiyatları, oyun paketleri, ProtonDB, bitirme süresi, başarım oranları, aile, sıralamalar, pingler ve resimler için seçenekler başka sayfalara ve pencerelere dağılmıştı. Artık konulara göre sıralı olarak burada; tüm değerlerin olduğu gibi kalıyor. (2.4.3)

| Anahtar | Varsayılan | Anlamı |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = yalnızca bellek, her başlangıçta yeniden kurulur (1.3.1) |
| `catalog_memory` | `auto` | Steam kataloğunun ne kadarı RAM'de durur: `full` = her şey, `part` = yalnızca etkin kısım, `auto` = takılı RAM'e göre (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`: bu kadar GB'tan itibaren her şey RAM'de (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: tüm verileri RAM'de kalan uygulamalar (500–400000) |
| `cache_refresh` | `{}` | önbellek başına yenileme kuralı: `auto`, `never` ya da tamamlanınca her N `minutes`/`hours`/`days`; alt sınır 60 dk (katalog, profil denetimi, Free Packages) veya 15 dk (1.3.1) |
| `catalog_prices` | `false` | katalogdaki her ücretli uygulamanın güncel ve tarihsel en düşük fiyatını saklamak, günde en fazla bir kez (1.3.1) |
| `profile_scan_scope` | `catalog` | Steam profil kontrolünün kapsadığı oyunlar: `library` = yalnızca kütüphanen, `catalog` = önce kütüphanen, sonra Steam kataloğunun geri kalanı (önerilen); yanıtlar `cache_refresh` ne derse desin en az 7 gün taze kalır (1.4.6) |
| `profile_page_delay` | `2.0` | Steam profil kontrolünde iki mağaza sayfası arasındaki saniye, 1–60 (1.4.6) |

## Idle zamanlamaları
| Anahtar | Varsayılan | Anlamı |
|---|---|---|
| `schedule_enabled` | `false` | zamanlamalar açık/kapalı (1.3.8) |
| `schedule_rules` | `[]` | en fazla 50 kural: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = pazartesi), `start`/`end` (`HH:MM`, bitiş başlangıçtan önce = gece yarısını aşar, eşit = tüm gün), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`YYYY-AA-GG[ SS:DD]`), `max_parallel` (0 = değişmez) |
| `schedule_modes` | `{}` | işlev başına: `outside` (`pause`, `stop`, `ignore`) ve `auto_start` |
| `schedule_log` | `true` | her geçişi günlüğe yaz |
| `schedule_apply_parallel` | `true` | kurallar aynı andaki oyun sayısını düşürebilir |

## Günlük
| Anahtar | Varsayılan | Anlamı |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | günlüğü bu boyutta böl, 0 = asla |
| `log_keep_files` | 3 | saklanan eski parça sayısı, 0 = hepsi |

## İstatistik ve başarım düzenleyici (1.3.7)
| Anahtar | Varsayılan | Anlamı |
|---|---|---|
| `stats_editor_enabled` | `true` | istatistik düzenleyiciyi sun (sağ tık → *İstatistikleri düzenle*) |
| `stats_confirm` | `always` | kaydetmeden önce sor: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | oyunun min./maks. değerlerine uy |
| `stats_respect_increment_only` | `true` | “yalnızca artabilir”e uy (`false` = yalnızca uyar) |
| `stats_respect_max_change` | `true` | oyunun kayıt başına izin verdiğinden büyük sıçramalarda uyar |
| `stats_edit_protected` | `false` | korumalı istatistikleri yine de değiştir |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | korumalı istatistikleri / ortalamaları göster |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | bu kadar yüzdelik / bu miktarlık değişiklikten itibaren uyar, 0 = asla |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | kaydetmeden önce yedekle / oyun başına tutulan yedek, 0 = hepsi |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | *Her şeyi sıfırla*'yı göster / başarımları da sıfırla |
| `stats_save_wait_seconds` | 5 | Steam kaydedene kadar beklenecek saniye |
| `stats_float_decimals` | 2 | gösterilen ondalık basamak |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | açmadan/kilitlemeden önce sor / küresel yüzdeleri yükle |
| `achv_default_filter` | `all` | açılışta filtre: `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | korumalı başarımları yine de değiştir |
| `achv_allow_closed` | `false` | Eksik DLC'lerin ve arşivlenmiş başarımları da dene (2.5.9) |
