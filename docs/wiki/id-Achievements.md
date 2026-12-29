# Pencapaian 🏆

> Pencapaian **mati secara bawaan**. Membukanya adalah keputusanmu – banyak pemain menganggapnya curang di profil sendiri, dan beberapa game bereaksi terhadapnya.

## Mode

- **Hanya pencapaian:** program menelusuri game yang punya pencapaian dan membukanya, tanpa idle waktu bermain (sesi 5 detik per game).
- **Tampilan pencapaian per game** (0.6.7): klik kanan sebuah game › *Pencapaian …* menampilkan setiap pencapaian dengan persentase pembukaannya. Buka atau **kunci lagi** pencapaian satu per satu.
- **Buka secara alami** (0.6.8): pencapaian yang paling umum dulu (menurut persentase pembukaan seluruh dunia) dengan jeda acak di antaranya – terlihat seperti bermain sungguhan, bukan 50 trofi dalam satu detik.

## Pengaturan

| Pengaturan | Arti |
|---|---|
| Game sekaligus (`achievements_max_parallel`) | terpisah dari waktu bermain, bawaan 1 |
| Maksimum per game (`achievements_max`) | `0` = semua |
| Jeda di antaranya (`achievements_delay_seconds`) | detik antara dua pencapaian |
| Acak sampai (`achievements_delay_max_seconds`) | dengan pembukaan alami: jeda acak di antara kedua nilai |
| Urutan alami (`achievements_natural`) | yang umum dulu |
| Urutan (`achievements_order`) | kemajuan, pencapaian terbanyak/paling sedikit, paling banyak tersisa, nama, acak |

## Tempo membuka seperti menamatkan game (1.5.4)

Untuk mode Pencapaian: urutan dan jeda mengikuti permainan sungguhan, bukan jumlah detik yang tetap. Setiap game tetap terbuka selama seluruh waktunya dan mempertahankan tempatnya. Dimaksudkan untuk pencapaian pemain tunggal di akunmu sendiri; daftar pengecualian (game multipemain dan anti-curang) tetap berlaku.

- **Urutan dan jeda dari persentase pembukaan seluruh dunia:** pencapaian yang umum dulu, dan makin langka yang berikutnya, makin lama jedanya. Kamu mengatur jam per game atau rata-rata menit per pencapaian.
- **Atau seperti profil publik seorang teman:** urutan dan jeda yang sama seperti waktu pembukaan si teman, lebih cepat kalau kamu mau. Pencapaian yang tidak dimiliki teman dan game yang tidak ditampilkan profilnya mengikuti persentase dunia atau tetap terkunci – terserah kamu.
- **Mati secara bawaan, setiap nilai bisa diatur:** grup pengaturan baru *Tempo membuka (seperti menamatkan game)* dengan variasi acak, jeda terpendek dan terpanjang, serta pratinjau langsung (`ach_pace_*` di `config.json`). Daftar pengecualian tetap berlaku, putaran yang dihentikan berlanjut nanti, dan Steam menampilkan tanggal pembukaan yang sebenarnya seperti biasa.

## Tempo membuka menurut profil sungguhan (2.5.4)

- **Beberapa profil:** Sampai lima profil publik bisa menjadi templat. Aplikasi mengambil yang pertama cocok atau yang punya pencapaian terbanyak. Profil yang privat, punya terlalu sedikit waktu pembukaan, atau mendapat sebagian besar pencapaian pada saat yang sama akan dilewati.
- **Sesuai waktumu:** Ambil urutan dan jedanya atau hanya urutannya, lalu regangkan atau perpendek seluruh templat ke jumlah jam yang kamu mau. Pencapaian yang tidak dimiliki profil bisa diselipkan di antaranya, di tempat yang cocok dengan persentase dunianya. Kalau kamu mau, tidak ada yang dibuka di malam hari.
- **Pratinjau per game:** “Templat tempo” di pencapaian sebuah game menampilkan urutan, jeda, dan perkiraan waktu sebelum apa pun terjadi. Setiap game bisa punya profilnya sendiri.
- **Sedikit yang disimpan:** Hanya nama pencapaian dan detik di antaranya, tanpa nama, tanpa SteamID, tanpa tanggal. Game yang dijeda berlanjut dengan templat yang sama, bahkan offline (30 hari, bisa diatur, bisa dihapus di halaman cache).

