# Alat tambahan

Selain idle, program ini membawa kotak peralatan kecil. Sebagian besar ada di **⚙ Pengaturan** atau di tab **🎁 Free Packages**.

## 🃏 Kartu trading (0.7.1)
Meng-idle game yang masih punya kartu tersisa dan memeriksa halaman lencanamu setiap 20 menit (`cards_check_minutes`). Secara bawaan 4 game sekaligus (`cards_parallel`). Butuh login Free Packages.

1.6.1: **Kumpulkan kartu dengan urutanmu:** tujuh urutan (kartu paling sedikit, paling jarang dimainkan, acak …) dan pemanasan opsional yang lebih dulu menjalankan banyak game berdampingan sampai kartunya bisa keluar.

### Semua kartu trading tersisa dalam sekali sapu, dengan pemberitahuan saat sebuah kartu tiba (3.0.4)

- **Satu demi satu:** tombol “Kartu trading” di sebelah daftar waktu bermain mengerjakan semua game yang masih punya kartu. Game di bawah 3 jam dipanaskan bersama-sama dulu, lalu masing-masing berjalan sendirian sampai kartu terakhirnya, ditutup, dan yang berikutnya dimulai. Kalau beberapa game berjalan sekaligus, Steam hampir tidak memberi kartu.
- **Kamu melihat saat kartunya datang:** setiap game menunjukkan berapa kartu yang tersisa dan kira-kira kapan yang berikutnya datang. Sebuah daftar menyimpan apa yang sudah tiba, dengan nama dan waktu, dan HP-mu mendapat pemberitahuan: untuk setiap kartu, untuk setiap game yang selesai, hanya di akhir, atau tidak pernah. Aplikasi HP punya halaman untuk ini yang juga bisa memulai dan menghentikan sapuannya.
- **Waktu bermain dan pencapaian menunggu selama itu**, lalu lanjut sendiri, jadi keduanya tidak mengumpulkan jam selama itu. Kalau kamu tidak mau begitu, matikan “Jeda Waktu bermain dan Pencapaian selama itu”; kartunya lalu datang lebih lambat.
- **Angkamu sendiri tetap berlaku:** kalau sebelumnya kamu sudah mengubah jumlah game atau pemanasannya, “Angkaku sendiri” yang dipilih. Yang lain mendapat “Sekali sapu (disarankan)”, bukan empat game sekaligus.

### Penjaga kartu (3.3.1)

- Game baru sering membawa kartu trading, dan tak ada yang mengumpulkannya sampai seseorang menekan mulai. Penjaga kartu membaca halaman lencanamu setiap beberapa jam dan mulai mengumpulkan sendiri. Butuh login web (sessionid dan steamLoginSecure). Kalau kamu menghentikannya sendiri, game itu dibiarkan sampai ada kartu baru.
- **Mati sampai kamu menginginkannya:** pilih seberapa sering memeriksa, apakah mengumpulkan atau hanya memberitahumu, apakah semua kartu tersisa dihitung atau hanya yang baru, berapa yang harus menunggu, dan apakah waktu bermain yang sedang berjalan didahulukan.
- Kartu butuh lebih dari dua jam bermain, dan itu menghanguskan hak pengembalian dana. Dengan perlindungan ini, penjaga menunggu; memulai secara manual selalu mengambil semua game.
- **Juga di Android dan iPhone:** halaman kartu trading menunjukkan kapan PC terakhir memeriksa, kapan memeriksa lagi, dan kenapa menunggu. Semua pengaturannya juga ada di sana.

## 🛒 Inventaris & pasar (1.6.1)
- **Inventaris & pasar** (di sebelah kartu trading): semua item Steam-mu dengan penawaran termurah, apa yang kamu dapat setelah biaya Steam, nilai permatanya, dan apakah menjual atau permata yang lebih menguntungkan. Lencana menunjukkan kartu mana yang kurang dan berapa harganya. Penawaranmu sendiri dibandingkan dengan penawaran termurah.
- **Kartu yang kurang di bot pertukaran:** daftar lencana menunjukkan kartu yang kurang mana saja yang ada di stok bot SteamCardExchange. Buka sebuah set dan setiap kartu yang kurang menampilkan stok dan harganya dalam kredit. Ini hanya ditampilkan dan ditautkan, aplikasi tidak pernah mengirim tawaran pertukaran. Satu permintaan mencakup semua game dan disimpan selama 6 jam. Hanya berjalan kalau kamu memintanya, tanpa login atau data akun. Filter, batas, dan pencarian otomatis bisa diatur (`market_trade_*`). (1.9.1)
- **Menjual hanya setelah kamu setuju:** ini mati sampai kamu mengizinkannya. Lalu kamu melihat daftar yang tepat dengan harganya dan mengonfirmasinya, dan Steam bertanya sekali lagi di aplikasi HP-nya sendiri. Satu salinan dari setiap item dan semua kartu foil tetap disimpan, item mahal hanya ditawarkan satu per satu, ada batas harian, dan penjualan yang jawabannya hilang tidak pernah diulang.
- **Bisa diatur:** aturan harga, harga terendah, jeda, batas, dan lainnya (`market_*`, `cards_order`, `cards_warmup_*` di `config.json`). Diuji dengan data contoh, belum dengan penjualan sungguhan di Steam.

### Lebih banyak untuk kartu dan pasar (1.8.9)
- **Pesanan beli tertinggi:** inventaris menunjukkan berapa yang mau dibayar seseorang untuk sebuah item saat ini juga. *Jual ke pesanan beli* langsung menjual dengan harga itu, tetapi hanya mulai dari persentase penawaran termurah yang kamu tentukan (bawaan 70 %).
- **Harga baru untuk penawaranmu sendiri:** program menghitung harga baru menurut aturan hargamu dan menampilkan yang lama dan yang baru berdampingan. Hanya yang kamu konfirmasi yang diubah. Kamu menentukan seberapa jauh harga boleh turun, mulai dari umur berapa, dan mulai dari selisih berapa harganya disentuh.
- **Booster pack:** tab baru menunjukkan untuk game mana kamu bisa membuat pack, berapa permata biayanya, dan apakah itu menguntungkan. Buat dan buka pack langsung di sana, setelah pratinjau dan persetujuanmu. Karena keduanya tidak bisa dibatalkan, dua-duanya mati sampai kamu mengizinkannya.
- **Hanya diuji dengan data contoh:** belum ada satu pun yang dicoba di akun Steam sungguhan. Mulailah dengan satu item murah.
- **“Belum masuk” padahal kamu sudah masuk:** Steam mengeluarkan login tersendiri untuk halaman komunitasnya. Sekarang program mengambilnya sendiri lewat jendela login-nya; sebelumnya program mengirim login toko, yang ditolak Steam di sana. Pengumpulan kartu dan hitungan item obral gratis di pembantu acara punya penyebab yang sama. Kalau program belum punya jendela login yang tersimpan, masuklah sekali lagi.

### Inventaris sebagai halaman tersendiri (1.9.3)
- **Semua dalam satu daftar:** halaman baru *Inventaris* di jendela utama menampilkan semua inventaris Steam-mu bersama-sama: kartu, latar belakang, emotikon, booster pack, dan item game-gamemu. Masing-masing dengan nilainya setelah biaya Steam, sebagai daftar atau dijumlahkan per game, dengan filter untuk game, jenis, status, dan harga.
- **Bersihkan semuanya:** *Jual semua yang tampil* menawarkan apa pun yang disisakan filtermu. Sebelumnya kamu melihat setiap item, jumlahnya, dan apa yang kamu dapat setelah biaya; tanpa persetujuanmu tidak ada yang dijual. Tergantung akunnya, Steam lalu mau setiap penawaran dikonfirmasi di aplikasi HP-nya. Program memberitahumu soal itu, tetapi tidak bisa melakukannya untukmu.
- **Favorit tetap aman:** *Lindungi / lepaskan* menjaga sebuah item agar tidak dijual, dijadikan permata, atau dibuka. *Jangan pernah jual item dari game ini* melewati satu game penuh. Item di atas harga yang kamu tentukan (bawaan 2) hanya ditawarkan satu per satu.
- **Aturannya sendiri:** harga terendah, salinan yang disisakan, jenis, batas harian, jeda, kolom, dan klik dua kali diatur langsung di halamannya. Jendela pasar mempertahankan aturannya sendiri yang lebih hati-hati. Daftarnya bisa disimpan sebagai file CSV.
- **Hanya diuji dengan data contoh:** belum ada satu pun yang dicoba di akun Steam sungguhan. Mulailah dengan satu item murah.

### Riwayat harga seluruh pasar (2.4.4)
- **“Riwayat harga seluruh pasar” (mati secara bawaan):** Memuat berapa harga sekitar 460.000 item sejak masing-masing ada: item-mu sendiri dulu, pelan-pelan dan tanpa login-mu. Itu butuh kira-kira enam sampai tujuh minggu waktu berjalan dan sekitar setengah gigabita; program menghitung keduanya sebelum mulai. Pemuatan berlanjut setelah setiap mulai ulang, bisa dijeda, dan menunggu selama inventarismu atau daftar pasar sedang dimuat. Cakupan, urutan, rentang waktu, tempo, dan ukuran adalah opsi.
- **“Seberapa sering diperbarui”:** Item-mu sendiri (setiap hari) dan seluruh pasar (setiap 7 hari, dulu 30) sekarang masing-masing punya jarak waktunya, dari harian sampai tahunan atau hanya manual. Sebelum seluruh pasar dimuat setiap hari, program memperingatkanmu dengan angka: sekitar 14 GB unduhan sebulan.
- **Dimuat sekali, berlanjut cuma-cuma:** Setelah itu, setiap pembaruan daftar pasar menambahkan harga yang baru. Tampilan pasar punya kolom 30 hari, dan diagram terbuka tanpa bertanya lagi ke Steam.

### Tukar kartu trading berlebih dengan teman (2.6.5)
- **“Tukar kartu” di inventaris:** Aplikasi membandingkan kartu berlebihmu dengan inventaris publik teman-temanmu dan menampilkan pertukaran satu lawan satu, selalu game yang sama dan jenis yang sama. Kamu bisa menambahkan orang lain dengan tautan pertukaran mereka.
- **Hanya melihat:** Aplikasi tidak pernah mengirim, menerima, atau mengonfirmasi tawaran. Aplikasi menampilkan daftar yang tepat dan membuka halaman pertukaran Steam di browser-mu; kamu sendiri yang menyusun, mengirim, dan mengonfirmasi tawarannya. Pesan untuk obrolan siap disalin.
- **“Tukar kartu” di pengaturan:** Apa yang boleh didapat masing-masing, berapa salinan yang disisakan, kartu foil, lencana yang selesai, batas harga, game yang dilewati, dan jeda antara dua inventaris. Di jendela yang sempit, inventaris sekarang menampilkan daftar, bukan tab yang terpotong.

### Daftar pantauan dengan alarm harga untuk pasar Steam (2.6.1)
- **“Daftar pantauan” di inventaris:** Masukkan item dengan klik kanan, dari inventarismu atau dari seluruh pasar, atau lewat tautan halaman pasar. Untuk masing-masing kamu memilih harga keinginan terendah dan tertinggi, kenaikan atau penurunan dalam persen, rentang waktu, dan jarak pengecekannya sendiri.
- **Hanya memberitahumu:** Alarm tidak pernah membeli atau menjual apa pun dan bertanya ke Steam tanpa login-mu. Alarm berbunyi sekali, siap lagi kalau harganya sudah kembali, dan sampai di PC serta HP. Di jam tenang alarm menunggu sampai jamnya lewat.
- **“Alarm harga” di pengaturan:** Seberapa sering memeriksa, harga mana yang dihitung, berapa pengecekan berturut-turut yang dibutuhkan, pengingat, jam tenang, dan jeda antara dua pertanyaan. Saat beban berat, alarm melambat sendiri.

