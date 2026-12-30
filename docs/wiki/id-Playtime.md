# Waktu bermain ⏱

## Waktu bermain disusun dari balok, di halamannya sendiri (3.1.7)

Rencana terdiri dari blok yang berjalan satu demi satu. Setiap blok menentukan game mana, berapa lama, dan dengan urutan apa.

- **Game yang mana?** Semua game / Game berbayar / Game gratis
- **Berapa lama?** Tetap: sampai setiap game punya … jam / Acak: setiap game punya jamnya sendiri dari … sampai … / Setiap game … jam, berapa pun yang sudah ada / Sampai harga per jam cukup rendah / Harga per jam, game tanpa harga nilainya tetap / Selama yang dibutuhkan untuk menamatkan game / Hanya beberapa menit, supaya tidak ada yang tetap “belum pernah dimainkan” / Sampai kuhentikan
- **Lalu apa?** Blok berikutnya baru setelah semua selesai / Blok berikutnya langsung memakai tempat kosong

- **Balok, bukan daftar pengaturan yang panjang:** apa yang berjalan, berapa lama, dan dalam urutan apa sekarang diatur di halaman Waktu bermain itu sendiri. Sebuah rencana terdiri dari balok-balok yang berjalan satu demi satu, misalnya: game berbayar sampai 36 hingga 384 jam dulu, lalu setiap game gratis sampai 10 jam. Kamu bisa menyimpan beberapa rencana dan berganti di antaranya.
- **Jam acak yang terlihat sungguhan:** setiap game mendapat targetnya sendiri di antara dua angka pilihanmu, dari 1 menit sampai 1 juta jam. Sebuah jaringan saraf kecil yang belajar dari waktu bermain sungguhan yang melempar dadunya: kebanyakan game tetap di dekat ujung bawah, beberapa menjadi favorit. Jaringan itu juga mengenal waktu bermain yang biasa dari 4.623 game. Semuanya ada di dalam program, tidak ada yang ditanyakan ke internet.
- **Urutan baru:** kemajuan terbanyak dulu, dihitung dalam persen dari target.
- **Pengaturanmu ikut pindah dengan sendirinya:** awal pertama mengubahnya menjadi rencana yang melakukan hal yang sama seperti sebelumnya. File lamanya tetap di sebelahnya sebagai `config.before-plans.json`. Setiap akun Steam punya dadunya sendiri.
- **Android dan iPhone:** balok yang sama terbuka dari halaman Waktu bermain di aplikasi.

## Sembunyikan game tertentu di setiap daftar (3.2.2)

- **Tak terlihat:** klik kanan sebuah game dan pilih “Sembunyikan game”. Game itu hilang dari daftar, dan selama beberapa detik satu klik mengembalikannya. Sebuah baris di bawah daftar mengatakan berapa game yang tersembunyi dan membuka halaman tempat kamu menyembunyikan atau menampilkan banyak sekaligus.
- **Terus berjalan:** game yang tersembunyi tetap idle dan tetap dihitung di total. Itulah bedanya dengan daftar pengecualian, yang menghentikan sebuah game tetapi tetap menampilkannya.
- **Pilihanmu:** sembunyikan hanya di beberapa tempat (waktu bermain dan pencapaian; statistik, laporan, dan alat; save game, tangkapan layar, dan Workshop; HP, suara, dan AI), tampilkan game tersembunyi selama berjalan, biarkan game tersembunyi sepenuhnya, atau keluarkan dari total. Setiap akun Steam punya game tersembunyinya sendiri.
- **Android dan iPhone:** ketuk sebuah game, lalu “Sembunyikan game”. Halaman *Daftar* menunjukkan berapa yang tersembunyi dan mengembalikan satu atau semuanya.

## Cara kerjanya

Untuk setiap game, program memulai sebuah proses pembantu kecil yang tidak terlihat. Pembantu itu mengatakan kepada Steam "aku game 12345" lewat pustaka milik Steam sendiri – Steam menampilkan game itu sebagai *berjalan* dan menghitung waktu bermain. Game yang sebenarnya tidak pernah dimulai, tidak ada yang diunduh, bahkan game-nya tidak harus terpasang.

Seperti jaket di kursi kafe: kursinya dianggap terisi, padahal tidak ada yang sedang makan.

## Game mana yang berjalan?

Antreannya berisi seluruh pustakamu – game yang dibeli, lisensi gratis, aplikasi/alat yang terpasang, dan AppID yang kamu tambahkan manual – **dikurangi**:

- game yang sudah mencapai **target waktu bermain**,
- game di **daftar pengecualian** (secara bawaan anti-cheat/multipemain),
- game yang mungkin masih bisa **dikembalikan dananya** (perlindungan pengembalian dana, lihat di bawah),
- game yang kamu lewati dengan klik kanan.

- **Tab di atas daftar waktu bermain:** *Semua*, *Tersisa*, *Selesai*, dan *Dilewati*, masing-masing dengan jumlah game-nya, sama seperti Pencapaian dan Free Packages.
- **Selalu langsung:** game yang mencapai targetnya pindah sendiri dari *Tersisa* ke *Selesai*. Urutan yang dipilih tetap, dan Waktu bermain serta Pencapaian masing-masing mengingat tabnya sendiri.

## Target dan batas

| Pengaturan | Arti |
|---|---|
| Target waktu bermain (`skip_above_hours`) | setiap game berjalan sampai punya jam sebanyak ini (ditambah ~6 menit cadangan), lalu berhenti. `0` = tanpa target |
| Jam per game (`hours_per_game`) | batas atas untuk satu putaran, `0` = tanpa batas |
| Game sekaligus (`max_parallel`) | 1–32, bawaan 30 |
| Urutan (`playtime_order`) | sisa jam paling sedikit dulu (bawaan), sisa paling banyak, nama A–Z / Z–A, acak |
| Mode target (`target_mode`) | `hours` = satu target tetap, `price` = per game sampai **harga per jam**-nya mencapai target (sejak 0.8.3) |

