# Referensi pengaturan

Semua pengaturan disimpan di `config.json` di folder data. Nama dalam `code` adalah kuncinya di dalam file.

Di layar lebar, halaman Pengaturan menampilkan kelompoknya dalam sampai tiga kolom: Python mulai dari lebar jendela sekitar 2100 px (dua mulai dari 1300 px). Jendela yang lebih sempit tetap satu kolom.

## Umum
| Kunci | Bawaan | Arti |
|---|---|---|
| `api_key` | kosong | Kunci Steam Web API (opsional, 32 karakter) |
| `steam_id` | otomatis | SteamID64-mu yang 17 digit |
| `language` | otomatis | bahasa program: kosong = bahasa sistem (kalau tidak ada, Inggris), atau salah satu dari `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga`; berlaku setelah mulai ulang (1.4.0) |
| `language_autofetch` | aktif | Ambil bahasa yang kurang secara otomatis. Bahasa yang dipilih, bahasa yang usang setelah pembaruan, dan bahasa sebuah HP yang memintanya. Tanpa ini hanya kalau kamu bilang. (3.6.0) |
| `setup_show` | `first` | Tampilkan asisten penyiapan: `first` (Hanya pertama kali), `always` (Setiap kali dimulai), `never` (Tidak pernah). Asisten ini membahas pengaturan terpenting selangkah demi selangkah. Setelah dimulai bersama komputer atau setelah pembaruan, ia tidak pernah terbuka sendiri. (2.9.1) |
| `steam_path` | otomatis | Folder Steam |
| `steam_library` | `steamclient` | `steamclient` = milik Steam sendiri `steamclient64.dll` (disarankan); `game` = debug: milik sebuah game `steam_api64.dll`, kalau tidak ada milik Steam sendiri. Nilai lama `auto` menjadi `steamclient` |
| `check_updates` | aktif | `update_mode` = `off`: Tetap cari versi baru dan beri tahu aku saja |
| `update_mode` | `load` | Pembaruan otomatis: `off` = Mati, `load` = Hanya muat, dan beri tahu aku kalau pembaruannya siap (disarankan), `auto` = Pasang secara otomatis, game yang berjalan tetap lanjut (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | Cari pembaruan saat program dimulai / Cari pembaruan selama program berjalan: `every` = Berulang kali setelah beberapa waktu (disarankan), `push` = Begitu sebuah versi terbit (push) (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | Periksa setiap (1–999) / Satuan: `minutes` = menit, `hours` = jam, `days` = hari, `weeks` = minggu, `months` = bulan (30 hari) (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | Push: supaya aman, tetap periksa setiap (jam) / Push: setelah pesannya datang, tunggu waktu acak sampai (detik) (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | Saat yang tepat: `unused` = Kalau aku sudah beberapa saat tidak memakai program ini (disarankan), `away` = Kalau tidak ada orang di PC (tanpa mouse, tanpa keyboard), `no_games` = Kalau tidak ada game yang berjalan di sini, `start` = Hanya tepat setelah program dimulai, `now` = Langsung, begitu dimuat / Tunggu selama ini tanpa pemakaian (menit) (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | Hanya pasang pada jam tertentu dalam sehari / Dari (jam, 0 sampai 23) / Sampai (jam, 0 sampai 23) (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | Umumkan sekian lama sebelumnya (detik, 0 = tidak sama sekali) / “Nanti” berarti: tanya lagi setelah (jam) / Beri tahu aku sesudahnya apa yang dipasang (1.7.7) |
| `qt_update_note` | `system` | Tampilkan pemberitahuan pembaruan: `system` = Sebagai pemberitahuan Windows, `window` = Di jendela program, `both` = Keduanya. Kalau Windows menyimpan pemberitahuannya untuk dirinya sendiri (dimatikan, sesi fokus), pemberitahuan itu muncul di jendela. (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | Tombol pembaruan di bilah judul / Tombol catatan perubahan di bilah judul (2.3.5) |
| `qt_title_click` | `now` | Klik pada “Perbarui ke v…”: `now` = Langsung memperbarui, `window` = Menampilkan dulu apa yang baru (2.3.5) |
| `qt_update_card` | true | Kartu kecil selama jendela pergi untuk pembaruan. Memberi tahu bahwa pembaruan sedang berjalan. Tidak ditampilkan kalau jendelanya disembunyikan atau diperkecil. (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | Hanya pasang versi yang sudah terbit minimal (jam) / Beri jarak minimal sekian lama di antara dua pembaruan otomatis (jam) (1.7.7) |
| `update_unfinished` | `previous` | Kalau versi terbaru masih dibuat: `previous` = Ambil versi jadi terbaru (disarankan), `wait` = Tunggu versi terbaru, `early` = Ambil begitu file untuk PC ini ada (1.7.1) |
| `update_pending_minutes` | 15 | Selama sebuah versi sedang dibuat, periksa lagi setiap (menit) (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | Bahasa catatan perubahan ("" = Sama seperti program) / Catatan perubahan: tampilkan juga aplikasi HP / Catatan perubahan: tampilkan juga baris tentang tes baru (1.7.1) |
| `update_back_updates` | "stay" | Pembaruan otomatis setelah downgrade: `stay` = Mati, tetapi tetap beri tahu aku tentang versi baru / `quiet` = Mati, dan jangan cari versi baru / `keep` = Biarkan seperti adanya (bisa langsung menaikkan versi program lagi) (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | Salin pengaturan dan daftar sebelum downgrade / Simpan sekian banyak salinan ini, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | Setup yang kamu mulai sendiri boleh memperbarui program selagi berjalan: game tetap lanjut, program memulai ulang sendiri. Mati: Setup bertanya dan menutup program dulu, seperti sebelumnya. Game-nya lalu berhenti. / Tunggu Setup paling lama sekian (menit), 1–60 (1.7.3) |
| `autostart` | mati | mulai bersama PC (satu entri login per edisi) |
| `autostart_resume` | aktif | setelah mulai ulang, lanjutkan mode yang tadinya berjalan |
| `autostart_minimized` | aktif | mulai dalam keadaan diperkecil kalau dimulai bersama PC |
| `autostart_delay` | 60 | detik menunggu setelah login sebelum melanjutkan (0–900); juga menunggu Steam |
| `start_order` | `staged` | `staged` = jendela dan ringkasan dulu, sisanya satu per satu, `together` = semuanya sekaligus (2.0.4) |
| `start_wait_seconds` | `3` | `staged`: detik menunggu setelah ringkasan ada (0–120) |
| `start_pause_seconds` | `2` | `staged`: detik di antara dua bagian (0–60) |
| `start_limit_seconds` | `90` | `staged`: lanjut tanpa ringkasan setelah sekian detik ini (10–600) |
| `start_pages` | `quiet` | Halaman di belakang ringkasan: `quiet` = Bangun di saat tenang setelah mulai (disarankan) · `needed` = Hanya saat kubuka (menghemat memori) · `together` = Semuanya sebelum jendela muncul (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: Mouse harus diam selama ini sebelum halaman berikutnya (detik) (0–30) (2.5.6) |
| `close_action` | ask | yang dilakukan X pada jendela: `ask` (tanya), `tray` (tetap berjalan di sebelah jam) atau `quit` (keluar) |
| `minimize_to_tray` | mati | tombol perkecil juga menyembunyikan jendela di sebelah jam |
| `tray_always` | aktif | Selalu tampilkan ikon di sebelah jam selama program berjalan (1.8.7) |
| `tray_keep_shown` | aktif | Biarkan ikon tetap diaktifkan di pengaturan bilah tugas (2.7.0) |
| `remember_window` | aktif | buka lagi di monitor, tempat, dan ukuran yang sama, maksimal/layar penuh seperti terakhir kali |
| `stop_all_buttons` | `both` | Tombol di jendela (1.9.7): `both` = Keduanya (disarankan) / `stop` = Hanya "Hentikan semuanya" / `quit` = Hanya "Hentikan semua & keluar" / `none` = Tidak ada (tetap ada di menu di sebelah jam) |
| `stop_all_hold` | `manual` | Mulai otomatis sesudahnya: `manual` = Istirahat sampai aku memulai sesuatu (disarankan) / `minutes` = Istirahat selama waktu tertentu / `none` = Langsung diizinkan (sebuah jadwal bisa mulai lagi) |
| `stop_all_hold_minutes` | 60 | Menit istirahat |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | Apa yang dihentikan "Hentikan semuanya": `playtime` = Waktu bermain / `achievements` = Pencapaian / `free` = Free Packages / `cards` = Kartu trading / `tools` = Pasar, kunci, dan pembersihan lisensi / `events` = Pembantu acara / `pictures` = Memuat gambar toko / `scans` = Pencarian (katalog, daftar gratis, harga, wishlist) |
| `stop_all_ask` | `never` | Tanya sebelum menghentikan: `never` = Tidak pernah, satu klik cukup (disarankan) / `running` = Hanya selama ada yang berjalan / `always` = Selalu |
| `stop_quit_ask` | `never` | Tanya sebelum menghentikan dan keluar: `never` = Tidak pernah, satu klik cukup (disarankan) / `running` = Hanya selama ada yang berjalan / `always` = Selalu |
| `stop_quit_wait_seconds` | 15 | Detik untuk game berakhir dengan rapi saat keluar |
| `stop_quit_resume` | aktif | Mulai otomatis berikutnya melanjutkan apa yang tadi berjalan |
| `stop_quit_server` | aktif | Akhiri juga mode server yang berjalan di latar belakang |
| `ui_window` | `qt` | Python (1.5.8 sampai 2.2.7): jendela mana yang terbuka. Tanpa efek sejak 2.2.8, hanya ada jendela Qt |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8): desain, warna sendiri, dan cahaya yang berlari mengelilingi (tempat, gaya, warna, kecepatan, lebar …) |
| `rgb_sync` (2.0.9) | mati | Python: Sinkronkan pencahayaan PC dengan aplikasi. Eksperimental: belum diuji dengan perangkat RGB sungguhan. Berhasil atau tidak di tempatmu, tolong beri tahu kami lewat issue di GitHub. |
| `rgb_source` | `auto` | Koneksi: `auto` = Otomatis: OpenRGB, kalau tidak ada Windows, `openrgb` = Hanya OpenRGB, `windows` = Hanya Windows Dynamic Lighting |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | Alamat server OpenRGB / Port server OpenRGB |
| `rgb_effect` | `app` | Efek: `app` = Seperti di jendela, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | Warna: `app` = Seperti di jendela, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | Cara cahayanya dibagi: `device` = Setiap perangkat menampilkan satu putaran penuh, `chain` = Satu cahaya melewati semua perangkat, `same` = Semua lampu dengan warna yang sama |
| `rgb_when` | `always` | Kapan PC menyala warna-warni: `always` = Selalu, `window` = Hanya selama jendela ini di depan, `games` = Hanya selama ada game yang berjalan |
| `rgb_brightness` | 100 | Kecerahan (persen), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | Detik per putaran (0 = seperti di jendela) / Gambar per detik (30 disarankan) |
| `rgb_reverse` / `rgb_restore` | mati / aktif | Berjalan ke arah sebaliknya / Kembalikan pencahayaan lama sesudahnya |
| `rgb_skip` | [] | Perangkat yang ikut: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8): gulir halus, berhenti pada baris utuh, baris per gerigi roda, tinggi baris, ukuran teks |
| `qt_font` | `""` | Font – Font teks (3.6.1) |
| `qt_font_title` | `""` | Font – Font judul (3.6.1) |
| `qt_font_list` | `""` | Font – Font daftar (3.6.1) |
| `qt_font_mono` | `""` | Font – Font kode dan angka berjalan (3.6.1) |
| `font_folders` | `[]` | Font – Folder sendiri (3.6.1) |
| `font_web` | aktif | Font – Tampilkan font gratis yang bisa dimuat (3.6.1) |
| `font_shuffle` | `false` | Font – Ganti font secara acak (3.6.6) |
| `font_shuffle_every` | `1` | Font – Ganti setiap (3.6.6) |
| `font_shuffle_unit` | `"days"` | Font – Satuan (3.6.6) |
| `font_shuffle_from` | `"program"` | Font – Dari font mana (3.6.6) |
| `font_shuffle_parts` | `"one"` | Font – Apa yang berganti (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | Font – Jenis apa saja (3.6.6) |
| `font_shuffle_start` | `false` | Font – Juga setiap kali program dimulai (3.6.6) |
| `font_shuffle_fair` | `true` | Font – Tidak ada yang berulang sebelum semua mendapat giliran (3.6.6) |
| `font_shuffle_tell` | `true` | Font – Beri tahu sebentar font yang sekarang dipakai (3.6.6) |
| `font_favourites` | `[]` | Font – Favorit (3.6.6) |
| `font_sample` | `""` | Font – Teks uji Anda (3.6.6) |
| `font_sample_size` | `22` | Font – Teks uji Anda (px) (3.6.6) |
| `font_sample_list` | `false` | Font – Juga di daftar (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9): zoom daftar dan seluruh jendela dalam persen, menu dengan namanya |
| `qt_zoom_snap` | `true` | Langkah zoom pas pada baris utuh (disarankan) (3.0.5) |
| `qt_zoom_rows` | `1` | Baris lebih banyak atau lebih sedikit per langkah zoom (1 disarankan), 1–5 (3.0.5) |
| `review_top` | 8 | Kilas balik tahunan: Game di daftar tugas (3–12) (Python, 1.9.8) |
| `review_ach_runs` | aktif | Kilas balik tahunan: Hitung putaran yang hanya membuka pencapaian (Python, 1.9.8) |
| `review_names` | aktif | Kilas balik tahunan: Tampilkan nama game (juga di gambar yang disimpan) (Python, 1.9.8) |
| `review_humor` | aktif | Kilas balik tahunan: Surat referensi dengan kedipan mata (Python, 1.9.8) |
| `review_animate` | aktif | Kilas balik tahunan: Halaman dan stempel bergerak (Python, 1.9.8) |
| `review_remind` | aktif | Kilas balik tahunan: Ingatkan sekitar Tahun Baru (Python, 1.9.8) |
| `review_steam` | aktif | Kilas balik tahunan: Halaman dengan angka dari Steam Replay. Menanyakan Replay-mu ke Steam saat kamu membuka kilas balik tahunan. Tidak ada yang disimpan darinya. (2.6.8) |
| `review_steam_compare` | aktif | Kilas balik tahunan: Tampilkan angka aplikasi sendiri di sebelahnya (2.6.8) |
| `review_steam_months` | aktif | Kilas balik tahunan: Jam per bulan, dihitung oleh Steam (2.6.8) |
| `review_steam_top` | 5 | Kilas balik tahunan: Game yang paling sering dimainkan, dihitung oleh Steam (0–10) (2.6.8) |
| `review_steam_open` | `browser` | Kilas balik tahunan: Buka halaman Steam sendiri: `browser` = di browser, `steam` = di Steam (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / aktif | Python: Rasa luncuran: `direct` = Langsung mulai, berakhir lembut (disarankan), `soft` = Mulai dan berakhir lembut / Siapkan baris yang sudah digambar (gulir lebih halus, disarankan) (1.7.2) |
| `row_numbers` | aktif | Python: Beri nomor pada baris daftar game (hanya patokan saat menggulir, tidak mengurutkan apa pun) (1.7.6) |
| `test_appid` | 480 | game untuk tombol Tes |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | aktif / mati / mati | Tanya sebelum berganti / Tampilkan nama login / Izinkan juga akun yang loginnya tidak diingat (Steam lalu meminta kata sandi) |
| `account_after` | `none` (`same`, `last`) | Akun Steam – Setelah berganti: `none` = Jangan mulai apa pun, `same` = Lanjutkan yang tadi berjalan, `last` = Mulai yang terakhir berjalan di akun itu |
| `account_parts` | `lists, free, targets, library` | Terpisah untuk tiap akun: `lists` = Game yang selesai, `free` = Riwayat Free Packages, `targets` = Pengaturan waktu bermain dan pencapaian, `library` = Pengecualian dan filter pustaka |
| `account_start_steam` / `account_silent` / `account_go_online` | aktif / aktif / aktif | Mulai Steam lagi sesudahnya / Mulai Steam dalam keadaan diperkecil / Matikan mode offline Steam untuk akun ini |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | mati / 60 / 120 / 10 | Tutup paksa Steam kalau tidak mau menutup (simpanan cloud bisa tidak lengkap) / Lama menunggu sampai Steam tertutup (detik) / Lama menunggu login (detik) / Jumlah cadangan yang disimpan (0 = semua) |
| `shots_show` | `all` | Tangkapan layar: `all` = Semua gambar, `local` = Hanya yang belum diunggah, `uploaded` = Hanya yang sudah diunggah, `unlisted` = Hanya yang tidak ada di daftar Steam |
| `shots_sort` | `newest` | Tangkapan layar – Urutan: `newest` = Terbaru dulu, `oldest` = Terlama dulu, `largest` = Terbesar dulu, `smallest` = Terkecil dulu |
| `shots_double` / `workshop_double` | `open` / `web` | Klik dua kali: `open` = Tersisa, `folder` = Buka folder, `steam` = Pengelola tangkapan layar Steam / `web` = Halaman Workshop, `steam` = Buka di Steam, `folder` = Buka folder |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / aktif / mati | Lebar pratinjau dalam piksel / Baca saat halaman dibuka / Tampilkan semua akun Steam di PC ini |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / aktif / aktif | Ekspor: `zip` = Satu file ZIP, `folder` = Sebuah folder / Beri nama file menurut game dan tanggal / Satu folder per game |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Menambahkan gambar: `file` = Pakai tanggal file, `now` = Pakai tanggal hari ini / Kualitas JPG dalam persen / Sisi terpanjang dalam piksel (0 = sebesar yang diizinkan Steam) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Folder cadangan / Jumlah cadangan yang disimpan (0 = semua) |
| `workshop_show` / `workshop_titles` | `all` / aktif | Workshop: `all` = Semua item, `outdated` = Hanya yang menunggu pembaruan, `problems` = Hanya yang bermasalah, `orphan` = Hanya game yang tidak terpasang / Tanyakan nama dan versi terbaru ke Steam |
| `event_mode` | `remind` (`off`, `auto`) | Event Steam – Yang boleh dilakukan aplikasi: `off` = Tidak ada, `remind` = Hanya mengingatkanku (tidak mengubah apa pun di Steam), `auto` = Menelusuri antrean dan mengambil item gratis sendiri |
| `event_queue_type` | `new` (`soon`, `releases`) | Event Steam – Antrean yang mana: `new` = Baru untukmu, `soon` = Segera hadir, `releases` = Semua rilis baru |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | aktif / mati / aktif / aktif / aktif | Event Steam – Telusuri antrean penemuan kalau obral memberi sesuatu untuknya / Juga tanpa obral (tidak dapat apa-apa) / Ambil stiker gratis hari ini, kalau obralnya punya / Pesan di PC ini / Pesan di HP |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Event Steam – Jam di antara dua pengecekan [1–48] / Tidak sebelum jam ini (0–23) [0–23] / Antrean per hari paling banyak [1–10] / Jeda per game dalam detik [1–60] / Umumkan sekian hari sebelumnya (0 = hanya saat mulai) [0–14] / Peringatkan sekian hari sebelum berakhir (0 = tidak pernah) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Event Steam – Beri tahu aku tentang: `sale` = Mulainya obral besar, `open` = Item yang masih terbuka hari ini, `ending` = Akhir obral dengan item yang masih terbuka, `awards` = Steam Awards, `nextfest` = Next Fest dengan demo gratis, `fest` = Festival bertema |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | aktif / aktif / aktif / aktif / aktif | Game gratis di toko lain – Cari game gratis di toko lain / Periksa lagi sesaat setelah game yang diumumkan dimulai / Tampilkan juga game yang diumumkan / Pesan di PC ini / Pesan di HP |
| `gw_stores` | `epic, gog, prime` | Game gratis di toko lain – Toko: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | Game gratis di toko lain – Beri tahu aku tentang: `new` = game gratis baru, `ending` = penawaran yang segera berakhir, `next` = game yang diumumkan |
| `gw_hours` / `gw_end_hours` | 6 / 6 | Game gratis di toko lain – Periksa setiap (jam) [1–168] / "Segera berakhir" mulai (jam sebelum berakhir) [1–72] |
| `gw_prime_days` | 34 | Game gratis di toko lain – Simpan game Prime di daftar selama (hari) [7–120]. Amazon hanya menyebut hari sebuah game mulai, tidak pernah kapan berakhir. Setelah sekian hari ini game itu keluar dari daftar; mungkin saja masih tersedia. |
| `gw_extras` / `gw_hide_done` | mati / mati | Game gratis di toko lain – Tampilkan juga konten tambahan gratis (DLC) / Sembunyikan game yang sudah kupunya |
| `gw_country` | – | Game gratis di toko lain – Negara toko. Dua huruf, menentukan mata uangnya (DE = euro). |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | aktif / aktif / aktif / aktif | Kalender rilis – Pantau tanggal rilis di wishlist / Periksa lagi sesaat setelah jam rilis yang direncanakan / Pesan di PC ini / Pesan di HP |
| `cal_tell` | `soon, out, moved, dated` | Kalender rilis – Beri tahu aku tentang: `soon` = Segera rilis, `out` = Sudah rilis, `moved` = Tanggal dipindahkan, `dated` = Tanggal diumumkan |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | Kalender rilis – Ingatkan aku sekian hari sebelumnya [1–60] / Pengingat tambahan, hari sebelumnya (0 = tidak ada) [0–180] / Pengingat tidak sebelum (jam) [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | aktif / aktif / aktif / aktif | Kalender rilis – Juga DLC, soundtrack, dan perangkat lunak / Juga rilis Early Access / Juga game yang hanya punya bulan, kuartal, atau tahun / Juga game tanpa tanggal sama sekali |
| `cal_hours` / `cal_past_days` | 12 / 30 | Kalender rilis – Periksa setiap (jam) [1–168] / Simpan game yang sudah rilis di daftar selama (hari) [0–365] |
| `cal_view` | `month` | Kalender rilis – Kalender terbuka sebagai: `month` = Bulan, `list` = Daftar |
| `cal_week` | `auto` | Kalender rilis – Minggu dimulai pada: `auto` = Seperti di sistemmu, `monday` = Senin, `sunday` = Minggu |
| `gn_on` | aktif | Berita game-gamemu – Kumpulkan berita game-gameku (3.2.4) |
| `gn_games` | `all` | Berita game-gamemu – Lihat: `all` = semua game di pustaka / `played` = game yang pernah kumainkan / `recent` = game dari dua minggu terakhir (3.2.4) |
| `gn_notify` | `star` | Berita game-gamemu – Beri tahu aku tentang berita dari: `off` = tidak ada game / `star` = game berbintang / `recent` = game dari dua minggu terakhir dan yang berbintang / `played` = semua game yang pernah kumainkan / `all` = semua game (3.2.4) |
| `gn_tell` | `patch, news` | Berita game-gamemu – Beri tahu aku tentang: `patch` = Catatan patch / `news` = Berita / `press` = Media (3.2.4) |
| `gn_hours_recent` | 6 | Berita game-gamemu – Game berbintang dan dari dua minggu terakhir: setiap (jam) [1–168] (3.2.4) |
| `gn_hours_played` | 24 | Berita game-gamemu – Game lain yang pernah kumainkan: setiap (jam) [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | Berita game-gamemu – Semua sisanya: setiap (jam) [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | Berita game-gamemu – Pertanyaan ke Steam per jam paling banyak [10–1200] (3.2.4) |
| `gn_pause` | 2 | Berita game-gamemu – Jeda di antara dua pertanyaan (detik) [1–60] (3.2.4) |
| `gn_each` | 5 | Berita game-gamemu – Kiriman terbaru per game [1–20] (3.2.4) |
| `gn_keep_days` | 90 | Berita game-gamemu – Kiriman hilang dari daftar setelah (hari) [7–730] (3.2.4) |
| `gn_bundle` | 60 | Berita game-gamemu – Kumpulkan berita untuk satu pesan (menit, 0 = langsung) [0–1440] (3.2.4) |
| `gn_press` | mati | Berita game-gamemu – Juga artikel dari media (3.2.4) |
| `gn_guess` | aktif | Berita game-gamemu – Judul seperti "Update 1.2" dihitung sebagai catatan patch, juga tanpa tanda dari Steam (3.2.4) |
| `gn_translate` | aktif | Berita game-gamemu – Tampilkan teks terjemahan kalau ada (3.2.4) |
| `gn_open_reads` | aktif | Berita game-gamemu – Membuka kiriman menandainya sudah dibaca (3.2.4) |
| `gn_unread` | mati | Berita game-gamemu – Mulai dengan kiriman yang belum dibaca saja (3.2.4) |
| `gn_view` | `all` | Berita game-gamemu – Tampilkan dulu: `all` = Semuanya / `patch` = Catatan patch / `news` = Berita / `press` = Media (3.2.4) |
| `gn_desktop` | aktif | Berita game-gamemu – Pesan di PC ini (3.2.4) |
| `gn_phone` | aktif | Berita game-gamemu – Pesan di HP (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | aktif / aktif / aktif | Kawat jebakan – Pantau waktu bermain (disarankan) / Beri tahu aku kalau Steam tidak menambahkan waktu bermain / Beri tahu aku kalau aplikasi dan Steam menampilkan jam yang berbeda |
| `tripwire_minutes` | 120 | Kawat jebakan – Menit tanpa waktu bermain baru sebelum alarm (30–1440, disarankan 120) |
| `tripwire_diff_hours` | 3 | Kawat jebakan – Selisih yang diizinkan dalam jam (0,5–100, disarankan 3) |
| `tripwire_check_minutes` | 10 | Kawat jebakan – Tanya Steam setiap … menit (5–120, disarankan 10) |
| `tripwire_confirm` | 3 | Kawat jebakan – Pemeriksaan berturut-turut sebelum alarm (1–20, disarankan 3) |
| `tripwire_repeat_hours` | 24 | Kawat jebakan – Ingatkan aku tentang masalah yang sama setelah … jam (0 = tidak pernah, disarankan 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | aktif / aktif / aktif / aktif | Kawat jebakan – Pelajari seberapa terlambat Steam biasanya melapor, dan tunggu lebih lama kalau perlu (disarankan) / Beri tahu aku juga kalau sudah baik lagi / Pesan di PC ini / Pesan di HP |
| `tripwire_restart` | aktif | Kawat jebakan – Akhiri dan mulai ulang game yang tidak lagi dihitung Steam (2.8.6) |
| `tripwire_catch_up` | aktif | Kawat jebakan – Kejar waktu yang kurang di Steam (2.8.6) |
| `tripwire_tries` | 2 | Kawat jebakan – Percobaan per game sebelum aplikasi menyerah (2.8.6) |
| `tripwire_done_minutes` | 30 | Kawat jebakan – Game yang selesai: selisih yang diizinkan dalam menit (2.8.6) |
| `tripwire_ignore` | kosong | Kawat jebakan – Jangan pernah periksa game-game ini (AppID, dipisahkan koma) |
| `dice_state` | `any` | Main apa hari ini? – Game yang mana (2.8.0): `any` = semua, `new` = tidak pernah sungguh dimainkan, `started` = sudah dimulai, `forgotten` = terlupakan |
| `dice_players` | `any` | Main apa hari ini? – Siapa yang bermain: `any` = tidak masalah, `solo` = sendirian, `coop` = bersama (co-op), `couch` = di satu sofa, `multi` = multipemain |
| `dice_installed` / `dice_genres` | `any` / `[]` | Main apa hari ini? – Terpasang: `any`, `yes`, `no` / Genre |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | Main apa hari ini? – Tamat paling lama dalam … jam [0–500] / Tamat minimal dalam … jam [0–500] / Minimal … % ulasan positif [0–100]; 0 = tidak masalah |
| `dice_count` | 1 | Main apa hari ini? – Game per lemparan [1–6] |
| `dice_weight` | `equal` | Main apa hari ini? – Lebih sering keluar: `equal` = semua sama, `new` = jarang dimainkan, `reviews` = ulasannya bagus, `short` = cepat tamat, `forgotten` = lama tidak disentuh |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | Main apa hari ini? – “Tidak pernah sungguh dimainkan” sampai … jam [0–100] / “Terlupakan” setelah … hari tanpa bermain [1–3650] / Jangan ulangi … saran terakhir [0–500] |
| `dice_real` / `dice_free` / `dice_family` | aktif / aktif / aktif | Main apa hari ini? – Hitung hanya bermain sungguhan: kurangi waktu yang di-idle aplikasi ini / Juga game gratis / Juga game dari Steam Family |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | mati / mati / mati / mati / mati / aktif | Main apa hari ini? – Juga program / Juga alat / Juga demo / Juga soundtrack dan tambahan lain / Juga game yang detailnya kurang / Biarkan dadunya berguling |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | Kalkulator kejar-kejaran – Jamku per hari (3.0.8): `nonstop` = nonstop, `weeks` = seperti dua minggu terakhir, `own` = angka sendiri [1–24] |
| `chase_lead` | 1 | Kalkulator kejar-kejaran – Unggul sekian jam dianggap sudah menyalip |
| `chase_still` / `chase_same` / `chase_nonstop` | aktif / aktif / aktif | Kalkulator kejar-kejaran – Tampilkan kasus ini: Kalau dia berhenti / Kalau mereka lanjut seperti sebelumnya / Kalau dia menjalankannya 24/7 |
| `chase_sort` | `hours` | Kalkulator kejar-kejaran – Urutan: `hours` = jam terbanyak dulu, `soon` = paling cepat disalip dulu |
| `chase_refresh_hours` | 12 | Kalkulator kejar-kejaran – Baca lagi profil publik setelah … jam (0 = hanya dengan tombol) |
| `chase_game` / `chase_rivals` | 0 / `{}` | Kalkulator kejar-kejaran – Cari game (AppID) / Pemain |
| `dice_conds` / `dice_match` | `[]` / `all` | Main apa hari ini? – Syarat sendiri / Game dianggap cocok kalau memenuhi: `all` = semua syarat, `any` = minimal satu syarat |
| `dice_never` / `dice_last` | `[]` / `[]` | Main apa hari ini? – Tidak pernah disarankan (AppID) / Jangan ulangi … saran terakhir (AppID) |
| `awake_on` | aktif | Tidur PC – Jaga PC tetap menyala selama ada yang berjalan (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | Tidur PC – Tetap menyala untuk: `playtime` = Waktu bermain, `achievements` = Pencapaian, `free` = Free Packages, `cards` = Kartu trading |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | mati / aktif / mati / mati | Tidur PC – Biarkan layar tetap menyala juga / Juga selama ada yang hanya menunggu (game sendiri, jadwal, internet, Steam) / Juga selama hanya menunggu game baru / Juga saat memakai baterai |
| `awake_battery_min` | 30 | Tidur PC – Dengan baterai hanya sampai (persen) [5–100] |
| `inv_on` | mati | Tidak terlihat oleh teman – Sembunyikan aku dari teman saat game di-idle (3.2.9) |
| `inv_status` | `invisible` | Tidak terlihat oleh teman – Status saat idle: `invisible` = Tidak terlihat, obrolan tetap berfungsi (disarankan) / `offline` = Offline, tanpa obrolan (3.2.9) |
| `inv_after` | `before` | Tidak terlihat oleh teman – Status sesudahnya: `before` = Seperti sebelumnya (disarankan) / `online` = Online / `away` = Pergi / `busy` = Sibuk / `nothing` = Tetap tersembunyi (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | Tidak terlihat oleh teman – Sembunyikan aku saat: `playtime` = Waktu bermain / `achievements` = Pencapaian / `cards` = Kartu trading (3.2.9) |
| `inv_paused` | aktif | Tidak terlihat oleh teman – Tetap tersembunyi selama game dijeda (3.2.9) |
| `inv_own` | mati | Tidak terlihat oleh teman – Tampilkan aku saat aku bermain game sendiri (3.2.9) |
| `inv_delay` | 60 | Tidak terlihat oleh teman – Kembali setelah game terakhir (detik) [0–3600] (3.2.9) |
| `inv_respect` | aktif | Tidak terlihat oleh teman – Biarkan statusku kalau sementara itu aku mengubahnya (3.2.9) |
| `inv_strict` | mati | Tidak terlihat oleh teman – Mulai game hanya setelah aku tersembunyi (3.2.9) |
| `inv_window` | mati | Tidak terlihat oleh teman – Hanya pada jam tertentu (3.2.9) |
| `inv_from` | 8 | Tidak terlihat oleh teman – Dari (jam) [0–23] (3.2.9) |
| `inv_to` | 18 | Tidak terlihat oleh teman – Sampai (jam) [0–23] (3.2.9) |
| `inv_tell` | `trouble` | Tidak terlihat oleh teman – Pesan di PC dan HP: `trouble` = Hanya kalau ada yang salah / `all` = Setiap kali / `none` = Tidak pernah (3.2.9) |
| `after_action` | `none` | Tidur PC – Kalau semuanya selesai: `none` = Tetap menyala, `sleep` = Tidur, `hibernate` = Hibernasi, `shutdown` = Matikan |
| `after_parts` | `playtime, achievements, free, cards` | Tidur PC – Yang harus selesai |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | Tidur PC – Tidak ada orang di mouse dan keyboard selama (menit, 0 = jangan periksa) [0–240] / Hitung mundur untuk membatalkannya (detik) [30–3600] / "Nanti" menunggu (menit) [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | mati / aktif / mati | Tidur PC – Akhir jam sebuah jadwal dihitung sebagai selesai / Tunggu selama program lain membuat PC tetap menyala (film, unduhan) / Setiap kali (kalau tidak, hanya sekali, lalu tetap menyala lagi) |
| `after_window` / `after_from` / `after_to` | mati / 22 / 7 | Tidur PC – Hanya pada jam tertentu / Dari (jam) / Sampai (jam) |
| `after_desktop` / `after_phone` | aktif / aktif | Tidur PC – Pesan di PC ini / Pesan di HP |
| `cost_on` | aktif | Biaya listrik – Tampilkan biaya listrik (3.0.9) |
| `cost_watts` | 60 | Biaya listrik – Pemakaian daya PC saat idle (watt) [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | Biaya listrik – Harga per kWh [0–10000] / Mata uang (3.0.9) |
| `cost_anyway` | `never` | Biaya listrik – Apakah PC toh akan menyala?: `never` = Tidak, hanya menyala untuk idle, `hours` = Ya, pada jam tertentu, `always` = Ya, selalu (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | Biaya listrik – Toh menyala dari (jam) / Toh menyala sampai (jam) (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | Biaya listrik – Pada hari-hari ini: `0` = Sen, `1` = Sel, `2` = Rab, `3` = Kam, `4` = Jum, `5` = Sab, `6` = Min (3.0.9) |
| `cost_extra_watts` | 5 | Biaya listrik – Daya tambahan untuk idle selama PC toh menyala (watt) [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | Biaya listrik – Yang dihitung: `playtime` = Waktu bermain, `achievements` = Pencapaian (3.0.9) |
| `cost_main` | `month` | Biaya listrik – Angka besar: `today` = Hari ini, `week` = 7 hari terakhir, `month` = Bulan ini, `year` = Tahun ini, `all` = Semua yang tercatat (3.0.9) |
| `cost_night` | mati | Biaya listrik – Harga kedua pada jam tertentu (tarif malam) (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | Biaya listrik – Harga kedua per kWh [0–10000] / Harga kedua dari (jam) / Harga kedua sampai (jam) (3.0.9) |
| `net_watch` | aktif | Internet terputus – Sadari saat internet hilang (disarankan) (2.5.1) |
| `net_check_minutes` | 1 | Internet terputus – Periksa setiap … menit apakah internet ada (1–60, disarankan 1) (2.5.1) |
| `net_compare` | aktif | Internet terputus – Bandingkan dengan Steam sesudahnya (disarankan) (2.5.1) |
| `net_compare_minutes` | 120 | Internet terputus – Beri Steam sekian menit untuk melapor (30–720, disarankan 120) (2.5.1) |
| `net_catch_up` | aktif | Internet terputus – Kejar waktu bermain dan pencapaian yang kurang (disarankan) (2.5.1) |
| `net_min_minutes` | 2 | Internet terputus – Laporkan gangguan hanya mulai sekian menit (0–120, disarankan 2) (2.5.1) |
| `net_note_back` | aktif | Internet terputus – Beri tahu aku saat internet kembali (disarankan) (2.5.1) |
| `net_note_result` | aktif | Internet terputus – Beri tahu aku apa hasil perbandingannya (disarankan) (2.5.1) |
| `net_board` | aktif | Internet terputus – Tampilkan hasilnya sekali sebagai papan di aplikasi HP (disarankan) (2.5.1) |
| `net_desktop` | aktif | Internet terputus – Pesan di PC ini (2.5.1) |
| `net_phone` | aktif | Internet terputus – Pesan di HP (2.5.1) |
| `net_keep` | aktif | Internet terputus – Simpan riwayat putus internet. Setiap gangguan ditulis ke basis data cache PC ini dengan awal, akhir, dan lamanya, serta apa yang ditemukan perbandingan dengan Steam. PC dan HP menampilkannya di bawah "Internet dan alamat IP". (2.8.5) |
| `net_keep_days` | 365 | Internet terputus – Simpan catatan selama (hari). 0 = selamanya. Paling banyak 5.000 gangguan terbaru yang disimpan. (2.8.5) |
| `net_keep_short` | aktif | Internet terputus – Catat juga gangguan singkat yang tanpa pesan (2.8.5) |
| `net_public_ip` | aktif | Internet terputus – Cari alamat di internet. Bertanya kepada Cloudflare dari alamat mana PC ini datang, dan hanya selama ada yang melihat ringkasannya di PC atau di HP. Tidak ada hal lain yang dikirim. (2.8.5) |

## Pustaka
| Kunci | Bawaan | Arti |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | aktif | apa yang dihitung sebagai pustaka |
| `include_demos` | mati | Demo. Mati: tidak ada demo yang mendapat waktu bermain, bagaimanapun cara menjalankannya. Steam sendiri yang menentukan mana demo, bukan namanya. (4.0.6) |
| `include_unclear` | mati | Judul yang tidak dijelaskan Steam. Steam tidak mengatakan apakah ini demo. Selama ini mati, judul tersebut tidak mendapat waktu bermain. (4.0.6) |
| `extra_appids` | kosong | AppID yang ditambahkan secara manual |
| `excluded` | game anti-cheat | tidak pernah dimulai |
| `hidden_games` | `[]` | Game tersembunyi (AppID) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | Sembunyikan di: `library` = Waktu bermain dan pencapaian, `tools` = Statistik, laporan, dan alat, `files` = Save game, tangkapan layar, dan Workshop, `phone` = Aplikasi HP, suara, dan AI (3.2.2) |
| `hide_running` | mati | Tampilkan game tersembunyi selama berjalan (3.2.2) |
| `hide_alone` | mati | Jangan idle game tersembunyi dan jangan buka pencapaiannya (3.2.2) |
| `hide_sums` | aktif | Hitung game tersembunyi dalam total dan kemajuan (3.2.2) |
| `hide_note` | aktif | Tampilkan di bawah daftar berapa game yang disembunyikan (3.2.2) |
| `auto_refresh_minutes` | 3 | muat ulang pustaka selama berjalan, 0 = mati |
| `watch_for_new_games` | aktif | siaga, bukan berakhir |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | aktif / aktif / aktif | Gambar game – Tampilkan gambar di daftar pustaka / Cari gambar game yang lebih baru di Steam / Isi yang kosong dari SteamGridDB (1.6.8) |
| `sgdb_key` | kosong | Kunci SteamGridDB. Gratis: masuk di sana dengan Steam dan salin kuncinya dari halaman API. Kuncinya disimpan terenkripsi. |
| `pic_sgdb_style` | `any` | Gaya gambar SteamGridDB: `any` = Nilai terbaik, gaya apa pun, `alternate` = Gambar lain, `blurred` = Latar belakang buram, `white_logo` = Logo putih, `material` = Datar dan sederhana, `no_logo` = Tanpa logo |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | mati / mati | Izinkan gambar lelucon / Izinkan gambar yang ditandai dewasa |
| `pic_retry_days` | 14 | Cari lagi gambar yang kurang setelah (hari), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | aktif / aktif / 256 | Python: Baca semua gambar tersimpan ke memori setelah program dimulai (disarankan) / Ambil diam-diam gambar yang kurang untuk seluruh pustaka dari Steam (disarankan) / Memori untuk gambar (MB, 256 disarankan), 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | aktif | Tampilkan gambar juga di pencarian toko dan Free Packages (1.7.4) |
| `spic_on` / `spic_paused` | mati / mati | Gambar dari seluruh toko Steam / Kamu jeda (1.7.4) |
| `spic_scope` | `store` | Gambar yang mana: `store` = Seluruh toko (pustaka dan wishlist dulu), `library` = Hanya pustakaku, `wishlist` = Hanya wishlist-ku (1.7.4) |
| `spic_size` | `normal` | Ukuran gambar: `small` = Kecil, 231 x 87 (masing-masing sekitar 12 KB), `normal` = Normal, 460 x 215 (masing-masing sekitar 42 KB, disarankan), `large` = Besar, 920 x 430 (masing-masing sekitar 95 KB) (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | aktif / aktif / aktif / aktif / aktif / aktif | Gambar game / Gambar DLC / Gambar demo / Gambar perangkat lunak / Semua yang lain (soundtrack, video, mod, perangkat keras) / Juga yang belum rilis (1.7.4) |
| `spic_min_reviews` | 0 | Hanya game dengan minimal sekian ulasan (0 = semua) (1.7.4) |
| `spic_folder` | "" | Tempat menyimpan gambar-gambar ini (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | Ruang untuk gambar-gambar ini paling banyak (GB, 0 = tanpa batas) / Selalu sisakan sekian ruang kosong di drive (GB) (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | Gambar pada saat yang sama (6 disarankan) / Gambar per detik paling banyak (20 disarankan, meringankan server Steam) / Batas kecepatan (Mbit/s, 0 = tidak ada) (1.7.4) |
| `spic_when` | `always` | Kapan dimuat: `always` = Selalu, di latar belakang (disarankan), `idle` = Hanya kalau aplikasi tidak sedang mengerjakan hal lain, `window` = Hanya pada jam tertentu (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | Dari (jam, 0–23) / Sampai (jam, 0–23) (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | aktif / 90 | Jeda selama aku bermain (disarankan) / Cari gambar yang berubah setelah (hari, 0 = tidak pernah) (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | aktif / aktif / aktif / aktif / aktif | Steam Family (game pinjaman) (1.6.9) – Baca Steam Family / Keluarga (pinjaman) / Tampilkan juga game yang bisa dipinjam dan belum pernah kumainkan / Tampilkan kolom "Pemilik" di pustaka / Baca siapa memainkan game apa dan kapan |
| `family_idle` / `family_achievements` | mati / mati | Idle game pinjaman (waktu bermain) / Buka pencapaian di game pinjaman |
| `family_quiet_days` | 14 | Biarkan sebuah game kalau orang lain memainkannya dalam … hari terakhir (0 = mati) [0–365] |
| `family_min_copies` | 1 | Hanya game yang dimiliki keluarga minimal … kali [1–6] |
| `family_max_parallel` | 0 | Game pinjaman pada saat yang sama (0 = tanpa batas tambahan) [0–32] |
| `family_guard_own_days` | 0 | Biarkan juga game milikku yang dibagikan kalau orang lain memainkannya dalam … hari terakhir (0 = mati) [0–365] |
| `family_skip_members` | kosong | Jangan pernah idle game milik orang-orang ini (Nama atau SteamID64, dipisahkan koma) |
| `family_refresh_hours` | 24 | Tanya Steam lagi setelah … jam [1–720] |

## Waktu bermain
| Kunci | Bawaan | Arti |
|---|---|---|
| `skip_above_hours` | 100 | target waktu bermain, 0 = tanpa target |
| `hours_per_game` | 12 | batas atas per putaran, 0 = tidak ada |
| `max_parallel` | 30 | game sekaligus (1–32) |
| `slot_share` | mati | Pakai tempat pencapaian yang kosong untuk waktu bermain |
| `slot_share_total` | 32 | Tempat untuk kedua mode bersama-sama (1–32) |
| `slot_share_pick` | `most_left` | Game mana yang memberi tempat: `most_left` = Paling jauh dari targetnya / `least_left` = Paling dekat ke targetnya / `newest` = Terakhir dimulai / `longest_run` = Berjalan paling lama |
| `slot_share_same_game` | aktif | Kalau game yang menunggu sendiri sedang idle, game itu memakai tempatnya sendiri |
| `playlist_active` | `""` | Yang berjalan (2.0.8): `""` = Seluruh pustaka / `@paid` = Hanya game berbayar / `@free` = Hanya game gratis / `@free_first` = Game gratis dulu, lalu game berbayar / `@paid_first` = Game berbayar dulu, lalu game gratis / `@touch` = Mainkan setiap game beberapa menit (3.0.3) / `id` = Playlist |
| `playlists` | `[]` | Playlist: `name`, `games` (≤ 32), `goal` = `endless` (sampai kamu menghentikannya) / `total` (sampai setiap game punya X jam) / `each` (X jam per game, lalu berhenti) / `app` (target dari pengaturan), `hours`, `parallel` (Game pada saat yang sama (0 = otomatis)), `order` = `list` (seperti di daftar ini) / `app` (seperti yang dipilih di atas pustaka), `excluded` (Jalankan juga game dari daftar pengecualian) |
| `playlist_paid` | `goal: app` | Hanya game berbayar: `goal`, `hours`, `parallel`, `unsold` (Juga game yang tidak dijual Steam lagi (harga tidak diketahui)) |
| `playlist_split` | `goal: app` | Game gratis dulu, lalu game berbayar / Game berbayar dulu, lalu game gratis / Hanya game gratis: `goal`, `hours`, `parallel`, `fill` (Biarkan tabel bawah memakai tempat yang dibiarkan kosong oleh tabel atas), `unknown` (Game tanpa harga), `family` (Game pinjaman dari keluarga) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | Mainkan setiap game beberapa menit: Menit per game, 1–600 (3.0.3) |
| `touch_games` | `all` | Game yang mana: `all` = Semua game bersama-sama / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | Menit tambahan, 0–30. Steam menghitung menit utuh dan sedikit terlambat. Dengan cadangan kecil, targetnya pasti tercapai. (3.0.3) |
| `touch_parallel` | `0` | Mainkan setiap game beberapa menit: Game pada saat yang sama (0 = otomatis), 0–32 (3.0.3) |
| `run_save_restart` | `all` | Kalau kamu menyimpan selagi game berjalan: `all` = Hentikan semua game, lalu mulai lagi / `needed` = Mulai ulang hanya game yang waktunya berubah. Untuk pengaturan yang punya tombol Simpan. Waktu berjalannya game tetap dihitung, bagaimanapun caranya. (3.1.6) |
| `plan_active` | `""` | Rencana yang dijalankan: `id` (3.1.7) |
| `plans` | `[]` | Sebuah rencana terdiri dari blok-blok yang berjalan satu demi satu. Setiap blok menentukan game yang mana, berapa lama, dan dalam urutan apa. `name`, `blocks`: `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | Daftar pertama di sebuah tampilan: `all` = Semua / `open` = Tersisa / `done` = Selesai / `skipped` = Dilewati (3.0.3) |
| `list_start_when` | `switch` | Kapan dipilih: `switch` = Setiap kali kamu berpindah ke sebuah tampilan / `start` = Hanya saat program dimulai, setelah itu setiap tampilan mengingat daftarnya (3.0.3) |
| `list_start_playtime` | `""` | Daftar pertama di sebuah tampilan – Waktu bermain: `""` = Sama seperti semua tampilan (3.0.3) |
| `list_start_achievements` | `""` | Daftar pertama di sebuah tampilan – Pencapaian: `""` = Sama seperti semua tampilan / `checked` = Diperiksa (3.0.3) |
| `list_start_free` | `""` | Daftar pertama di sebuah tampilan – Free Packages: `""` = Sama seperti semua tampilan (3.0.3) |
| `slot_share_resume` | `first` | Game yang dijeda berlanjut: `first` = dulu, sebelum yang lain / `queue` = dalam urutan normal |
| `slot_share_batch` | 1 | Beri tempat begitu sekian game menunggu |
| `slot_share_wait_minutes` | 60 | … atau setelah menunggu sekian menit (0 = tidak pernah) |
| `slot_share_keep_minutes` | 5 | Jangan jeda game yang selesai dalam (menit) |
| `slot_share_min_run_minutes` | 0 | Biarkan setiap game berjalan minimal (menit) |
| `slot_share_return_seconds` | 30 | Kembalikan tempatnya setelah (detik) |
| `slot_share_slow_minutes` | 30 | Membuka dianggap lambat mulai dari (menit per game) |
| `slot_share_slow_max` | 0 | Pembukaan lambat pada saat yang sama (0 = tanpa batas tambahan) |
| `playtime_order` | `least_left` | urutan |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / kosong | target harga per jam |
| `paid_on` | mati | Harga yang dibayar – Baca riwayat pembelian secara otomatis (3.3.0) |
| `paid_days` | 1 | Harga yang dibayar – Baca lagi setelah sekian hari [1–30] (3.3.0) |
| `paid_else` | `regular` | Harga yang dibayar – Game tanpa pembelian yang diketahui: `regular` = Pakai harga normal Steam / `current` = Pakai harga Steam hari ini / `none` = Lewati (3.3.0) |
| `paid_split` | `price` | Harga yang dibayar – Beberapa game dalam satu pembelian: `price` = Bagi menurut harga normal / `even` = Bagi rata (3.3.0) |
| `paid_dlc` | mati | Harga yang dibayar – Tambahkan DLC dan soundtrack ke harga game-nya (3.3.0) |
| `paid_gifts` | aktif | Harga yang dibayar – Hitung hadiah untuk orang lain sebagai pengeluaran (3.3.0) |
| `paid_ingame` | aktif | Harga yang dibayar – Hitung pembelian di dalam game sebagai pengeluaran (3.3.0) |
| `paid_guard` | aktif | Harga yang dibayar – Perlindungan pengembalian dana dihitung dari hari pembelian yang sebenarnya (3.3.0) |
| `paid_tell` | `deadline, cheaper` | Harga yang dibayar – Beri tahu aku tentang: `deadline` = Masa pengembalian segera berakhir / `cheaper` = Game yang masih bisa kukembalikan jadi lebih murah (3.3.0) |
| `paid_tell_days` | 2 | Harga yang dibayar – Beri tahu aku sekian hari sebelum tenggat [1–13] (3.3.0) |
| `paid_cheaper` | 20 | Harga yang dibayar – Beri tahu aku mulai dari sekian persen lebih murah [1–90] (3.3.0) |
| `paid_desktop` | aktif | Harga yang dibayar – Pesan di PC ini (3.3.0) |
| `paid_phone` | aktif | Harga yang dibayar – Pesan di HP (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | waktu tamat sebagai target (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | Akses IGDB, kolom pustaka, hari sampai IGDB ditanya lagi (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | aktif / 14 / 2.0 | perlindungan pengembalian dana |
| `licence_check` / `licence_retry_days` | aktif / 7 | Lewati game tanpa lisensi / Tanya Steam lagi setelah (hari) [1–365] (1.7.5) |
| `dlc_check` | aktif | Lewati pencapaian dari DLC yang tidak ada di akun (2.4.5) |
| `dlc_archived` | aktif | Lewati juga pencapaian yang diarsipkan (2.4.5) |
| `dlc_button` | aktif | Tampilkan "DLC yang kurang" di atas daftar (2.4.5) |
| `dlc_prices` | aktif | Cari tahu harga DLC yang kurang (2.4.5) |
| `dlc_retry_days` | 7 | Periksa game seperti itu lagi setelah (hari) (2.4.5) |
| `dlc_click_minutes` | 10 | Periksa lagi setelah sebuah DLC dibuka di Steam (menit) (2.4.5) |
| `dlc_price_hours` | 24 | Simpan harga DLC yang kurang selama (jam) (2.4.5) |
| `achs_on` | aktif | Halaman "Set" di jendela pencapaian (2.5.9) |
| `achs_run` | aktif | Mode otomatis mematuhi target (2.5.9) |
| `achs_goal` | 100 | Target per set (%) (2.5.9) |
| `achs_goal_dlc` | 100 | Target per set DLC (%) (2.5.9) |
| `achs_pick` | common | Mana yang didahulukan di bawah 100 %: `common` = Paling umum dulu (disarankan), `rare` = Paling langka dulu, `order` = Sesuai urutan game, `random` = Acak (2.5.9) |
| `achs_sort` | steam | Urutan set: `steam` = Seperti di Steam, `name` = Menurut nama, `least` = Kemajuan terkecil dulu, `most` = Kemajuan terbesar dulu, `size` = Set terbesar dulu (2.5.9) |
| `achs_show` | semua | Set yang tampil pertama: `all` = Semua set, `open` = Masih tersisa, `done` = Mencapai target, `closed` = Tak terjangkau (2.5.9) |
| `achs_single` | aktif | Juga untuk game dengan satu set saja (2.5.9) |
| `achs_column` | aktif | Kolom "Set" di daftar pencapaian (2.5.9) |
| `achs_english` | mati | Nama set dalam bahasa Inggris (2.5.9) |
| `pause_when_playing` / `pause_ignore` | aktif / kosong | jeda selama kamu bermain |
| `limit_watch` | aktif | Beri tahu aku saat aku memulai game sendiri dan semua tempat dari Steam terisi (1.9.9) |
| `limit_watch_action` | `room` | Apa yang terjadi kemudian: `tell` = Beri tahu aku saja / `room` = Beri tahu aku, dan satu game idle memberi tempat |
| `limit_watch_pick` | `most_left` | Game mana yang memberi tempat: `most_left` = Paling jauh dari targetnya / `least_left` = Paling dekat ke targetnya / `newest` = Terakhir dimulai / `longest_run` = Berjalan paling lama |
| `limit_watch_total` | 32 | Dianggap penuh kalau lebih dari sekian game (1–32) |
| `limit_watch_seconds` | 5 | Periksa setiap (detik) |
| `limit_watch_after_seconds` | 0 | Hanya setelah game-ku berjalan selama (detik) |
| `limit_watch_repeat_minutes` | 0 | Ingatkan aku setiap (menit, 0 = sekali per game) |
| `limit_watch_desktop` | aktif | Pemberitahuan di PC ini |
| `limit_watch_phone` | aktif | Pesan di aplikasi HP |
| `limit_watch_room_default` | aktif | Peralihan sekali saja ke `room` (2.1.7) sudah dilakukan |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | aktif / `pause` (`notify`) / `playtime, achievements, cards` | Bermain di perangkat lain |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | Detik di antara dua pemeriksaan / Menit menunggu setelah game berakhir / Lanjutkan setelah sekian menit tanpa jawaban (0 = terus menunggu) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | aktif / aktif / mati / kosong | Tanya perangkat Steam-ku yang sedang masuk (login Steam) / Tanya profil Steam (kunci Web API) / Hitung juga game non-Steam (hanya daftar perangkat) / Perangkat yang tidak dihitung |
| `rank_card` | aktif | Tampilkan pemburu peringkat di halaman statistik (1.9.5) |
| `rank_cards_first` | aktif | Tampilkan kartu angka di atas pemburu peringkat (3.0.1) |
| `rank_view` | `all` | Hitung mundur dan target untuk: `all` = Semuanya / `paid` = Hanya game berbayar / `known` = Dihitung Steam (2.4.9) |
| `rank_table` | aktif | Tampilkan tabel "semua / hanya game berbayar" (2.4.9) |
| `rank_goal_mode` | `list` | Target: `list` = dari sebuah daftar / `step` = setiap sekian jam |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | Daftar target. Dipisahkan titik koma, 50k juga boleh. Sebuah nama menjadikannya saingan: Teman = 40k. Saingan dihitung di kedua mode. |
| `rank_step_hours` | 2000 | Satu target setiap … jam |
| `rank_step_rows` | 5 | Berapa banyak yang ditampilkan |
| `rank_far_goal` | 100000 | Target kedua di sebelahnya, dalam jam (0–100000000). Target jauh dengan hitung mundurnya sendiri, di sebelah hitung mundur untuk langkah berikutnya. 0 mematikannya; begitu tercapai, ia menghilang. |
| `rank_stripes` | `rows` | Beri arsiran pada daftar tempat dan target: `rows` = setiap baris kedua / `columns` = setiap kolom kedua / `both` = baris dan kolom / `off` = tidak sama sekali (3.0.1) |
| `rank_clock` | `seconds` | Hitung mundur: `seconds` = sampai detik / `minutes` = sampai menit / `days` = dalam hari |
| `rank_titles` | aktif | Tampilkan gelar peringkatku |
| `rank_decimals` | 3 | Angka desimal total waktu bermain (0–20). Untuk angka besar di halaman statistik dan di aplikasi HP; kartu kecil tetap ringkas. Steam sendiri hanya menghitung menit, semua yang lebih halus dihitung langsung oleh program. Jamnya berhenti di nanodetik: ps, fs, dan as di bawahnya murni pertunjukan. |
| `rank_split` | aktif | Mulai 4 desimal, pecah menjadi jam, menit, detik, milidetik, dan seterusnya |
| `rank_live_rate` | 10 | Pembaruan per detik selama dipecah (1–30) |
| `rank_days` | `total` | Ubah total waktu bermain menjadi hari di bawahnya: `total` = Hari dengan desimal (730,4 hari) / `split` = Hari, jam, menit, dan detik / `off` = Mati |
| `rank_pace` | `auto` | Tempo: `auto` = otomatis / `measured` = diukur oleh aplikasi / `two_weeks` = dua minggu terakhir dari Steam / `plan` = kasus terbaik (semua tempat siang dan malam) |
| `rank_window_days` | 7 | Ukur selama … hari terakhir |
| `rank_min_hours` | 12 | Percayai pengukuran setelah … jam |
| `rank_history_days` | 0 | Simpan riwayat pengukuran selama … hari. 0 = selamanya. Riwayatnya satu angka per jam, belakangan satu per hari. |
| `rank_count_free` | aktif | Hitung game gratis |
| `rank_count_apps` | aktif | Hitung program |
| `rank_count_tools` | aktif | Hitung alat (4.0.6) |
| `rank_count_family` | mati | Hitung game keluarga yang dipinjam |
| `rank_paid_unsold` | mati | Hitung game yang tidak dijual lagi sebagai berbayar (2.4.9) |
| `rank_ladder` | mati | Tanyakan tempatku ke Steam Ladder. Mengirim Steam ID dan kuncimu ke steamladder.com, tidak ada yang lain. Semua yang di atas berfungsi tanpa ini. (2.1.2) |
| `ladder_key` | `""` | Kunci Steam Ladder. Berasal dari akunmu di steamladder.com. Disimpan terenkripsi. |
| `rank_ladder_area` | `country` | Tampilkan saingan dari: `country` = negaraku / `region` = wilayahku (3.0.0) / `world` = seluruh dunia |
| `rank_ladder_minutes` | 10 | Muat lagi angka dari Steam Ladder setiap … menit. 0 = hanya dengan tombol. (3.0.0) |
| `rank_ladder_rows` | 5 | Berapa saingan yang ditampilkan |
| `rank_ladder_patron` | mati | Saya pendukung Steam Ladder di Patreon. Steam Ladder kemudian memperbarui profilmu sendiri setiap jam. Aplikasi tidak lagi memicunya, hanya memuat angkanya. (4.0.7) |
| `rank_ladder_refresh` | aktif | Minta Steam Ladder membaca lagi profilku sebelum bertanya. Tanpa ini, tempatmu bisa berdasarkan jam yang sudah lama. Paling sering setiap 4 jam. (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | Minta jam bermainku dibaca lagi setiap … jam. Pada waktu tetap, dihitung dari tengah malam. 4 = pukul 0, 4, 8, 12, 16, dan 20. Kalau Steam Ladder menolak, aplikasi mencoba lagi setiap menit. (3.0.0) |
| `rank_places` | aktif | Tampilkan tempat berikutnya, juga jauh di bawah 100 besar (2.9.2) |
| `rank_place_rows` | 5 | Berapa tempat berikutnya yang ditampilkan (2.9.2) |
| `rank_place_step` | 0 | Jarak di antara tempat. 1 = setiap tempat satu per satu. 0 = otomatis: angka bulat yang cocok dengan tempatmu. (2.9.2) |
| `rank_place_since` | `day` | Bandingkan tempatku dengan: `day` = hari sebelumnya, `week` = seminggu lalu, `month` = sebulan lalu, `start` = pemeriksaan paling pertama (2.9.2) |
| `party_on` | aktif | Rayakan saat total waktu bermain mencapai sebuah target (3.0.7) |
| `party_goals` | `20000` | Target yang dirayakan. Pisahkan dengan ; dan beri nama kalau mau: 20k; Setengah jalan = 50000 (3.0.7) |
| `party_source` | `own` | Yang dirayakan: `own` = hanya target-target ini / `countdown` = target dari hitung mundur / `both` = keduanya (3.0.7) |
| `party_view` | `all` | Total yang dihitung: `all` = Semuanya / `paid` = Hanya game berbayar / `known` = Dihitung Steam (3.0.7) |
| `party_late_days` | 7 | Susulkan perayaan paling lambat … hari kemudian. Untuk target yang terlewati sebelum aplikasi bisa merayakannya. 0 = tidak pernah. (3.0.7) |
| `party_show` | `note` | Di PC: `note` = catatan kecil dengan tombol / `open` = langsung gambarnya, kalau jendelanya di depan / `off` = tidak ada, hanya satu baris di statistik (3.0.7) |
| `party_animate` | aktif | Taburkan sedikit konfeti (3.0.7) |
| `party_wait_play` | aktif | Tunggu selama aku bermain (3.0.7) |
| `party_quiet` | aktif | Tunggu selama jam tenang (3.0.7) |
| `party_quiet_from` | 22 | Tenang dari (jam) (3.0.7) |
| `party_quiet_to` | 8 | Tenang sampai (jam) (3.0.7) |
| `party_phone` | aktif | Beri tahu juga aplikasi HP (3.0.7) |
| `party_humor` | aktif | Satu kalimat datar di bawah angkanya (3.0.7) |
| `party_pic_form` | `wide` | Format: `wide` = lebar (1920 × 1080) / `square` = persegi (1080 × 1080) / `story` = tegak (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | Warna: `auto` = seperti jendela / `dark` = gelap / `light` = terang (3.0.7) |
| `party_pic_name` | – | Nama di gambar. Biarkan kosong untuk gambar tanpa nama. (3.0.7) |
| `party_pic_date` | aktif | Tanggal di gambar (3.0.7) |
| `party_pic_days` | aktif | Hari tanpa jeda di gambar (3.0.7) |
| `party_pic_games` | aktif | Jumlah game di gambar (3.0.7) |

## Pencapaian
| Kunci | Bawaan | Arti |
|---|---|---|
| `achievements_max_parallel` | 1 | game sekaligus |
| `achievements_max` | 0 | paling banyak per game, 0 = semua |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | jeda di antara pencapaian |
| `achievements_natural` | mati | yang umum dulu |
| `ach_pace_mode` | `manual` | Urutan dan jeda: `manual` = Manual (jeda sendiri dalam detik) / `global` = Dari persentase dunia / `friend` = Seperti profil publik seorang teman |
| `ach_pace_basis` | `game` | Waktu diatur sebagai `game` = jam per game / `achievement` = rata-rata menit per pencapaian |
| `ach_pace_hours` | 10 | Jam untuk semua pencapaian sebuah game |
| `ach_pace_minutes` | 15 | Menit per pencapaian (rata-rata) |
| `ach_pace_even_share` | 25 | Bagian waktu yang disebar merata (%) |
| `ach_pace_jitter` | 30 | Variasi acak setiap jeda (± %) |
| `ach_pace_min_gap_seconds` | 20 | Jeda terpendek (detik) |
| `ach_pace_max_gap_minutes` | 180 | Jeda terpanjang (menit, 0 = tanpa batas) |
| `ach_pace_first_delay_minutes` | 5 | Tunggu sebelum pencapaian pertama (menit) |
| `ach_pace_friend` | – | Teman (SteamID64, tautan profil, atau nama pilihan) |
| `ach_pace_friend_speed` | 1 | Kecepatan (2 = dua kali lebih cepat dari teman) |
| `ach_pace_missing` | `global` | Pencapaian yang tidak dimiliki teman: `global` = buka sesudahnya menurut persentase dunia / `blend` = buka di sela-selanya, sesuai persentase dunia / `skip` = biarkan terkunci |
| `ach_pace_fallback` | `global` | Kalau profilnya tidak menampilkan apa pun untuk sebuah game: `global` = pakai persentase dunia / `skip` = biarkan gamenya |
| `ach_pace_more` | – | Profil lain (dipisahkan koma) (2.5.4) |
| `ach_pace_pick` | `first` | Kalau ada beberapa profil: `first` = ambil yang pertama cocok / `most` = ambil yang pencapaiannya terbanyak (2.5.4) |
| `ach_pace_take` | `both` | Ambil dari profil: `both` = urutan dan jeda / `order` = hanya urutannya (2.5.4) |
| `ach_pace_stretch` | `speed` | Lamanya sebuah game: `speed` = seperti di profil, diubah oleh kecepatannya / `total` = rentangkan atau mampatkan ke waktu yang diatur di bawah (2.5.4) |
| `ach_pace_min_cover` | 20 | Pencapaian dengan waktu buka yang harus ada di profil (%, 0 = bebas) (2.5.4) |
| `ach_pace_max_bulk` | 50 | Lewati sebuah profil kalau lebih dari ini datang dalam satu saat (%, 100 = tidak pernah) (2.5.4) |
| `ach_pace_keep_days` | 30 | Simpan templat (hari, 0 = tanya Steam setiap kali) (2.5.4) |
| `ach_pace_night` | mati | Jangan buka apa pun di malam hari (2.5.4) |
| `ach_pace_night_from` | 23 | Tenang dari (jam) (2.5.4) |
| `ach_pace_night_to` | 7 | Tenang sampai (jam) (2.5.4) |
| `ach_pace_night_spread` | 45 | Lanjut secara acak sampai … menit setelah malam berakhir (2.5.4) |
| `ach_pace_games` | – | Profil sendiri untuk game ini (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | 100 % tercepat: urutan (`effort`, `rarest`, `open`, `progress`, `hours`), pencapaian tersisa paling banyak, persentase terendah, kemajuan terendah, game mana yang dilewati, bobot pencapaian langka |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | Berapa lama persentase dunia tetap segar, game yang dibaca pada saat yang sama, jeda di antara dua permintaan |
| `ach_guide_*` | `steam` | Pencarian panduan: situs (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), alamat sendiri, kata tambahan, frasa persis, urutan di Steam |
| `ach_chart_*` | 90, `day`, `auto` | Grafik: periode dalam hari (0 = semuanya), batang per `day`/`week`/`month`/`year`, sumber, skala logaritmik, total berjalan |
| `ach_count_library` | aktif | hitung setiap pencapaian di pustaka |
| `ach_count_steam` | aktif | hitung seperti profil Steam (1.0.9) |
| `ach_table_on` | aktif | Tampilkan tabel "pustaka, Free Packages, seluruh Steam" di tab Pencapaian (2.2.1) |
| `ach_table_games` | aktif | Kolom jumlah game (2.2.1) |
| `ach_table_have` | aktif | Kolom yang sudah kamu punya (2.2.1) |
| `ach_table_gone` | mati | Hitung juga game yang sudah tidak dijual (2.2.1) |
| `ach_table_only_games` | mati | "Setiap game di Steam": hanya game sungguhan, tanpa demo atau perangkat lunak (2.2.1) |
| `perfect_on` | `true` | Pantau game yang 100 % (3.2.0) |
| `perfect_hours` | `12` | Periksa setiap (jam) (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | Beri tahu aku tentang: `new` Pencapaian baru ditambahkan / `gone` Pencapaian diatur ulang / `back` Sebuah game kembali 100 % (3.2.0) |
| `perfect_min` | `1` | Laporkan mulai dari sekian pencapaian baru (1–100) (3.2.0) |
| `perfect_again` | `"run"` | Kapan mode pencapaian membuka yang baru: `run` Saat mode itu berjalan berikutnya / `wait` Baru setelah beberapa hari / `hand` Hanya kalau aku bilang (3.2.0) |
| `perfect_wait_days` | `7` | Tunggu sekian hari (1–90) (3.2.0) |
| `perfect_family` | `false` | Juga game pinjaman dari Steam Family (3.2.0) |
| `perfect_keep_days` | `365` | Simpan game yang kembali 100 % di daftar (hari) (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | Pesan di PC ini (3.2.0) |
| `perfect_phone` | `true` | Pesan di HP (3.2.0) |
| `catalog_cache` | mati | simpan jawaban di cache untuk setiap aplikasi di Steam, bukan hanya pustakamu (1.1.9) |
| `cache_dir` | kosong | folder sendiri untuk semua cache; kosong = `<data folder>\cache` (1.1.9) |
| `log_dir` | kosong | folder sendiri untuk file log; kosong = folder data (1.8.3) |
| `move_compare` | `content` | cara membandingkan salinan yang dipindahkan: `content` atau `size` (1.8.3) |
| `move_originals` | `delete` | file asli setelah pemindahan: `delete` atau `keep` (1.8.3) |
| `connect_settings` | `old` | pengaturan milik siapa yang berlaku saat folder lama dihubungkan: `old` (milik folder) atau `new` (milik PC ini) (2.1.5) |
| `achievements_order` | `progress` | urutan |

## Free Packages
| Kunci | Bawaan | Arti |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | aktif/mati/aktif/aktif/mati/mati | jenis |
| `free_only_achievements` / `free_only_trading_cards` | aktif / mati | fitur |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | aktif | pemeriksaan sebelum mengklaim |
| `free_only_wishlist` / `free_only_promos` | mati | persempit |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | aktif / aktif / aktif / mati | 🔄 Dialog Muat ulang: apa yang dihapus (pilihan terakhir diingat) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | Batas aktivasi Steam |
| `free_random_checks` | 2 | paket acak yang menentukan setelah penolakan, 0 = sampai satu berhasil |
| `free_request_delay` | 1.5 | detik di antara permintaan |
| `free_include_playtests` / `free_playtest_request` | mati / mati | playtest sebagai jenis; minta akses ke yang tertutup |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / mati / aktif | nilai minimal dalam %, jumlah ulasan minimal, pertahankan judul tanpa ulasan, pakai nilai dari game dasarnya |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / bebas | ID tag Steam yang diinginkan / tidak diinginkan; `any` atau `all` di antaranya |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / bebas / mati / aktif | Nomor bahasa Steam; `any` atau `all`, hanya dengan audio lengkap, pertahankan judul tanpa detail |
| `free_pause_when_playing` / `free_pause_resume_minutes` | aktif / 0 | jeda klaim selama kamu bermain; menit tambahan setelah game ditutup |
| `free_watch_hours` / `free_watch_claim` | 0 / aktif | penjaga |
| `free_live` / `free_live_minutes` | aktif / 5 | baca daftar perubahan Steam; menit di antara dua pemeriksaan (1–1440) |
| `free_live_first` / `free_live_tell` | all / all | apa yang maju ke depan / apa yang dilaporkan: `all`, `timed` (hanya yang punya tanggal berakhir), `off` |
| `free_live_claim` | mati | langsung tambahkan temuan, juga saat Free Packages tidak berjalan |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | aktif / 6 / 30 | ingat paket yang belum terbit; periksa lagi setiap … jam; lupakan temuan setelah … hari |
| `free_live_catalog` | aktif | tulis game yang berubah ke katalog Steam (memerlukan `catalog_cache`) |
| `free_dlc` | aktif | Cari DLC gratis untuk setiap game (2.4.6) |
| `free_dlc_own` | aktif | Juga game yang sudah kamu punya (2.4.6) |
| `free_dlc_first` | baru | Paling depan di antrean: `new` = DLC dari game yang baru ditambahkan, `all` = Semua DLC gratis, `off` = Tidak ada, pertahankan urutan daftar (2.4.6) |
| `free_dlc_claim` | baru | Tambahkan tanpa "Mulai": `new` = Segera setelah gamenya ditambahkan, `all` = Semuanya, `off` = Tidak pernah, hanya saat Free Packages berjalan (2.4.6) |
| `free_dlc_always` | aktif | Bahkan saat DLC dimatikan di atas (2.4.6) |
| `free_dlc_steam` | mati | Buka di Steam DLC yang hanya bisa ditambahkan oleh Steam sendiri (2.4.6) |
| `free_dlc_tell` | aktif | Beri tahu aku kalau ada yang ditemukan (2.4.6) |
| `free_dlc_days` | 14 | Lihat lagi sebuah game setelah (hari) (2.4.6) |
| `free_dlc_pause_ms` | 1000 | Jeda di antara dua pertanyaan (ms) (2.4.6) |
| `pipeline_loop` | aktif | putaran tanpa akhir: paket berikutnya setelah masa jeda (langkah rangkaian lainnya dihapus di 1.0.5) |

## Alat
| Kunci | Bawaan | Arti |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | kartu trading |
| `cards_order` | fewest_drops | Urutan: `fewest_drops` kartu tersisa paling sedikit dulu, `most_drops` kartu tersisa terbanyak dulu, `least_played` paling jarang dimainkan dulu, `most_played` paling sering dimainkan dulu, `name` menurut nama, `appid` menurut AppID, `random` acak (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Pemanasan: jalankan dulu game di bawah sekian jam ini bersama-sama (0 = mati) / Game pada saat yang sama selama pemanasan (1.6.1) |
| `cards_mode` | `sweep` | Kartu trading – Cara: `sweep` = Sekali sapu (disarankan) / `all` = Semua sekaligus / `own` = Angkaku sendiri (3.0.4) |
| `cards_sweep_hours` | 3.0 | Kartu trading – Jam yang dibutuhkan game lebih dulu (3.0.4) |
| `cards_quick_minutes` | 5 | Kartu trading – Cari kartu baru setiap (menit) (3.0.4) |
| `cards_skip_hours` | 6.0 | Kartu trading – Jam tanpa kartu sampai yang lain didahulukan (3.0.4) |
| `cards_hold_others` | aktif | Kartu trading – Jeda Waktu bermain dan Pencapaian selama itu (3.0.4) |
| `cards_tell` | `card` | Kartu trading – Pemberitahuan ke HP: `card` = untuk tiap kartu / `game` = untuk tiap game yang selesai / `end` = hanya saat semuanya selesai / `off` = tidak pernah (3.0.4) |
| `cw_on` | mati | Penjaga kartu – Cari kartu trading yang tersisa secara otomatis (3.3.1) |
| `cw_hours` | 12 | Penjaga kartu – Periksa setiap (jam) [1–168] (3.3.1) |
| `cw_do` | `start` | Penjaga kartu – Kalau ada kartu tersisa: `start` = Kumpulkan / `tell` = Beri tahu saja (3.3.1) |
| `cw_which` | `all` | Penjaga kartu – Kartu mana yang dihitung: `all` = Semua kartu tersisa / `new` = Hanya kartu yang bertambah sejak pengecekan terakhir (3.3.1) |
| `cw_only` | mati | Penjaga kartu – Kumpulkan hanya dari game dengan kartu baru (3.3.1) |
| `cw_min` | 1 | Penjaga kartu – Mulai hanya dari sekian kartu tersisa [1–100] (3.3.1) |
| `cw_busy` | `now` | Penjaga kartu – Kalau waktu bermain atau pencapaian sedang berjalan: `now` = Tetap mulai kartunya / `wait` = Tunggu sampai selesai (3.3.1) |
| `cw_refund` | aktif | Penjaga kartu – Biarkan game yang masih bisa dikembalikan (3.3.1) |
| `cw_desktop` | aktif | Penjaga kartu – Pesan di PC ini (3.3.1) |
| `cw_phone` | aktif | Penjaga kartu – Pesan di HP (3.3.1) |
| `market_sell_enabled` | mati | Izinkan penjualan (selalu dengan pratinjau dan pertanyaan) (1.6.1) |
| `market_strategy` | lowest | Aturan harga: `lowest` sama seperti penawaran termurah, `undercut` sedikit di bawah penawaran termurah, `median` median penjualan terakhir, `higher` yang lebih tinggi dari penawaran dan median (1.6.1) |
| `market_undercut` | 1 | Lebih murah sebesar (sen) (1.6.1) |
| `market_adjust_percent` | 0 | Naikkan atau turunkan harga (%) (1.6.1) |
| `market_min_price` | 0.05 | Harga terendah yang dibayar pembeli (1.6.1) |
| `market_review_above` | 2 | Di atas harga ini hanya satu per satu (0 = mati) (1.6.1) |
| `market_keep_copies` | 1 | Jumlah setiap item yang disisakan (1.6.1) |
| `market_keep_foil` | aktif | Jangan pernah jual kartu foil (1.6.1) |
| `market_kinds` | card | “Sarankan” memilih: `card` Kartu, `foil` Kartu foil, `booster` Booster pack, `background` Latar belakang, `emoticon` Emotikon, `gems` Permata, `other` Lainnya (1.6.1) |
| `market_exclude` | "" | Jangan pernah jual item dari game ini (AppID) (1.6.1) |
| `market_daily_items` | 50 | Paling banyak item per hari (0 = tanpa batas) (1.6.1) |
| `market_daily_value` | 0 | Paling banyak nilai per hari (0 = tanpa batas) (1.6.1) |
| `market_price_pause` | 4 | Jeda di antara harga (detik) (1.6.1) |
| `market_sell_pause` | 10 | Jeda di antara penjualan (detik) (1.6.1) |
| `market_sell_block` | 0 | Istirahat lebih lama setelah sekian item (0 = tidak pernah) (3.2.5) |
| `market_sell_rest` | 5 | Lama istirahat itu (menit) (3.2.5) |
| `market_sell_waiting` | 0 | Tunggu selama sekian penawaran belum dikonfirmasi (0 = jangan periksa) (3.2.5) |
| `market_sell_order` | `list` | Urutan penjualan: `list` = seperti di daftar, `dear` = termahal dulu, `cheap` = termurah dulu, `game` = game demi game (3.2.5) |
| `market_backoff_minutes` | 5 | Tunggu setelah “terlalu banyak permintaan” (menit) (1.6.1) |
| `market_price_hours` | 12 | Pakai sebuah harga selama (jam) (1.6.1) |
| `market_currency` | 3 | Mata uang selama Dompet belum diketahui (1.6.1) |
| `market_destroy_enabled` | mati | Izinkan permata, lencana, dan booster pack (tidak bisa dibatalkan) (1.6.1) |
| `market_orders_with_prices` | mati | “Ambil harga” juga menanyakan pesanan beli tertinggi (1.8.9) |
| `market_order_min_percent` | 70 | Jual ke pesanan beli hanya mulai dari bagian ini dari penawaran termurah (%, 0 = selalu) (1.8.9) |
| `market_order_levels` | 1 | Berapa tingkat harga pesanan beli yang dipakai (1.8.9) |
| `market_reprice_raise` | aktif | Harga baru juga boleh lebih tinggi (1.8.9) |
| `market_reprice_max_drop` | 50 | Jangan pernah menurunkan harga lebih dari (%) (1.8.9) |
| `market_reprice_min_change` | 1 | Biarkan perubahan harga yang lebih kecil (sen) (1.8.9) |
| `market_reprice_min_days` | 0 | Hanya penawaran yang umurnya minimal sekian hari (1.8.9) |
| `market_booster_keep` | 0 | Booster pack setiap game yang tetap tertutup (1.8.9) |
| `market_booster_gems_keep` | 0 | Permata yang disisakan (1.8.9) |
| `market_booster_untradable` | mati | Pakai juga permata yang menghasilkan pack yang tidak bisa ditukar (1.8.9) |
| `market_booster_max` | 10 | Booster pack yang dibuat sekali jalan paling banyak (0 = tanpa batas) (1.8.9) |
| `market_trade_bot` | aktif | Tampilkan kartu yang kurang di bot tukar (SteamCardExchange) (1.9.1) |
| `market_trade_filter` | semua | Daftar lencana menampilkan: `all` semua lencana, `some` hanya yang kartunya ada di bot tukar, `complete` hanya kalau bot tukar punya semua kartu yang kurang (1.9.1) |
| `market_trade_max_missing` | 0 | Dengan filter ini: kartu yang kurang paling banyak (0 = bebas) (1.9.1) |
| `market_trade_max_credits` | 0 | Dengan filter ini: kredit per kartu paling banyak (0 = bebas) (1.9.1) |
| `market_trade_auto` | mati | Tanya bot tukar setiap kali lencana dimuat (1.9.1) |
| `market_trade_details` | aktif | “Kartu yang kurang” juga membaca halaman bot tukar untuk game itu (1.9.1) |
| `market_trade_hours` | 6 | Pakai stok bot tukar selama (jam) (1.9.1) |
| `inventory_filter` | {} | Filter (1.9.3) |
| `inventory_protect` | [] | Lindungi / lepaskan (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | “Jual semua” mencakup (1.9.3) |
| `inventory_keep_copies` | 0 | Jumlah setiap item yang disisakan (1.9.3) |
| `inventory_keep_foil` | mati | Jangan pernah jual kartu foil (1.9.3) |
| `inventory_min_price` | 0.03 | Harga terendah yang dibayar pembeli (1.9.3) |
| `inventory_review_above` | 2.0 | Di atas harga ini hanya satu per satu (0 = mati) (1.9.3) |
| `inventory_daily_items` | 0 | Paling banyak item per hari (0 = tanpa batas) (1.9.3) |
| `inventory_daily_value` | 0.0 | Paling banyak nilai per hari (0 = tanpa batas) (1.9.3) |
| `inventory_fresh_hours` | 6 | Sebelum penjualan, tanyakan lagi harga yang lebih tua dari (jam) (1.9.3) |
| `inventory_autoload` | aktif | Muat inventaris saat halaman ini dibuka (1.9.3) |
| `inventory_autoprice` | mati | Ambil harga segera setelah dimuat (1.9.3) |
| `inventory_skip_games` | "" | Jangan muat inventaris game ini (AppID) (1.9.3) |
| `inventory_load_pause` | 3.0 | Jeda di antara dua inventaris (detik) (1.9.3) |
| `inventory_double` | market | Klik dua kali (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | Kolom (1.9.3) |
| `inventory_old_prices` | aktif | Tetap tampilkan harga lama (abu-abu) sampai ada yang baru (2.3.8) |
| `inventory_worth` | aktif | Catat sekali sehari berapa nilai inventaris (2.3.8) |
| `inventory_history_auto` | mati | Muat riwayat harga bersama harganya (satu pertanyaan lagi per item) (2.3.8) |
| `inventory_update_days` | 1 | Item-ku (isi dan harga) (2.4.4) |
| `inventory_history_hours` | 168 | Tanyakan riwayat harga lagi setelah (jam) (2.3.8) |
| `inventory_history_days` | 0 | Hari riwayat yang disimpan per item (0 = semuanya) (2.3.8) |
| `inventory_log_keep` | off | Berapa lama disimpan (2.4.0) |
| `inventory_log_own_days` | 60 | Jumlah hari sendiri (entri yang lebih lama dihapus) (2.4.0) |
| `inventory_log_counts` | aktif | Catat kalau jumlahnya berubah (2.4.0) |
| `inventory_log_prices` | aktif | Catat kalau harganya berubah (2.4.0) |
| `inventory_log_step` | change | Seberapa rapat harga diikuti (2.4.0) |
| `inventory_log_auto_hours` | 24 | Baca inventaris secara otomatis setiap … jam (0 = hanya saat kamu menekan Muat) (2.4.0) |
| `inventory_log_auto_prices` | mati | Tanyakan juga harganya saat itu (satu pertanyaan per item) (2.4.0) |
| `inventory_log_items` | {} | Simpan item ini (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / otomatis | alarm diskon |
| `wp_scope` | `all` | Wishlist dan alarm diskon – Beri tahu aku tentang: `all` = semua game di wishlist / `own` = hanya game dengan harga keinginannya sendiri (3.3.3) |
| `wp_low` | `off` | Wishlist dan alarm diskon – Semua game: juga pada harga terendah: `off` = tidak / `match` = kalau tercapai / `new` = hanya kalau lebih murah lagi (3.3.3) |
| `wp_ends` | 0 | Wishlist dan alarm diskon – Ingatkan aku … jam sebelum penawaran berakhir (0 = tidak) [0–168] (3.3.3) |
| `wp_desktop` | aktif | Wishlist dan alarm diskon – Pesan di PC ini (3.3.3) |
| `wp_phone` | aktif | Wishlist dan alarm diskon – Pesan di HP (3.3.3) |
| `savegame_dir` / `savegame_keep` | folder data / 10 | save game |
| `asv_on` | mati | Cadangkan save game secara otomatis – Cadangkan setelah bermain (3.3.4) |
| `asv_keep` | 5 | Cadangkan save game secara otomatis – Cadangan otomatis per game (0 = semua) [0–999] (3.3.4) |
| `asv_scope` | `all` | Cadangkan save game secara otomatis – Game yang mana: `all` = Semua yang kumainkan / `only` = Hanya yang di daftar / `except` = Semua kecuali yang di daftar (3.3.4) |
| `asv_games` | `[]` | Cadangkan save game secara otomatis – Daftar game (AppID) (3.3.4) |
| `asv_wait` | 20 | Cadangkan save game secara otomatis – Detik menunggu setelah game berakhir [5–600] (3.3.4) |
| `asv_start` | mati | Cadangkan save game secara otomatis – Cadangkan juga saat sebuah game dimulai (3.3.4) |
| `asv_every` | 0 | Cadangkan save game secara otomatis – Juga selama bermain, setiap … menit (0 = tidak) [0–240] (3.3.4) |
| `asv_min` | 0 | Cadangkan save game secara otomatis – Hanya setelah minimal … menit bermain [0–120] (3.3.4) |
| `asv_days` | 0 | Cadangkan save game secara otomatis – Hapus cadangan otomatis setelah … hari (0 = tidak pernah) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | Cadangkan save game secara otomatis – Lewati game dengan save game di atas … MB [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | Cadangkan save game secara otomatis – Ruang untuk semua cadangan otomatis bersama-sama dalam MB (0 = tanpa batas) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | Cadangkan save game secara otomatis – Pesan tentang cadangan otomatis: `trouble` = Hanya kalau ada yang salah / `all` = Setelah setiap cadangan / `none` = Tidak pernah (3.3.4) |
| `asv_desktop` | aktif | Cadangkan save game secara otomatis – Pesan di PC ini (3.3.4) |
| `asv_phone` | aktif | Cadangkan save game secara otomatis – Pesan di HP (3.3.4) |
| `lv_on` | mati | Level Steam – Periksa level-ku secara teratur (3.3.5) |
| `lv_hours` | 12 | Level Steam – Periksa setiap (jam) [1–168] (3.3.5) |
| `lv_goal` | `next` | Level Steam – Target: `next` = Level berikutnya / `ten` = Puluhan penuh berikutnya (etalase baru) / `own` = Level pilihanku sendiri (3.3.5) |
| `lv_own` | 100 | Level Steam – Targetku: level [1–5000] (3.3.5) |
| `lv_badge` | 5 | Level Steam – Buat lencana sampai level ini [1–5] (3.3.5) |
| `lv_foil` | mati | Level Steam – Juga lencana foil (mahal) (3.3.5) |
| `lv_skip_drops` | aktif | Level Steam – Lewati game yang masih menjatuhkan kartu gratis (3.3.5) |
| `lv_step` | 0 | Level Steam – Paling banyak untuk satu level lencana (0 = tanpa batas) [0–1000] (3.3.5) |
| `lv_budget` | 0 | Level Steam – Paling banyak seluruhnya (0 = tanpa batas) [0–100000] (3.3.5) |
| `lv_sets` | 10 | Level Steam – Hitung sekian set sekaligus [1–200] (3.3.5) |
| `lv_tell` | `up` | Level Steam – Beri tahu aku: `up` = Di setiap level baru / `goal` = Hanya kalau targetku sendiri tercapai / `none` = Tidak pernah (3.3.5) |
| `lv_desktop` | aktif | Level Steam – Pesan di PC ini (3.3.5) |
| `lv_phone` | aktif | Level Steam – Pesan di HP (3.3.5) |
| `sc_on` | mati | Pemeriksaan Steam – Periksa Steam secara teratur (3.3.7) |
| `sc_tell` | `changed` | Pemeriksaan Steam – Beri tahu aku tentang: `changed` = Hanya kalau Steam mengubah sesuatu / `all` = Juga untuk login kedaluwarsa, kunci salah, atau gangguan / `none` = Tidak pernah (3.3.7) |
| `sc_hours` | 24 | Pemeriksaan Steam – Periksa setiap (jam) [1–336] (3.3.7) |
| `sc_sure` | 2 | Pemeriksaan Steam – Laporkan baru setelah sekian pemeriksaan berturut-turut [1–5] (3.3.7) |
| `sc_well` | aktif | Pemeriksaan Steam – Beri tahu juga kalau sudah berfungsi lagi (3.3.7) |
| `sc_pause` | 1 | Pemeriksaan Steam – Jeda di antara dua pertanyaan (detik) [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Pemeriksaan Steam – Sebuah jawaban dianggap lambat mulai dari (detik, 0 = tidak pernah) [0–60] (3.3.7) |
| `sc_probes` | `all` | Pemeriksaan Steam – Apa yang ditanyakan ke Steam: `price` = Harga di toko / `dlcs` = DLC sebuah game (3.4.9) / `details` = Detail satu game / `page` = Halaman toko sebuah game / `search` = Pencarian game gratis / `tags` = Nama tag / `rare` = Seberapa langka pencapaian / `sets` = Daftar pencapaian dengan set-nya / `news` = Berita sebuah game / `players` = Berapa orang yang memainkan sebuah game (3.5.2) / `mods` = Versi mod Workshop (3.5.9) / `servers` = Daftar server Steam / `market` = Harga di pasar / `library` = Game-mu dan jam bermainnya / `counts` = Pencapaianmu per game / `trophies` = Seberapa langka pencapaianmu (3.4.3) / `level` = Level dan lencanamu / `profile` = Profilmu / `wishes` = Wishlist-mu / `friends` = Daftar temanmu / `owned` = Apa yang dimiliki akunmu / `licences` = Lisensimu / `history` = Riwayat pembelianmu / `cloud` = File di Steam Cloud (3.5.3) / `badges` = Halaman lencanamu dengan kartu yang tersisa / `inventory` = Inventarismu / `wallet` = Mata uang dan biaya dompetmu / `listings` = Penawaranmu di pasar / `boosters` = Halaman untuk membuat booster pack / `family` = Steam Family-mu / `devices` = Perangkat yang masuk ke Steam (3.3.7) |
| `sc_desktop` | aktif | Pemeriksaan Steam – Pesan di PC ini (3.3.7) |
| `sc_phone` | aktif | Pemeriksaan Steam – Pesan di HP (3.3.7) |
| `ssg_on` | mati | Salin tangkapan layar secara otomatis – Salin tangkapan layar baru secara otomatis (3.3.8) |
| `ssg_dir` | `""` | Salin tangkapan layar secara otomatis – Folder untuk salinan. Kosong = “Steam-Screenshots” di folder gambarmu. Kalau kamu memilih folder yang disinkronkan cloud-mu, misalnya Proton Drive atau OneDrive, gambarnya sampai di sana dengan sendirinya. (3.3.8) |
| `ssg_layout` | `game` | Salin tangkapan layar secara otomatis – Cara salinan diurutkan: `game` = Satu folder per game / `game_year` = Game, lalu tahun / `year_game` = Tahun, lalu game / `month` = Satu folder per bulan / `flat` = Semua di satu folder (3.3.8) |
| `ssg_scope` | `all` | Salin tangkapan layar secara otomatis – Game yang mana: `all` = Semua yang kumainkan / `only` = Hanya yang di daftar / `except` = Semua kecuali yang di daftar (3.3.8) |
| `ssg_games` | `[]` | Salin tangkapan layar secara otomatis – Daftar game (AppID) (3.3.8) |
| `ssg_play` | aktif | Salin tangkapan layar secara otomatis – Periksa saat aku berhenti memainkan game (3.3.8) |
| `ssg_wait` | 10 | Salin tangkapan layar secara otomatis – Detik menunggu setelah game berakhir [5–600] (3.3.8) |
| `ssg_every` | 60 | Salin tangkapan layar secara otomatis – Periksa juga setiap … menit (0 = tidak) [0–1440] (3.3.8) |
| `ssg_start` | aktif | Salin tangkapan layar secara otomatis – Periksa juga setelah program dimulai (3.3.8) |
| `ssg_past` | aktif | Salin tangkapan layar secara otomatis – Salin juga gambar yang lebih lama (3.3.8) |
| `ssg_readable` | aktif | Salin tangkapan layar secara otomatis – Beri nama file menurut game dan tanggal (3.3.8) |
| `ssg_hidden` | mati | Salin tangkapan layar secara otomatis – Salin juga gambar dari game tersembunyi (3.3.8) |
| `ssg_accounts` | mati | Salin tangkapan layar secara otomatis – Gambar dari semua akun Steam di PC ini (3.3.8) |
| `ssg_free_mb` | 1000 | Salin tangkapan layar secara otomatis – Sisakan minimal … MB kosong di drive (0 = jangan periksa) [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | Salin tangkapan layar secara otomatis – Pesan tentang tangkapan layar yang disalin: `trouble` = Hanya kalau ada yang salah / `all` = Setiap kali ada yang disalin / `none` = Tidak pernah (3.3.8) |
| `ssg_desktop` | aktif | Salin tangkapan layar secara otomatis – Pesan di PC ini (3.3.8) |
| `ssg_phone` | aktif | Salin tangkapan layar secara otomatis – Pesan di HP (3.3.8) |
| `room_on` | mati | Kosongkan ruang di drive yang penuh – Awasi drive dan beri tahu aku kalau ada yang hampir penuh (3.4.0) |
| `room_mode` | `gb` | Kosongkan ruang di drive yang penuh – Sebuah drive dianggap hampir penuh: `gb` = di bawah sejumlah GB / `percent` = di bawah sebagian dari drive (3.4.0) |
| `room_gb` | 50 | Kosongkan ruang di drive yang penuh – Beri tahu aku kalau kosongnya di bawah … GB [1–100000] (3.4.0) |
| `room_percent` | 10 | Kosongkan ruang di drive yang penuh – Beri tahu aku kalau kosongnya di bawah … persen [1–90] (3.4.0) |
| `room_goal` | 100 | Kosongkan ruang di drive yang penuh – Sekian GB harus kosong pada akhirnya [1–100000]. Program hanya menandai game sebanyak yang diperlukan untuk ini. Di drive kecil, program meminta paling banyak 90 persen. (3.4.0) |
| `room_order` | `mix` | Kosongkan ruang di drive yang penuh – Sarankan dulu: `mix` = Besar dan lama tidak dimainkan / `old` = Paling lama tidak dimainkan / `size` = Yang terbesar / `hours` = Yang jam sendirinya paling sedikit (3.4.0) |
| `room_real` | aktif | Kosongkan ruang di drive yang penuh – Kurangi dulu idle-ku. Hanya putaran yang dicatat program ini yang bisa dikurangi. Tanpa ini, game yang di-idle kemarin dianggap dimainkan kemarin. (3.4.0) |
| `room_rest` | 90 | Kosongkan ruang di drive yang penuh – Game yang sungguh dimainkan dalam … hari terakhir tetap tinggal (0 = tidak masalah) [0–3650] (3.4.0) |
| `room_fresh` | 14 | Kosongkan ruang di drive yang penuh – Game yang belum dicoba tetap ada selama … hari setelah dipasang atau diperbarui [0–365] (3.4.0) |
| `room_hours` | 0 | Kosongkan ruang di drive yang penuh – Game dengan … jam sendiri atau lebih tetap tinggal (0 = tidak masalah) [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | Kosongkan ruang di drive yang penuh – Jangan sarankan game di bawah … MB [0–1000000] (3.4.0) |
| `room_leftovers` | aktif | Kosongkan ruang di drive yang penuh – Hitung dulu yang dilupakan Steam. Cache shader, file Workshop, dan unduhan dari game yang sudah tidak terpasang. Semuanya masuk ke recycle bin lewat “Sisa”, jadi lebih sedikit game yang harus pergi. (3.4.0) |
| `room_never` | `[]` | Kosongkan ruang di drive yang penuh – Jangan pernah sarankan game-game ini. AppID, dipisahkan koma. Daftar di jendela dan aplikasi HP punya tombol untuk ini. (3.4.0) |
| `room_skip` | `""` | Kosongkan ruang di drive yang penuh – Biarkan drive-drive ini. Misalnya D: atau /media/games, beberapa sekaligus dipisahkan titik koma. (3.4.0) |
| `room_every` | 60 | Kosongkan ruang di drive yang penuh – Periksa setiap … menit [5–1440] (3.4.0) |
| `room_again` | 7 | Kosongkan ruang di drive yang penuh – Ingatkan aku lagi setelah … hari (0 = hanya sekali) [0–365] (3.4.0) |
| `room_desktop` | aktif | Kosongkan ruang di drive yang penuh – Pesan di PC ini (3.4.0) |
| `room_phone` | aktif | Kosongkan ruang di drive yang penuh – Pesan di HP (3.4.0) |
| `diary_on` | aktif | Buku harian bermain – Isi buku harian (3.4.1) |
| `diary_min` | 3 | Buku harian bermain – Sesi yang lebih pendek tidak dihitung (menit) [0–120] (3.4.1) |
| `diary_gap` | 10 | Buku harian bermain – Jeda sampai … menit masih termasuk sesi yang sama [0–240]. Untuk mulai ulang atau crash. Jedanya sendiri tidak dihitung sebagai bermain. (3.4.1) |
| `diary_break` | 0 | Buku harian bermain – Ingatkan aku untuk istirahat setelah … menit (0 = tidak pernah) [0–1440] (3.4.1) |
| `diary_limit` | 0 | Buku harian bermain – Beri tahu aku kalau aku sudah bermain … menit dalam satu hari (0 = tidak pernah) [0–1440] (3.4.1) |
| `diary_report` | `none` | Buku harian bermain – Kirim ringkasan: `none` = Tidak pernah / `week` = Setiap minggu, hari Senin / `month` = Setiap bulan, tanggal satu (3.4.1) |
| `diary_max` | 24 | Buku harian bermain – Sesi yang lebih panjang tidak dihitung (jam) [0–168]. Ada yang lupa menutup game-nya. 0 = setiap sesi dihitung. (3.4.1) |
| `diary_day` | 0 | Buku harian bermain – Hari dimulai pukul … [0–12]. Dengan 5, malam bermain sampai pukul empat masih milik malam sebelumnya. (3.4.1) |
| `diary_never` | `[]` | Buku harian bermain – Jangan masuk buku harian. AppID, dipisahkan koma: misalnya program dari Steam yang berjalan sepanjang hari. (3.4.1) |
| `diary_keep` | 0 | Buku harian bermain – Lupakan sesi setelah … hari [0–36500]. 0 = simpan untuk selamanya. Yang sudah dilupakan tidak bisa dikembalikan. (3.4.1) |
| `diary_break_again` | 30 | Buku harian bermain – … dan lagi setiap … menit (0 = hanya sekali) [0–1440] (3.4.1) |
| `diary_hour` | 9 | Buku harian bermain – Ringkasan tidak sebelum pukul … [0–23] (3.4.1) |
| `diary_desktop` | aktif | Buku harian bermain – Pesan di PC ini (3.4.1) |
| `diary_phone` | aktif | Buku harian bermain – Pesan di HP (3.4.1) |
| `trophy_own` | mati | Lemari piala – Hanya game tanpa bantuan program ini. Melewati setiap game yang pernah dijalankan atau diselesaikan oleh mode pencapaian, sejauh yang diingat program ini. (3.4.3) |
| `trophy_on` | mati | Lemari piala – Cari yang baru secara otomatis (3.4.3) |
| `trophy_hours` | 24 | Lemari piala – Periksa setiap … jam [1–336] (3.4.3) |
| `trophy_tell` | `none` | Lemari piala – Beri tahu kalau ada yang langka datang: `none` = Tidak pernah / `own` = Hanya game tanpa bantuan program ini / `all` = Semua game (3.4.3) |
| `trophy_rare` | 5 | Lemari piala – Langka untuk sebuah pesan: sampai … % pemain [0.1–50] (3.4.3) |
| `trophy_secret` | aktif | Lemari piala – Tampilkan teks pencapaian tersembunyi (3.4.3) |
| `trophy_zero` | aktif | Lemari piala – Hitung pencapaian di 0,0 %. Steam juga menulis 0,0 % kalau sebuah pencapaian masih baru sekali atau angkanya rusak. (3.4.3) |
| `trophy_per_game` | 0 | Lemari piala – Paling banyak … dari setiap game di daftar [0–50]. 0 = 50 yang paling langka dari setiap game. Jumlah totalnya selalu menghitung semuanya. (3.4.3) |
| `trophy_most` | 0 | Lemari piala – Lewati game dengan lebih dari … pencapaian [0–10000]. 0 = tanpa batas. Beberapa game membagikan ribuan secara cuma-cuma. (3.4.3) |
| `trophy_skip` | `[]` | Lemari piala – Lewati game-game ini. AppID dengan koma di antaranya. Game ini tidak dihitung di daftar maupun di jumlah totalnya. (3.4.3) |
| `trophy_days` | 30 | Lemari piala – Baca persentasenya lagi setelah … hari [1–365]. Di antara itu, hanya game dengan pencapaian baru yang ditanyakan. Untuk pustaka besar, ini menghemat banyak waktu tunggu bagi Steam dan kamu. (3.4.3) |
| `trophy_batch` | 50 | Lemari piala – Game per pertanyaan ke Steam [5–100] (3.4.3) |
| `trophy_pause` | 1 | Lemari piala – Jeda di antara dua pertanyaan, detik [0.5–30] (3.4.3) |
| `trophy_desktop` | aktif | Lemari piala – Pesan di PC ini (3.4.3) |
| `trophy_phone` | aktif | Lemari piala – Pesan di HP (3.4.3) |
| `pile_on` | aktif | Tumpukan memalukan – Pantau tumpukannya. Memeriksa beberapa kali sehari dan mencatat sekali sehari setinggi apa tumpukannya, untuk grafik dan pesan. Untuk ini tidak ada yang ditanyakan ke Steam. (3.4.4) |
| `pile_touch` | 15 | Tumpukan memalukan – Sungguh dimainkan kurang dari … menit = belum disentuh [0–600] (3.4.4) |
| `pile_rest` | 60 | Tumpukan memalukan – Telantar setelah … hari tidak dimainkan [1–3650] (3.4.4) |
| `pile_time` | `main` | Tumpukan memalukan – Waktu tamat mana yang dihitung: `main` = Cerita (disarankan) / `extra` = Cerita dengan ekstra / `full` = Semuanya (100 %). Kalau waktu itu tidak ada, dipakai waktu lain yang paling dekat. Waktumu sendiri selalu menang. (3.4.4) |
| `pile_done` | 100 | Tumpukan memalukan – Dianggap tamat mulai … % dari waktu tamat [10–500]. Steam tidak memberi tahu apakah kamu sudah melihat kredit penutup, jadi jam bermain yang harus menjawabnya. Kalau sebuah game salah, atur secara manual di daftar. (3.4.4) |
| `pile_full` | aktif | Tumpukan memalukan – Semua pencapaian = dikuasai. Hanya kalau kamu membukanya sendiri. Game yang pencapaiannya dibuka oleh program ini tidak dihitung, begitu juga game yang tidak pernah kamu mainkan. (3.4.4) |
| `pile_guess` | 0 | Tumpukan memalukan – Game tanpa waktu yang diketahui: anggap … jam (0 = biarkan terbuka) [0–1000]. Dipakai untuk sisa waktu dan untuk "tamat". Waktu seperti itu ditandai dengan ~. (3.4.4) |
| `pile_igdb` | aktif | Tumpukan memalukan – Tanyakan waktu yang kurang ke IGDB. Hanya dengan kunci IGDB gratis milikmu sendiri, sama dengan yang untuk waktu tamat di pustaka. Tanpa itu hanya waktu yang tersimpan dan waktumu sendiri yang dihitung. (3.4.4) |
| `pile_going` | aktif | Tumpukan memalukan – Game yang sedang kumainkan saat ini juga ada di tumpukan (3.4.4) |
| `pile_free` | mati | Tumpukan memalukan – Hitung game gratis (3.4.4) |
| `pile_family` | mati | Tumpukan memalukan – Hitung game pinjaman dari Steam Family (3.4.4) |
| `pile_never` | `[]` | Tumpukan memalukan – Tidak masuk tumpukan. AppID, dipisahkan koma: misalnya benchmark dan alat. (3.4.4) |
| `pile_order` | `near` | Tumpukan memalukan – Apa yang ditamatkan berikutnya: `near` = Yang paling jauh dimainkan dulu / `short` = Sisa waktu tersedikit dulu / `old` = Yang paling lama menunggu dulu / `long` = Sisa waktu terbanyak dulu (3.4.4) |
| `pile_next_max` | 0 | Tumpukan memalukan – Sarankan hanya game dengan sisa paling banyak … jam (0 = bebas) [0–10000] (3.4.4) |
| `pile_pace` | 0 | Tumpukan memalukan – Aku bermain … jam seminggu (0 = hitung sendiri) [0–168]. Dihitung dari buku harian bermainmu, atau dari dua minggu terakhir di Steam selama buku hariannya masih muda. Idle bukan bermain. (3.4.4) |
| `pile_pace_days` | 30 | Tumpukan memalukan – Hitung dari … hari terakhir [7–365] (3.4.4) |
| `pile_cheer` | mati | Tumpukan memalukan – Beri tahu aku kalau aku menamatkan sebuah game (3.4.4) |
| `pile_report` | `none` | Tumpukan memalukan – Kirim ringkasan: `none` = Tidak pernah / `week` = Setiap minggu, hari Senin / `month` = Setiap bulan, tanggal satu (3.4.4) |
| `pile_hour` | 9 | Tumpukan memalukan – Ringkasan tidak sebelum pukul … [0–23] (3.4.4) |
| `pile_desktop` | aktif | Tumpukan memalukan – Pesan di PC ini (3.4.4) |
| `pile_phone` | aktif | Tumpukan memalukan – Pesan di HP (3.4.4) |
| `gone_on` | aktif | Tidak dijual lagi – Awasi toko secara otomatis. Hanya dengan begitu diketahui pada hari apa sebuah game menghilang. Perlu satu pertanyaan ke Steam untuk setiap 200 game, tanpa kunci atau login. (3.4.7) |
| `gone_tell` | `none` | Tidak dijual lagi – Kirim pesan: `none` = Tidak pernah / `gone` = Kalau sebuah game menghilang / `both` = Kalau ada yang menghilang atau kembali (3.4.7) |
| `gone_order` | `newest` | Tidak dijual lagi – Urutan daftar: `newest` = Yang terakhir menghilang dulu / `name` = Menurut nama / `hours` = Paling banyak dimainkan dulu (3.4.7) |
| `gone_wishes` | mati | Tidak dijual lagi – Awasi juga wishlist-ku. Yang menghilang di sana sama sekali tidak bisa kamu beli lagi dari Steam. Game seperti itu ditandai dengan hati di daftar. (3.4.7) |
| `gone_elsewhere` | aktif | Tidak dijual lagi – Periksa apakah masih dijual di negara lain. Menanyakan game yang hilang ke toko AS (kalau di AS, ke toko Britania). Yang dijual di sana tercantum sebagai "Tidak di negaramu". Negaramu sendiri adalah yang diatur untuk wishlist. (3.4.7) |
| `gone_apps` / `gone_tools` | mati / mati | Tidak dijual lagi – Juga program / Juga alat (4.0.6) |
| `gone_demos` | mati | Tidak dijual lagi – Juga demo dan versi uji. Yang seperti itu memang tidak pernah dijual tersendiri. Kalau halaman tokonya hilang, hanya namanya yang menunjukkan apa itu dulu, misalnya "Playtest" atau "Demo". (4.0.6) |
| `gone_family` | mati | Tidak dijual lagi – Hitung game pinjaman dari Steam Family (3.4.7) |
| `gone_sure` | 12 | Tidak dijual lagi – Periksa kedua kalinya setelah … jam sebelum dihitung [0–72]. Toko Steam sesekali punya hari yang buruk. 0 = pemeriksaan pertama langsung dihitung. (3.4.7) |
| `gone_hours` | 24 | Tidak dijual lagi – Periksa setiap … jam [6–336] (3.4.7) |
| `gone_batch` | 200 | Tidak dijual lagi – Game per pertanyaan ke Steam [20–200] (3.4.7) |
| `gone_pause` | 2 | Tidak dijual lagi – Jeda di antara dua pertanyaan, detik [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | Tidak dijual lagi – Lewati game-game ini. AppID dengan koma di antaranya. Game ini tidak dihitung di daftar maupun di jumlah totalnya. (3.4.7) |
| `gone_desktop` | aktif | Tidak dijual lagi – Pesan di PC ini (3.4.7) |
| `gone_phone` | aktif | Tidak dijual lagi – Pesan di HP (3.4.7) |
| `addon_on` | aktif | DLC game-gamemu – Perbarui harga secara otomatis. Satu pertanyaan ke Steam untuk setiap 200 game dan setiap 200 DLC, tanpa kunci atau login. (3.4.9) |
| `addon_tell` | `none` | DLC game-gamemu – Kirim pesan: `none` = Tidak pernah / `sale` = Saat DLC yang kurang sedang diskon / `new` = Saat ada DLC baru / `both` = Keduanya (3.4.9) |
| `addon_cut` | 50 | DLC game-gamemu – Mulai dari diskon ini dalam % [1–100] (3.4.9) |
| `addon_max` | 0 | DLC game-gamemu – Hanya sampai harga ini (0 = bebas) [0–1000]. Dalam mata uang tokomu. Hanya berlaku untuk pesan, daftarnya selalu menampilkan semuanya. (3.4.9) |
| `addon_order` | `cut` | DLC game-gamemu – Urutan daftar: `cut` = Diskon terbesar dulu / `price` = Termurah dulu / `name` = Menurut nama / `game` = Menurut game / `newest` = Rilis terbaru dulu (3.4.9) |
| `addon_games_order` | `near` | DLC game-gamemu – Urutan game: `near` = Paling sedikit kurangnya dulu / `cost` = Paling murah dilengkapi dulu / `name` = Menurut nama / `hours` = Paling banyak dimainkan dulu (3.4.9) |
| `addon_music` | aktif | DLC game-gamemu – Hitung soundtrack (3.4.9) |
| `addon_soon` | mati | DLC game-gamemu – Tampilkan juga DLC yang baru diumumkan (3.4.9) |
| `addon_off` | mati | DLC game-gamemu – Tampilkan DLC yang tidak bisa dibeli. DLC ini tidak pernah dihitung sebagai kurang, karena tidak ada yang bisa melengkapi sebuah game dengan cara itu. (3.4.9) |
| `addon_family` | mati | DLC game-gamemu – Hitung game pinjaman dari Steam Family (3.4.9) |
| `addon_played` | 0 | DLC game-gamemu – Hanya game dengan minimal … jam [0–10000] (3.4.9) |
| `addon_hours` | 24 | DLC game-gamemu – Periksa setiap … jam [6–336] (3.4.9) |
| `addon_days` | 7 | DLC game-gamemu – Cari DLC baru setiap … hari [1–90] (3.4.9) |
| `addon_batch` | 200 | DLC game-gamemu – Game per pertanyaan ke Steam [20–200] (3.4.9) |
| `addon_pause` | 2 | DLC game-gamemu – Jeda di antara dua pertanyaan, detik [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | DLC game-gamemu – Lewati game-game ini. AppID game atau DLC satuan, dengan koma di antaranya. Semuanya tidak dihitung di daftar maupun di jumlah totalnya. (3.4.9) |
| `addon_desktop` | aktif | DLC game-gamemu – Pesan di PC ini (3.4.9) |
| `addon_phone` | aktif | DLC game-gamemu – Pesan di HP (3.4.9) |
| `lo_on` | aktif | Opsi peluncuran – Periksa secara otomatis. Membaca satu file di PC ini. Tidak ada yang ditanyakan ke Steam. (3.5.0) |
| `lo_auto` | aktif | Opsi peluncuran – Tulis perubahan begitu Steam ditutup. Mati: perubahannya menunggu sampai kamu menekan “Tulis sekarang”. Steam tidak pernah ditutup untuk ini. (3.5.0) |
| `lo_notice` | aktif | Opsi peluncuran – Catat apa yang diubah di luar program ini. Tanpa ini, yang sudah dilupakan Steam tidak bisa dikembalikan. (3.5.0) |
| `lo_order` | `name` | Opsi peluncuran – Urutan daftar: `name` = Menurut nama / `hours` = Paling banyak dimainkan dulu / `changed` = Yang terakhir diubah dulu (3.5.0) |
| `lo_minutes` | 60 | Opsi peluncuran – Periksa setiap … menit [5–1440] (3.5.0) |
| `lo_wait` | 10 | Opsi peluncuran – Tunggu … detik setelah Steam ditutup [0–120] (3.5.0) |
| `lo_hints` | aktif | Opsi peluncuran – Tunjukkan yang tampak seperti salah ketik. Tanda kutip yang tidak ditutup, sebuah kata dua kali, %command% yang hilang. Hanya petunjuk: apa yang dipahami sebuah game, hanya game itu yang tahu. (3.5.0) |
| `lo_tools` | mati | Opsi peluncuran – Juga yang tidak ada di pustakamu. Game yang dikembalikan dan alat sering meninggalkan opsi peluncurannya. Di sini Steam hanya menyebut nomornya. (3.5.0) |
| `lo_keep` | 365 | Opsi peluncuran – Simpan perubahan selama … hari (0 = selamanya) [0–3650] (3.5.0) |
| `lo_backups` | 10 | Opsi peluncuran – Salinan file Steam [1–50]. Satu dibuat sebelum setiap penulisan. Yang paling lama dibuang kalau jumlahnya lebih banyak. (3.5.0) |
| `lo_desktop` | aktif | Opsi peluncuran – Pesan di PC ini (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | Opsi peluncuran – Simpan sebagai templat (3.5.0) |
| `players_on` | aktif | Jumlah pemain – Periksa secara otomatis. Steam menjawab untuk satu game per pertanyaan. Karena itu pustaka besar ditanyakan sedikit demi sedikit sepanjang hari, tanpa kunci atau login. (3.5.2) |
| `players_hours` | 24 | Jumlah pemain – Periksa setiap … jam [3–336] (3.5.2) |
| `players_tell` | `none` | Jumlah pemain – Kirim pesan: `none` = Tidak pernah / `wake` = Saat sebuah game terbangun / `fall` = Saat sebuah game mulai tertidur / `both` = Keduanya (3.5.2) |
| `players_order` | `most` | Jumlah pemain – Urutan daftar: `most` = Pemain terbanyak dulu / `least` = Pemain paling sedikit dulu / `change` = Selisih terbesar dulu / `name` = Menurut nama / `hours` = Paling banyak dimainkan dulu (3.5.2) |
| `players_tiny` | 20 | Jumlah pemain – Hampir tidak ada orang: kurang dari … pemain [2–1000] (3.5.2) |
| `players_big` | 10000 | Jumlah pemain – Ramai: mulai … pemain [100–1000000] (3.5.2) |
| `players_rise` | 200 | Jumlah pemain – Terbangun: minimal … % lebih banyak dari biasanya [20–5000] (3.5.2) |
| `players_fall` | 70 | Jumlah pemain – Mulai tertidur: minimal … % lebih sedikit dari biasanya [20–95] (3.5.2) |
| `players_least` | 50 | Jumlah pemain – … dan minimal sekian pemain [1–100000]. Kalau tidak, dari satu pemain ke empat sudah jadi serbuan 300 %. (3.5.2) |
| `players_days` | 14 | Jumlah pemain – “Biasanya” adalah nilai tengah dari … hari terakhir [3–60]. Program memerlukan tiga hari datanya sendiri sebelum bisa mengatakan apa yang biasa untuk sebuah game. (3.5.2) |
| `players_sure` | 3 | Jumlah pemain – Baru dihitung kalau masih begitu setelah … jam [0–72]. Pukul empat pagi semua game sepi. 0 = pemeriksaan pertama langsung dihitung. (3.5.2) |
| `players_played` | mati | Jumlah pemain – Hanya game yang pernah kumainkan (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | mati / mati / mati | Jumlah pemain – Juga program / Juga alat / Juga demo (4.0.6) |
| `players_family` | aktif | Jumlah pemain – Hitung game pinjaman dari Steam Family (3.5.2) |
| `players_skip` | `[]` | Jumlah pemain – Lewati game-game ini. AppID dengan koma di antaranya. Game ini tidak dihitung di daftar maupun di jumlah totalnya. (3.5.2) |
| `players_batch` | 200 | Jumlah pemain – Game per pemeriksaan [20–2000]. Pemeriksaan otomatis menanyakan sekian game, yang berikutnya menyusul 15 menit kemudian. Tombolnya menanyakan semuanya. (3.5.2) |
| `players_pause` | 1.5 | Jumlah pemain – Jeda di antara dua pertanyaan, detik [0.5–30] (3.5.2) |
| `players_keep` | 60 | Jumlah pemain – Simpan angka setiap hari selama … hari [7–365] (3.5.2) |
| `players_desktop` | aktif | Jumlah pemain – Pesan di PC ini (3.5.2) |
| `players_phone` | aktif | Jumlah pemain – Pesan di HP (3.5.2) |
| `cl_on` | aktif | Save game di Steam Cloud – Jaga daftar tetap terbaru. Memerlukan login web dari Free Packages dan satu pertanyaan ke Steam setiap kali. (3.5.3) |
| `cl_days` | 3 | Save game di Steam Cloud – Periksa setiap … hari [1–90] (3.5.3) |
| `cl_copy` | mati | Save game di Steam Cloud – Salin file baru dan yang berubah secara otomatis. Pertama kali ini bisa agak lama: setiap game perlu satu pertanyaan, setiap file satu unduhan. (3.5.3) |
| `cl_dir` | `""` | Save game di Steam Cloud – Folder untuk salinan. Kosong = “Steam-Cloud” di folder dokumenmu. Setiap game mendapat foldernya sendiri. (3.5.3) |
| `cl_scope` | `all` | Save game di Steam Cloud – Game yang mana: `all` = Semua yang punya file di cloud / `only` = Hanya yang di daftar / `except` = Semua kecuali yang di daftar / `absent` = Hanya game yang tidak terpasang di PC ini (3.5.3) |
| `cl_games` | `[]` | Save game di Steam Cloud – Daftar game (AppID). Angka dengan koma, misalnya 620, 440. AppID ada di alamat halaman toko. (3.5.3) |
| `cl_hidden` | mati | Save game di Steam Cloud – Salin juga file dari game tersembunyi. Namanya lalu tertera pada sebuah folder dan bisa dilihat semua orang. (3.5.3) |
| `cl_keep` | 3 | Save game di Steam Cloud – Jumlah versi lama yang disimpan per file [0–50]. Letaknya di folder “_old” milik game itu. 0 = versi baru menggantikan yang lama. (3.5.3) |
| `cl_recheck` | 14 | Save game di Steam Cloud – Periksa setiap game lagi setelah … hari [1–365]. Daftar Steam hanya menampilkan jumlah dan ukuran yang dibulatkan. File yang berubah tanpa membesar ditemukan dengan cara ini. (3.5.3) |
| `cl_file_mb` | 500 | Save game di Steam Cloud – Lewati file yang lebih besar dari … MB [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Save game di Steam Cloud – Sisakan minimal … MB kosong di drive (0 = jangan periksa) [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Save game di Steam Cloud – Jeda di antara dua pertanyaan, detik [0.5–30] (3.5.3) |
| `cl_order` | `size` | Save game di Steam Cloud – Urutan daftar: `size` = Terbesar dulu / `name` = Menurut nama / `files` = File terbanyak dulu / `copied` = Yang terakhir disalin dulu (3.5.3) |
| `cl_tell` | `trouble` | Save game di Steam Cloud – Pemberitahuan tentang file yang disalin: `trouble` = Hanya kalau ada yang salah / `all` = Setiap kali ada yang disalin / `none` = Tidak pernah (3.5.3) |
| `cl_desktop` | aktif | Save game di Steam Cloud – Pesan di PC ini (3.5.3) |
| `cl_phone` | aktif | Save game di Steam Cloud – Pesan di HP (3.5.3) |
| `jot_tell` | `none` | Catatan game – Ingatkan aku: `none` = Tidak pernah / `start` = Saat game dimulai / `stop` = Saat game berakhir / `both` = Keduanya. Saat game dimulai, catatannya muncul; saat berakhir, kamu ditanya sampai di mana kamu berhenti. Game yang di-idle program ini tidak dihitung. (3.5.5) |
| `jot_scale` | `stars` | Catatan game – Nilai sebagai: `stars` = Lima bintang, dengan setengah / `ten` = 1 sampai 10 / `hundred` = 1 sampai 100 (3.5.5) |
| `jot_order` | `changed` | Catatan game – Urutan daftar: `changed` = Terakhir diubah dulu / `name` = Menurut nama / `rating` = Nilai terbaik dulu / `hours` = Paling banyak dimainkan dulu (3.5.5) |
| `jot_pinned` | mati | Catatan game – Ingatkan hanya tentang game yang disematkan (3.5.5) |
| `jot_known` | mati | Catatan game – Saat berakhir, tanya hanya kalau game itu sudah punya catatan (3.5.5) |
| `jot_after` | 10 | Catatan game – Tanya hanya setelah sekian menit bermain [0–600] (3.5.5) |
| `jot_again` | 60 | Catatan game – Tampilkan catatan yang sama lagi paling cepat setelah … menit [0–1440] (3.5.5) |
| `jot_show` | 300 | Catatan game – Jumlah karakter catatan dalam pesan [20–1000] (3.5.5) |
| `jot_never` | `[]` | Catatan game – Jangan pernah ingatkan tentang game-game ini (AppID dengan koma di antaranya) (3.5.5) |
| `jot_desktop` | aktif | Catatan game – Pesan di PC ini (3.5.5) |
| `jot_phone` | mati | Catatan game – Pesan di HP. Pesannya menyebut nama game dan bahwa ada catatan. Apa yang kamu tulis tidak ada di dalamnya. (3.5.5) |
| `shops_on` | mati | Game dari toko lain – Baca daftarnya secara otomatis. Hanya diperlukan untuk pesan. Tanpa ini, filenya dibaca saat kamu membuka halamannya. (3.5.6) |
| `shops_hours` | 24 | Game dari toko lain – Periksa setiap … jam [1–336] (3.5.6) |
| `shops_tell` | `none` | Game dari toko lain – Kirim pesan: `none` = Tidak pernah / `double` = Kalau aku punya game dua kali / `wish` = Kalau keinginanku sudah kumiliki di tempat lain / `both` = Keduanya (3.5.6) |
| `shops_order` | `name` | Game dari toko lain – Urutan daftar: `name` = Menurut nama / `shop` = Menurut toko / `hours` = Paling banyak dimainkan dulu (3.5.6) |
| `shops_epic` | aktif | Game dari toko lain – Epic Games Launcher. Mengenal game yang terpasang, dan biasanya juga sisa pustaka Epic-mu. (3.5.6) |
| `shops_galaxy` | aktif | Game dari toko lain – GOG Galaxy (3.5.6) |
| `shops_linked` | aktif | Game dari toko lain – Juga yang tertaut ke GOG Galaxy. Kalau kamu menautkan Epic, Xbox, Ubisoft, atau yang lain di Galaxy, game-nya ikut tercantum. Steam dilewati. (3.5.6) |
| `shops_heroic` | aktif | Game dari toko lain – Heroic Games Launcher. Mengenal Epic, GOG, dan Amazon, juga di Linux dan Mac. (3.5.6) |
| `shops_amazon` | aktif | Game dari toko lain – Amazon Games (3.5.6) |
| `shops_loose` | aktif | Game dari toko lain – Abaikan edisi saat membandingkan. "Ultimate Edition" atau "GOTY" di belakang nama tidak dihitung. Kecocokan seperti itu ditandai dengan "mungkin". Remaster tetap menjadi game tersendiri. (3.5.6) |
| `shops_family` | mati | Game dari toko lain – Hitung game pinjaman dari Steam Family (3.5.6) |
| `shops_wishes` | aktif | Game dari toko lain – Bandingkan dengan wishlist Steam-ku. Memakai wishlist seperti yang terakhir dibaca program ini, jadi Steam tidak ditanya untuk ini. (3.5.6) |
| `shops_apart` | `[]` | Game dari toko lain – Jangan pernah bandingkan game-game ini. Nama dengan koma di antaranya, untuk game yang hanya kebetulan bernama sama. Klik kanan di daftar melakukan hal yang sama. (3.5.6) |
| `shops_desktop` | aktif | Game dari toko lain – Pesan di PC ini (3.5.6) |
| `shops_phone` | aktif | Game dari toko lain – Pesan di HP (3.5.6) |
| `comp_on` | aktif | Program untuk game-gamemu – Mulai dan tutup program secara otomatis. Mati: tidak ada lagi yang dimulai. Yang sedang terbuka tetap ditutup setelah game. (3.5.8) |
| `comp_linger` | 15 | Program untuk game-gamemu – Tunggu setelah game (detik) [0–600]. Game yang crash atau dimulai lagi dalam waktu ini tidak menutup programnya. (3.5.8) |
| `comp_grace` | 10 | Program untuk game-gamemu – Waktu untuk menutup (detik) [1–120]. Setelah itu dianggap tidak tertutup. Dengan paksa hanya kalau kamu memilihnya untuk program itu. (3.5.8) |
| `comp_keep` | 100 | Program untuk game-gamemu – Entri dalam riwayat (0 = tidak ada) [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | Program untuk game-gamemu – Kirim pesan: `none` = Tidak pernah / `trouble` = Hanya kalau ada yang salah / `all` = Setiap mulai dan setiap akhir (3.5.8) |
| `comp_never` | `[]` | Program untuk game-gamemu – Game yang tidak pernah memulai program (AppID dengan koma di antaranya) (3.5.8) |
| `comp_desktop` | aktif | Program untuk game-gamemu – Pesan di PC ini (3.5.8) |
| `comp_phone` | mati | Program untuk game-gamemu – Pesan di HP (3.5.8) |
| `mods_on` | aktif | Mod Workshop – Pantau mod-ku. Satu pertanyaan ke Steam per 100 mod, tanpa kunci dan tanpa login. (3.5.9) |
| `mods_hours` | 12 | Mod Workshop – Periksa setiap … jam [1–336] (3.5.9) |
| `mods_fresh` | 14 | Mod Workshop – Dianggap baru diperbarui selama … hari [1–365] (3.5.9) |
| `mods_sure` | 6 | Mod Workshop – Laporkan mod yang lenyap baru setelah … jam [0–72]. Sampai saat itu, pemeriksaan kedua harus mengatakan hal yang sama. Sebagian pembuat hanya menyembunyikan mod sebentar selama mengerjakannya. (3.5.9) |
| `mods_skip` | `[]` | Mod Workshop – Lewati mod dari game-game ini. Angka dengan koma, misalnya 620, 440. AppID ada di alamat halaman toko. (3.5.9) |
| `mods_copy` | mati | Mod Workshop – Salin mod baru dan mod yang berubah secara otomatis. Memerlukan ruang sebanyak mod-mod itu sendiri sekali lagi. Daftarnya menampilkan berapa banyak itu. (3.5.9) |
| `mods_dir` | `` | Mod Workshop – Folder untuk salinan. Kosong = “Steam-Workshop” di folder dokumenmu. Di dalamnya ada folder untuk setiap game, dan di dalam folder itu satu untuk setiap mod. (3.5.9) |
| `mods_scope` | `all` | Mod Workshop – Salin mod dari game yang mana: `all` = Semua game yang punya mod / `only` = Hanya yang di daftar / `except` = Semua kecuali yang di daftar (3.5.9) |
| `mods_games` | `[]` | Mod Workshop – Daftar game (AppID). Angka dengan koma, misalnya 620, 440. AppID ada di alamat halaman toko. (3.5.9) |
| `mods_gone_only` | mati | Mod Workshop – Hanya salin mod yang sudah lenyap. Menghemat banyak ruang, tetapi Steam bisa lebih cepat dan menghapus filenya sebelum program menyadarinya. (3.5.9) |
| `mods_hidden` | mati | Mod Workshop – Salin juga mod dari game tersembunyi. Namanya lalu tertera pada sebuah folder dan bisa dilihat semua orang. (3.5.9) |
| `mods_keep` | 1 | Mod Workshop – Jumlah versi lama setiap mod yang disimpan [0–20]. Letaknya di folder “_old” milik game itu: jalan kembali kalau sebuah pembaruan merusak save game-mu. 0 = versi baru menggantikan yang lama. (3.5.9) |
| `mods_item_mb` | 5000 | Mod Workshop – Lewati mod yang lebih besar dari … MB [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | Mod Workshop – Sisakan minimal … MB kosong di drive (0 = jangan periksa) [0–1000000] (3.5.9) |
| `mods_order` | `state` | Mod Workshop – Urutan daftar: `state` = Yang perlu perhatian dulu / `changed` = Yang terakhir diubah dulu / `name` = Menurut nama / `game` = Menurut game / `size` = Terbesar dulu (3.5.9) |
| `mods_tell` | `none` | Mod Workshop – Pesan tentang mod: `none` = Tidak pernah / `gone` = Hanya kalau ada yang lenyap / `update` = Hanya tentang pembaruan / `both` = Tentang keduanya (3.5.9) |
| `mods_desktop` | aktif | Mod Workshop – Pesan di PC ini (3.5.9) |
| `mods_phone` | aktif | Mod Workshop – Pesan di HP (3.5.9) |
| `dl_on` | aktif | Unduhan Steam – Awasi unduhan Steam. Membaca apa yang memang sudah ditulis Steam di PC ini, dan menyimpan daftar yang sudah selesai. Untuk ini tidak ada yang ditanyakan ke Steam secara online. (3.4.6) |
| `dl_yield` | mati | Unduhan Steam – Idle memberi jalan untuk unduhan. Hanya kalau Steam menahan unduhan karena ada yang di-idle. Waktu bermain, pencapaian, dan kartu trading dijeda sampai semuanya termuat, lalu lanjut sendiri. Kalau kamu mengizinkan unduhan selama bermain di Steam, ini tidak diperlukan. (3.4.6) |
| `dl_power` | `wait` | Unduhan Steam – Unduhan dan tidurnya PC: `off` = Tidak ada hubungannya / `wait` = PC tetap menyala sampai semuanya termuat (disarankan) / `alone` = … dan unduhan saja sudah bisa mematikannya sesudahnya. Apa yang terjadi pada akhirnya kamu tentukan di “Tidur PC”; selama belum ada yang dipilih di sana, PC hanya tetap menyala. Unduhan yang kamu jeda atau yang dijadwalkan Steam untuk nanti tidak dihitung. (3.4.6) |
| `dl_tell` | `none` | Unduhan Steam – Beri tahu aku kalau ada yang selesai: `none` = Tidak pernah / `each` = Setiap game / `all` = Sekali, kalau semuanya sudah ada (3.4.6) |
| `dl_held` | mati | Unduhan Steam – Beri tahu aku kalau Steam menahan unduhan (3.4.6) |
| `dl_unit` | `bytes` | Unduhan Steam – Tampilkan kecepatan dalam: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Unduhan Steam – Bertindak kalau tertahan selama … menit [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Unduhan Steam – Beri jalan paling lama … menit [5–1440]. Setelah itu idle berlanjut, dan baru memberi jalan lagi untuk unduhan lain. Kalau tidak ada yang terunduh walaupun sudah diberi jalan, idle berlanjut setelah 15 menit. (3.4.6) |
| `dl_yield_from` | 0 | Unduhan Steam – Beri jalan hanya mulai pukul … [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Unduhan Steam – … sampai pukul … [0–23]. Jam yang sama dua kali berarti sepanjang hari. (3.4.6) |
| `dl_every` | 15 | Unduhan Steam – Selama ada yang belum selesai: periksa setiap … detik [5–600] (3.4.6) |
| `dl_calm` | 60 | Unduhan Steam – Selain itu: periksa setiap … detik [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Unduhan Steam – Beri tahu aku hanya mulai … MB [0–1000000] (3.4.6) |
| `dl_tools` | mati | Unduhan Steam – Hitung juga alat Steam sendiri (Proton, redistributable) (3.4.6) |
| `dl_never` | `[]` | Unduhan Steam – Abaikan game ini. AppID, dipisah koma. Tidak ditampilkan dan tidak dilaporkan, dan idle tidak memberi jalan untuknya. (3.4.6) |
| `dl_keep` | 365 | Unduhan Steam – Simpan daftar selama … hari (0 = selamanya) [0–3650] (3.4.6) |
| `dl_desktop` | aktif | Unduhan Steam – Pesan di PC ini (3.4.6) |
| `dl_phone` | aktif | Unduhan Steam – Pesan di HP (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | save game (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | Cari juga save mereka (disarankan) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | Game yang kamu tambahkan sendiri ke Steam (2.5.5) |
| `savegame_nonsteam_hidden` | true | Juga yang disembunyikan di Steam (2.5.5) |
| `savegame_nonsteam_unknown` | true | Tampilkan meskipun tempat save tidak diketahui (2.5.5) |
| `savegame_nonsteam_match` | folder | Temukan di basis data (2.5.5) |
| `savegame_nonsteam_steam_places` | false | Periksa juga tempat yang hanya untuk versi Steam (2.5.5) |
| `savegame_nonsteam_folders` | [] | Folder dengan game lain (dipisahkan ;) (2.5.5) |
| `savegame_own_games` | [] | Game sendiri (2.5.5) |
| `savegame_registry_machine` | true | Juga kunci untuk semua pengguna PC (memulihkannya butuh hak administrator) (2.5.5) |
| `savegame_registry_mode` | merge | Saat memulihkan (2.5.5) |
| `savegame_registry_max_kb` | 10240 | Rem pengaman – paling banyak KB per game (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | editor save game (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 Save game (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Save game dalam teks biasa, menu cheat, dan mod (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | merapikan koleksi |
| `collections_auto_rules` | [] | aturan otomatis buatan sendiri untuk koleksi (1.5.3) |
| `collections_min_size` | 2 | koleksi terkecil dari aturan bawaan (1.5.3) |
| `store_search_facts_limit` | 200 | jumlah game yang ditanyakan per klik pada “Muat waktu tamat dan ProtonDB” di pencarian toko (1.9.0) |
| `proton_cache_days` | 30 | hari sampai ProtonDB ditanya lagi untuk sebuah game (1.9.0) |
| `proton_pause_ms` | 300 | jeda di antara dua pertanyaan ke ProtonDB dalam milidetik (1.9.0) |
| `bundles_auto` | aktif | Perbarui otomatis kalau daftarnya terlalu lama (2.1.1) |
| `bundles_cache_hours` | 24 | Terlalu lama setelah (jam) (2.1.1) |
| `bundles_full_days` | 14 | Telusuri lagi semua nomor setelah (hari) (2.1.1) |
| `bundles_pause_ms` | 500 | Jeda antar pertanyaan (ms) (2.1.1) |
| `bundles_limit` | 5000 | Baris yang ditampilkan paling banyak (0 = semua, disarankan 5000) (2.1.1) |
| `bundles_double` | store | Klik dua kali (2.1.1) |
| `cart_max_items` | 50 | Paling banyak per klik (2.1.1) |
| `cart_batch` | 10 | Dikirim bersama (2.1.1) |
| `cart_pause_ms` | 1000 | Jeda di antara dua kiriman (ms) (2.1.1) |
| `cart_confirm` | aktif | Tampilkan dulu daftar dengan harga hari ini (2.1.1) |
| `cart_warn_total` | 50 | Tanya sekali lagi di atas (€, 0 = tidak pernah) (2.1.1) |
| `cart_unmark` | aktif | Hapus tanda sesudahnya (2.1.1) |
| `cart_open` | browser | Sesudahnya (2.1.1) |
| `pkgs_on` | mati | Simpan seluruh katalog paket di cache (2.1.9) |
| `pkgs_scope` | hidden | Seberapa banyak (2.1.9) |
| `pkgs_stream` | aktif | Segarkan paket yang berubah dari daftar perubahan Steam (2.1.9) |
| `pkgs_minutes` | 5 | Lihat daftar perubahan setiap (menit) (2.1.9) |
| `pkgs_full_days` | 30 | Telusuri semuanya lagi setelah (hari) (2.1.9) |
| `pkgs_recent` | 100000 | Nomor paket terbaru dalam putaran singkat (2.1.9) |
| `pkgs_pause_ms` | 500 | Jeda antar pertanyaan (ms) (2.1.9) |
| `pkgs_single` | mati | Tampilkan juga paket berisi satu game di pencarian pack (2.1.9) |
| `mkt_on` | mati | Simpan seluruh pasar Steam di cache (2.3.8) |
| `mkt_scope` | all | Apa yang dimuat (2.3.8) |
| `mkt_auto` | aktif | Perbarui otomatis (2.3.8) |
| `mkt_days` | 7 | Perbarui setiap (hari) (2.3.8) |
| `mkt_pause` | 5 | Jeda di antara dua pertanyaan (detik) (2.3.8) |
| `mkt_rest_minutes` | 5 | Istirahat setelah "terlalu banyak permintaan" (menit, berlipat dua setiap kali) (2.3.8) |
| `mkt_only` | "" | Hanya game-game ini (AppID) (2.3.8) |
| `mkt_skip` | "" | Lewati game-game ini (AppID) (2.3.8) |
| `mkt_points` | 60 | Harga terdahulu yang disimpan per item (2.3.8) |
| `mkt_results` | 1000 | Hasil terbanyak yang ditampilkan pencarian (2.3.8) |
| `mkt_convert` | aktif | Konversi harga ke mata uangku (2.3.8) |
| `mh_on` | mati | Muat riwayat harga setiap item (2.4.4) |
| `mh_scope` | all | Apa yang dimuat (2.4.4) |
| `mh_own_first` | aktif | Item-ku sendiri sebelum yang lain (2.4.4) |
| `mh_order` | offers | Yang didahulukan (2.4.4) |
| `mh_days` | 0 | Tanyakan riwayat lagi ke Steam (2.4.4) |
| `mh_keep_days` | 0 | Berapa banyak riwayat yang disimpan (2.4.4) |
| `mh_min_offers` | 0 | Hanya item dengan minimal sekian penawaran (2.4.4) |
| `mh_min_price` | 0.0 | Hanya item mulai harga ini (dolar AS) (2.4.4) |
| `mh_only` | "" | Hanya game-game ini (AppID) (2.4.4) |
| `mh_skip` | "" | Lewati game-game ini (AppID) (2.4.4) |
| `mh_pause` | 8 | Jeda di antara dua pertanyaan (detik) (2.4.4) |
| `mh_adapt` | aktif | Melambat sendiri setelah "terlalu banyak permintaan" (2.4.4) |
| `mh_rest_minutes` | 5 | Istirahat setelah "terlalu banyak permintaan" (menit, berlipat dua setiap kali) (2.4.4) |
| `mh_cap_gb` | 10 | File ini boleh membesar paling banyak sampai (GB) (2.4.4) |
| `mh_min_free_gb` | 5 | Selalu sisakan sekian ruang kosong di drive (GB) (2.4.4) |
| `swap_need` | missing | Tukar kartu – Kamu dapat (2.6.5) |
| `swap_fair` | missing | Tukar kartu – Orang lain itu mendapat (2.6.5) |
| `swap_keep` | 1 | Tukar kartu – Berapa banyak dari setiap kartu yang kamu simpan (2.6.5) |
| `swap_max` | 20 | Tukar kartu – Paling banyak sekian pertukaran per penawaran (0 = semua) (2.6.5) |
| `swap_foil` | aktif | Tukar kartu – Tukar juga kartu foil (foil hanya dengan foil) (2.6.5) |
| `swap_skip_full` | aktif | Tukar kartu – Lewati lencana yang sudah di level tertinggi (2.6.5) |
| `swap_keep_theirs` | 1 | Tukar kartu – Berapa banyak dari setiap kartu yang disimpan orang lain itu (2.6.5) |
| `swap_max_loss` | 0.0 | Tukar kartu – Kartumu boleh bernilai lebih paling banyak sekian (0 = berapa pun) (2.6.5) |
| `swap_skip_games` | – | Tukar kartu – Lewati game-game ini (AppID) (2.6.5) |
| `swap_remember_days` | 3 | Tukar kartu – Sisihkan kartu dari penawaran yang dibuka selama sekian hari (0 = tidak) (2.6.5) |
| `swap_most` | 50 | Tukar kartu – Paling banyak sekian orang per pencarian (0 = semua) (2.6.5) |
| `swap_pause` | 8 | Tukar kartu – Jeda di antara dua pertanyaan (detik) (2.6.5) |
| `swap_login` | mati | Tukar kartu – Baca dengan login-mu sendiri (juga menampilkan inventaris yang terbuka hanya untuk teman) (2.6.5) |
| `swap_fill` | aktif | Tukar kartu – Sebutkan kartunya di tautan ke halaman pertukaran (2.6.5) |
| `swap_only` | mati | Tukar kartu – Hanya tampilkan orang dengan pertukaran yang cocok (2.6.5) |
| `swap_hours` | 12 | Tukar kartu – Kartu teman dianggap terbaru selama sekian jam (2.6.5) |
| `swap_people` | [] | Tukar kartu – Tambah orang (2.6.5) |
| `swap_hidden` | [] | Tukar kartu – Jangan pernah tanya orang ini (2.6.5) |
| `buy_goal` | `set` | Beli kartu yang kurang – Tujuan: `set` = selesaikan setiap set satu kali / `level` = sampai level lencana yang dipilih (4.0.1) |
| `buy_level` | 5 | Beli kartu yang kurang – Kumpulkan kartu sampai level lencana ini [1–5] (3.2.7) |
| `buy_foil` | mati | Beli kartu yang kurang – Juga lencana foil (mahal) (3.2.7) |
| `buy_min_have` | 1 | Beli kartu yang kurang – Hanya set dengan minimal sekian kartu berbeda (0 = juga set yang belum dimulai) [0–20] (3.2.7) |
| `buy_min_share` | 0 | Beli kartu yang kurang – Hanya set yang lengkapnya minimal sekian persen [0–100] (3.2.7) |
| `buy_min_hours` | 0 | Beli kartu yang kurang – Hanya game dengan minimal sekian jam [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | Beli kartu yang kurang – Sekian set sekaligus (0 = semua) [0–500] (3.2.7) |
| `buy_order` | `fewest` | Beli kartu yang kurang – Set mana yang didahulukan: `fewest` = paling sedikit kartu kurang / `cheap` = termurah / `played` = paling sering dimainkan dulu / `name` = menurut nama (3.2.7) |
| `buy_max_card` | 0 | Beli kartu yang kurang – Lewati set dengan kartu yang lebih mahal dari ini (0 = tanpa batas) [0–1000] (3.2.7) |
| `buy_max_set` | 0 | Beli kartu yang kurang – Lewati set yang totalnya lebih mahal dari ini (0 = tanpa batas) [0–10000] (3.2.7) |
| `buy_budget` | 0 | Beli kartu yang kurang – Jangan melebihi jumlah ini sekaligus (0 = tanpa batas) [0–100000] (3.2.7) |
| `buy_skip_drops` | mati | Beli kartu yang kurang – Lewati game yang masih memberi kartu gratis (3.2.7) |
| `buy_skip_games` | – | Beli kartu yang kurang – Lewati game-game ini (AppID) (3.2.7) |
| `buy_again_days` | 1 | Beli kartu yang kurang – Jangan sarankan lagi set yang sudah dibuka di Steam selama sekian hari [0–60] (3.2.7) |
| `buy_per_page` | 15 | Beli kartu yang kurang – Kartu berbeda di satu halaman Steam [1–100] (3.2.7) |
| `buy_open` | aktif | Beli kartu yang kurang – Baca yang sudah terlalu lama saat halaman dibuka (3.2.7) |
| `buy_pause` | 3 | Beli kartu yang kurang – Jeda di antara dua pertanyaan (detik) [1–60] (3.2.7) |
| `buy_hours` | 6 | Beli kartu yang kurang – Kartu dan harga dianggap terbaru selama sekian jam [1–720] (3.2.7) |
| `buy_all` | aktif | Beli kartu yang kurang – Baca harga semua set yang cocok sedikit demi sedikit di latar belakang (3.9.8) |
| `buy_all_pause` | 8 | Beli kartu yang kurang – Jeda di antara dua pertanyaan di latar belakang (detik) [3–120] (3.9.8) |
| `buy_all_days` | 7 | Beli kartu yang kurang – Baca ulang harga di latar belakang setelah sekian hari [1–90] (3.9.8) |
| `fc_by` | `total` | Bandingkan dengan teman – Peringkat dihitung dari: `total` = semua jam / `recent` = dua minggu terakhir (3.1.2) |
| `fc_view` | `friends` | Bandingkan dengan teman – Tampilkan dulu: `friends` = Teman / `together` = Satu teman / `games` = Game demi game (3.1.2) |
| `fc_open` | aktif | Bandingkan dengan teman – Baca yang sudah terlalu lama saat halaman dibuka (3.1.2) |
| `fc_free` | aktif | Bandingkan dengan teman – Hitung game gratis yang pernah dimainkan (3.1.2) |
| `fc_private` | aktif | Bandingkan dengan teman – Tampilkan juga teman tanpa jam yang terlihat (3.1.2) |
| `fc_played` | mati | Bandingkan dengan teman – Hanya game yang dimainkan keduanya (3.1.2) |
| `fc_min_hours` | 0 | Bandingkan dengan teman – Game: hanya mulai sekian jam (0 = semua) [0–10000] (3.1.2) |
| `fc_skip_games` | – | Bandingkan dengan teman – Lewati game-game ini (AppID) (3.1.2) |
| `fc_most` | 0 | Bandingkan dengan teman – Paling banyak sekian teman sekaligus (0 = semua) [0–2000] (3.1.2) |
| `fc_pause` | 1 | Bandingkan dengan teman – Jeda di antara dua pertanyaan (detik) [0–60] (3.1.2) |
| `fc_hours` | 24 | Bandingkan dengan teman – Jam teman dianggap terbaru selama sekian jam [1–720] (3.1.2) |
| `fc_hidden` | [] | Bandingkan dengan teman – Jangan pernah tanya orang ini (3.1.2) |
| `ng_kind` | `any` | Malam game – Bisa dimainkan bagaimana: `any` = Semua game multipemain / `online` = Online / `coop` = Bersama (co-op) / `versus` = Saling melawan / `couch` = Di satu sofa / `lan` = Di jaringan lokal (3.6.7) |
| `ng_show` | `any` | Malam game – Siapa yang punya: `any` = Semua yang bisa / `all` = Semua punya / `share` = Satu salinan cukup / `buy` = Ada yang belum punya (3.6.7) |
| `ng_sort` | `played` | Malam game – Urutan: `played` = Jam gabungan terbanyak / `fresh` = Yang jarang dimainkan dulu / `liked` = Ulasan terbaik dulu / `name` = Menurut nama / `price` = Termurah dulu (3.6.7) |
| `ng_played` | `any` | Malam game – Sudah dimainkan: `any` = Baru dan sudah dikenal / `new` = Baru untuk semua / `known` = Semua sudah kenal (3.6.7) |
| `ng_missing` | 1 | Malam game – Sarankan membeli jika yang belum punya paling banyak sekian orang (0 = tidak pernah) [0–10] (3.6.7) |
| `ng_price` | 0 | Malam game – Sarankan membeli sampai harga ini per orang (0 = berapa pun) [0–500] (3.6.7) |
| `ng_reviews` | 0 | Malam game – Ulasan: minimal sekian persen positif (0 = berapa pun) [0–100] (3.6.7) |
| `ng_share` | aktif | Malam game – Hitung juga game dengan Remote Play Together, yang cukup dengan satu salinan (3.6.7) |
| `ng_free` | aktif | Malam game – Tampilkan game gratis yang masih harus ditambahkan seseorang (3.6.7) |
| `ng_most` | 2000 | Malam game – Tanyakan ke toko paling banyak sekian game [100–20000] (3.6.7) |
| `ng_open` | aktif | Malam game – Baca yang kurang begitu grupnya berubah (3.6.7) |
| `ng_names` | aktif | Malam game – Sebutkan di teks salinan siapa yang belum punya gamenya (3.6.7) |
| `ng_skip` | – | Malam game – Lewati game-game ini (AppID) (3.6.7) |
| `ng_hours` | 24 | Malam game – Jawaban dari toko berlaku sekian jam [1–168] (3.6.7) |
| `fa_by` | `unlocked` | Bandingkan pencapaian – Peringkat dihitung dari: `unlocked` = pencapaian terbuka / `perfect` = game dengan 100 % / `average` = rata-rata kemajuan (3.2.6) |
| `fa_view` | `friends` | Bandingkan pencapaian – Tampilkan dulu: `friends` = Teman / `together` = Satu teman / `games` = Game demi game (3.2.6) |
| `fa_show` | `all` | Bandingkan pencapaian – Tampilkan dari satu teman: `all` = semua game / `theirs` = temanmu punya lebih banyak / `mine` = kamu punya lebih banyak (3.2.6) |
| `fa_open` | aktif | Bandingkan pencapaian – Baca yang sudah terlalu lama saat halaman dibuka (3.2.6) |
| `fa_secret` | mati | Bandingkan pencapaian – Tampilkan teks pencapaian tersembunyi (3.2.6) |
| `fa_started` | mati | Bandingkan pencapaian – Hanya game yang sudah dimulai keduanya (3.2.6) |
| `fa_min_total` | 0 | Bandingkan pencapaian – Game: hanya mulai sekian pencapaian (0 = semua) [0–5000] (3.2.6) |
| `fa_unplayed` | mati | Bandingkan pencapaian – Tanyakan juga game tanpa waktu bermain (lebih banyak pertanyaan ke Steam) (3.2.6) |
| `fa_most` | 0 | Bandingkan pencapaian – Paling banyak sekian teman sekaligus (0 = semua) [0–2000] (3.2.6) |
| `fa_pause` | 1 | Bandingkan pencapaian – Jeda di antara dua pertanyaan (detik) [0–60] (3.2.6) |
| `fa_single` | 50 | Bandingkan pencapaian – Kalau Steam hanya menjawab game demi game: tanyakan paling banyak sekian game per teman (0 = tidak ada) [0–500] (3.2.6) |
| `fa_hours` | 72 | Bandingkan pencapaian – Pencapaian teman dianggap terbaru selama sekian jam [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | Mode penghancuran diri – Hitung mundur pengaman (detik, minimal 120) (2.6.6) |
| `boom_what` | `idle` | Mode penghancuran diri – Jenis penghancuran diri. "Sungguhan" artinya: Steam memulai game seolah kamu mengeklik Main. Program, alat, dan game yang masih butuh pembaruan tidak ikut, begitu juga semua yang ditahan oleh perlindungan. Game yang berjalan lewat launcher lain mungkin harus kamu tutup sendiri. `idle` = Seluruh pustaka idle / `real` = Semua game terpasang, sungguhan / `both` = Keduanya: yang terpasang sungguhan, sisanya idle (3.0.2) |
| `boom_phone` | mati | Mode penghancuran diri – HP boleh memulai mode ini. Mati (disarankan): tidak ada HP yang bisa memulainya, HP admin pun tidak. Menghentikan selalu bisa. Sakelar ini hanya bisa diubah di PC ini. (3.0.2) |
| `boom_real_pause` | 5.0 | Mode penghancuran diri – Game sungguhan: jeda di antara dua game (detik) (3.0.2) |
| `boom_real_max` | 0 | Mode penghancuran diri – Game sungguhan: paling banyak (0 = semua) (3.0.2) |
| `boom_real_grace` | 10 | Mode penghancuran diri – Game sungguhan: waktu untuk menutup sendiri (detik) (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | Mode penghancuran diri – Yang dimulai (2.6.6) |
| `boom_excluded` | mati | Mode penghancuran diri – Mulai juga game yang dikecualikan (2.6.6) |
| `boom_wave` | 10 | Mode penghancuran diri – Game per gelombang (2.6.6) |
| `boom_wave_pause` | 1.0 | Mode penghancuran diri – Jeda di antara dua gelombang (detik) (2.6.6) |
| `boom_minutes` | 0 | Mode penghancuran diri – Akhiri setelah (menit, 0 = sampai kuhentikan) (2.6.6) |
| `boom_min_free_mb` | 0 | Mode penghancuran diri – Rem darurat: akhiri di bawah (MB memori kosong, 0 = mati) (2.6.6) |
| `boom_low_priority` | aktif | Mode penghancuran diri – Dahulukan Windows dan log dalam memakai prosesor (2.6.6) |
| `boom_resume` | aktif | Mode penghancuran diri – Sesudahnya lanjutkan yang tadi berjalan (2.6.6) |
| `boom_backup` | aktif | Mode penghancuran diri – Cadangkan pengaturan dan database sebelum mulai (2.6.6) |
| `boom_beat_seconds` | 1.0 | Mode penghancuran diri – Log crash: catat keadaan setiap (detik) (2.6.6) |
| `boom_keep_logs` | 10 | Mode penghancuran diri – Jumlah log crash yang disimpan (2.6.6) |
| `mw_on` | aktif | Alarm harga – Periksa harga di daftar pantauan (disarankan) (2.6.1) |
| `mw_minutes` | 30 | Alarm harga – Periksa setiap … menit (2.6.1) |
| `mw_desktop` | aktif | Alarm harga – Pesan di PC ini (2.6.1) |
| `mw_phone` | aktif | Alarm harga – Pesan di HP (2.6.1) |
| `mw_quiet` | mati | Alarm harga – Jam tenang: tidak ada alarm selama waktu ini (2.6.1) |
| `mw_quiet_from` | 22 | Alarm harga – Tenang dari (jam) (2.6.1) |
| `mw_quiet_to` | 8 | Alarm harga – Tenang sampai (jam) (2.6.1) |
| `mw_quiet_do` | later | Alarm harga – Alarm dari jam tenang (2.6.1) |
| `mw_new_drop` | 10 | Alarm harga – Beri tahu aku kalau turun … % (0 = tidak) (2.6.1) |
| `mw_new_rise` | 0 | Alarm harga – Beri tahu aku kalau naik … % (0 = tidak) (2.6.1) |
| `mw_new_days` | 7 | Alarm harga – Perubahan dihitung dalam (2.6.1) |
| `mw_new_once` | mati | Alarm harga – Bunyi sekali saja, lalu mati (2.6.1) |
| `mw_source` | lowest | Alarm harga – Harga mana yang dihitung (2.6.1) |
| `mw_confirm` | 1 | Alarm harga – Baru berbunyi setelah sekian pemeriksaan berturut-turut (2.6.1) |
| `mw_rearm` | 3 | Alarm harga – Siap berbunyi lagi setelah harganya kembali sebesar … % (2.6.1) |
| `mw_more` | 10 | Alarm harga – Bunyi lagi kalau harganya bergerak … % lagi (0 = tidak) (2.6.1) |
| `mw_repeat_hours` | 0 | Alarm harga – Ingatkan aku setiap … jam selama masih berlaku (0 = tidak) (2.6.1) |
| `mw_min_sold` | 0 | Alarm harga – Hanya berbunyi kalau minimal sekian terjual dalam 24 jam (2.6.1) |
| `mw_pause` | 8 | Alarm harga – Jeda di antara dua pertanyaan (detik) (2.6.1) |
| `mw_adapt` | aktif | Alarm harga – Melambat sendiri setelah "terlalu banyak permintaan" (2.6.1) |
| `mw_rest_minutes` | 5 | Alarm harga – Istirahat setelah "terlalu banyak permintaan" (menit, berlipat dua setiap kali) (2.6.1) |
| `mw_log_most` | 200 | Alarm harga – Berapa banyak alarm lewat yang disimpan (2.6.1) |
| `cleanup_steam_leftovers` | aktif | Sisa Steam |

## Remote HP
| Kunci | Bawaan | Arti |
|---|---|---|
| `remote_enabled` | mati | aktif/mati |
| `remote_port` | 8765 | port |
| `remote_address` (2.2.3) | – | Alamat di kode QR; kosong = yang pertama (jaringan rumah) |
| `remote_tls` | aktif | enkripsi |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | pembaruan sertifikat |
| `remote_relay` (2.1.6) | mati | Di rumah dan di luar |
| `remote_relay_url` | – | Alamat kotak surat |
| `remote_relay_access` / `remote_relay_key` | – | Dua kunci kotak surat, disimpan terenkripsi |
| `remote_relay_actions` | aktif | Kendalikan juga saat di luar rumah (mati: hanya melihat) |
| `remote_relay_login` | aktif | Masuk ke Steam juga saat di luar rumah |
| `remote_relay_log` | aktif | Tampilkan log juga saat di luar rumah |
| `remote_phones` (2.5.7) | – | HP yang disandingkan beserta kunci dan haknya, disimpan terenkripsi |
| `remote_new_role` | `control` | Hak HP yang baru disandingkan (`read`, `control`) |
| `remote_relay_admin` | aktif | HP admin boleh mengelola HP juga saat di luar rumah |
| `remote_control_login` | aktif | HP dengan “Kendali” juga boleh masuk ke Steam |
| `remote_control_settings` (2.9.8) | aktif | HP dengan “Kendali” boleh mengubah pengaturan program. Halaman tentang akses, login, dan layanan lain selalu butuh HP admin. |
| `remote_sync_phones` (3.1.5) | aktif | HP yang disandingkan dan boleh mengubah pengaturan ikut memakai pengaturan PC ini |
| `remote_friends` (3.2.1) | `all` | HP boleh melihat perbandingan dengan teman: `all` = Semua HP yang disandingkan / `control` = Hanya HP dengan “Kendali” atau “Admin” / `admin` = Hanya HP admin / `off` = Tidak ada HP, hanya PC ini. Nama dan jam bermain teman-temanmu lalu dikirim dari PC ini ke HP, selalu lewat jalur terenkripsi. HP tidak menyimpan apa pun. |
| `remote_friend_achievements` (3.2.6) | `same` | HP boleh melihat perbandingan pencapaian: `same` = Sama seperti untuk jam / `all` = Semua HP yang disandingkan / `control` = Hanya HP dengan “Kendali” atau “Admin” / `admin` = Hanya HP admin / `off` = Tidak ada HP, hanya PC ini. Nama teman-temanmu dan pencapaian mereka lalu dikirim dari PC ini ke HP, selalu lewat jalur terenkripsi. Steam toh menampilkan keduanya kepada semua orang, dan HP tidak menyimpan apa pun. |
| `remote_night` (3.6.7) | `same` | HP boleh melihat malam game: `same` = Sama seperti untuk jam / `all` = Semua HP yang disandingkan / `control` = Hanya HP dengan “Kendali” atau “Admin” / `admin` = Hanya HP admin / `off` = Tidak ada HP, hanya PC ini. Nama teman-temanmu dan game yang mereka punya lalu dikirim dari PC ini ke HP, selalu lewat jalur terenkripsi. Steam memang menampilkan keduanya kepada semua orang, dan HP tidak menyimpan apa pun. |
| `remote_paid` (3.3.0) | `admin` | HP mana yang boleh melihat harga yang dibayar: `all` = Semua HP yang disandingkan / `control` = Hanya HP dengan “Kendali” atau “Admin” / `admin` = Hanya HP admin / `off` = Tidak ada HP, hanya PC ini. Apa yang kamu beli dan berapa harganya lalu dikirim dari PC ini ke HP-HP itu, hanya lewat jalur terenkripsi. Tidak ada data pembayaran yang dibaca atau dikirim. |
| `remote_wishes` (3.3.3) | `all` | HP mana yang boleh melihat wishlist: `all` = Semua HP yang disandingkan / `control` = Hanya HP dengan “Kendali” atau “Admin” / `admin` = Hanya HP admin / `off` = Tidak ada HP, hanya PC ini. Daftarnya, harganya, dan keinginanmu lalu dikirim dari PC ini ke HP-HP itu, hanya lewat jalur terenkripsi. Mengubah keinginan butuh HP yang boleh mengendalikan. |
| `remote_saves` (3.3.4) | `all` | HP mana yang boleh melihat cadangan save game: `all` = Semua HP yang disandingkan / `control` = Hanya HP dengan “Kendali” atau “Admin” / `admin` = Hanya HP admin / `off` = Tidak ada HP, hanya PC ini. Yang dikirim ke HP-HP itu hanya nama game serta tanggal dan ukuran cadangannya, tidak pernah file. HP yang boleh mengendalikan juga bisa memulai pencadangan. |
| `remote_level` (3.3.5) | `all` | HP mana yang boleh melihat level Steam: `all` = Semua HP yang disandingkan / `control` = Hanya HP dengan “Kendali” atau “Admin” / `admin` = Hanya HP admin / `off` = Tidak ada HP, hanya PC ini. Level-mu, XP-mu, dan lencana dari cara termurah dikirim ke HP-HP itu. HP yang boleh mengendalikan juga bisa menyuruh PC bertanya lagi ke Steam. |
| `remote_steam_check` (3.3.7) | `all` | HP boleh melihat pemeriksaan Steam: `all` = Semua HP yang disandingkan / `control` = Hanya HP dengan “Kendali” atau “Admin” / `admin` = Hanya HP admin / `off` = Tidak ada HP, hanya PC ini. Halaman ini hanya menampilkan jawaban mana yang sesuai harapan, tidak pernah isinya. |
| `remote_shots` (3.3.8) | `all` | HP mana yang boleh melihat berapa banyak tangkapan layar: `all` = Semua HP yang disandingkan / `control` = Hanya HP dengan “Kendali” atau “Admin” / `admin` = Hanya HP admin / `off` = Tidak ada HP, hanya PC ini. Yang dikirim ke HP-HP itu hanya nama game, jumlah, tanggal, dan ukuran. HP yang boleh mengendalikan juga bisa menyuruh gambar baru disalin. |
| `remote_shot_pics` (3.3.8) | `off` | HP mana yang boleh melihat gambar kecil dari tangkapan layar: `all` = Semua HP yang disandingkan / `control` = Hanya HP dengan “Kendali” atau “Admin” / `admin` = Hanya HP admin / `off` = Tidak ada HP, hanya PC ini. Mati sampai kamu mengaktifkannya, karena tangkapan layar bisa memperlihatkan chat atau nama. Yang dikirim hanya pratinjau kecil dari Steam, lebarnya sekitar 200 piksel, lewat jalur terenkripsi, dan hanya saat kamu membuka sebuah game di aplikasi. HP tidak menyimpannya. |
| `remote_room` (3.4.0) | `all` | Siapa yang melihat drive dan game yang terpasang: `all` = Semua HP yang disandingkan / `control` = Hanya HP dengan “Kendali” atau “Admin” / `admin` = Hanya HP admin / `off` = Tidak ada HP, hanya PC ini. HP mendapat nama pendek setiap drive, ruang kosongnya, serta nama, ukuran, jam bermain sendiri, terakhir dimainkan, dan umur cadangan save game dari setiap game. Tanpa folder. Tidak ada yang bisa dihapus instalasinya dari HP. |
| `remote_diary` (3.4.1) | `all` | Siapa yang melihat buku harian bermain: `all` = Semua HP yang disandingkan / `control` = Hanya HP dengan “Kendali” atau “Admin” / `admin` = Hanya HP admin / `off` = Tidak ada HP, hanya PC ini. HP mendapat kapan kamu memainkan game apa dan berapa lama, serta jam sungguhan pustakamu. Dari HP tidak ada yang bisa diubah atau dihapus. |
| `remote_trophies` (3.4.3) | `all` | Lemari piala di HP: `all` = Semua HP yang disandingkan / `control` = Hanya HP dengan “Kendali” atau “Admin” / `admin` = Hanya HP admin / `off` = Tidak ada HP, hanya PC ini. HP mendapat nama pencapaianmu yang paling langka beserta gamenya, poin, dan jumlahnya. Game tersembunyi tidak ikut. |
| `remote_pile` (3.4.4) | `all` | Siapa yang melihat tumpukan memalukan: `all` = Semua HP yang disandingkan / `control` = Hanya HP dengan “Kendali” atau “Admin” / `admin` = Hanya HP admin / `off` = Tidak ada HP, hanya PC ini. HP mendapat nama game-mu dengan statusnya, jam bermainmu sendiri, waktu tamat, dan kapan kamu terakhir benar-benar bermain. HP juga bisa mengatur status sebuah game. |
| `remote_gone` (3.4.7) | `all` | Game yang tidak dijual lagi di HP: `all` = Semua HP yang disandingkan / `control` = Hanya HP dengan “Kendali” atau “Admin” / `admin` = Hanya HP admin / `off` = Tidak ada HP, hanya PC ini. HP mendapat nama game-game ini, sejak kapan hilang, dan jam bermainmu di dalamnya, kalau diminta juga dari wishlist-mu. Game tersembunyi tidak ikut. |
| `remote_addons` (3.4.9) | `all` | DLC game-gamemu di HP: `all` = Semua HP yang disandingkan / `control` = Hanya HP dengan “Kendali” atau “Admin” / `admin` = Hanya HP admin / `off` = Tidak ada HP, hanya PC ini. HP mendapat nama dan harga DLC yang kurang, serta jumlah DLC yang kamu punya di tiap game. Game tersembunyi tidak ikut. |
| `remote_launch` (3.5.0) | `control` | Opsi peluncuran di HP: `all` = Semua HP yang disandingkan / `control` = Hanya HP dengan “Kendali” atau “Admin” / `admin` = Hanya HP admin / `off` = Tidak ada HP, hanya PC ini. Hanya untuk dibaca: opsi peluncuran bisa memulai program apa pun, jadi hanya diubah di PC. Kata sandi dan kunci di dalamnya dihitamkan, game tersembunyi tidak ikut. |
| `remote_players` (3.5.2) | `all` | Jumlah pemain di HP: `all` = Semua HP yang disandingkan / `control` = Hanya HP dengan “Kendali” atau “Admin” / `admin` = Hanya HP admin / `off` = Tidak ada HP, hanya PC ini. HP mendapat nama game-mu, berapa orang yang memainkannya, dan jam bermainmu sendiri. Game tersembunyi tidak ikut. |
| `remote_cloud` (3.5.3) | `all` | Steam Cloud di HP: `all` = Semua HP yang disandingkan / `control` = Hanya HP dengan “Kendali” atau “Admin” / `admin` = Hanya HP admin / `off` = Tidak ada HP, hanya PC ini. HP melihat game beserta jumlah dan ukuran filenya, tidak pernah nama file atau isinya. Salinan selalu masuk ke PC. Game tersembunyi tidak ikut. |
| `remote_jotter` (3.5.5) | `control` | Catatan game di HP: `all` = Semua HP yang disandingkan / `control` = Hanya HP dengan “Kendali” atau “Admin” / `admin` = Hanya HP admin / `off` = Tidak ada HP, hanya PC ini. HP mendapat semua yang kamu tulis, nilaimu, statusnya, dan jammu, selalu terenkripsi. HP tidak menyimpan apa pun. HP yang boleh mengendalikan juga bisa menulis. Game tersembunyi tidak ikut. |
| `remote_shops` (3.5.6) | `all` | Game dari toko lain di HP: `all` = Semua HP yang disandingkan / `control` = Hanya HP dengan “Kendali” atau “Admin” / `admin` = Hanya HP admin / `off` = Tidak ada HP, hanya PC ini. HP mendapat nama, toko, apakah sebuah game terpasang, jam bermainmu, dan kecocokan dengan Steam. HP tidak pernah mendapat folder. Game tersembunyi tidak ikut. |
| `remote_companions` (3.5.8) | `control` | Program untuk game di HP: `all` = Semua HP yang disandingkan / `control` = Hanya HP dengan “Kendali” atau “Admin” / `admin` = Hanya HP admin / `off` = Tidak ada HP, hanya PC ini. HP melihat nama program, apakah terbuka, dan apa yang terakhir terjadi, tidak pernah file atau folder. HP yang boleh mengendalikan bisa mengaktifkan atau mematikan sebuah program. HP tidak bisa menambah atau memulainya. |
| `remote_mods` (3.5.9) | `all` | Mod Workshop di HP: `all` = Semua HP yang disandingkan / `control` = Hanya HP dengan “Kendali” atau “Admin” / `admin` = Hanya HP admin / `off` = Tidak ada HP, hanya PC ini. HP melihat mod dengan status dan ukurannya, tidak pernah melihat folder di PC ini. Salinan selalu berakhir di PC. Game tersembunyi tetap tersembunyi. |
| `remote_downloads` (3.4.6) | `all` | Siapa yang melihat unduhan Steam: `all` = Semua HP yang disandingkan / `control` = Hanya HP dengan “Kendali” atau “Admin” / `admin` = Hanya HP admin / `off` = Tidak ada HP, hanya PC ini. HP mendapat nama dan ukuran dari apa yang sedang dan sudah diunduh Steam, kecepatannya, dan apakah idle memberi jalan. Tidak ada folder. HP yang boleh mengendalikan bisa menyuruh idle memberi jalan atau berlanjut. |
| `remote_read_log` | aktif | HP dengan “Hanya lihat” boleh melihat log |
| `remote_phone_note` | aktif | Pesan di PC ini saat ada HP disandingkan |
| `remote_away_days` | 0 | Keluarkan HP yang tidak terlihat selama sekian hari (0 = tidak pernah) |
| `remote_patch_show` (2.9.4) | aktif | Tampilkan tanggal pembaruan keamanan untuk HP Android |
| `remote_patch_days` | 90 | Tandai pembaruan keamanan yang lebih lama dari sekian hari (0 = tidak pernah) |
| `remote_relay_pair` (2.7.2) | aktif | Sandingkan HP baru lewat kotak surat |
| `remote_invite_minutes` | 10 | Penyandingan dari mana saja: menit sampai kode QR kedaluwarsa |
| `remote_invite_phones` | 1 | Penyandingan dari mana saja: jumlah HP yang bisa masuk dengan satu kode QR |
| `chat_on` (2.5.8) | aktif | Messenger antara PC ini dan HP |
| `chat_between` | aktif | HP boleh saling menulis |
| `chat_read_only` | aktif | HP yang hanya boleh melihat, boleh menulis |
| `chat_road` | aktif | Juga di perjalanan, lewat kotak surat Cloudflare-mu |
| `chat_receipts` | aktif | Beri tahu yang lain apa yang sudah kubaca |
| `chat_sound` | aktif | Suara untuk pesan baru |
| `chat_secret` | mati | Tutupi pesan baru (sangat rahasia) |
| `chat_enter` | aktif | Enter mengirim, Shift + Enter membuat baris baru |
| `chat_note` | `name` | Pemberitahuan untuk pesan baru (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | Pesan baru hancur sendiri setelah dibaca (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | Hapus pesan di perangkat ini setelah (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | Pesan yang belum sampai menunggu selama (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | Kunci surat baru setelah (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | Pengaturan sama di semua perangkat: Dibagikan dari messenger (`note` = Pemberitahuan untuk pesan baru, `receipts` = Beri tahu yang lain apa yang sudah kubaca, `secret` = Tutupi pesan baru (sangat rahasia), `burn` = Pesan baru hancur sendiri setelah dibaca, `keep` = Hapus pesan di perangkat ini setelah, `keys` = Kunci surat baru setelah, `groups` = Ubah grup dari perangkat mana pun) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | Pengaturan sama di semua perangkat: Dibagikan dari pengaturan lain (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | aktif | Simpan riwayat ping |
| `ping_keep_days` | 365 | Simpan ping selama (hari). 0 = selamanya. Paling banyak 4.000 pengukuran terbaru yang disimpan. |
| `nb_way` (2.9.6) | `calm` | Kapan pesannya datang? `calm` = Digabung, begitu tidak ada yang baru lagi (disarankan), `every` = Digabung, dengan jarak tetap, `daily` = Digabung, sekali sehari, `each` = Langsung, satu per satu (banyak pesan) |
| `nb_kinds` | `free, game` | Apa yang digabung: `free` = Paket gratis baru ditambahkan, `game` = Sebuah game mencapai targetnya, `other` = Semua yang lain (acara Steam, harga, internet terputus …) |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | Tidak ada yang baru selama (menit) / Tetapi tunggu paling lama (menit) |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | Jarak (menit) / Pada jam berapa (0–23) |
| `nb_names` | 5 | Sebutkan sekian paket atau game (0 = hanya jumlahnya) |
| `nb_ver_way` (4.0.2) | `pace` | Versi baru program ini: `pace` = Yang pertama langsung, berikutnya digabung (disarankan), `daily` = Digabung, sekali sehari, `each` = Langsung, satu per satu (banyak pesan) |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | Pesan berikutnya paling cepat setelah (jam) / Pada jam berapa (0–23) |
| `push_enabled` (1.8.8) | mati | Kirim pesan ke HP |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | Apa yang dilaporkan: `game` = Sebuah game mencapai targetnya, `finished` = Semuanya selesai, `stopped` = Berhenti padahal masih ada pekerjaan, `standby` = Menunggu game baru, `free` = Paket gratis baru ditambahkan, `notice` = Acara Steam (obral, stiker, tanggal), `offline` = Alarm: PC tidak bisa dijangkau lagi, `started` = Ada yang dimulai |
| `push_topic` | – | Kanal pribadi (rahasiakan seperti kata sandi) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | Server ntfy / Token akses (opsional) |
| `push_offline_minutes` / `push_offline_running` | 30 / aktif | Alarm offline setelah (menit) / Alarm offline hanya selama ada yang berjalan |
| `push_names` / `push_pc_name` | aktif / mati | Sebutkan nama game / Sebutkan nama PC ini |
| `push_collect_minutes` | 5 | Kumpulkan game yang selesai selama (menit, 0 = langsung beri tahu) |
| `push_priority` | 3 | Tingkat penting (1 = tanpa suara, 5 = mendesak) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | mati / 22 / 8 | Jam tenang: tiba tanpa suara / Tenang dari (jam) / Tenang sampai (jam) |
| `push_alarm_loud` | mati | Alarm offline boleh berbunyi bahkan saat itu |
| `push_day_max` | 100 | Pesan per hari paling banyak |
| `push_click` | aktif | Mengetuk pesan membuka aplikasi HP kita |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | mati | Kabar ke Discord, Telegram, dan lainnya – Kirim kabar ke sini (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | Apa yang dilaporkan: `game` = Sebuah game mencapai targetnya, `finished` = Semuanya selesai, `stopped` = Berhenti padahal masih ada pekerjaan, `standby` = Menunggu game baru, `free` = Paket gratis baru ditambahkan, `event` = Acara Steam (obral, stiker, tanggal), `check` = Kawat jebakan: pantau waktu bermain, `limit` = Semua tempat di Steam terpakai, `net` = Internet terputus, `morning` = Laporan selamat pagi, `price` = Alarm harga, `giveaway` = Game gratis di toko lain, `release` = Kalender rilis, `news` = Berita game-gamemu, `power` = Tidur PC, `started` = Ada yang dimulai, `paid` = Harga yang dibayar (3.3.0), `cards` = Penjaga kartu (3.3.1), `wish` = Wishlist dan alarm diskon (3.3.3), `saves` = Cadangkan save game secara otomatis (3.3.4), `level` = Level Steam (3.3.5), `steam` = Pemeriksaan Steam (3.3.7), `shots` = Salin tangkapan layar secara otomatis (3.3.8), `room` = Kosongkan ruang di drive yang penuh (3.4.0), `diary` = Buku harian bermain (3.4.1), `trophy` = Lemari piala (3.4.3), `pile` = Tumpukan memalukan (3.4.4), `download` = Unduhan Steam (3.4.6), `gone` = Tidak dijual lagi (3.4.7), `addon` = DLC game-gamemu (3.4.9), `players` = Jumlah pemain (3.5.2), `cloud` = Save game di Steam Cloud (3.5.3), `mods` = Mod Workshop (3.5.9), `shops` = Game dari toko lain (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | aktif | Sebutkan nama game |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | mati | Selalu tiba tanpa suara |
| `out_discord_url` / `out_discord_card` | – / aktif | Discord: URL webhook (rahasiakan) / Sebagai kartu berwarna, bukan teks biasa |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: Token bot-mu / Nomor chat atau @channel / Topik grup (nomor, 0 = tidak ada) |
| `out_home_way` | `panel` | Home Assistant: Tiba sebagai: `panel` = Catatan di Home Assistant, `notify` = Pesan ke perangkat (notify), `event` = Peristiwa untuk otomatisasi, `webhook` = Webhook (tanpa token) |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Alamat Home Assistant / Token akses jangka panjang / Layanan, misalnya mobile_app_my_phone / ID webhook (rahasiakan) |
| `out_web_url` / `out_web_token` | – | Alamatmu sendiri (webhook): Alamat (https://…) / Token akses (opsional, dikirim sebagai Bearer) |
| `out_web_form` | `json` | Format: `json` = JSON dengan semua detail, `slack` = Slack (juga Mattermost, Rocket.Chat), `text` = Teks biasa |
| `out_home_alive` / `out_web_alive` | 0 | Tanda hidup setiap (menit, 0 = tidak ada) |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | mati / 22 / 8 | Jam tenang: tiba tanpa suara / Tenang dari (jam) / Tenang sampai (jam) |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / mati / 200 | Kumpulkan game yang selesai selama (menit, 0 = langsung beri tahu) / Sebutkan nama PC ini / Pesan per hari paling banyak |
| `phone_login` (2.0.3) | aktif | Masuk ke Steam dengan HP: Izinkan masuk dengan HP |
| `phone_login_keep` | aktif | Simpan login ini terenkripsi dan perbarui secara otomatis |
| `phone_login_notify` | aktif | Beri tahu HP kalau perlu masuk lagi |
| `phone_login_screen` | aktif | Tampilkan kode QR di layar PC |
| `phone_login_warn` | aktif | Peringatkan lebih awal kalau login tidak bisa lagi diperbarui otomatis |
| `phone_login_minutes` | 5 | Tunggu persetujuan (menit) (1–30) |
| `phone_login_name` | – | Nama yang ditampilkan Steam untuk PC ini (kosong = otomatis) |
| `morning_enabled` (1.9.6) | aktif | Laporan selamat pagi: Kirim laporan |
| `morning_hour` / `morning_minute` | 8 / 0 | Jam (0–23) / Menit (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | Pada hari-hari ini |
| `morning_late_hours` | 6 | PC mati: tetap kirim sampai sekian jam kemudian (0 = hanya tepat waktu) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | Isi laporan: `hours` = Jam bermain, `games` = Game dengan jam terbanyak, `free` = Game gratis baru, `ach` = Pencapaian baru, `errors` = Galat, `now` = Apa yang sedang berjalan, `total` = Total waktu bermain, `joke` = Kalimat penutup |
| `morning_top` | 3 | Nama per baris paling banyak |
| `morning_skip_empty` | mati | Jangan kirim apa-apa kalau tidak ada yang terjadi |
| `morning_phone` / `morning_desktop` | aktif / mati | Pesan di HP / Pesan di PC ini |
| `morning_push_names` | mati | Kirim juga nama game lewat server push pihak luar (ntfy) |

## Asisten AI (MCP)
| Kunci | Bawaan | Arti |
|---|---|---|
| `ai_enabled` | mati | Asisten AI aktif/mati |
| `ai_control` | mati | izinkan kendali (mati = hanya baca) |
| `ai_port` | 8766 | port (hanya 127.0.0.1) |
| `ai_key` | – | kunci endpoint |
| `ai_blocked_tools` | `[]` | Yang boleh dipakai AI: Hapus centang sesuatu, dan tak ada lagi aplikasi AI yang melihatnya. Semua dicentang = disarankan. |
| `ai_max_page` | 200 | Entri terbanyak per jawaban (10–1000) |
| `ai_lock_tries` | 10 | Kunci salah sampai dikunci (3–100) |
| `ai_lock_seconds` | 60 | Lama penguncian dalam detik (10–3600) |
| `ai_plugin_link` | mati | Biarkan ekstensi/plugin Claude mencari alamat dan kunci sendiri (sebuah file yang hanya untuk akun penggunamu) |

## Ekstensi browser (2.7.8)

Menunjukkan di halaman Steam di browser-mu sejauh mana sebuah game di sini: jam, target, pencapaian, berjalan atau tidak. Satu klik memulai atau menghentikannya.

| Kunci | Bawaan | Arti |
|---|---|---|
| `browser_enabled` | mati | Izinkan ekstensi browser masuk |
| `browser_control` | aktif | Ekstensi boleh memulai dan menghentikan game. Mati: hanya melihat. Ekstensi tidak pernah bisa membuka pencapaian, dan game yang kamu lewati tetap dilewati. |
| `browser_port` | 8767 | port (hanya 127.0.0.1) |
| `browser_key` | – | kunci endpoint |
| `browser_lock_tries` | 10 | Kunci salah sampai dikunci (3–100) |
| `browser_lock_seconds` | 60 | Lama penguncian dalam detik (10–3600) |

## Baris perintah & mode server (1.5.5)
| Kunci | Bawaan | Arti |
|---|---|---|
| `cli_enabled` | aktif | Jendela ini menjawab baris perintah (disarankan) |
| `cli_achievements` | aktif | Perintah boleh mulai membuka pencapaian (setiap kali hanya dengan --yes) |
| `server_start` | `playtime` | Mode server memulai `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Menit menunggu Steam dan login-nya saat mulai (0 = selamanya) |
| `server_check_seconds` | 60 | Detik di antara dua pemeriksaan apakah Steam masih ada (0 = tidak pernah) |
| `server_status_minutes` | 30 | Menit di antara dua baris status di log (0 = tidak pernah) |
| `server_exit_when_done` | mati | Akhiri mode server kalau tidak ada lagi yang harus dikerjakan |
| `server_remote` | aktif | Mode server juga melayani remote HP (kalau diaktifkan) |
| `server_ai` | aktif | Mode server juga melayani asisten AI (kalau diaktifkan) |

## Cache
**Semuanya di bawah Pengaturan → “Cache & katalog Steam”:** Opsi untuk inventaris, riwayat, harga pasar, bundel game, ProtonDB, waktu tamat, persentase pencapaian, keluarga, papan peringkat, ping, dan gambar dulu tersebar di halaman dan jendela lain. Semuanya sudah pindah ke sini, diurutkan menurut topik; semua nilaimu tetap seperti semula. (2.4.3)

| Kunci | Bawaan | Arti |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = hanya di memori, dibangun ulang setiap kali mulai (1.3.1) |
| `catalog_memory` | `auto` | seberapa banyak katalog Steam yang ada di RAM: `full` = semuanya, `part` = hanya bagian aktif, `auto` = tergantung RAM yang terpasang (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`: semuanya di RAM mulai dari sekian GB (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: aplikasi yang data lengkapnya tetap di RAM (500–400000) |
| `cache_refresh` | `{}` | aturan penyegaran per cache: `auto`, `never`, atau setiap N `minutes`/`hours`/`days` setelah lengkap; paling cepat 60 menit (katalog, pemeriksaan profil, Free Packages) atau 15 menit (1.3.1) |
| `catalog_prices` | `false` | simpan harga sekarang dan harga terendah sepanjang masa dari setiap aplikasi berbayar di katalog, paling sering sekali sehari (1.3.1) |
| `profile_scan_scope` | `catalog` | game mana yang dicakup pemeriksaan profil Steam: `library` = hanya pustakamu, `catalog` = pustakamu, lalu sisa katalog Steam (disarankan); jawabannya tetap berlaku minimal 7 hari, apa pun kata `cache_refresh` (1.4.6) |
| `profile_page_delay` | `2.0` | detik di antara dua halaman toko pada pemeriksaan profil Steam, 1–60 (1.4.6) |

## Jadwal idle
| Kunci | Bawaan | Arti |
|---|---|---|
| `schedule_enabled` | `false` | jadwal aktif/mati (1.3.8) |
| `schedule_rules` | `[]` | sampai 50 aturan: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = Senin), `start`/`end` (`HH:MM`, akhir sebelum awal = melewati tengah malam, sama = sepanjang hari), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`YYYY-MM-DD[ HH:MM]`), `max_parallel` (0 = tidak berubah) |
| `schedule_modes` | `{}` | per fungsi: `outside` (`pause`, `stop`, `ignore`) dan `auto_start` |
| `schedule_log` | `true` | tulis setiap pergantian ke log |
| `schedule_apply_parallel` | `true` | aturan boleh menurunkan jumlah game yang berjalan bersamaan |

## Log
| Kunci | Bawaan | Arti |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | bagi log pada ukuran ini, 0 = tidak pernah |
| `log_keep_files` | 3 | bagian lama yang disimpan, 0 = semua |

## Editor statistik & pencapaian (1.3.7)
| Kunci | Bawaan | Arti |
|---|---|---|
| `stats_editor_enabled` | `true` | tawarkan editor statistik (klik kanan → *Edit statistik*) |
| `stats_confirm` | `always` | tanya sebelum menyimpan: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | patuhi min./maks. dari game |
| `stats_respect_increment_only` | `true` | patuhi “hanya boleh naik” (`false` = hanya peringatkan) |
| `stats_respect_max_change` | `true` | peringatkan tentang lompatan yang lebih besar dari yang diizinkan game per penyimpanan |
| `stats_edit_protected` | `false` | tetap ubah statistik terlindungi |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | tampilkan statistik terlindungi / laju rata-rata |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | peringatkan mulai dari perubahan sekian persen / sejumlah ini, 0 = tidak pernah |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | cadangkan sebelum menyimpan / jumlah cadangan yang disimpan per game, 0 = semua |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | tampilkan *Reset semuanya* / reset pencapaian juga |
| `stats_save_wait_seconds` | 5 | detik menunggu sampai Steam selesai menyimpan |
| `stats_float_decimals` | 2 | angka di belakang koma yang ditampilkan |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | tanya sebelum membuka/mengunci / muat persentase global |
| `achv_default_filter` | `all` | filter saat dibuka: `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | tetap ubah pencapaian terlindungi |
| `achv_allow_closed` | `false` | Coba juga pencapaian dari DLC yang tidak ada dan yang diarsipkan (2.5.9) |