### Inventaris mengingat semuanya (2.3.8)
- **Isi dan harga tetap ada:** Halaman Inventaris langsung terbuka dengan apa yang terakhir diketahuinya, bahkan offline atau tanpa login. Harga lama menjadi abu-abu, bukan menghilang. Tidak ada yang pernah dijual dengan harga lama; Steam selalu ditanya lagi dulu.
- **“Riwayat harga”:** Klik kanan sebuah item untuk diagramnya dengan jumlah yang terjual, kolom tren 30 hari, dan ekspor sebagai CSV. “Nilai dari waktu ke waktu” menunjukkan berapa nilai inventarismu hari demi hari.
- **“Seluruh pasar” (mati secara bawaan):** Memasukkan sekitar 460.000 item dengan harga dan penawaran ke cache dan membuatnya bisa dicari. Program bertanya pelan-pelan dan tanpa login-mu, mengingat sampai di mana, dan bisa dijeda. Semua batasnya adalah opsi.

### Buku catatan untuk inventaris (2.4.0)
- **Setiap item punya riwayat (mati secara bawaan):** Begitu diaktifkan, setiap pembacaan inventaris mencatat dengan tanggal dan waktu apa yang baru, hilang, bertambah, berkurang, lebih mahal, atau lebih murah. Game yang inventarisnya tidak diberikan Steam tidak dianggap hilang. Waktu sebelum fitur ini diaktifkan tidak bisa disusulkan.
- **“Riwayat”:** Tampilan baru mencantumkan semua perubahan; “Apa yang ada pada suatu hari” menunjukkan apa yang kamu miliki pada hari mana pun dan berapa nilainya saat itu. Klik kanan sebuah item dan pilih “Jumlah dan harga dari waktu ke waktu” untuk diagram, daftar, dan ekspor CSV-nya.
- **Kamu yang memilih berapa lama:** 3, 7, 14, atau 30 hari, 3 atau 6 bulan, 1 tahun, semuanya, atau jumlah harimu sendiri; untuk semua item atau untuk satu saja. Waktu yang lebih pendek bertanya dulu sebelum entri lama dihapus. Inventaris bisa dibaca sendiri setiap 24 jam, jadi tidak ada hari yang terlewat.
- **Diagram** harga dan nilai sekarang juga menawarkan 3, 7, dan 14 hari serta 6 bulan.

### Jual seluruh inventaris dengan kecepatanmu sendiri (3.2.5)

- **Kamu yang mengatur kecepatannya:** sebelum penjualan dimulai, pratinjau menanyakan seberapa sering sebuah item ditawarkan: setiap 5, 10, 15, 30, atau 60 detik, atau angka berapa pun dari 2 detik sampai 1 jam (bawaan 10). Pratinjau langsung menunjukkan berapa lama semuanya dan kapan selesai.
- **Supaya Steam Guard bisa mengimbangi:** kalau kamu mau, ambil jeda lebih panjang setelah sejumlah item, tunggu selama terlalu banyak penawaran belum dikonfirmasi, dan pilih urutannya (seperti di daftar, termahal atau termurah dulu, game demi game). Mengonfirmasi tetap urusanmu, di aplikasi Steam.
- **Jeda kapan saja:** sebuah bilah menunjukkan apa yang sudah ditawarkan, kapan item berikutnya menyusul, dan berapa lama lagi. Kamu bisa menjeda, melanjutkan, berhenti, atau mengubah kecepatan di tengah jalan. Yang sudah ditawarkan tetap ditawarkan.
- **Android dan iPhone:** selama PC menjual, halaman utama menampilkan hal yang sama dengan jeda, berhenti, dan kecepatan. HP tidak pernah memulai penjualan dan tidak pernah mengonfirmasinya.

## 🧩 Beli kartu yang kurang (3.2.7)
Menghitung berapa lembar tiap kartu yang masih kamu butuhkan sampai level lencana pilihanmu, lalu membuka halaman Steam dengan jumlah yang tepat sudah terisi. Tombol di sana kamu tekan sendiri; program ini tidak pernah membeli apa pun.

- **Jumlah yang tepat untuk setiap kartu:** untuk lencana level 5 kamu butuh lima dari masing-masing. Dengan 5 dari 10 kartu kamu mendapat lima dari setiap kartu yang kurang dan empat dari setiap kartu yang sudah kamu punya. Salinan tambahan dan level yang sudah dimiliki lencanamu dikurangkan.
- **Satu set atau banyak sekaligus:** pilih set secara manual atau pakai sarannya, misalnya hanya set yang sudah kamu mulai, hanya game dengan jumlah jam tertentu, hanya sekian set, atau hanya sampai anggaran tertentu. Set dengan satu kartu yang sangat mahal bisa dilewati.
- Di Steam, periksa harganya lalu tekan tombol di sana. Steam memasang pesanan beli dan butuh saldo yang cukup di Dompet Steam-mu. Kartu yang kamu beli tidak bisa dijual atau ditukar selama seminggu. Pesanan beli yang masih terbuka tidak dihitung di sini.
- **Di mana menemukannya:** tombol “Beli kartu yang kurang” di inventaris, di antara alat gratis, dan di jendela *Inventaris, lencana, dan pasar*. “Ke keranjang di Steam” membuka halaman Steam dengan semuanya sudah terisi; kalau tidak muat di satu halaman, halaman-halamannya menyusul satu per satu.
- **Juga di Android dan iPhone:** “Beli kartu yang kurang” di statistik dan di halaman kartu trading. PC yang menghitung, HP membuka halaman Steam di browser-nya, dan di sana kamu harus sudah masuk.
- **Semuanya, bukan hanya sepuluh yang pertama:** PC kini membaca harga semua set yang cocok sedikit demi sedikit, baik ponsel terbuka maupun tidak. PC bertanya cukup pelan untuk Steam, jadi daftar yang panjang memerlukan beberapa jam. Setelah dimulai ulang, PC melanjutkan dari tempat terakhir. (3.9.8)
- **Harga lama tetap terlihat beserta tanggalnya:** dulu harga itu hilang setelah enam jam dan kembali menjadi “harga tidak diketahui”. Keranjang tetap tidak pernah diisi berdasarkan harga lama; PC bertanya lagi ke Steam terlebih dahulu. (3.9.8)
- **Kemajuannya terlihat:** PC dan ponsel menampilkan misalnya “120 dari 507” dan mengatakan mengapa suatu harga belum ada. (3.9.8)
- **Selesaikan dulu yang sudah dimulai:** daftar kini hanya menampilkan yang masih kurang untuk lencana berikutnya dari tiap set, jadi 22 kartu per set tinggal segenggam. Hitungan sampai level lencana yang dipilih hanya satu ketukan jauhnya. (4.0.1)
- **Urutkan sesuka Anda:** kartu kurang paling sedikit, termurah, paling sering dimainkan, atau menurut nama, sekarang juga di ponsel. (4.0.1)
- **Hasilnya:** halaman ini menyebutkan berapa lencana, dan kira-kira berapa uang, yang dibutuhkan level Steam berikutnya, serta berapa XP dari semua set terbuka bersama-sama. Set yang sudah lengkap dan kartu yang masih bisa jatuh gratis dihitung terpisah. (4.0.1)

## 🏅 Level Steam-mu dan cara termurah untuk naik (3.3.5)

- **Posisimu sekarang:** jendela “Level Steam” di tab Free Packages menampilkan level-mu, XP-mu, dan berapa yang kurang. Di sana juga tertulis dari mana XP-mu berasal dan apa yang diberikan level lebih tinggi: lebih banyak tempat di daftar teman, etalase baru setiap sepuluh level, dan booster pack lebih sering.
- **Cara termurah untuk naik:** pilih level berikutnya, kelipatan sepuluh berikutnya, atau level pilihanmu sendiri. Program memilih lencana yang kartu kurangnya paling murah, mendahulukan yang bisa kamu buat gratis dengan kartu yang sudah kamu punya, dan menjumlahkan harganya.
- **Aturanmu:** batas harga untuk satu level lencana dan satu untuk semuanya, setinggi apa sebuah lencana boleh naik, dengan atau tanpa kartu foil. Game yang masih memberimu kartu dilewati kecuali kamu mau menyertakannya.
- **Tidak ada yang dibeli sendiri:** halaman Steam sendiri terbuka dengan kartu yang kurang, dan kamu yang menekan tombolnya di sana. Sebelum pembelian berikutnya set itu dibaca lagi, jadi tidak ada yang dibeli dua kali.
- **Juga di Android dan iPhone:** halaman “Level Steam” di pustaka menampilkan level, target, dan daftarnya. HP yang boleh mengendalikan PC bisa menyuruhnya bertanya lagi ke Steam dan mencari set yang lebih murah. Di PC kamu memilih HP mana yang boleh melihatnya.
- Ini butuh kunci Steam Web API-mu dan profil publik, dan untuk cara dengan kartu juga login-mu di situs web Steam. Kalau kamu mau, program memeriksa secara teratur dan memberitahumu tentang setiap level baru; itu mati sampai kamu mengaktifkannya.
- **Tidak ada lagi daftar kosong tanpa sepatah kata (3.7.5):** jika jalan ke level berikutnya tidak menawarkan apa pun, aplikasi desktop dan aplikasi ponsel kini mengatakan alasannya dan apa yang membantu, misalnya karena lencanamu sudah selesai atau karena game masih memberi kartu gratis. Jika Steam merombak halamannya lagi, itu juga dikatakan.

## 🩺 Pemeriksaan Steam menyadari saat Steam mengubah sesuatu (3.3.7)

- **Yang dilakukannya:** Steam kadang merombak halamannya tanpa bilang apa-apa, lalu sebuah daftar di program ini tetap kosong. Jendela “Pemeriksaan Steam” di tab Free Packages menanyakan ke Steam 26 pertanyaan yang juga biasa diajukan program, dan untuk masing-masing menunjukkan apakah jawabannya sesuai harapan dan apa yang membutuhkannya.
- **Memberitahumu apa yang sebenarnya salah:** Apakah Steam mengubah sesuatu, login-mu habis masa berlakunya, kunci Web API-mu tidak diterima, profilmu privat, atau Steam sedang mati sebentar? Setiap baris punya penjelasan dengan kata-kata sederhana, dan apa yang bisa kamu lakukan.
- **Laporan untuk disalin:** satu tombol menyalin hasilnya sebagai teks, supaya perbaikan bisa dimulai di tempat yang tepat. Tidak ada kunci, nama akun, maupun isi jawabanmu di dalamnya.
- **Sendiri, kalau kamu mau:** program memeriksa secara teratur dan memberitahumu saat Steam menjawab berbeda, dan sekali lagi saat sudah berfungsi. Program baru bersuara kalau pengecekan kedua menemukan hal yang sama, jadi cegukan singkat tetap sunyi. Ini mati sampai kamu mengaktifkannya.
- **Juga di Android dan iPhone:** halaman “Pemeriksaan Steam” di pustaka menampilkan setiap baris, yang perlu diperhatikan di paling atas. HP yang boleh mengendalikan PC bisa memulai pengecekan. Di PC kamu memilih HP mana yang boleh melihatnya.
- Ini hanya membaca: tidak ada yang dibeli, dijual, atau diubah. Pertanyaan yang butuh kunci atau login-mu dilewati kalau tidak ada, dan kamu bisa membatalkan pilihan masing-masing.