**Harga per jam (0.8.3):** game yang harganya 0,49 € berjalan sampai 0,49 € ÷ jam dibulatkan menjadi 0,00 € → 98 jam. Batas atas (`price_max_hours`) menjaga supaya game mahal tidak butuh ribuan jam. Sumber harga: harga Steam normal, harga saat ini, harga terendah sepanjang masa (IsThereAnyDeal, kunci gratis sendiri), atau hargamu sendiri (klik kanan › *Tetapkan harga sendiri*, atau impor CSV).

**Gabungan (1.0.8):** `target_mode` = `combo` meng-idle game yang punya harga sampai target harga per jam dan semua yang tanpa harga (game gratis, aplikasi, alat) sampai target waktu bermain tetap. Dengan target waktu bermain 0 hanya game dengan harga yang berjalan.

**Idle selama yang dibutuhkan orang untuk menamatkan game (1.6.4, `target_mode` = `beat`):** Setiap game berjalan sampai punya waktu yang dibutuhkan orang untuk menamatkannya: cerita, cerita dengan tambahan, atau 100 %. Persentase, jam tambahan, serta batas bawah dan atas menyesuaikannya. Dari IGDB, basis data game milik Twitch, dengan kunci gratismu sendiri, atau darimu: klik kanan sebuah game atau impor file CSV. Waktumu sendiri selalu menang. HowLongToBeat tidak membiarkan program membaca waktunya, jadi menu klik kanan hanya membuka pencariannya di browser.

**Perubahan langsung (1.0.8):** keempat jenis target (waktu bermain tetap, tanpa akhir dengan kedua nilai 0, harga per jam, gabungan) bisa diganti selama Waktu bermain berjalan; program bertanya dulu lalu hanya memulai ulang game berjalan yang sisa waktunya berubah.

## Tempat bersama (waktu bermain + pencapaian) (1.6.6)

Waktu bermain mengisi semua tempat. Kalau game dengan pencapaian baru menunggu, game waktu bermain dijeda sebanyak yang diperlukan, pencapaiannya dibuka, lalu tempatnya dikembalikan. Kedua mode harus berjalan.

- **Mati secara bawaan, semuanya bisa diatur:** jumlah tempat, game mana yang memberi tempat (secara bawaan yang paling jauh dari targetnya), mulai dari berapa game yang menunggu, perlindungan untuk game yang hampir selesai, seberapa cepat tempatnya kembali, dan batas tambahan untuk putaran buka pencapaian yang lambat. Beberapa game pencapaian sekaligus meminjam tempat sebanyak itu. Game yang dijeda berlanjut lebih dulu (`slot_share*` di `config.json`).
- Kalau game yang menunggu itu sendiri sedang di-idle, game itu memakai tempatnya sendiri.
- Semua 32 tempat terpakai: game yang kamu mulai sendiri tidak mencatat waktu bermain. Turunkan angkanya atau aktifkan jeda saat kamu bermain.

### Game yang tepat memberi tempat untuk Pencapaian (2.2.7)

- **Game yang hampir selesai tidak lagi menunggu:** selama Waktu bermain meminjamkan tempat ke Pencapaian, sekarang selalu game yang paling jauh dari targetnya yang dijeda. Setelah mulai ulang, misalnya karena pembaruan, game yang tinggal beberapa menit bisa menunggu sementara game yang masih punya banyak jam terus berjalan. Sekarang keduanya bertukar tempat, dan game yang dijeda lanjut lebih dulu begitu ada tempat kosong. Game yang kamu mulai manual mempertahankan tempatnya.
- **Bawaan untuk semua orang:** *Paling jauh dari targetnya* adalah bawaan untuk game yang memberi tempat, juga untuk pemasangan baru. Kalau kamu memilih game lain atau urutan lain di pengaturan, itu tetap seperti adanya dan tidak ada yang ditukar.

## Playlist dan hanya game berbayar (2.0.8)

Sebuah playlist memuat sampai 32 favorit. Satu tombol memulainya, dan semuanya berjalan sampai kamu menghentikannya. Steam menghitung paling banyak 32 game sekaligus.

- **Playlist:** masukkan sampai 32 game favorit ke dalam daftar bernama, tekan satu tombol, dan game-game itu berjalan sampai kamu menghentikannya. Daftar sebanyak yang kamu suka; klik kanan pada sebuah game menambahkannya ke salah satunya.
- **Hanya game berbayar:** Waktu bermain lalu hanya mengambil game yang punya harga, di Steam atau yang kamu masukkan. Game gratis, judul tanpa harga, dan game pinjaman dari keluarga tetap di luar.
- **Pilihanmu:** daripada berjalan sampai kamu menghentikannya, sebuah daftar juga bisa berjalan sampai jumlah jam tertentu per game. Urutan, jumlah game sekaligus, dan daftar pengecualian bisa diatur untuk setiap daftar. Kamu bisa berganti selama game berjalan.
- **Yang berjalan:** *Seluruh pustaka* / *Hanya game berbayar* / *Playlist* → *Edit playlist …* → *Mulai ini sekarang*
- **Berapa lama:**
  - sampai kamu menghentikannya
  - sampai setiap game punya X jam
  - X jam per game, lalu berhenti
  - target dari pengaturan
- **Jalankan juga game dari daftar pengecualian:** Hati-hati: daftar itu berisi game online dengan perlindungan dari cheat, seperti Counter-Strike 2. Game itu tetap di luar kecuali kamu menginginkan sebaliknya.

## Game gratis dan berbayar di-idle satu demi satu, dan kamu memilih daftar pertamanya (3.0.3)

