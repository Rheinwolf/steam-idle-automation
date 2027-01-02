# Tanya jawab dan pemecahan masalah

## Pertanyaan

**Apa aku bisa kena ban?**
Ya, itu bisa terjadi. Bagian 4 dari [Perjanjian Pelanggan Steam](https://store.steampowered.com/subscriber_agreement/) melarang program otomatis dan menyebut waktu bermain palsu sebagai contoh. Karena itu Valve boleh membatasi atau menutup akun, bahkan tanpa peringatan. Game tertentu juga bisa punya aturan sendiri. Jadi gunakan program ini hanya dengan akunmu **sendiri** dan **jangan pernah dengan game yang punya perlindungan anti-cheat**: di sana bisa berujung banned. Membuka pencapaian dimatikan sejak awal.

**Apa game-nya harus terpasang?**
Tidak. Hanya *satu* game terpasang yang berguna, karena `steam_api64.dll` miliknya dipinjam – dan itu pun tidak diperlukan lagi sejak 0.7.3 (`steamclient64.dll` milik Steam sendiri).

**Apa aku bisa bermain seperti biasa sementara itu?**
Ya. Sejak 0.7.2 idle dijeda selama kamu bermain sendiri. Steam mungkin menampilkan game yang di-idle sebagai "sedang dimainkan" kepada teman. Sejak 1.5.2 juga selama kamu bermain di perangkat lain, misalnya Steam Deck.

**Apa aku bisa memakai beberapa akun Steam?**
Ya, sejak 1.5.9: *Pengaturan → Akun Steam* berganti antara akun yang sudah diingat Steam, tanpa kata sandi. Hanya satu akun yang masuk pada satu waktu, jadi hanya satu yang idle pada satu waktu.

**Kenapa 30 game dan tidak lebih?**
Steam mengizinkan 32 sekaligus per akun. 30 menyisakan tempat untukmu.

**Apa PC harus tetap menyala?**
Ya, waktu bermain hanya terhitung selama program berjalan. Berhenti dan lanjutkan kapan saja – kemajuannya disimpan.

**Program Flutter untuk PC sudah berakhir**
Versi terakhirnya adalah v2.2.8 dan tetap tersedia di [halaman tersendiri](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). Salinan yang terpasang tetap berfungsi tetapi tidak mendapat pembaruan lagi. Pengaturan dan kemajuan dipakai bersama: pasang program dari rilis ini dan lanjutkan saja. Aplikasi HP tetap ada dan datang bersama setiap rilis.

**Ke mana program pergi saat aku menutupnya?**
Dengan *Tombol X jendela: Tetap berjalan di samping jam* program terus meng-idle dan duduk sebagai ikon kecil di area notifikasi di kanan bawah bilah tugas (mungkin di balik panah ^). Klik ikonnya untuk ringkasan, pakai menunya untuk membuka jendela lagi atau *Keluar*. Ubah di *Pengaturan → Ekstra*.

**Aku menemukan bug / masalah keamanan.**
Bug: tulis kepada kami, lihat [Bantuan dan kontak](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/id/SUPPORT.md). Masalah keamanan: laporkan secara pribadi, lihat [kebijakan keamanan](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/id/SECURITY.md).

**Apa aku bisa menanyakan kemajuannya ke Claude, ChatGPT, atau AI lain?**
Ya: *Pengaturan → Asisten AI (MCP)*, lihat [Asisten AI](id-AI-Assistants).

**Program ini berbicara bahasa apa saja?**
Program Python berbicara 17 bahasa: Inggris, Jerman, Prancis, Spanyol, Italia, Portugis (Brasil), Belanda, Polandia, Rusia, Ukraina, Turki, Jepang, Tionghoa (Sederhana dan Tradisional), Korea, Arab, dan Hindi (1.4.0). Dengan *Pengaturan → Bahasa: Otomatis / Sistem* program mengikuti bahasa tampilan Windows dan memakai bahasa Inggris kalau bahasa itu tidak ada. Perubahan berlaku setelah mulai ulang. **Berubah pikiran kapan saja:** di “Pengaturan → Bahasa → Kelola bahasa” kamu mengambil lebih banyak bahasa dengan satu klik atau menghapus yang tidak kamu perlukan, tanpa Setup baru dan tanpa administrator. Bahasa yang dipilih tetapi tidak ada diambil dengan sendirinya; itu bisa dimatikan. (3.6.0) **35 bahasa, bukan 17:** program sekarang juga berbicara Bahasa Indonesia, Tiếng Việt, ไทย, বাংলা, اردو. Begitu juga aplikasi untuk Android dan iPhone serta ekstensi browser, dan setiap bahasa punya README-nya sendiri. (3.6.3) **Taruh, dan langsung ada:** taruh file bahasa di `languages` atau font di `fonts`, dan kamu bisa memilihnya setelah program dimulai lagi. Hapus, dan ia hilang. Tidak ada lagi yang perlu diubah. (3.6.5)

## Masalah

| Masalah | Solusi |
|---|---|
| Ada dua Aktivitas Langsung di iPhone, dan satu membeku | Buka aplikasi sekali, lalu yang lama hilang. (3.9.9) |
| Beli kartu yang kurang: harga tidak diketahui | PC kini membaca harga semua set yang cocok sedikit demi sedikit, baik ponsel terbuka maupun tidak. PC bertanya cukup pelan untuk Steam, jadi daftar yang panjang memerlukan beberapa jam. Setelah dimulai ulang, PC melanjutkan dari tempat terakhir. (3.9.8) |
| Jendela tidak bisa dipindahkan setelah monitor dinyalakan | Jendela kembali sendiri setelah sekitar tiga detik. Kalau tidak: Esc, lalu Windows + panah kiri. (3.9.4) |
| Jendela menutupi seluruh layar | **Keluar dari layar penuh** – Kembali ke jendela: tombol ini, F11, Esc, klik ganda pada bilah judul, atau tarik bilah judul. (3.7.7) |
| Tes tidak menampilkan apa pun di Steam | Apakah Steam berjalan dan sudah masuk? Pengguna Windows yang sama? Lihat di tab 📜 Log. |
| "Steam init failed" (kode keluar 3) | Steam tidak berjalan, atau game ini menolaknya (beberapa game). Game itu dilewati. |
| "DLL problem" (kode keluar 2) | `steamclient64.dll` milik Steam tidak ditemukan → periksa folder Steam di Pengaturan, atau ubah `steam_library` ke `game` dan pasang game Steam kecil apa saja. |
| Hanya ~600 game, bukan semuanya | Perbarui ke 0.5.4+ (pecahan appinfo baru dari Steam). Tambahkan kunci API untuk akurasi penuh. |
| Waktu bermain terlihat terlalu tinggi | Hanya tampilan – diperbaiki di 0.7.9. Angka Steam sendiri yang benar. |
| Free Packages: "rate limited" | Batas dari Steam (≈30 per 90 menit). Program menunggu sendiri. |
| Free Packages: HTTP 403 | Paket diblokir untuk akun/wilayahmu; paket itu dilewati. Kalau *semuanya* gagal: masuk lagi. |
| Jendela login langsung tertutup | Pembaruan Edge/Chrome; coba lagi, atau browser lain. |
| Jendela membeku saat *Cari pembaruan* (Python, 1.2.5–1.4.3) | Diperbaiki di 1.4.4. Pasang 1.4.4 sekali dengan Setup Windows dari halaman rilis (bukan lewat jendela pembaruan). |
| Pengecekan profil Steam berulang kali mulai lagi dari pustaka saya | Diperbaiki di 1.4.6: jawaban tetap segar setidaknya 7 hari. *Tema & Pengaturan → Cache & katalog Steam* ③ menampilkan kedua tahap. |
| Jumlah pencapaian terlalu tinggi selama putaran (Python, sampai 2.1.7) | Diperbaiki di 2.1.8. Angka yang salah hanya ditampilkan, tidak ada yang dibuka lebih. |
| Cache "Detail aplikasi" hanya punya beberapa puluh entri | Normal: cache ini hanya terisi sesuai kebutuhan saat mengklaim paket gratis, untuk aplikasi yang tidak bisa dijawab katalog Steam. |
| HP tidak bisa terhubung | Wi-Fi yang sama? Firewall mengizinkan? Remote dinyalakan? Alamatnya benar (bukan 127.0.0.1)? Di luar rumah: *Di luar rumah: lewat Cloudflare (tanpa VPN)* / Tailscale. |
| Browser memperingatkan soal sertifikat | Wajar (sertifikat buatan sendiri). Lanjutkan sekali. |
| Defender / SmartScreen / antivirus memperingatkan ("Trojan", "Wacatac") | Alarm palsu: program tidak ditandatangani secara digital dan dikemas dengan PyInstaller. Unduh hanya dari halaman Releases resmi dan bandingkan SHA-256 yang ditampilkan di sana. Lalu *izinkan* di Keamanan Windows dan laporkan di [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) (*Incorrectly detected*). |
| macOS: "aplikasi rusak" | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Log

Tab 📜 Log → *Buka file log*. Atur tingkatnya ke *Semuanya* (`debug_log_level: all`) untuk melihat setiap langkah. Rahasia disembunyikan otomatis, jadi kamu bisa ikut mengirim potongan log, lihat [Bantuan dan kontak](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/id/SUPPORT.md).