## 💖 Wishlist dan alarm diskon (0.7.5)
*Wishlist …* di tab Free Packages: wishlist-mu dengan harga hari ini, diskon, dan kapan obralnya berakhir. **Alarm diskon** memeriksa setiap N jam (`wishlist_check_hours`) dan menulis satu baris log saat sebuah game mencapai diskon minimummu (`wishlist_min_discount`, bawaan 50 %) atau batas harga (`wishlist_max_price`). Setiap harga dilaporkan sekali.

### Harga keinginan untuk wishlist-mu (3.3.3)

- **Sebutkan hargamu:** setiap game di wishlist-mu bisa punya harganya sendiri, diskon minimum, atau “hanya pada harga terendahnya”. Kalau itu terpenuhi, kamu diberi tahu. Semua game lain mengikuti aturan umummu, dan game tertentu bisa dibisukan.
- **Benarkah murah?** Daftarnya menampilkan harga terendah di sebelah harga hari ini. Dengan kunci IsThereAnyDeal gratismu sendiri, itu adalah harga terendah yang pernah diminta Steam; tanpa kunci, program memakai harga yang pernah dilihatnya sendiri.
- **Diberitahukan sekali, dan tepat waktu:** pemberitahuan di PC, di HP, dan, kalau kamu mau, di Discord dan sejenisnya, setiap penawaran sekali. Kalau mau, kamu juga mendapat pengingat beberapa jam sebelum sebuah penawaran berakhir. Sampai sekarang hanya ada satu baris di log. Program tidak pernah membeli apa pun.
- **Juga di Android dan iPhone:** halaman “Wishlist dan alarm diskon” di pustaka menampilkan harga, harga terendah, dan kapan sebuah penawaran berakhir, dengan pencarian dan filter. HP yang boleh mengendalikan PC bisa mengatur harga keinginan di sana. Di PC kamu memilih HP mana yang melihat daftarnya, dan HP tidak menyimpan apa pun.

## 📅 Kalender rilis (2.8.1)
Menampilkan kapan game di wishlist Steam-mu rilis dan memberi tahu sebelum itu terjadi. Untuk beberapa game Steam menyebut hari yang tepat, untuk yang lain hanya bulan, kuartal, atau tahun; yang itu ada di bawah bulan, karena kalender tidak pernah mengarang hari. Tidak perlu masuk, tetapi wishlist harus publik atau kunci Web API dimasukkan.

- **Wishlist-mu sebagai kalender:** *Free Packages → Kalender rilis* menampilkan setiap game pada hari rilisnya, dengan gambarnya, bulan demi bulan atau sebagai daftar dengan hitung mundur. Satu klik membuka halaman toko.
- **Memberitahumu tepat waktu:** kamu mendapat pemberitahuan sehari sebelumnya, saat sebuah game rilis, saat tanggalnya diumumkan, dan saat tanggalnya dipindahkan. Di PC, di HP, dan, kalau kamu mau, di Discord dan sejenisnya. Game tertentu bisa dibisukan.
- **Tidak pernah mengarang hari:** kalau Steam hanya menyebut bulan, kuartal, atau tahun, game itu ditaruh di bawah bulannya, bukan pada hari karangan.
- **Bawa serta:** semua hari yang pasti bisa disimpan sebagai file kalender untuk Google Calendar, Outlook, atau HP. Tidak perlu login, tetapi wishlist-nya harus publik atau kunci Web API sudah dimasukkan.

## 📰 Berita game-gamemu (3.2.4)
Catatan patch dan berita dari pembuat game-gamemu, seperti yang diterbitkan Steam. Tidak perlu login dan tidak perlu kunci. Steam ditanya game demi game: sering untuk yang kamu mainkan, jarang untuk sisanya.

- **Satu daftar untuk semua game-mu:** tombol “Berita game-gamemu” di halaman *Statistik* menampilkan catatan patch dan pengumuman dari game yang kamu miliki, terbaru dulu. Hanya catatan patch, hanya yang belum dibaca, hanya game berbintang, atau sebuah pencarian. Kamu membaca teksnya langsung di aplikasi, dalam bahasamu kalau pembuatnya menerjemahkannya. Klik kanan pada game yang berjalan membuka beritanya sendiri.
- **Memberitahumu saat kamu mau:** beri bintang pada game favoritmu dan kamu mendapat pemberitahuan saat ada yang baru, di PC, di HP, dan, kalau kamu mau, di Discord dan sejenisnya. Beberapa kiriman dikumpulkan dalam satu pemberitahuan.
- **Tidak membebani Steam:** tanpa login dan tanpa kunci. Aplikasi bertanya game demi game, paling banyak 240 kali per jam: sering untuk yang kamu mainkan, jarang untuk sisanya. Dengan pustaka besar butuh satu atau dua hari sampai setiap game ditanya sekali. Seberapa sering dan untuk game mana bisa diatur.
- **Android dan iPhone:** daftar yang sama terbuka dari halaman *Pustaka* di aplikasi, dan setiap halaman game mengarah ke beritanya sendiri. Yang kamu baca di satu perangkat sudah terbaca di semuanya.

## 🔑 Tukarkan kunci (0.7.4)
Tempel banyak kunci Steam sekaligus; program menukarkannya satu per satu dan mematuhi batas Steam. Daftar hasil (`keys_redeemed.json`) hanya menyimpan kunci dalam bentuk **tersamar**.

## 💾 Save game (0.7.8)
Mencantumkan setiap game yang punya save Steam Cloud di PC ini. Cadangkan game yang dipilih atau semuanya sebagai ZIP, simpan N terbaru per game (`savegame_keep`), pulihkan cadangan mana pun. Sebelum setiap pemulihan, file yang sekarang dicadangkan dulu. Untuk memindahkan save ke PC lain: salin folder cadangan, pilih folder itu di sana, pulihkan.

**Lokasi save di luar Steam Cloud (1.3.9):** dengan basis data Ludusavi (manifest terbuka, diunduh saat dibutuhkan, disimpan di cache, diperbarui setiap minggu lewat ETag) jendela ini juga menemukan save di AppData, Documents, folder game, dan registry. Setiap lokasi disimpan secara portabel (`<winAppData>/…`), jadi pemulihan berfungsi di PC lain. Opsi: game mana, lokasi save/konfigurasi, sistem lain, Proton, registry, rem pengaman, folder game tambahan – tampilan dasar ditambah "Lanjutan". Lisensi: Ludusavi Manifest MIT, data PCGamingWiki CC BY-NC-SA 3.0.

**Editor save game (1.4.1):** *✏ Edit save game…* membuka file save dari game yang dipilih dan mengubah nilai satu per satu: JSON, INI/CFG, XML, plist, SQLite, Unity PlayerPrefs di registry, dan save yang dikemas gzip/zlib dalam formatnya sendiri, selebihnya sebagai hex (cari angka dan teks, tambal byte). Hanya nilai yang diubah yang ditulis, sisanya tetap byte demi byte. Sebelum setiap penyimpanan, file disalin ke `savegames/editor/<AppID>/` (*Urungkan* mengembalikannya); kalau game mengubah filenya sementara itu, tidak ada yang ditulis. Tutup dulu game-nya. 22 opsi (`save_editor_*`).

**Tab utama baru *💾 Save game* (1.4.7):** setiap game di pustakamu dalam satu daftar, dengan save yang ditemukan di PC ini di sebelahnya (folder Steam Cloud dan lokasi Ludusavi): sumber, file, ukuran, perubahan terakhir, dan cadangan yang sudah dibuat. Cari menurut nama atau AppID, tampilkan semua game, hanya yang punya save atau hanya yang tanpa save, dan urutkan menurut nama, perubahan terakhir, ukuran, atau AppID – apa pun yang sedang idle. *✏ Edit save game…*, *💾 Cadangkan sekarang*, *📂 Buka folder*, dan *Tampilkan lokasi* bekerja pada game yang dipilih; *📄 Buka file apa pun…* membuka save yang tidak ditemukan pencarian. Sebelumnya editor save game terkubur empat klik di bawah *Pengaturan → Ekstra → Save game*. *✏ Edit save game…* langsung membuka editor untuk game itu, *🗂 Save game …* membuka jendela cadangan dengan game yang sudah dipilih. Opsinya: mencari otomatis saat tab dibuka, juga mencantumkan save dari game yang tidak ada di pustaka, menampilkan cadangan, dan apa yang dilakukan klik dua kali (edit, tampilkan lokasi, buka folder, cadangkan). Disimpan di `config.json` (`savetab_*`).

**Save game dengan kata-kata sederhana, menu cheat, dan mod (1.5.7):**
- **Uang, bukan sandi rahasia:** uang, pengalaman, cookie, atau orb ditampilkan sebagai nilai biasa dengan tombol cepat (+1 juta, ×10, Maks) dan cheat siap pakai seperti “perbaiki semuanya” atau “semua keahlian”. Game pertama: Euro Truck Simulator 2, American Truck Simulator, Cookie Clicker, Geometry Dash, Buckshot Roulette, Farming Simulator 17.
- **🎮 Cheat & teks biasa:** tombol baru di tab Save game ini juga mencantumkan kode, perintah konsol, dan opsi peluncuran yang memang dimiliki game itu sendiri (GTA IV, Skyrim, Fallout 4, Half-Life 2 …, totalnya 20 game) dan menaruh save yang sudah tamat di tempatnya (Tomb Raider 2013, Just Cause 2).
- **Mod dari repositori GitHub-nya sendiri:** dipasang, diperbarui, dan dihapus dengan satu klik, yang pertama Buckshot Mod Menu. Setup hanya dimulai kalau checksum-nya cocok dengan yang dilaporkan GitHub.
- **Hanya offline:** game online dan game dengan anti-cheat tetap terkunci. Setiap save dicadangkan sebelum diubah dan dibaca lagi sesudahnya. Nilai-nilai truk sudah diperiksa dengan save sungguhan, tetapi belum di dalam game yang berjalan. Opsi: `cheats_*` di `config.json`, termasuk deskripsi game buatanmu sendiri.

**Save game dari game yang bukan dari Steam, save registry yang lebih aman (2.5.5):**
- **Game yang bukan dari Steam:** Tab *Save game* sekarang juga menemukan save dari game yang kamu tambahkan sendiri ke Steam dan dari game di folder yang kamu sebutkan. Program mencarinya di basis data Ludusavi (sekitar 2.700 game yang tidak ada di Steam, ditambah yang juga ada di tempat lain).
- **Game sendiri:** Untuk semua yang tidak dikenal daftar mana pun, masukkan nama dan pilih folder atau filenya. Mencadangkan dan memulihkan berfungsi seperti untuk game lain. Seluruh drive dan folder seperti Documents ditolak.
- **Save registry dipulihkan dengan aman:** Sebelum pemulihan, kunci registry yang ada sekarang juga dicadangkan, dan pertanyaannya mencantumkan kunci-kuncinya. Hanya kunci yang ditetapkan basis data untuk game ini yang ditulis; semua yang lain di cadangan tetap di luar. Kalau satu bagian dari cadangan rusak, tidak ada yang diubah sama sekali.
- **Tidak ada lagi nilai setengah-setengah:** Game Unity menyimpan beberapa angka dalam bentuk yang tidak biasa, yang dulu terpotong separuh di cadangan. Sekarang disimpan byte demi byte. Opsi baru: juga kunci untuk semua pengguna, pertahankan nilai yang lebih baru atau pulihkan persis, batas ukuran. Save registry dari game yang berjalan lewat Proton di Linux belum tercakup.

### Save game yang tercadang sendiri (3.3.4)