## 100 % yang hilang: game tamat yang mendapat pencapaian baru (3.2.0)

Pengembang menambahkan pencapaian ke game yang sudah lama kamu tamatkan, dan gamenya diam-diam turun di bawah 100 %. Program mengingat game sempurnamu, membandingkannya dengan Steam, dan memberi tahu kalau itu terjadi. Dengan kunci Web API, Steam sendiri yang ditanya; tanpa kunci, hanya file klien Steam di PC ini yang dibaca, jadi beberapa perubahan terlihat terlambat.

- **Program mengawasi game sempurnamu:** saat pengembang menambahkan pencapaian ke game yang sudah lama kamu tamatkan, atau mengatur ulang beberapa di antaranya, game itu diam-diam turun di bawah 100 %. Sekarang kamu mendapat pemberitahuan, dan sebuah daftar menunjukkan game yang mana, kapan itu terjadi, dan berapa pencapaian yang kurang.
- **Kembali ke 100 %:** kamu memilih apakah mode Pencapaian langsung mengambil game seperti itu, menunggu beberapa hari, atau menyerahkannya kepadamu. Sebuah tombol di daftar menyerahkan satu game atau semuanya, setelah bertanya dulu.
- **Diperbaiki:** game yang pernah selesai tidak pernah dilihat lagi oleh mode Pencapaian, jadi pencapaian yang datang belakangan terkunci selamanya.
- **Semua bisa diatur:** seberapa sering memeriksa, apa yang dilaporkan dan mulai dari berapa pencapaian baru, game Steam Family, pemberitahuan di PC dan di HP.
- **Android dan iPhone:** daftar yang sama dengan tombol yang sama, di halaman Pencapaian dan di halaman pertama begitu ada game yang tersisa.

## 100 % tercepat, pencarian panduan, dan pencapaian dari waktu ke waktu (1.6.5)

- **Game mana yang hampir selesai?** *100 % tercepat …* di ringkasan dan di statistik mengurutkan game-gamemu yang belum selesai menurut seberapa banyak yang masih menghalangi, dari persentase pembukaan dunia untuk pencapaian yang masih kamu butuhkan. Usaha adalah jumlah poin untuk membandingkan game, bukan jumlah jam.
- **Panduan untuk setiap pencapaian:** *Cari panduan* membuka pencarian untuk pencapaian ini saja, di Steam, Google, DuckDuckGo, Bing, YouTube, atau alamatmu sendiri.
- **Pencapaian dari waktu ke waktu:** diagram batang di statistik menunjukkan pembukaanmu per hari, minggu, bulan, atau tahun, dengan hari terbaik dan hari berturut-turut. Dengan kunci API waktunya berasal dari Steam, tanpa kunci dari file klien Steam di PC ini. Setiap opsi ada di pengaturan (`ach_fast_*`, `ach_guide_*`, `ach_chart_*`).

## Daftar

Tab **Semua / Tersisa / Selesai / Diperiksa / Dilewati**. *Diperiksa* adalah game yang tidak bisa dibuka apa-apanya (misalnya pencapaian yang dilindungi server).

