# Data dan privasi

## Di mana data saya?

Secara lalai di **`Documents/Steam Idle Automation`** – digunakan bersama oleh semua versi. *Tetapan → Folder data* boleh menukarnya ke: di sebelah program (mudah alih), folder app-data sistem, atau folder mana pun yang anda pilih. Fail yang ada disalin, tiada yang dipadam.

## Fail

| Fail | Isi |
|---|---|
| `config.json` | semua tetapan |
| `done.json` / `achievements_done.json` | permainan yang selesai (supaya anda boleh berhenti dan meneruskan) |
| `claimed_free.json` | pakej percuma yang dituntut dan dilangkau, pembilang pengaktifan |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | cache data gedung Steam; `free_cache.json` dan `appdetails_cache.json` disimpan dalam bentuk mudah dibaca, satu entri per baris (0.9.5) |
| `steam_catalog.json` (1.1.9) | semua cache, dalam foldernya sendiri (lalai `<data folder>\cache`, boleh diubah dalam tetapan); baru di 1.1.9: `steam_catalog.json` = setiap aplikasi di Steam dengan jumlah pencapaiannya |
| `steam_cache.db` (1.3.1) | setiap cache dalam satu fail SQLite dalam folder cache (katalog, semakan profil, carian Free Packages, butiran gedung, harga, tag, jenis lesen); cache JSON di atas diambil alih sekali lalu dipadam. *Tetapan → Pengurusan cache*: segar semula, padam, eksport sebagai JSON, hanya di memori |
| `store_pictures.db` (2.1.4) | Gambar permainan (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | Senarai permainan, Steam Family, Senarai hajat, Inventori, Harga pasaran, Stok bot pertukaran, Versi mod terbaru |
| `ping_history` / `steam_cache.db` (2.3.3) | Sejarah ping. Berapa lama telefon dan PC perlu masa untuk saling menjawab. Aplikasi telefon memaparkannya. Data ini hanya ada di sini, jadi "Segar semula" tidak mengubah apa pun dan memadamnya bersifat permanen. |
| `net_history` / `steam_cache.db` (2.8.5) | Internet terputus: mula, akhir, lama, dan apa yang dijumpai daripada perbandingan dengan Steam. Data ini hanya ada di sini, jadi memadamnya bersifat permanen. |
| `store_pictures.db` (1.7.4) | Gambar seluruh gedung Steam, hanya jika anda mengaktifkannya |
| `family.json` (1.6.9) | Steam Family: ahli, permainan yang dikongsi, terakhir dimainkan |
| `changelog_cache` / `steam_cache.db` (2.1.3) | Log perubahan, dimuatkan daripada GitHub |
| `steam_packages` / `steam_cache.db` (2.1.9) | Katalog pakej: setiap pakej Steam: nama, harga, isi, juga yang di luar gedung. Segar semula bertanya tentang harga dan perubahan dan tidak memadam apa pun. |
| `price_history` / `steam_cache.db` (2.3.8) | Sejarah harga: berapa harga item dahulu dan berapa nilai inventori anda. Segar semula menandakannya sebagai lama, kemudian semakan berikutnya bertanya lagi ke Steam; tiada yang hilang. |
| `inventory_log` / `steam_cache.db` (2.4.0) | Sejarah inventori: Berapa banyak setiap item yang anda miliki dan bila, dengan harganya. Data ini hanya ada di sini, jadi "Segar semula" tidak mengubah apa pun dan memadamnya bersifat permanen. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Pasaran Steam: setiap item di pasaran Steam dengan harga dan tawaran. Segar semula menelusuri pasaran lagi dan tidak memadam apa pun. |
| `market_history.db` (2.4.4) | Sejarah harga pasaran: Berapa harga setiap item di pasaran Steam dahulu, dalam failnya sendiri (market_history.db). Segar semula meneruskan memuatkan yang masih kurang. |
| `card_swaps` / `steam_cache.db` (2.6.5) | Senarai rakan anda dan kad dagangan orang-orang yang anda bandingkan. |
| `friend_hours` / `steam_cache.db` (3.1.2) | Senarai rakan anda dan jam rakan-rakan anda dalam permainan mereka, seperti yang dipaparkan Steam kepada semua orang. Nama dan jam rakan anda kemudian berpindah dari PC ini ke telefon, selalu melalui laluan disulitkan. Telefon tidak menyimpan apa pun dari situ. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | Berapa pencapaian yang dimiliki rakan-rakan anda dalam permainan mereka, seperti yang dipaparkan Steam kepada semua orang. Nama rakan anda dan pencapaian mereka kemudian berpindah dari PC ini ke telefon, selalu melalui laluan disulitkan. Steam memang memaparkan kedua-duanya kepada semua orang, dan telefon tidak menyimpan apa pun dari situ. |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | Kumpulan tersimpan anda untuk malam permainan: nama dan SteamID rakan-rakan di dalamnya, serta siapa yang terakhir ditandakan. Jawapan gedung tentang sebuah permainan disimpan beberapa jam. Semuanya tetap di PC ini. Nama rakan-rakan anda dan permainan yang mereka mempunyai kemudian dihantar dari PC ini ke telefon, selalu melalui laluan disulitkan. Steam memang memaparkan kedua-duanya kepada semua orang, dan telefon tidak menyimpan apa pun. |
| `purchases.json` (3.3.0) | Pembelian Steam anda: hari, nama, harga, dan nombor transaksi, serta permainan mana yang anda pilih untuk sebuah nama. Tanpa data pembayaran. Tetap di PC ini. |
| `card_watch.json` (3.3.1) | Untuk setiap akaun Steam: bila pengawal kad terakhir menyemak, permainan mana yang masih mempunyai kad, dan mana yang anda hentikan secara manual. Tetap di PC ini. |
| `wish_prices.json` (3.3.3) | Untuk setiap akaun Steam: harga kemahuan anda, harga terendah permainan dalam senarai hajat anda, dan tawaran mana yang sudah dimaklumkan kepada anda. Tetap di PC ini. |
| `steam_level.json` (3.3.5) | Untuk setiap akaun Steam: tahap anda, XP anda hari demi hari, dan berapa lencana yang anda miliki. Tetap di PC ini. |
| `steam_check.json` (3.3.7) | Hasil setiap pertanyaan kepada Steam, berapa lama jawapannya, bila terakhir baik, dan untuk akaun Steam yang mana. Tidak pernah isi jawapannya. Tetap di PC ini. |
| `shot_guard.json` (3.3.8) | Tangkapan skrin mana yang disalin, dengan nama apa, dan folder setiap permainan. Tanpa gambar. Tetap di PC ini. |
| `room_guard.json` (3.4.0) | Pemacu mana yang dilaporkan hampir penuh, dan bila. Tetap di PC ini. |
| `play_diary.json` (3.4.1) | Permainan mana yang anda mainkan sendiri, dari bila hingga bila. Tetap di PC ini; telefon yang digandingkan boleh melihatnya kecuali anda mematikannya. |
| `trophies.json` (3.4.3) | Pencapaian anda yang terbuka dengan nama dan tahap kejarangannya, satu senarai per akaun Steam. Tetap di PC ini; telefon yang digandingkan boleh melihatnya kecuali anda mematikannya. |
| `shame_pile.json` (3.4.4) | Status yang anda tetapkan sendiri dan setinggi apa timbunannya setiap hari, per akaun Steam. Tetap di PC ini; telefon yang digandingkan boleh melihatnya kecuali anda mematikannya. |
| `gone_games.json` (3.4.7) | Apa yang terakhir dikatakan gedung Steam tentang setiap permainan anda, sejak bila sebuah permainan hilang, dan perubahan terbaru, per akaun Steam. Tetap di PC ini; telefon yang digandingkan boleh melihat senarainya kecuali anda mematikannya. |
| `addons.json` (3.4.9) | DLC permainan anda, harga terakhir yang diketahui, mana yang anda miliki dan mana yang baru, per akaun Steam. Tetap di PC ini; telefon yang digandingkan boleh melihat senarainya kecuali anda mematikannya. |
| `launch_options.json` (3.5.0) | Pilihan pelancaran Steam seperti terakhir dibaca program, apa yang menunggu ditulis, dan perubahan setahun terakhir, per akaun Steam. Folder `launch_backups` di sebelahnya mengandungi salinan fail Steam daripada sebelum setiap penulisan. Kedua-duanya boleh mengandungi kata laluan jika anda meletakkannya di pilihan pelancaran. Tetap di PC ini. |
| `players_now.json` (3.5.2) | Berapa orang yang memainkan setiap permainan anda: angka terakhir, angka terbaik setiap hari, angka tertinggi yang pernah kelihatan, dan pemberitahuan tentangnya. Steam hanya ditanya tentang angka sebuah permainan, tidak pernah dengan akaun anda. |
| `cloud_saves.json` (3.5.3) | Permainan anda yang mana yang mempunyai fail di Steam Cloud, berapa banyak dan sebesar mana, serta mana yang disalin bila. Salinannya sendiri ada dalam folder yang anda pilih. Program menanyai halaman Steam sendiri dengan daftar masuk web anda, dan tiada orang lain yang mengetahuinya. |
| `jotter.json` (3.5.5) | Apa yang anda tulis tentang setiap permainan, nilai anda, sama ada disemat, dan bila terakhir anda mengubahnya. Untuk catatan yang dipadam hanya masanya yang berbaki, supaya salinan lama tidak membawanya kembali. Tiada yang dihantar ke Steam atau ke tempat lain. |
| `other_shops.json` (3.5.6) | Permainan daripada gedung lain seperti terakhir dibaca: nama, gedung, sama ada dipasang, jam anda di sana, dan keserasian mana yang sudah dimaklumkan kepada anda. Tanpa folder dan tanpa daftar masuk. Tiada yang dihantar ke Steam, ke gedung-gedung itu, atau ke tempat lain. |
| `companions.json` (3.5.8) | Program yang anda tambah: nama, fail, pilihan mula, folder, permainan, dan apa yang berlaku pada akhir, ditambah sejarah mula dan berakhirnya. Tetap di PC ini; telefon hanya mendapat nama dan status. |
| `mod_watch.json` (3.5.9) | Mod Workshop anda: nombor, nama, permainan, saiz, perubahan terakhir, sejak bila salah satunya hilang, dan mana yang mempunyai salinan. Tetap di PC ini; Steam hanya ditanya dengan nombor mod. Salinannya ada dalam folder yang anda pilih. |
| `languages/` (3.6.0) | Bahasa yang anda ambil kebelakangan. Program memuatkannya daripada GitHub. Anda juga boleh meletakkan fail bahasa milik anda di sini, kemas kini tidak menyentuhnya (3.6.5). |
| `downloads.json` (3.4.6) | Permainan mana yang dimuat turun Steam, dengan saiz, tempoh, dan kelajuan, selama setahun kecuali anda memilih lain. Tetap di PC ini; telefon yang digandingkan boleh melihatnya kecuali anda mematikannya. |
| `friend_status.json` (3.2.9) | Status Steam anda daripada sebelum pusingan, untuk setiap akaun Steam, supaya boleh kembali malah selepas ranap. Tetap di PC ini. |
| `card_buy` / `steam_cache.db` (3.2.7) | Lencana anda, kad di dalamnya, dan harga kad yang kurang di pasaran. |
| `game_news` / `steam_cache.db` (3.2.4) | tajuk dan kata-kata pertama dari kiriman terbaru tentang permainan anda. Jika dikosongkan, terisi lagi sendiri; tanda sudah dibaca dan bintang tetap ada. |
| `market_watch.json` (2.6.1) | Senarai pantauan / Alarm harga |
| `own_games.json` (1.7.2) | permainan anda sendiri daripada beberapa minit terakhir, supaya program berikutnya tidak menyangka itu peranti lain |
| `eta_stats.json` | apa yang sudah dipelajari anggaran masa |
| `window_python.json` | tempat tetingkap terakhir berada (monitor, posisi, saiz, dimaksimumkan/skrin penuh) |
| `first_seen.json` | bila sebuah permainan pertama kali muncul (perlindungan bayaran balik) |
| `own_prices.json` | harga anda sendiri (sasaran harga per jam) |
| `own_times.json` (1.6.4) | masa tamat anda sendiri |
| `rank_hunter.json` (1.9.5) | jumlah masa bermain yang terukur dan jawapan terakhir Steam Ladder; tempat anda pada setiap semakan (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | ingatan monitor dan alarm diskaun |
| `release_calendar.json` (2.8.1) | tarikh di kalendar keluaran, apa yang sudah dilaporkan, permainan yang disenyapkan |
| `news_marks.json` (3.2.4) | Berita permainan anda: kiriman mana yang sudah anda baca, permainan berbintang, dan permainan tersembunyi |
| `perfect_games.json` (3.2.0) | permainan di 100 % dengan jumlah pencapaiannya, dan mana yang kehilangannya |
| `free_live.json` (1.8.4) | penemuan terus dan pakej percuma yang belum keluar (senarai perubahan Steam) |
| `phone_push.json` (1.8.8) | mesej push yang masih menunggu, jumlah hari ini, dan masa alarm luar talian |
| `morning_report.json` (1.9.6) | Potret pustaka anda untuk laporan selamat pagi, dan laporan terakhir |
| `messenger.json`, `messenger_post.json` (2.5.8) | Messenger: kunci dan chat PC ini, disulitkan, serta surat bermeterai yang masih menunggu pembacanya |
| `rgb_restore.json` (2.0.9) | Pencahayaan PC yang lama, supaya boleh kembali; hanya ada selama program mengawalnya |
| `steam_login_profile/phone_login.json` (2.0.3) | Masuk ke Steam dengan telefon: Simpan daftar masuk ini disulitkan dan kemas kini secara automatik |
| `keys_redeemed.json` | kunci yang sudah ditukarkan, **disamarkan** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | sijil kawalan telefon |
| `steam_idle.log` (+ bahagian) | fail log |
| `self_destruct_….log` (2.6.6) | Mod pemusnahan diri: log ranap, satu per pusingan |
| `self_destruct_backup/` (2.6.6) | Mod pemusnahan diri: salinan tetapan, senarai, dan pangkalan data daripada sebelum tiga mula terakhir |
| `accounts/` (1.5.9) | senarai dan tetapan akaun yang tidak sedang digunakan, satu folder per akaun, rahsia disulitkan; `steam_backup/` mengandungi sandaran tetapan Steam. Pakej pindahan hanya mengandungi data daftar masuk akaun yang sedang digunakan |
| `version_backups/`, `version_back_*.json` (2.2.0) | Turun versi: Salin tetapan dan senarai sebelum turun versi |
| `screenshots/` (1.6.3) | sandaran tangkapan skrin yang dipadam (`shots_backup_dir` mengubah foldernya). Nama item Workshop ditanya kepada Steam tanpa akaun anda dan disimpan dalam cache |
| `control_….json` (1.5.5) | cara baris arahan menemui program yang berjalan (port dan kunci sekali guna, hanya boleh dibaca oleh anda, dipadam apabila program berakhir) |
| `savegames/`, `collections_backup/` | sandaran, juga yang automatik (3.3.4) |
| `location.json` (per pengguna) | folder data mana yang aktif |

## Fail yang mudah dibaca dan tersusun (1.1.7)

Semua fail JSON disimpan dalam bentuk mudah dibaca, satu entri per baris, dengan entri tersusun A hingga Z dan 0 hingga tak terhingga (AppID menurut nilainya: 9, 10, 100). Entri baru, contohnya permainan yang baru disemak, diletakkan di tempatnya, bukan pada akhir. Senarai yang susunannya penting (peraturan koleksi, hasil carian, barisan masa) mengekalkan susunannya. Fail log tidak diubah.

## Penyimpanan dan pemulihan yang selamat (1.0.2)

- Setiap fail ditulis dahulu ke fail sementara dengan nama unik, disemak, dan baru kemudian ditukar masuk. Ranap, elektrik padam, atau cakera penuh tidak menyentuh versi sebelumnya.
- Sebelum setiap penyimpanan, versi baik terakhir disimpan sebagai `<file>.bak` (satu salinan per fail). Jika sebuah fail rosak semasa mula, program memulihkannya daripada `.bak` secara automatik, menyimpan yang rosak sebagai `<file>.corrupt`, dan memberitahu anda.
- Jika penyimpanan gagal (cakera penuh, tiada akses tulis), anda melihat mesej yang jelas – tidak pernah dipaparkan seolah-olah tersimpan.

## Apa yang pergi ke mana

- Program **hanya** berkomunikasi dengan Steam (gedung, komuniti, Web API) dan – jika anda menggunakannya – IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder serta GitHub (semakan kemas kini).
- Jika anda memilih push untuk kemas kini (1.8.5), juga dengan ntfy.sh: perkhidmatan itu melihat alamat IP anda dan versi program. Selain itu tidak mendapat apa pun daripada program.
- Tanpa telemetri, tanpa akaun di tempat kami, tanpa awan.
- Kawalan telefon: telefon ↔ PC secara terus, disulitkan.
- Kawalan telefon di luar rumah (2.1.6, hanya jika anda menyiapkannya): mesej bermeterai melalui akaun Cloudflare anda sendiri. Cloudflare melihat alamat internet, masa, dan saiz, tetapi tidak isinya.
- Internet dan alamat IP (2.8.5): Bertanya tentang ke Cloudflare daripada alamat mana PC ini datang, dan hanya selama ada yang melihat ringkasannya di PC atau di telefon. Tiada lagi yang dihantar.
- Pemberitahuan – terus daripada aplikasi telefon (2.3.7): Pemberitahuan bersifat pilihan. Aplikasi bertanya tentang khabar ke PC anda sendiri. Hanya jika anda meletakkan kunci push Apple di peti mel Cloudflare anda sendiri, peti mel itu menyimpan alamat push iPhone ini dan Apple mengantarkan mesej umum yang pendek; nama permainan tiada di dalamnya. Aplikasi berasingan ntfy adalah cara lain, dengan peraturannya sendiri.
- Messenger (2.5.8): Setiap mesej dimeterai di peranti penghantar dan hanya terbuka di peranti penerima (HPKE dengan X25519 dan AES-256, ditandatangani dengan Ed25519). Cloudflare tidak dapat membacanya, dan di antara dua telefon, PC di tengahnya juga tidak dapat. PC melihat siapa menulis kepada siapa dan bila, serta kira-kira sebanyak mana. Cloudflare hanya melihat bahawa ada sesuatu yang melalui.
- Tetapan program di telefon (2.9.8): **Masih hanya di PC:** jadual, daftar masuk, butang, reka bentuk, dan beberapa perkara yang boleh membuat anda terkunci di luar. Kata laluan dan kunci tidak pernah berpindah, telefon hanya melihat sama ada terdapat yang tersimpan. Selebihnya menyusul selangkah demi selangkah.
- Messenger (2.9.5): Dengan tetapan yang sama di semua peranti, yang ikut serta saling memaklumkan tetapannya, dimeterai seperti setiap mesej. Tiada yang ikut tanpa persetujuan di peranti itu sendiri. Yang ikut juga boleh mengubah tetapan untuk yang lain, contohnya bila mesej lama dipadam.
- Khabar ke Discord, Telegram, Home Assistant, atau alamat anda sendiri (2.6.0, hanya jika anda menyiapkannya): mesejnya terus ke sana daripada PC anda. Discord dan Telegram boleh membacanya dan melihat alamat IP anda. Nama permainan boleh dihilangkan.
- Permainan percuma di Epic, GOG, dan Prime Gaming (2.6.4, boleh dimatikan): aplikasi membaca halaman awam Epic, GOG, dan Amazon, tanpa masuk dan tanpa cookie. Gedung-gedung itu melihat alamat IP anda; Epic dan GOG juga mendapat dua huruf negara anda.
- Steam Replay (2.6.8, boleh dimatikan): apabila anda membuka imbas balik tahunan, aplikasi meminta Replay anda ke Steam, dengan daftar masuk Steam atau kunci Web API anda. Permintaannya hanya ke Steam, dan tiada yang disimpan daripada jawapannya.
- Memuatkan fon (3.6.1): hanya apabila anda menekan “Muatkan”, program mengambil failnya daripada Google (fonts.gstatic.com, dan fonts.google.com jika failnya sudah pindah). Google kemudian melihat alamat IP anda dan fon yang mana. Tanpa klik itu tiada yang ditanya.

## Rahsia

- **Kata laluan Steam:** tidak pernah diperlukan, tidak pernah disimpan.
- **Semua rahsia lain** (kunci API, penggandingan telefon, kunci AI, kunci IsThereAnyDeal/SteamGridDB, daftar masuk Steam yang diingat): di `config.json`, disulitkan dengan AES-256-GCM (`sia1:…`). Kunci utamanya tinggal di peti besi sistem (Windows DPAPI, keychain macOS, Linux Secret Service) atau, jika tiada, dalam fail kunci yang hanya boleh anda baca (`master_key.json`). Log menyembunyikan kunci, cookie, dan kod secara automatik.
- **PC atau akaun baru (1.3.6):** *Tetapan → Penyulitan & pemindahan → Buat pakej pindahan*, pilih kata laluan, salin folder data dan pakejnya, kemudian *Import pakej pindahan* di PC baru.
- Jangan berkongsi `config.json` atau tangkapan skrin tetapan.

## Padam semuanya

Padam pemasangan program, kemudian padam `Documents/Steam Idle Automation` dan folder kunci utama: Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (ditambah entri keychain `SteamIdleAutomation`), Linux `~/.config/SteamIdleAutomation`.

## Melihat isi steam_cache.db (1.3.1)

`steam_cache.db` adalah fail SQLite biasa, jadi pemapar SQLite mana pun boleh membukanya. [DB Pelayar for SQLite](https://sqlitebrowser.org) yang percuma berfungsi dengan baik:

1. Pasang DB Pelayar for SQLite dan pilih *Fail → Open Pangkalan data Read Only…*, kemudian pilih `steam_cache.db` dalam folder cache anda (*Tetapan → Folder cache → Buka*). Baca sahaja itu selamat selama aplikasi berjalan.
2. Tab *Browse Data*, jadual `docs`: `doc` adalah cache-nya (contohnya `steam_catalog`), `key` entrinya (sering kali AppID), `value` entri sebagai JSON. Taip pada baris filter di atas sebuah lajur untuk mencari, contohnya `steam_catalog` di bawah `doc` dan `620` di bawah `key`.
3. Jadual `doc_info` menunjukkan bila setiap cache terakhir berubah, jadual `meta` versi format dan masa penyegaran semula terakhir setiap cache.
4. Tab *Execute SQL* menjawab pertanyaan, contohnya `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Lebih suka satu fail biasa? *Tetapan → Pengurusan cache → Eksport sebagai JSON* menulis cache yang dipilih ke `<cache folder>\export\<cache>.json`. Jangan menyunting pangkalan data selama aplikasi berjalan.