- **Main, berhenti, tersimpan:** saat kamu berhenti memainkan sebuah game, program menyalin save game-nya. Program membandingkannya dulu dengan cadangan terakhir, jadi tidak ada yang disalin dua kali kalau tidak ada yang berubah.
- **Beres-beres sendiri:** lima cadangan otomatis per game disimpan, atau sebanyak yang kamu mau. Kamu juga bisa mengatur umur dan batas ruang yang dipakainya. Yang terbaru selalu tetap ada, dan cadangan yang kamu buat manual tidak pernah dihapus olehnya.
- **Aturanmu:** semua game, hanya beberapa, atau semua kecuali beberapa. Kalau kamu mau, pencadangan juga berjalan saat sebuah game dimulai atau setiap beberapa menit selama kamu bermain. Tombol “Cadangkan yang berubah” melakukannya langsung untuk semua game. Kamu diberi tahu hanya kalau ada yang salah, setelah setiap cadangan, atau tidak pernah.
- **Juga di Android dan iPhone:** halaman “Save game” di pustaka menunjukkan game mana yang punya cadangan, dari kapan, dan seberapa besar. HP yang boleh mengendalikan PC bisa memulai pencadangan di sana. Tidak ada file yang pernah berpindah ke HP, dan cadangan hanya dikembalikan di PC.
- Ini bekerja selama program berjalan, untuk game yang kamu mulai lewat Steam. Di Mac, Steam tidak memberi tahu game mana yang berjalan, jadi di sana hanya tombolnya yang berfungsi. Ini mati sampai kamu mengaktifkannya di pengaturan.

## 💽 Ruang disk & pemasangan (0.7.6)
Setiap folder pustaka Steam dengan ruang kosongnya, setiap game terpasang menurut ukuran dan tanggal terakhir dimainkan, *Buka folder*, *Hapus pemasangan di Steam*. **Sisa** (cache shader, file Workshop, unduhan terbengkalai dari game yang sudah tidak ada) hanya masuk ke **recycle bin** – tidak pernah dihapus permanen, tidak pernah folder game.

### Game mana yang bisa pergi saat sebuah drive penuh (3.4.0)

- **Idle bukan bermain:** Steam menulis “terakhir dimainkan: hari ini” pada setiap game yang di-idle. Program mengurangi idle-nya sendiri dulu, jadi kamu melihat apa yang benar-benar tidak kamu sentuh selama bertahun-tahun.
- **Hanya sebanyak yang diperlukan:** kamu menentukan berapa GB yang harus kosong. Program menandai game secukupnya untuk itu, mendahulukan game besar yang sudah lama tidak kamu mainkan, dan sebelum itu menghitung apa yang lupa dihapus Steam.
- **Steam yang menghapus pemasangannya:** kamu yang memilih, Steam bertanya sekali lagi untuk setiap game. Daftarnya menunjukkan game mana yang punya cadangan save game, dan satu tombol membuat yang belum ada lebih dulu. Kamu bisa meng-idle game tanpa memasangnya.
- **Aturanmu:** peringatkan di bawah sekian GB atau sekian persen drive; sarankan dulu yang terbesar, yang paling lama tidak dimainkan, atau yang paling sedikit dimainkan; game yang baru dimainkan, baru dibeli, dan sering dimainkan tetap tinggal; game dan drive tertentu bisa dikecualikan selamanya.
- **Juga di Android dan iPhone:** halaman “Kosongkan ruang” di pustaka menampilkan setiap drive dan daftar yang sama. HP yang boleh mengendalikan PC bisa melindungi sebuah game. Tidak ada yang bisa dihapus pemasangannya dari HP.
- Daftarnya ada di jendela “Pemasangan dan ruang disk” di tab “Kosongkan ruang”. Pemberitahuan tentang drive yang hampir penuh mati sampai kamu mengaktifkannya, di bawah “Kosongkan ruang di drive yang penuh” di pengaturan. Hanya idle yang dicatat program ini yang bisa dikurangkan.

## 🗂 Rapikan koleksi (0.8.0, opsional)
Membuat koleksi Steam tambahan menurut aturan yang kamu centang: genre, kelompok waktu bermain, terpasang, lisensi gratis, pencapaian 100 %. **Secara bawaan tidak terjadi apa-apa.** Koleksimu sendiri tidak pernah disentuh – program hanya menulis koleksi dengan awalan namanya sendiri (`SIA · `). Steam harus tertutup; cadangan dibuat dulu, *Pulihkan cadangan* membatalkannya.

### Koleksi yang terisi sendiri menurut aturan (1.5.3)
- **“Semua demo”, “semua dengan pencapaian 100 %”, “semua yang nilainya 90 % atau lebih”:** di *🏷 Rapikan koleksi* setiap aturan menjaga satu koleksi Steam tetap terisi – atau satu per genre, tag utama, nilai, jenis, tahun rilis, atau pengembang.
- **Templat dan editor aturan:** 16 aturan siap pakai di bawah *Dari templat*, atau buatanmu sendiri dari 28 syarat (jenis, genre, tag, nilai, pencapaian, waktu bermain, harga, Steam Deck, koleksi sendiri …), digabung dengan “semua” atau “setidaknya satu”. Ukuran terkecil, “hanya 20 terbaik”, dan pengecualian ada di bawah *Lanjutan*; jumlah game yang cocok ditampilkan langsung.
- **Tidak ada apa-apa tanpa pratinjau dan cadangan:** pratinjau menyebutkan setiap game yang masuk (＋) atau keluar (−), hanya koleksi yang berubah yang ditulis, dan cadangannya dibandingkan dulu dengan aslinya. Selama data toko masih kurang, penulisan dikunci. Koleksimu sendiri tidak pernah disentuh.
- **Di aturan koleksi (1.9.0):** waktu tamat, bagian yang sudah kamu mainkan, hari sejak terakhir dimainkan, dan ProtonDB adalah syarat baru, jadi “terverifikasi Steam Deck dan di bawah 10 jam” adalah satu aturan. Templat baru antara lain *Dikuasai* (pencapaian 100 % dan dimainkan lebih lama dari waktu tamat) dan *Ditinggalkan* (dimulai, tidak selesai, dan tidak disentuh berbulan-bulan). ProtonDB ditanya satu game setiap kali dan hanya untuk game yang lolos semua syarat lain. Jawabannya disimpan. Selama sebuah nilai masih kurang, penulisan koleksi tetap terkunci, jadi tidak ada game yang terlempar keluar karena kekeliruan. Waktu tamat berasal dari IGDB dengan kunci gratismu sendiri atau dari waktu yang kamu ketik.

## 🧹 Sisa-sisa Steam
Menghapus folder `shadercache` yang kosong dan kunci registry yatim dari game yang sudah dihapus (aktif secara bawaan, `cleanup_steam_leftovers`). Tombol *Bersihkan sisa Steam sekarang* dan *Mulai ulang Steam*.

## 👥 Akun Steam (1.5.9)
- **Satu klik, bukan masuk ulang:** *Pengaturan → Akun Steam* mencantumkan akun yang sudah diingat Steam di PC ini. Program menghentikan yang sedang berjalan, menutup Steam, mengatur akun yang lain, dan memulai Steam lagi. Kata sandi tidak pernah dibaca, diminta, atau disimpan.
- **Setiap akun menyimpan miliknya sendiri:** game yang selesai, riwayat Free Packages, pengaturan waktu bermain dan pencapaian, pengecualian, kunci Web API, dan login toko milik satu akun dan kembali saat kamu kembali. Kamu memilih apa yang dipisahkan. Kalau satu program berganti, yang lain ikut.
- **Tidak ada yang hilang:** kedua pengaturan Steam dicadangkan sebelum setiap pergantian dan dikembalikan kalau ada yang gagal, pergantian yang terputus oleh crash diselesaikan pada awal berikutnya, dan sesudahnya program memeriksa siapa yang benar-benar masuk.
- **Setelah berganti** secara bawaan tidak ada yang dimulai; kalau kamu mau, yang tadi berjalan atau yang terakhir berjalan di akun itu. Di bawah *Lanjutan*: waktu tunggu, jumlah cadangan, mode offline, mulai Steam diperkecil, tampilkan nama login (`account_*` di `config.json`).
- Tambah akun: di Steam pilih “Ganti akun” (bukan “Keluar”), masuk sekali, lalu centang “Ingat saya”.

## 🎪 Event Steam (1.6.2)
- **Apa yang sedang berlangsung dan apa yang masih terbuka:** *Pengaturan → Event Steam* menampilkan obral Steam yang sedang berjalan, berapa item gratisnya yang sudah kamu punya, apa yang dilakukan hari ini, serta tanggal obral, festival, dan Next Fest berikutnya.
- **Pengingat dulu:** secara bawaan program hanya memberitahumu, di PC ini dan di HP, dan setiap pemberitahuan datang sekali. Kalau kamu mengizinkannya, program menelusuri antrean penemuanmu setiap hari, tetapi hanya selama obral memberi sesuatu untuk itu dan dengan jeda setelah setiap game. Program juga mengambil stiker gratis hari itu kalau obralnya punya.
- **Tidak pernah uang, poin, atau suara:** tidak ada yang dibeli, tidak ada poin yang dipakai, dan suara di Steam Awards tetap milikmu. Game dari antrean sesudahnya dianggap sudah dilihat. Kalau Steam mengubah sesuatu, program mengatakannya dan berhenti, bukan menebak-nebak.
- **Banyak opsi** di bawah *Lanjutan*: antrean mana, berapa per hari, jeda, jam berapa, pemberitahuan mana, berapa hari sebelumnya (`event_*` di `config.json`). Kedua program berbagi kemajuan, jadi tidak ada yang dilakukan dua kali. Diperiksa dengan Steam simulasi; langkah yang butuh login belum pernah berjalan di akun sungguhan.
- HP butuh aplikasi versi 1.6.2 dan menampilkan pemberitahuan dalam bahasa program PC. Pembantunya berjalan di jendela kedua program, bukan di mode server.

## 📸 Screenshot dan file Workshop dalam satu jendela (1.6.3)
- **Setiap tangkapan layar di PC ini:** diurutkan menurut game, dengan pratinjau, pencarian, filter, dan ukuran. Nama game berasal dari PC-mu, jadi ini juga berfungsi offline.
- **Menghapus dengan jaring pengaman:** Steam harus tertutup, program bertanya dulu, dan setiap gambar masuk ke ZIP cadangan. Satu klik mengembalikan semuanya, termasuk entrinya di daftar Steam.
- **Ekspor dan tambah:** simpan gambar sebagai ZIP atau folder dengan nama yang mudah dibaca, atau masukkan gambar PNG dan JPG milikmu sendiri ke daftar screenshot Steam. Program tidak mengunggah atau menerbitkan apa pun, itu kamu lakukan sendiri di Steam.
- **Workshop:** setiap item yang diunduh dengan nama, ukuran, dan status: terbaru, versi lebih baru menunggu, hilang, dihapus dari Workshop. Sisa dari game yang tidak terpasang lagi masuk ke recycle bin setelah bertanya.
- **Opsi:** `shots_*` dan `workshop_*` di `config.json`. Sejauh ini hanya diuji dengan folder Steam karangan, belum dengan yang asli.

### Tangkapan layar tersalin sendiri ke foldermu (3.3.8)