- **Coba lagi yang terlindungi:** tab Pencapaian punya tombol baru *🔁 Coba lagi yang terlindungi (n)*, seperti *Coba lagi yang dilewati* di Free Packages. Tombol ini mengirim setiap judul dari *Diperiksa* kembali ke *Tersisa*, dan putaran Pencapaian berikutnya memeriksanya lagi terhadap daftar Steam saat ini. Pencapaian yang ditandai Steam sebagai terlindungi (hanya server) tetap tidak bisa dibuka oleh alat apa pun – mencoba lagi membantu kalau game sudah diperbarui atau sesuatu gagal sebelumnya. (0.9.4) Sejak 0.9.6 tombol *🔁 Coba lagi ▾* hanya muncul di tab *Diperiksa*, terpisah dan tanpa angka; menunya menawarkan semua judul terlindungi, dan satu judul dicoba lagi dengan klik kanan.
- **Tanpa lisensi:** Setelah akhir pekan gratis, pengembalian dana, atau peminjaman, game tetap ada di daftar, tetapi Steam tidak memulainya lagi. Game seperti itu dianggap sudah diperiksa, bukan gagal di setiap putaran, dan kembali sendiri begitu kamu memilikinya. (1.7.5)
- **Putaran terus maju:** Steam tidak membuka pencapaian dari DLC yang tidak ada di akunmu, dan program tetap saja mengetuk pintunya satu per satu. Sekarang program bertanya dulu kepada Steam, melewatinya, mencentang game begitu semua yang lain selesai, dan memberikan tempatnya ke game berikutnya. Pencapaian yang diarsipkan pengembang juga dilewati. (2.4.5)
- **“DLC yang kurang”:** Tombol di atas daftar pencapaian menampilkan setiap DLC seperti itu dengan game-nya, jumlah pencapaian, dan harganya. Yang gratis terbuka di Steam dengan satu klik; program tidak pernah membeli atau menambahkan apa pun sendiri. (2.4.5)
- **Kembali sendiri:** Begitu DLC ada di akun, 10 menit setelah kamu membukanya di Steam, atau setelah 7 hari, game itu tersisa lagi. Semua ini bisa diatur atau dimatikan. (2.4.5)
- **Tanpa jeda setelah penolakan:** Kalau Steam menolak sebuah pencapaian, program tidak lagi menunggu sebelum yang berikutnya. (2.4.5)
- **Nomor baris:** nomor di paling kiri menunjukkan tempat di daftar seperti yang ditampilkan saat ini. Nomor itu hanya panduan saat menggulir dan tidak mengurutkan apa pun; urutannya berasal dari menu. Bisa dimatikan di pengaturan. (1.7.6)

## Pencapaian terlindungi

Beberapa game menyimpan pencapaian di servernya. Program membaca skema Steam (`appcache/stats/UserGameStatsSchema_<id>.bin`) dan melewatinya, bukan mencobanya berulang kali. Game yang ditolak Steam (misalnya galat inisialisasi) dilewati untuk putaran yang sedang berjalan.

## Jumlah di muka

Dengan kunci API kamu melihat *terbuka / total* untuk setiap game sekaligus, dan game di 100 % dilewati otomatis. Tanpa kunci, hanya game yang sudah ada di cache Steam yang menampilkan jumlah.

**Dua hitungan pencapaian** (1.0.9): *Seluruh pustaka* menghitung setiap pencapaian dari setiap game yang kamu miliki. *Seperti profil Steam* melewati game yang di toko ditandai "Steam is learning about this game" – Steam tidak menghitungnya di etalase pencapaian profil dan di game yang selesai. Aktifkan atau matikan masing-masing di Pengaturan di sebelah *Buka secara alami*. Pengecekan pertama membaca satu halaman toko setiap 2 detik dan setelah itu diingat (`profile_features_cache.json`). Game yang tidak punya halaman toko lagi tidak bisa diperiksa dan ikut dihitung. Sejak 1.1.3 pengaturan menunjukkan sejauh mana pengecekan ini (*x dari y game diperiksa*), dan *Mulai ulang pengecekan …* menghapus cache seluruhnya dan memeriksa setiap game lagi. Sejak 1.1.3 halaman toko setiap game dibaca; "lebih dari 100 pencapaian" atau kartu trading bukan bukti bahwa sebuah game dihitung.

**Seluruh katalog Steam** (1.1.9): kalau *Simpan seluruh katalog Steam di cache* aktif, aplikasi tidak hanya memeriksa pustakamu, tetapi setiap aplikasi di Steam – game-gamemu sendiri dulu, lalu sisanya. Dengan begitu game baru sudah dikenal saat datang. *Perbarui katalog* hanya menanyakan aplikasi baru dan yang berubah (juga sekali sehari secara otomatis), *Buat ulang katalog …* menghapus `steam_catalog.json` dan `profile_features_cache.json` lalu mulai dari nol. Putaran penuh pertama butuh sekitar dua hari di latar belakang. Butuh kunci Web API dan SteamID64-mu.

**Semuanya ada di katalog** (1.2.0): katalog juga menyimpan detail toko setiap aplikasi – jenis (game, demo, DLC, mod, perangkat lunak, soundtrack …), harga, diskon, dan apakah ada pencapaian atau kartu trading. Jumlah pencapaian dan pengecekan profil Steam hanya ditanyakan untuk aplikasi yang punya pencapaian. *Statistik katalog …* menampilkan totalnya.