- **Dua tabel, satu di atas yang lain:** di “Yang berjalan” sekarang ada “Game gratis dulu, lalu game berbayar” dan “Game berbayar dulu, lalu game gratis”. Setiap jenis punya tabelnya sendiri, keduanya tidak pernah dicampur. Yang bawah baru mulai saat yang atas selesai. Urutan yang kamu pilih, misalnya yang paling dekat ke target dulu, berlaku di dalam setiap tabel.
- **Hanya satu jenis:** “Hanya game gratis” adalah yang baru, di sebelah “Hanya game berbayar”.
- **Mainkan setiap game beberapa menit:** tidak ada game yang tetap “belum pernah dimainkan”. Masing-masing berjalan sampai punya 5 menit, lalu yang berikutnya mulai. Menitnya kamu atur sendiri (1 sampai 600) di Pengaturan → Waktu bermain, dan ini berfungsi untuk game gratis saja, game berbayar saja, atau satu jenis setelah yang lain.
- **Daftar yang langsung kamu inginkan:** Pengaturan → Umum → “Daftar pertama di sebuah tampilan” menentukan tab mana yang dipilih saat kamu beralih ke Waktu bermain, Pencapaian, atau Free Packages. Awalnya “Semua”, pilih “Tersisa” dan kamu tidak perlu mengeklik ke sana lagi. Setiap tampilan bisa berbeda, dan aplikasi HP mengikutinya.
- **Aturanmu sendiri:** pilih di mana tempat game tanpa harga dan game pinjaman dari keluarga, dan apakah tabel bawah boleh memakai tempat yang dibiarkan kosong oleh yang atas. Garis di antara kedua tabel bisa digeser.

## Main apa hari ini? (2.8.0)

Dadu memilih sesuatu dari pustakamu sendiri, supaya kamu sesekali bermain, bukan cuma idle. Kamu yang menentukan apa yang boleh keluar.

- **Dadu yang menentukan:** tombol baru di halaman Waktu bermain mengundi satu sampai enam game secara acak dan menampilkan gambar, jam sendiri, waktu tamat, dan ulasan. Dari sana kamu bermain atau memasang, membuka halaman toko, meng-idle game-nya, atau memasukkannya ke playlist. “Jangan lagi” menyingkirkan sebuah game selamanya.
- **Hanya bermain sungguhan yang dihitung:** waktu yang di-idle program ini dikurangkan. Jadi game dengan 100 jam idle yang tidak pernah kamu lihat tetap dihitung sebagai “tidak pernah sungguh dimainkan”.
- **Kamu yang mengakali dadunya:** game baru, yang sudah dimulai, atau yang terlupakan, sendirian atau bersama, genre, waktu tamat, ulasan, terpasang atau tidak. Di “Lanjutan” ada apa yang lebih sering muncul, berapa lama sebuah saran tidak diulang, dan syarat sendiri seperti di aturan koleksi.
- **Baik untuk diketahui:** waktu tamat butuh kunci IGDB gratismu sendiri. Game yang detailnya tidak ada hanya ikut kalau diminta. Hanya putaran idle yang dicatat program ini yang bisa dikurangkan, bukan dari alat lain.

## Mode penghancuran diri (2.6.6)

- **Seluruh pustaka sekaligus, sungguhan:** *Waktu bermain → Yang berjalan → Mode penghancuran diri*, atau tombol merah di halaman pertama aplikasi HP. Peringatan merah menyala menunjukkan berapa game untukmu, dan “Mulai” tetap terkunci setidaknya 120 detik, di PC dan di HP. PC mengukur waktunya sendiri.
- **Log yang selamat dari crash:** Setiap baris langsung masuk ke disk: setiap game yang mulai, ditambah memori, prosesor, dan handle setiap detik. Setelah crash, aplikasi menunjukkan berapa lama PC-mu bertahan, berapa game yang berjalan, dan mana yang terakhir.
- **Jaring pengamannya:** Sebelum mulai, aplikasi menyalin pengaturan, daftar, dan basis data. “Hentikan semuanya” selalu berfungsi, juga dari HP. Mode ini tidak pernah mulai atau berlanjut sendiri setelah crash, mulai ulang, atau pembaruan, dan tidak membuka pencapaian.
- Ini bukan simulasi. Waktu bermainmu mungkin tersimpan, tetapi PC bisa membeku atau crash dengan layar biru. Simpan semuanya dan tutup semua program lain SEBELUM kamu mulai. Steam diketahui menghitung 32 game sekaligus. Apakah lebih dari itu dihitung, belum terbukti. Game yang kamu kecualikan, pinjam, atau masih bisa kamu kembalikan dananya tetap di luar.

### Mode penghancuran diri: game terpasang sungguhan, dan tidak ada HP yang boleh memulainya (3.0.2)

- **Sekarang juga sungguhan:** di “Jenis penghancuran diri” kamu memilih apa yang dimulai: “Seluruh pustaka idle” (seperti sebelumnya), “Semua game terpasang, sungguhan”, atau “Keduanya: yang terpasang sungguhan, sisanya idle”. Game sungguhan terbuka dengan jendela, grafis, dan suara. Menghentikan akan menutupnya, kalau perlu dengan paksa: kemajuan yang tidak disimpan akan hilang.
- **Tidak ada HP yang boleh memulainya, bahkan HP admin pun tidak:** begitulah bawaannya. Bukannya peringatan merah, HP menampilkan halaman hijau: “Fiuh, kamu beruntung! Kamu tidak bisa memulai mode ini dari jauh. PC-mu tetap hidup.” Hanya PC yang bisa mengizinkannya, dengan “HP boleh memulai mode ini”. Menghentikan selalu berfungsi.
- **Kalau kamu mengizinkannya, keduanya memperingatkan:** peringatan merah di HP tetap seperti sebelumnya. PC juga menampilkannya, dengan nama HP-nya, penghitung waktu, dan tombol “Jinakkan”.
- "Sungguhan" artinya: Steam memulai game seolah kamu mengeklik Main. Program, alat, dan game yang masih butuh pembaruan tidak ikut, begitu juga semua yang ditahan oleh perlindungan. Game yang berjalan lewat launcher lain mungkin harus kamu tutup sendiri.