- **Tekan F12, lanjut main, temukan lagi:** Steam menyembunyikan tangkapan layar di folder yang namanya berupa angka. Saat kamu berhenti bermain, program menaruh salinan setiap yang baru ke foldermu, dengan nama yang mudah dibaca seperti “Half-Life 2 2026-12-28 21-04-10.jpg” dan satu folder per game.
- **Sekalian cadangan di cloud-mu:** pilih folder yang disinkronkan Proton Drive, OneDrive, atau layanan lain, dan gambarnya juga sampai di sana. Program sendiri tidak mengunggah apa pun.
- **Aslinya tetap seperti semula:** folder Steam hanya dibaca, dan di foldermu tidak ada yang pernah dihapus atau diganti. Gambar yang sudah ada di sana tidak disalin dua kali, dan salinan yang kamu buang tidak kembali.
- **Aturanmu:** semua game, hanya beberapa, atau semua kecuali beberapa; diurutkan menurut game, tahun, atau bulan; juga gambar yang sudah kamu punya, atau hanya yang baru. Program menyisakan ruang di drive, 1000 MB kecuali kamu memilih lain, dan baru bersuara kalau ada yang salah.
- **Juga di Android dan iPhone:** halaman “Tangkapan layar” di pustaka menunjukkan berapa gambar yang dimiliki setiap game dan berapa yang punya salinan. HP yang boleh mengendalikan PC bisa menyuruh yang baru disalin. Pratinjau kecil di HP mati sampai kamu mengizinkannya di PC, karena tangkapan layar bisa menampilkan obrolan atau nama.
- Ini bekerja selama program berjalan dan mati sampai kamu mengaktifkannya, di bawah “Salin tangkapan layar secara otomatis” di pengaturan atau di jendela “Screenshot & Workshop”. Gambar dari game tersembunyi dilewati kecuali kamu menginginkannya.

## 🖼️ Gambar seluruh toko Steam sejak awal (1.7.4)
- **Seluruh toko di disk-mu:** sebuah opsi di Pengaturan memuat gambar semua halaman toko Steam ke dalam satu file. Pencarian toko dan Free Packages lalu langsung menampilkan gambarnya, bahkan tanpa internet. Mati secara bawaan.
- **Kamu tahu ukurannya sebelum mulai:** program memuat beberapa gambar sungguhan dan memberitahumu berapa ruang dan waktu yang dibutuhkan sisanya. Diukur pada Desember 2026 untuk seluruh toko: sekitar 12 GB dalam ukuran normal, 3 GB kecil, 25 GB besar, beberapa jam di latar belakang.
- **Pilihanmu:** seluruh toko, hanya pustakamu, atau hanya wishlist-mu; game, DLC, demo, dan lainnya; ukuran gambar, folder, batas dalam GB, kecepatan, dan jam berapa (`spic_*`). Pemuatan dijeda selama kamu bermain sendiri.
- **Berhenti dan lanjut:** jeda kapan saja, setelah mulai ulang pemuatan dilanjutkan dari tempat berhentinya. Kedua program berbagi file dan tidak pernah memuat gambar yang sama dua kali. Menghapus selalu bertanya dulu.
- **Lebih banyak memori untuk gambar:** 256 MB, bukan 64, sampai 8 GB (`qt_pic_memory_mb`).

## 🗃️ Kilas balik tahunan (1.9.8)
- **Berkas karyawan PC-mu:** tombol *Kilas balik tahunan* di halaman statistik membuka berkas dengan lima halaman: Kartu absen, Giliran, Tugas, Penghargaan, Referensi. Setiap halaman bisa disimpan sebagai gambar.
- **Hanya yang terbukti:** yang dihitung adalah putaran yang tercatat dan waktu pembukaan dari Steam, tidak ada yang ditaksir, dan tertulis sejak hari apa datanya ada. Pada awal pertama, putaran lama dibaca dari log program sendiri. Kalau ada beberapa akun Steam, itu dilewati, karena log tidak mengatakan putaran siapa itu.
- **Kedua program mencatatnya:** game mana yang berjalan kapan, dan kapan sebuah paket gratis diklaim, sekarang disimpan selamanya dalam satu file kecil per tahun di folder data (`play_history_2026.json`). File itu tetap di komputermu.
- **Enam opsi:** misalnya jumlah game di daftar, menyembunyikan nama game, atau kalimat biasa alih-alih kedipan mata.

**Steam Replay (2.6.8)**

- **Halaman keenam, “Steam Replay”:** Kilas balik tahunan sekarang juga menampilkan apa yang dihitung Steam sendiri: jam, game, pencapaian, hari berturut-turut, jam per bulan, dan game yang paling banyak dimainkan, di sebelah apa yang dicatat aplikasi.
- **Tidak ada yang ditaksir:** Steam menghitung dari 1 Januari sampai 14 Desember di semua perangkatmu, aplikasi hanya yang dimulainya di PC ini. Halamannya mengatakan itu. Kalau Steam tidak memberi angka, halaman memberitahumu alasannya, dan sebuah tombol membuka Replay di halaman Steam sendiri.
- **Catatan jujur:** Pembacaannya diuji dengan Replay publik sungguhan. Replay privat butuh login Steam atau kunci Web API-mu; itu sejauh ini hanya diuji dengan Steam simulasi.

## 🏆 Lemari piala dengan pencapaian terlangkamu (3.4.3)

- **Yang paling langka dulu:** Steam hanya menunjukkan selangka apa sebuah pencapaian game demi game. “Lemari piala” menaruh pencapaian terbuka dari seluruh pustakamu dalam satu daftar, dengan persentase pemain yang punya masing-masing.
- **Poin:** makin langka, makin banyak: 1 poin untuk yang dimiliki semua orang, 100 poin di 1 %, 1000 poin di 0,1 % ke bawah. Kamu juga melihat berapa yang kamu punya sampai 1 %, 5 %, 10 %, 25 %, dan 100 %.
- **Tiga daftar:** pencapaian, game dengan poinnya dan yang terlangka, serta yang baru ditambahkan. Kamu bisa mencari di dalamnya dan menyimpannya sebagai tabel CSV.
- **Tanpa bantuan program ini, kalau kamu mau:** sakelar “Hanya game tanpa bantuan program ini” melewati setiap game tempat mode pencapaian pernah berjalan. Yang tersisa benar-benar hasil keringatmu.
- **Pemberitahuan untuk yang langka, kalau kamu mau:** kamu memilih mulai dari berapa persen, dan apakah untuk semua game atau hanya yang tanpa bantuan. Ini mati sampai kamu mengaktifkannya.
- **Juga di Android dan iPhone:** halaman “Lemari piala” di pustaka menampilkan daftar yang sama dan sakelarnya. HP tidak menyimpan apa pun dari situ.
- Kamu membukanya dengan tombol “Lemari piala” di halaman “Statistik”. Ini butuh kunci Web API-mu, dan “Detail game” harus publik di Steam. Pustaka besar ditanyakan sedikit demi sedikit dengan jeda; setelah itu hanya game dengan pencapaian baru. Game tertentu dan yang punya ribuan pencapaian bisa dilewati.

## 📚 Kurangi tumpukan memalukanmu (3.4.4)

- **Apa yang masih menunggu:** “Tumpukan memalukan” menyortir seluruh pustakamu ke dalam kelompok ini: Belum disentuh, Sedang dimainkan, Telantar, Selesai, Dikuasai, Menyerah, Tidak pernah tamat.
- **Hanya yang benar-benar kamu mainkan yang dihitung:** idle dikurangkan, dan pencapaian yang dibuka program ini tidak dihitung. Game dengan 100 % yang tidak pernah dimainkan siapa pun tetap di tumpukan.
- **Apa yang ditamatkan berikutnya:** game-game dalam urutan pilihanmu, masing-masing dengan sisa waktunya. Kamu juga melihat berapa jam yang dibutuhkan seluruh tumpukan dan kapan habis dengan tempomu sendiri.
- **Kata-katamu yang berlaku:** kamu bisa mengatur status dan waktu tamat sebuah game secara manual, melewati game tertentu, dan menyimpan daftarnya sebagai tabel CSV.
- **Pemberitahuan hanya kalau kamu mau:** saat kamu menamatkan sebuah game, dan sekali seminggu atau sebulan tentang kabar tumpukannya. Keduanya mati sampai kamu mengaktifkannya.
- **Juga di Android dan iPhone:** halaman “Tumpukan memalukan” di pustaka menampilkan daftar yang sama. HP yang boleh mengendalikan juga bisa mengatur status sebuah game. HP tidak menyimpan apa pun dari situ.
- Kamu membukanya dengan tombol “Tumpukan memalukan” di halaman “Statistik”. Untuk ini tidak ada yang ditanyakan ke Steam. Waktu tamat berasal dari IGDB dengan kunci gratismu sendiri, atau darimu; tanpa itu pun daftarnya tetap menunjukkan apa yang tidak pernah kamu sentuh.

## 📥 Unduhan Steam dalam sekali pandang (3.4.6)

- **Apa yang sedang dimuat, apa yang menunggu, dan kenapa:** “Unduhan Steam” menampilkan setiap game yang belum terbaru dengan sejauh mana kemajuannya, kecepatannya, dan sisa waktunya, serta menyimpan daftar yang sudah selesai.
- **Idle tidak lagi menghalangi pembaruanmu:** kecuali kamu mengizinkannya di Steam, Steam tidak mengunduh selama sebuah game berjalan, dan bagi Steam game yang idle adalah game yang berjalan. Dengan “Idle memberi jalan untuk unduhan”, waktu bermain, pencapaian, dan kartu trading dijeda sampai semuanya terunduh, lalu lanjut sendiri. Ini mati sampai kamu mengaktifkannya; tombol “Beri jalan sekarang” melakukannya sekali.
- **PC tetap terjaga untuk itu:** PC tidak tidur sebelum Steam selesai. Apa yang terjadi sesudahnya terserah kamu di bawah “Tidur PC”; kalau kamu mau, unduhan saja juga bisa mematikannya.
- **Pemberitahuan hanya kalau kamu mau:** untuk setiap game yang selesai atau sekali saat semuanya ada, dan saat Steam menahan sebuah unduhan.
- **Juga di Android dan iPhone:** halaman “Unduhan Steam” di pustaka menampilkan hal yang sama. HP yang boleh mengendalikan bisa menyuruh idle memberi jalan atau lanjut. HP tidak menyimpan apa pun dari situ.
- Kamu membukanya dengan tombol “Unduhan Steam” di halaman “Statistik”. File Steam hanya dibaca, pengaturannya tidak pernah diubah, dan untuk ini tidak ada yang ditanyakan ke Steam secara online. Seberapa dekat tampilannya mengikuti tergantung seberapa sering Steam menulis file-file itu.

## 🪦 Lihat game-mu yang mana yang tidak bisa dibeli lagi (3.4.7)

- **Apa yang hilang dari toko:** “Tidak dijual lagi” mencantumkan game di pustakamu yang tidak lagi dijual Steam, dalam tiga kelompok: Tidak dijual lagi, Halaman toko hilang, Tidak di negaramu. Game-nya tetap milikmu dan tetap bisa kamu mainkan.
- **Sejak kapan:** Steam tidak mengatakan kapan sebuah game hilang. Jadi program memeriksanya sendiri sekali sehari dan mencatat harinya. Untuk semua yang sudah hilang sebelum pengecekan pertama, daftarnya menulis “sebelum” hari itu.
- **Tanpa alarm palsu:** sebuah game baru dihitung kalau masih hilang pada pengecekan kedua 12 jam kemudian. Kalau toko mengaku sebagian besar game-mu hilang sekaligus, tidak ada yang dicatat.
- **Pemberitahuan hanya kalau kamu mau:** saat sebuah game hilang, atau juga saat ada yang kembali. Wishlist-mu juga bisa dipantau, karena yang hilang di sana tidak bisa dibeli lagi dari Steam. Keduanya mati sampai kamu mengaktifkannya.
- **Juga di Android dan iPhone:** halaman “Tidak dijual lagi” di pustaka menampilkan daftar yang sama. HP tidak menyimpan apa pun dari situ.
- Kamu membukanya dengan tombol “Tidak dijual lagi” di halaman “Statistik”. Ini butuh satu pertanyaan ke Steam untuk setiap 200 game, tanpa kunci atau login. Demo, versi uji, dan alat dilewati kecuali kamu mau melihatnya. Daftarnya bisa disimpan sebagai tabel CSV.