**Pengecekan profil Steam mencakup seluruh katalog lagi (jumlah dulu, 429 melambatkan)** (1.2.8): game yang ditandai toko dengan *Steam Achievements* diperiksa meskipun jumlah pastinya belum diketahui, dan pengecekan mencakup seluruh katalog begitu jumlahnya masuk, bukan menunggu detail toko.

**Potensi pencapaian** (1.2.0): tab Pencapaian sekarang juga menunjukkan berapa pencapaian yang bisa kamu punya kalau setiap paket gratis diklaim dan setiap pencapaian di dalamnya dibuka (*Potensi …*: pencapaianmu, paket gratis yang belum kamu miliki, pencapaiannya, totalnya, apa yang masih tersisa, dan paket gratis dengan pencapaian terbanyak). Aplikasi yang sudah kamu miliki dihitung sekali.

**Tabel: apa yang mungkin di seluruh Steam** (2.2.1): **Semua dalam sekali pandang:** tabel kecil di tab Pencapaian punya tiga baris: *Pustaka*, *Dengan semua paket gratis*, dan *Semua game di Steam*. Masing-masing menampilkan game, pencapaiannya, apa yang sudah kamu punya, dan di bawah *Dihitung Steam* bagian yang muncul di profilmu. Setiap baris mencakup baris di atasnya. **Tidak ada angka karangan:** baris terakhir butuh katalog Steam di cache; sebelum itu ada, tabel mengatakannya apa adanya alih-alih menampilkan nol. Selama masih ada game yang belum diperiksa, *≥* berarti "paling sedikit". Game yang tidak dijual lagi tidak dihitung, dan sebuah catatan menyebutkan berapa pencapaiannya. **Bisa diatur:** tombol *Tabel* melipatnya, dan kolom, game yang tidak dijual lagi, serta demo bisa dinyalakan atau dimatikan di pengaturan. Di jendela yang rendah daftar didahulukan, tetapi klik pada tombolnya tetap menampilkan tabel.

## Editor statistik & pencapaian (1.3.7)

Klik kanan sebuah game → *Edit statistik (ubah nilai) …* membuka setiap statistik game: nama, nilai sekarang, nilai bawaan, dan batas yang ditetapkan game. Klik sebuah baris, ketik nilai baru (`1 000`, `1,5`, dan `1.5` semuanya bisa), lalu tekan *Simpan*. Sebelum apa pun dikirim ke Steam, program memeriksa aturan game: di bawah minimum, di atas maksimum, atau lebih rendah dari sebelumnya untuk statistik yang hanya boleh naik akan diblokir; lompatan yang lebih besar dari yang diizinkan game per simpan atau perubahan yang sangat besar menampilkan peringatan. 🔒 menandai statistik terlindungi (hanya server game yang boleh mengubahnya), ⌀ laju rata-rata (hanya baca).

Sebelum setiap penyimpanan, nilai lama masuk ke `stats_backups/<AppID>/` di folder data; *Cadangan …* mengembalikannya. *Reset semuanya …* (aktifkan dulu di pengaturan) mengatur ulang setiap statistik, dan kalau mau juga setiap pencapaian – Steam tidak bisa membatalkannya. Setiap opsi ada di *Pengaturan → Editor statistik & pencapaian*; lihat [referensi pengaturan](id-Settings-Reference).

## Set pencapaian dengan target (2.5.9)

- **Tab “Set”:** Klik kanan sebuah game → pencapaian → “Set”. Setiap pembaruan, DLC, atau kelas yang dicantumkan Steam sebagai set mendapat barisnya sendiri dengan batang kemajuan, apa yang masih tersisa, dan apa yang tak terjangkau.
- **Satu target per set:** 50%, angka biasa, atau 0 untuk membiarkan sebuah set. “Buka sampai target” membuka tepat sebanyak itu, secara bawaan yang paling umum dulu.
- **Putaran mematuhinya:** Begitu setiap set mencapai targetnya, game dicentang dan tempatnya diberikan ke game berikutnya. Target baru membukanya lagi.
- **Juga secara manual:** Pencapaian dari DLC yang kurang dan yang diarsipkan ditandai 🧩 dan dilewati saat kamu membukanya sendiri, seperti yang sudah dilakukan putaran otomatis.
- **Hasil yang jujur:** Program memeriksa lagi setelah menyimpan dan memberi tahu berapa yang dilewati, ditolak, atau ditarik kembali oleh Steam.
