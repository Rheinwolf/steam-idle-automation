# Peta jalan

> 🌍 [English](../../ROADMAP.md) · [Deutsch](../de/ROADMAP.md) · [Français](../fr/ROADMAP.md) · [Español](../es/ROADMAP.md) · [Italiano](../it/ROADMAP.md) · [Português (BR)](../pt-BR/ROADMAP.md) · [Nederlands](../nl/ROADMAP.md) · [Polski](../pl/ROADMAP.md) · [Русский](../ru/ROADMAP.md) · [Українська](../uk/ROADMAP.md) · [Türkçe](../tr/ROADMAP.md) · [日本語](../ja/ROADMAP.md) · [简体中文](../zh-CN/ROADMAP.md) · [繁體中文](../zh-TW/ROADMAP.md) · [한국어](../ko/ROADMAP.md) · [العربية](../ar/ROADMAP.md) · [हिन्दी](../hi/ROADMAP.md) · [Bahasa Indonesia](../id/ROADMAP.md) · [Tiếng Việt](../vi/ROADMAP.md) · [ไทย](../th/ROADMAP.md) · [বাংলা](../bn/ROADMAP.md) · [اردو](../ur/ROADMAP.md) · [Español (Latinoamérica)](../es-419/ROADMAP.md) · [Português (Portugal)](../pt-PT/ROADMAP.md) · **Bahasa Melayu** · [Čeština](../cs/ROADMAP.md) · [Magyar](../hu/ROADMAP.md) · [Română](../ro/ROADMAP.md) · [Svenska](../sv/ROADMAP.md) · [Ελληνικά](../el/ROADMAP.md) · [Български](../bg/ROADMAP.md) · [Dansk](../da/ROADMAP.md) · [Suomi](../fi/ROADMAP.md) · [Norsk bokmål](../nb/ROADMAP.md) · [Hrvatski](../hr/ROADMAP.md) · [Slovenčina](../sk/ROADMAP.md) · [Lietuvių](../lt/ROADMAP.md) · [Slovenščina](../sl/ROADMAP.md) · [Latviešu](../lv/ROADMAP.md) · [Eesti](../et/ROADMAP.md) · [Gaeilge](../ga/ROADMAP.md)

[← Kembali ke halaman utama](README.md)

Setiap versi dan apa yang dibawanya. Butirannya ada di [log perubahan](CHANGELOG.md).