## 🧩 Lihat DLC mana yang kurang di game-gamemu dan berapa harganya (3.4.9)

- **Apa yang kurang:** “DLC game-gamemu” mencantumkan DLC dari game-gamemu yang tidak ada di akunmu, dengan harga hari ini, diskon, dan hari berakhirnya obral. Kamu bisa beralih antara: Semua yang kurang, Diskon, Gratis, Baru, Game.
- **Selengkap apa setiap game:** game menunjukkan berapa DLC-nya yang kamu punya, dan berapa harga semua yang kurang, hari ini dan tanpa diskon.
- **Tidak menebak-nebak:** apa yang kamu miliki tertulis di daftar lisensi Steam di PC ini. Kalau daftar itu tidak ada, halamannya mengatakan itu, bukan menyebut semuanya kurang.
- **Pemberitahuan hanya kalau kamu mau:** saat DLC baru rilis untuk salah satu game-mu, atau saat ada yang diskon, mulai dari diskon dan sampai harga yang kamu pilih. Setiap penawaran diberitahukan sekali. Mati sampai kamu mengaktifkannya.
- **Juga di Android dan iPhone:** halaman “DLC game-gamemu” di pustaka menampilkan daftar yang sama. HP tidak menyimpan apa pun dari situ.
- Kamu membukanya dengan tombol “DLC game-gamemu” di halaman “Statistik”. Ini butuh satu pertanyaan ke Steam untuk setiap 200 game dan setiap 200 DLC, tanpa kunci atau login. Program tidak pernah membeli apa pun: klik dua kali hanya membuka halaman toko. Daftarnya bisa disimpan sebagai tabel CSV.

## 🚀 Lihat, ubah, dan kembalikan opsi peluncuran semua game-mu (3.5.0)

- **Semua dalam satu daftar:** Steam menyembunyikan opsi peluncuran seperti `-novid` di properti setiap game. “Opsi peluncuran” menampilkannya untuk seluruh pustakamu, dengan pencarian dan sebagai tabel CSV.
- **Hanya diubah selama Steam tertutup:** Steam menulis filenya sendiri saat keluar dan akan membatalkan setiap perubahan. Jadi sebuah perubahan menunggu dan ditulis begitu Steam tertutup. Program tidak pernah menutup Steam untuk itu, dan membuat salinan filenya dulu.
- **Tidak ada lagi yang hilang:** opsi peluncuran tidak ada di Steam Cloud. Kalau hilang di PC ini, misalnya setelah Steam dipasang ulang, “Kembalikan yang hilang” menaruhnya kembali. Program mencatat setiap perubahan dengan harinya.
- **Banyak game sekaligus:** pilih beberapa game untuk menambahkan sesuatu, menghapus sesuatu, atau memakai templatmu sendiri. Yang terlihat seperti salah ketik ditandai: tanda kutip yang tidak ditutup, kata yang dobel, `%command%` yang hilang.
- **Di Android dan iPhone, hanya untuk dibaca:** opsi peluncuran bisa memulai program apa pun, jadi tidak ada HP yang bisa mengubahnya. Kata sandi dan kunci di dalamnya dihitamkan sebelum PC mengirimnya.
- Kamu membukanya dengan tombol “Opsi peluncuran” di halaman “Statistik”. Tidak ada yang ditanyakan ke Steam, semuanya terjadi dalam satu file di PC ini.

## 👥 Berapa orang yang memainkan game-gamemu saat ini (3.5.2)

- **Mengintip setiap lobi:** “Jumlah pemain” menunjukkan untuk seluruh pustakamu berapa orang yang sedang menjalankan setiap game pada saat ini, dengan pencarian, filter, dan sebagai tabel CSV.
- **Dari ramai sampai sepi seperti kuburan:** setiap game menunjukkan seberapa hidup dirinya. Game tanpa satu jiwa pun ditandai, begitu juga yang seluruh komunitasnya cuma PC-mu yang sedang idle. Kalau Steam tidak menghitung sebuah game, itu dikatakan apa adanya, bukan ditampilkan sebagai nol.
- **Apa yang biasa:** Steam hanya pernah memberi tahu angka saat ini. Karena itu program mencatat angka terbaik setiap hari dan, setelah tiga hari, menunjukkan apakah lebih banyak atau lebih sedikit orang yang bermain dari biasanya, serta angka tertinggi yang pernah dilihatnya.
- **Saat sebuah game terbangun atau tertidur:** kalau kamu mau, kamu mendapat pemberitahuan, di PC, HP, atau Discord. Itu baru dihitung kalau pengecekan kedua beberapa jam kemudian mengatakan hal yang sama, karena pukul empat pagi setiap game memang sepi. Mati kecuali kamu mengaktifkannya.
- **Di Android dan iPhone:** daftar yang sama dengan pencarian dan filter, juga di demo. Game tersembunyi tidak ikut.
- Kamu membukanya dengan tombol “Jumlah pemain” di halaman “Statistik”. Tidak perlu kunci maupun login. Steam menjawab satu game per pertanyaan, jadi pustaka besar ditanyakan dalam porsi kecil yang tersebar sepanjang hari; seberapa sering dan seberapa cepat terserah kamu.

## ☁️ Lihat save game di Steam Cloud-mu dan salin ke PC-mu (3.5.3)

- **Mengintip ke dalam cloud:** “Save game di Steam Cloud” menunjukkan untuk game mana Steam menyimpan file milikmu, berapa banyak dan seberapa besar, juga untuk game yang tidak terpasang. Dengan pencarian, filter, dan sebagai tabel CSV, serta daftar file untuk setiap game.
- **Salinan di rumah:** satu tombol menaruh salinan ke folder di PC-mu, setiap game di foldernya sendiri. Setelah itu hanya file baru dan yang berubah yang diambil. Kalau kamu mau, program melakukannya sendiri; itu mati kecuali kamu mengaktifkannya.
- **Versi lama tetap ada:** saat sebuah save game berubah, salinanmu yang sebelumnya disimpan, secara bawaan tiga dari setiap file. Yang menghilang dari cloud tetap ada di PC-mu.
- **Hanya membaca:** tidak ada yang diubah, dihapus, atau diunggah di cloud. Kalau drive terlalu penuh, penyalinan berhenti tepat waktu dan memberitahumu.
- **Di Android dan iPhone:** daftar yang sama dengan pencarian dan filter, juga di demo, dan tombol yang menyuruh PC menyalin satu game atau semuanya. Salinannya selalu mendarat di PC, dan HP tidak melihat nama file.
- Kamu membukanya dengan tombol “Save game di Steam Cloud” di halaman “Statistik”. Ini memakai login web yang sudah kamu siapkan untuk paket gratis. Melihat butuh satu pertanyaan ke Steam; menyalin butuh satu lagi untuk setiap game yang punya sesuatu yang baru.

## 📌 Catatan, nilai, dan status milikmu sendiri untuk setiap game (3.5.5)

- **Tadi sampai mana, ya?** “Catatan game” menyimpan catatan untuk setiap game: di mana kamu berhenti, apa berikutnya, pintu mana yang tidak boleh kamu buka lagi. Dengan pencarian di nama dan teks, filter, game yang disematkan di atas, dan sebagai tabel CSV.
- **Nilaimu, putusanmu:** lima bintang dengan setengah, 1 sampai 10, atau 1 sampai 100; kamu bisa mengganti skalanya kapan saja dan tidak ada yang hilang. Di tempat yang sama kamu menentukan apakah sebuah game selesai, ditunda, atau dihentikan, dan “Tumpukan memalukan” langsung mengetahuinya. Sebuah daftar menunjukkan apa yang kamu tamatkan tetapi belum pernah kamu nilai.
- **Pengingat pada saat yang tepat:** kalau kamu mau, catatannya muncul saat kamu memulai sebuah game, dan di akhir kamu ditanya sampai mana. Game yang di-idle tidak dihitung. Mati kecuali kamu mengaktifkannya.
- **Pribadi:** catatannya tetap di folder program. Steam tidak pernah melihatnya, catatan tidak ditulis ke log, dan pemberitahuan ke HP hanya mengatakan bahwa ada catatan, bukan apa isinya.
- **Di Android dan iPhone:** baca, tulis, nilai, dan sematkan dari sofa, juga di demo. Kalau catatannya sudah diubah di PC sementara itu, tidak ada yang ditimpa; kamu diberi tahu. HP tidak menyimpan salinan, dan kamu yang memutuskan HP mana yang boleh melihat catatannya.
- Kamu membukanya dengan tombol “Catatan game” di halaman “Statistik”, atau dengan “Catatan dan nilai” di menu sebuah game. Pengingat perlu tahu game mana yang berjalan; di tempat Steam tidak memberitahukannya, catatannya tetap berfungsi.

## 🛍️ Game-mu dari toko lain, dibandingkan dengan Steam (3.5.6)

- **Aku punya apa di mana?** “Game dari toko lain” mencantumkan apa yang kamu miliki di Epic, GOG, dan Amazon, dibaca dari Epic Games Launcher, GOG Galaxy, Heroic, dan Amazon Games. Kalau kamu menautkan Xbox, Ubisoft, atau akun lain di GOG Galaxy, game-nya juga ada di sana. Dengan pencarian, filter, jam-mu, dan sebagai tabel CSV.
- **Jangan membelinya dua kali:** daftarnya menandai apa yang juga kamu punya di Steam dan apa yang ada di wishlist Steam-mu padahal sudah kamu miliki di tempat lain.
- **Jujur soal nama:** perbandingannya memakai nama. Kalau hanya edisinya yang berbeda, seperti “Ultimate Edition”, tertulis “mungkin”, dan remaster tetap menjadi game tersendiri. Kalau dua game hanya kebetulan senama, klik kanan mengakhiri perbandingannya.
- **Pemberitahuan kalau kamu mau:** saat kamu memiliki sebuah game dua kali, atau saat kamu sudah memiliki sebuah keinginan di tempat lain. Mati kecuali kamu mengaktifkannya.
- **Di Android dan iPhone:** daftar yang sama dengan pencarian dan filter, juga di demo. Folder tidak pernah dikirim, game tersembunyi tidak ikut, dan kamu yang memutuskan HP mana yang boleh melihatnya.
- Kamu membukanya dengan tombol “Game dari toko lain” di halaman “Statistik”. Hanya file yang disimpan launcher di PC ini yang dibaca: tanpa login, tanpa internet, dan tidak ada yang diubah di sana. Launcher yang tidak terpasang dilewati begitu saja.

## 🤝 Program yang mulai dan berakhir bersama game-gamemu (3.5.8)