## Kamu memulai game ke-33 sendiri (1.9.9)

- **Kamu memulai game ke-33 sendiri:** Steam menghitung paling banyak 32 game sekaligus. Kalau idle memakai semuanya dan kamu memulai satu lagi, pemberitahuan Windows, aplikasi HP, dan log sekarang memberitahumu, karena game-mu sendiri mungkin tidak mendapat waktu bermain.
- **Beri tempat (opsional):** kalau kamu mau, game idle yang paling jauh dari targetnya menyingkir. Game itu mempertahankan jamnya dan lanjut begitu kamu menutup game-mu. Game mana yang pergi, mulai dari berapa game, seberapa cepat, dan seberapa sering kamu diberi tahu: semuanya bisa diatur.
- Steam menghitung paling banyak 32 game sekaligus, jadi game yang kamu mainkan mungkin tidak mendapat waktu bermain. Windows bisa menahan pesan selama game layar penuh berjalan; pesannya lalu ada di pusat pemberitahuan.
- “Jeda saat aku bermain game sendiri” aktif: semua game idle toh dijeda.

### Tetap 32 game saat kamu memulai satu sendiri (2.1.7)

- **Tempat dengan sendirinya:** kalau kamu memulai sebuah game selagi semua 32 tempat terisi, game idle yang paling jauh dari targetnya sekarang menyingkir sendiri, biasanya dalam beberapa detik. Game-mu dan game idle bersama-sama menjadi 32 lagi, dan daftarnya menunjukkannya. Saat kamu menutup game-mu, game idle itu lanjut dengan jamnya. Kalau “Jeda selama aku bermain game sendiri” aktif, semua game idle dijeda seperti sebelumnya.
- **Pengaturanmu ikut pindah:** sampai sekarang program hanya memberitahumu, kecuali kamu mengubahnya. Pada awal pertama setiap pemasangan dialihkan ke memberi tempat, satu kali. Kalau kamu lebih suka pemberitahuannya saja, pilih *Beri tahu saja* di pengaturan; pilihan itu lalu tetap berlaku.
- **Tidak ada 33 setelah pembaruan:** setelah mulai ulang karena pembaruan, Waktu bermain memberikan tempat sebuah game pencapaian yang masih berjalan ke game lain, jadi 33 berjalan untuk sementara. Game yang terus berjalan melewati pembaruan sekarang mempertahankan tempatnya.

## Game dari Steam Family (1.6.9)

- **Lihat game itu milik siapa:** game yang dipinjamkan Steam Family-mu kepadamu sekarang muncul di pustaka dengan pemiliknya. Sebuah tabel menunjukkan siapa memiliki, membagikan, dan meminjam berapa banyak, serta game-mu mana yang tidak bisa dimainkan keluarga dan kenapa.
- **Meng-idle game pinjaman mati secara bawaan:** game pinjaman yang berjalan menempati satu salinan di keluarga. Begitu diaktifkan, program membiarkan game yang dimainkan orang lain dalam 14 hari terakhir, kecuali ada salinan yang kosong. Jumlah hari, salinan, game sekaligus, dan anggota yang dilewati bisa diatur, dan pencapaian punya sakelarnya sendiri (`family_*` di `config.json`).
- **Perilaku yang berubah:** game pinjaman yang kamu pasang dulu ikut berjalan tanpa disadari. Sekarang game itu menunggu sampai kamu mengizinkannya. Memulai satu game secara manual selalu berfungsi.
- **Hanya membaca:** program tidak mengundang siapa pun, tidak mengeluarkan siapa pun, dan tidak menyetujui apa pun. Ini butuh login Steam, dan Steam tidak mengatakan siapa yang sedang bermain. Sejauh ini hanya diuji dengan jawaban tiruan, belum dengan keluarga sungguhan.
- Pencapaian dan waktu bermain dihitung untuk akunmu, bukan untuk pemiliknya. Jangan sentuh game multipemain dengan anti-cheat: larangan karena curang juga mengenai pemiliknya.
- Salinan ikut dihitung: kalau keluarga punya lebih banyak salinan daripada jumlah orang lain yang baru saja bermain, ada satu yang bebas dan game boleh berjalan.

## Selama berjalan

- Daftarnya menampilkan setiap game dengan *jam sekarang / target*, sisa waktu, dan status (berjalan, menunggu, selesai).
- **Penyegaran otomatis** (bawaan setiap 3 menit) memuat ulang pustaka, jadi game yang baru diklaim ikut otomatis.
- **Siaga:** saat semuanya selesai, program menunggu game baru, bukannya berakhir (`watch_for_new_games`).
- **Jeda selama kamu bermain** (0.7.2): kalau kamu sendiri memulai game sungguhan, idle dijeda dan lanjut sesudahnya.
- **Bermain di perangkat lain** (1.5.2): Idle dijeda saat sebuah game berjalan di Steam Deck, laptop, atau PC keduamu, dan lanjut dua menit setelah kamu menutupnya. Game yang di-idle program ini sendiri tidak pernah dihitung, meskipun Steam menampilkannya juga sebagai “sedang dimainkan”.
- **Klik kanan** sebuah game: mulai hanya yang ini, lewati, buka halaman toko, salin AppID, tetapkan harga sendiri.