| Versi | Isi | Status |
|---|---|---|
| 0.0.1 | Commit pertama: repositori beserta READMEnya | ✅ |
| 0.0.2 | Kerangka projek, lesen, dokumentasi, terjemahan | ✅ |
| 0.0.3 | Pembaikan: workflow keluaran untuk repositori SHA-256 | ✅ |
| 0.0.4 | Worker latar belakang (`steam_api64.dll` melalui `ctypes`, beberapa versi SDK, pencapaian pilihan) | ✅ |
| 0.0.5 | Antara muka Tkinter, pemuatan pustaka, filter, baris gilir, fail kemajuan, `start.bat` | ✅ |
| 0.0.6 | Antara muka gelap modern dengan ringkasan terus: permainan yang berjalan, baki masa, bar kemajuan | ✅ |
| 0.0.7 | Sasaran masa bermain: setiap permainan hanya berjalan hingga sedikit melepasi sasaran, yang terpendek dahulu | ✅ |
| 0.0.8 | Mod “Hanya pencapaian”: buka pencapaian tanpa mengumpulkan masa bermain | ✅ |
| 0.0.9 | Seluruh pustaka: lesen percuma, aplikasi/alat yang dipasang, AppID sendiri, filter, kemajuan seluruh pustaka | ✅ |
| 0.1.0 | Pustaka Steam setempat yang lengkap (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), `steam_api64.dll` dicari automatik, `.exe` Portable & Installer | ✅ |
| 0.1.1 | Pembaikan: ujian pendek keluaran Windows di GitHub Actions | ✅ |
| 0.1.2 | Pembaikan: pencapaian dengan DLL Steam SDK 1.35–1.49 (melalui ISteamClient) | ✅ |
| 0.1.3 | Kelajuan pencapaian (paling banyak per permainan + jeda dalam saat) & folder data bersama yang boleh dipilih (`Documents\Steam Idle Automation`) | ✅ |
| 0.1.4 | Ringkasan pencapaian yang lengkap (`unlocked / total`, bar kemajuan, permainan berbaki & selesai, kemas kini terus) | ✅ |
| 0.1.5 | Butang Mula yang tahu mod sekarang, pratonton kelajuan pencapaian | ✅ |
| 0.1.6 | Jumlah sekali gus tersendiri untuk Pencapaian (`Games at once`, lalai 1), berasingan daripada idle masa bermain | ✅ |
| 0.1.7 | Kunci API pilihan (mod setempat segera melalui klien Steam + perbandingan kelebihan/kekurangan, mod hibrid tetap aktif) | ✅ |
| 0.1.8 | Pembersihan automatik baki Steam (cache shader kosong & registry terbiar daripada permainan yang tidak dipasang), petunjuk di antara muka & mula semula Steam sekali klik | ✅ |
| 0.1.9 | **🎁 Free Packages & siri automatik:** Carian & filter pakej percuma yang terperinci (SEMUA / tanpa demo / pencapaian / import SteamDB) → Tuntut (pusingan latar belakang 50/jam) → Muat semula → Pencapaian → Masa bermain | ✅ |
| 0.2.0 | **🎁 Ringkasan terus Free Packages & susunan pencapaian terbanyak dahulu:** Jadual terus 6 lajur berwarna, kedudukan `🏆 Most Achievements first`, pembaikan sesi CookieJar, `✔ Test session`, dan pengenalan masa jeda 50/jam yang boleh dipercayai | ✅ |
| 0.2.1 | **🎁 Free Packages di bawah Ringkasan, tetapan yang kemas & ujian masa jeda automatik:** Paparan Free Packages yang ringkas di dalam Ringkasan (`⏱` / `🏆` / `🎁`), tetapan sesi & siri pindah ke Tetapan, ujian masa jeda automatik 60 saat yang boleh ditetapkan & mula semula dari depan tanpa kehilangan apa pun | ✅ |
| 0.2.2 | **32 tempat bersama, Mula/Berhenti berasingan, `0 = off` / mod tanpa akhir & aliran terus SEMUA Free Packages + cache:** Masa bermain / Pencapaian / Free Packages berjalan berdikari dengan amaran `32/32`, kotak semak pencapaian lama di Tambahan dipadam, aliran masa nyata & cache `free_cache.json` untuk SEMUA pakej percuma tanpa had `x/50` | ✅ |
| 0.2.3 | **ETA yang belajar di ketiga mod (`eta_stats.json`):** Lama & masa selesai untuk Masa bermain, Pencapaian & Free Packages (mempelajari rentak beberapa hari dan makin lama makin tepat) + baki masa imbasan terus | ✅ |
| 0.2.4 | **Jadual maya untuk seluruh katalog (`VirtualTable`, 60 FPS untuk 66,000+ baris):** Had 450 baris dipadam, jadi setiap pakej percuma yang dimuatkan boleh ditatal, dengan lajur kedudukan `#` & penunjuk baris terus (`Rows 1–18 of 66,122`), ditambah jadual Masa bermain/Pencapaian maya & carian `packageinfo.vdf` melalui cache | ✅ |
| 0.2.5 | **Penyegaran semula automatik (semasa mula & selama berjalan) + mod siap sedia:** Selalu memuat semula pustaka semasa mula, secara berkala selama berjalan (boleh ditetapkan, lalai 3 min), dan automatik semasa Free Packages menuntut permainan baru – selepas selesai, Masa bermain/Pencapaian tetap **⏸ Siap sedia** menunggu permainan baru hingga dihentikan secara manual | ✅ |
| 0.2.6 | **Pengimbas Free Packages 100 % yang tahan jatuh harga:** Menunggu `HTTP 429` dengan sabar, dengan kira detik terus & kelajuan yang menyesuaikan, mencuba lagi automatik pada `5xx` / masa habis / `IncompleteRead` & halaman kosong di tengah katalog, sehingga imbasan 10,000–66,000+ entri berjalan hingga 100 % tanpa berhenti di tengah jalan | ✅ |
| 0.2.7 | **Serlahan baris + klik dua kali ke Steam, pembaikan UTF-8 worker & imbasan 100 % yang pasti:** Klik menyerlahkan seluruh baris, klik dua kali (`Enter`) membuka halaman gedung Steam-nya; ranap `cp1252` pada worker kerana nama pencapaian Unicode dibaiki; imbasan katalog `Released_DESC` yang pasti (tanpa ~30 % pendua) + amaran sesi tamat tempoh yang tidak menghalangi | ✅ |
| 0.2.8 | **Daftar masuk melalui pelayar mini Steam lalai & kemas kini sesi automatik setiap 24 jam (`steam_login.py`):** Tetingkap `🌐 Steam Login` sekali klik (Edge/Chrome/Brave) membaca & menyemak `sessionid` + `steamLoginSecure` secara automatik tanpa DevTools F12, ditambah kemas kini cookie 24 jam secara senyap di latar belakang jika "Ingat saya" aktif | ✅ |
| 0.2.9 | **Pembaikan pelayar mini dengan Edge di Windows 11:** Membaiki pembatalan terlalu awal akibat Edge memulakan semula dirinya (`--edge-skip-compat-layer-relaunch`), memantau pelayar melalui CDP, menutup dengan bersih melalui `Browser.close` tanpa proses yatim, dan mengarahkan ke laman utama gedung Steam, bukan `/account/licenses/` | ✅ |
| 0.3.0 | **Log debug berterusan yang boleh ditetapkan (`debug_log.py`):** 3 tahap (**Mati** / **Hanya yang penting** / **Semuanya**, jejak lengkap termasuk `worker --debug`, HTTP/CDP/pool/ranap) dalam satu `steam_idle.log` berterusan dengan baris kosong di setiap mula semula, rahsia disamarkan automatik & bar alat cepat di tab **📜 Log** | ✅ |
| 0.3.1 | **Langkau automatik selepas 3× yang selamat terhadap masa jeda & senarai terlepas yang boleh diklik:** Melepasi automatik Free Packages yang tidak dapat dituntut / terkunci wilayah selepas 3 penolakan yang dipastikan bukan masa jeda, menyimpan alasan tepatnya di `claimed_free.json`, dan membuat **`X skipped ↗`** di bawah **Ditambah** boleh diklik, dengan filter kategori, carian, pautan gedung Steam & **↻ Cuba lagi** | ✅ |
| 0.3.2 | **Bar tatal yang selalu kelihatan, lebih besar, dan kontras:** Tinggi pegangan minimum 10 % (`virtual_table.py`), jadi senarai 25,000–100,000+ baris tidak pernah menciutkannya hingga 1 px, gaya Steam biru keluli permanen ~19 px dengan garis pegangan, tidak pernah terpotong, dan juga menggantikan bar tatal tab Log yang suka bersembunyi | ✅ |
| 0.3.3 | **Menu klik kanan untuk melepasi Free Packages secara manual:** Klik kanan baris pakej mana pun untuk melepasi (atau membatalkannya), membuka halaman Steam-nya, atau menyalin AppID/SubID – terus berlaku malah selama masa jeda dan muncul di **👤 Dilangkau manual** dalam dialog **`X skipped ↗`** | ✅ |
| 0.3.4 | **Ujian rawak daripada seluruh katalog melawan 3+ pakej terkunci berturut-turut:** Sebelum menyatakan masa jeda pada 3× `HTTP 500` berturut-turut, hingga 2 pakej rawak baru daripada seluruh katalog diuji – tidak tersekat lagi malah dengan 10+ permainan terkunci wilayah di paling atas (ujian masa jeda juga dirawakkan) | ✅ |
| 0.3.5 | **Ujian rawak yang gagal dikemaskan & warna jadual lebih jelas:** Ujian rawak yang gagal terus kembali ke `"waiting"` di tempat asalnya (tiada baris hijau yang tersangkut); kuning hangat untuk permintaan yang sedang berjalan, hijau hanya untuk pakej yang sudah ditambah | ✅ |
| 0.3.6 | **Susunan pencapaian yang boleh dipilih (7 mod + rawak semula terus):** Senarai pilihan di **🏆 Pencapaian** & Tetapan (`Progress`, `Most achievements first`, `Fewest first`, `Most open first`, `Name A→Z`, `Name Z→A`, `Random + Reshuffle`) dengan penyusunan semula baris gilir secara terus | ✅ |
| 0.3.7 | **Jadual Pencapaian sama 1:1 dengan baris gilir & beratur lagi melalui klik kanan:** Tajuk yang sudah disemak dengan pencapaian yang dilindungi pelayan berada kemas di `✔ checked (protected)` di bawah permainan yang benar-benar berbaki, dengan klik kanan **↻ Semak semula pencapaian** | ✅ |
| 0.3.8 | **Keluaran stabil lintas platform (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 & ARM64):** Steamworks lengkap untuk macOS/Linux (`libsteam_api.dylib` Universal2/ARM64 & `libsteam_api.so` ELF64), folder Steam (termasuk Flatpak/Snap), antara muka yang dikemaskan, pakej `.dmg` / `.tar.gz` / `.deb` & siri CI/keluaran di 4 sistem | ✅ |
| 0.3.9 | **Bar tajuk Windows gelap, senarai pilihan kemas & mula/tuntut satu entri melalui klik kanan:** Bar tajuk Windows 10/11 tetap gelap juga tanpa fokus, tiada lagi serlahan biru yang melekat, dan mula & tuntut satu permainan/pakej melalui klik kanan di ketiga mod (**⏱ Masa bermain**, **🏆 Pencapaian**, **🎁 Free Packages**) | ✅ |
| 0.4.0 | Free Packages terus menolak permainan baru ke Masa bermain dan Pencapaian | ✅ |
| 0.4.1 | Pembaikan: menutup tetingkap yang dimaksimumkan tidak lagi ikut mengklik tetingkap di belakangnya | ✅ |
| 0.4.2 | Edisi baru: aplikasi desktop native Flutter/Dart | ✅ |
| 0.4.3 | Edisi Flutter: semua fungsi aplikasi Python, ditambah ujian regresi | ✅ |
| 0.4.4 | Edisi Flutter: semua tetapan, cache kulit, log debug lengkap, dan installer Windows | ✅ |
| 0.4.5 | Free Packages: statistik terus, tetapan imbasan terus di tempat, 8 susunan | ✅ |
| 0.4.6 | Senarai Free Packages dibaiki: pencapaian, penyusunan, alasan jeda, nama, AppID, dan pilihan | ✅ |
| 0.4.7 | Flutter: tetapan yang asalnya hanya disimpan sekarang benar-benar berfungsi, pertanyaan keselamatan, "Paparkan senarai" dan "Ujian sesi" | ✅ |
| 0.4.8 | Flutter: menu klik kanan, senarai terlepas lengkap, penjelasan, folder data sendiri, susunan imbasan gedung | ✅ |
| 0.4.9 | Aplikasi Flutter dalam bahasa Inggeris dan Jerman dengan suis bahasa | ✅ |
| 0.5.0 | Aplikasi Python: susunan senarai Free Packages, tab status, dan kotak yang boleh diklik | ✅ |
| 0.5.1 | Permainan yang ditolak Steam dilangkau selama pusingan Pencapaian | ✅ |
| 0.5.2 | Installer berasingan untuk Python dan Flutter, label versi yang betul | ✅ |
| 0.5.3 | Python/Tkinter dan Flutter/Dart menjadi dua program berasingan | ✅ |
| 0.5.4 | Seluruh pustaka dijumpai lagi (cache appinfo Steam yang baru dan terbahagi) | ✅ |
| 0.5.5 | Susunan masa bermain (baki masa paling sedikit dahulu) dan berhenti di sasaran dengan boleh dipercayai | ✅ |
| 0.5.6 | Satu senarai dalam susunan mula, tab Pencapaian, Flutter Portable sebagai satu EXE | ✅ |
| 0.5.7 | 📱 Kawalan telefon untuk kedua-dua program | ✅ |
| 0.5.8 | Setup gabungan untuk kedua-dua program; setiap Setup sekali gus menjadi pengemas kini | ✅ |
| 0.5.9 | Kotak carian di setiap lajur jadual | ✅ |
| 0.6.0 | Had lesen percuma Steam yang sebenarnya, pembaikan HTTP 403, semua 84 kod hasil | ✅ |
| 0.6.1 | Versi portable untuk Linux (AppImage) dan macOS (ZIP) | ✅ |
| 0.6.2 | Permainan yang dimiliki daripada akaun Steam, semakan sebelum tuntut, filter abaikan/senarai hajat | ✅ |
| 0.6.3 | Pencapaian yang terlindungi dilangkau, perlindungan bayaran balik | ✅ |
| 0.6.4 | Cookie daftar masuk Steam disimpan di Windows Credential Manager | ✅ |
| 0.6.5 | 📱 Aplikasi telefon untuk Android dan iPhone | ✅ |
| 0.6.6 | Free Packages: hanya perkongsian percuma, demo benar-benar mati | ✅ |
| 0.6.7 | Paparan pencapaian untuk setiap permainan: buka atau kunci pencapaian satu demi satu | ✅ |
| 0.6.8 | Pembukaan pencapaian yang semula jadi: yang paling umum dahulu, jeda rawak | ✅ |
| 0.6.9 | Mod pengawal: menuntut perkongsian percuma berhad masa secara automatik | ✅ |
| 0.7.0 | Bersihkan lesen percuma | ✅ |
| 0.7.1 | Kumpulkan kad dagangan | ✅ |
| 0.7.2 | Idle dijeda selama anda bermain sendiri | ✅ |
| 0.7.3 | Menggunakan steamclient64.dll milik Steam sendiri | ✅ |
| 0.7.4 | Tukarkan banyak kunci Steam sekali gus | ✅ |
| 0.7.5 | Senarai hajat dan alarm diskaun | ✅ |
| 0.7.6 | Ruang cakera dan pemasangan | ✅ |
| 0.7.7 | Kawalan telefon disulitkan (TLS dengan pinning sijil) | ✅ |
| 0.7.8 | Pengurus simpanan permainan | ✅ |
| 0.7.9 | Permainan yang berjalan tidak lagi memaparkan pusingan sekarang dua kali | ✅ |
| 0.8.0 | Pengemasan pustaka pilihan, pembersihan lesen percuma yang lebih pintar | ✅ |
| 0.8.1 | Anggaran baki masa bertahap yang lebih pintar dan mempelajari rentak anda | ✅ |
| 0.8.2 | Sijil daripada pustaka kod yang teruji (tanpa kriptografi buatan sendiri) | ✅ |
| 0.8.3 | Sasaran idle "harga per jam" | ✅ |
| 0.8.4 | Kemas kini yang disahkan, kawalan telefon yang lebih selamat, imbasan kod disemak | ✅ |
| 0.8.5 | Papan pemuka statistik dengan nilai akaun | ✅ |
| 0.8.6 | Standard komuniti, templat, dan wiki dalam 17 bahasa | ✅ |
| 0.8.7 | Wiki lengkap: 12 halaman dalam 17 bahasa | ✅ |
| 0.8.8 | Wiki ditarik kembali untuk sementara | ✅ |
| 0.8.9 | Free Packages tetap disambung selepas internet terputus | ✅ |
| 0.9.0 | Wiki lengkap: 12 halaman dalam 17 bahasa | ✅ |
| 0.9.1 | Mula automatik bersama PC, disambung selepas mula semula, alarm luar talian di telefon | ✅ |
| 0.9.2 | DLC dan mod tanpa permainan asasnya dikenali | ✅ |
| 0.9.3 | Permainan dasar percuma dahulu, permainan berbayar dilangkau, "Cuba lagi yang dilangkau" dibaiki | ✅ |
| 0.9.4 | Cuba lagi pencapaian yang terlindungi, dialog muat semula Free Packages | ✅ |
| 0.9.5 | Cache Free Packages disimpan supaya mudah dibaca (satu entri per baris) | ✅ |
| 0.9.6 | Cuba lagi pencapaian yang terlindungi melalui menu di tabnya sendiri | ✅ |
| 0.9.7 | Pembilang yang jujur semasa mencari, dialog terbuka di atas tetingkap aplikasi | ✅ |
| 0.9.8 | Alasan yang jelas untuk setiap halaman gedung tanpa lesen percuma | ✅ |
| 0.9.9 | Setup menutup program yang berjalan lebih dahulu, mengekalkan pintasan desktop, paparan Design Alpha | ✅ |
| 1.0.0 | Early Access dikenali, Steam yang memutuskan tentang had pengaktifan | ✅ |
| 1.0.1 | Setup Design Alpha memaparkan senarai terus fail yang disalin | ✅ |
| 1.0.2 | Penyimpanan tahan ranap di kedua-dua aplikasi, pintu keluaran | ✅ |
| 1.0.3 | Pakej dituntut dalam susunan yang dipaparkan senarai | ✅ |
| 1.0.4 | Setiap keluaran dibuat tepat daripada commit yang memulakannya | ✅ |
| 1.0.5 | Tiada lagi "sesi tamat tempoh" palsu semasa had Steam tercapai | ✅ |
| 1.0.6 | Halaman tetapan dalam hingga tiga lajur pada skrin lebar | ✅ |
| 1.0.7 | Jumlah baki masa untuk ketiga mod | ✅ |
| 1.0.8 | Sasaran gabungan, ubah sasaran terus selama pusingan berjalan | ✅ |
| 1.0.9 | Jumlah pencapaian seperti pada profil Steam (boleh dimatikan) | ✅ |
| 1.1.0 | 🤖 Pembantu AI (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … boleh membaca dan (pilihan) mengawal program | ✅ |
| 1.1.1 | "Sambungkan Claude Desktop" menemui folder data Claude yang baru | ✅ |
| 1.1.2 | Tetap berjalan di sebelah jam (ikon tray dengan ringkasan), mengingat tetingkapnya | ✅ |
| 1.1.3 | Semakan profil Steam dijelaskan dalam tetapan dan boleh dimulakan dari awal; angka profil dibaiki | ✅ |
| 1.1.4 | Peta jalan lengkap lagi, setiap keluaran menjadi deployment GitHub | ✅ |
| 1.1.5 | .exe Windows dengan bootloader dan butiran fail sendiri (penerbit Rheinwolf), lebih sedikit alarm palsu Defender | ✅ |
| 1.1.6 | Setiap keluaran juga mendapat pakejnya; keluaran lama dicatat sebagai deployment | ✅ |
| 1.1.7 | Setiap fail JSON mudah dibaca dan disusun A–Z / 0–∞, entri baru terus di tempatnya | ✅ |
| 1.1.8 | Muat turun native Windows ARM64 untuk kedua-dua program (worker Steam tetap x64) | ✅ |
| 1.1.9 | Simpan seluruh katalog Steam dalam cache (kemas kini / bangun semula) dan folder cache sendiri | ✅ |
| 1.2.0 | Katalog mencatat setiap aplikasi (demo, DLC, mod …) dengan butiran gedung dan tetingkap statistik | ✅ |
| 1.2.1 | Satu log perubahan bersama: perubahan bersama ditulis sekali sahaja | ✅ |
| 1.2.2 | Penggandingan telefon disulitkan dengan Windows, kod sekali guna, PC dijumpai lagi, kata laluan TOTP sendiri, skrin awal aplikasi | ✅ |
| 1.2.3 | Pembaikan Flutter: menyulitkan tetapan lama tidak lagi menyekat config.json | ✅ |
| 1.2.4 | Satu Setup Windows beranimasi untuk kedua-dua program (x64/ARM64), fail satuan dalam satu ZIP | ✅ |
| 1.2.5 | Kemas kini dalam kiraan saat tanpa installer: muat turun di latar belakang, satu klik, permainan yang berjalan tetap disambung | ✅ |
| 1.2.6 | Program Flutter di Linux dan macOS, masing-masing satu Setup untuk Linux (.run) dan macOS (.dmg) | ✅ |
| 1.2.7 | Daftar masuk Steam bertahan melepasi kemas kini, menutup tetingkap daftar masuk tidak lagi membuat butangnya tersekat | ✅ |
| 1.2.8 | Semakan profil Steam kembali merangkumi seluruh katalog (jumlah dahulu, 429 memperlahankan) | ✅ |
| 1.2.9 | steamclient64.dll milik Steam sendiri menjadi lalai di mana-mana (DLL permainan = pilihan debug) | ✅ |
| 1.3.0 | Setiap deployment menyebut versinya, tiada celah lagi | ✅ |
| 1.3.1 | Semua cache dalam satu fail SQLite (steam_cache.db), pengurusan cache dalam tetapan | ✅ |
| 1.3.2 | Keluaran Windows lengkap daripada 1.3.1 (ujian Flutter juga di Windows) | ✅ |
| 1.3.3 | Selalu SQLite terbaru di kedua-dua program, versinya dipaparkan di pengurusan cache | ✅ |
| 1.3.4 | Pengurusan cache terus dan betul, cache Free Packages dengan semua jenis | ✅ |
| 1.3.5 | Setup Windows pratonton untuk setiap pull request (cuba sebelum dikeluarkan) | ✅ |
| 1.3.6 | Penyulitan AES-256 untuk semua rahsia di setiap sistem + pakej pemindahan (Argon2id) | ✅ |
| 1.3.7 | Editor statistik & pencapaian (ubah nilai seperti SAM/SGI, sandaran, 20 pilihan) | ✅ |
| 1.3.8 | Jadual idle: bila setiap fungsi boleh berjalan (peraturan, per fungsi, julat tarikh) | ✅ |
| 1.3.9 | Lokasi simpanan permainan di luar Steam Cloud daripada pangkalan data Ludusavi | ✅ |
| 1.4.0 | Antara muka Python dalam 17 bahasa, mengikuti bahasa sistem | ✅ |
| 1.4.1 | Editor simpanan permainan (JSON/INI/XML/plist/SQLite/registry/hex, sandaran sebelum setiap perubahan, 22 pilihan) | ✅ |
| 1.4.2 | Aplikasi iPhone native dengan Liquid Glass (iOS 26), ikon aplikasi baru, 26 pilihan reka bentuk | ✅ |
| 1.4.3 | Antara muka Flutter dalam 17 bahasa, mengikuti bahasa sistem | ✅ |
| 1.4.4 | Pembaikan: tetingkap Python membeku semasa "Cari kemas kini" | ✅ |
| 1.4.5 | Pembaikan: Free Packages tidak lagi menyenaraikan permainan yang belum dikeluarkan ("Segera hadir") | ✅ |
| 1.4.6 | Cache & katalog Steam di satu tempat, semakan profil tidak lagi mula semula daripada pustaka | ✅ |
| 1.4.7 | Tab Simpanan permainan sendiri: cari di seluruh pustaka, sunting, sandarkan, atau buka simpanan permainan sekali klik; klik kanan → Sunting simpanan permainan | ✅ |
| 1.4.8 | Pembaikan: roda tetikus ikut menatal tetingkap di belakang dialog | ✅ |
| 1.4.9 | Tab carian gedung: seluruh katalog Steam, filter, preset, sembunyikan permainan yang dimiliki | ✅ |
| 1.5.0 | Tetingkap kemas kini memaparkan perubahan bersama; kemas kini sekali klik untuk pemasangan bagi semua pengguna | ✅ |
| 1.5.1 | Free Packages: filter halus menurut nilai, tag, dan bahasa, playtest, jeda selama anda bermain | ✅ |
| 1.5.2 | Idle dijeda selama anda bermain di peranti lain (contohnya Steam Deck) | ✅ |
| 1.5.3 | Koleksi terisi sendiri menurut peraturan (demo, 100 %, genre, tag, nilai …), dengan pratonton dan sandaran | ✅ |
| 1.5.4 | Kelajuan pembukaan seperti benar-benar ditamatkan: susunan dan jeda daripada peratusan dunia atau profil awam seorang rakan | ✅ |
| 1.5.5 | Baris arahan dan mod pelayan tanpa tetingkap, ditambah image Docker dengan Steam | ✅ |
| 1.5.6 | Pembantu AI juga dalam program Flutter; plugin Claude betul-betul di setiap keluaran; tetingkap penyambung dengan lampu | ✅ |
| 1.5.7 | Simpanan permainan dalam bahasa yang jelas, menu cheat untuk 20 permainan, mod daripada repositori GitHub-nya sendiri (hanya permainan luar talian) | ✅ |
| 1.5.8 | Tetingkap Python baru (Qt) dengan reka bentuk, cahaya berjalan, dan tatalan lancar; tetingkap klasik tetap tersedia | ✅ |
| 1.5.9 | Bertukar di antara akaun Steam anda sendiri tanpa kata laluan; setiap akaun dengan senarai dan tetapannya sendiri | ✅ |
| 1.6.0 | Satu Setup beranimasi untuk Linux: kedua-dua program, x86_64 dan ARM64 dalam satu fail | ✅ |
| 1.6.1 | Kad dagangan, inventori, dan Pasaran Komuniti dalam satu tetingkap: harga, nilai permata, kad yang kurang, menjual hanya selepas anda mengatakan ya | ✅ |
| 1.6.2 | Pembantu acara Steam: apa yang dikongsi percuma semasa jualan murah, apa yang masih berbaki, tarikh dan peringatan; baris gilir penemuan jika diminta | ✅ |
| 1.6.3 | Urus tangkapan skrin (sandarkan, pulihkan, eksport, tambah) dan fail Workshop, termasuk baki permainan yang sudah dipadam | ✅ |
| 1.6.4 | Sasaran idle “selama orang perlu untuk menamatkan permainannya” (IGDB atau masa anda sendiri) dengan lajur di pustaka | ✅ |
| 1.6.5 | 100 % tercepat di pustaka anda, carian panduan untuk setiap pencapaian, carta pencapaian yang anda buka dari semasa ke semasa | ✅ |
| 1.6.6 | Guna tempat pencapaian yang kosong untuk masa bermain | ✅ |
| 1.6.7 | Program Flutter: terus boleh digunakan selepas kemas kini, permainan yang berjalan tetap kelihatan, tetingkap terbuka di monitor yang betul | ✅ |
| 1.6.8 | Gambar permainan yang kurang dilengkapi daripada Steam dan SteamGridDB, gambar dalam senarai pustaka Python | ✅ |
| 1.6.9 | Keluarga Steam: permainan pinjaman beserta pemiliknya dan peraturan hati-hati untuk meng-idle-nya | ✅ |
| 1.7.0 | Semua fungsi baru diuji bersama: tempat bersama, tetingkap kecil, dan baki teks bahasa Jerman dibaiki | ✅ |
| 1.7.1 | Tetingkap kemas kini dengan seluruh log perubahan dalam bahasa anda; keluaran yang belum selesai dilangkau | ✅ |
| 1.7.2 | Tetingkap baru: tatalan lancar, filter tanpa menunggu, gambar dibaca lebih dahulu; permainan tetap berjalan apabila anda bertukar tetingkap | ✅ |
| 1.7.3 | Setup mengemas kini selagi permainan berjalan | ✅ |
| 1.7.4 | Gambar seluruh gedung Steam di muka, jika mahu: saiznya diukur dahulu, boleh dijeda dan diteruskan | ✅ |
| 1.7.5 | Permainan tanpa lesen dianggap sudah disemak, bukan berbaki selamanya | ✅ |
| 1.7.6 | Nombor baris di paling kiri setiap senarai permainan, hanya sebagai penunjuk selagi menatal | ✅ |
| 1.7.7 | Kemas kini automatik: mati, hanya muat turun, atau pasang sendiri, dengan masa carian anda sendiri dan tanpa pertanyaan Windows | ✅ |
| 1.7.8 | Gambar gedung dimuatkan lagi selepas Steam memindahkan pelayan gambarnya, dan ralat menyebut alasan yang sebenarnya | ✅ |
| 1.7.9 | Tetingkap baru kini teratur dan ringkas: entri menu sendiri, tetapan di tengah, zoom untuk senarai dan tetingkap | ✅ |
| 1.8.0 | Kemas kini automatik tidak lagi menunggu Free Packages, yang selepas itu disambung daripada tempatnya asal | ✅ |
| 1.8.1 | Free Packages juga disambung selepas kemas kini jika daftar masuk Steam tidak disimpan | ✅ |
| 1.8.2 | Masa bermain dikira satu kali: jam yang betul selepas kemas kini, berhenti, atau jeda | ✅ |
| 1.8.3 | Semua folder dalam satu ringkasan: pindahkan masing-masing ke tempatnya sendiri, disalin dan dibandingkan dengan selamat | ✅ |
| 1.8.4 | Pakej percuma baru datang terus daripada senarai perubahan Steam dan masuk ke depan baris gilir | ✅ |
| 1.8.5 | Kemas kini boleh diumumkan melalui push, bukan dicari; masa carian tetap sudah hilang | ✅ |
| 1.8.6 | Selepas kemas kini, tetingkap kembali dimaksimumkan dan di monitornya, malah jika asalnya dikecilkan | ✅ |
| 1.8.7 | Ikon di sebelah jam ada selama program berjalan | ✅ |
| 1.8.8 | Mesej push ke telefon, malah apabila aplikasi telefon ditutup, ditambah alarm jika PC tiba-tiba diam | ✅ |
| 1.8.9 | Pasaran kad: tawaran beli tertinggi, harga baru untuk jualan anda, membuat dan membuka booster pack, daftar masuk komuniti dibaiki | ✅ |
| 1.9.0 | Masa tamat, Steam Deck, dan ProtonDB di carian gedung dan peraturan koleksi, templat “Dikuasai” dan “Ditinggalkan” | ✅ |
| 1.9.1 | Lencana menunjukkan kad kurang mana yang ada di stok bot SteamCardExchange, dengan pautan (tiada tawaran tukar yang dihantar) | ✅ |
| 1.9.2 | Steam Deck: plugin Decky memaparkan status idle di Mod Permainan dan memulakan atau menghentikan PC | ✅ |
| 1.9.3 | Inventori sebagai halaman utama: tapis, lindungi, dan jual semua yang tidak pernah anda guna | ✅ |
| 1.9.4 | Dawai perangkap: aplikasi menyedari sendiri jika Steam tidak menambah masa bermain atau memaparkan jam lain | ✅ |
| 1.9.5 | Pemburu kedudukan di halaman statistik: jumlah masa bermain, kira detik terus ke sasaran berikutnya, gelaran kedudukan sendiri | ✅ |
| 1.9.6 | Laporan setiap pagi di telefon anda: jam, permainan percuma baru, pencapaian, dan ralat sejak semalam | ✅ |
| 1.9.7 | Satu butang menghentikan semuanya, butang kedua juga benar-benar menutup programnya | ✅ |
| 1.9.8 | Imbas balik tahunan: fail pekerja PC anda dengan jam, giliran kerja, dan surat rujukan, hanya daripada data yang tercatat | ✅ |
| 1.9.9 | Pemberitahuan jika anda sendiri memulakan permainan ke-33; permainan yang di-idle boleh memberi tempat | ✅ |
| 2.0.0 | Daftar masuk Steam mengemas kini dirinya tepat masa; jika tetap berakhir, hanya Free Packages yang menunggu | ✅ |
| 2.0.1 | Pemburu kedudukan juga dalam tetingkap klasik, satu jumlah masa bermain di mana-mana, had Steam dijelaskan dalam bahasa anda | ✅ |
| 2.0.2 | Memori jauh lebih sedikit: katalog Steam hanya ada satu kali di RAM, atau hanya bahagian aktifnya jika mahu | ✅ |
| 2.0.3 | Masuk ke Steam dari telefon: satu ketikan membuka aplikasi Steam, Free Packages disambung | ✅ |
| 2.0.4 | Program Python mula lebih cepat: tetingkap, ringkasan, dan permainan yang berjalan dahulu, bakinya satu demi satu | ✅ |
| 2.0.5 | Aplikasi iPhone: setiap kad dan setiap permainan membuka halaman, reka bentuk iOS 27, Aktiviti Terus, widget, Siri; halaman yang sama di Android | ✅ |
| 2.0.6 | Aplikasi iPhone sekarang bernama *Idle Kawalan jauh*, demo tanpa PC, siap untuk TestFlight dan AltStore PAL | ✅ |
| 2.0.7 | Tetingkap baru program Python yang lancar: reka bentuk, halaman, dan senarai terus bertindak balas, permainan yang berjalan berwarna hijau | ✅ |
| 2.0.8 | Senarai main mengandungi hingga 32 permainan kegemaran yang berjalan hingga anda menghentikannya, dan mod khas permainan berbayar | ✅ |
| 2.0.9 | Pencahayaan PC (RGB): papan kekunci, tetikus, dan kipas memaparkan cahaya berjalan daripada tetingkap | ✅ |
| 2.1.0 | Senarai masa bermain dengan tab Semua, Berbaki, Selesai, dan Dilangkau, selalu terus | ✅ |
| 2.1.1 | Carian gedung untuk pakej permainan murah dengan harga per permainan baru, dan permainan yang ditandakan masuk bersama ke troli Steam | ✅ |
| 2.1.2 | Steam Ladder di pemburu kedudukan: tempat anda di dunia, wilayah, dan negara, dan siapa yang anda pintas berikutnya | ✅ |
| 2.1.3 | Memindahkan folder: barnya berjalan terus; popup terbuka di tempat programnya berada; seluruh log perubahan tersimpan luar talian | ✅ |
| 2.1.4 | Satu penyimpanan gambar untuk semua tetingkap; senarai permainan, senarai hajat, inventori, dan harga terus ada selepas mula; semua cache dalam satu jadual | ✅ |
| 2.1.5 | Sambungkan folder data lama selepas Windows baru: dikenali dan digabungkan, tiada yang ditulis ganti | ✅ |
| 2.1.6 | Kawalan telefon di perjalanan tanpa VPN: melalui peti mel dalam akaun Cloudflare percuma milik anda sendiri; Tailscale tetap jadi pilihan dengan bantuan langkah demi langkah | ✅ |
| 2.1.7 | Permainan yang di-idle memberi tempat sendiri apabila anda memulakan permainan, jadi tetap 32; tiada 33 permainan selepas kemas kini | ✅ |
| 2.1.8 | Pencapaian dikira satu kali selama pusingan; masa bermain dan baris status mengikuti paparan yang terbuka; tetingkap klasik menggambar semula tanpa tersekat-sekat | ✅ |
| 2.1.9 | Katalog pakej: setiap pakej di Steam ada dalam pangkalan data cache, dijaga tetap segar oleh senarai perubahan Steam | ✅ |
| 2.2.0 | Tetingkap log perubahan: versi yang belum selesai ditandakan, dan setiap versi lama boleh dikembalikan | ✅ |
| 2.2.1 | Jadual di tab Pencapaian: pustaka, pakej percuma, dan setiap permainan di Steam, masing-masing dengan apa yang dikira profil Steam | ✅ |
| 2.2.2 | Kawalan telefon: senarai alamat mengatakan apa peranan Cloudflare dan sama ada sudah disiapkan | ✅ |
| 2.2.3 | Kawalan telefon: satu kad untuk di rumah dan di perjalanan, alamat tetap, dan laluan mana yang sedang digunakan | ✅ |
| 2.2.4 | Aplikasi telefon: terus terbuka dengan PC utama, ringkasannya boleh dimatikan, laluan sambungannya dipaparkan | ✅ |
| 2.2.5 | README baru: lencana, ikon aplikasi, dan gambar | ✅ |
| 2.2.6 | Aplikasi telefon: butang ping dengan milisaat ke PC dan kembali, log perubahan dengan mengetik versi aplikasi | ✅ |
| 2.2.7 | Tempat bersama: permainan yang paling jauh daripada sasarannya dijeda, yang hampir selesai tidak lagi menunggu selepas mula semula | ✅ |
| 2.2.8 | Satu tetingkap untuk program PC, yang menggunakan Qt; tetingkap klasik dan program Flutter untuk PC mendapat keluaran perpisahan | ✅ |
| 2.2.9 | Satu program untuk PC, bahagian 1: Program Flutter tidak lagi dibina | ✅ |
| 2.3.0 | Satu program untuk PC, bahagian 2: Kod sumber dipadam | ✅ |
| 2.3.1 | Satu program untuk PC, bahagian 3: Bakinya dipadam | ✅ |
| 2.3.2 | Satu program untuk PC: program Flutter tidak lagi disertakan, aplikasi telefon tetap ada | ✅ |
| 2.3.3 | Sejarah ping: setiap pengukuran disimpan di PC, dua arah, dan dipaparkan dalam aplikasi telefon | ✅ |
| 2.3.4 | Gambar baru di README: Satu program untuk PC | ✅ |
| 2.3.5 | Kemas kini kelihatan jelas: butang di bar tajuk, pemberitahuan Windows dengan kira detik, dan kad selagi tetingkapnya tidak kelihatan | ✅ |
| 2.3.6 | Ralat daripada penggunaan sehari-hari: fail yang sedang digunakan, permainan yang ditolak Steam, dan daftar masuk pasaran | ✅ |
| 2.3.7 | Pemberitahuan terus daripada aplikasi telefon, tanpa ntfy: seketika di Android, disiapkan untuk iPhone | ✅ |
| 2.3.8 | Inventori disimpan selamanya: isi, harga, sejarah harga, dan seluruh pasaran Steam jika mahu | ✅ |
| 2.3.9 | Tetingkap tidak lagi membeku apabila anda membuka log perubahan | ✅ |
| 2.4.0 | Sejarah setiap item inventori: berapa yang anda miliki, berapa harganya, dan bila | ✅ |
| 2.4.1 | Hanya berbaki dua nama: aplikasi desktop dan aplikasi telefon | ✅ |
| 2.4.2 | Tetingkap tidak lagi membeku selagi inventori dimuatkan; pasaran Steam mengatakan apa yang ditunggunya | ✅ |
| 2.4.3 | Semua tetapan cache daripada seluruh aplikasi berdiri teratur di satu tempat dalam tetapan | ✅ |
| 2.4.4 | Sejarah harga setiap item di pasaran Steam jika mahu, dan jarak kemas kini berasingan untuk item anda sendiri dan seluruh pasaran | ✅ |
| 2.4.5 | Pencapaian daripada DLC yang kurang tidak lagi menahan pusingan, dan program menunjukkan DLC mana yang menyimpan bakinya dan berapa harganya | ✅ |
| 2.4.6 | Free Packages mencari DLC percuma daripada setiap permainan dan menambahnya tepat selepas itu | ✅ |
| 2.4.7 | Free Packages mengira dengan betul lagi: tiada lagi pakej “belum dimuatkan” yang sebenarnya sudah ada dalam senarai | ✅ |
| 2.4.8 | Aplikasi telefon: log sebagai terminal mini | ✅ |
| 2.4.9 | Pemburu kedudukan: bandingkan permainan berbayar sahaja, jam terus di iPhone | ✅ |
| 2.5.0 | Aplikasi Android: dibina semula daripada sifar dengan paparan Pixel | ✅ |
| 2.5.1 | Internet putus: permainan tetap berjalan, selepas itu aplikasi membandingkan dengan Steam, dan papan maklumat di telefon memaparkan hasilnya | ✅ |
| 2.5.2 | Aplikasi Android mengemas kini dirinya sendiri, tepat di sebelah log perubahan; aplikasi iPhone mengatakan jika ada versi baru | ✅ |
| 2.5.3 | Lebih jarang tersekat: Free Packages, inventori, dan statistik tidak lagi menahan tetingkap | ✅ |
| 2.5.4 | Kelajuan membuka pencapaian menurut profil betul-betul: beberapa profil, pratonton per permainan, profil sendiri per permainan, malam yang tenang | ✅ |
| 2.5.5 | Simpanan permainan daripada permainan yang bukan daripada Steam, dan sandaran yang lebih selamat untuk simpanan di registry Windows | ✅ |
| 2.5.6 | Mula kilat: tetingkap terbuka sebaik sahaja ringkasannya siap, halaman lain menyusul pada masa yang tenang | ✅ |
| 2.5.7 | Urus telefon: senarai semua telefon yang digandingkan, hak untuk masing-masing (hanya lihat, kawal, admin), keluarkan telefon satu demi satu | ✅ |
| 2.5.8 | Messenger antara PC dan telefon: sembang peribadi dan kumpulan, disulitkan ujung ke ujung | ✅ |
| 2.5.9 | Set pencapaian dengan bar dan sasarannya sendiri; membuka secara manual melepasi yang tidak boleh dicapai | ✅ |
| 2.6.0 | Khabar ke Discord, Telegram, Home Assistant, atau alamat anda sendiri, masing-masing dengan pilihan mesej sendiri dan butang ujian | ✅ |
| 2.6.1 | Senarai pantauan untuk item di pasaran Steam dengan alarm harga di PC dan telefon | ✅ |
| 2.6.2 | Tiada lagi ranap jarang ditemui apabila tetingkap dibuka atau ditutup | ✅ |
| 2.6.3 | Aplikasi iPhone: messenger berfungsi di demo, dan mengatakan jika Keychain tertutup | ✅ |
| 2.6.4 | Memaparkan dan melaporkan permainan percuma di Epic, GOG, dan Prime Gaming, dengan tarikh berakhir dan pautan ke halaman gedungnya | ✅ |
| 2.6.5 | Tukar kad dagangan yang berlebihan satu lawan satu dengan rakan | ✅ |
| 2.6.6 | Mod pemusnahan diri: seluruh pustaka sekali gus | ✅ |
| 2.6.7 | Dibaiki: Tajuk yang salah dalam tetapan | ✅ |
| 2.6.8 | Imbas balik tahunan dengan halaman Steam Replay: angka Steam sendiri di sebelah angka aplikasi | ✅ |
| 2.6.9 | Dibaiki: Mod pemusnahan diri di Mac | ✅ |
| 2.7.0 | Dibaiki: Satu entri di bar tugas dan menu Start Windows | ✅ |
| 2.7.1 | Dibaiki: Setup tidak lagi menyerah kerana program yang sudah berakhir | ✅ |
| 2.7.2 | Gandingkan telefon dari mana sahaja, melalui data mudah alih dan dengan VPN aktif | ✅ |
| 2.7.3 | iPhone memaparkan namanya sendiri, dan angka perpuluhan pilihan anda berlaku di mana-mana | ✅ |
| 2.7.4 | Log di telefon dipaparkan terus dan sepanjang yang anda mahu | ✅ |
| 2.7.5 | Aplikasi Android: kembali ke versi lama, dan nama baru | ✅ |
| 2.7.6 | Jumlah masa bermain dengan hingga 20 angka perpuluhan, dipecah hingga attosaat | ✅ |
| 2.7.7 | Imbas balik tahunan sekarang juga ada di telefon | ✅ |
| 2.7.8 | Pelanjutan pelayar yang menunjukkan di halaman Steam hingga mana sebuah permainan di sini | ✅ |
| 2.7.9 | PC tetap terjaga selama idle dan boleh tidur selepas semuanya selesai | ✅ |
| 2.8.0 | Sebuah dadu memilih daripada pustaka anda sendiri apa yang anda mainkan hari ini | ✅ |
| 2.8.1 | Kalendar keluaran menunjukkan bila permainan dalam senarai hajat anda keluar | ✅ |
| 2.8.2 | Aplikasi telefon: Android 7.0 boleh mencapai GitHub lagi | ✅ |
| 2.8.3 | Aplikasi telefon: Log tidak lagi terputus semasa dimuatkan | ✅ |
| 2.8.4 | Pemburu kedudukan: kira detik ringkas, sasaran kedua, dan jumlah dalam hari | ✅ |
| 2.8.5 | Tandakan gangguan internet, lihat lagi nanti, dan lihat semua alamat IP | ✅ |
| 2.8.6 | Dawai perangkap: berapa yang kurang, kenapa, dan bagaimana membaikinya | ✅ |
| 2.8.7 | Aplikasi telefon: telefon Android memaparkan modelnya | ✅ |
| 2.8.8 | Sebuah telefon boleh mengajak telefon lain masuk | ✅ |
| 2.8.9 | Kawalan telefon: semuanya di satu halaman yang jelas, dengan satu kod QR | ✅ |
| 2.9.0 | Aplikasi Android: demo tanpa PC, siap untuk Google Play | ✅ |
| 2.9.1 | Pembantu penyiapan: langkah demi langkah melepasi tetapan terpenting | ✅ |
| 2.9.2 | Pemburu kedudukan: setiap tempat berikutnya, juga jauh di bawah 100 besar | ✅ |
| 2.9.3 | Aplikasi telefon: nilai yang panjang tidak lagi menghimpit teksnya | ✅ |
| 2.9.4 | Senarai telefon: berapa tua kemas kini keselamatan Android-nya? | ✅ |
| 2.9.5 | Messenger: tetapan yang sama di semua peranti | ✅ |
| 2.9.6 | Pemberitahuan: satu mesej, bukan 29, dan tetapan yang lebih kemas | ✅ |
| 2.9.7 | Tetapan yang sama di semua peranti, bukan hanya di messenger | ✅ |
| 2.9.8 | Tetapan program di telefon | ✅ |
| 2.9.9 | Aplikasi telefon: demo tidak lagi tercampur dengan PC anda yang betul-betul | ✅ |
| 3.0.0 | Tanyakan Steam Ladder lagi dengan satu ketikan, di telefon dan di PC | ✅ |
| 3.0.1 | Pemburu kedudukan: kedudukan dan jam dalam satu senarai, dan kad angka di atas | ✅ |
| 3.0.2 | Mod pemusnahan diri: permainan dipasang betul-betul, dan tiada telefon yang boleh memulakannya | ✅ |
| 3.0.3 | Permainan percuma dan berbayar di-idle bergantian, dan anda memilih senarai pertamanya | ✅ |
| 3.0.4 | Semua kad dagangan berbaki dalam sekali sapu, dengan mesej apabila sebuah kad tiba | ✅ |
| 3.0.5 | Senarai dengan saiz sama di setiap mod, dan hanya baris utuh | ✅ |
| 3.0.6 | Satu nombor untuk setiap perubahan, dan halaman untuk bantuan dan hubungan | ✅ |
| 3.0.7 | Pesta kecil semasa jumlah masa bermain anda mencapai sasaran, di PC dan di telefon | ✅ |
| 3.0.8 | Kalkulator kejar-mengejar untuk kedudukan masa bermain sebuah permainan | ✅ |
| 3.0.9 | Berapa kos elektrik untuk idle | ✅ |
| 3.1.0 | Android: widget untuk skrin utama | ✅ |
| 3.1.1 | Suruh PC anda: arahan suara dalam aplikasi telefon | ✅ |
| 3.1.2 | Bandingkan masa bermain anda dengan rakan Steam anda | ✅ |
| 3.1.3 | iPhone: widgetnya menyusul Android | ✅ |
| 3.1.4 | Aplikasi Android dan iPhone setara | ✅ |
| 3.1.5 | Tetapan telefon dalam susunan baru, sama di mana-mana sejak awal | ✅ |
| 3.1.6 | Butang Simpan, bukan terus mengubah semuanya | ✅ |
| 3.1.7 | Masa bermain disusun daripada blok, di halamannya sendiri | ✅ |
| 3.1.8 | Penemuan keselamatan disemak dan celah ditutup | ✅ |
| 3.1.9 | Pembaikan untuk rancangan Masa bermain dan aplikasi telefon | ✅ |
| 3.2.0 | 100 % yang hilang: permainan selesai yang mendapat pencapaian baru | ✅ |
| 3.2.1 | Bandingkan masa bermain anda dengan rakan juga di telefon | ✅ |
| 3.2.2 | Sembunyikan permainan satuan di setiap senarai | ✅ |
| 3.2.3 | Pelanjutan pelayar: harga dan harga terendah di halaman gedung | ✅ |
| 3.2.4 | Berita dan catatan tampalan permainan anda sendiri | ✅ |
| 3.2.5 | Jual seluruh inventori dengan kelajuan anda sendiri | ✅ |
| 3.2.6 | Bandingkan pencapaian anda dengan rakan Steam anda | ✅ |
| 3.2.7 | Beli kad dagangan yang kurang sebagai satu pakej | ✅ |
| 3.2.8 | Pembaikan untuk jualan, rakan, berita, dan permainan tersembunyi | ✅ |
| 3.2.9 | Tidak kelihatan oleh rakan | ✅ |
| 3.3.0 | Harga yang dibayar | ✅ |
| 3.3.1 | Pengawal kad | ✅ |
| 3.3.2 | Pembaikan untuk pengawal kad, penghentian, dan pertukaran akaun | ✅ |
| 3.3.3 | Harga hajat untuk senarai hajat anda | ✅ |
| 3.3.4 | Simpanan permainan disandarkan dengan sendirinya | ✅ |
| 3.3.5 | Tahap Steam anda dan jalan termurah untuk naik | ✅ |
| 3.3.6 | Sandaran simpanan permainan yang lebih selamat, pembaikan untuk harga hajat dan tahap Steam | ✅ |
| 3.3.7 | Semakan Steam menyedari jika Steam mengubah sesuatu | ✅ |
| 3.3.8 | Tangkapan skrin disalin sendiri ke folder anda | ✅ |
| 3.3.9 | Salinan tangkapan skrin yang lebih selamat dan semakan Steam yang lebih lembut | ✅ |
| 3.4.0 | Permainan mana yang boleh pergi semasa pemacu penuh | ✅ |
| 3.4.1 | Buku harian tentang apa yang benar-benar anda mainkan | ✅ |
| 3.4.2 | “Kosongkan ruang” dan “Buku harian bermain” mengatakan perkara yang sama, dan tiada yang pergi tanpa pertanyaan | ✅ |
| 3.4.3 | Almari trofi dengan pencapaian anda yang paling jarang ditemui | ✅ |
| 3.4.4 | Kikis timbunan memalukan anda | ✅ |
| 3.4.5 | “Almari trofi” terisi tanpa mod pencapaian, dan “Timbunan memalukan” tahu laju anda yang sebenarnya | ✅ |
| 3.4.6 | Muat turun Steam dalam sekali lihat | ✅ |
| 3.4.7 | Lihat permainan anda mana yang tidak dapat dibeli lagi | ✅ |
| 3.4.8 | Idle selalu kembali selepas muat turun, dan “Hentikan semuanya” mencapai setiap pertanyaan kepada Steam | ✅ |
| 3.4.9 | Lihat DLC mana yang kurang dalam permainan anda dan berapa harganya | ✅ |
| 3.5.0 | Lihat, ubah, dan kembalikan pilihan pelancaran semua permainan anda | ✅ |
| 3.5.1 | Pilihan pelancaran tetap utuh, kata laluan tetap tersembunyi, dan tiada DLC yang terlepas | ✅ |
| 3.5.2 | Berapa banyak orang yang sedang memainkan permainan anda sekarang | ✅ |
| 3.5.3 | Lihat simpanan permainan di Steam Cloud anda dan salin ke PC anda | ✅ |
| 3.5.4 | Steam Cloud benar-benar disalin, dan jumlah pemain tahu apa yang biasa | ✅ |
| 3.5.5 | Catatan, nilai, dan status anda sendiri untuk setiap permainan | ✅ |
| 3.5.6 | Permainan anda daripada gedung lain, dibandingkan dengan Steam | ✅ |
| 3.5.7 | Catatan tidak pernah ditulis ganti, dan tiada launcher yang kehilangan permainannya | ✅ |
| 3.5.8 | Program yang mula dan berakhir bersama permainan anda | ✅ |
| 3.5.9 | Pantau dan simpan mod Workshop anda | ✅ |
| 3.6.0 | Setiap bahasa adalah failnya sendiri | ✅ |
| 3.6.1 | Pilih fon anda: 60 disertakan, lebih daripada 1,800 lagi sekali klik | ✅ |
| 3.6.2 | Bahasa tetap ada, mod di pemacu yang dicabut tidak dianggap hilang, program mula dengan boleh dipercayai | ✅ |
| 3.6.3 | Lima bahasa baru: Indonesia, Vietnam, Thai, Bengali, dan Urdu | ✅ |
| 3.6.4 | Pelanjutan pelayar: nilai pasaran di halaman Steam | ✅ |
| 3.6.5 | Bahasa dan fon hanya bergantung pada foldernya | ✅ |
| 3.6.6 | Dadu fon: fon lain setiap beberapa minit, jam, hari, minggu, atau bulan | ✅ |
| 3.6.7 | Malam permainan bersama rakan-rakan Steam anda | ✅ |
| 3.6.8 | Kemas kini senyap mengekalkan pintasan desktop, Setup yang gagal mengatakannya | ✅ |
| 3.6.9 | Tiga dialek: Bavaria, Jerman Hilir, dan Jerman Swiss | ✅ |
| 3.7.0 | Malam permainan mengenali rakan baru, pelayar bertanya dengan tenang, sistem berdialek mendapat bahasa Jerman | ✅ |
| 3.7.1 | Seluruh aplikasi telefon dalam masa nyata | ✅ |
| 3.7.2 | Kedua masa di telefon: untuk permainan sekarang, dan dengan semua pakej percuma | ✅ |
| 3.7.3 | Daftar masuk Steam melalui telefon berfungsi lagi, dengan amaran sebelum berakhir | ✅ |
| 3.7.4 | Halaman utama baru di GitHub, terbaca sekali lihat | ✅ |
| 3.7.5 | Tahap Steam dan kad menemui lencana anda lagi | ✅ |
| 3.7.6 | Setiap senarai memenuhi tetingkap, berapa pun saiznya | ✅ |
| 3.7.7 | Skrin penuh mempunyai jalan keluar yang kelihatan, dan start kedua tidak membuka program kedua | ✅ |
| 3.7.8 | Banner baru: nod tanpa ujung daripada dawai keluli | ✅ |
| 3.7.9 | Lencana di halaman utama kembali kemas | ✅ |
| 3.8.0 | Banner kini bergerak | ✅ |
| 3.8.1 | Dialek pindah dari halaman depan ke wiki | ✅ |
| 3.8.2 | Bahasa baru: Sepanyol (Amerika Latin) | ✅ |
| 3.8.3 | Satu pakej yang ditolak tidak lagi menahan semua pakej percuma yang lain | ✅ |
| 3.8.4 | Anda menetapkan berapa pakej rawak disemak selepas penolakan | ✅ |
| 3.8.5 | Dua belas perkara kecil daripada tetingkap lama sudah kembali | ✅ |
| 3.8.6 | Bahasa baru: Portugis (Portugal) | ✅ |
| 3.8.7 | Bahasa baru: Melayu | ✅ |
| 3.8.8 | Bahasa baru: Czech | ✅ |
| 3.8.9 | Bahasa baru: Hungary | ✅ |
| 3.9.0 | Bahasa baru: Romania | ✅ |
| 3.9.1 | Bahasa baru: Sweden | ✅ |
| 3.9.2 | Bahasa baru: Greek | ✅ |
| 3.9.3 | Bahasa baru: Bulgaria | ✅ |
| 3.9.4 | Tetingkap kekal dalam capaian apabila monitor dimatikan dan dihidupkan | ✅ |
| 3.9.5 | Bahasa baru: Denmark | ✅ |
| 3.9.6 | Bahasa baru: Finland | ✅ |
| 3.9.7 | Bahasa baru: Bokmal Norway | ✅ |
| 3.9.8 | Beli kad yang kurang: PC membaca harga semua set | ✅ |
| 3.9.9 | Hanya satu Aktiviti Terus bagi setiap PC pada iPhone | ✅ |
| 4.0.0 | Simpulan hidup pada gambaran keseluruhan dan ikon aplikasi baharu | ✅ |
| 4.0.1 | Beli kad yang kurang: siapkan set yang telah dimulakan dan lihat kesannya pada tahap Steam anda | ✅ |
| 4.0.2 | Aplikasi telefon memaklumkan versi baharu | ✅ |
| 4.0.3 | Memutar telefon tidak lagi menghilangkan apa-apa | ✅ |
| 4.0.4 | 404: ciri baharu tidak ditemui | ✅ |
| 4.0.5 | Program tidak lagi tersekat | ✅ |
| 4.0.6 | Demo kekal di luar dan ada kotak sendiri | ✅ |
| 4.0.7 | Steam Ladder: suis untuk penyokong, dan kedudukan penuh | ✅ |
| 4.0.8 | Bahasa baru: Croatia | ✅ |
| 4.0.9 | Bahasa baru: Slovak | ✅ |
| 4.1.0 | Bahasa baru: Lithuania | ✅ |
| 4.1.1 | Bahasa baru: Slovenia | ✅ |
| 4.1.2 | Bahasa baru: Latvia | ✅ |
| 4.1.3 | Bahasa baru: Estonia | ✅ |
| 4.1.4 | Bahasa baru: Ireland | ✅ |