- **Para pembantumu ikut serta:** OBS, Discord, manajer mod, atau skripmu sendiri mulai sendiri saat kamu mulai bermain, dan tertutup lagi saat kamu selesai. Setelah game ada penantian singkat, jadi sebuah crash tidak menjatuhkan semuanya.
- **Rencana tersendiri untuk setiap program:** untuk semua game, semua kecuali beberapa, atau hanya game tertentu; bersama game atau sesudahnya (bagus untuk cadangan); dengan jeda, opsi mulai, foldernya sendiri, dan diperkecil (Windows).
- **Menutup dengan sopan:** biarkan terbuka, minta ditutup, atau tutup dengan paksa kalau perlu. Program yang sudah berjalan sebelumnya tidak pernah ditutup.
- **Hanya bermain sungguhan yang dihitung:** game yang cuma di-idle tidak memulai apa pun.
- **Di Android dan iPhone:** kamu melihat program mana yang terbuka dan apa yang terakhir terjadi, juga di demo, dan bisa mengaktifkan atau mematikan masing-masing. HP tidak bisa menambahkan atau memulai program, dan tidak pernah melihat file atau folder.
- Kamu membukanya dengan tombol “Program untuk game-gamemu” di halaman “Statistik”; “Mulai bersama game ini” di menu sebuah game menetapkannya dengan cepat. Program yang meminta hak administrator tidak dimulai; riwayatnya mengatakan itu.

## 🧩 Pantau dan simpan mod Workshop-mu (3.5.9)

- **Lihat apa yang sedang diperbuat mod-modmu:** “Mod Workshop” mencantumkan setiap mod dari Steam Workshop di PC ini: mana yang punya pembaruan, mana yang berubah sejak terakhir kamu main, dan mana yang hilang dari Workshop. Dengan pencarian, filter, ukuran, dan sebagai tabel CSV.
- **Simpan apa yang bakal hilang:** saat seorang pembuat menghapus modnya, Steam cepat atau lambat juga menghapusnya dari PC-mu. Kalau kamu mau, program lebih dulu menyalin mod-modmu ke folder pilihanmu: semuanya, hanya dari game tertentu, atau hanya yang baru saja hilang.
- **Jalan pulang setelah pembaruan yang buruk:** simpan sampai 20 versi lama dari setiap mod, untuk hari ketika sebuah pembaruan merusak save game-mu.
- **Tanpa alarm palsu:** mod yang hilang baru dilaporkan setelah pengecekan kedua, dan kalau Steam mengaku beberapa mod, sekaligus semua yang kamu punya, hilang bersamaan, program tidak memercayainya. Pemberitahuan tentang mod yang hilang atau pembaruan mati kecuali kamu mengaktifkannya.
- **Di Android dan iPhone:** daftar yang sama dengan pencarian dan filter, juga di demo. Dari sana kamu bisa memulai pengecekan baru atau penyalinan; filenya selalu tetap di PC, dan folder tidak pernah dikirim.
- Kamu membukanya dengan tombol “Mod Workshop” di halaman “Statistik”. Tidak perlu kunci dan login. Program hanya menyalin apa yang sudah diunduh Steam, dan tidak mengubah apa pun di folder Steam.

## 📔 Buku harian tentang apa yang benar-benar kamu mainkan (3.4.1)

- **Tanpa idle-nya:** Steam menjumlahkan bermain dan idle, jadi jamnya tidak banyak berarti di sini. Buku harian mencatat setiap game yang berjalan tanpa dimulai program ini, dengan awal dan akhirnya.
- **Jam sungguhanmu, sejak hari pertama:** daftar “Jam sungguhan pustaka” mengurangkan idle yang diketahui program ini dari jam Steam, untuk setiap game dan untuk seluruh pustakamu.
- **Empat daftar dan satu diagram:** game, hari, sesi, dan jam sungguhan, untuk hari ini, 7 hari, 30 hari, setahun, atau semuanya, di sebelah periode sebelumnya yang sama panjang. Kamu bisa mencari di dalamnya dan menyimpannya sebagai tabel CSV.
- **Aturanmu:** sesi yang terlalu pendek, atau yang begitu panjang sampai kamu pasti lupa menutup game-nya, tidak dihitung; jeda singkat termasuk dalam sesi; semalam suntuk bermain bisa dihitung ke malam sebelumnya; game tertentu tidak ikut. Kamu bisa menghapus sesi, atau membiarkan yang lama dilupakan.
- **Pemberitahuan, kalau kamu mau:** pengingat untuk istirahat, kabar saat batas harianmu tercapai, dan ringkasan setiap minggu atau bulan. Semuanya mati sampai kamu mengaktifkannya.
- **Juga di Android dan iPhone:** halaman “Buku harian bermain” di pustaka menampilkan daftar yang sama. HP tidak menyimpan apa pun dari situ dan tidak bisa menghapus apa pun.
- Kamu membukanya dengan tombol “Buku harian bermain” di halaman “Statistik”; opsinya ada di bawah “Buku harian bermain” di pengaturan. Sesi dicatat di Windows dan Linux selama program berjalan. Di Mac, Steam tidak memberi tahu game mana yang berjalan, jadi di sana hanya jam sungguhan yang berfungsi. Idle dari sebelum program mulai mencatat tidak diketahui dan dihitung sebagai bermain.

## 👥 Bandingkan dengan teman (3.1.2)
Waktu bermainmu di sebelah milik teman-teman Steam-mu: semua jam, dua minggu terakhir, dan setiap game yang sama-sama kalian punya. Aplikasi hanya melihat apa yang ditampilkan Steam kepada semua orang; profil tertutup dicantumkan sebagai privat. Yang dibacanya tetap di PC ini.

- **Tiga tampilan:** “Teman” mengurutkan semua orang menurut jam, dengan tempatmu dan siapa yang tepat di depan dan di belakangmu. “Satu teman” menaruhmu di sebelah satu orang, game demi game. “Game demi game” menunjukkan tempatmu di antara semua teman yang memiliki game yang sama.
- **Aturan yang sama untuk semua orang:** jam-mu sendiri ditanyakan dengan cara yang sama seperti milik temanmu, jadi tidak ada yang mendapat keuntungan di awal. Selama game berjalan, jam-mu di daftar terus bertambah.
- **Di mana menemukannya:** tombol “Bandingkan dengan teman” di halaman *Statistik*. Aplikasi menanyakan teman satu demi satu, paling banyak sekali sehari kecuali kamu mau lebih cepat. Orang tertentu bisa dilewati, game tertentu juga.

## 🏅 Bandingkan pencapaian (3.2.6)
Pencapaianmu di samping milik teman-teman Steam-mu: semuanya sekaligus, teman demi teman, dan game demi game, sampai ke tiap pencapaian. Aplikasi hanya melihat apa yang ditampilkan Steam kepada semua orang. Yang dibacanya tetap di PC ini; selain itu hanya HP yang disandingkan yang bisa menampilkannya.

- **Tiga tampilan:** “Teman” mengurutkan semua orang menurut pencapaian terbuka, game di 100 %, atau rata-rata kemajuan. “Satu teman” menaruhmu di sebelah satu orang, game demi game, dan bisa menampilkan hanya game tempat salah satu dari kalian punya lebih banyak. “Game demi game” menunjukkan tempatmu di setiap game dan siapa yang punya paling banyak.
- **Sampai ke setiap pencapaian:** klik dua kali sebuah game untuk melihat setiap pencapaian, apa yang harus dilakukan, selangka apa di seluruh dunia, dan sejak kapan masing-masing dari kalian punya. Yang hanya dimiliki temanmu ada di depan. Teks pencapaian tersembunyi tetap tersembunyi kecuali kamu mau melihatnya.
- **Tidak membebani Steam:** satu pertanyaan mencakup sampai 100 game, dan setelah itu hanya game dengan waktu bermain baru yang ditanyakan lagi, paling banyak setiap tiga hari kecuali kamu mau lebih cepat. Jeda, jumlah teman, dan umur data bisa diatur.
- **Di mana menemukannya:** tombol “Bandingkan pencapaian” di halaman *Statistik*. Teman dan game yang kamu lewati di perbandingan jam juga dilewati di sini.
- **Juga di Android dan iPhone:** “Bandingkan pencapaian” di halaman statistik aplikasi dan di halaman setiap game: peringkat, satu teman, dan setiap pencapaian sebuah game dengan tanggalnya. Kamu memutuskan di PC HP mana yang boleh melihatnya (`remote_friend_achievements`): seperti untuk jam, semua, yang punya “Kendali”, hanya HP admin, atau tidak ada. Selama perjalanan datanya terenkripsi, dan HP tidak menyimpan apa pun dari situ.

## 🎲 Malam game bersama teman-teman Steam-mu (3.6.7)

- **Apa yang bisa kita semua mainkan malam ini?** Centang siapa yang ikut, dan “Malam game” menampilkan game multipemain seluruh kelompok: siapa yang punya, berapa jam gabungan kalian, ulasan, dan harganya. Simpan grupnya, dan lain kali cukup satu klik.
- **Bukan hanya yang dimiliki semua orang:** untuk game dengan Remote Play Together, satu salinan cukup untuk kalian semua. Game gratis dan game yang hanya belum dimiliki satu orang juga ada di daftar, lengkap dengan nama dan harga. Program ini tidak pernah membeli apa pun.
- **Sesuai malam kalian:** online, co-op, saling melawan, di satu sofa, atau di jaringan lokal; baru untuk semua atau sudah dikenal semua; menurut jam, ulasan, nama, atau harga. Kalau tetap tidak sepakat, undian yang memutuskan, dan daftarnya masuk ke obrolan kalian sebagai teks.
- **Tidak ada tebakan:** orang yang menyembunyikan gamenya di Steam disebutkan, tetapi tidak dihitung. Toko hanya ditanya soal game, tidak pernah soal orang. Steam tidak memberi tahu berapa orang yang muat dalam satu game, jadi lihat halaman tokonya sebelum kalian semua memasangnya.
- **Di Android dan iPhone:** grup, filter, dan undian yang sama, juga di demo. Di PC kamu menentukan HP mana yang boleh melihatnya (`remote_night`): sama seperti untuk jam, semua, yang punya “Kontrol”, hanya HP admin, atau tidak ada. Nama dikirim terenkripsi, dan HP tidak menyimpan apa pun.
- Buka dengan tombol “Malam game” di halaman “Statistik”. Fitur ini memakai kunci Steam Web API gratismu. Orang dan game yang kamu keluarkan dari perbandingan dengan teman juga tidak ikut di sini.

## 🔎 Pencarian toko (1.4.9)
Tab utama tersendiri setelah **📊 Statistik**: mencari di seluruh katalog Steam di cache (~200.000 aplikasi) secara offline. Saring menurut jenis, harga, diskon, pencapaian, skor ulasan, tanggal rilis, platform, Steam Deck, tag, kategori, pengembang, dan penerbit – atau ketik baris pencarian seperti `trophies>=5000 price<=2`. **Sembunyikan game yang dimiliki** aktif secara bawaan. Preset: *5000+ pencapaian*, *game termurah untuk jumlah game* (game berbayar sungguhan, tanpa free-to-play, diurutkan menurut harga), *nilai bagus dan murah*, dan lainnya; simpan juga milikmu sendiri. Kolom, pengurutan, dan batas hasil ada di *Opsi tampilan*; ekspor sebagai CSV. Pertama kali, katalog mengambil kolom tambahannya sekali (sekitar 25 menit di latar belakang).

**Di pencarian toko (1.9.0):** dua kolom baru, *Waktu tamat* dan *ProtonDB* (sebaik apa sebuah game berjalan di Linux dan Steam Deck). Keduanya bisa diurutkan, disaring di formulir, dan diketik di baris pencarian, misalnya `deck:verified beat<=10` atau `proton:gold`. Tombol *Muat waktu tamat dan ProtonDB* menanyakan game dari pencarian saat ini.