## Kawat jebakan: pantau waktu bermain (1.9.4)

- **Menyadarinya sendiri:** setiap 10 menit aplikasi menanyakan jamnya sendiri ke Steam. Aplikasi bersuara saat dua jam tidak ada yang bertambah padahal game berjalan, saat ada game yang tertinggal, atau saat aplikasi dan Steam berselisih lebih dari 3 jam. Pemberitahuannya masuk ke log, PC, dan HP, dan kabar aman menyusul.
- **Hampir tanpa alarm palsu:** Steam sering melapor terlambat. Jadi hanya waktu berjalan sungguhan yang dihitung, sebuah alarm butuh beberapa pengecekan berturut-turut, jeda, PC yang tidur, atau jawaban Steam yang tidak datang memulai penantiannya dari awal, dan aplikasi belajar seberapa terlambat Steam biasanya.
- **Pilihanmu:** semua batas ada di pengaturan di bawah “Kawat jebakan”. Kunci Steam Web API diperlukan; game pinjaman dari Steam Family tidak bisa diperiksa.

### Kawat jebakan: berapa yang kurang, kenapa, dan cara memperbaikinya (2.8.6)

- **Tidak ada lagi “ada yang salah”:** kawat jebakan menyebut setiap game yang terdampak, dengan jam di aplikasi, jam di Steam, selisih di antaranya, dan sejak kapan Steam tidak lagi menghitung. Di bawahnya tertulis kemungkinan penyebabnya, misalnya gangguan internet beserta jamnya, di PC dan di HP.
- **Perbaiki dengan satu ketukan:** “Mulai ulang game” mengakhiri game, memulainya lagi, dan mengejar waktu yang kurang. Dengan “Perbaiki secara otomatis”, aplikasi melakukannya sendiri, paling banyak dua kali per game; setelah itu aplikasi mengatakan apa lagi yang membantu. Keduanya bisa dimatikan, dan halamannya menunjukkan apa yang diperbaiki dan apakah Steam menghitung lagi.
- **Alarm lebih awal:** pembaruan aplikasi tidak lagi memulai penantiannya dari awal. Untuk game yang sudah berakhir, 30 menit yang kurang sudah cukup untuk alarm, bukan tiga jam. Kedua batas ada di pengaturan.

## Internet terputus: terus berjalan, bandingkan sesudahnya (2.5.1)

- **Tetap tenang:** Saat internet terputus, aplikasi menyadarinya, bukannya mengeluh. Game dan pencapaian terus berjalan, hanya Free Packages yang menunggu. Sekali semenit (bisa diatur, 1–60) aplikasi melihat apakah internet sudah kembali.
- **Daftar cek sesudahnya:** Begitu PC online lagi, aplikasi membandingkan dengan Steam apakah waktu bermain dan pencapaian sampai, dan menyusulkan yang kurang. Aplikasi mengukur, bukan menjanjikan: Valve mendokumentasikan bahwa pencapaian dikirim belakangan, tetapi tidak mengatakan apa pun tentang waktu bermain.
- **Papan info di HP:** Saat kamu membuka aplikasi HP berikutnya, sebuah papan muncul di atasnya satu kali: berapa lama PC menghilang, apa yang terus berjalan, dan apa yang tiba. Sebuah pemberitahuan mengabarimu saat PC kembali dan bagaimana perbandingannya berakhir.
- **Alarm palsu hilang:** Selama gangguan, aplikasi mengira koneksi ujinya sendiri adalah game yang kamu mulai (“Spacewar”) dan memulai ulang game lain setiap menit.

### Centang gangguan internet, cari lagi nanti, dan lihat semua alamat IP (2.8.5)

- **Dicentang berarti hilang:** catatan tentang sebuah gangguan punya tombol “Tandai sudah dibaca”. Setelah itu catatannya hilang dari ringkasan, di PC dan di setiap HP. Sebelumnya catatan itu bertahan seharian penuh.
- **Riwayat gangguan:** PC mencatat kapan internet hilang, berapa lama, dan apakah semuanya sampai di Steam sesudahnya. PC dan HP menampilkannya di bawah “Internet dan alamat IP”, dengan jumlah, total waktu, dan yang terlama. Berapa lama riwayatnya disimpan, apakah gangguan singkat dihitung, dan apakah dicatat sama sekali terserah kamu (*Pengaturan → Cache*).
- **Perangkat mana punya IP mana:** halaman yang sama mencantumkan alamat PC dan HP-mu: jaringan rumah, jaringan seluler, VPN, dan alamat yang dilihat internet beserta negaranya. Satu ketukan menyalinnya. Alamat di internet berasal dari Cloudflare; itu bisa kamu matikan.

## Perlindungan

- **Perlindungan pengembalian dana** (0.6.3): game yang dibeli kurang dari 14 hari lalu **dan** dimainkan kurang dari 2 jam dibiarkan, jadi idle tidak pernah merenggut hak pengembalian danamu.
- **Daftar pengecualian:** game dengan anti-cheat tidak pernah dimulai.
- Steam mengizinkan 32 game sekaligus per akun; program tidak pernah melampauinya.

## Tidur PC (2.7.9)

PC tidak tertidur sendiri selama ada yang berjalan. Kalau semuanya selesai, PC bisa tidur kalau kamu mau.

