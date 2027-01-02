# Soalan lazim dan penyelesaian masalah

## Pertanyaan

**Apa saya boleh kena ban?**
Ya, itu boleh berlaku. Bahagian 4 [Perjanjian Pelanggan Steam](https://store.steampowered.com/subscriber_agreement/) melarang program automatik dan menyebut masa bermain palsu sebagai contoh. Oleh itu Valve boleh mengehadkan atau menutup akaun, malah tanpa amaran. Sesetengah permainan juga mempunyai peraturannya sendiri. Jadi gunakan program ini hanya dengan akaun anda **sendiri** dan **jangan sekali-kali dengan permainan yang mempunyai perlindungan anti-cheat**: di sana anda boleh disekat. Pembukaan pencapaian dimatikan secara lalai.

**Apa permainannya perlu dipasang?**
Tidak. Hanya *satu* permainan dipasang yang berguna, kerana `steam_api64.dll` miliknya dipinjam – dan itu pun tidak diperlukan lagi sejak 0.7.3 (`steamclient64.dll` milik Steam sendiri).

**Apa saya boleh bermain seperti biasa sementara itu?**
Ya. Sejak 0.7.2 idle dijeda selama anda bermain sendiri. Steam mungkin memaparkan permainan yang di-idle sebagai "sedang dimainkan" kepada rakan. Sejak 1.5.2 juga selama anda bermain di peranti lain, contohnya Steam Deck.

**Apa saya boleh menggunakan beberapa akaun Steam?**
Ya, sejak 1.5.9: *Tetapan → Akaun Steam* bertukar antara akaun yang sudah diingat Steam, tanpa kata laluan. Hanya satu akaun yang masuk pada satu masa, jadi hanya satu yang idle pada satu masa.

**Kenapa 30 permainan dan tidak lebih?**
Steam membenarkan 32 sekali gus per akaun. 30 meninggalkan tempat untuk anda.

**Apa PC perlu tetap menyala?**
Ya, masa bermain hanya dikira selama program berjalan. Berhenti dan teruskan bila-bila masa – kemajuannya disimpan.

**Program Flutter untuk PC sudah berakhir**
Versi terakhirnya adalah v2.2.8 dan tetap tersedia di [halaman tersendiri](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). Salinan yang dipasang tetap berfungsi tetapi tidak mendapat kemas kini lagi. Tetapan dan kemajuan digunakan bersama: pasang program daripada keluaran ini dan teruskan sahaja. Aplikasi telefon tetap ada dan datang bersama setiap keluaran.

**Ke mana program pergi semasa saya menutupnya?**
Dengan *Butang X tetingkap: Tetap berjalan di sebelah jam* program terus meng-idle dan duduk sebagai ikon kecil di area pemberitahuan di kanan bawah bar tugas (mungkin di balik anak panah ^). Klik ikonnya untuk ringkasan, guna menunya untuk membuka tetingkap lagi atau *Keluar*. Ubah di *Tetapan → Tambahan*.

**Saya menemui pepijat / masalah keselamatan.**
Pepijat: tulis kepada kami, lihat [Bantuan dan hubungan](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/ms/SUPPORT.md). Masalah keselamatan: laporkan secara peribadi, lihat [dasar keselamatan](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/ms/SECURITY.md).

**Apa saya boleh bertanya tentang kemajuannya ke Claude, ChatGPT, atau AI lain?**
Ya: *Tetapan → Pembantu AI (MCP)*, lihat [Pembantu AI](ms-AI-Assistants).

**Program ini bercakap bahasa apa sahaja?**
Program Python bercakap 17 bahasa: Inggeris, Jerman, Perancis, Sepanyol, Itali, Portugis (Brazil), Belanda, Poland, Rusia, Ukraine, Turki, Jepun, Cina (Mudah dan Tradisional), Korea, Arab, dan Hindi (1.4.0). Dengan *Tetapan → Bahasa: Automatik / Sistem* program mengikuti bahasa paparan Windows dan menggunakan bahasa Inggeris jika bahasa itu tiada. Perubahan berlaku selepas mula semula. **Berubah fikiran bila-bila masa:** di “Tetapan → Bahasa → Urus bahasa” anda mengambil lebih banyak bahasa dengan satu klik atau memadam yang tidak anda perlukan, tanpa Setup baru dan tanpa pentadbir. Bahasa yang dipilih tetapi tiada diambil dengan sendirinya; itu boleh dimatikan. (3.6.0) **35 bahasa, bukan 17:** program sekarang juga bercakap Bahasa Indonesia, Tiếng Việt, ไทย, বাংলা, اردو. Begitu juga aplikasi untuk Android dan iPhone serta pelanjutan pelayar, dan setiap bahasa mempunyai READMEnya sendiri. (3.6.3) **Letak, dan terus ada:** letak fail bahasa di `languages` atau fon di `fonts`, dan anda boleh memilihnya selepas program dimulakan lagi. Padam, dan ia hilang. Tiada lagi yang perlu diubah. (3.6.5)

## Masalah

| Masalah | Penyelesaian |
|---|---|
| Ada dua Aktiviti Terus pada iPhone, dan satu beku | Buka aplikasi sekali, kemudian yang lama hilang. (3.9.9) |
| Beli kad yang kurang: harga tidak diketahui | PC kini membaca harga semua set yang sesuai sedikit demi sedikit, sama ada telefon dibuka atau tidak. PC bertanya cukup perlahan untuk Steam, jadi senarai yang panjang mengambil masa beberapa jam. Selepas dimulakan semula, PC menyambung dari tempat ia berhenti. (3.9.8) |
| Tetingkap tidak boleh dialihkan selepas monitor dihidupkan | Tetingkap kembali sendiri selepas kira-kira tiga saat. Jika tidak: Esc, kemudian Windows + anak panah kiri. (3.9.4) |
| Tetingkap menutupi seluruh skrin | **Keluar dari skrin penuh** – Kembali ke tetingkap: butang ini, F11, Esc, klik berganda pada bar tajuk, atau tarik bar tajuk. (3.7.7) |
| Ujian tidak memaparkan apa pun di Steam | Adakah Steam berjalan dan sudah masuk? Pengguna Windows yang sama? Lihat di tab 📜 Log. |
| "Steam init failed" (kod keluar 3) | Steam tidak berjalan, atau permainan ini menolaknya (beberapa permainan). Permainan itu dilangkau. |
| "DLL problem" (kod keluar 2) | `steamclient64.dll` milik Steam tidak dijumpai → semak folder Steam di Tetapan, atau ubah `steam_library` ke `game` dan pasang permainan Steam kecil apa sahaja. |
| Hanya ~600 permainan, bukan semuanya | Kemas kini ke 0.5.4+ (pecahan appinfo baru daripada Steam). Tambah kunci API untuk ketepatan penuh. |
| Masa bermain kelihatan terlalu tinggi | Hanya paparan – dibaiki di 0.7.9. Angka Steam sendiri yang betul. |
| Free Packages: "rate limited" | Had daripada Steam (≈30 per 90 minit). Program menunggu sendiri. |
| Free Packages: HTTP 403 | Pakej disekat untuk akaun/wilayah anda; pakej itu dilangkau. Jika *semuanya* gagal: masuk lagi. |
| Tetingkap daftar masuk terus tertutup | Kemas kini Edge/Chrome; cuba lagi, atau pelayar lain. |
| Tetingkap membeku semasa *Cari kemas kini* (Python, 1.2.5–1.4.3) | Dibaiki di 1.4.4. Pasang 1.4.4 sekali dengan Setup Windows daripada halaman keluaran (bukan melalui tetingkap kemas kini). |
| Semakan profil Steam berulang kali mula lagi daripada pustaka saya | Dibaiki di 1.4.6: jawapan tetap segar sekurang-kurangnya 7 hari. *Tema & Tetapan → Cache & katalog Steam* ③ memaparkan kedua tahap. |
| Jumlah pencapaian terlalu tinggi selama pusingan (Python, hingga 2.1.7) | Dibaiki di 2.1.8. Angka yang salah hanya dipaparkan, tiada yang dibuka lebih. |
| Cache "Butiran aplikasi" hanya mempunyai beberapa puluh entri | Normal: cache ini hanya terisi sesuai keperluan semasa menuntut pakej percuma, untuk aplikasi yang tidak dapat dijawab katalog Steam. |
| Telefon tidak dapat bersambung | Wi-Fi yang sama? Firewall membenarkan? Kawalan jauh dihidupkan? Alamatnya betul (bukan 127.0.0.1)? Di luar rumah: *Di luar rumah: melalui Cloudflare (tanpa VPN)* / Tailscale. |
| Pelayar memberi amaran tentang sijil | Munasabah (sijil buatan sendiri). Teruskan sekali. |
| Defender / SmartScreen / antivirus memberi amaran ("Trojan", "Wacatac") | Alarm palsu: program tidak ditandatangani secara digital dan dikemas dengan PyInstaller. Muat turun hanya daripada halaman Releases rasmi dan bandingkan SHA-256 yang dipaparkan di sana. Kemudian *benarkan* di Keselamatan Windows dan laporkan di [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) (*Incorrectly detected*). |
| macOS: "aplikasi rosak" | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Log

Tab 📜 Log → *Buka fail log*. Tetapkan tahapnya ke *Semuanya* (`debug_log_level: all`) untuk melihat setiap langkah. Rahsia disembunyikan automatik, jadi anda boleh ikut menghantar kepingan log, lihat [Bantuan dan hubungan](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/ms/SUPPORT.md).