- **Paket di sebelah Game di pencarian toko:** setiap bundel dan paket di Steam (sekitar 49.500) dengan jumlah game-nya, berapa yang baru untukmu, dan harga per game baru. Termasuk pencarian siap pakai seperti *Termurah per game* atau *Semuanya sampai 1 €*, filter, dan pengurutan. Pemuatan pertama butuh sekitar sepuluh menit, setelah itu daftarnya langsung ada. (2.1.1)
- **Tandai dan kumpulkan:** centang game dan paket di kedua daftar, misalnya semua yang harganya 49 sen, dan *Masukkan ke keranjang* menaruhnya bersama-sama ke keranjang Steam-mu. Sebelumnya kamu melihat daftarnya dengan harga hari ini. Yang sudah kamu miliki, yang sudah ada di keranjang, atau yang ada di paket yang ditandai akan dilewati.
- **Program tidak pernah membayar:** program hanya mengisi keranjang. Kamu sendiri yang menyelesaikan pembelian di halaman Steam.
- **Catatan jujur:** memuat paket dan harga diuji dengan Steam yang asli. Mengisi keranjang akun yang sudah masuk sejauh ini hanya diuji dengan Steam simulasi.

- **Katalog paket:** opsi cache punya blok baru di bawah katalog Steam. *Simpan seluruh katalog paket di cache* menanyakan setiap nomor paket yang ada ke Steam dan menyimpan jawabannya di `steam_cache.db`: nama, harga, isi, dan diskon dari semua yang ada di toko, ditambah apa yang diungkapkan Steam tentang paket di luar toko. Tentang banyak di antaranya Steam hanya mengatakan bahwa paket itu ada. (2.1.9)
- **Dengan tempomu:** kamu memulai, menjeda, dan menyegarkannya terpisah dari yang lain. Putaran pertama butuh sekitar lima sampai enam jam; setelah jeda atau mulai ulang, putaran berlanjut di tempat yang sama. Ini mati sampai kamu mengaktifkannya, dan kamu memilih seberapa banyak yang dimuat.
- **Tetap segar sendiri:** paket yang disebut di daftar perubahan Steam ditanyakan lagi dalam hitungan menit. Di atas itu ada putaran singkat menurut aturan di tabel cache dan satu putaran lengkap setiap 30 hari. Penyegaran tidak pernah menghapus apa pun.
- **Termasuk pencarian paket:** selama katalog aktif, pencarian paket memakai daftarnya dan tidak lagi memuat daftarnya sendiri.

## 🔎 Cari di setiap kolom (0.5.9)
Setiap tabel punya kotak pencarian per kolom: teks, `!word` (tanpa), `>20`, `<5`, `5..10`, `a | b` (atau).

## Kabar ke Discord, Telegram, dan lainnya (2.6.0)

Semuanya mati sampai kamu mengaktifkannya, dan kamu memakai akunmu sendiri; tidak ada layanan bersama di antaranya. Discord dan Telegram bisa membaca apa yang dikirim ke sana. Alamat dan token disimpan terenkripsi dan tidak pernah muncul di log.

- **Empat tempat lagi untuk kabarmu:** Discord, Telegram, Home Assistant, dan webhook mana pun milikmu sendiri (n8n, Node-RED, Slack …). Game yang selesai, penghentian, paket gratis, event Steam, internet terputus, dan laporan pagi pergi ke sana, juga tanpa HP.
- **Setiap orang memakai aksesnya sendiri:** tidak ada layanan bersama di tengahnya, dan semuanya mati sampai kamu mengaktifkannya. Alamat dan token disimpan terenkripsi dan dihitamkan di log.
- **Setiap tempat punya aturannya sendiri:** pemberitahuan mana, dengan atau tanpa nama game, senyap atau tidak. Jam tenang, pengumpulan, dan batas harian berlaku untuk semuanya. Home Assistant dan alamatmu sendiri juga bisa mendapat tanda hidup secara teratur.
- **Uji dulu, percaya kemudian:** setiap tempat punya tombol uji dan mengatakan dengan kata-kata sederhana apa yang salah. Chat Telegram ditemukan dengan satu tekan tombol. Kalau satu layanan macet, yang lain dan game-gamenya tetap jalan.

### Discord

1. Di Discord: klik kanan kanalmu → Edit Channel → Integrations → Webhooks → New Webhook.
2. Salin URL webhook dan tempelkan di atas.
3. Kirim uji coba, lalu aktifkan.

### Telegram

1. Di Telegram, tulis /newbot ke @BotFather, pilih nama, dan tempelkan tokennya di atas.
2. Buka bot barumu, ketuk Start, dan tulis apa saja kepadanya.
3. Tekan “Temukan chat-ku”, kirim uji coba, lalu aktifkan.

### Home Assistant

1. Di Home Assistant, buka profilmu → Security → buat token akses jangka panjang dan tempelkan di atas. Cara “webhook” tidak butuh token, hanya ID dari pemicu webhook-nya.
2. Kirim uji coba, lalu aktifkan.
Sebagai peristiwa (steam_idle_message) atau webhook, otomatisasimu bisa bereaksi terhadap jenis, judul, dan teks.

### Alamatmu sendiri (webhook)

Untuk semua yang lain yang menerima webhook, seperti n8n, Node-RED, Slack, Mattermost, atau skrip buatanmu sendiri. Di luar jaringan rumahmu, alamatnya harus diawali https.

## 🌐 Ekstensi browser yang menunjukkan di halaman Steam sejauh mana sebuah game di sini (2.7.8)

- **Kotak di halaman game:** di toko, di komunitas, dan di halaman kartu trading kamu melihat jam, target, pencapaian, dan apakah game-nya sedang berjalan. Satu klik memulai atau menghentikannya. Kalau game itu ada di daftar gratismu, kotaknya mengatakan itu.
- **Tanda kecil di gambar:** di pencarian, di daftar, dan di halaman awal, setiap game dari pustakamu membawa jamnya. ▶ = berjalan, ✓ = target tercapai.
- **Harga dan harga terendah (3.2.3):** di halaman toko sebuah game yang belum kamu miliki, kotaknya menunjukkan harga hari ini, harga terendah sepanjang masa beserta harinya, dan seberapa jauh jaraknya. Di harga terendah, kotaknya menjadi hijau. Ini butuh kunci IsThereAnyDeal gratismu sendiri di pengaturan harga program.
- **Tanpa kunci:** kotaknya menunjukkan harga terendah yang dilihat program sendiri, dan sejak kapan program memantaunya. Program tidak mengaku bahwa itu yang terendah sepanjang masa.
- **Bisa diatur:** matikan di program atau di ekstensi, tampilkan juga untuk game yang kamu miliki, dan pilih seberapa dekat dengan harga terendah kotaknya menjadi hijau.
- **Berapa nilai barangmu (3.6.4):** di pencarian pasar dan di inventarismu, tanda kecil pada setiap item menunjukkan berapa yang kamu terima setelah biaya dan berapa banyak yang kamu punya. Nilainya diambil dari yang sudah diketahui program, jadi halaman penuh pun tidak menambah satu permintaan pun ke Steam. "≈" berarti nilai perkiraan dari daftar seluruh pasar.
- **Item yang halamannya terbuka:** harga, yang kamu terima setelah biaya, jumlah yang kamu punya, perubahan selama 30 hari dan setahun, kisaran setahun terakhir, dan penjualan 24 jam terakhir.
- **Inventarismu:** halaman inventaris menunjukkan berapa item yang kamu punya dan berapa hasilnya setelah biaya.
- **Lencana:** di halaman lencana, satu klik mengambil biaya kartu yang kurang untuk level berikutnya dan untuk level tertinggi. Tombol berikutnya membuka halaman pembelian milik Steam sendiri, berisi kartu-kartu itu.
- **Hanya melihat:** ekstensi tidak pernah membeli, menjual, atau mengonfirmasi apa pun, itu kamu lakukan sendiri di Steam. Setiap bagian bisa dimatikan, dan kamu memilih jumlah mana yang tampil pada tanda dan mulai dari jumlah berapa tanda itu muncul.
- **Ikon di browser:** menunjukkan berapa game yang sedang berjalan. Klik untuk melihatnya, menghentikannya satu per satu, dan memulai atau menghentikan waktu bermain.
- **Cara mendapatkannya:** Pengaturan → Ekstensi browser → “Siapkan ekstensi” menunjukkan ketiga langkahnya. Ini berfungsi di Chrome, Edge, Brave, Opera, Vivaldi, dan Firefox. Ekstensinya belum ada di toko browser, jadi kamu memuatnya dari sebuah folder; setelah program diperbarui, ekstensi memperbarui dirinya sendiri. Firefox melupakannya saat ditutup.
- **Pribadi:** ekstensi hanya berbicara dengan program di PC yang sama, dengan kuncinya sendiri. Ekstensi tidak melihat kata sandi maupun login Steam-mu dan tidak bisa membuka pencapaian. Kalau kamu mau, ekstensi hanya boleh melihat.

## 🔤 Pilih font-mu: 60 sudah disertakan, lebih dari 1.800 lagi sesuai permintaan (3.6.1)

- **Setiap bagian dengan font-nya sendiri:** di “Tampilan” → “Font” kamu memilih dengan apa teks, judul, daftar, dan kode ditulis. Jendelanya langsung berubah, dan satu klik mengembalikan font yang biasa.
- **Daftar yang sanggup menghadapi ribuan:** setiap nama ditulis dengan font-nya sendiri, bahkan sebelum kamu memuatnya. Cari dan saring menurut jenis, asal, dan aksara, dan coba kalimatmu sendiri dalam ukuran apa pun.
- **Muat hanya yang kamu suka:** 60 keluarga font datang bersama program. Lebih dari 1.800 font gratis dari Google Fonts bisa dimuat satu per satu dengan “Muat”, selalu diperiksa dan dengan lisensinya.
- **Koleksimu sendiri:** dengan “Folder sendiri” kamu menunjukkan folder font-mu kepada program. Folder itu hanya dibaca, tidak ada yang diubah atau disalin di dalamnya.
- **Tidak ada kotak kosong:** apa yang tidak bisa ditulis sebuah font, seperti Arab, Hindi, atau Jepang, ditulis oleh font lain yang cocok. Untuk 19 aksara, font Noto kecil ikut serta kalau-kalau sistemmu tidak punya.

## 🎲 Dadu font: font lain setiap beberapa menit, jam, hari, minggu, atau bulan (3.6.6)

- **Kejutan terjadwal:** dengan “Ganti font secara acak” di “Font”, jendela mengundi font baru setiap 20 menit, setiap 3 hari, atau sebulan sekali, terserah kamu. Awalnya fitur ini mati.
- **Aturannya darimu:** pilih font mana yang ikut (bawaan, favorit, yang ada di PC ini, atau semua), jenisnya, dan apakah semuanya berganti, hanya judul, atau tiap bagian sendiri-sendiri. Tidak ada font yang muncul dua kali sebelum semua kebagian giliran.
- **Selalu ada jalan pulang:** “Kembalikan font saya” di pemberitahuan, di menu tray, atau Ctrl+Shift+F langsung mengembalikan font milikmu. Tombol-tombol itu selalu ditulis dengan font biasa, bahkan kalau dadunya mendapat hieroglif.
- **Tidak mengganggu:** hanya font yang bisa menulis bahasamu yang ikut, tidak ada yang diunduh dari internet, dan pergantian menunggu selama kamu mengetik, menggulir, atau menjawab pertanyaan. Idling sama sekali tidak terpengaruh.
- **Coba font dengan teksmu sendiri:** di “Font”, teks ujimu bisa tampil di setiap baris daftar (“Juga di daftar”), dengan contoh siap pakai untuk huruf dan karakter yang mirip seperti 0 dan O. Beri bintang pada yang terbaik.
- **Halaman tersendiri:** pengaturan sekarang diakhiri dengan “Font” dan di bawahnya “Bahasa”. Bahasa diambil dan dihapus langsung di sana, tanpa jendela lain, dan dialek akan punya daftar sendiri.