- **Tidak ada lagi yang ketiduran:** selama waktu bermain, pencapaian, paket gratis, atau kartu trading berjalan, PC tidak tertidur sendiri. Layar tetap boleh mati, dan begitu pekerjaan berakhir PC boleh tidur seperti biasa. Dengan baterai, ini mati.
- **Penjualan juga dihitung (3.2.8):** selama inventarismu sedang dipasang di pasar, PC juga tidak tertidur atau mematikan dirinya.
- **Lalu lampu dimatikan, kalau diminta:** saat semuanya selesai, PC bisa tidur, hibernasi, atau mati. Mati secara bawaan (*Pengaturan → Tidur PC*), dan setelah satu kali fungsi ini mematikan dirinya lagi kecuali kamu menginginkannya setiap kali.
- **Tidak ada yang hilang:** pertama-tama tidak boleh ada yang menyentuh mouse dan keyboard selama 10 menit, lalu sebuah jendela di depan segalanya menghitung mundur dari 2 menit: batal, nanti, atau sekarang. Tidak ada program yang pernah dipaksa tutup; kalau ada yang belum disimpan, Windows bertanya dan PC tetap menyala.
- **Tahu diri:** fungsi ini menunggu selama kamu bermain, selama program lain membuat PC terjaga (film, unduhan), dan, kalau kamu mau, selama jam tertentu. Putaran yang kamu hentikan sendiri tidak dihitung sebagai selesai. “Hentikan semuanya” di HP juga membatalkannya.
- **Baik untuk diketahui:** menutup layar laptop atau memilih tidur sendiri selalu berfungsi. Di Linux, mematikan PC hanya berfungsi di GNOME dan KDE, karena desktop lain tidak bertanya dulu ke program yang terbuka; macOS tidak punya hibernasi.

## Tidak terlihat oleh teman (3.2.9)

- Saat game di-idle, Steam menampilkanmu offline kepada teman-temanmu. Sesudahnya status lamamu kembali. Ini tidak mengubah apa pun di profilmu: jam dan game yang baru dimainkan tetap terlihat di sana, sesuai pengaturan privasimu.
- **Tersembunyi sebelum game pertama dimulai:** statusmu berubah dulu, game-nya menyusul. Setelah game terakhir, status lamamu kembali, bahkan kalau di antaranya program crash atau ditutup.
- **Mati sampai kamu mengaktifkannya:** *Pengaturan → Tidak terlihat oleh teman*. Kamu memilih tak terlihat atau offline, status sesudahnya, untuk mode mana, dan di antara jam berapa. Status yang kamu ubah sendiri tetap ada.
- “Seperti sebelumnya” hanya berfungsi kalau Steam memberi tahu program statusmu. Kalau tidak, tidak ada yang disembunyikan dan log menyebutkannya. Status tetap selalu berfungsi.
- **Juga di Android dan iPhone:** halaman waktu bermain dan pencapaian menunjukkan apakah kamu tersembunyi, dan “Tampilkan aku sekarang” atau “Sembunyikan aku lagi” mengubahnya untuk putaran ini. Semua pengaturannya juga ada di HP.
- Kalau tidak, game pertama menunggu paling lama 12 detik dan tetap mulai meskipun Steam tidak ikut bermain. (*Mulai game hanya setelah aku tersembunyi*)

## Harga yang dibayar (3.3.0)

- Membaca riwayat pembelianmu sendiri dari Steam, jadi harga per jam dihitung dengan apa yang benar-benar kamu bayar. Ini butuh login web (sessionid dan steamLoginSecure). Program hanya membaca: tidak pernah membeli atau mengembalikan apa pun, dan daftarnya tetap di PC ini.
- **Harga per jam akhirnya menghitung dengan uangmu:** pilih “Yang benar-benar kubayar (riwayat pembelian)” sebagai sumber harga, dan target serta statistiknya memakai apa yang kamu bayar saat obral, bukan harga penuh. Kalau program tidak mengenali sebuah nama, kamu memberitahunya sekali itu game yang mana.
- Steam hanya menampilkan total keranjang. Program membaginya dan menandai harga seperti itu sebagai perkiraan (≈).
- **Pengembalian dana dalam pandangan:** Steam menerima kembali sebuah game dalam 14 hari dan dengan waktu bermain kurang dari 2 jam. Daftarnya menunjukkan hari terakhirnya, dan program memberitahumu sebelum lewat atau saat game seperti itu menjadi jauh lebih murah. Kamu sendiri yang memutuskan dan mengeklik di Steam.
- **Juga di Android dan iPhone:** halaman “Harga yang dibayar” di pustaka menampilkan jumlah, pembelian, dan tenggat, dengan pencarian dan filter. Hanya HP admin yang melihatnya kecuali kamu memilih lain di PC, dan HP tidak menyimpan apa pun.

## Berapa biaya listrik untuk idle (3.0.9)

- **Jumlah yang jelas, bukan perasaan:** halaman statistik di PC dan halaman *Waktu bermain* di HP menunjukkan berapa biaya idle hari ini, dalam 7 hari, bulan ini, tahun ini, dan totalnya. Jam yang sudah tercatat juga dihitung. Banyak game sekaligus tetap satu PC, jadi dayanya hanya dihitung sekali.
- **Sebuah perkiraan, dan ditandai begitu:** program tidak bisa mengukur pemakaian dayanya. Program mulai dengan nilai yang lazim (60 W, 0,373 € per kWh) dan mengatakannya sampai kamu memasukkan nilaimu sendiri. Kalau kamu mengubah sebuah nilai, masa lalunya dihitung ulang.
- **Kalau PC toh menyala:** maka hanya beberapa watt tambahan dari idle yang dihitung, selalu atau pada jam dan hari pilihanmu. Harga kedua untuk tarif malam juga bisa, dan 30 mata uang.

## Satu tombol menghentikan semuanya (1.9.7)

- **Hentikan semuanya:** mengakhiri semua pekerjaan yang berjalan dengan satu klik: game, pencapaian, Free Packages, kartu trading, pencarian, dan unduhan. Program tetap terbuka, dan awal otomatis beristirahat sampai kamu sendiri memulai sesuatu.
- **Hentikan semua & keluar:** mengakhiri semuanya dengan rapi, menyimpan, lalu menutup program sepenuhnya, dengan semua yang ada di latar belakang. Berbeda dengan X, tombol ini tidak pernah sekadar pindah ke samping jam.
- **Pilihanmu:** apa yang dihentikan, apakah bertanya dulu, berapa lama awal otomatis beristirahat, dan berapa waktu yang didapat game untuk menutup. Kedua tombol juga ada di menu ikon di samping jam.

