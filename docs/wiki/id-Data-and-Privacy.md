# Data dan privasi

## Di mana dataku?

Secara bawaan di **`Documents/Steam Idle Automation`** – dipakai bersama oleh semua versi. *Pengaturan → Folder data* bisa menggantinya ke: di sebelah program (portabel), folder app-data sistem, atau folder mana pun yang kamu pilih. File yang ada disalin, tidak ada yang dihapus.

## File

| File | Isi |
|---|---|
| `config.json` | semua pengaturan |
| `done.json` / `achievements_done.json` | game yang selesai (supaya kamu bisa berhenti dan melanjutkan) |
| `claimed_free.json` | paket gratis yang diklaim dan dilewati, penghitung aktivasi |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | cache data toko Steam; `free_cache.json` dan `appdetails_cache.json` disimpan dalam bentuk mudah dibaca, satu entri per baris (0.9.5) |
| `steam_catalog.json` (1.1.9) | semua cache, di foldernya sendiri (bawaan `<data folder>\cache`, bisa diubah di pengaturan); baru di 1.1.9: `steam_catalog.json` = setiap aplikasi di Steam dengan jumlah pencapaiannya |
| `steam_cache.db` (1.3.1) | setiap cache dalam satu file SQLite di folder cache (katalog, pengecekan profil, pencarian Free Packages, detail toko, harga, tag, jenis lisensi); cache JSON di atas diambil alih sekali lalu dihapus. *Pengaturan → Pengelolaan cache*: segarkan, hapus, ekspor sebagai JSON, hanya di memori |
| `store_pictures.db` (2.1.4) | Gambar game (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | Daftar game, Steam Family, Wishlist, Inventaris, Harga pasar, Stok bot pertukaran, Versi mod terbaru |
| `ping_history` / `steam_cache.db` (2.3.3) | Riwayat ping. Berapa lama HP dan PC butuh waktu untuk saling menjawab. Aplikasi HP menampilkannya. Data ini hanya ada di sini, jadi "Segarkan" tidak mengubah apa pun dan menghapusnya bersifat permanen. |
| `net_history` / `steam_cache.db` (2.8.5) | Internet terputus: mulai, akhir, lama, dan apa yang ditemukan dari perbandingan dengan Steam. Data ini hanya ada di sini, jadi menghapusnya bersifat permanen. |
| `store_pictures.db` (1.7.4) | Gambar seluruh toko Steam, hanya kalau kamu mengaktifkannya |
| `family.json` (1.6.9) | Steam Family: anggota, game yang dibagikan, terakhir dimainkan |
| `changelog_cache` / `steam_cache.db` (2.1.3) | Catatan perubahan, dimuat dari GitHub |
| `steam_packages` / `steam_cache.db` (2.1.9) | Katalog paket: setiap paket Steam: nama, harga, isi, juga yang di luar toko. Segarkan menanyakan harga dan perubahan dan tidak menghapus apa pun. |
| `price_history` / `steam_cache.db` (2.3.8) | Riwayat harga: berapa harga item dulu dan berapa nilai inventarismu. Segarkan menandainya sebagai lama, lalu pengecekan berikutnya bertanya lagi ke Steam; tidak ada yang hilang. |
| `inventory_log` / `steam_cache.db` (2.4.0) | Riwayat inventaris: Berapa banyak setiap item yang kamu punya dan kapan, dengan harganya. Data ini hanya ada di sini, jadi "Segarkan" tidak mengubah apa pun dan menghapusnya bersifat permanen. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Pasar Steam: setiap item di pasar Steam dengan harga dan penawaran. Segarkan menelusuri pasar lagi dan tidak menghapus apa pun. |
| `market_history.db` (2.4.4) | Riwayat harga pasar: Berapa harga setiap item di pasar Steam dulu, dalam filenya sendiri (market_history.db). Segarkan melanjutkan memuat yang masih kurang. |
| `card_swaps` / `steam_cache.db` (2.6.5) | Daftar temanmu dan kartu trading orang-orang yang kamu bandingkan. |
| `friend_hours` / `steam_cache.db` (3.1.2) | Daftar temanmu dan jam teman-temanmu di game mereka, seperti yang ditampilkan Steam kepada semua orang. Nama dan jam temanmu lalu berpindah dari PC ini ke HP, selalu lewat jalur terenkripsi. HP tidak menyimpan apa pun dari situ. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | Berapa pencapaian yang dimiliki teman-temanmu di game mereka, seperti yang ditampilkan Steam kepada semua orang. Nama temanmu dan pencapaian mereka lalu berpindah dari PC ini ke HP, selalu lewat jalur terenkripsi. Steam memang menampilkan keduanya kepada semua orang, dan HP tidak menyimpan apa pun dari situ. |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | Grup tersimpanmu untuk malam game: nama dan SteamID teman-teman di dalamnya, serta siapa yang terakhir dicentang. Jawaban toko tentang sebuah game disimpan beberapa jam. Semuanya tetap di PC ini. Nama teman-temanmu dan game yang mereka punya lalu dikirim dari PC ini ke HP, selalu lewat jalur terenkripsi. Steam memang menampilkan keduanya kepada semua orang, dan HP tidak menyimpan apa pun. |
| `purchases.json` (3.3.0) | Pembelian Steam-mu: hari, nama, harga, dan nomor transaksi, serta game mana yang kamu pilih untuk sebuah nama. Tanpa data pembayaran. Tetap di PC ini. |
| `card_watch.json` (3.3.1) | Untuk setiap akun Steam: kapan penjaga kartu terakhir memeriksa, game mana yang masih punya kartu, dan mana yang kamu hentikan secara manual. Tetap di PC ini. |
| `wish_prices.json` (3.3.3) | Untuk setiap akun Steam: harga keinginanmu, harga terendah game di wishlist-mu, dan penawaran mana yang sudah diberitahukan kepadamu. Tetap di PC ini. |
| `steam_level.json` (3.3.5) | Untuk setiap akun Steam: level-mu, XP-mu hari demi hari, dan berapa lencana yang kamu punya. Tetap di PC ini. |
| `steam_check.json` (3.3.7) | Hasil setiap pertanyaan ke Steam, berapa lama jawabannya, kapan terakhir baik, dan untuk akun Steam yang mana. Tidak pernah isi jawabannya. Tetap di PC ini. |
| `shot_guard.json` (3.3.8) | Tangkapan layar mana yang disalin, dengan nama apa, dan folder setiap game. Tanpa gambar. Tetap di PC ini. |
| `room_guard.json` (3.4.0) | Drive mana yang dilaporkan hampir penuh, dan kapan. Tetap di PC ini. |
| `play_diary.json` (3.4.1) | Game mana yang kamu mainkan sendiri, dari kapan sampai kapan. Tetap di PC ini; HP yang disandingkan bisa melihatnya kecuali kamu mematikannya. |
| `trophies.json` (3.4.3) | Pencapaianmu yang terbuka dengan nama dan tingkat kelangkaannya, satu daftar per akun Steam. Tetap di PC ini; HP yang disandingkan bisa melihatnya kecuali kamu mematikannya. |
| `shame_pile.json` (3.4.4) | Status yang kamu atur sendiri dan setinggi apa tumpukannya setiap hari, per akun Steam. Tetap di PC ini; HP yang disandingkan bisa melihatnya kecuali kamu mematikannya. |
| `gone_games.json` (3.4.7) | Apa yang terakhir dikatakan toko Steam tentang setiap game-mu, sejak kapan sebuah game hilang, dan perubahan terbaru, per akun Steam. Tetap di PC ini; HP yang disandingkan bisa melihat daftarnya kecuali kamu mematikannya. |
| `addons.json` (3.4.9) | DLC game-gamemu, harga terakhir yang diketahui, mana yang kamu miliki dan mana yang baru, per akun Steam. Tetap di PC ini; HP yang disandingkan bisa melihat daftarnya kecuali kamu mematikannya. |
| `launch_options.json` (3.5.0) | Opsi peluncuran Steam seperti terakhir dibaca program, apa yang menunggu ditulis, dan perubahan setahun terakhir, per akun Steam. Folder `launch_backups` di sebelahnya berisi salinan file Steam dari sebelum setiap penulisan. Keduanya bisa berisi kata sandi kalau kamu menaruhnya di opsi peluncuran. Tetap di PC ini. |
| `players_now.json` (3.5.2) | Berapa orang yang memainkan setiap game-mu: angka terakhir, angka terbaik setiap hari, angka tertinggi yang pernah terlihat, dan pemberitahuan tentangnya. Steam hanya ditanya tentang angka sebuah game, tidak pernah dengan akunmu. |
| `cloud_saves.json` (3.5.3) | Game-mu yang mana yang punya file di Steam Cloud, berapa banyak dan seberapa besar, serta mana yang disalin kapan. Salinannya sendiri ada di folder yang kamu pilih. Program menanyai halaman Steam sendiri dengan login web-mu, dan tidak ada orang lain yang mengetahuinya. |
| `jotter.json` (3.5.5) | Apa yang kamu tulis tentang setiap game, nilaimu, apakah disematkan, dan kapan terakhir kamu mengubahnya. Untuk catatan yang dihapus hanya waktunya yang tersisa, supaya salinan lama tidak membawanya kembali. Tidak ada yang dikirim ke Steam atau ke tempat lain. |
| `other_shops.json` (3.5.6) | Game dari toko lain seperti terakhir dibaca: nama, toko, apakah terpasang, jam-mu di sana, dan kecocokan mana yang sudah diberitahukan kepadamu. Tanpa folder dan tanpa login. Tidak ada yang dikirim ke Steam, ke toko-toko itu, atau ke tempat lain. |
| `companions.json` (3.5.8) | Program yang kamu tambahkan: nama, file, opsi mulai, folder, game, dan apa yang terjadi di akhir, ditambah riwayat mulai dan berakhirnya. Tetap di PC ini; HP hanya mendapat nama dan status. |
| `mod_watch.json` (3.5.9) | Mod Workshop-mu: nomor, nama, game, ukuran, perubahan terakhir, sejak kapan salah satunya hilang, dan mana yang punya salinan. Tetap di PC ini; Steam hanya ditanya dengan nomor mod. Salinannya ada di folder yang kamu pilih. |
| `languages/` (3.6.0) | Bahasa yang kamu ambil belakangan. Program memuatnya dari GitHub. Kamu juga bisa menaruh file bahasa milikmu di sini, pembaruan tidak menyentuhnya (3.6.5). |
| `downloads.json` (3.4.6) | Game mana yang diunduh Steam, dengan ukuran, durasi, dan kecepatan, selama setahun kecuali kamu memilih lain. Tetap di PC ini; HP yang disandingkan bisa melihatnya kecuali kamu mematikannya. |
| `friend_status.json` (3.2.9) | Status Steam-mu dari sebelum putaran, untuk setiap akun Steam, supaya bisa kembali bahkan setelah crash. Tetap di PC ini. |
| `card_buy` / `steam_cache.db` (3.2.7) | Lencanamu, kartu di dalamnya, dan harga kartu yang kurang di pasar. |
| `game_news` / `steam_cache.db` (3.2.4) | judul dan kata-kata pertama dari kiriman terbaru tentang game-gamemu. Kalau dikosongkan, akan terisi lagi sendiri; tanda sudah dibaca dan bintang tetap ada. |
| `market_watch.json` (2.6.1) | Daftar pantauan / Alarm harga |
| `own_games.json` (1.7.2) | game-mu sendiri dari beberapa menit terakhir, supaya program berikutnya tidak mengira itu perangkat lain |
| `eta_stats.json` | apa yang sudah dipelajari perkiraan waktu |
| `window_python.json` | tempat jendela terakhir berada (monitor, posisi, ukuran, dimaksimalkan/layar penuh) |
| `first_seen.json` | kapan sebuah game pertama kali muncul (perlindungan pengembalian dana) |
| `own_prices.json` | hargamu sendiri (target harga per jam) |
| `own_times.json` (1.6.4) | waktu tamatmu sendiri |
| `rank_hunter.json` (1.9.5) | total waktu bermain yang terukur dan jawaban terakhir Steam Ladder; tempatmu pada setiap pengecekan (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | ingatan pemantau dan alarm diskon |
| `release_calendar.json` (2.8.1) | tanggal di kalender rilis, apa yang sudah dilaporkan, game yang dibisukan |
| `news_marks.json` (3.2.4) | Berita game-gamemu: kiriman mana yang sudah kamu baca, game berbintang, dan game tersembunyi |
| `perfect_games.json` (3.2.0) | game di 100 % dengan jumlah pencapaiannya, dan mana yang kehilangannya |
| `free_live.json` (1.8.4) | temuan langsung dan paket gratis yang belum keluar (daftar perubahan Steam) |
| `phone_push.json` (1.8.8) | pesan push yang masih menunggu, jumlah hari ini, dan waktu alarm offline |
| `morning_report.json` (1.9.6) | Potret pustakamu untuk laporan selamat pagi, dan laporan terakhir |
| `messenger.json`, `messenger_post.json` (2.5.8) | Messenger: kunci dan chat PC ini, terenkripsi, serta surat tersegel yang masih menunggu pembacanya |
| `rgb_restore.json` (2.0.9) | Pencahayaan PC yang lama, supaya bisa kembali; hanya ada selama program mengendalikannya |
| `steam_login_profile/phone_login.json` (2.0.3) | Masuk ke Steam dengan HP: Simpan login ini terenkripsi dan perbarui secara otomatis |
| `keys_redeemed.json` | kunci yang sudah ditukarkan, **disamarkan** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | sertifikat remote HP |
| `steam_idle.log` (+ bagian) | file log |
| `self_destruct_….log` (2.6.6) | Mode penghancuran diri: log crash, satu per putaran |
| `self_destruct_backup/` (2.6.6) | Mode penghancuran diri: salinan pengaturan, daftar, dan basis data dari sebelum tiga mulai terakhir |
| `accounts/` (1.5.9) | daftar dan pengaturan akun yang tidak sedang dipakai, satu folder per akun, rahasia terenkripsi; `steam_backup/` berisi cadangan pengaturan Steam. Paket pindahan hanya berisi data login akun yang sedang dipakai |
| `version_backups/`, `version_back_*.json` (2.2.0) | Downgrade: Salin pengaturan dan daftar sebelum downgrade |
| `screenshots/` (1.6.3) | cadangan tangkapan layar yang dihapus (`shots_backup_dir` mengubah foldernya). Nama item Workshop ditanyakan ke Steam tanpa akunmu dan disimpan di cache |
| `control_….json` (1.5.5) | cara baris perintah menemukan program yang berjalan (port dan kunci sekali pakai, hanya bisa dibaca olehmu, dihapus saat program berakhir) |
| `savegames/`, `collections_backup/` | cadangan, juga yang otomatis (3.3.4) |
| `location.json` (per pengguna) | folder data mana yang aktif |

## File yang mudah dibaca dan terurut (1.1.7)

Semua file JSON disimpan dalam bentuk mudah dibaca, satu entri per baris, dengan entri terurut A sampai Z dan 0 sampai tak terhingga (AppID menurut nilainya: 9, 10, 100). Entri baru, misalnya game yang baru diperiksa, ditaruh di tempatnya, bukan di akhir. Daftar yang urutannya penting (aturan koleksi, hasil pencarian, lini masa) mempertahankan urutannya. File log tidak diubah.

## Penyimpanan dan pemulihan yang aman (1.0.2)

- Setiap file ditulis dulu ke file sementara dengan nama unik, diperiksa, dan baru kemudian ditukar masuk. Crash, listrik padam, atau disk penuh tidak menyentuh versi sebelumnya.
- Sebelum setiap penyimpanan, versi baik terakhir disimpan sebagai `<file>.bak` (satu salinan per file). Kalau sebuah file rusak saat mulai, program memulihkannya dari `.bak` secara otomatis, menyimpan yang rusak sebagai `<file>.corrupt`, dan memberitahumu.
- Kalau penyimpanan gagal (disk penuh, tidak ada akses tulis), kamu melihat pesan yang jelas – tidak pernah ditampilkan seolah tersimpan.

## Apa yang pergi ke mana

- Program **hanya** berkomunikasi dengan Steam (toko, komunitas, Web API) dan – kalau kamu memakainya – IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder serta GitHub (pengecekan pembaruan).
- Kalau kamu memilih push untuk pembaruan (1.8.5), juga dengan ntfy.sh: layanan itu melihat alamat IP-mu dan versi program. Selain itu tidak mendapat apa pun dari program.
- Tanpa telemetri, tanpa akun di tempat kami, tanpa cloud.
- Remote HP: HP ↔ PC secara langsung, terenkripsi.
- Remote HP di luar rumah (2.1.6, hanya kalau kamu menyiapkannya): pesan tersegel lewat melalui akun Cloudflare-mu sendiri. Cloudflare melihat alamat internet, waktu, dan ukuran, tetapi tidak isinya.
- Internet dan alamat IP (2.8.5): Menanyakan ke Cloudflare dari alamat mana PC ini datang, dan hanya selama ada yang melihat ringkasannya di PC atau di HP. Tidak ada lagi yang dikirim.
- Pemberitahuan – langsung dari aplikasi HP (2.3.7): Pemberitahuan bersifat opsional. Aplikasi menanyakan kabar ke PC-mu sendiri. Hanya kalau kamu menaruh kunci push Apple di kotak surat Cloudflare-mu sendiri, kotak surat itu menyimpan alamat push iPhone ini dan Apple mengantarkan pesan umum yang singkat; nama game tidak ada di dalamnya. Aplikasi terpisah ntfy adalah cara lain, dengan aturannya sendiri.
- Messenger (2.5.8): Setiap pesan disegel di perangkat pengirim dan hanya terbuka di perangkat penerima (HPKE dengan X25519 dan AES-256, ditandatangani dengan Ed25519). Cloudflare tidak bisa membacanya, dan di antara dua HP, PC di tengahnya juga tidak bisa. PC melihat siapa menulis kepada siapa dan kapan, serta kira-kira seberapa banyak. Cloudflare hanya melihat bahwa ada sesuatu yang lewat.
- Pengaturan program di HP (2.9.8): **Masih hanya di PC:** tabel, login, tombol, desain, dan beberapa hal yang bisa membuatmu terkunci di luar. Kata sandi dan kunci tidak pernah berpindah, HP hanya melihat apakah ada yang tersimpan. Selebihnya menyusul selangkah demi selangkah.
- Messenger (2.9.5): Dengan pengaturan yang sama di semua perangkat, yang ikut serta saling memberitahukan pengaturannya, disegel seperti setiap pesan. Tidak ada yang ikut tanpa persetujuan di perangkat itu sendiri. Yang ikut juga bisa mengubah pengaturan untuk yang lain, misalnya kapan pesan lama dihapus.
- Kabar ke Discord, Telegram, Home Assistant, atau alamatmu sendiri (2.6.0, hanya kalau kamu menyiapkannya): pesannya langsung ke sana dari PC-mu. Discord dan Telegram bisa membacanya dan melihat alamat IP-mu. Nama game bisa dihilangkan.
- Game gratis di Epic, GOG, dan Prime Gaming (2.6.4, bisa dimatikan): aplikasi membaca halaman publik Epic, GOG, dan Amazon, tanpa masuk dan tanpa cookie. Toko-toko itu melihat alamat IP-mu; Epic dan GOG juga mendapat dua huruf negaramu.
- Steam Replay (2.6.8, bisa dimatikan): saat kamu membuka kilas balik tahunan, aplikasi meminta Replay-mu ke Steam, dengan login Steam atau kunci Web API-mu. Permintaannya hanya ke Steam, dan tidak ada yang disimpan dari jawabannya.
- Memuat font (3.6.1): hanya saat kamu menekan “Muat”, program mengambil filenya dari Google (fonts.gstatic.com, dan fonts.google.com kalau filenya sudah pindah). Google lalu melihat alamat IP-mu dan font yang mana. Tanpa klik itu tidak ada yang ditanya.

## Rahasia

- **Kata sandi Steam:** tidak pernah dibutuhkan, tidak pernah disimpan.
- **Semua rahasia lain** (kunci API, penyandingan HP, kunci AI, kunci IsThereAnyDeal/SteamGridDB, login Steam yang diingat): di `config.json`, dienkripsi dengan AES-256-GCM (`sia1:…`). Kunci utamanya tinggal di brankas sistem (Windows DPAPI, keychain macOS, Linux Secret Service) atau, kalau tidak ada, di file kunci yang hanya bisa kamu baca (`master_key.json`). Log menyembunyikan kunci, cookie, dan kode secara otomatis.
- **PC atau akun baru (1.3.6):** *Pengaturan → Enkripsi & pemindahan → Buat paket pindahan*, pilih kata sandi, salin folder data dan paketnya, lalu *Impor paket pindahan* di PC baru.
- Jangan membagikan `config.json` atau tangkapan layar pengaturan.

## Hapus semuanya

Hapus instalan program, lalu hapus `Documents/Steam Idle Automation` dan folder kunci utama: Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (ditambah entri keychain `SteamIdleAutomation`), Linux `~/.config/SteamIdleAutomation`.

## Melihat isi steam_cache.db (1.3.1)

`steam_cache.db` adalah file SQLite biasa, jadi penampil SQLite mana pun bisa membukanya. [DB Browser for SQLite](https://sqlitebrowser.org) yang gratis bekerja dengan baik:

1. Pasang DB Browser for SQLite dan pilih *File → Open Database Read Only…*, lalu pilih `steam_cache.db` di folder cache-mu (*Pengaturan → Folder cache → Buka*). Hanya baca itu aman selama aplikasi berjalan.
2. Tab *Browse Data*, tabel `docs`: `doc` adalah cache-nya (misalnya `steam_catalog`), `key` entrinya (sering kali AppID), `value` entri sebagai JSON. Ketik di baris filter di atas sebuah kolom untuk mencari, misalnya `steam_catalog` di bawah `doc` dan `620` di bawah `key`.
3. Tabel `doc_info` menunjukkan kapan setiap cache terakhir berubah, tabel `meta` versi format dan waktu penyegaran terakhir setiap cache.
4. Tab *Execute SQL* menjawab pertanyaan, misalnya `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Lebih suka satu file biasa? *Pengaturan → Pengelolaan cache → Ekspor sebagai JSON* menulis cache yang dipilih ke `<cache folder>\export\<cache>.json`. Jangan mengedit basis data selama aplikasi berjalan.
