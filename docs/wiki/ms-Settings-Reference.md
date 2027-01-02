# Rujukan tetapan

Semua tetapan disimpan di `config.json` dalam folder data. Nama dalam `code` adalah kuncinya di dalam fail.

Pada skrin lebar, halaman Tetapan memaparkan kumpulannya dalam hingga tiga lajur: Python bermula daripada lebar tetingkap kira-kira 2100 px (dua bermula daripada 1300 px). Tetingkap yang lebih sempit tetap satu lajur.

## Umum
| Kunci | Lalai | Maksud |
|---|---|---|
| `api_key` | kosong | Kunci Steam Web API (pilihan, 32 aksara) |
| `steam_id` | automatik | SteamID64 anda yang 17 digit |
| `language` | automatik | bahasa program: kosong = bahasa sistem (jika tiada, Inggeris), atau salah satu daripada `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga`; berlaku selepas mula semula (1.4.0) |
| `language_autofetch` | aktif | Ambil bahasa yang kurang secara automatik. Bahasa yang dipilih, bahasa yang usang selepas kemas kini, dan bahasa sebuah telefon yang memintanya. Tanpa ini hanya jika anda mengatakan. (3.6.0) |
| `setup_show` | `first` | Paparkan pembantu penyiapan: `first` (Hanya pertama kali), `always` (Setiap kali dimulakan), `never` (Tidak pernah). Pembantu ini membahas tetapan terpenting selangkah demi selangkah. Selepas dimulakan bersama komputer atau selepas kemas kini, ia tidak pernah terbuka sendiri. (2.9.1) |
| `steam_path` | automatik | Folder Steam |
| `steam_library` | `steamclient` | `steamclient` = milik Steam sendiri `steamclient64.dll` (disyorkan); `game` = debug: milik sebuah permainan `steam_api64.dll`, jika tiada milik Steam sendiri. Nilai lama `auto` menjadi `steamclient` |
| `check_updates` | aktif | `update_mode` = `off`: Tetap cari versi baru dan beritahu saya sahaja |
| `update_mode` | `load` | Kemas kini automatik: `off` = Mati, `load` = Hanya muatkan, dan beritahu saya jika kemas kininya siap (disyorkan), `auto` = Pasang secara automatik, permainan yang berjalan tetap disambung (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | Cari kemas kini apabila program dimulakan / Cari kemas kini selama program berjalan: `every` = Berulang kali selepas beberapa masa (disyorkan), `push` = Sebaik sahaja sebuah versi terbit (push) (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | Semak setiap (1–999) / Satuan: `minutes` = minit, `hours` = jam, `days` = hari, `weeks` = minggu, `months` = bulan (30 hari) (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | Push: supaya selamat, tetap semak setiap (jam) / Push: selepas mesejnya datang, tunggu masa rawak hingga (saat) (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | Masa yang tepat: `unused` = Jika saya sudah beberapa semasa tidak menggunakan program ini (disyorkan), `away` = Jika tiada orang di PC (tanpa tetikus, tanpa papan kekunci), `no_games` = Jika tiada permainan yang berjalan di sini, `start` = Hanya tepat selepas program dimulakan, `now` = Terus, sebaik sahaja dimuatkan / Tunggu selama ini tanpa penggunaan (minit) (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | Hanya pasang pada jam tertentu dalam sehari / Daripada (jam, 0 hingga 23) / Hingga (jam, 0 hingga 23) (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | Umumkan sekian lama sebelumnya (saat, 0 = tidak sama sekali) / “Nanti” bermaksud: tanya lagi selepas (jam) / Beritahu saya selepas itu apa yang dipasang (1.7.7) |
| `qt_update_note` | `system` | Paparkan pemberitahuan kemas kini: `system` = Sebagai pemberitahuan Windows, `window` = Dalam tetingkap program, `both` = Kedua-duanya. Jika Windows menyimpan pemberitahuannya untuk dirinya sendiri (dimatikan, sesi fokus), pemberitahuan itu muncul dalam tetingkap. (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | Butang kemas kini di bar tajuk / Butang log perubahan di bar tajuk (2.3.5) |
| `qt_title_click` | `now` | Klik pada “Kemas kini ke v…”: `now` = Terus mengemas kini, `window` = Memaparkan dahulu apa yang baru (2.3.5) |
| `qt_update_card` | true | Kad kecil selama tetingkap pergi untuk kemas kini. Memberitahu bahawa kemas kini sedang berjalan. Tidak dipaparkan jika tetingkapnya disembunyikan atau dikecilkan. (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | Hanya pasang versi yang sudah terbit minimum (jam) / Beri jarak minimum sekian lama di antara dua kemas kini automatik (jam) (1.7.7) |
| `update_unfinished` | `previous` | Jika versi terbaru masih dibuat: `previous` = Ambil versi jadi terbaru (disyorkan), `wait` = Tunggu versi terbaru, `early` = Ambil sebaik sahaja fail untuk PC ini ada (1.7.1) |
| `update_pending_minutes` | 15 | Selama sebuah versi sedang dibuat, semak lagi setiap (minit) (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | Bahasa log perubahan ("" = Sama seperti program) / Log perubahan: paparkan juga aplikasi telefon / Log perubahan: paparkan juga baris tentang ujian baru (1.7.1) |
| `update_back_updates` | "stay" | Kemas kini automatik selepas turun versi: `stay` = Mati, tetapi tetap beritahu saya tentang versi baru / `quiet` = Mati, dan jangan cari versi baru / `keep` = Biarkan seperti adanya (boleh terus menaikkan versi program lagi) (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | Salin tetapan dan senarai sebelum turun versi / Simpan sekian banyak salinan ini, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | Setup yang anda mula sendiri boleh mengemas kini program selagi berjalan: permainan tetap disambung, program memulakan semula sendiri. Mati: Setup bertanya dan menutup program dahulu, seperti sebelumnya. Permainannya kemudian berhenti. / Tunggu Setup paling lama sekian (minit), 1–60 (1.7.3) |
| `autostart` | mati | mula bersama PC (satu entri daftar masuk per edisi) |
| `autostart_resume` | aktif | selepas mula semula, teruskan mod yang asalnya berjalan |
| `autostart_minimized` | aktif | mula dalam keadaan dikecilkan jika dimulakan bersama PC |
| `autostart_delay` | 60 | saat menunggu selepas daftar masuk sebelum meneruskan (0–900); juga menunggu Steam |
| `start_order` | `staged` | `staged` = tetingkap dan ringkasan dahulu, bakinya satu demi satu, `together` = semuanya sekali gus (2.0.4) |
| `start_wait_seconds` | `3` | `staged`: saat menunggu selepas ringkasan ada (0–120) |
| `start_pause_seconds` | `2` | `staged`: saat di antara dua bahagian (0–60) |
| `start_limit_seconds` | `90` | `staged`: disambung tanpa ringkasan selepas sekian saat ini (10–600) |
| `start_pages` | `quiet` | Halaman di belakang ringkasan: `quiet` = Bangun pada masa tenang selepas mula (disyorkan) · `needed` = Hanya semasa saya buka (menjimatkan memori) · `together` = Semuanya sebelum tetingkap muncul (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: Tetikus perlu diam selama ini sebelum halaman berikutnya (saat) (0–30) (2.5.6) |
| `close_action` | ask | yang dilakukan X pada tetingkap: `ask` (tanya), `tray` (tetap berjalan di sebelah jam) atau `quit` (keluar) |
| `minimize_to_tray` | mati | butang kecilkan juga menyembunyikan tetingkap di sebelah jam |
| `tray_always` | aktif | Selalu paparkan ikon di sebelah jam selama program berjalan (1.8.7) |
| `tray_keep_shown` | aktif | Biarkan ikon tetap diaktifkan dalam tetapan bar tugas (2.7.0) |
| `remember_window` | aktif | buka lagi di monitor, tempat, dan saiz yang sama, maksimum/skrin penuh seperti terakhir kali |
| `stop_all_buttons` | `both` | Butang dalam tetingkap (1.9.7): `both` = Kedua-duanya (disyorkan) / `stop` = Hanya "Hentikan semuanya" / `quit` = Hanya "Hentikan semua & keluar" / `none` = Tiada (tetap ada di menu di sebelah jam) |
| `stop_all_hold` | `manual` | Mula automatik selepas itu: `manual` = Rehat hingga saya memulakan sesuatu (disyorkan) / `minutes` = Rehat selama masa tertentu / `none` = Terus dibenarkan (sebuah jadual boleh mula lagi) |
| `stop_all_hold_minutes` | 60 | Minit rehat |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | Apa yang dihentikan "Hentikan semuanya": `playtime` = Masa bermain / `achievements` = Pencapaian / `free` = Free Packages / `cards` = Kad dagangan / `tools` = Pasaran, kunci, dan pembersihan lesen / `events` = Pembantu acara / `pictures` = Memuatkan gambar gedung / `scans` = Carian (katalog, senarai percuma, harga, senarai hajat) |
| `stop_all_ask` | `never` | Tanya sebelum menghentikan: `never` = Tidak pernah, satu klik cukup (disyorkan) / `running` = Hanya selama ada yang berjalan / `always` = Selalu |
| `stop_quit_ask` | `never` | Tanya sebelum menghentikan dan keluar: `never` = Tidak pernah, satu klik cukup (disyorkan) / `running` = Hanya selama ada yang berjalan / `always` = Selalu |
| `stop_quit_wait_seconds` | 15 | Saat untuk permainan berakhir dengan kemas semasa keluar |
| `stop_quit_resume` | aktif | Mula automatik berikutnya meneruskan apa yang tadi berjalan |
| `stop_quit_server` | aktif | Akhiri juga mod pelayan yang berjalan di latar belakang |
| `ui_window` | `qt` | Python (1.5.8 hingga 2.2.7): tetingkap mana yang terbuka. Tanpa kesan sejak 2.2.8, hanya ada tetingkap Qt |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8): reka bentuk, warna sendiri, dan cahaya yang berlari mengelilingi (tempat, gaya, warna, kelajuan, lebar …) |
| `rgb_sync` (2.0.9) | mati | Python: Segerakkan pencahayaan PC dengan aplikasi. Percubaan: belum diuji dengan peranti RGB betul-betul. Berjaya atau tidak di tempat anda, tolong beritahu kami melalui issue di GitHub. |
| `rgb_source` | `auto` | Sambungan: `auto` = Automatik: OpenRGB, jika tiada Windows, `openrgb` = Hanya OpenRGB, `windows` = Hanya Windows Dynamic Lighting |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | Alamat pelayan OpenRGB / Port pelayan OpenRGB |
| `rgb_effect` | `app` | Kesan: `app` = Seperti dalam tetingkap, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | Warna: `app` = Seperti dalam tetingkap, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | Cara cahayanya dibahagi: `device` = Setiap peranti memaparkan satu pusingan penuh, `chain` = Satu cahaya melepasi semua peranti, `same` = Semua lampu dengan warna yang sama |
| `rgb_when` | `always` | Bila PC menyala warna-warni: `always` = Selalu, `window` = Hanya selama tetingkap ini di depan, `games` = Hanya selama ada permainan yang berjalan |
| `rgb_brightness` | 100 | Kecerahan (peratus), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | Saat per pusingan (0 = seperti dalam tetingkap) / Gambar per saat (30 disyorkan) |
| `rgb_reverse` / `rgb_restore` | mati / aktif | Berjalan ke arah sebaliknya / Kembalikan pencahayaan lama selepas itu |
| `rgb_skip` | [] | Peranti yang ikut: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8): tatal halus, berhenti pada baris utuh, baris per bergerigi roda, tinggi baris, saiz teks |
| `qt_font` | `""` | Fon – Fon teks (3.6.1) |
| `qt_font_title` | `""` | Fon – Fon tajuk (3.6.1) |
| `qt_font_list` | `""` | Fon – Fon senarai (3.6.1) |
| `qt_font_mono` | `""` | Fon – Fon kod dan angka berjalan (3.6.1) |
| `font_folders` | `[]` | Fon – Folder sendiri (3.6.1) |
| `font_web` | aktif | Fon – Paparkan fon percuma yang boleh dimuatkan (3.6.1) |
| `font_shuffle` | `false` | Fon – Tukar fon secara rawak (3.6.6) |
| `font_shuffle_every` | `1` | Fon – Tukar setiap (3.6.6) |
| `font_shuffle_unit` | `"days"` | Fon – Satuan (3.6.6) |
| `font_shuffle_from` | `"program"` | Fon – Daripada fon mana (3.6.6) |
| `font_shuffle_parts` | `"one"` | Fon – Apa yang bertukar (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | Fon – Jenis apa sahaja (3.6.6) |
| `font_shuffle_start` | `false` | Fon – Juga setiap kali program dimulakan (3.6.6) |
| `font_shuffle_fair` | `true` | Fon – Tiada yang berulang sebelum semua mendapat giliran (3.6.6) |
| `font_shuffle_tell` | `true` | Fon – Beritahu sebentar fon yang sekarang digunakan (3.6.6) |
| `font_favourites` | `[]` | Fon – Kegemaran (3.6.6) |
| `font_sample` | `""` | Fon – Teks uji Anda (3.6.6) |
| `font_sample_size` | `22` | Fon – Teks uji Anda (px) (3.6.6) |
| `font_sample_list` | `false` | Fon – Juga dalam senarai (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9): zoom senarai dan seluruh tetingkap dalam peratus, menu dengan namanya |
| `qt_zoom_snap` | `true` | Langkah zoom tepat pada baris utuh (disyorkan) (3.0.5) |
| `qt_zoom_rows` | `1` | Baris lebih banyak atau lebih sedikit per langkah zoom (1 disyorkan), 1–5 (3.0.5) |
| `review_top` | 8 | Imbas balik tahunan: Permainan dalam senarai tugas (3–12) (Python, 1.9.8) |
| `review_ach_runs` | aktif | Imbas balik tahunan: Kira pusingan yang hanya membuka pencapaian (Python, 1.9.8) |
| `review_names` | aktif | Imbas balik tahunan: Paparkan nama permainan (juga pada gambar yang disimpan) (Python, 1.9.8) |
| `review_humor` | aktif | Imbas balik tahunan: Surat rujukan dengan kelipan mata (Python, 1.9.8) |
| `review_animate` | aktif | Imbas balik tahunan: Halaman dan cap bergerak (Python, 1.9.8) |
| `review_remind` | aktif | Imbas balik tahunan: Ingatkan kira-kira Tahun Baru (Python, 1.9.8) |
| `review_steam` | aktif | Imbas balik tahunan: Halaman dengan angka daripada Steam Replay. Bertanya tentang Replay anda ke Steam apabila anda membuka imbas balik tahunan. Tiada yang disimpan daripadanya. (2.6.8) |
| `review_steam_compare` | aktif | Imbas balik tahunan: Paparkan angka aplikasi sendiri di sebelahnya (2.6.8) |
| `review_steam_months` | aktif | Imbas balik tahunan: Jam per bulan, dikira oleh Steam (2.6.8) |
| `review_steam_top` | 5 | Imbas balik tahunan: Permainan yang paling sering dimainkan, dikira oleh Steam (0–10) (2.6.8) |
| `review_steam_open` | `browser` | Imbas balik tahunan: Buka halaman Steam sendiri: `browser` = di pelayar, `steam` = di Steam (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / aktif | Python: Rasa luncuran: `direct` = Terus mula, berakhir lembut (disyorkan), `soft` = Mula dan berakhir lembut / Siapkan baris yang sudah digambar (tatal lebih halus, disyorkan) (1.7.2) |
| `row_numbers` | aktif | Python: Beri nombor pada baris senarai permainan (hanya patokan semasa menatal, tidak menyusun apa pun) (1.7.6) |
| `test_appid` | 480 | permainan untuk butang Ujian |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | aktif / mati / mati | Tanya sebelum bertukar / Paparkan nama daftar masuk / Benarkan juga akaun yang daftar masuknya tidak diingat (Steam kemudian meminta kata laluan) |
| `account_after` | `none` (`same`, `last`) | Akaun Steam – Selepas bertukar: `none` = Jangan mula apa pun, `same` = Teruskan yang tadi berjalan, `last` = Mula yang terakhir berjalan dalam akaun itu |
| `account_parts` | `lists, free, targets, library` | Berasingan untuk setiap akaun: `lists` = Permainan yang selesai, `free` = Sejarah Free Packages, `targets` = Tetapan masa bermain dan pencapaian, `library` = Pengecualian dan filter pustaka |
| `account_start_steam` / `account_silent` / `account_go_online` | aktif / aktif / aktif | Mula Steam lagi selepas itu / Mula Steam dalam keadaan dikecilkan / Matikan mod luar talian Steam untuk akaun ini |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | mati / 60 / 120 / 10 | Tutup paksa Steam jika tidak mahu menutup (simpanan awan boleh tidak lengkap) / Lama menunggu hingga Steam tertutup (saat) / Lama menunggu daftar masuk (saat) / Jumlah sandaran yang disimpan (0 = semua) |
| `shots_show` | `all` | Tangkapan skrin: `all` = Semua gambar, `local` = Hanya yang belum dimuat naik, `uploaded` = Hanya yang sudah dimuat naik, `unlisted` = Hanya yang tiada dalam senarai Steam |
| `shots_sort` | `newest` | Tangkapan skrin – Susunan: `newest` = Terbaru dahulu, `oldest` = Terlama dahulu, `largest` = Terbesar dahulu, `smallest` = Terkecil dahulu |
| `shots_double` / `workshop_double` | `open` / `web` | Klik dua kali: `open` = Berbaki, `folder` = Buka folder, `steam` = Pengurus tangkapan skrin Steam / `web` = Halaman Workshop, `steam` = Buka di Steam, `folder` = Buka folder |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / aktif / mati | Lebar pratonton dalam piksel / Baca semasa halaman dibuka / Paparkan semua akaun Steam di PC ini |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / aktif / aktif | Eksport: `zip` = Satu fail ZIP, `folder` = Sebuah folder / Beri nama fail menurut permainan dan tarikh / Satu folder per permainan |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Menambah gambar: `file` = Guna tarikh fail, `now` = Guna tarikh hari ini / Kualiti JPG dalam peratus / Sisi terpanjang dalam piksel (0 = sebesar yang dibenarkan Steam) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Folder sandaran / Jumlah sandaran yang disimpan (0 = semua) |
| `workshop_show` / `workshop_titles` | `all` / aktif | Workshop: `all` = Semua item, `outdated` = Hanya yang menunggu kemas kini, `problems` = Hanya yang bermasalah, `orphan` = Hanya permainan yang tidak dipasang / Tanyakan nama dan versi terbaru ke Steam |
| `event_mode` | `remind` (`off`, `auto`) | Acara Steam – Yang boleh dilakukan aplikasi: `off` = Tiada, `remind` = Hanya mengingatkan saya (tidak mengubah apa pun di Steam), `auto` = Menelusuri baris gilir dan mengambil item percuma sendiri |
| `event_queue_type` | `new` (`soon`, `releases`) | Acara Steam – Baris gilir yang mana: `new` = Baru untuk anda, `soon` = Segera hadir, `releases` = Semua keluaran baru |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | aktif / mati / aktif / aktif / aktif | Acara Steam – Layari baris gilir penemuan jika jualan murah memberi sesuatu untuknya / Juga tanpa jualan murah (tidak dapat apa-apa) / Ambil pelekat percuma hari ini, jika jualan murahnya mempunyai / Mesej di PC ini / Mesej di telefon |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Acara Steam – Jam di antara dua semakan [1–48] / Tidak sebelum jam ini (0–23) [0–23] / Baris gilir per hari paling banyak [1–10] / Jeda per permainan dalam saat [1–60] / Umumkan sekian hari sebelumnya (0 = hanya semasa mula) [0–14] / Beri amaran sekian hari sebelum berakhir (0 = tidak pernah) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Acara Steam – Beritahu saya tentang: `sale` = Mulanya jualan murah besar, `open` = Item yang masih terbuka hari ini, `ending` = Akhir jualan murah dengan item yang masih terbuka, `awards` = Steam Awards, `nextfest` = Next Fest dengan demo percuma, `fest` = Festival bertema |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | aktif / aktif / aktif / aktif / aktif | Permainan percuma di gedung lain – Cari permainan percuma di gedung lain / Semak lagi seketika selepas permainan yang diumumkan dimulakan / Paparkan juga permainan yang diumumkan / Mesej di PC ini / Mesej di telefon |
| `gw_stores` | `epic, gog, prime` | Permainan percuma di gedung lain – Gedung: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | Permainan percuma di gedung lain – Beritahu saya tentang: `new` = permainan percuma baru, `ending` = tawaran yang segera berakhir, `next` = permainan yang diumumkan |
| `gw_hours` / `gw_end_hours` | 6 / 6 | Permainan percuma di gedung lain – Semak setiap (jam) [1–168] / "Segera berakhir" mula (jam sebelum berakhir) [1–72] |
| `gw_prime_days` | 34 | Permainan percuma di gedung lain – Simpan permainan Prime dalam senarai selama (hari) [7–120]. Amazon hanya menyebut hari sebuah permainan mula, tidak pernah bila berakhir. Selepas sekian hari ini permainan itu keluar daripada senarai; mungkin sahaja masih tersedia. |
| `gw_extras` / `gw_hide_done` | mati / mati | Permainan percuma di gedung lain – Paparkan juga kandungan tambahan percuma (DLC) / Sembunyikan permainan yang sudah saya ada |
| `gw_country` | – | Permainan percuma di gedung lain – Negara gedung. Dua huruf, menentukan mata wangnya (DE = euro). |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | aktif / aktif / aktif / aktif | Kalendar keluaran – Pantau tarikh keluaran dalam senarai hajat / Semak lagi seketika selepas jam keluaran yang dirancang / Mesej di PC ini / Mesej di telefon |
| `cal_tell` | `soon, out, moved, dated` | Kalendar keluaran – Beritahu saya tentang: `soon` = Segera keluaran, `out` = Sudah keluaran, `moved` = Tarikh dipindahkan, `dated` = Tarikh diumumkan |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | Kalendar keluaran – Ingatkan saya sekian hari sebelumnya [1–60] / Peringatan tambahan, hari sebelumnya (0 = tiada) [0–180] / Peringatan tidak sebelum (jam) [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | aktif / aktif / aktif / aktif | Kalendar keluaran – Juga DLC, soundtrack, dan perisian / Juga keluaran Early Access / Juga permainan yang hanya mempunyai bulan, suku tahun, atau tahun / Juga permainan tanpa tarikh sama sekali |
| `cal_hours` / `cal_past_days` | 12 / 30 | Kalendar keluaran – Semak setiap (jam) [1–168] / Simpan permainan yang sudah dikeluarkan dalam senarai selama (hari) [0–365] |
| `cal_view` | `month` | Kalendar keluaran – Kalendar terbuka sebagai: `month` = Bulan, `list` = Senarai |
| `cal_week` | `auto` | Kalendar keluaran – Minggu dimulakan pada: `auto` = Seperti di sistem anda, `monday` = Isnin, `sunday` = Minggu |
| `gn_on` | aktif | Berita permainan anda – Kumpulkan berita permainan saya (3.2.4) |
| `gn_games` | `all` | Berita permainan anda – Lihat: `all` = semua permainan di pustaka / `played` = permainan yang pernah saya main / `recent` = permainan daripada dua minggu terakhir (3.2.4) |
| `gn_notify` | `star` | Berita permainan anda – Beritahu saya tentang berita daripada: `off` = tiada permainan / `star` = permainan berbintang / `recent` = permainan daripada dua minggu terakhir dan yang berbintang / `played` = semua permainan yang pernah saya main / `all` = semua permainan (3.2.4) |
| `gn_tell` | `patch, news` | Berita permainan anda – Beritahu saya tentang: `patch` = Catatan tampalan / `news` = Berita / `press` = Media (3.2.4) |
| `gn_hours_recent` | 6 | Berita permainan anda – Permainan berbintang dan daripada dua minggu terakhir: setiap (jam) [1–168] (3.2.4) |
| `gn_hours_played` | 24 | Berita permainan anda – Permainan lain yang pernah saya main: setiap (jam) [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | Berita permainan anda – Semua bakinya: setiap (jam) [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | Berita permainan anda – Pertanyaan kepada Steam per jam paling banyak [10–1200] (3.2.4) |
| `gn_pause` | 2 | Berita permainan anda – Jeda di antara dua pertanyaan (saat) [1–60] (3.2.4) |
| `gn_each` | 5 | Berita permainan anda – Kiriman terbaru per permainan [1–20] (3.2.4) |
| `gn_keep_days` | 90 | Berita permainan anda – Kiriman hilang daripada senarai selepas (hari) [7–730] (3.2.4) |
| `gn_bundle` | 60 | Berita permainan anda – Kumpulkan berita untuk satu mesej (minit, 0 = terus) [0–1440] (3.2.4) |
| `gn_press` | mati | Berita permainan anda – Juga artikel daripada media (3.2.4) |
| `gn_guess` | aktif | Berita permainan anda – Tajuk seperti "Update 1.2" dikira sebagai catatan tampalan, juga tanpa tanda daripada Steam (3.2.4) |
| `gn_translate` | aktif | Berita permainan anda – Paparkan teks terjemahan jika ada (3.2.4) |
| `gn_open_reads` | aktif | Berita permainan anda – Membuka kiriman menandakannya sudah dibaca (3.2.4) |
| `gn_unread` | mati | Berita permainan anda – Mula dengan kiriman yang belum dibaca sahaja (3.2.4) |
| `gn_view` | `all` | Berita permainan anda – Paparkan dahulu: `all` = Semuanya / `patch` = Catatan tampalan / `news` = Berita / `press` = Media (3.2.4) |
| `gn_desktop` | aktif | Berita permainan anda – Mesej di PC ini (3.2.4) |
| `gn_phone` | aktif | Berita permainan anda – Mesej di telefon (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | aktif / aktif / aktif | Dawai perangkap – Pantau masa bermain (disyorkan) / Beritahu saya jika Steam tidak menambah masa bermain / Beritahu saya jika aplikasi dan Steam memaparkan jam yang berbeza |
| `tripwire_minutes` | 120 | Dawai perangkap – Minit tanpa masa bermain baru sebelum alarm (30–1440, disyorkan 120) |
| `tripwire_diff_hours` | 3 | Dawai perangkap – Beza yang dibenarkan dalam jam (0.5–100, disyorkan 3) |
| `tripwire_check_minutes` | 10 | Dawai perangkap – Tanya Steam setiap … minit (5–120, disyorkan 10) |
| `tripwire_confirm` | 3 | Dawai perangkap – Semakan berturut-turut sebelum alarm (1–20, disyorkan 3) |
| `tripwire_repeat_hours` | 24 | Dawai perangkap – Ingatkan saya tentang masalah yang sama selepas … jam (0 = tidak pernah, disyorkan 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | aktif / aktif / aktif / aktif | Dawai perangkap – Pelajari berapa lewat Steam biasanya melapor, dan tunggu lebih lama jika perlu (disyorkan) / Beritahu saya juga jika sudah baik lagi / Mesej di PC ini / Mesej di telefon |
| `tripwire_restart` | aktif | Dawai perangkap – Akhiri dan mula semula permainan yang tidak lagi dikira Steam (2.8.6) |
| `tripwire_catch_up` | aktif | Dawai perangkap – Kejar masa yang kurang di Steam (2.8.6) |
| `tripwire_tries` | 2 | Dawai perangkap – Percubaan per permainan sebelum aplikasi menyerah (2.8.6) |
| `tripwire_done_minutes` | 30 | Dawai perangkap – Permainan yang selesai: beza yang dibenarkan dalam minit (2.8.6) |
| `tripwire_ignore` | kosong | Dawai perangkap – Jangan pernah semak permainan ini (AppID, diasingkan koma) |
| `dice_state` | `any` | Main apa hari ini? – Permainan yang mana (2.8.0): `any` = semua, `new` = tidak pernah sungguh dimainkan, `started` = sudah dimulakan, `forgotten` = terlupakan |
| `dice_players` | `any` | Main apa hari ini? – Siapa yang bermain: `any` = tiada masalah, `solo` = sendirian, `coop` = bersama (co-op), `couch` = di satu sofa, `multi` = berbilang pemain |
| `dice_installed` / `dice_genres` | `any` / `[]` | Main apa hari ini? – Dipasang: `any`, `yes`, `no` / Genre |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | Main apa hari ini? – Tamat paling lama dalam … jam [0–500] / Tamat minimum dalam … jam [0–500] / Minimum … % ulasan positif [0–100]; 0 = tiada masalah |
| `dice_count` | 1 | Main apa hari ini? – Permainan per lemparan [1–6] |
| `dice_weight` | `equal` | Main apa hari ini? – Lebih sering keluar: `equal` = semua sama, `new` = jarang dimainkan, `reviews` = ulasannya bagus, `short` = cepat tamat, `forgotten` = lama tidak disentuh |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | Main apa hari ini? – “Tidak pernah sungguh dimainkan” hingga … jam [0–100] / “Terlupakan” selepas … hari tanpa bermain [1–3650] / Jangan ulangi … cadangan terakhir [0–500] |
| `dice_real` / `dice_free` / `dice_family` | aktif / aktif / aktif | Main apa hari ini? – Kira hanya bermain betul-betul: kurangkan masa yang di-idle aplikasi ini / Juga permainan percuma / Juga permainan daripada Steam Family |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | mati / mati / mati / mati / mati / aktif | Main apa hari ini? – Juga program / Juga alat / Juga demo / Juga runut bunyi dan tambahan lain / Juga permainan yang butirannya kurang / Biarkan dadunya bergolek |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | Kalkulator kejar-mengejar – Jam saya per hari (3.0.8): `nonstop` = tanpa henti, `weeks` = seperti dua minggu terakhir, `own` = angka sendiri [1–24] |
| `chase_lead` | 1 | Kalkulator kejar-mengejar – Unggul sekian jam dianggap sudah memintas |
| `chase_still` / `chase_same` / `chase_nonstop` | aktif / aktif / aktif | Kalkulator kejar-mengejar – Paparkan kes ini: Jika dia berhenti / Jika mereka disambung seperti sebelumnya / Jika dia menjalankannya 24/7 |
| `chase_sort` | `hours` | Kalkulator kejar-mengejar – Susunan: `hours` = jam terbanyak dahulu, `soon` = paling cepat dipintas dahulu |
| `chase_refresh_hours` | 12 | Kalkulator kejar-mengejar – Baca lagi profil awam selepas … jam (0 = hanya dengan butang) |
| `chase_game` / `chase_rivals` | 0 / `{}` | Kalkulator kejar-mengejar – Cari permainan (AppID) / Pemain |
| `dice_conds` / `dice_match` | `[]` / `all` | Main apa hari ini? – Syarat sendiri / Permainan dianggap sesuai jika memenuhi: `all` = semua syarat, `any` = minimum satu syarat |
| `dice_never` / `dice_last` | `[]` / `[]` | Main apa hari ini? – Tidak pernah disyorkan (AppID) / Jangan ulangi … cadangan terakhir (AppID) |
| `awake_on` | aktif | Tidur PC – Jaga PC tetap menyala selama ada yang berjalan (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | Tidur PC – Tetap menyala untuk: `playtime` = Masa bermain, `achievements` = Pencapaian, `free` = Free Packages, `cards` = Kad dagangan |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | mati / aktif / mati / mati | Tidur PC – Biarkan skrin tetap menyala juga / Juga selama ada yang hanya menunggu (permainan sendiri, jadual, internet, Steam) / Juga selama hanya menunggu permainan baru / Juga semasa menggunakan bateri |
| `awake_battery_min` | 30 | Tidur PC – Dengan bateri hanya hingga (peratus) [5–100] |
| `inv_on` | mati | Tidak kelihatan oleh rakan – Sembunyikan saya daripada rakan apabila permainan di-idle (3.2.9) |
| `inv_status` | `invisible` | Tidak kelihatan oleh rakan – Status semasa idle: `invisible` = Tidak kelihatan, sembang tetap berfungsi (disyorkan) / `offline` = Luar talian, tanpa sembang (3.2.9) |
| `inv_after` | `before` | Tidak kelihatan oleh rakan – Status selepas itu: `before` = Seperti sebelumnya (disyorkan) / `online` = Dalam talian / `away` = Pergi / `busy` = Sibuk / `nothing` = Tetap tersembunyi (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | Tidak kelihatan oleh rakan – Sembunyikan saya semasa: `playtime` = Masa bermain / `achievements` = Pencapaian / `cards` = Kad dagangan (3.2.9) |
| `inv_paused` | aktif | Tidak kelihatan oleh rakan – Tetap tersembunyi selama permainan dijeda (3.2.9) |
| `inv_own` | mati | Tidak kelihatan oleh rakan – Paparkan saya semasa saya bermain permainan sendiri (3.2.9) |
| `inv_delay` | 60 | Tidak kelihatan oleh rakan – Kembali selepas permainan terakhir (saat) [0–3600] (3.2.9) |
| `inv_respect` | aktif | Tidak kelihatan oleh rakan – Biarkan status saya jika sementara itu saya mengubahnya (3.2.9) |
| `inv_strict` | mati | Tidak kelihatan oleh rakan – Mula permainan hanya selepas saya tersembunyi (3.2.9) |
| `inv_window` | mati | Tidak kelihatan oleh rakan – Hanya pada jam tertentu (3.2.9) |
| `inv_from` | 8 | Tidak kelihatan oleh rakan – Dari (jam) [0–23] (3.2.9) |
| `inv_to` | 18 | Tidak kelihatan oleh rakan – Hingga (jam) [0–23] (3.2.9) |
| `inv_tell` | `trouble` | Tidak kelihatan oleh rakan – Mesej di PC dan telefon: `trouble` = Hanya jika ada yang salah / `all` = Setiap kali / `none` = Tidak pernah (3.2.9) |
| `after_action` | `none` | Tidur PC – Jika semuanya selesai: `none` = Tetap menyala, `sleep` = Tidur, `hibernate` = Hibernasi, `shutdown` = Matikan |
| `after_parts` | `playtime, achievements, free, cards` | Tidur PC – Yang perlu selesai |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | Tidur PC – Tiada orang di tetikus dan papan kekunci selama (minit, 0 = jangan semak) [0–240] / Kira detik untuk membatalkannya (saat) [30–3600] / "Nanti" menunggu (minit) [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | mati / aktif / mati | Tidur PC – Akhir jam sebuah jadual dikira sebagai selesai / Tunggu selama program lain membuat PC tetap menyala (film, muat turun) / Setiap kali (jika tidak, hanya sekali, kemudian tetap menyala lagi) |
| `after_window` / `after_from` / `after_to` | mati / 22 / 7 | Tidur PC – Hanya pada jam tertentu / Dari (jam) / Hingga (jam) |
| `after_desktop` / `after_phone` | aktif / aktif | Tidur PC – Mesej di PC ini / Mesej di telefon |
| `cost_on` | aktif | Kos elektrik – Paparkan kos elektrik (3.0.9) |
| `cost_watts` | 60 | Kos elektrik – Penggunaan daya PC semasa idle (watt) [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | Kos elektrik – Harga per kWh [0–10000] / Mata wang (3.0.9) |
| `cost_anyway` | `never` | Kos elektrik – Adakah PC memang akan menyala?: `never` = Tidak, hanya menyala untuk idle, `hours` = Ya, pada jam tertentu, `always` = Ya, selalu (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | Kos elektrik – Memang menyala dari (jam) / Memang menyala hingga (jam) (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | Kos elektrik – Pada hari-hari ini: `0` = Sen, `1` = Sel, `2` = Rab, `3` = Kha, `4` = Jum, `5` = Sab, `6` = Min (3.0.9) |
| `cost_extra_watts` | 5 | Kos elektrik – Daya tambahan untuk idle selama PC memang menyala (watt) [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | Kos elektrik – Yang dikira: `playtime` = Masa bermain, `achievements` = Pencapaian (3.0.9) |
| `cost_main` | `month` | Kos elektrik – Angka besar: `today` = Hari ini, `week` = 7 hari terakhir, `month` = Bulan ini, `year` = Tahun ini, `all` = Semua yang tercatat (3.0.9) |
| `cost_night` | mati | Kos elektrik – Harga kedua pada jam tertentu (tarif malam) (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | Kos elektrik – Harga kedua per kWh [0–10000] / Harga kedua dari (jam) / Harga kedua hingga (jam) (3.0.9) |
| `net_watch` | aktif | Internet terputus – Sedari semasa internet hilang (disyorkan) (2.5.1) |
| `net_check_minutes` | 1 | Internet terputus – Semak setiap … minit sama ada internet ada (1–60, disyorkan 1) (2.5.1) |
| `net_compare` | aktif | Internet terputus – Bandingkan dengan Steam selepas itu (disyorkan) (2.5.1) |
| `net_compare_minutes` | 120 | Internet terputus – Beri Steam sekian minit untuk melapor (30–720, disyorkan 120) (2.5.1) |
| `net_catch_up` | aktif | Internet terputus – Kejar masa bermain dan pencapaian yang kurang (disyorkan) (2.5.1) |
| `net_min_minutes` | 2 | Internet terputus – Laporkan gangguan hanya mulai sekian minit (0–120, disyorkan 2) (2.5.1) |
| `net_note_back` | aktif | Internet terputus – Beritahu saya semasa internet kembali (disyorkan) (2.5.1) |
| `net_note_result` | aktif | Internet terputus – Beritahu saya apa hasil perbandingannya (disyorkan) (2.5.1) |
| `net_board` | aktif | Internet terputus – Paparkan hasilnya sekali sebagai papan dalam aplikasi telefon (disyorkan) (2.5.1) |
| `net_desktop` | aktif | Internet terputus – Mesej di PC ini (2.5.1) |
| `net_phone` | aktif | Internet terputus – Mesej di telefon (2.5.1) |
| `net_keep` | aktif | Internet terputus – Simpan sejarah putus internet. Setiap gangguan ditulis ke pangkalan data cache PC ini dengan awal, akhir, dan lamanya, serta apa yang dijumpai perbandingan dengan Steam. PC dan telefon memaparkannya di bawah "Internet dan alamat IP". (2.8.5) |
| `net_keep_days` | 365 | Internet terputus – Simpan catatan selama (hari). 0 = selamanya. Paling banyak 5,000 gangguan terbaru yang disimpan. (2.8.5) |
| `net_keep_short` | aktif | Internet terputus – Catat juga gangguan pendek yang tanpa mesej (2.8.5) |
| `net_public_ip` | aktif | Internet terputus – Cari alamat di internet. Bertanya kepada Cloudflare daripada alamat mana PC ini datang, dan hanya selama ada yang melihat ringkasannya di PC atau di telefon. Tiada perkara lain yang dihantar. (2.8.5) |

## Pustaka
| Kunci | Lalai | Maksud |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | aktif | apa yang dikira sebagai pustaka |
| `include_demos` | mati | Demo. Mati: tiada demo mendapat masa bermain, walau bagaimana pun ia dimulakan. Steam sendiri yang menyatakan apa itu demo, bukan namanya. (4.0.6) |
| `include_unclear` | mati | Tajuk yang tidak dinyatakan Steam. Steam tidak menyatakan sama ada ini demo. Selagi ini dimatikan, tajuk ini tidak mendapat masa bermain. (4.0.6) |
| `extra_appids` | kosong | AppID yang ditambah secara manual |
| `excluded` | permainan anti-cheat | tidak pernah dimulakan |
| `hidden_games` | `[]` | Permainan tersembunyi (AppID) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | Sembunyikan di: `library` = Masa bermain dan pencapaian, `tools` = Statistik, laporan, dan alat, `files` = Simpanan permainan, tangkapan skrin, dan Workshop, `phone` = Aplikasi telefon, suara, dan AI (3.2.2) |
| `hide_running` | mati | Paparkan permainan tersembunyi selama berjalan (3.2.2) |
| `hide_alone` | mati | Jangan idle permainan tersembunyi dan jangan buka pencapaiannya (3.2.2) |
| `hide_sums` | aktif | Kira permainan tersembunyi dalam jumlah dan kemajuan (3.2.2) |
| `hide_note` | aktif | Paparkan di bawah senarai berapa permainan yang disembunyikan (3.2.2) |
| `auto_refresh_minutes` | 3 | muat semula pustaka selama berjalan, 0 = mati |
| `watch_for_new_games` | aktif | siap sedia, bukan berakhir |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | aktif / aktif / aktif | Gambar permainan – Paparkan gambar dalam senarai pustaka / Cari gambar permainan yang lebih baru di Steam / Isi yang kosong daripada SteamGridDB (1.6.8) |
| `sgdb_key` | kosong | Kunci SteamGridDB. Percuma: masuk di sana dengan Steam dan salin kuncinya daripada halaman API. Kuncinya disimpan disulitkan. |
| `pic_sgdb_style` | `any` | Gaya gambar SteamGridDB: `any` = Nilai terbaik, gaya apa pun, `alternate` = Gambar lain, `blurred` = Latar belakang kabur, `white_logo` = Logo putih, `material` = Datar dan mudah, `no_logo` = Tanpa logo |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | mati / mati | Benarkan gambar jenaka / Benarkan gambar yang ditandakan dewasa |
| `pic_retry_days` | 14 | Cari lagi gambar yang kurang selepas (hari), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | aktif / aktif / 256 | Python: Baca semua gambar tersimpan ke memori selepas program dimulakan (disyorkan) / Ambil secara senyap gambar yang kurang untuk seluruh pustaka daripada Steam (disyorkan) / Memori untuk gambar (MB, 256 disyorkan), 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | aktif | Paparkan gambar juga di carian gedung dan Free Packages (1.7.4) |
| `spic_on` / `spic_paused` | mati / mati | Gambar daripada seluruh gedung Steam / Anda jeda (1.7.4) |
| `spic_scope` | `store` | Gambar yang mana: `store` = Seluruh gedung (pustaka dan senarai hajat dahulu), `library` = Hanya pustaka saya, `wishlist` = Hanya senarai hajat saya (1.7.4) |
| `spic_size` | `normal` | Saiz gambar: `small` = Kecil, 231 x 87 (masing-masing kira-kira 12 KB), `normal` = Normal, 460 x 215 (masing-masing kira-kira 42 KB, disyorkan), `large` = Besar, 920 x 430 (masing-masing kira-kira 95 KB) (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | aktif / aktif / aktif / aktif / aktif / aktif | Gambar permainan / Gambar DLC / Gambar demo / Gambar perisian / Semua yang lain (soundtrack, video, mod, perkakasan) / Juga yang belum dikeluarkan (1.7.4) |
| `spic_min_reviews` | 0 | Hanya permainan dengan minimum sekian ulasan (0 = semua) (1.7.4) |
| `spic_folder` | "" | Tempat menyimpan gambar-gambar ini (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | Ruang untuk gambar-gambar ini paling banyak (GB, 0 = tanpa had) / Selalu tinggalkan sekian ruang kosong di pemacu (GB) (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | Gambar pada masa yang sama (6 disyorkan) / Gambar per saat paling banyak (20 disyorkan, meringankan pelayan Steam) / Had kelajuan (Mbit/s, 0 = tiada) (1.7.4) |
| `spic_when` | `always` | Bila dimuatkan: `always` = Selalu, di latar belakang (disyorkan), `idle` = Hanya jika aplikasi tidak sedang mengerjakan perkara lain, `window` = Hanya pada jam tertentu (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | Dari (jam, 0–23) / Hingga (jam, 0–23) (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | aktif / 90 | Jeda selama saya bermain (disyorkan) / Cari gambar yang berubah selepas (hari, 0 = tidak pernah) (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | aktif / aktif / aktif / aktif / aktif | Steam Family (permainan pinjaman) (1.6.9) – Baca Steam Family / Keluarga (pinjaman) / Paparkan juga permainan yang boleh dipinjam dan belum pernah saya main / Paparkan lajur "Pemilik" di pustaka / Baca siapa memainkan permainan apa dan bila |
| `family_idle` / `family_achievements` | mati / mati | Idle permainan pinjaman (masa bermain) / Buka pencapaian dalam permainan pinjaman |
| `family_quiet_days` | 14 | Biarkan sebuah permainan jika orang lain memainkannya dalam … hari terakhir (0 = mati) [0–365] |
| `family_min_copies` | 1 | Hanya permainan yang dimiliki keluarga minimum … kali [1–6] |
| `family_max_parallel` | 0 | Permainan pinjaman pada masa yang sama (0 = tanpa had tambahan) [0–32] |
| `family_guard_own_days` | 0 | Biarkan juga permainan milik saya yang dikongsi jika orang lain memainkannya dalam … hari terakhir (0 = mati) [0–365] |
| `family_skip_members` | kosong | Jangan pernah idle permainan milik orang-orang ini (Nama atau SteamID64, diasingkan koma) |
| `family_refresh_hours` | 24 | Tanya Steam lagi selepas … jam [1–720] |

## Masa bermain
| Kunci | Lalai | Maksud |
|---|---|---|
| `skip_above_hours` | 100 | sasaran masa bermain, 0 = tanpa sasaran |
| `hours_per_game` | 12 | had atas per pusingan, 0 = tiada |
| `max_parallel` | 30 | permainan sekali gus (1–32) |
| `slot_share` | mati | Guna tempat pencapaian yang kosong untuk masa bermain |
| `slot_share_total` | 32 | Tempat untuk kedua-dua mod bersama-sama (1–32) |
| `slot_share_pick` | `most_left` | Permainan mana yang memberi tempat: `most_left` = Paling jauh daripada sasarannya / `least_left` = Paling dekat ke sasarannya / `newest` = Terakhir dimulakan / `longest_run` = Berjalan paling lama |
| `slot_share_same_game` | aktif | Jika permainan yang menunggu sendiri sedang idle, permainan itu menggunakan tempatnya sendiri |
| `playlist_active` | `""` | Yang berjalan (2.0.8): `""` = Seluruh pustaka / `@paid` = Hanya permainan berbayar / `@free` = Hanya permainan percuma / `@free_first` = Permainan percuma dahulu, kemudian permainan berbayar / `@paid_first` = Permainan berbayar dahulu, kemudian permainan percuma / `@touch` = Mainkan setiap permainan beberapa minit (3.0.3) / `id` = Senarai main |
| `playlists` | `[]` | Senarai main: `name`, `games` (≤ 32), `goal` = `endless` (hingga anda menghentikannya) / `total` (hingga setiap permainan mempunyai X jam) / `each` (X jam per permainan, kemudian berhenti) / `app` (sasaran daripada tetapan), `hours`, `parallel` (Permainan pada masa yang sama (0 = automatik)), `order` = `list` (seperti dalam senarai ini) / `app` (seperti yang dipilih di atas pustaka), `excluded` (Jalankan juga permainan daripada senarai pengecualian) |
| `playlist_paid` | `goal: app` | Hanya permainan berbayar: `goal`, `hours`, `parallel`, `unsold` (Juga permainan yang tidak dijual Steam lagi (harga tidak diketahui)) |
| `playlist_split` | `goal: app` | Permainan percuma dahulu, kemudian permainan berbayar / Permainan berbayar dahulu, kemudian permainan percuma / Hanya permainan percuma: `goal`, `hours`, `parallel`, `fill` (Biarkan jadual bawah menggunakan tempat yang dibiarkan kosong oleh jadual atas), `unknown` (Permainan tanpa harga), `family` (Permainan pinjaman daripada keluarga) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | Mainkan setiap permainan beberapa minit: Minit per permainan, 1–600 (3.0.3) |
| `touch_games` | `all` | Permainan yang mana: `all` = Semua permainan bersama-sama / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | Minit tambahan, 0–30. Steam mengira minit utuh dan sedikit lewat. Dengan sandaran kecil, sasarannya pasti tercapai. (3.0.3) |
| `touch_parallel` | `0` | Mainkan setiap permainan beberapa minit: Permainan pada masa yang sama (0 = automatik), 0–32 (3.0.3) |
| `run_save_restart` | `all` | Jika anda menyimpan selagi permainan berjalan: `all` = Hentikan semua permainan, kemudian mula lagi / `needed` = Mula semula hanya permainan yang masanya berubah. Untuk tetapan yang mempunyai butang Simpan. Masa berjalannya permainan tetap dikira, bagaimanapun caranya. (3.1.6) |
| `plan_active` | `""` | Rancangan yang dijalankan: `id` (3.1.7) |
| `plans` | `[]` | Sebuah rancangan terdiri daripada blok-blok yang berjalan satu demi satu. Setiap blok menentukan permainan yang mana, berapa lama, dan dalam susunan apa. `name`, `blocks`: `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | Senarai pertama di sebuah paparan: `all` = Semua / `open` = Berbaki / `done` = Selesai / `skipped` = Dilangkau (3.0.3) |
| `list_start_when` | `switch` | Bila dipilih: `switch` = Setiap kali anda berpindah ke sebuah paparan / `start` = Hanya apabila program dimulakan, selepas itu setiap paparan mengingat senarainya (3.0.3) |
| `list_start_playtime` | `""` | Senarai pertama di sebuah paparan – Masa bermain: `""` = Sama seperti semua paparan (3.0.3) |
| `list_start_achievements` | `""` | Senarai pertama di sebuah paparan – Pencapaian: `""` = Sama seperti semua paparan / `checked` = Disemak (3.0.3) |
| `list_start_free` | `""` | Senarai pertama di sebuah paparan – Free Packages: `""` = Sama seperti semua paparan (3.0.3) |
| `slot_share_resume` | `first` | Permainan yang dijeda diteruskan: `first` = dahulu, sebelum yang lain / `queue` = dalam susunan normal |
| `slot_share_batch` | 1 | Beri tempat sebaik sahaja sekian permainan menunggu |
| `slot_share_wait_minutes` | 60 | … atau selepas menunggu sekian minit (0 = tidak pernah) |
| `slot_share_keep_minutes` | 5 | Jangan jeda permainan yang selesai dalam (minit) |
| `slot_share_min_run_minutes` | 0 | Biarkan setiap permainan berjalan minimum (minit) |
| `slot_share_return_seconds` | 30 | Kembalikan tempatnya selepas (saat) |
| `slot_share_slow_minutes` | 30 | Membuka dianggap lambat bermula daripada (minit per permainan) |
| `slot_share_slow_max` | 0 | Pembukaan lambat sekali gus (0 = tanpa had tambahan) |
| `playtime_order` | `least_left` | susunan |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / kosong | sasaran harga per jam |
| `paid_on` | mati | Harga yang dibayar – Baca sejarah pembelian secara automatik (3.3.0) |
| `paid_days` | 1 | Harga yang dibayar – Baca lagi selepas sekian hari [1–30] (3.3.0) |
| `paid_else` | `regular` | Harga yang dibayar – Permainan tanpa pembelian yang diketahui: `regular` = Guna harga normal Steam / `current` = Guna harga Steam hari ini / `none` = Langkau (3.3.0) |
| `paid_split` | `price` | Harga yang dibayar – Beberapa permainan dalam satu pembelian: `price` = Bagi menurut harga normal / `even` = Bagi rata (3.3.0) |
| `paid_dlc` | mati | Harga yang dibayar – Tambah DLC dan soundtrack ke harga permainannya (3.3.0) |
| `paid_gifts` | aktif | Harga yang dibayar – Kira hadiah untuk orang lain sebagai perbelanjaan (3.3.0) |
| `paid_ingame` | aktif | Harga yang dibayar – Kira pembelian di dalam permainan sebagai perbelanjaan (3.3.0) |
| `paid_guard` | aktif | Harga yang dibayar – Perlindungan bayaran balik dikira dari hari pembelian yang sebenarnya (3.3.0) |
| `paid_tell` | `deadline, cheaper` | Harga yang dibayar – Beritahu saya tentang: `deadline` = Masa pemulangan segera berakhir / `cheaper` = Permainan yang masih boleh saya kembalikan jadi lebih murah (3.3.0) |
| `paid_tell_days` | 2 | Harga yang dibayar – Beritahu saya sekian hari sebelum tarikh akhir [1–13] (3.3.0) |
| `paid_cheaper` | 20 | Harga yang dibayar – Beritahu saya bermula daripada sekian peratus lebih murah [1–90] (3.3.0) |
| `paid_desktop` | aktif | Harga yang dibayar – Mesej di PC ini (3.3.0) |
| `paid_phone` | aktif | Harga yang dibayar – Mesej di telefon (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | masa tamat sebagai sasaran (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | Akses IGDB, lajur pustaka, hari hingga IGDB ditanya lagi (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | aktif / 14 / 2.0 | perlindungan bayaran balik |
| `licence_check` / `licence_retry_days` | aktif / 7 | Langkau permainan tanpa lesen / Tanya Steam lagi selepas (hari) [1–365] (1.7.5) |
| `dlc_check` | aktif | Langkau pencapaian daripada DLC yang tiada dalam akaun (2.4.5) |
| `dlc_archived` | aktif | Langkau juga pencapaian yang diarkibkan (2.4.5) |
| `dlc_button` | aktif | Paparkan "DLC yang kurang" di atas senarai (2.4.5) |
| `dlc_prices` | aktif | Cari tahu harga DLC yang kurang (2.4.5) |
| `dlc_retry_days` | 7 | Semak permainan seperti itu lagi selepas (hari) (2.4.5) |
| `dlc_click_minutes` | 10 | Semak lagi selepas sebuah DLC dibuka di Steam (minit) (2.4.5) |
| `dlc_price_hours` | 24 | Simpan harga DLC yang kurang selama (jam) (2.4.5) |
| `achs_on` | aktif | Halaman "Set" dalam tetingkap pencapaian (2.5.9) |
| `achs_run` | aktif | Mod automatik mematuhi sasaran (2.5.9) |
| `achs_goal` | 100 | Sasaran per set (%) (2.5.9) |
| `achs_goal_dlc` | 100 | Sasaran per set DLC (%) (2.5.9) |
| `achs_pick` | common | Mana yang didahulukan di bawah 100 %: `common` = Paling umum dahulu (disyorkan), `rare` = Paling jarang ditemui dahulu, `order` = Sesuai susunan permainan, `random` = Rawak (2.5.9) |
| `achs_sort` | steam | Susunan set: `steam` = Seperti di Steam, `name` = Menurut nama, `least` = Kemajuan terkecil dahulu, `most` = Kemajuan terbesar dahulu, `size` = Set terbesar dahulu (2.5.9) |
| `achs_show` | semua | Set yang dipaparkan pertama: `all` = Semua set, `open` = Masih berbaki, `done` = Mencapai sasaran, `closed` = Tak boleh dicapai (2.5.9) |
| `achs_single` | aktif | Juga untuk permainan dengan satu set sahaja (2.5.9) |
| `achs_column` | aktif | Lajur "Set" dalam senarai pencapaian (2.5.9) |
| `achs_english` | mati | Nama set dalam bahasa Inggeris (2.5.9) |
| `pause_when_playing` / `pause_ignore` | aktif / kosong | jeda selama anda bermain |
| `limit_watch` | aktif | Beritahu saya semasa saya memulakan permainan sendiri dan semua tempat daripada Steam terisi (1.9.9) |
| `limit_watch_action` | `room` | Apa yang berlaku kemudian: `tell` = Beritahu saya sahaja / `room` = Beritahu saya, dan satu permainan idle memberi tempat |
| `limit_watch_pick` | `most_left` | Permainan mana yang memberi tempat: `most_left` = Paling jauh daripada sasarannya / `least_left` = Paling dekat ke sasarannya / `newest` = Terakhir dimulakan / `longest_run` = Berjalan paling lama |
| `limit_watch_total` | 32 | Dianggap penuh jika lebih daripada sekian permainan (1–32) |
| `limit_watch_seconds` | 5 | Semak setiap (saat) |
| `limit_watch_after_seconds` | 0 | Hanya selepas permainan saya berjalan selama (saat) |
| `limit_watch_repeat_minutes` | 0 | Ingatkan saya setiap (minit, 0 = sekali per permainan) |
| `limit_watch_desktop` | aktif | Pemberitahuan di PC ini |
| `limit_watch_phone` | aktif | Mesej dalam aplikasi telefon |
| `limit_watch_room_default` | aktif | Peralihan sekali sahaja ke `room` (2.1.7) sudah dilakukan |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | aktif / `pause` (`notify`) / `playtime, achievements, cards` | Bermain di peranti lain |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | Saat di antara dua semakan / Minit menunggu selepas permainan berakhir / Teruskan selepas sekian minit tanpa jawapan (0 = terus menunggu) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | aktif / aktif / mati / kosong | Tanya peranti Steam saya yang sedang masuk (daftar masuk Steam) / Tanya profil Steam (kunci Web API) / Kira juga permainan non-Steam (hanya senarai peranti) / Peranti yang tidak dikira |
| `rank_card` | aktif | Paparkan pemburu kedudukan di halaman statistik (1.9.5) |
| `rank_cards_first` | aktif | Paparkan kad angka di atas pemburu kedudukan (3.0.1) |
| `rank_view` | `all` | Kira detik dan sasaran untuk: `all` = Semuanya / `paid` = Hanya permainan berbayar / `known` = Dikira Steam (2.4.9) |
| `rank_table` | aktif | Paparkan jadual "semua / hanya permainan berbayar" (2.4.9) |
| `rank_goal_mode` | `list` | Sasaran: `list` = daripada sebuah senarai / `step` = setiap sekian jam |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | Senarai sasaran. Diasingkan titik koma, 50k juga boleh. Sebuah nama menjadikannya saingan: Rakan = 40k. Saingan dikira di kedua-dua mod. |
| `rank_step_hours` | 2000 | Satu sasaran setiap … jam |
| `rank_step_rows` | 5 | Berapa banyak yang dipaparkan |
| `rank_far_goal` | 100000 | Sasaran kedua di sebelahnya, dalam jam (0–100000000). Sasaran jauh dengan kira detiknya sendiri, di sebelah kira detik untuk langkah berikutnya. 0 mematikannya; sebaik sahaja tercapai, ia hilang. |
| `rank_stripes` | `rows` | Beri lorekan pada senarai tempat dan sasaran: `rows` = setiap baris kedua / `columns` = setiap lajur kedua / `both` = baris dan lajur / `off` = tidak sama sekali (3.0.1) |
| `rank_clock` | `seconds` | Kira detik: `seconds` = hingga saat / `minutes` = hingga minit / `days` = dalam hari |
| `rank_titles` | aktif | Paparkan gelaran kedudukan saya |
| `rank_decimals` | 3 | Angka perpuluhan jumlah masa bermain (0–20). Untuk angka besar di halaman statistik dan dalam aplikasi telefon; kad kecil tetap ringkas. Steam sendiri hanya mengira minit, semua yang lebih halus dikira terus oleh program. Jamnya berhenti di nanosaat: ps, fs, dan as di bawahnya murni persembahan. |
| `rank_split` | aktif | Mulai 4 perpuluhan, pecah menjadi jam, minit, saat, milisaat, dan seterusnya |
| `rank_live_rate` | 10 | Kemas kini per saat selama dipecah (1–30) |
| `rank_days` | `total` | Ubah jumlah masa bermain menjadi hari di bawahnya: `total` = Hari dengan perpuluhan (730.4 hari) / `split` = Hari, jam, minit, dan saat / `off` = Mati |
| `rank_pace` | `auto` | Kelajuan: `auto` = automatik / `measured` = diukur oleh aplikasi / `two_weeks` = dua minggu terakhir daripada Steam / `plan` = kes terbaik (semua tempat siang dan malam) |
| `rank_window_days` | 7 | Ukur selama … hari terakhir |
| `rank_min_hours` | 12 | Percayai pengukuran selepas … jam |
| `rank_history_days` | 0 | Simpan sejarah pengukuran selama … hari. 0 = selamanya. Sejarahnya satu angka per jam, kebelakangan satu per hari. |
| `rank_count_free` | aktif | Kira permainan percuma |
| `rank_count_apps` | aktif | Kira program |
| `rank_count_tools` | aktif | Kira alat (4.0.6) |
| `rank_count_family` | mati | Kira permainan keluarga yang dipinjam |
| `rank_paid_unsold` | mati | Kira permainan yang tidak dijual lagi sebagai berbayar (2.4.9) |
| `rank_ladder` | mati | Tanyakan tempat saya ke Steam Ladder. Menghantar Steam ID dan kunci anda ke steamladder.com, tiada yang lain. Semua yang di atas berfungsi tanpa ini. (2.1.2) |
| `ladder_key` | `""` | Kunci Steam Ladder. Berasal daripada akaun anda di steamladder.com. Disimpan disulitkan. |
| `rank_ladder_area` | `country` | Paparkan saingan daripada: `country` = negara saya / `region` = wilayah saya (3.0.0) / `world` = seluruh dunia |
| `rank_ladder_minutes` | 10 | Muatkan lagi angka daripada Steam Ladder setiap … minit. 0 = hanya dengan butang. (3.0.0) |
| `rank_ladder_rows` | 5 | Berapa saingan yang dipaparkan |
| `rank_ladder_patron` | mati | Saya penyokong Steam Ladder di Patreon. Steam Ladder kemudian mengemas kini profil anda sendiri setiap jam. Aplikasi tidak lagi mencetuskannya, hanya memuatkan angkanya. (4.0.7) |
| `rank_ladder_refresh` | aktif | Minta Steam Ladder membaca lagi profil saya sebelum bertanya. Tanpa ini, tempat anda boleh berdasarkan jam yang sudah lama. Paling sering setiap 4 jam. (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | Minta jam bermain saya dibaca lagi setiap … jam. Pada masa tetap, dikira daripada tengah malam. 4 = pukul 0, 4, 8, 12, 16, dan 20. Jika Steam Ladder menolak, aplikasi mencuba lagi setiap minit. (3.0.0) |
| `rank_places` | aktif | Paparkan tempat berikutnya, juga jauh di bawah 100 besar (2.9.2) |
| `rank_place_rows` | 5 | Berapa tempat berikutnya yang dipaparkan (2.9.2) |
| `rank_place_step` | 0 | Jarak di antara tempat. 1 = setiap tempat satu demi satu. 0 = automatik: angka bulat yang sesuai dengan tempat anda. (2.9.2) |
| `rank_place_since` | `day` | Bandingkan tempat saya dengan: `day` = hari sebelumnya, `week` = seminggu lalu, `month` = sebulan lalu, `start` = semakan paling pertama (2.9.2) |
| `party_on` | aktif | Raikan semasa jumlah masa bermain mencapai sebuah sasaran (3.0.7) |
| `party_goals` | `20000` | Sasaran yang diraikan. Asingkan dengan ; dan beri nama jika mahu: 20k; Setengah jalan = 50000 (3.0.7) |
| `party_source` | `own` | Yang diraikan: `own` = hanya sasaran-sasaran ini / `countdown` = sasaran daripada kira detik / `both` = kedua-duanya (3.0.7) |
| `party_view` | `all` | Jumlah yang dikira: `all` = Semuanya / `paid` = Hanya permainan berbayar / `known` = Dikira Steam (3.0.7) |
| `party_late_days` | 7 | Tambah kemudian perayaan paling lambat … hari kemudian. Untuk sasaran yang terlepas sebelum aplikasi boleh meraikannya. 0 = tidak pernah. (3.0.7) |
| `party_show` | `note` | Di PC: `note` = catatan kecil dengan butang / `open` = terus gambarnya, jika tetingkapnya di depan / `off` = tiada, hanya satu baris di statistik (3.0.7) |
| `party_animate` | aktif | Taburkan sedikit konfeti (3.0.7) |
| `party_wait_play` | aktif | Tunggu selama saya bermain (3.0.7) |
| `party_quiet` | aktif | Tunggu selama jam tenang (3.0.7) |
| `party_quiet_from` | 22 | Tenang dari (jam) (3.0.7) |
| `party_quiet_to` | 8 | Tenang hingga (jam) (3.0.7) |
| `party_phone` | aktif | Beritahu juga aplikasi telefon (3.0.7) |
| `party_humor` | aktif | Satu ayat datar di bawah angkanya (3.0.7) |
| `party_pic_form` | `wide` | Format: `wide` = lebar (1920 × 1080) / `square` = segi empat (1080 × 1080) / `story` = tegak (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | Warna: `auto` = seperti tetingkap / `dark` = gelap / `light` = terang (3.0.7) |
| `party_pic_name` | – | Nama pada gambar. Biarkan kosong untuk gambar tanpa nama. (3.0.7) |
| `party_pic_date` | aktif | Tarikh pada gambar (3.0.7) |
| `party_pic_days` | aktif | Hari tanpa jeda pada gambar (3.0.7) |
| `party_pic_games` | aktif | Jumlah permainan pada gambar (3.0.7) |

## Pencapaian
| Kunci | Lalai | Maksud |
|---|---|---|
| `achievements_max_parallel` | 1 | permainan sekali gus |
| `achievements_max` | 0 | paling banyak per permainan, 0 = semua |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | jeda di antara pencapaian |
| `achievements_natural` | mati | yang umum dahulu |
| `ach_pace_mode` | `manual` | Susunan dan jeda: `manual` = Manual (jeda sendiri dalam saat) / `global` = Daripada peratusan dunia / `friend` = Seperti profil awam seorang rakan |
| `ach_pace_basis` | `game` | Masa ditetapkan sebagai `game` = jam per permainan / `achievement` = purata minit per pencapaian |
| `ach_pace_hours` | 10 | Jam untuk semua pencapaian sebuah permainan |
| `ach_pace_minutes` | 15 | Minit per pencapaian (purata) |
| `ach_pace_even_share` | 25 | Bahagian masa yang disebar merata (%) |
| `ach_pace_jitter` | 30 | Variasi rawak setiap jeda (± %) |
| `ach_pace_min_gap_seconds` | 20 | Jeda terpendek (saat) |
| `ach_pace_max_gap_minutes` | 180 | Jeda terpanjang (minit, 0 = tanpa had) |
| `ach_pace_first_delay_minutes` | 5 | Tunggu sebelum pencapaian pertama (minit) |
| `ach_pace_friend` | – | Rakan (SteamID64, pautan profil, atau nama pilihan) |
| `ach_pace_friend_speed` | 1 | Kelajuan (2 = dua kali lebih cepat daripada rakan) |
| `ach_pace_missing` | `global` | Pencapaian yang tidak dimiliki rakan: `global` = buka selepas itu menurut peratusan dunia / `blend` = buka di sela-selanya, sesuai peratusan dunia / `skip` = biarkan terkunci |
| `ach_pace_fallback` | `global` | Jika profilnya tidak memaparkan apa pun untuk sebuah permainan: `global` = guna peratusan dunia / `skip` = biarkan permainannya |
| `ach_pace_more` | – | Profil lain (diasingkan koma) (2.5.4) |
| `ach_pace_pick` | `first` | Jika ada beberapa profil: `first` = ambil yang pertama sesuai / `most` = ambil yang pencapaiannya terbanyak (2.5.4) |
| `ach_pace_take` | `both` | Ambil daripada profil: `both` = susunan dan jeda / `order` = hanya susunannya (2.5.4) |
| `ach_pace_stretch` | `speed` | Lamanya sebuah permainan: `speed` = seperti pada profil, diubah oleh kelajuannya / `total` = rentangkan atau mampatkan ke masa yang ditetapkan di bawah (2.5.4) |
| `ach_pace_min_cover` | 20 | Pencapaian dengan masa buka yang perlu ada pada profil (%, 0 = bebas) (2.5.4) |
| `ach_pace_max_bulk` | 50 | Langkau sebuah profil jika lebih daripada ini datang sekali gus (%, 100 = tidak pernah) (2.5.4) |
| `ach_pace_keep_days` | 30 | Simpan templat (hari, 0 = tanya Steam setiap kali) (2.5.4) |
| `ach_pace_night` | mati | Jangan buka apa pun pada malam hari (2.5.4) |
| `ach_pace_night_from` | 23 | Tenang dari (jam) (2.5.4) |
| `ach_pace_night_to` | 7 | Tenang hingga (jam) (2.5.4) |
| `ach_pace_night_spread` | 45 | Disambung secara rawak hingga … minit selepas malam berakhir (2.5.4) |
| `ach_pace_games` | – | Profil sendiri untuk permainan ini (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | 100 % tercepat: susunan (`effort`, `rarest`, `open`, `progress`, `hours`), pencapaian berbaki paling banyak, peratusan terendah, kemajuan terendah, permainan mana yang dilangkau, wajaran pencapaian jarang ditemui |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | Berapa lama peratusan dunia tetap segar, permainan yang dibaca pada masa yang sama, jeda di antara dua permintaan |
| `ach_guide_*` | `steam` | Carian panduan: laman (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), alamat sendiri, kata tambahan, frasa tepat, susunan di Steam |
| `ach_chart_*` | 90, `day`, `auto` | Carta: tempoh dalam hari (0 = semuanya), bar per `day`/`week`/`month`/`year`, sumber, skala logaritmik, jumlah berjalan |
| `ach_count_library` | aktif | kira setiap pencapaian di pustaka |
| `ach_count_steam` | aktif | kira seperti profil Steam (1.0.9) |
| `ach_table_on` | aktif | Paparkan jadual "pustaka, Free Packages, seluruh Steam" di tab Pencapaian (2.2.1) |
| `ach_table_games` | aktif | Lajur jumlah permainan (2.2.1) |
| `ach_table_have` | aktif | Lajur yang sudah anda miliki (2.2.1) |
| `ach_table_gone` | mati | Kira juga permainan yang sudah tidak dijual (2.2.1) |
| `ach_table_only_games` | mati | "Setiap permainan di Steam": hanya permainan sebenar, tanpa demo atau perisian (2.2.1) |
| `perfect_on` | `true` | Pantau permainan yang 100 % (3.2.0) |
| `perfect_hours` | `12` | Semak setiap (jam) (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | Beritahu saya tentang: `new` Pencapaian baru ditambah / `gone` Pencapaian ditetapkan semula / `back` Sebuah permainan kembali 100 % (3.2.0) |
| `perfect_min` | `1` | Laporkan bermula daripada sekian pencapaian baru (1–100) (3.2.0) |
| `perfect_again` | `"run"` | Bila mod pencapaian membuka yang baru: `run` Semasa mod itu berjalan berikutnya / `wait` Baru selepas beberapa hari / `hand` Hanya jika saya mengatakan (3.2.0) |
| `perfect_wait_days` | `7` | Tunggu sekian hari (1–90) (3.2.0) |
| `perfect_family` | `false` | Juga permainan pinjaman daripada Steam Family (3.2.0) |
| `perfect_keep_days` | `365` | Simpan permainan yang kembali 100 % dalam senarai (hari) (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | Mesej di PC ini (3.2.0) |
| `perfect_phone` | `true` | Mesej di telefon (3.2.0) |
| `catalog_cache` | mati | simpan jawapan dalam cache untuk setiap aplikasi di Steam, bukan hanya pustaka anda (1.1.9) |
| `cache_dir` | kosong | folder sendiri untuk semua cache; kosong = `<data folder>\cache` (1.1.9) |
| `log_dir` | kosong | folder sendiri untuk fail log; kosong = folder data (1.8.3) |
| `move_compare` | `content` | cara membandingkan salinan yang dipindahkan: `content` atau `size` (1.8.3) |
| `move_originals` | `delete` | fail asal selepas pemindahan: `delete` atau `keep` (1.8.3) |
| `connect_settings` | `old` | tetapan milik siapa yang berlaku semasa folder lama disambungkan: `old` (milik folder) atau `new` (milik PC ini) (2.1.5) |
| `achievements_order` | `progress` | susunan |

## Free Packages
| Kunci | Lalai | Maksud |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | aktif/mati/aktif/aktif/mati/mati | jenis |
| `free_only_achievements` / `free_only_trading_cards` | aktif / mati | ciri |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | aktif | semakan sebelum menuntut |
| `free_only_wishlist` / `free_only_promos` | mati | sempitkan |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | aktif / aktif / aktif / mati | 🔄 Dialog Muat semula: apa yang dipadam (pilihan terakhir diingat) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | Had pengaktifan Steam |
| `free_random_checks` | 2 | pakej rawak yang menentukan selepas penolakan, 0 = hingga satu berjaya |
| `free_request_delay` | 1.5 | saat di antara permintaan |
| `free_include_playtests` / `free_playtest_request` | mati / mati | playtest sebagai jenis; minta akses ke yang tertutup |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / mati / aktif | nilai minimum dalam %, jumlah ulasan minimum, kekalkan tajuk tanpa ulasan, guna nilai daripada permainan asasnya |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / bebas | ID tag Steam yang dimahukan / tidak dimahukan; `any` atau `all` di antaranya |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / bebas / mati / aktif | Nombor bahasa Steam; `any` atau `all`, hanya dengan audio lengkap, kekalkan tajuk tanpa butiran |
| `free_pause_when_playing` / `free_pause_resume_minutes` | aktif / 0 | jeda tuntut selama anda bermain; minit tambahan selepas permainan ditutup |
| `free_watch_hours` / `free_watch_claim` | 0 / aktif | pengawal |
| `free_live` / `free_live_minutes` | aktif / 5 | baca senarai perubahan Steam; minit di antara dua semakan (1–1440) |
| `free_live_first` / `free_live_tell` | all / all | apa yang maju ke depan / apa yang dilaporkan: `all`, `timed` (hanya yang mempunyai tarikh berakhir), `off` |
| `free_live_claim` | mati | terus tambah penemuan, juga semasa Free Packages tidak berjalan |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | aktif / 6 / 30 | ingat pakej yang belum terbit; semak lagi setiap … jam; lupakan penemuan selepas … hari |
| `free_live_catalog` | aktif | tulis permainan yang berubah ke katalog Steam (memerlukan `catalog_cache`) |
| `free_dlc` | aktif | Cari DLC percuma untuk setiap permainan (2.4.6) |
| `free_dlc_own` | aktif | Juga permainan yang sudah anda miliki (2.4.6) |
| `free_dlc_first` | baru | Paling depan pada baris gilir: `new` = DLC daripada permainan yang baru ditambah, `all` = Semua DLC percuma, `off` = Tiada, kekalkan susunan senarai (2.4.6) |
| `free_dlc_claim` | baru | Tambah tanpa "Mula": `new` = Segera selepas permainannya ditambah, `all` = Semuanya, `off` = Tidak pernah, hanya semasa Free Packages berjalan (2.4.6) |
| `free_dlc_always` | aktif | Malah semasa DLC dimatikan di atas (2.4.6) |
| `free_dlc_steam` | mati | Buka di Steam DLC yang hanya boleh ditambah oleh Steam sendiri (2.4.6) |
| `free_dlc_tell` | aktif | Beritahu saya jika ada yang dijumpai (2.4.6) |
| `free_dlc_days` | 14 | Lihat lagi sebuah permainan selepas (hari) (2.4.6) |
| `free_dlc_pause_ms` | 1000 | Jeda di antara dua pertanyaan (ms) (2.4.6) |
| `pipeline_loop` | aktif | pusingan tanpa akhir: pakej berikutnya selepas masa jeda (langkah siri lain dipadam di 1.0.5) |

## Alat
| Kunci | Lalai | Maksud |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | kad dagangan |
| `cards_order` | fewest_drops | Susunan: `fewest_drops` kad berbaki paling sedikit dahulu, `most_drops` kad berbaki terbanyak dahulu, `least_played` paling jarang dimainkan dahulu, `most_played` paling sering dimainkan dahulu, `name` menurut nama, `appid` menurut AppID, `random` rawak (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Pemanasan: jalankan dahulu permainan di bawah sekian jam ini bersama-sama (0 = mati) / Permainan pada masa yang sama selama pemanasan (1.6.1) |
| `cards_mode` | `sweep` | Kad dagangan – Cara: `sweep` = Sekali sapu (disyorkan) / `all` = Semua sekali gus / `own` = Angka saya sendiri (3.0.4) |
| `cards_sweep_hours` | 3.0 | Kad dagangan – Jam yang diperlukan permainan lebih dahulu (3.0.4) |
| `cards_quick_minutes` | 5 | Kad dagangan – Cari kad baru setiap (minit) (3.0.4) |
| `cards_skip_hours` | 6.0 | Kad dagangan – Jam tanpa kad hingga yang lain didahulukan (3.0.4) |
| `cards_hold_others` | aktif | Kad dagangan – Jeda Masa bermain dan Pencapaian selama itu (3.0.4) |
| `cards_tell` | `card` | Kad dagangan – Pemberitahuan ke telefon: `card` = untuk setiap kad / `game` = untuk setiap permainan yang selesai / `end` = hanya semasa semuanya selesai / `off` = tidak pernah (3.0.4) |
| `cw_on` | mati | Pengawal kad – Cari kad dagangan yang berbaki secara automatik (3.3.1) |
| `cw_hours` | 12 | Pengawal kad – Semak setiap (jam) [1–168] (3.3.1) |
| `cw_do` | `start` | Pengawal kad – Jika ada kad berbaki: `start` = Kumpulkan / `tell` = Beritahu sahaja (3.3.1) |
| `cw_which` | `all` | Pengawal kad – Kad mana yang dikira: `all` = Semua kad berbaki / `new` = Hanya kad yang bertambah sejak semakan terakhir (3.3.1) |
| `cw_only` | mati | Pengawal kad – Kumpulkan hanya daripada permainan dengan kad baru (3.3.1) |
| `cw_min` | 1 | Pengawal kad – Mula hanya daripada sekian kad berbaki [1–100] (3.3.1) |
| `cw_busy` | `now` | Pengawal kad – Jika masa bermain atau pencapaian sedang berjalan: `now` = Tetap mula kadnya / `wait` = Tunggu hingga selesai (3.3.1) |
| `cw_refund` | aktif | Pengawal kad – Biarkan permainan yang masih boleh dikembalikan (3.3.1) |
| `cw_desktop` | aktif | Pengawal kad – Mesej di PC ini (3.3.1) |
| `cw_phone` | aktif | Pengawal kad – Mesej di telefon (3.3.1) |
| `market_sell_enabled` | mati | Benarkan jualan (selalu dengan pratonton dan pertanyaan) (1.6.1) |
| `market_strategy` | lowest | Peraturan harga: `lowest` sama seperti tawaran termurah, `undercut` sedikit di bawah tawaran termurah, `median` median jualan terakhir, `higher` yang lebih tinggi daripada tawaran dan median (1.6.1) |
| `market_undercut` | 1 | Lebih murah sebesar (sen) (1.6.1) |
| `market_adjust_percent` | 0 | Naikkan atau turunkan harga (%) (1.6.1) |
| `market_min_price` | 0.05 | Harga terendah yang dibayar pembeli (1.6.1) |
| `market_review_above` | 2 | Di atas harga ini hanya satu demi satu (0 = mati) (1.6.1) |
| `market_keep_copies` | 1 | Jumlah setiap item yang ditinggalkan (1.6.1) |
| `market_keep_foil` | aktif | Jangan pernah jual kad foil (1.6.1) |
| `market_kinds` | card | “Syorkan” memilih: `card` Kad, `foil` Kad foil, `booster` Booster pack, `background` Latar belakang, `emoticon` Emotikon, `gems` Permata, `other` Lain (1.6.1) |
| `market_exclude` | "" | Jangan pernah jual item daripada permainan ini (AppID) (1.6.1) |
| `market_daily_items` | 50 | Paling banyak item per hari (0 = tanpa had) (1.6.1) |
| `market_daily_value` | 0 | Paling banyak nilai per hari (0 = tanpa had) (1.6.1) |
| `market_price_pause` | 4 | Jeda di antara harga (saat) (1.6.1) |
| `market_sell_pause` | 10 | Jeda di antara jualan (saat) (1.6.1) |
| `market_sell_block` | 0 | Rehat lebih lama selepas sekian item (0 = tidak pernah) (3.2.5) |
| `market_sell_rest` | 5 | Lama rehat itu (minit) (3.2.5) |
| `market_sell_waiting` | 0 | Tunggu selama sekian tawaran belum disahkan (0 = jangan semak) (3.2.5) |
| `market_sell_order` | `list` | Susunan jualan: `list` = seperti dalam senarai, `dear` = termahal dahulu, `cheap` = termurah dahulu, `game` = permainan demi permainan (3.2.5) |
| `market_backoff_minutes` | 5 | Tunggu selepas “terlalu banyak permintaan” (minit) (1.6.1) |
| `market_price_hours` | 12 | Guna sebuah harga selama (jam) (1.6.1) |
| `market_currency` | 3 | Mata wang selama Dompet belum diketahui (1.6.1) |
| `market_destroy_enabled` | mati | Benarkan permata, lencana, dan booster pack (tidak dapat dibatalkan) (1.6.1) |
| `market_orders_with_prices` | mati | “Ambil harga” juga bertanya tentang pesanan beli tertinggi (1.8.9) |
| `market_order_min_percent` | 70 | Jual ke pesanan beli hanya bermula daripada bahagian ini daripada tawaran termurah (%, 0 = selalu) (1.8.9) |
| `market_order_levels` | 1 | Berapa tahap harga pesanan beli yang digunakan (1.8.9) |
| `market_reprice_raise` | aktif | Harga baru juga boleh lebih tinggi (1.8.9) |
| `market_reprice_max_drop` | 50 | Jangan pernah menurunkan harga lebih daripada (%) (1.8.9) |
| `market_reprice_min_change` | 1 | Biarkan perubahan harga yang lebih kecil (sen) (1.8.9) |
| `market_reprice_min_days` | 0 | Hanya tawaran yang umurnya minimum sekian hari (1.8.9) |
| `market_booster_keep` | 0 | Booster pack setiap permainan yang tetap tertutup (1.8.9) |
| `market_booster_gems_keep` | 0 | Permata yang ditinggalkan (1.8.9) |
| `market_booster_untradable` | mati | Guna juga permata yang menghasilkan pack yang tidak dapat ditukar (1.8.9) |
| `market_booster_max` | 10 | Booster pack yang dibuat sekali jalan paling banyak (0 = tanpa had) (1.8.9) |
| `market_trade_bot` | aktif | Paparkan kad yang kurang di bot tukar (SteamCardExchange) (1.9.1) |
| `market_trade_filter` | semua | Senarai lencana memaparkan: `all` semua lencana, `some` hanya yang kadnya ada di bot tukar, `complete` hanya jika bot tukar mempunyai semua kad yang kurang (1.9.1) |
| `market_trade_max_missing` | 0 | Dengan filter ini: kad yang kurang paling banyak (0 = bebas) (1.9.1) |
| `market_trade_max_credits` | 0 | Dengan filter ini: kredit per kad paling banyak (0 = bebas) (1.9.1) |
| `market_trade_auto` | mati | Tanya bot tukar setiap kali lencana dimuatkan (1.9.1) |
| `market_trade_details` | aktif | “Kad yang kurang” juga membaca halaman bot tukar untuk permainan itu (1.9.1) |
| `market_trade_hours` | 6 | Guna stok bot tukar selama (jam) (1.9.1) |
| `inventory_filter` | {} | Filter (1.9.3) |
| `inventory_protect` | [] | Lindungi / lepaskan (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | “Jual semua” merangkumi (1.9.3) |
| `inventory_keep_copies` | 0 | Jumlah setiap item yang ditinggalkan (1.9.3) |
| `inventory_keep_foil` | mati | Jangan pernah jual kad foil (1.9.3) |
| `inventory_min_price` | 0.03 | Harga terendah yang dibayar pembeli (1.9.3) |
| `inventory_review_above` | 2.0 | Di atas harga ini hanya satu demi satu (0 = mati) (1.9.3) |
| `inventory_daily_items` | 0 | Paling banyak item per hari (0 = tanpa had) (1.9.3) |
| `inventory_daily_value` | 0.0 | Paling banyak nilai per hari (0 = tanpa had) (1.9.3) |
| `inventory_fresh_hours` | 6 | Sebelum jualan, tanyakan lagi harga yang lebih tua dari (jam) (1.9.3) |
| `inventory_autoload` | aktif | Muatkan inventori semasa halaman ini dibuka (1.9.3) |
| `inventory_autoprice` | mati | Ambil harga segera selepas dimuatkan (1.9.3) |
| `inventory_skip_games` | "" | Jangan muatkan inventori permainan ini (AppID) (1.9.3) |
| `inventory_load_pause` | 3.0 | Jeda di antara dua inventori (saat) (1.9.3) |
| `inventory_double` | market | Klik dua kali (1.9.3) |
| `inventory_columns` | name, permainan, kind, count, net, jumlah, state | Lajur (1.9.3) |
| `inventory_old_prices` | aktif | Tetap paparkan harga lama (kelabu) hingga ada yang baru (2.3.8) |
| `inventory_worth` | aktif | Catat sekali sehari berapa nilai inventori (2.3.8) |
| `inventory_history_auto` | mati | Muatkan sejarah harga bersama harganya (satu pertanyaan lagi per item) (2.3.8) |
| `inventory_update_days` | 1 | Item saya (isi dan harga) (2.4.4) |
| `inventory_history_hours` | 168 | Tanyakan sejarah harga lagi selepas (jam) (2.3.8) |
| `inventory_history_days` | 0 | Hari sejarah yang disimpan per item (0 = semuanya) (2.3.8) |
| `inventory_log_keep` | mati | Berapa lama disimpan (2.4.0) |
| `inventory_log_own_days` | 60 | Jumlah hari sendiri (entri yang lebih lama dipadam) (2.4.0) |
| `inventory_log_counts` | aktif | Catat jika jumlahnya berubah (2.4.0) |
| `inventory_log_prices` | aktif | Catat jika harganya berubah (2.4.0) |
| `inventory_log_step` | change | Berapa rapat harga diikuti (2.4.0) |
| `inventory_log_auto_hours` | 24 | Baca inventori secara automatik setiap … jam (0 = hanya apabila anda menekan Muatkan) (2.4.0) |
| `inventory_log_auto_prices` | mati | Tanyakan juga harganya ketika itu (satu pertanyaan per item) (2.4.0) |
| `inventory_log_items` | {} | Simpan item ini (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / automatik | alarm diskaun |
| `wp_scope` | `all` | Senarai hajat dan alarm diskaun – Beritahu saya tentang: `all` = semua permainan dalam senarai hajat / `own` = hanya permainan dengan harga hajatnya sendiri (3.3.3) |
| `wp_low` | `off` | Senarai hajat dan alarm diskaun – Semua permainan: juga pada harga terendah: `off` = tidak / `match` = jika tercapai / `new` = hanya jika lebih murah lagi (3.3.3) |
| `wp_ends` | 0 | Senarai hajat dan alarm diskaun – Ingatkan saya … jam sebelum tawaran berakhir (0 = tidak) [0–168] (3.3.3) |
| `wp_desktop` | aktif | Senarai hajat dan alarm diskaun – Mesej di PC ini (3.3.3) |
| `wp_phone` | aktif | Senarai hajat dan alarm diskaun – Mesej di telefon (3.3.3) |
| `savegame_dir` / `savegame_keep` | folder data / 10 | simpanan permainan |
| `asv_on` | mati | Sandarkan simpanan permainan secara automatik – Sandarkan selepas bermain (3.3.4) |
| `asv_keep` | 5 | Sandarkan simpanan permainan secara automatik – Sandaran automatik per permainan (0 = semua) [0–999] (3.3.4) |
| `asv_scope` | `all` | Sandarkan simpanan permainan secara automatik – Permainan yang mana: `all` = Semua yang saya main / `only` = Hanya yang dalam senarai / `except` = Semua kecuali yang dalam senarai (3.3.4) |
| `asv_games` | `[]` | Sandarkan simpanan permainan secara automatik – Senarai permainan (AppID) (3.3.4) |
| `asv_wait` | 20 | Sandarkan simpanan permainan secara automatik – Saat menunggu selepas permainan berakhir [5–600] (3.3.4) |
| `asv_start` | mati | Sandarkan simpanan permainan secara automatik – Sandarkan juga apabila sebuah permainan dimulakan (3.3.4) |
| `asv_every` | 0 | Sandarkan simpanan permainan secara automatik – Juga selama bermain, setiap … minit (0 = tidak) [0–240] (3.3.4) |
| `asv_min` | 0 | Sandarkan simpanan permainan secara automatik – Hanya selepas minimum … minit bermain [0–120] (3.3.4) |
| `asv_days` | 0 | Sandarkan simpanan permainan secara automatik – Padam sandaran automatik selepas … hari (0 = tidak pernah) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | Sandarkan simpanan permainan secara automatik – Langkau permainan dengan simpanan permainan di atas … MB [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | Sandarkan simpanan permainan secara automatik – Ruang untuk semua sandaran automatik bersama-sama dalam MB (0 = tanpa had) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | Sandarkan simpanan permainan secara automatik – Mesej tentang sandaran automatik: `trouble` = Hanya jika ada yang salah / `all` = Selepas setiap sandaran / `none` = Tidak pernah (3.3.4) |
| `asv_desktop` | aktif | Sandarkan simpanan permainan secara automatik – Mesej di PC ini (3.3.4) |
| `asv_phone` | aktif | Sandarkan simpanan permainan secara automatik – Mesej di telefon (3.3.4) |
| `lv_on` | mati | Tahap Steam – Semak tahap saya secara teratur (3.3.5) |
| `lv_hours` | 12 | Tahap Steam – Semak setiap (jam) [1–168] (3.3.5) |
| `lv_goal` | `next` | Tahap Steam – Sasaran: `next` = Tahap berikutnya / `ten` = Puluhan penuh berikutnya (pameran baru) / `own` = Tahap pilihan saya sendiri (3.3.5) |
| `lv_own` | 100 | Tahap Steam – Sasaran saya: tahap [1–5000] (3.3.5) |
| `lv_badge` | 5 | Tahap Steam – Buat lencana hingga tahap ini [1–5] (3.3.5) |
| `lv_foil` | mati | Tahap Steam – Juga lencana foil (mahal) (3.3.5) |
| `lv_skip_drops` | aktif | Tahap Steam – Langkau permainan yang masih menjatuhkan kad percuma (3.3.5) |
| `lv_step` | 0 | Tahap Steam – Paling banyak untuk satu tahap lencana (0 = tanpa had) [0–1000] (3.3.5) |
| `lv_budget` | 0 | Tahap Steam – Paling banyak seluruhnya (0 = tanpa had) [0–100000] (3.3.5) |
| `lv_sets` | 10 | Tahap Steam – Kira sekian set sekali gus [1–200] (3.3.5) |
| `lv_tell` | `up` | Tahap Steam – Beritahu saya: `up` = Di setiap tahap baru / `goal` = Hanya jika sasaran saya sendiri tercapai / `none` = Tidak pernah (3.3.5) |
| `lv_desktop` | aktif | Tahap Steam – Mesej di PC ini (3.3.5) |
| `lv_phone` | aktif | Tahap Steam – Mesej di telefon (3.3.5) |
| `sc_on` | mati | Semakan Steam – Semak Steam secara teratur (3.3.7) |
| `sc_tell` | `changed` | Semakan Steam – Beritahu saya tentang: `changed` = Hanya jika Steam mengubah sesuatu / `all` = Juga untuk daftar masuk tamat tempoh, kunci salah, atau gangguan / `none` = Tidak pernah (3.3.7) |
| `sc_hours` | 24 | Semakan Steam – Semak setiap (jam) [1–336] (3.3.7) |
| `sc_sure` | 2 | Semakan Steam – Laporkan baru selepas sekian semakan berturut-turut [1–5] (3.3.7) |
| `sc_well` | aktif | Semakan Steam – Beritahu juga jika sudah berfungsi lagi (3.3.7) |
| `sc_pause` | 1 | Semakan Steam – Jeda di antara dua pertanyaan (saat) [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Semakan Steam – Sebuah jawapan dianggap lambat bermula daripada (saat, 0 = tidak pernah) [0–60] (3.3.7) |
| `sc_probes` | `all` | Semakan Steam – Apa yang ditanya kepada Steam: `price` = Harga di gedung / `dlcs` = DLC sebuah permainan (3.4.9) / `details` = Butiran satu permainan / `page` = Halaman gedung sebuah permainan / `search` = Carian permainan percuma / `tags` = Nama tag / `rare` = Sejarang mana pencapaian / `sets` = Senarai pencapaian dengan set-nya / `news` = Berita sebuah permainan / `players` = Berapa orang yang memainkan sebuah permainan (3.5.2) / `mods` = Versi mod Workshop (3.5.9) / `servers` = Senarai pelayan Steam / `market` = Harga di pasaran / `library` = Permainan anda dan jam bermainnya / `counts` = Pencapaian anda per permainan / `trophies` = Sejarang mana pencapaian anda (3.4.3) / `level` = Tahap dan lencana anda / `profile` = Profil anda / `wishes` = Senarai hajat anda / `friends` = Senarai rakan anda / `owned` = Apa yang dimiliki akaun anda / `licences` = Lesen anda / `history` = Sejarah pembelian anda / `cloud` = Fail di Steam Cloud (3.5.3) / `badges` = Halaman lencana anda dengan kad yang berbaki / `inventory` = Inventori anda / `wallet` = Mata wang dan kos dompet anda / `listings` = Tawaran anda di pasaran / `boosters` = Halaman untuk membuat booster pack / `family` = Steam Family anda / `devices` = Peranti yang masuk ke Steam (3.3.7) |
| `sc_desktop` | aktif | Semakan Steam – Mesej di PC ini (3.3.7) |
| `sc_phone` | aktif | Semakan Steam – Mesej di telefon (3.3.7) |
| `ssg_on` | mati | Salin tangkapan skrin secara automatik – Salin tangkapan skrin baru secara automatik (3.3.8) |
| `ssg_dir` | `""` | Salin tangkapan skrin secara automatik – Folder untuk salinan. Kosong = “Steam-Screenshots” dalam folder gambar anda. Jika anda memilih folder yang disegerakkan cloud anda, contohnya Proton Pemacu atau OneDrive, gambarnya hingga di sana dengan sendirinya. (3.3.8) |
| `ssg_layout` | `game` | Salin tangkapan skrin secara automatik – Cara salinan disusun: `game` = Satu folder per permainan / `game_year` = Permainan, kemudian tahun / `year_game` = Tahun, kemudian permainan / `month` = Satu folder per bulan / `flat` = Semua di satu folder (3.3.8) |
| `ssg_scope` | `all` | Salin tangkapan skrin secara automatik – Permainan yang mana: `all` = Semua yang saya main / `only` = Hanya yang dalam senarai / `except` = Semua kecuali yang dalam senarai (3.3.8) |
| `ssg_games` | `[]` | Salin tangkapan skrin secara automatik – Senarai permainan (AppID) (3.3.8) |
| `ssg_play` | aktif | Salin tangkapan skrin secara automatik – Semak semasa saya berhenti memainkan permainan (3.3.8) |
| `ssg_wait` | 10 | Salin tangkapan skrin secara automatik – Saat menunggu selepas permainan berakhir [5–600] (3.3.8) |
| `ssg_every` | 60 | Salin tangkapan skrin secara automatik – Semak juga setiap … minit (0 = tidak) [0–1440] (3.3.8) |
| `ssg_start` | aktif | Salin tangkapan skrin secara automatik – Semak juga selepas program dimulakan (3.3.8) |
| `ssg_past` | aktif | Salin tangkapan skrin secara automatik – Salin juga gambar yang lebih lama (3.3.8) |
| `ssg_readable` | aktif | Salin tangkapan skrin secara automatik – Beri nama fail menurut permainan dan tarikh (3.3.8) |
| `ssg_hidden` | mati | Salin tangkapan skrin secara automatik – Salin juga gambar daripada permainan tersembunyi (3.3.8) |
| `ssg_accounts` | mati | Salin tangkapan skrin secara automatik – Gambar daripada semua akaun Steam di PC ini (3.3.8) |
| `ssg_free_mb` | 1000 | Salin tangkapan skrin secara automatik – Tinggalkan minimum … MB kosong di pemacu (0 = jangan semak) [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | Salin tangkapan skrin secara automatik – Mesej tentang tangkapan skrin yang disalin: `trouble` = Hanya jika ada yang salah / `all` = Setiap kali ada yang disalin / `none` = Tidak pernah (3.3.8) |
| `ssg_desktop` | aktif | Salin tangkapan skrin secara automatik – Mesej di PC ini (3.3.8) |
| `ssg_phone` | aktif | Salin tangkapan skrin secara automatik – Mesej di telefon (3.3.8) |
| `room_on` | mati | Kosongkan ruang di pemacu yang penuh – Pantau pemacu dan beritahu saya jika ada yang hampir penuh (3.4.0) |
| `room_mode` | `gb` | Kosongkan ruang di pemacu yang penuh – Sebuah pemacu dianggap hampir penuh: `gb` = di bawah sejumlah GB / `percent` = di bawah sebahagian daripada pemacu (3.4.0) |
| `room_gb` | 50 | Kosongkan ruang di pemacu yang penuh – Beritahu saya jika kosongnya di bawah … GB [1–100000] (3.4.0) |
| `room_percent` | 10 | Kosongkan ruang di pemacu yang penuh – Beritahu saya jika kosongnya di bawah … peratus [1–90] (3.4.0) |
| `room_goal` | 100 | Kosongkan ruang di pemacu yang penuh – Sekian GB perlu kosong pada akhirnya [1–100000]. Program hanya menandakan permainan sebanyak yang diperlukan untuk ini. Di pemacu kecil, program meminta paling banyak 90 peratus. (3.4.0) |
| `room_order` | `mix` | Kosongkan ruang di pemacu yang penuh – Syorkan dahulu: `mix` = Besar dan lama tidak dimainkan / `old` = Paling lama tidak dimainkan / `size` = Yang terbesar / `hours` = Yang jam sendirinya paling sedikit (3.4.0) |
| `room_real` | aktif | Kosongkan ruang di pemacu yang penuh – Kurangkan dahulu idle saya. Hanya pusingan yang dicatat program ini yang boleh dikurangi. Tanpa ini, permainan yang di-idle semalam dianggap dimainkan semalam. (3.4.0) |
| `room_rest` | 90 | Kosongkan ruang di pemacu yang penuh – Permainan yang sungguh dimainkan dalam … hari terakhir tetap tinggal (0 = tiada masalah) [0–3650] (3.4.0) |
| `room_fresh` | 14 | Kosongkan ruang di pemacu yang penuh – Permainan yang belum dicuba tetap ada selama … hari selepas dipasang atau dikemas kini [0–365] (3.4.0) |
| `room_hours` | 0 | Kosongkan ruang di pemacu yang penuh – Permainan dengan … jam sendiri atau lebih tetap tinggal (0 = tiada masalah) [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | Kosongkan ruang di pemacu yang penuh – Jangan syorkan permainan di bawah … MB [0–1000000] (3.4.0) |
| `room_leftovers` | aktif | Kosongkan ruang di pemacu yang penuh – Kira dahulu yang dilupakan Steam. Cache shader, fail Workshop, dan muat turun daripada permainan yang sudah tidak dipasang. Semuanya masuk ke recycle bin melalui “Baki”, jadi lebih sedikit permainan yang perlu pergi. (3.4.0) |
| `room_never` | `[]` | Kosongkan ruang di pemacu yang penuh – Jangan pernah syorkan permainan ini. AppID, diasingkan koma. Senarai dalam tetingkap dan aplikasi telefon mempunyai butang untuk ini. (3.4.0) |
| `room_skip` | `""` | Kosongkan ruang di pemacu yang penuh – Biarkan drive-drive ini. Contohnya D: atau /media/games, beberapa sekali gus diasingkan titik koma. (3.4.0) |
| `room_every` | 60 | Kosongkan ruang di pemacu yang penuh – Semak setiap … minit [5–1440] (3.4.0) |
| `room_again` | 7 | Kosongkan ruang di pemacu yang penuh – Ingatkan saya lagi selepas … hari (0 = hanya sekali) [0–365] (3.4.0) |
| `room_desktop` | aktif | Kosongkan ruang di pemacu yang penuh – Mesej di PC ini (3.4.0) |
| `room_phone` | aktif | Kosongkan ruang di pemacu yang penuh – Mesej di telefon (3.4.0) |
| `diary_on` | aktif | Buku harian bermain – Isi buku harian (3.4.1) |
| `diary_min` | 3 | Buku harian bermain – Sesi yang lebih pendek tidak dikira (minit) [0–120] (3.4.1) |
| `diary_gap` | 10 | Buku harian bermain – Jeda hingga … minit masih termasuk sesi yang sama [0–240]. Untuk mula semula atau ranap. Jedanya sendiri tidak dikira sebagai bermain. (3.4.1) |
| `diary_break` | 0 | Buku harian bermain – Ingatkan saya untuk rehat selepas … minit (0 = tidak pernah) [0–1440] (3.4.1) |
| `diary_limit` | 0 | Buku harian bermain – Beritahu saya jika saya sudah bermain … minit dalam satu hari (0 = tidak pernah) [0–1440] (3.4.1) |
| `diary_report` | `none` | Buku harian bermain – Hantar ringkasan: `none` = Tidak pernah / `week` = Setiap minggu, hari Isnin / `month` = Setiap bulan, tarikh satu (3.4.1) |
| `diary_max` | 24 | Buku harian bermain – Sesi yang lebih panjang tidak dikira (jam) [0–168]. Ada yang lupa menutup permainannya. 0 = setiap sesi dikira. (3.4.1) |
| `diary_day` | 0 | Buku harian bermain – Hari dimulakan pukul … [0–12]. Dengan 5, malam bermain hingga pukul empat masih milik malam sebelumnya. (3.4.1) |
| `diary_never` | `[]` | Buku harian bermain – Jangan masuk buku harian. AppID, diasingkan koma: contohnya program daripada Steam yang berjalan sepanjang hari. (3.4.1) |
| `diary_keep` | 0 | Buku harian bermain – Lupakan sesi selepas … hari [0–36500]. 0 = simpan untuk selamanya. Yang sudah dilupakan tidak dapat dikembalikan. (3.4.1) |
| `diary_break_again` | 30 | Buku harian bermain – … dan lagi setiap … minit (0 = hanya sekali) [0–1440] (3.4.1) |
| `diary_hour` | 9 | Buku harian bermain – Ringkasan tidak sebelum pukul … [0–23] (3.4.1) |
| `diary_desktop` | aktif | Buku harian bermain – Mesej di PC ini (3.4.1) |
| `diary_phone` | aktif | Buku harian bermain – Mesej di telefon (3.4.1) |
| `trophy_own` | mati | Almari trofi – Hanya permainan tanpa bantuan program ini. Melepasi setiap permainan yang pernah dijalankan atau diselesaikan oleh mod pencapaian, sejauh yang diingat program ini. (3.4.3) |
| `trophy_on` | mati | Almari trofi – Cari yang baru secara automatik (3.4.3) |
| `trophy_hours` | 24 | Almari trofi – Semak setiap … jam [1–336] (3.4.3) |
| `trophy_tell` | `none` | Almari trofi – Beritahu jika ada yang jarang ditemui datang: `none` = Tidak pernah / `own` = Hanya permainan tanpa bantuan program ini / `all` = Semua permainan (3.4.3) |
| `trophy_rare` | 5 | Almari trofi – Jarang ditemui untuk sebuah mesej: hingga … % pemain [0.1–50] (3.4.3) |
| `trophy_secret` | aktif | Almari trofi – Paparkan teks pencapaian tersembunyi (3.4.3) |
| `trophy_zero` | aktif | Almari trofi – Kira pencapaian di 0.0 %. Steam juga menulis 0.0 % jika sebuah pencapaian masih baru sekali atau angkanya rosak. (3.4.3) |
| `trophy_per_game` | 0 | Almari trofi – Paling banyak … daripada setiap permainan dalam senarai [0–50]. 0 = 50 yang paling jarang ditemui daripada setiap permainan. Jumlah keseluruhannya selalu mengira semuanya. (3.4.3) |
| `trophy_most` | 0 | Almari trofi – Langkau permainan dengan lebih daripada … pencapaian [0–10000]. 0 = tanpa had. Beberapa permainan berkongsi ribuan secara percuma. (3.4.3) |
| `trophy_skip` | `[]` | Almari trofi – Langkau permainan ini. AppID dengan koma di antaranya. Permainan ini tidak dikira dalam senarai mahupun di jumlah keseluruhannya. (3.4.3) |
| `trophy_days` | 30 | Almari trofi – Baca peratusannya lagi selepas … hari [1–365]. Di antara itu, hanya permainan dengan pencapaian baru yang ditanya. Untuk pustaka besar, ini menjimatkan banyak masa tunggu bagi Steam dan anda. (3.4.3) |
| `trophy_batch` | 50 | Almari trofi – Permainan per pertanyaan kepada Steam [5–100] (3.4.3) |
| `trophy_pause` | 1 | Almari trofi – Jeda di antara dua pertanyaan, saat [0.5–30] (3.4.3) |
| `trophy_desktop` | aktif | Almari trofi – Mesej di PC ini (3.4.3) |
| `trophy_phone` | aktif | Almari trofi – Mesej di telefon (3.4.3) |
| `pile_on` | aktif | Timbunan memalukan – Pantau timbunannya. Menyemak beberapa kali sehari dan mencatat sekali sehari setinggi apa timbunannya, untuk carta dan mesej. Untuk ini tiada yang ditanya kepada Steam. (3.4.4) |
| `pile_touch` | 15 | Timbunan memalukan – Sungguh dimainkan kurang daripada … minit = belum disentuh [0–600] (3.4.4) |
| `pile_rest` | 60 | Timbunan memalukan – Terbiar selepas … hari tidak dimainkan [1–3650] (3.4.4) |
| `pile_time` | `main` | Timbunan memalukan – Masa tamat mana yang dikira: `main` = Cerita (disyorkan) / `extra` = Cerita dengan tambahan / `full` = Semuanya (100 %). Jika masa itu tiada, digunakan masa lain yang paling dekat. Masa anda sendiri selalu menang. (3.4.4) |
| `pile_done` | 100 | Timbunan memalukan – Dianggap tamat mula … % daripada masa tamat [10–500]. Steam tidak memberitahu sama ada anda sudah melihat kredit penutup, jadi jam bermain yang perlu menjawabnya. Jika sebuah permainan salah, tetapkan secara manual dalam senarai. (3.4.4) |
| `pile_full` | aktif | Timbunan memalukan – Semua pencapaian = dikuasai. Hanya jika anda membukanya sendiri. Permainan yang pencapaiannya dibuka oleh program ini tidak dikira, begitu juga permainan yang tidak pernah anda mainkan. (3.4.4) |
| `pile_guess` | 0 | Timbunan memalukan – Permainan tanpa masa yang diketahui: anggap … jam (0 = biarkan terbuka) [0–1000]. Digunakan untuk baki masa dan untuk "tamat". Masa seperti itu ditandakan dengan ~. (3.4.4) |
| `pile_igdb` | aktif | Timbunan memalukan – Tanyakan masa yang kurang ke IGDB. Hanya dengan kunci IGDB percuma milik anda sendiri, sama dengan yang untuk masa tamat di pustaka. Tanpa itu hanya masa yang tersimpan dan masa anda sendiri yang dikira. (3.4.4) |
| `pile_going` | aktif | Timbunan memalukan – Permainan yang sedang saya main sekarang juga ada di timbunan (3.4.4) |
| `pile_free` | mati | Timbunan memalukan – Kira permainan percuma (3.4.4) |
| `pile_family` | mati | Timbunan memalukan – Kira permainan pinjaman daripada Steam Family (3.4.4) |
| `pile_never` | `[]` | Timbunan memalukan – Tidak masuk timbunan. AppID, diasingkan koma: contohnya penanda aras dan alat. (3.4.4) |
| `pile_order` | `near` | Timbunan memalukan – Apa yang ditamatkan berikutnya: `near` = Yang paling jauh dimainkan dahulu / `short` = Baki masa tersedikit dahulu / `old` = Yang paling lama menunggu dahulu / `long` = Baki masa terbanyak dahulu (3.4.4) |
| `pile_next_max` | 0 | Timbunan memalukan – Syorkan hanya permainan dengan baki paling banyak … jam (0 = bebas) [0–10000] (3.4.4) |
| `pile_pace` | 0 | Timbunan memalukan – Saya bermain … jam seminggu (0 = kira sendiri) [0–168]. Dikira daripada buku harian bermain anda, atau daripada dua minggu terakhir di Steam selama buku hariannya masih muda. Idle bukan bermain. (3.4.4) |
| `pile_pace_days` | 30 | Timbunan memalukan – Kira daripada … hari terakhir [7–365] (3.4.4) |
| `pile_cheer` | mati | Timbunan memalukan – Beritahu saya jika saya menamatkan sebuah permainan (3.4.4) |
| `pile_report` | `none` | Timbunan memalukan – Hantar ringkasan: `none` = Tidak pernah / `week` = Setiap minggu, hari Isnin / `month` = Setiap bulan, tarikh satu (3.4.4) |
| `pile_hour` | 9 | Timbunan memalukan – Ringkasan tidak sebelum pukul … [0–23] (3.4.4) |
| `pile_desktop` | aktif | Timbunan memalukan – Mesej di PC ini (3.4.4) |
| `pile_phone` | aktif | Timbunan memalukan – Mesej di telefon (3.4.4) |
| `gone_on` | aktif | Tidak dijual lagi – Pantau gedung secara automatik. Hanya dengan begitu diketahui pada hari apa sebuah permainan hilang. Perlu satu pertanyaan kepada Steam untuk setiap 200 permainan, tanpa kunci atau daftar masuk. (3.4.7) |
| `gone_tell` | `none` | Tidak dijual lagi – Hantar mesej: `none` = Tidak pernah / `gone` = Jika sebuah permainan hilang / `both` = Jika ada yang hilang atau kembali (3.4.7) |
| `gone_order` | `newest` | Tidak dijual lagi – Susunan senarai: `newest` = Yang terakhir hilang dahulu / `name` = Menurut nama / `hours` = Paling banyak dimainkan dahulu (3.4.7) |
| `gone_wishes` | mati | Tidak dijual lagi – Pantau juga senarai hajat saya. Yang hilang di sana sama sekali tidak dapat anda beli lagi daripada Steam. Permainan seperti itu ditandakan dengan hati dalam senarai. (3.4.7) |
| `gone_elsewhere` | aktif | Tidak dijual lagi – Semak sama ada masih dijual di negara lain. Bertanya tentang permainan yang hilang ke gedung AS (jika di AS, ke gedung Britain). Yang dijual di sana tersenarai sebagai "Tidak di negara anda". Negara anda sendiri adalah yang ditetapkan untuk senarai hajat. (3.4.7) |
| `gone_apps` / `gone_tools` | mati / mati | Tidak dijual lagi – Juga program / Juga alat (4.0.6) |
| `gone_demos` | mati | Tidak dijual lagi – Juga demo dan versi ujian. Yang seperti itu memang tidak pernah dijual tersendiri. Jika halaman gedungnya hilang, hanya namanya yang menunjukkan apa itu dahulu, contohnya "Playtest" atau "Demo". (4.0.6) |
| `gone_family` | mati | Tidak dijual lagi – Kira permainan pinjaman daripada Steam Family (3.4.7) |
| `gone_sure` | 12 | Tidak dijual lagi – Semak kedua kalinya selepas … jam sebelum dikira [0–72]. Gedung Steam sekali-sekala mempunyai hari yang buruk. 0 = semakan pertama terus dikira. (3.4.7) |
| `gone_hours` | 24 | Tidak dijual lagi – Semak setiap … jam [6–336] (3.4.7) |
| `gone_batch` | 200 | Tidak dijual lagi – Permainan per pertanyaan kepada Steam [20–200] (3.4.7) |
| `gone_pause` | 2 | Tidak dijual lagi – Jeda di antara dua pertanyaan, saat [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | Tidak dijual lagi – Langkau permainan ini. AppID dengan koma di antaranya. Permainan ini tidak dikira dalam senarai mahupun di jumlah keseluruhannya. (3.4.7) |
| `gone_desktop` | aktif | Tidak dijual lagi – Mesej di PC ini (3.4.7) |
| `gone_phone` | aktif | Tidak dijual lagi – Mesej di telefon (3.4.7) |
| `addon_on` | aktif | DLC permainan anda – Kemas kini harga secara automatik. Satu pertanyaan kepada Steam untuk setiap 200 permainan dan setiap 200 DLC, tanpa kunci atau daftar masuk. (3.4.9) |
| `addon_tell` | `none` | DLC permainan anda – Hantar mesej: `none` = Tidak pernah / `sale` = Semasa DLC yang kurang sedang diskaun / `new` = Apabila ada DLC baru / `both` = Kedua-duanya (3.4.9) |
| `addon_cut` | 50 | DLC permainan anda – Bermula daripada diskaun ini dalam % [1–100] (3.4.9) |
| `addon_max` | 0 | DLC permainan anda – Hanya hingga harga ini (0 = bebas) [0–1000]. Dalam mata wang gedung anda. Hanya berlaku untuk mesej, senarainya selalu memaparkan semuanya. (3.4.9) |
| `addon_order` | `cut` | DLC permainan anda – Susunan senarai: `cut` = Diskaun terbesar dahulu / `price` = Termurah dahulu / `name` = Menurut nama / `game` = Menurut permainan / `newest` = Keluaran terbaru dahulu (3.4.9) |
| `addon_games_order` | `near` | DLC permainan anda – Susunan permainan: `near` = Paling sedikit kurangnya dahulu / `cost` = Paling murah dilengkapi dahulu / `name` = Menurut nama / `hours` = Paling banyak dimainkan dahulu (3.4.9) |
| `addon_music` | aktif | DLC permainan anda – Kira soundtrack (3.4.9) |
| `addon_soon` | mati | DLC permainan anda – Paparkan juga DLC yang baru diumumkan (3.4.9) |
| `addon_off` | mati | DLC permainan anda – Paparkan DLC yang tidak dapat dibeli. DLC ini tidak pernah dikira sebagai kurang, kerana tiada yang boleh melengkapi sebuah permainan dengan cara itu. (3.4.9) |
| `addon_family` | mati | DLC permainan anda – Kira permainan pinjaman daripada Steam Family (3.4.9) |
| `addon_played` | 0 | DLC permainan anda – Hanya permainan dengan minimum … jam [0–10000] (3.4.9) |
| `addon_hours` | 24 | DLC permainan anda – Semak setiap … jam [6–336] (3.4.9) |
| `addon_days` | 7 | DLC permainan anda – Cari DLC baru setiap … hari [1–90] (3.4.9) |
| `addon_batch` | 200 | DLC permainan anda – Permainan per pertanyaan kepada Steam [20–200] (3.4.9) |
| `addon_pause` | 2 | DLC permainan anda – Jeda di antara dua pertanyaan, saat [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | DLC permainan anda – Langkau permainan ini. AppID permainan atau DLC satuan, dengan koma di antaranya. Semuanya tidak dikira dalam senarai mahupun di jumlah keseluruhannya. (3.4.9) |
| `addon_desktop` | aktif | DLC permainan anda – Mesej di PC ini (3.4.9) |
| `addon_phone` | aktif | DLC permainan anda – Mesej di telefon (3.4.9) |
| `lo_on` | aktif | Pilihan pelancaran – Semak secara automatik. Membaca satu fail di PC ini. Tiada yang ditanya kepada Steam. (3.5.0) |
| `lo_auto` | aktif | Pilihan pelancaran – Tulis perubahan sebaik sahaja Steam ditutup. Mati: perubahannya menunggu hingga anda menekan “Tulis sekarang”. Steam tidak pernah ditutup untuk ini. (3.5.0) |
| `lo_notice` | aktif | Pilihan pelancaran – Catat apa yang diubah di luar program ini. Tanpa ini, yang sudah dilupakan Steam tidak dapat dikembalikan. (3.5.0) |
| `lo_order` | `name` | Pilihan pelancaran – Susunan senarai: `name` = Menurut nama / `hours` = Paling banyak dimainkan dahulu / `changed` = Yang terakhir diubah dahulu (3.5.0) |
| `lo_minutes` | 60 | Pilihan pelancaran – Semak setiap … minit [5–1440] (3.5.0) |
| `lo_wait` | 10 | Pilihan pelancaran – Tunggu … saat selepas Steam ditutup [0–120] (3.5.0) |
| `lo_hints` | aktif | Pilihan pelancaran – Tunjukkan yang kelihatan seperti salah taip. Tanda petik yang tidak ditutup, sebuah kata dua kali, %command% yang hilang. Hanya petunjuk: apa yang difahami sebuah permainan, hanya permainan itu yang tahu. (3.5.0) |
| `lo_tools` | mati | Pilihan pelancaran – Juga yang tiada di pustaka anda. Permainan yang dikembalikan dan alat sering meninggalkan pilihan pelancarannya. Di sini Steam hanya menyebut nombornya. (3.5.0) |
| `lo_keep` | 365 | Pilihan pelancaran – Simpan perubahan selama … hari (0 = selamanya) [0–3650] (3.5.0) |
| `lo_backups` | 10 | Pilihan pelancaran – Salinan fail Steam [1–50]. Satu dibuat sebelum setiap penulisan. Yang paling lama dibuang jika jumlahnya lebih banyak. (3.5.0) |
| `lo_desktop` | aktif | Pilihan pelancaran – Mesej di PC ini (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | Pilihan pelancaran – Simpan sebagai templat (3.5.0) |
| `players_on` | aktif | Jumlah pemain – Semak secara automatik. Steam menjawab untuk satu permainan per pertanyaan. Kerana itu pustaka besar ditanya sedikit demi sedikit sepanjang hari, tanpa kunci atau daftar masuk. (3.5.2) |
| `players_hours` | 24 | Jumlah pemain – Semak setiap … jam [3–336] (3.5.2) |
| `players_tell` | `none` | Jumlah pemain – Hantar mesej: `none` = Tidak pernah / `wake` = Apabila sebuah permainan terjaga / `fall` = Apabila sebuah permainan mula tertidur / `both` = Kedua-duanya (3.5.2) |
| `players_order` | `most` | Jumlah pemain – Susunan senarai: `most` = Pemain terbanyak dahulu / `least` = Pemain paling sedikit dahulu / `change` = Beza terbesar dahulu / `name` = Menurut nama / `hours` = Paling banyak dimainkan dahulu (3.5.2) |
| `players_tiny` | 20 | Jumlah pemain – Hampir tiada orang: kurang daripada … pemain [2–1000] (3.5.2) |
| `players_big` | 10000 | Jumlah pemain – Sibuk: mula … pemain [100–1000000] (3.5.2) |
| `players_rise` | 200 | Jumlah pemain – Terjaga: minimum … % lebih banyak daripada biasanya [20–5000] (3.5.2) |
| `players_fall` | 70 | Jumlah pemain – Mula tertidur: minimum … % lebih sedikit daripada biasanya [20–95] (3.5.2) |
| `players_least` | 50 | Jumlah pemain – … dan minimum sekian pemain [1–100000]. Jika tidak, dari satu pemain ke empat sudah jadi serbuan 300 %. (3.5.2) |
| `players_days` | 14 | Jumlah pemain – “Biasanya” adalah nilai tengah daripada … hari terakhir [3–60]. Program memerlukan tiga hari datanya sendiri sebelum boleh mengatakan apa yang biasa untuk sebuah permainan. (3.5.2) |
| `players_sure` | 3 | Jumlah pemain – Baru dikira jika masih begitu selepas … jam [0–72]. Pukul empat pagi semua permainan sepi. 0 = semakan pertama terus dikira. (3.5.2) |
| `players_played` | mati | Jumlah pemain – Hanya permainan yang pernah saya main (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | mati / mati / mati | Jumlah pemain – Juga program / Juga alat / Juga demo (4.0.6) |
| `players_family` | aktif | Jumlah pemain – Kira permainan pinjaman daripada Steam Family (3.5.2) |
| `players_skip` | `[]` | Jumlah pemain – Langkau permainan ini. AppID dengan koma di antaranya. Permainan ini tidak dikira dalam senarai mahupun di jumlah keseluruhannya. (3.5.2) |
| `players_batch` | 200 | Jumlah pemain – Permainan per semakan [20–2000]. Semakan automatik bertanya tentang sekian permainan, yang berikutnya menyusul 15 minit kemudian. Butangnya bertanya tentang semuanya. (3.5.2) |
| `players_pause` | 1.5 | Jumlah pemain – Jeda di antara dua pertanyaan, saat [0.5–30] (3.5.2) |
| `players_keep` | 60 | Jumlah pemain – Simpan angka setiap hari selama … hari [7–365] (3.5.2) |
| `players_desktop` | aktif | Jumlah pemain – Mesej di PC ini (3.5.2) |
| `players_phone` | aktif | Jumlah pemain – Mesej di telefon (3.5.2) |
| `cl_on` | aktif | Simpanan permainan di Steam Cloud – Jaga senarai tetap terbaru. Memerlukan daftar masuk web daripada Free Packages dan satu pertanyaan kepada Steam setiap kali. (3.5.3) |
| `cl_days` | 3 | Simpanan permainan di Steam Cloud – Semak setiap … hari [1–90] (3.5.3) |
| `cl_copy` | mati | Simpanan permainan di Steam Cloud – Salin fail baru dan yang berubah secara automatik. Pertama kali ini boleh agak lama: setiap permainan perlu satu pertanyaan, setiap fail satu muat turun. (3.5.3) |
| `cl_dir` | `""` | Simpanan permainan di Steam Cloud – Folder untuk salinan. Kosong = “Steam-Cloud” dalam folder dokumen anda. Setiap permainan mendapat foldernya sendiri. (3.5.3) |
| `cl_scope` | `all` | Simpanan permainan di Steam Cloud – Permainan yang mana: `all` = Semua yang mempunyai fail di awan / `only` = Hanya yang dalam senarai / `except` = Semua kecuali yang dalam senarai / `absent` = Hanya permainan yang tidak dipasang di PC ini (3.5.3) |
| `cl_games` | `[]` | Simpanan permainan di Steam Cloud – Senarai permainan (AppID). Angka dengan koma, contohnya 620, 440. AppID ada di alamat halaman gedung. (3.5.3) |
| `cl_hidden` | mati | Simpanan permainan di Steam Cloud – Salin juga fail daripada permainan tersembunyi. Namanya kemudian tertera pada sebuah folder dan boleh dilihat semua orang. (3.5.3) |
| `cl_keep` | 3 | Simpanan permainan di Steam Cloud – Jumlah versi lama yang disimpan per fail [0–50]. Letaknya dalam folder “_old” milik permainan itu. 0 = versi baru menggantikan yang lama. (3.5.3) |
| `cl_recheck` | 14 | Simpanan permainan di Steam Cloud – Semak setiap permainan lagi selepas … hari [1–365]. Senarai Steam hanya memaparkan jumlah dan saiz yang dibulatkan. Fail yang berubah tanpa membesar dijumpai dengan cara ini. (3.5.3) |
| `cl_file_mb` | 500 | Simpanan permainan di Steam Cloud – Langkau fail yang lebih besar daripada … MB [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Simpanan permainan di Steam Cloud – Tinggalkan minimum … MB kosong di pemacu (0 = jangan semak) [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Simpanan permainan di Steam Cloud – Jeda di antara dua pertanyaan, saat [0.5–30] (3.5.3) |
| `cl_order` | `size` | Simpanan permainan di Steam Cloud – Susunan senarai: `size` = Terbesar dahulu / `name` = Menurut nama / `files` = Fail terbanyak dahulu / `copied` = Yang terakhir disalin dahulu (3.5.3) |
| `cl_tell` | `trouble` | Simpanan permainan di Steam Cloud – Pemberitahuan tentang fail yang disalin: `trouble` = Hanya jika ada yang salah / `all` = Setiap kali ada yang disalin / `none` = Tidak pernah (3.5.3) |
| `cl_desktop` | aktif | Simpanan permainan di Steam Cloud – Mesej di PC ini (3.5.3) |
| `cl_phone` | aktif | Simpanan permainan di Steam Cloud – Mesej di telefon (3.5.3) |
| `jot_tell` | `none` | Catatan permainan – Ingatkan saya: `none` = Tidak pernah / `start` = Apabila permainan dimulakan / `stop` = Apabila permainan berakhir / `both` = Kedua-duanya. Apabila permainan dimulakan, catatannya muncul; semasa berakhir, anda ditanya hingga di mana anda berhenti. Permainan yang di-idle program ini tidak dikira. (3.5.5) |
| `jot_scale` | `stars` | Catatan permainan – Nilai sebagai: `stars` = Lima bintang, dengan setengah / `ten` = 1 hingga 10 / `hundred` = 1 hingga 100 (3.5.5) |
| `jot_order` | `changed` | Catatan permainan – Susunan senarai: `changed` = Terakhir diubah dahulu / `name` = Menurut nama / `rating` = Nilai terbaik dahulu / `hours` = Paling banyak dimainkan dahulu (3.5.5) |
| `jot_pinned` | mati | Catatan permainan – Ingatkan hanya tentang permainan yang disemat (3.5.5) |
| `jot_known` | mati | Catatan permainan – Semasa berakhir, tanya hanya jika permainan itu sudah mempunyai catatan (3.5.5) |
| `jot_after` | 10 | Catatan permainan – Tanya hanya selepas sekian minit bermain [0–600] (3.5.5) |
| `jot_again` | 60 | Catatan permainan – Paparkan catatan yang sama lagi paling cepat selepas … minit [0–1440] (3.5.5) |
| `jot_show` | 300 | Catatan permainan – Jumlah aksara catatan dalam mesej [20–1000] (3.5.5) |
| `jot_never` | `[]` | Catatan permainan – Jangan pernah ingatkan tentang permainan ini (AppID dengan koma di antaranya) (3.5.5) |
| `jot_desktop` | aktif | Catatan permainan – Mesej di PC ini (3.5.5) |
| `jot_phone` | mati | Catatan permainan – Mesej di telefon. Mesejnya menyebut nama permainan dan bahawa ada catatan. Apa yang anda tulis tiada di dalamnya. (3.5.5) |
| `shops_on` | mati | Permainan daripada gedung lain – Baca senarainya secara automatik. Hanya diperlukan untuk mesej. Tanpa ini, failnya dibaca apabila anda membuka halamannya. (3.5.6) |
| `shops_hours` | 24 | Permainan daripada gedung lain – Semak setiap … jam [1–336] (3.5.6) |
| `shops_tell` | `none` | Permainan daripada gedung lain – Hantar mesej: `none` = Tidak pernah / `double` = Jika saya mempunyai permainan dua kali / `wish` = Jika hajat saya sudah saya miliki di tempat lain / `both` = Kedua-duanya (3.5.6) |
| `shops_order` | `name` | Permainan daripada gedung lain – Susunan senarai: `name` = Menurut nama / `shop` = Menurut gedung / `hours` = Paling banyak dimainkan dahulu (3.5.6) |
| `shops_epic` | aktif | Permainan daripada gedung lain – Epic Games Launcher. Mengenali permainan yang dipasang, dan biasanya juga baki pustaka Epic anda. (3.5.6) |
| `shops_galaxy` | aktif | Permainan daripada gedung lain – GOG Galaxy (3.5.6) |
| `shops_linked` | aktif | Permainan daripada gedung lain – Juga yang dipautkan ke GOG Galaxy. Jika anda memautkan Epic, Xbox, Ubisoft, atau yang lain di Galaxy, permainannya ikut tersenarai. Steam dilangkau. (3.5.6) |
| `shops_heroic` | aktif | Permainan daripada gedung lain – Heroic Games Launcher. Mengenali Epic, GOG, dan Amazon, juga di Linux dan Mac. (3.5.6) |
| `shops_amazon` | aktif | Permainan daripada gedung lain – Amazon Games (3.5.6) |
| `shops_loose` | aktif | Permainan daripada gedung lain – Abaikan edisi semasa membandingkan. "Ultimate Edition" atau "GOTY" di belakang nama tidak dikira. Keserasian seperti itu ditandakan dengan "mungkin". Remaster tetap menjadi permainan tersendiri. (3.5.6) |
| `shops_family` | mati | Permainan daripada gedung lain – Kira permainan pinjaman daripada Steam Family (3.5.6) |
| `shops_wishes` | aktif | Permainan daripada gedung lain – Bandingkan dengan senarai hajat Steam saya. Menggunakan senarai hajat seperti yang terakhir dibaca program ini, jadi Steam tidak ditanya untuk ini. (3.5.6) |
| `shops_apart` | `[]` | Permainan daripada gedung lain – Jangan pernah bandingkan permainan ini. Nama dengan koma di antaranya, untuk permainan yang hanya kebetulan bernama sama. Klik kanan dalam senarai melakukan perkara yang sama. (3.5.6) |
| `shops_desktop` | aktif | Permainan daripada gedung lain – Mesej di PC ini (3.5.6) |
| `shops_phone` | aktif | Permainan daripada gedung lain – Mesej di telefon (3.5.6) |
| `comp_on` | aktif | Program untuk permainan anda – Mula dan tutup program secara automatik. Mati: tiada lagi yang dimulakan. Yang sedang terbuka tetap ditutup selepas permainan. (3.5.8) |
| `comp_linger` | 15 | Program untuk permainan anda – Tunggu selepas permainan (saat) [0–600]. Permainan yang ranap atau dimulakan lagi dalam masa ini tidak menutup programnya. (3.5.8) |
| `comp_grace` | 10 | Program untuk permainan anda – Masa untuk menutup (saat) [1–120]. Selepas itu dianggap tidak tertutup. Dengan paksa hanya jika anda memilihnya untuk program itu. (3.5.8) |
| `comp_keep` | 100 | Program untuk permainan anda – Entri dalam sejarah (0 = tiada) [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | Program untuk permainan anda – Hantar mesej: `none` = Tidak pernah / `trouble` = Hanya jika ada yang salah / `all` = Setiap mula dan setiap akhir (3.5.8) |
| `comp_never` | `[]` | Program untuk permainan anda – Permainan yang tidak pernah memulakan program (AppID dengan koma di antaranya) (3.5.8) |
| `comp_desktop` | aktif | Program untuk permainan anda – Mesej di PC ini (3.5.8) |
| `comp_phone` | mati | Program untuk permainan anda – Mesej di telefon (3.5.8) |
| `mods_on` | aktif | Mod Workshop – Pantau mod saya. Satu pertanyaan kepada Steam per 100 mod, tanpa kunci dan tanpa daftar masuk. (3.5.9) |
| `mods_hours` | 12 | Mod Workshop – Semak setiap … jam [1–336] (3.5.9) |
| `mods_fresh` | 14 | Mod Workshop – Dianggap baru dikemas kini selama … hari [1–365] (3.5.9) |
| `mods_sure` | 6 | Mod Workshop – Laporkan mod yang hilang baru selepas … jam [0–72]. Sehingga itu, semakan kedua perlu mengatakan perkara yang sama. Sebahagian pembuat hanya menyembunyikan mod sebentar selama mengerjakannya. (3.5.9) |
| `mods_skip` | `[]` | Mod Workshop – Langkau mod daripada permainan ini. Angka dengan koma, contohnya 620, 440. AppID ada di alamat halaman gedung. (3.5.9) |
| `mods_copy` | mati | Mod Workshop – Salin mod baru dan mod yang berubah secara automatik. Memerlukan ruang sebanyak mod-mod itu sendiri sekali lagi. Senarainya memaparkan berapa banyak itu. (3.5.9) |
| `mods_dir` | `` | Mod Workshop – Folder untuk salinan. Kosong = “Steam-Workshop” dalam folder dokumen anda. Di dalamnya ada folder untuk setiap permainan, dan di dalam folder itu satu untuk setiap mod. (3.5.9) |
| `mods_scope` | `all` | Mod Workshop – Salin mod daripada permainan yang mana: `all` = Semua permainan yang mempunyai mod / `only` = Hanya yang dalam senarai / `except` = Semua kecuali yang dalam senarai (3.5.9) |
| `mods_games` | `[]` | Mod Workshop – Senarai permainan (AppID). Angka dengan koma, contohnya 620, 440. AppID ada di alamat halaman gedung. (3.5.9) |
| `mods_gone_only` | mati | Mod Workshop – Hanya salin mod yang sudah hilang. Menjimatkan banyak ruang, tetapi Steam boleh lebih cepat dan memadam failnya sebelum program menyedarinya. (3.5.9) |
| `mods_hidden` | mati | Mod Workshop – Salin juga mod daripada permainan tersembunyi. Namanya kemudian tertera pada sebuah folder dan boleh dilihat semua orang. (3.5.9) |
| `mods_keep` | 1 | Mod Workshop – Jumlah versi lama setiap mod yang disimpan [0–20]. Letaknya dalam folder “_old” milik permainan itu: jalan kembali jika sebuah kemas kini merosakkan simpanan permainan anda. 0 = versi baru menggantikan yang lama. (3.5.9) |
| `mods_item_mb` | 5000 | Mod Workshop – Langkau mod yang lebih besar daripada … MB [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | Mod Workshop – Tinggalkan minimum … MB kosong di pemacu (0 = jangan semak) [0–1000000] (3.5.9) |
| `mods_order` | `state` | Mod Workshop – Susunan senarai: `state` = Yang perlu perhatian dahulu / `changed` = Yang terakhir diubah dahulu / `name` = Menurut nama / `game` = Menurut permainan / `size` = Terbesar dahulu (3.5.9) |
| `mods_tell` | `none` | Mod Workshop – Mesej tentang mod: `none` = Tidak pernah / `gone` = Hanya jika ada yang hilang / `update` = Hanya tentang kemas kini / `both` = Tentang kedua-duanya (3.5.9) |
| `mods_desktop` | aktif | Mod Workshop – Mesej di PC ini (3.5.9) |
| `mods_phone` | aktif | Mod Workshop – Mesej di telefon (3.5.9) |
| `dl_on` | aktif | Muat turun Steam – Pantau muat turun Steam. Membaca apa yang memang sudah ditulis Steam di PC ini, dan menyimpan senarai yang sudah selesai. Untuk ini tiada yang ditanya kepada Steam secara dalam talian. (3.4.6) |
| `dl_yield` | mati | Muat turun Steam – Idle memberi jalan untuk muat turun. Hanya jika Steam menahan muat turun kerana ada yang di-idle. Masa bermain, pencapaian, dan kad dagangan dijeda hingga semuanya dimuatkan, kemudian disambung sendiri. Jika anda membenarkan muat turun selama bermain di Steam, ini tidak diperlukan. (3.4.6) |
| `dl_power` | `wait` | Muat turun Steam – Muat turun dan tidurnya PC: `off` = Tiada hubungannya / `wait` = PC tetap menyala hingga semuanya dimuatkan (disyorkan) / `alone` = … dan muat turun sahaja sudah boleh mematikannya selepas itu. Apa yang berlaku pada akhirnya anda tentukan di “Tidur PC”; selama belum ada yang dipilih di sana, PC hanya tetap menyala. Muat turun yang anda jeda atau yang dijadualkan Steam untuk nanti tidak dikira. (3.4.6) |
| `dl_tell` | `none` | Muat turun Steam – Beritahu saya jika ada yang selesai: `none` = Tidak pernah / `each` = Setiap permainan / `all` = Sekali, jika semuanya sudah ada (3.4.6) |
| `dl_held` | mati | Muat turun Steam – Beritahu saya jika Steam menahan muat turun (3.4.6) |
| `dl_unit` | `bytes` | Muat turun Steam – Paparkan kelajuan dalam: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Muat turun Steam – Bertindak jika tertahan selama … minit [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Muat turun Steam – Beri jalan paling lama … minit [5–1440]. Selepas itu idle diteruskan, dan baru memberi jalan lagi untuk muat turun lain. Jika tiada yang dimuat turun walaupun sudah diberi jalan, idle diteruskan selepas 15 minit. (3.4.6) |
| `dl_yield_from` | 0 | Muat turun Steam – Beri jalan hanya mulai pukul … [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Muat turun Steam – … hingga pukul … [0–23]. Jam yang sama dua kali bermaksud sepanjang hari. (3.4.6) |
| `dl_every` | 15 | Muat turun Steam – Selama ada yang belum selesai: semak setiap … saat [5–600] (3.4.6) |
| `dl_calm` | 60 | Muat turun Steam – Selain itu: semak setiap … saat [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Muat turun Steam – Beritahu saya hanya mula … MB [0–1000000] (3.4.6) |
| `dl_tools` | mati | Muat turun Steam – Kira juga alat Steam sendiri (Proton, redistributable) (3.4.6) |
| `dl_never` | `[]` | Muat turun Steam – Abaikan permainan ini. AppID, diasingkan koma. Tidak dipaparkan dan tidak dilaporkan, dan idle tidak memberi jalan untuknya. (3.4.6) |
| `dl_keep` | 365 | Muat turun Steam – Simpan senarai selama … hari (0 = selamanya) [0–3650] (3.4.6) |
| `dl_desktop` | aktif | Muat turun Steam – Mesej di PC ini (3.4.6) |
| `dl_phone` | aktif | Muat turun Steam – Mesej di telefon (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | simpanan permainan (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | Cari juga simpanan mereka (disyorkan) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | Permainan yang anda tambah sendiri ke Steam (2.5.5) |
| `savegame_nonsteam_hidden` | true | Juga yang disembunyikan di Steam (2.5.5) |
| `savegame_nonsteam_unknown` | true | Paparkan walaupun tempat simpanan tidak diketahui (2.5.5) |
| `savegame_nonsteam_match` | folder | Cari dalam pangkalan data (2.5.5) |
| `savegame_nonsteam_steam_places` | false | Semak juga tempat yang hanya untuk versi Steam (2.5.5) |
| `savegame_nonsteam_folders` | [] | Folder dengan permainan lain (diasingkan ;) (2.5.5) |
| `savegame_own_games` | [] | Permainan sendiri (2.5.5) |
| `savegame_registry_machine` | true | Juga kunci untuk semua pengguna PC (memulihkannya perlu hak pentadbir) (2.5.5) |
| `savegame_registry_mode` | merge | Semasa memulihkan (2.5.5) |
| `savegame_registry_max_kb` | 10240 | Brek keselamatan – paling banyak KB per permainan (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | editor simpanan permainan (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, sunting | 💾 Simpanan permainan (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Simpanan permainan dalam teks biasa, menu cheat, dan mod (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | mengemaskan koleksi |
| `collections_auto_rules` | [] | peraturan automatik buatan sendiri untuk koleksi (1.5.3) |
| `collections_min_size` | 2 | koleksi terkecil daripada peraturan lalai (1.5.3) |
| `store_search_facts_limit` | 200 | jumlah permainan yang ditanya per klik pada “Muatkan masa tamat dan ProtonDB” di carian gedung (1.9.0) |
| `proton_cache_days` | 30 | hari hingga ProtonDB ditanya lagi untuk sebuah permainan (1.9.0) |
| `proton_pause_ms` | 300 | jeda di antara dua pertanyaan ke ProtonDB dalam milisaat (1.9.0) |
| `bundles_auto` | aktif | Kemas kini automatik jika senarainya terlalu lama (2.1.1) |
| `bundles_cache_hours` | 24 | Terlalu lama selepas (jam) (2.1.1) |
| `bundles_full_days` | 14 | Layari lagi semua nombor selepas (hari) (2.1.1) |
| `bundles_pause_ms` | 500 | Jeda antara pertanyaan (ms) (2.1.1) |
| `bundles_limit` | 5000 | Baris yang dipaparkan paling banyak (0 = semua, disyorkan 5000) (2.1.1) |
| `bundles_double` | store | Klik dua kali (2.1.1) |
| `cart_max_items` | 50 | Paling banyak per klik (2.1.1) |
| `cart_batch` | 10 | Dihantar bersama (2.1.1) |
| `cart_pause_ms` | 1000 | Jeda di antara dua kiriman (ms) (2.1.1) |
| `cart_confirm` | aktif | Paparkan dahulu senarai dengan harga hari ini (2.1.1) |
| `cart_warn_total` | 50 | Tanya sekali lagi di atas (€, 0 = tidak pernah) (2.1.1) |
| `cart_unmark` | aktif | Nyahtanda selepas itu (2.1.1) |
| `cart_open` | pelayar | Selepas itu (2.1.1) |
| `pkgs_on` | mati | Simpan seluruh katalog pakej dalam cache (2.1.9) |
| `pkgs_scope` | hidden | Sebanyak mana (2.1.9) |
| `pkgs_stream` | aktif | Segar semula pakej yang berubah daripada senarai perubahan Steam (2.1.9) |
| `pkgs_minutes` | 5 | Lihat senarai perubahan setiap (minit) (2.1.9) |
| `pkgs_full_days` | 30 | Layari semuanya lagi selepas (hari) (2.1.9) |
| `pkgs_recent` | 100000 | Nombor pakej terbaru dalam pusingan pendek (2.1.9) |
| `pkgs_pause_ms` | 500 | Jeda antara pertanyaan (ms) (2.1.9) |
| `pkgs_single` | mati | Paparkan juga pakej mengandungi satu permainan di carian pack (2.1.9) |
| `mkt_on` | mati | Simpan seluruh pasaran Steam dalam cache (2.3.8) |
| `mkt_scope` | semua | Apa yang dimuatkan (2.3.8) |
| `mkt_auto` | aktif | Kemas kini automatik (2.3.8) |
| `mkt_days` | 7 | Kemas kini setiap (hari) (2.3.8) |
| `mkt_pause` | 5 | Jeda di antara dua pertanyaan (saat) (2.3.8) |
| `mkt_rest_minutes` | 5 | Rehat selepas "terlalu banyak permintaan" (minit, berlipat dua setiap kali) (2.3.8) |
| `mkt_only` | "" | Hanya permainan ini (AppID) (2.3.8) |
| `mkt_skip` | "" | Langkau permainan ini (AppID) (2.3.8) |
| `mkt_points` | 60 | Harga terdahulu yang disimpan per item (2.3.8) |
| `mkt_results` | 1000 | Hasil terbanyak yang dipaparkan carian (2.3.8) |
| `mkt_convert` | aktif | Penukaran harga ke mata wang saya (2.3.8) |
| `mh_on` | mati | Muatkan sejarah harga setiap item (2.4.4) |
| `mh_scope` | semua | Apa yang dimuatkan (2.4.4) |
| `mh_own_first` | aktif | Item saya sendiri sebelum yang lain (2.4.4) |
| `mh_order` | offers | Yang didahulukan (2.4.4) |
| `mh_days` | 0 | Tanyakan sejarah lagi ke Steam (2.4.4) |
| `mh_keep_days` | 0 | Berapa banyak sejarah yang disimpan (2.4.4) |
| `mh_min_offers` | 0 | Hanya item dengan minimum sekian tawaran (2.4.4) |
| `mh_min_price` | 0.0 | Hanya item mulai harga ini (dolar AS) (2.4.4) |
| `mh_only` | "" | Hanya permainan ini (AppID) (2.4.4) |
| `mh_skip` | "" | Langkau permainan ini (AppID) (2.4.4) |
| `mh_pause` | 8 | Jeda di antara dua pertanyaan (saat) (2.4.4) |
| `mh_adapt` | aktif | Menjadi perlahan sendiri selepas "terlalu banyak permintaan" (2.4.4) |
| `mh_rest_minutes` | 5 | Rehat selepas "terlalu banyak permintaan" (minit, berlipat dua setiap kali) (2.4.4) |
| `mh_cap_gb` | 10 | Fail ini boleh membesar paling banyak hingga (GB) (2.4.4) |
| `mh_min_free_gb` | 5 | Selalu tinggalkan sekian ruang kosong di pemacu (GB) (2.4.4) |
| `swap_need` | missing | Tukar kad – Anda dapat (2.6.5) |
| `swap_fair` | missing | Tukar kad – Orang lain itu mendapat (2.6.5) |
| `swap_keep` | 1 | Tukar kad – Berapa banyak daripada setiap kad yang anda simpan (2.6.5) |
| `swap_max` | 20 | Tukar kad – Paling banyak sekian pertukaran per tawaran (0 = semua) (2.6.5) |
| `swap_foil` | aktif | Tukar kad – Tukar juga kad foil (foil hanya dengan foil) (2.6.5) |
| `swap_skip_full` | aktif | Tukar kad – Langkau lencana yang sudah di tahap tertinggi (2.6.5) |
| `swap_keep_theirs` | 1 | Tukar kad – Berapa banyak daripada setiap kad yang disimpan orang lain itu (2.6.5) |
| `swap_max_loss` | 0.0 | Tukar kad – Kad anda boleh bernilai lebih paling banyak sekian (0 = berapa pun) (2.6.5) |
| `swap_skip_games` | – | Tukar kad – Langkau permainan ini (AppID) (2.6.5) |
| `swap_remember_days` | 3 | Tukar kad – Ketepikan kad daripada tawaran yang dibuka selama sekian hari (0 = tidak) (2.6.5) |
| `swap_most` | 50 | Tukar kad – Paling banyak sekian orang per carian (0 = semua) (2.6.5) |
| `swap_pause` | 8 | Tukar kad – Jeda di antara dua pertanyaan (saat) (2.6.5) |
| `swap_login` | mati | Tukar kad – Baca dengan daftar masuk anda sendiri (juga memaparkan inventori yang terbuka hanya untuk rakan) (2.6.5) |
| `swap_fill` | aktif | Tukar kad – Sebutkan kadnya di pautan ke halaman pertukaran (2.6.5) |
| `swap_only` | mati | Tukar kad – Hanya paparkan orang dengan pertukaran yang sesuai (2.6.5) |
| `swap_hours` | 12 | Tukar kad – Kad rakan dianggap terbaru selama sekian jam (2.6.5) |
| `swap_people` | [] | Tukar kad – Tambah orang (2.6.5) |
| `swap_hidden` | [] | Tukar kad – Jangan pernah tanya orang ini (2.6.5) |
| `buy_goal` | `set` | Beli kad yang kurang – Matlamat: `set` = siapkan setiap set sekali / `level` = hingga tahap lencana yang dipilih (4.0.1) |
| `buy_level` | 5 | Beli kad yang kurang – Kumpulkan kad hingga tahap lencana ini [1–5] (3.2.7) |
| `buy_foil` | mati | Beli kad yang kurang – Juga lencana foil (mahal) (3.2.7) |
| `buy_min_have` | 1 | Beli kad yang kurang – Hanya set dengan minimum sekian kad berbeza (0 = juga set yang belum dimulakan) [0–20] (3.2.7) |
| `buy_min_share` | 0 | Beli kad yang kurang – Hanya set yang lengkapnya minimum sekian peratus [0–100] (3.2.7) |
| `buy_min_hours` | 0 | Beli kad yang kurang – Hanya permainan dengan minimum sekian jam [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | Beli kad yang kurang – Sekian set sekali gus (0 = semua) [0–500] (3.2.7) |
| `buy_order` | `fewest` | Beli kad yang kurang – Set mana yang didahulukan: `fewest` = paling sedikit kad kurang / `cheap` = termurah / `played` = paling sering dimainkan dahulu / `name` = menurut nama (3.2.7) |
| `buy_max_card` | 0 | Beli kad yang kurang – Langkau set dengan kad yang lebih mahal daripada ini (0 = tanpa had) [0–1000] (3.2.7) |
| `buy_max_set` | 0 | Beli kad yang kurang – Langkau set yang jumlahnya lebih mahal daripada ini (0 = tanpa had) [0–10000] (3.2.7) |
| `buy_budget` | 0 | Beli kad yang kurang – Jangan melebihi jumlah ini sekali gus (0 = tanpa had) [0–100000] (3.2.7) |
| `buy_skip_drops` | mati | Beli kad yang kurang – Langkau permainan yang masih memberi kad percuma (3.2.7) |
| `buy_skip_games` | – | Beli kad yang kurang – Langkau permainan ini (AppID) (3.2.7) |
| `buy_again_days` | 1 | Beli kad yang kurang – Jangan syorkan lagi set yang sudah dibuka di Steam selama sekian hari [0–60] (3.2.7) |
| `buy_per_page` | 15 | Beli kad yang kurang – Kad berbeza di satu halaman Steam [1–100] (3.2.7) |
| `buy_open` | aktif | Beli kad yang kurang – Baca yang sudah terlalu lama semasa halaman dibuka (3.2.7) |
| `buy_pause` | 3 | Beli kad yang kurang – Jeda di antara dua pertanyaan (saat) [1–60] (3.2.7) |
| `buy_hours` | 6 | Beli kad yang kurang – Kad dan harga dianggap terbaru selama sekian jam [1–720] (3.2.7) |
| `buy_all` | aktif | Beli kad yang kurang – Baca harga semua set yang sesuai sedikit demi sedikit di latar belakang (3.9.8) |
| `buy_all_pause` | 8 | Beli kad yang kurang – Jeda di antara dua pertanyaan di latar belakang (saat) [3–120] (3.9.8) |
| `buy_all_days` | 7 | Beli kad yang kurang – Baca semula harga di latar belakang selepas sekian hari [1–90] (3.9.8) |
| `fc_by` | `total` | Bandingkan dengan rakan – Kedudukan dikira daripada: `total` = semua jam / `recent` = dua minggu terakhir (3.1.2) |
| `fc_view` | `friends` | Bandingkan dengan rakan – Paparkan dahulu: `friends` = Rakan / `together` = Satu rakan / `games` = Permainan demi permainan (3.1.2) |
| `fc_open` | aktif | Bandingkan dengan rakan – Baca yang sudah terlalu lama semasa halaman dibuka (3.1.2) |
| `fc_free` | aktif | Bandingkan dengan rakan – Kira permainan percuma yang pernah dimainkan (3.1.2) |
| `fc_private` | aktif | Bandingkan dengan rakan – Paparkan juga rakan tanpa jam yang kelihatan (3.1.2) |
| `fc_played` | mati | Bandingkan dengan rakan – Hanya permainan yang dimainkan kedua-duanya (3.1.2) |
| `fc_min_hours` | 0 | Bandingkan dengan rakan – Permainan: hanya mulai sekian jam (0 = semua) [0–10000] (3.1.2) |
| `fc_skip_games` | – | Bandingkan dengan rakan – Langkau permainan ini (AppID) (3.1.2) |
| `fc_most` | 0 | Bandingkan dengan rakan – Paling banyak sekian rakan sekali gus (0 = semua) [0–2000] (3.1.2) |
| `fc_pause` | 1 | Bandingkan dengan rakan – Jeda di antara dua pertanyaan (saat) [0–60] (3.1.2) |
| `fc_hours` | 24 | Bandingkan dengan rakan – Jam rakan dianggap terbaru selama sekian jam [1–720] (3.1.2) |
| `fc_hidden` | [] | Bandingkan dengan rakan – Jangan pernah tanya orang ini (3.1.2) |
| `ng_kind` | `any` | Malam permainan – Boleh dimainkan bagaimana: `any` = Semua permainan berbilang pemain / `online` = Dalam talian / `coop` = Bersama (co-op) / `versus` = Saling melawan / `couch` = Di satu sofa / `lan` = Di rangkaian setempat (3.6.7) |
| `ng_show` | `any` | Malam permainan – Siapa yang mempunyai: `any` = Semua yang boleh / `all` = Semua mempunyai / `share` = Satu salinan cukup / `buy` = Ada yang belum mempunyai (3.6.7) |
| `ng_sort` | `played` | Malam permainan – Susunan: `played` = Jam gabungan terbanyak / `fresh` = Yang jarang dimainkan dahulu / `liked` = Ulasan terbaik dahulu / `name` = Menurut nama / `price` = Termurah dahulu (3.6.7) |
| `ng_played` | `any` | Malam permainan – Sudah dimainkan: `any` = Baru dan sudah dikenal / `new` = Baru untuk semua / `known` = Semua sudah kenal (3.6.7) |
| `ng_missing` | 1 | Malam permainan – Syorkan membeli jika yang belum mempunyai paling banyak sekian orang (0 = tidak pernah) [0–10] (3.6.7) |
| `ng_price` | 0 | Malam permainan – Syorkan membeli hingga harga ini per orang (0 = berapa pun) [0–500] (3.6.7) |
| `ng_reviews` | 0 | Malam permainan – Ulasan: minimum sekian peratus positif (0 = berapa pun) [0–100] (3.6.7) |
| `ng_share` | aktif | Malam permainan – Kira juga permainan dengan Remote Play Together, yang cukup dengan satu salinan (3.6.7) |
| `ng_free` | aktif | Malam permainan – Paparkan permainan percuma yang masih perlu ditambah seseorang (3.6.7) |
| `ng_most` | 2000 | Malam permainan – Tanyakan kepada gedung paling banyak sekian permainan [100–20000] (3.6.7) |
| `ng_open` | aktif | Malam permainan – Baca yang kurang sebaik sahaja kumpulannya berubah (3.6.7) |
| `ng_names` | aktif | Malam permainan – Sebutkan di teks salinan siapa yang belum mempunyai permainannya (3.6.7) |
| `ng_skip` | – | Malam permainan – Langkau permainan ini (AppID) (3.6.7) |
| `ng_hours` | 24 | Malam permainan – Jawapan daripada gedung berlaku sekian jam [1–168] (3.6.7) |
| `fa_by` | `unlocked` | Bandingkan pencapaian – Kedudukan dikira daripada: `unlocked` = pencapaian terbuka / `perfect` = permainan dengan 100 % / `average` = purata kemajuan (3.2.6) |
| `fa_view` | `friends` | Bandingkan pencapaian – Paparkan dahulu: `friends` = Rakan / `together` = Satu rakan / `games` = Permainan demi permainan (3.2.6) |
| `fa_show` | `all` | Bandingkan pencapaian – Paparkan daripada satu rakan: `all` = semua permainan / `theirs` = rakan anda mempunyai lebih banyak / `mine` = anda mempunyai lebih banyak (3.2.6) |
| `fa_open` | aktif | Bandingkan pencapaian – Baca yang sudah terlalu lama semasa halaman dibuka (3.2.6) |
| `fa_secret` | mati | Bandingkan pencapaian – Paparkan teks pencapaian tersembunyi (3.2.6) |
| `fa_started` | mati | Bandingkan pencapaian – Hanya permainan yang sudah dimulakan kedua-duanya (3.2.6) |
| `fa_min_total` | 0 | Bandingkan pencapaian – Permainan: hanya mulai sekian pencapaian (0 = semua) [0–5000] (3.2.6) |
| `fa_unplayed` | mati | Bandingkan pencapaian – Tanyakan juga permainan tanpa masa bermain (lebih banyak pertanyaan kepada Steam) (3.2.6) |
| `fa_most` | 0 | Bandingkan pencapaian – Paling banyak sekian rakan sekali gus (0 = semua) [0–2000] (3.2.6) |
| `fa_pause` | 1 | Bandingkan pencapaian – Jeda di antara dua pertanyaan (saat) [0–60] (3.2.6) |
| `fa_single` | 50 | Bandingkan pencapaian – Jika Steam hanya menjawab permainan demi permainan: tanyakan paling banyak sekian permainan per rakan (0 = tiada) [0–500] (3.2.6) |
| `fa_hours` | 72 | Bandingkan pencapaian – Pencapaian rakan dianggap terbaru selama sekian jam [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | Mod pemusnahan diri – Kira detik keselamatan (saat, minimum 120) (2.6.6) |
| `boom_what` | `idle` | Mod pemusnahan diri – Jenis pemusnahan diri. "Betul-betul" maksudnya: Steam memulakan permainan seolah-olah anda mengklik Main. Program, alat, dan permainan yang masih perlu kemas kini tidak ikut, begitu juga semua yang ditahan oleh perlindungan. Permainan yang berjalan melalui launcher lain mungkin perlu anda tutup sendiri. `idle` = Seluruh pustaka idle / `real` = Semua permainan dipasang, betul-betul / `both` = Kedua-duanya: yang dipasang betul-betul, bakinya idle (3.0.2) |
| `boom_phone` | mati | Mod pemusnahan diri – telefon boleh memulakan mod ini. Mati (disyorkan): tiada telefon yang boleh memulakannya, telefon admin pun tidak. Menghentikan selalu boleh. Suis ini hanya boleh diubah di PC ini. (3.0.2) |
| `boom_real_pause` | 5.0 | Mod pemusnahan diri – Permainan betul-betul: jeda di antara dua permainan (saat) (3.0.2) |
| `boom_real_max` | 0 | Mod pemusnahan diri – Permainan betul-betul: paling banyak (0 = semua) (3.0.2) |
| `boom_real_grace` | 10 | Mod pemusnahan diri – Permainan betul-betul: masa untuk menutup sendiri (saat) (3.0.2) |
| `boom_kinds` | permainan, free, app, extra, family | Mod pemusnahan diri – Yang dimulakan (2.6.6) |
| `boom_excluded` | mati | Mod pemusnahan diri – Mula juga permainan yang dikecualikan (2.6.6) |
| `boom_wave` | 10 | Mod pemusnahan diri – Permainan per gelombang (2.6.6) |
| `boom_wave_pause` | 1.0 | Mod pemusnahan diri – Jeda di antara dua gelombang (saat) (2.6.6) |
| `boom_minutes` | 0 | Mod pemusnahan diri – Akhiri selepas (minit, 0 = hingga saya hentikan) (2.6.6) |
| `boom_min_free_mb` | 0 | Mod pemusnahan diri – Brek kecemasan: akhiri di bawah (MB memori kosong, 0 = mati) (2.6.6) |
| `boom_low_priority` | aktif | Mod pemusnahan diri – Dahulukan Windows dan log dalam menggunakan pemproses (2.6.6) |
| `boom_resume` | aktif | Mod pemusnahan diri – Selepas itu teruskan yang tadi berjalan (2.6.6) |
| `boom_backup` | aktif | Mod pemusnahan diri – Sandarkan tetapan dan pangkalan data sebelum mula (2.6.6) |
| `boom_beat_seconds` | 1.0 | Mod pemusnahan diri – Log ranap: catat keadaan setiap (saat) (2.6.6) |
| `boom_keep_logs` | 10 | Mod pemusnahan diri – Jumlah log ranap yang disimpan (2.6.6) |
| `mw_on` | aktif | Alarm harga – Semak harga dalam senarai pantauan (disyorkan) (2.6.1) |
| `mw_minutes` | 30 | Alarm harga – Semak setiap … minit (2.6.1) |
| `mw_desktop` | aktif | Alarm harga – Mesej di PC ini (2.6.1) |
| `mw_phone` | aktif | Alarm harga – Mesej di telefon (2.6.1) |
| `mw_quiet` | mati | Alarm harga – Jam tenang: tiada alarm selama masa ini (2.6.1) |
| `mw_quiet_from` | 22 | Alarm harga – Tenang dari (jam) (2.6.1) |
| `mw_quiet_to` | 8 | Alarm harga – Tenang hingga (jam) (2.6.1) |
| `mw_quiet_do` | later | Alarm harga – Alarm daripada jam tenang (2.6.1) |
| `mw_new_drop` | 10 | Alarm harga – Beritahu saya jika turun … % (0 = tidak) (2.6.1) |
| `mw_new_rise` | 0 | Alarm harga – Beritahu saya jika naik … % (0 = tidak) (2.6.1) |
| `mw_new_days` | 7 | Alarm harga – Perubahan dikira dalam (2.6.1) |
| `mw_new_once` | mati | Alarm harga – Bunyi sekali sahaja, kemudian mati (2.6.1) |
| `mw_source` | lowest | Alarm harga – Harga mana yang dikira (2.6.1) |
| `mw_confirm` | 1 | Alarm harga – Baru berbunyi selepas sekian semakan berturut-turut (2.6.1) |
| `mw_rearm` | 3 | Alarm harga – Siap berbunyi lagi selepas harganya kembali sebesar … % (2.6.1) |
| `mw_more` | 10 | Alarm harga – Bunyi lagi jika harganya bergerak … % lagi (0 = tidak) (2.6.1) |
| `mw_repeat_hours` | 0 | Alarm harga – Ingatkan saya setiap … jam selama masih berlaku (0 = tidak) (2.6.1) |
| `mw_min_sold` | 0 | Alarm harga – Hanya berbunyi jika minimum sekian terjual dalam 24 jam (2.6.1) |
| `mw_pause` | 8 | Alarm harga – Jeda di antara dua pertanyaan (saat) (2.6.1) |
| `mw_adapt` | aktif | Alarm harga – Menjadi perlahan sendiri selepas "terlalu banyak permintaan" (2.6.1) |
| `mw_rest_minutes` | 5 | Alarm harga – Rehat selepas "terlalu banyak permintaan" (minit, berlipat dua setiap kali) (2.6.1) |
| `mw_log_most` | 200 | Alarm harga – Berapa banyak alarm melalui yang disimpan (2.6.1) |
| `cleanup_steam_leftovers` | aktif | Baki Steam |

## Kawalan telefon
| Kunci | Lalai | Maksud |
|---|---|---|
| `remote_enabled` | mati | aktif/mati |
| `remote_port` | 8765 | port |
| `remote_address` (2.2.3) | – | Alamat di kod QR; kosong = yang pertama (rangkaian rumah) |
| `remote_tls` | aktif | penyulitan |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | kemas kini sijil |
| `remote_relay` (2.1.6) | mati | Di rumah dan di luar |
| `remote_relay_url` | – | Alamat peti mel |
| `remote_relay_access` / `remote_relay_key` | – | Dua kunci peti mel, disimpan disulitkan |
| `remote_relay_actions` | aktif | Kawal juga semasa di luar rumah (mati: hanya melihat) |
| `remote_relay_login` | aktif | Masuk ke Steam juga semasa di luar rumah |
| `remote_relay_log` | aktif | Paparkan log juga semasa di luar rumah |
| `remote_phones` (2.5.7) | – | Telefon yang digandingkan beserta kunci dan haknya, disimpan disulitkan |
| `remote_new_role` | `control` | Hak telefon yang baru digandingkan (`read`, `control`) |
| `remote_relay_admin` | aktif | Telefon admin boleh mengurus telefon juga semasa di luar rumah |
| `remote_control_login` | aktif | Telefon dengan “Kawalan” juga boleh masuk ke Steam |
| `remote_control_settings` (2.9.8) | aktif | Telefon dengan “Kawalan” boleh mengubah tetapan program. Halaman tentang akses, daftar masuk, dan perkhidmatan lain selalu perlu telefon admin. |
| `remote_sync_phones` (3.1.5) | aktif | Telefon yang digandingkan dan boleh mengubah tetapan ikut menggunakan tetapan PC ini |
| `remote_friends` (3.2.1) | `all` | Telefon boleh melihat perbandingan dengan rakan: `all` = Semua telefon yang digandingkan / `control` = Hanya telefon dengan “Kawalan” atau “Admin” / `admin` = Hanya telefon admin / `off` = Tiada telefon, hanya PC ini. Nama dan jam bermain rakan-rakan anda kemudian dihantar dari PC ini ke telefon, selalu melalui laluan disulitkan. Telefon tidak menyimpan apa pun. |
| `remote_friend_achievements` (3.2.6) | `same` | Telefon boleh melihat perbandingan pencapaian: `same` = Sama seperti untuk jam / `all` = Semua telefon yang digandingkan / `control` = Hanya telefon dengan “Kawalan” atau “Admin” / `admin` = Hanya telefon admin / `off` = Tiada telefon, hanya PC ini. Nama rakan-rakan anda dan pencapaian mereka kemudian dihantar dari PC ini ke telefon, selalu melalui laluan disulitkan. Steam memang memaparkan kedua-duanya kepada semua orang, dan telefon tidak menyimpan apa pun. |
| `remote_night` (3.6.7) | `same` | Telefon boleh melihat malam permainan: `same` = Sama seperti untuk jam / `all` = Semua telefon yang digandingkan / `control` = Hanya telefon dengan “Kawalan” atau “Admin” / `admin` = Hanya telefon admin / `off` = Tiada telefon, hanya PC ini. Nama rakan-rakan anda dan permainan yang mereka mempunyai kemudian dihantar dari PC ini ke telefon, selalu melalui laluan disulitkan. Steam memang memaparkan kedua-duanya kepada semua orang, dan telefon tidak menyimpan apa pun. |
| `remote_paid` (3.3.0) | `admin` | Telefon mana yang boleh melihat harga yang dibayar: `all` = Semua telefon yang digandingkan / `control` = Hanya telefon dengan “Kawalan” atau “Admin” / `admin` = Hanya telefon admin / `off` = Tiada telefon, hanya PC ini. Apa yang anda beli dan berapa harganya kemudian dihantar dari PC ini ke telefon-telefon itu, hanya melalui laluan disulitkan. Tiada data pembayaran yang dibaca atau dihantar. |
| `remote_wishes` (3.3.3) | `all` | Telefon mana yang boleh melihat senarai hajat: `all` = Semua telefon yang digandingkan / `control` = Hanya telefon dengan “Kawalan” atau “Admin” / `admin` = Hanya telefon admin / `off` = Tiada telefon, hanya PC ini. Senarainya, harganya, dan kemahuan anda kemudian dihantar dari PC ini ke telefon-telefon itu, hanya melalui laluan disulitkan. Mengubah hajat perlu telefon yang boleh mengawal. |
| `remote_saves` (3.3.4) | `all` | Telefon mana yang boleh melihat sandaran simpanan permainan: `all` = Semua telefon yang digandingkan / `control` = Hanya telefon dengan “Kawalan” atau “Admin” / `admin` = Hanya telefon admin / `off` = Tiada telefon, hanya PC ini. Yang dihantar ke telefon-telefon itu hanya nama permainan serta tarikh dan saiz sandarannya, tidak pernah fail. Telefon yang boleh mengawal juga boleh memulakan penyandaran. |
| `remote_level` (3.3.5) | `all` | Telefon mana yang boleh melihat tahap Steam: `all` = Semua telefon yang digandingkan / `control` = Hanya telefon dengan “Kawalan” atau “Admin” / `admin` = Hanya telefon admin / `off` = Tiada telefon, hanya PC ini. Tahap anda, XP anda, dan lencana dari cara termurah dihantar ke telefon-telefon itu. Telefon yang boleh mengawal juga boleh menyuruh PC bertanya lagi ke Steam. |
| `remote_steam_check` (3.3.7) | `all` | Telefon boleh melihat semakan Steam: `all` = Semua telefon yang digandingkan / `control` = Hanya telefon dengan “Kawalan” atau “Admin” / `admin` = Hanya telefon admin / `off` = Tiada telefon, hanya PC ini. Halaman ini hanya memaparkan jawapan mana yang sesuai harapan, tidak pernah isinya. |
| `remote_shots` (3.3.8) | `all` | Telefon mana yang boleh melihat berapa banyak tangkapan skrin: `all` = Semua telefon yang digandingkan / `control` = Hanya telefon dengan “Kawalan” atau “Admin” / `admin` = Hanya telefon admin / `off` = Tiada telefon, hanya PC ini. Yang dihantar ke telefon-telefon itu hanya nama permainan, jumlah, tarikh, dan saiz. Telefon yang boleh mengawal juga boleh menyuruh gambar baru disalin. |
| `remote_shot_pics` (3.3.8) | `off` | Telefon mana yang boleh melihat gambar kecil daripada tangkapan skrin: `all` = Semua telefon yang digandingkan / `control` = Hanya telefon dengan “Kawalan” atau “Admin” / `admin` = Hanya telefon admin / `off` = Tiada telefon, hanya PC ini. Mati hingga anda mengaktifkannya, kerana tangkapan skrin boleh memperlihatkan chat atau nama. Yang dihantar hanya pratonton kecil daripada Steam, lebarnya kira-kira 200 piksel, melalui laluan disulitkan, dan hanya apabila anda membuka sebuah permainan dalam aplikasi. Telefon tidak menyimpannya. |
| `remote_room` (3.4.0) | `all` | Siapa yang melihat pemacu dan permainan yang dipasang: `all` = Semua telefon yang digandingkan / `control` = Hanya telefon dengan “Kawalan” atau “Admin” / `admin` = Hanya telefon admin / `off` = Tiada telefon, hanya PC ini. Telefon mendapat nama pendek setiap pemacu, ruang kosongnya, serta nama, saiz, jam bermain sendiri, terakhir dimainkan, dan umur sandaran simpanan permainan daripada setiap permainan. Tanpa folder. Tiada yang boleh dipadam pemasangannya dari telefon. |
| `remote_diary` (3.4.1) | `all` | Siapa yang melihat buku harian bermain: `all` = Semua telefon yang digandingkan / `control` = Hanya telefon dengan “Kawalan” atau “Admin” / `admin` = Hanya telefon admin / `off` = Tiada telefon, hanya PC ini. Telefon mendapat bila anda memainkan permainan apa dan berapa lama, serta jam sebenar pustaka anda. Dari telefon tiada yang boleh diubah atau dipadam. |
| `remote_trophies` (3.4.3) | `all` | Almari trofi di telefon: `all` = Semua telefon yang digandingkan / `control` = Hanya telefon dengan “Kawalan” atau “Admin” / `admin` = Hanya telefon admin / `off` = Tiada telefon, hanya PC ini. Telefon mendapat nama pencapaian anda yang paling jarang ditemui beserta permainannya, mata, dan jumlahnya. Permainan tersembunyi tidak ikut. |
| `remote_pile` (3.4.4) | `all` | Siapa yang melihat timbunan memalukan: `all` = Semua telefon yang digandingkan / `control` = Hanya telefon dengan “Kawalan” atau “Admin” / `admin` = Hanya telefon admin / `off` = Tiada telefon, hanya PC ini. Telefon mendapat nama permainan anda dengan statusnya, jam bermain anda sendiri, masa tamat, dan bila anda terakhir benar-benar bermain. Telefon juga boleh menetapkan status sebuah permainan. |
| `remote_gone` (3.4.7) | `all` | Permainan yang tidak dijual lagi di telefon: `all` = Semua telefon yang digandingkan / `control` = Hanya telefon dengan “Kawalan” atau “Admin” / `admin` = Hanya telefon admin / `off` = Tiada telefon, hanya PC ini. Telefon mendapat nama permainan ini, sejak bila hilang, dan jam bermain anda di dalamnya, jika diminta juga daripada senarai hajat anda. Permainan tersembunyi tidak ikut. |
| `remote_addons` (3.4.9) | `all` | DLC permainan anda di telefon: `all` = Semua telefon yang digandingkan / `control` = Hanya telefon dengan “Kawalan” atau “Admin” / `admin` = Hanya telefon admin / `off` = Tiada telefon, hanya PC ini. Telefon mendapat nama dan harga DLC yang kurang, serta jumlah DLC yang anda miliki di setiap permainan. Permainan tersembunyi tidak ikut. |
| `remote_launch` (3.5.0) | `control` | Pilihan pelancaran di telefon: `all` = Semua telefon yang digandingkan / `control` = Hanya telefon dengan “Kawalan” atau “Admin” / `admin` = Hanya telefon admin / `off` = Tiada telefon, hanya PC ini. Hanya untuk dibaca: pilihan pelancaran boleh memulakan program apa pun, jadi hanya diubah di PC. Kata laluan dan kunci di dalamnya dihitamkan, permainan tersembunyi tidak ikut. |
| `remote_players` (3.5.2) | `all` | Jumlah pemain di telefon: `all` = Semua telefon yang digandingkan / `control` = Hanya telefon dengan “Kawalan” atau “Admin” / `admin` = Hanya telefon admin / `off` = Tiada telefon, hanya PC ini. Telefon mendapat nama permainan anda, berapa orang yang memainkannya, dan jam bermain anda sendiri. Permainan tersembunyi tidak ikut. |
| `remote_cloud` (3.5.3) | `all` | Steam Cloud di telefon: `all` = Semua telefon yang digandingkan / `control` = Hanya telefon dengan “Kawalan” atau “Admin” / `admin` = Hanya telefon admin / `off` = Tiada telefon, hanya PC ini. Telefon melihat permainan beserta jumlah dan saiz failnya, tidak pernah nama fail atau isinya. Salinan selalu masuk ke PC. Permainan tersembunyi tidak ikut. |
| `remote_jotter` (3.5.5) | `control` | Catatan permainan di telefon: `all` = Semua telefon yang digandingkan / `control` = Hanya telefon dengan “Kawalan” atau “Admin” / `admin` = Hanya telefon admin / `off` = Tiada telefon, hanya PC ini. Telefon mendapat semua yang anda tulis, nilai anda, statusnya, dan jam anda, selalu disulitkan. Telefon tidak menyimpan apa pun. Telefon yang boleh mengawal juga boleh menulis. Permainan tersembunyi tidak ikut. |
| `remote_shops` (3.5.6) | `all` | Permainan daripada gedung lain di telefon: `all` = Semua telefon yang digandingkan / `control` = Hanya telefon dengan “Kawalan” atau “Admin” / `admin` = Hanya telefon admin / `off` = Tiada telefon, hanya PC ini. Telefon mendapat nama, gedung, sama ada sebuah permainan dipasang, jam bermain anda, dan keserasian dengan Steam. Telefon tidak pernah mendapat folder. Permainan tersembunyi tidak ikut. |
| `remote_companions` (3.5.8) | `control` | Program untuk permainan di telefon: `all` = Semua telefon yang digandingkan / `control` = Hanya telefon dengan “Kawalan” atau “Admin” / `admin` = Hanya telefon admin / `off` = Tiada telefon, hanya PC ini. Telefon melihat nama program, sama ada terbuka, dan apa yang terakhir berlaku, tidak pernah fail atau folder. Telefon yang boleh mengawal boleh mengaktifkan atau mematikan sebuah program. Telefon tidak dapat menambah atau memulakannya. |
| `remote_mods` (3.5.9) | `all` | Mod Workshop di telefon: `all` = Semua telefon yang digandingkan / `control` = Hanya telefon dengan “Kawalan” atau “Admin” / `admin` = Hanya telefon admin / `off` = Tiada telefon, hanya PC ini. Telefon melihat mod dengan status dan saiznya, tidak pernah melihat folder di PC ini. Salinan selalu berakhir di PC. Permainan tersembunyi tetap tersembunyi. |
| `remote_downloads` (3.4.6) | `all` | Siapa yang melihat muat turun Steam: `all` = Semua telefon yang digandingkan / `control` = Hanya telefon dengan “Kawalan” atau “Admin” / `admin` = Hanya telefon admin / `off` = Tiada telefon, hanya PC ini. Telefon mendapat nama dan saiz daripada apa yang sedang dan sudah dimuat turun Steam, kelajuannya, dan sama ada idle memberi jalan. Tiada folder. Telefon yang boleh mengawal boleh menyuruh idle memberi jalan atau diteruskan. |
| `remote_read_log` | aktif | Telefon dengan “Hanya lihat” boleh melihat log |
| `remote_phone_note` | aktif | Mesej di PC ini apabila ada telefon digandingkan |
| `remote_away_days` | 0 | Keluarkan telefon yang tidak kelihatan selama sekian hari (0 = tidak pernah) |
| `remote_patch_show` (2.9.4) | aktif | Paparkan tarikh kemas kini keselamatan untuk telefon Android |
| `remote_patch_days` | 90 | Tandakan kemas kini keselamatan yang lebih lama daripada sekian hari (0 = tidak pernah) |
| `remote_relay_pair` (2.7.2) | aktif | Gandingkan telefon baru melalui peti mel |
| `remote_invite_minutes` | 10 | Penggandingan dari mana sahaja: minit hingga kod QR tamat tempoh |
| `remote_invite_phones` | 1 | Penggandingan dari mana sahaja: jumlah telefon yang boleh masuk dengan satu kod QR |
| `chat_on` (2.5.8) | aktif | Messenger antara PC ini dan telefon |
| `chat_between` | aktif | Telefon boleh saling menulis |
| `chat_read_only` | aktif | Telefon yang hanya boleh melihat, boleh menulis |
| `chat_road` | aktif | Juga di perjalanan, melalui peti mel Cloudflare anda |
| `chat_receipts` | aktif | Beritahu yang lain apa yang sudah saya baca |
| `chat_sound` | aktif | Suara untuk mesej baru |
| `chat_secret` | mati | Tutupi mesej baru (sangat rahsia) |
| `chat_enter` | aktif | Enter menghantar, Shift + Enter membuat baris baru |
| `chat_note` | `name` | Pemberitahuan untuk mesej baru (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | Mesej baru hancur sendiri selepas dibaca (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | Padam mesej di peranti ini selepas (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | Mesej yang belum hingga menunggu selama (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | Kunci surat baru selepas (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | Tetapan sama di semua peranti: Dikongsi daripada messenger (`note` = Pemberitahuan untuk mesej baru, `receipts` = Beritahu yang lain apa yang sudah saya baca, `secret` = Tutupi mesej baru (sangat rahsia), `burn` = Mesej baru hancur sendiri selepas dibaca, `keep` = Padam mesej di peranti ini selepas, `keys` = Kunci surat baru selepas, `groups` = Ubah kumpulan daripada peranti mana pun) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | Tetapan sama di semua peranti: Dikongsi daripada tetapan lain (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | aktif | Simpan sejarah ping |
| `ping_keep_days` | 365 | Simpan ping selama (hari). 0 = selamanya. Paling banyak 4,000 pengukuran terbaru yang disimpan. |
| `nb_way` (2.9.6) | `calm` | Bila mesejnya datang? `calm` = Digabungkan, sebaik sahaja tiada yang baru lagi (disyorkan), `every` = Digabungkan, dengan jarak tetap, `daily` = Digabungkan, sekali sehari, `each` = Terus, satu demi satu (banyak mesej) |
| `nb_kinds` | `free, game` | Apa yang digabungkan: `free` = Pakej percuma baru ditambah, `game` = Sebuah permainan mencapai sasarannya, `other` = Semua yang lain (acara Steam, harga, internet terputus …) |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | Tiada yang baru selama (minit) / Tetapi tunggu paling lama (minit) |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | Jarak (minit) / Pada jam berapa (0–23) |
| `nb_names` | 5 | Sebutkan sekian pakej atau permainan (0 = hanya jumlahnya) |
| `nb_ver_way` (4.0.2) | `pace` | Versi baharu program ini: `pace` = Yang pertama serta-merta, seterusnya digabungkan (disyorkan), `daily` = Digabungkan, sekali sehari, `each` = Terus, satu demi satu (banyak mesej) |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | Mesej seterusnya paling awal selepas (jam) / Pada jam berapa (0–23) |
| `push_enabled` (1.8.8) | mati | Hantar mesej ke telefon |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | Apa yang dilaporkan: `game` = Sebuah permainan mencapai sasarannya, `finished` = Semuanya selesai, `stopped` = Berhenti walhal masih ada pekerjaan, `standby` = Menunggu permainan baru, `free` = Pakej percuma baru ditambah, `notice` = Acara Steam (jualan murah, pelekat, tarikh), `offline` = Alarm: PC tidak dapat dicapai lagi, `started` = Ada yang dimulakan |
| `push_topic` | – | Saluran peribadi (rahsiakan seperti kata laluan) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | Pelayan ntfy / Token akses (pilihan) |
| `push_offline_minutes` / `push_offline_running` | 30 / aktif | Alarm luar talian selepas (minit) / Alarm luar talian hanya selama ada yang berjalan |
| `push_names` / `push_pc_name` | aktif / mati | Sebutkan nama permainan / Sebutkan nama PC ini |
| `push_collect_minutes` | 5 | Kumpulkan permainan yang selesai selama (minit, 0 = terus beritahu) |
| `push_priority` | 3 | Tahap penting (1 = tanpa suara, 5 = mendesak) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | mati / 22 / 8 | Jam tenang: tiba tanpa suara / Tenang dari (jam) / Tenang hingga (jam) |
| `push_alarm_loud` | mati | Alarm luar talian boleh berbunyi malah ketika itu |
| `push_day_max` | 100 | Mesej per hari paling banyak |
| `push_click` | aktif | Mengetik mesej membuka aplikasi telefon kita |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | mati | Khabar ke Discord, Telegram, dan lain – Hantar khabar ke sini (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | Apa yang dilaporkan: `game` = Sebuah permainan mencapai sasarannya, `finished` = Semuanya selesai, `stopped` = Berhenti walhal masih ada pekerjaan, `standby` = Menunggu permainan baru, `free` = Pakej percuma baru ditambah, `event` = Acara Steam (jualan murah, pelekat, tarikh), `check` = Dawai perangkap: pantau masa bermain, `limit` = Semua tempat di Steam digunakan, `net` = Internet terputus, `morning` = Laporan selamat pagi, `price` = Alarm harga, `giveaway` = Permainan percuma di gedung lain, `release` = Kalendar keluaran, `news` = Berita permainan anda, `power` = Tidur PC, `started` = Ada yang dimulakan, `paid` = Harga yang dibayar (3.3.0), `cards` = Pengawal kad (3.3.1), `wish` = Senarai hajat dan alarm diskaun (3.3.3), `saves` = Sandarkan simpanan permainan secara automatik (3.3.4), `level` = Tahap Steam (3.3.5), `steam` = Semakan Steam (3.3.7), `shots` = Salin tangkapan skrin secara automatik (3.3.8), `room` = Kosongkan ruang di pemacu yang penuh (3.4.0), `diary` = Buku harian bermain (3.4.1), `trophy` = Almari trofi (3.4.3), `pile` = Timbunan memalukan (3.4.4), `download` = Muat turun Steam (3.4.6), `gone` = Tidak dijual lagi (3.4.7), `addon` = DLC permainan anda (3.4.9), `players` = Jumlah pemain (3.5.2), `cloud` = Simpanan permainan di Steam Cloud (3.5.3), `mods` = Mod Workshop (3.5.9), `shops` = Permainan daripada gedung lain (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | aktif | Sebutkan nama permainan |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | mati | Selalu tiba tanpa suara |
| `out_discord_url` / `out_discord_card` | – / aktif | Discord: URL webhook (rahsiakan) / Sebagai kad berwarna, bukan teks biasa |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: Token bot anda / Nombor chat atau @channel / Topik kumpulan (nombor, 0 = tiada) |
| `out_home_way` | `panel` | Home Assistant: Tiba sebagai: `panel` = Catatan di Home Assistant, `notify` = Mesej ke peranti (notify), `event` = Peristiwa untuk automasi, `webhook` = Webhook (tanpa token) |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Alamat Home Assistant / Token akses jangka panjang / Perkhidmatan, contohnya mobile_app_my_phone / ID webhook (rahsiakan) |
| `out_web_url` / `out_web_token` | – | Alamat anda sendiri (webhook): Alamat (https://…) / Token akses (pilihan, dihantar sebagai Bearer) |
| `out_web_form` | `json` | Format: `json` = JSON dengan semua butiran, `slack` = Slack (juga Mattermost, Rocket.Chat), `text` = Teks biasa |
| `out_home_alive` / `out_web_alive` | 0 | Tanda hidup setiap (minit, 0 = tiada) |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | mati / 22 / 8 | Jam tenang: tiba tanpa suara / Tenang dari (jam) / Tenang hingga (jam) |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / mati / 200 | Kumpulkan permainan yang selesai selama (minit, 0 = terus beritahu) / Sebutkan nama PC ini / Mesej per hari paling banyak |
| `phone_login` (2.0.3) | aktif | Masuk ke Steam dengan telefon: Benarkan masuk dengan telefon |
| `phone_login_keep` | aktif | Simpan daftar masuk ini disulitkan dan kemas kini secara automatik |
| `phone_login_notify` | aktif | Beritahu telefon jika perlu masuk lagi |
| `phone_login_screen` | aktif | Paparkan kod QR pada skrin PC |
| `phone_login_warn` | aktif | Beri amaran lebih awal jika daftar masuk tidak dapat lagi dikemas kini automatik |
| `phone_login_minutes` | 5 | Tunggu persetujuan (minit) (1–30) |
| `phone_login_name` | – | Nama yang dipaparkan Steam untuk PC ini (kosong = automatik) |
| `morning_enabled` (1.9.6) | aktif | Laporan selamat pagi: Hantar laporan |
| `morning_hour` / `morning_minute` | 8 / 0 | Jam (0–23) / Minit (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | Pada hari-hari ini |
| `morning_late_hours` | 6 | PC mati: tetap hantar hingga sekian jam kemudian (0 = hanya tepat masa) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | Isi laporan: `hours` = Jam bermain, `games` = Permainan dengan jam terbanyak, `free` = Permainan percuma baru, `ach` = Pencapaian baru, `errors` = Ralat, `now` = Apa yang sedang berjalan, `total` = Jumlah masa bermain, `joke` = Ayat penutup |
| `morning_top` | 3 | Nama per baris paling banyak |
| `morning_skip_empty` | mati | Jangan hantar apa-apa jika tiada yang berlaku |
| `morning_phone` / `morning_desktop` | aktif / mati | Mesej di telefon / Mesej di PC ini |
| `morning_push_names` | mati | Hantar juga nama permainan melalui pelayan push pihak luar (ntfy) |

## Pembantu AI (MCP)
| Kunci | Lalai | Maksud |
|---|---|---|
| `ai_enabled` | mati | Pembantu AI aktif/mati |
| `ai_control` | mati | benarkan kawalan (mati = baca sahaja) |
| `ai_port` | 8766 | port (hanya 127.0.0.1) |
| `ai_key` | – | kunci endpoint |
| `ai_blocked_tools` | `[]` | Yang boleh digunakan AI: Nyahtanda sesuatu, dan tak ada lagi aplikasi AI yang melihatnya. Semua ditandakan = disyorkan. |
| `ai_max_page` | 200 | Entri terbanyak per jawapan (10–1000) |
| `ai_lock_tries` | 10 | Kunci salah hingga dikunci (3–100) |
| `ai_lock_seconds` | 60 | Lama penguncian dalam saat (10–3600) |
| `ai_plugin_link` | mati | Biarkan pelanjutan/plugin Claude mencari alamat dan kunci sendiri (sebuah fail yang hanya untuk akaun pengguna anda) |

## Pelanjutan pelayar (2.7.8)

Menunjukkan di halaman Steam di pelayar anda sejauh mana sebuah permainan di sini: jam, sasaran, pencapaian, berjalan atau tidak. Satu klik memulakan atau menghentikannya.

| Kunci | Lalai | Maksud |
|---|---|---|
| `browser_enabled` | mati | Benarkan pelanjutan pelayar masuk |
| `browser_control` | aktif | Pelanjutan boleh memulakan dan menghentikan permainan. Mati: hanya melihat. Pelanjutan tidak pernah boleh membuka pencapaian, dan permainan yang anda langkau tetap dilangkau. |
| `browser_port` | 8767 | port (hanya 127.0.0.1) |
| `browser_key` | – | kunci endpoint |
| `browser_lock_tries` | 10 | Kunci salah hingga dikunci (3–100) |
| `browser_lock_seconds` | 60 | Lama penguncian dalam saat (10–3600) |

## Baris arahan & mod pelayan (1.5.5)
| Kunci | Lalai | Maksud |
|---|---|---|
| `cli_enabled` | aktif | Tetingkap ini menjawab baris arahan (disyorkan) |
| `cli_achievements` | aktif | Arahan boleh mula membuka pencapaian (setiap kali hanya dengan --yes) |
| `server_start` | `playtime` | Mod pelayan memulakan `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Minit menunggu Steam dan daftar masuknya semasa mula (0 = selamanya) |
| `server_check_seconds` | 60 | Saat di antara dua semakan sama ada Steam masih ada (0 = tidak pernah) |
| `server_status_minutes` | 30 | Minit di antara dua baris status dalam log (0 = tidak pernah) |
| `server_exit_when_done` | mati | Akhiri mod pelayan jika tiada lagi yang perlu dikerjakan |
| `server_remote` | aktif | Mod pelayan juga melayani kawalan telefon (jika diaktifkan) |
| `server_ai` | aktif | Mod pelayan juga melayani pembantu AI (jika diaktifkan) |

## Cache
**Semuanya di bawah Tetapan → “Cache & katalog Steam”:** Pilihan untuk inventori, sejarah, harga pasaran, himpunan permainan, ProtonDB, masa tamat, peratusan pencapaian, keluarga, papan pendahulu, ping, dan gambar dahulu tersebar di halaman dan tetingkap lain. Semuanya sudah pindah ke sini, disusun menurut topik; semua nilai anda tetap seperti asal. (2.4.3)

| Kunci | Lalai | Maksud |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = hanya di memori, dibina semula setiap kali mula (1.3.1) |
| `catalog_memory` | `auto` | sebanyak mana katalog Steam yang ada di RAM: `full` = semuanya, `part` = hanya bahagian aktif, `auto` = bergantung RAM yang dipasang (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`: semuanya di RAM bermula daripada sekian GB (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: aplikasi yang data lengkapnya tetap di RAM (500–400000) |
| `cache_refresh` | `{}` | peraturan penyegaran semula per cache: `auto`, `never`, atau setiap N `minutes`/`hours`/`days` selepas lengkap; paling cepat 60 minit (katalog, semakan profil, Free Packages) atau 15 minit (1.3.1) |
| `catalog_prices` | `false` | simpan harga sekarang dan harga terendah sepanjang masa daripada setiap aplikasi berbayar dalam katalog, paling sering sekali sehari (1.3.1) |
| `profile_scan_scope` | `catalog` | permainan mana yang dirangkumi semakan profil Steam: `library` = hanya pustaka anda, `catalog` = pustaka anda, kemudian baki katalog Steam (disyorkan); jawapannya tetap berlaku minimum 7 hari, apa pun kata `cache_refresh` (1.4.6) |
| `profile_page_delay` | `2.0` | saat di antara dua halaman gedung pada semakan profil Steam, 1–60 (1.4.6) |

## Jadual idle
| Kunci | Lalai | Maksud |
|---|---|---|
| `schedule_enabled` | `false` | jadual aktif/mati (1.3.8) |
| `schedule_rules` | `[]` | hingga 50 peraturan: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = Isnin), `start`/`end` (`HH:MM`, akhir sebelum awal = melepasi tengah malam, sama = sepanjang hari), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`YYYY-MM-DD[ HH:MM]`), `max_parallel` (0 = tidak berubah) |
| `schedule_modes` | `{}` | per fungsi: `outside` (`pause`, `stop`, `ignore`) dan `auto_start` |
| `schedule_log` | `true` | tulis setiap pertukaran ke log |
| `schedule_apply_parallel` | `true` | peraturan boleh menurunkan jumlah permainan yang berjalan serentak |

## Log
| Kunci | Lalai | Maksud |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | bagi log pada saiz ini, 0 = tidak pernah |
| `log_keep_files` | 3 | bahagian lama yang disimpan, 0 = semua |

## Editor statistik & pencapaian (1.3.7)
| Kunci | Lalai | Maksud |
|---|---|---|
| `stats_editor_enabled` | `true` | tawarkan editor statistik (klik kanan → *Sunting statistik*) |
| `stats_confirm` | `always` | tanya sebelum menyimpan: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | patuhi min./maks. daripada permainan |
| `stats_respect_increment_only` | `true` | patuhi “hanya boleh naik” (`false` = hanya beri amaran) |
| `stats_respect_max_change` | `true` | beri amaran tentang lonjakan yang lebih besar daripada yang dibenarkan permainan per penyimpanan |
| `stats_edit_protected` | `false` | tetap ubah statistik terlindungi |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | paparkan statistik terlindungi / laju purata |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | beri amaran bermula daripada perubahan sekian peratus / sejumlah ini, 0 = tidak pernah |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | sandarkan sebelum menyimpan / jumlah sandaran yang disimpan per permainan, 0 = semua |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | paparkan *Tetap semula semuanya* / tetap semula pencapaian juga |
| `stats_save_wait_seconds` | 5 | saat menunggu hingga Steam selesai menyimpan |
| `stats_float_decimals` | 2 | angka di belakang koma yang dipaparkan |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | tanya sebelum membuka/mengunci / muatkan peratusan global |
| `achv_default_filter` | `all` | filter semasa dibuka: `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | tetap ubah pencapaian terlindungi |
| `achv_allow_closed` | `false` | Cuba juga pencapaian daripada DLC yang tiada dan yang diarkibkan (2.5.9) |