## 🏆 Pemburu peringkat (1.9.5)

- **Total waktu bermain dengan hitung mundur langsung:** halaman statistik menjumlahkan jam seluruh pustakamu, offline, dan menghitung mundur sampai detik ke target berikutnya: 10.000, 20.000, 50.000 … atau satu setiap 2.000 jam, sesukamu. Hitung mundurnya hanya bergerak selama game berjalan.
- **Laju sebenarnya:** program mengukur berapa jam sehari yang benar-benar terkumpul, bukan menganggap 32 game sepanjang waktu. Kalau target waktu bermainmu tercapai sebelum target berikutnya, program mengatakannya. Sebuah gelar peringkat ikut serta, dari “Pendatang baru” sampai “Penguasa segala jam”.
- **Tempatmu di Steam Ladder (2.1.2):** dengan kunci Steam Ladder-mu sendiri kamu juga melihat peringkatmu di dunia, kawasan, dan negara, serta siapa yang kamu salip berikutnya dan kapan. Tanpa kunci, semua yang lain berfungsi sama saja. Kuncinya berasal dari akunmu di steamladder.com, disimpan terenkripsi, dan tidak pergi ke tempat lain. Program bertanya sendiri setiap 10 menit (bisa diatur, 3.0.0), lebih sering hanya dengan tombolnya, dan menautkan ke steamladder.com di sebelah angkanya.
- **Pemburu peringkat: setiap tempat berikutnya, juga jauh di bawah 100 besar (2.9.2):** Kemajuan setiap hari: aplikasi mengingat tempatmu di Steam Ladder setiap kali melihat. Di sebelah negara, kawasan, dan dunia kamu melihat berapa tempat yang kamu dapat sejak hari sebelumnya (atau seminggu, sebulan, pengecekan pertama sekali). Tempat-tempat berikutnya: sebuah tabel menunjukkan tempat tepat di atasmu, berapa jam yang dibutuhkan, dan kira-kira kapan kamu sampai di sana. Langkah, jumlah baris, dan perbandingannya bisa diatur, sampai ke setiap tempat satu per satu. Angka, bukan nama: Steam Ladder hanya memberi tahu aplikasi nama 100 terbaik. Jam untuk tempat-tempat di bawahnya awalnya diperkirakan dan setelah sekitar sehari mengikuti pendakianmu yang sebenarnya. Supaya tempatmu benar-benar bergerak, aplikasi meminta Steam Ladder membaca lagi profilmu sebelum melihat, paling banyak setiap 4 jam; ini bisa dimatikan.
- **Perayaan kecil saat total waktu bermainmu mencapai target, di PC dan di HP (3.0.7):** 20.000 jam hanya terjadi sekali: saat total waktu bermainmu mencapai target, PC dan aplikasi HP mengatakannya. Setiap target dirayakan tepat satu kali, juga setelah mulai ulang. Kalau kamu melewatinya sampai 7 hari sebelum pembaruan ini, perayaannya disusulkan. Tidak mengganggu: sebuah catatan kecil dengan tombol “Tampilkan gambar”, tidak lebih. Catatan itu menunggu selama kamu bermain sendiri, dan di malam hari sampai pagi. Gambar untuk dibagikan: jam-mu, hari-hari tanpa jeda, tanggal, dan jumlah game, melebar, persegi, atau tegak. Di PC kamu menyimpan atau menyalinnya, di HP kamu membagikannya. Gambarnya tetap di perangkatmu sampai kamu melakukannya. Semua target yang tercapai disimpan di Target yang tercapai. Targetmu: 20.000 jam baru permulaan. Di Pengaturan → Pemburu peringkat → Perayaan saat mencapai target kamu memasukkan sebanyak yang kamu suka, juga dengan nama, atau merayakan target dari hitung mundurnya. Konfeti, jam tenang, warna, dan apa yang ada di gambar juga bisa diatur.
- **Tanya Steam Ladder lagi dengan satu ketukan, di HP dan di PC (3.0.0):** Sebuah tombol tepat di dekat angkanya: “Tanya Steam Ladder lagi” ada di HP di Total jam dan di jendela PC di bawah tempat-tempatmu. HP menyerahkannya ke PC, kuncinya tetap di sana. Negara, kawasan, dan dunia sekaligus: setiap 10 menit PC memuat ketiganya. Kamu berganti di antaranya di tempat-tempat berikutnya, tanpa pertanyaan baru. Jam baru pada waktu tetap: pada pukul 0, 4, 8, 12, 16, dan 20 aplikasi meminta Steam Ladder membaca lagi profilmu. Kalau ditolak, aplikasi mencoba lagi setiap menit. Pertama kalinya menunggu waktu berikutnya dari jadwal ini. Kedua selang bisa diatur. Batasnya terlihat: di bawah kamu melihat berapa dari 1.000 permintaan per jam yang sudah dipakai aplikasi ini, dan mulai kapan Steam Ladder bisa membaca jam baru. Aplikasi menghitung permintaannya sendiri, karena Steam Ladder tidak memberitahukannya. Setelah “terlalu banyak permintaan” aplikasi berhenti sejenak selama satu jam.
- **Kalkulator kejar-kejaran untuk peringkat waktu bermain sebuah game (3.0.8):** Kapan kamu menyalip siapa: ketik jam pemain lain, beberapa sekaligus kalau kamu mau. Aplikasi menunjukkan berapa lama waktunya dan pada hari apa kamu di depan: kalau mereka berhenti, kalau mereka lanjut seperti sebelumnya, dan kalau mereka menjalankannya 24/7. Jam-mu sendiri sudah ada di sana. Tautan, bukan mengetik: tempelkan tautan ke profil Steam publik, lalu PC mengambil jam dan laju dua minggu terakhir dari Steam sendiri. Untuk jam yang diketik, aplikasi menghitung lajunya begitu kamu mengetiknya lagi sehari kemudian. Aplikasi juga mengatakan “tidak pernah”: sebuah game menghitung paling banyak 24 jam sehari, jadi siapa pun yang menjalankannya sepanjang waktu tidak bisa dikejar. Aplikasi juga memperingatkanmu kalau target waktu bermainmu akan menghentikan game-nya sebelum itu. Di mana menemukannya: klik kanan sebuah game di daftar waktu bermain → “Kejar di peringkat …”, atau tombol “Kalkulator kejar-kejaran” di halaman statistik. HP menampilkan hasilnya di halaman game itu. Aplikasi tidak membaca peringkat game satu per satu di steamladder.com; sebuah tautan membukanya.
- **Pemburu peringkat: tempat dan jam dalam satu daftar, dan kartu angka di atas (3.0.1):** Satu daftar, bukan dua: tempat berikutnya dan target dalam jam berada di satu daftar, diurutkan menurut jam. Setiap baris menampilkan tempat dan jam berdampingan. Untuk target seperti 20.000 jam kamu juga melihat ke tempat berapa target itu membawamu (≈ = perkiraan). Lebih mudah dibaca menyamping: setiap baris kedua diberi arsiran, dan baris di bawah mouse menonjol. Pengaturan → Pemburu peringkat → Beri arsiran pada daftar tempat dan target menawarkan baris, kolom, keduanya, atau tidak sama sekali. Ringkasan dulu: kartu berisi judul, total waktu bermain, nilai akun, dan pencapaian sekarang berada di atas pemburu peringkat. Ini bisa dimatikan (Tampilkan kartu angka di atas pemburu peringkat). Perkiraan yang lebih baik: pendakian yang cepat atau lambat tidak lagi mengacaukan tempat-tempat di dekat 100 besar, dan setiap baris memakai laju yang ditampilkan di atas daftar.

### Bandingkan hanya game berbayar, jam langsung di iPhone (2.4.9)

- **Dua total, satu di bawah yang lain:** Pemburu peringkat sekarang menampilkan tabel dengan seluruh pustakamu dan dengan game berbayar saja: jam, game, apa yang berjalan, laju, dan target berikutnya. Keduanya menghitung setiap detik.
- **Satu sakelar untuk semuanya:** Judul besar, hitung mundur, dan tabel target berganti antara *Semuanya* dan *Hanya game berbayar*. Apakah game yang tidak dijual lagi dihitung sebagai berbayar, itu terserah kamu.
- **(2.7.3) Tampilan baru untuk totalnya: “Dihitung Steam”.** Tampilan ini mengabaikan game yang masih dipelajari Steam, di PC dan di aplikasi HP, dengan hitung mundur dan target sendiri. Ketuk sebuah baris di HP untuk berganti.
- **(2.7.6) Total waktu bermain dengan sampai 20 angka desimal:** mulai dari yang keempat, waktunya dipecah menjadi jam, menit, detik, milidetik, dan seterusnya sampai atodetik. Menghitung langsung, di PC dan di aplikasi HP.
- **Jujur soal leluconnya:** Steam hanya menghitung menit, programlah yang melanjutkan hitungannya dari sana. Jamnya berhenti di nanodetik. Tiga tingkat di bawahnya murni pertunjukan, dan pengaturannya juga bilang begitu.
- **(2.8.4) Hitung mundur tanpa kotak:** waktu sampai target berikutnya sekarang ditulis seperti total waktu bermain, sebagai satu baris sederhana: 3 hari · 21 jam · 47 mnt · 49 dtk. Seluruh areanya jadi lebih ringkas.
- **(2.8.4) Dua target sekaligus:** di sebelah target berikutnya, hitung mundur kedua berjalan ke target yang jauh, 100.000 jam selama kamu tidak mengubahnya (*Pengaturan → Pemburu peringkat → Target kedua di sebelahnya, dalam jam*, 0 = mati). Di jendela yang sempit, keduanya berdiri atas-bawah.
- **(2.8.4) Totalnya dalam hari:** di bawah total waktu bermain kamu membaca “= total 730,4 hari”. Itu waktu yang sama setelah diubah, bukan untuk ditambahkan. Kalau mau, waktunya dipecah menjadi hari, jam, menit, dan detik, atau dimatikan (*Ubah total waktu bermain menjadi hari di bawahnya*).
- **Aplikasi iPhone:** Total jam menampilkan dua angka desimal dan menghitung langsung, dengan sakelar yang sama untuk game berbayar.

## Perkiraan waktu (ETA)

Program ini mempelajari seberapa cepat ia benar-benar bekerja dan kapan PC-mu biasanya menyala. Waktu selesainya adalah tanggal sungguhan. Arahkan mouse ke kartu ETA untuk melihat cara menghitungnya.

**ETA total (semua mode)** (1.0.7): bilah di atas Ringkasan menggabungkan Free Packages, Pencapaian, dan Waktu bermain. Ketiganya berjalan berdampingan, jadi totalnya adalah saat mode paling lambat – si *penghambat* – selesai, bukan jumlahnya. Game yang diklaim dibuka pencapaiannya dulu lalu di-idle; Pencapaian dan Waktu bermain berbagi 32 tempat dari Steam. Kalau tidak ada yang berjalan, bilah ini menampilkan pratinjau langkah Free Packages yang kamu centang.
