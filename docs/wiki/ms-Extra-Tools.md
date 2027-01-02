# Alat tambahan

Selain idle, program ini membawa kotak peralatan kecil. Sebahagian besar ada di **⚙ Tetapan** atau di tab **🎁 Free Packages**.

## 🃏 Kad dagangan (0.7.1)
Meng-idle permainan yang masih mempunyai kad berbaki dan menyemak halaman lencana anda setiap 20 minit (`cards_check_minutes`). Secara lalai 4 permainan sekali gus (`cards_parallel`). Perlu daftar masuk Free Packages.

1.6.1: **Kumpulkan kad dengan susunan anda:** tujuh susunan (kad paling sedikit, paling jarang dimainkan, rawak …) dan pemanasan pilihan yang lebih dahulu menjalankan banyak permainan sebelah-menyebelah hingga kadnya boleh keluar.

### Semua kad dagangan berbaki dalam sekali sapu, dengan pemberitahuan apabila sebuah kad tiba (3.0.4)

- **Satu demi satu:** butang “Kad dagangan” di sebelah senarai masa bermain mengerjakan semua permainan yang masih mempunyai kad. Permainan di bawah 3 jam dipanaskan bersama-sama dahulu, kemudian masing-masing berjalan sendirian hingga kad terakhirnya, ditutup, dan yang berikutnya dimulakan. Jika beberapa permainan berjalan sekali gus, Steam hampir tidak memberi kad.
- **Anda melihat semasa kadnya datang:** setiap permainan menunjukkan berapa kad yang berbaki dan kira-kira bila yang berikutnya datang. Sebuah senarai menyimpan apa yang sudah tiba, dengan nama dan masa, dan telefon anda mendapat pemberitahuan: untuk setiap kad, untuk setiap permainan yang selesai, hanya pada akhir, atau tidak pernah. Aplikasi telefon mempunyai halaman untuk ini yang juga boleh memulakan dan menghentikan sapuannya.
- **Masa bermain dan pencapaian menunggu selama itu**, kemudian disambung sendiri, jadi kedua-duanya tidak mengumpulkan jam selama itu. Jika anda tidak mahu begitu, matikan “Jeda Masa bermain dan Pencapaian selama itu”; kadnya kemudian datang lebih lambat.
- **Angka anda sendiri tetap berlaku:** jika sebelumnya anda sudah mengubah jumlah permainan atau pemanasannya, “Angka saya sendiri” yang dipilih. Yang lain mendapat “Sekali sapu (disyorkan)”, bukan empat permainan sekali gus.

### Pengawal kad (3.3.1)

- Permainan baru sering membawa kad dagangan, dan tak ada yang mengumpulkannya hingga seseorang menekan mula. Pengawal kad membaca halaman lencana anda setiap beberapa jam dan mula mengumpulkan sendiri. Perlu daftar masuk web (sessionid dan steamLoginSecure). Jika anda menghentikannya sendiri, permainan itu dibiarkan hingga ada kad baru.
- **Mati hingga anda mahukannya:** pilih sekerap mana menyemak, sama ada mengumpulkan atau hanya memberitahu anda, sama ada semua kad berbaki dikira atau hanya yang baru, berapa yang perlu menunggu, dan sama ada masa bermain yang sedang berjalan didahulukan.
- Kad perlu lebih daripada dua jam bermain, dan itu menghanguskan hak bayaran balik. Dengan perlindungan ini, pengawal menunggu; memulakan secara manual selalu mengambil semua permainan.
- **Juga di Android dan iPhone:** halaman kad dagangan menunjukkan bila PC terakhir menyemak, bila menyemak lagi, dan kenapa menunggu. Semua tetapannya juga ada di sana.

## 🛒 Inventori & pasaran (1.6.1)
- **Inventori & pasaran** (di sebelah kad dagangan): semua item Steam anda dengan tawaran termurah, apa yang anda dapat selepas kos Steam, nilai permatanya, dan sama ada menjual atau permata yang lebih menguntungkan. Lencana menunjukkan kad mana yang kurang dan berapa harganya. Tawaran anda sendiri dibandingkan dengan tawaran termurah.
- **Kad yang kurang di bot pertukaran:** senarai lencana menunjukkan kad yang kurang mana sahaja yang ada di stok bot SteamCardExchange. Buka sebuah set dan setiap kad yang kurang memaparkan stok dan harganya dalam kredit. Ini hanya dipaparkan dan dipautkan, aplikasi tidak pernah menghantar tawaran pertukaran. Satu permintaan merangkumi semua permainan dan disimpan selama 6 jam. Hanya berjalan jika anda memintanya, tanpa daftar masuk atau data akaun. Filter, had, dan carian automatik boleh ditetapkan (`market_trade_*`). (1.9.1)
- **Menjual hanya selepas anda setuju:** ini mati hingga anda membenarkannya. Kemudian anda melihat senarai yang tepat dengan harganya dan mengesahkannya, dan Steam bertanya sekali lagi dalam aplikasi telefonnya sendiri. Satu salinan daripada setiap item dan semua kad foil tetap disimpan, item mahal hanya ditawarkan satu demi satu, ada had harian, dan jualan yang jawapannya hilang tidak pernah diulang.
- **Boleh ditetapkan:** peraturan harga, harga terendah, jeda, had, dan lain (`market_*`, `cards_order`, `cards_warmup_*` di `config.json`). Diuji dengan data contoh, belum dengan jualan betul-betul di Steam.

### Lebih banyak untuk kad dan pasaran (1.8.9)
- **Pesanan beli tertinggi:** inventori menunjukkan berapa yang mahu dibayar seseorang untuk sebuah item sekarang juga. *Jual ke pesanan beli* terus menjual dengan harga itu, tetapi hanya bermula daripada peratusan tawaran termurah yang anda tentukan (lalai 70 %).
- **Harga baru untuk tawaran anda sendiri:** program mengira harga baru menurut peraturan harga anda dan memaparkan yang lama dan yang baru sebelah-menyebelah. Hanya yang anda pengesahan yang diubah. Anda menentukan sejauh mana harga boleh turun, bermula daripada umur berapa, dan bermula daripada beza berapa harganya disentuh.
- **Booster pack:** tab baru menunjukkan untuk permainan mana anda boleh membuat pack, berapa permata kosnya, dan sama ada itu menguntungkan. Buat dan buka pack terus di sana, selepas pratonton dan persetujuan anda. Kerana kedua-duanya tidak dapat dibatalkan, kedua-duanya mati hingga anda membenarkannya.
- **Hanya diuji dengan data contoh:** belum ada satu pun yang dicuba dalam akaun Steam betul-betul. Mulakan dengan satu item murah.
- **“Belum masuk” walhal anda sudah masuk:** Steam mengeluarkan daftar masuk tersendiri untuk halaman komunitinya. Sekarang program mengambilnya sendiri melalui tetingkap daftar masuknya; sebelumnya program menghantar daftar masuk gedung, yang ditolak Steam di sana. Pengumpulan kad dan kiraan item jualan murah percuma di pembantu acara mempunyai punca yang sama. Jika program belum mempunyai tetingkap daftar masuk yang tersimpan, masuklah sekali lagi.

### Inventori sebagai halaman tersendiri (1.9.3)
- **Semua dalam satu senarai:** halaman baru *Inventori* dalam tetingkap utama memaparkan semua inventori Steam anda bersama-sama: kad, latar belakang, emotikon, booster pack, dan item permainan anda. Masing-masing dengan nilainya selepas kos Steam, sebagai senarai atau dijumlahkan per permainan, dengan filter untuk permainan, jenis, status, dan harga.
- **Bersihkan semuanya:** *Jual semua yang dipaparkan* menawarkan apa pun yang ditinggalkan filter anda. Sebelumnya anda melihat setiap item, jumlahnya, dan apa yang anda dapat selepas kos; tanpa persetujuan anda tiada yang dijual. Bergantung akaunnya, Steam kemudian mahu setiap tawaran disahkan dalam aplikasi telefonnya. Program memberitahu anda tentang itu, tetapi tidak dapat melakukannya untuk anda.
- **Kegemaran tetap selamat:** *Lindungi / lepaskan* menjaga sebuah item supaya tidak dijual, dijadikan permata, atau dibuka. *Jangan pernah jual item daripada permainan ini* melepasi satu permainan penuh. Item di atas harga yang anda tentukan (lalai 2) hanya ditawarkan satu demi satu.
- **Peraturannya sendiri:** harga terendah, salinan yang ditinggalkan, jenis, had harian, jeda, lajur, dan klik dua kali ditetapkan terus di halamannya. Tetingkap pasaran mengekalkan peraturannya sendiri yang lebih hati-hati. Senarainya boleh disimpan sebagai fail CSV.
- **Hanya diuji dengan data contoh:** belum ada satu pun yang dicuba dalam akaun Steam betul-betul. Mulakan dengan satu item murah.

### Sejarah harga seluruh pasaran (2.4.4)
- **“Sejarah harga seluruh pasaran” (mati secara lalai):** Memuatkan berapa harga kira-kira 460,000 item sejak masing-masing ada: item anda sendiri dahulu, perlahan-lahan dan tanpa daftar masuk anda. Itu perlu kira-kira enam hingga tujuh minggu masa berjalan dan kira-kira setengah gigabait; program mengira kedua-duanya sebelum mula. Pemuatan diteruskan selepas setiap mula semula, boleh dijeda, dan menunggu selama inventori anda atau senarai pasaran sedang dimuatkan. Liputan, susunan, julat masa, kelajuan, dan saiz adalah pilihan.
- **“Sekerap mana dikemas kini”:** Item anda sendiri (setiap hari) dan seluruh pasaran (setiap 7 hari, dahulu 30) sekarang masing-masing mempunyai jarak masanya, dari harian hingga tahunan atau hanya manual. Sebelum seluruh pasaran dimuatkan setiap hari, program memberi amaran kepada anda dengan angka: kira-kira 14 GB muat turun sebulan.
- **Dimuatkan sekali, diteruskan percuma:** Selepas itu, setiap kemas kini senarai pasaran menambah harga yang baru. Paparan pasaran mempunyai lajur 30 hari, dan diagram terbuka tanpa bertanya lagi ke Steam.

### Tukar kad dagangan berlebihan dengan rakan (2.6.5)
- **“Tukar kad” dalam inventori:** Aplikasi membandingkan kad berlebihan anda dengan inventori awam rakan-rakan anda dan memaparkan pertukaran satu lawan satu, selalu permainan yang sama dan jenis yang sama. Anda boleh menambah orang lain dengan pautan pertukaran mereka.
- **Hanya melihat:** Aplikasi tidak pernah menghantar, menerima, atau mengesahkan tawaran. Aplikasi memaparkan senarai yang tepat dan membuka halaman pertukaran Steam di pelayar anda; anda sendiri yang menyusun, menghantar, dan mengesahkan tawarannya. Mesej untuk sembang siap disalin.
- **“Tukar kad” dalam tetapan:** Apa yang boleh didapat masing-masing, berapa salinan yang ditinggalkan, kad foil, lencana yang selesai, had harga, permainan yang dilangkau, dan jeda antara dua inventori. Dalam tetingkap yang sempit, inventori sekarang memaparkan senarai, bukan tab yang terpotong.

### Senarai pantauan dengan alarm harga untuk pasaran Steam (2.6.1)
- **“Senarai pantauan” dalam inventori:** Masukkan item dengan klik kanan, daripada inventori anda atau daripada seluruh pasaran, atau melalui pautan halaman pasaran. Untuk masing-masing anda memilih harga hajat terendah dan tertinggi, kenaikan atau penurunan dalam peratus, julat masa, dan jarak semakannya sendiri.
- **Hanya memberitahu anda:** Alarm tidak pernah membeli atau menjual apa pun dan bertanya kepada Steam tanpa daftar masuk anda. Alarm berbunyi sekali, siap lagi jika harganya sudah kembali, dan hingga di PC serta telefon. Di jam tenang alarm menunggu hingga jamnya melalui.
- **“Alarm harga” dalam tetapan:** Sekerap mana menyemak, harga mana yang dikira, berapa semakan berturut-turut yang diperlukan, peringatan, jam tenang, dan jeda antara dua pertanyaan. Semasa beban berat, alarm menjadi perlahan sendiri.

### Inventori mengingat semuanya (2.3.8)
- **Isi dan harga tetap ada:** Halaman Inventori terus terbuka dengan apa yang terakhir diketahuinya, malah luar talian atau tanpa daftar masuk. Harga lama menjadi kelabu, bukan hilang. Tiada yang pernah dijual dengan harga lama; Steam selalu ditanya lagi dahulu.
- **“Sejarah harga”:** Klik kanan sebuah item untuk diagramnya dengan jumlah yang terjual, lajur trend 30 hari, dan eksport sebagai CSV. “Nilai dari semasa ke semasa” menunjukkan berapa nilai inventori anda hari demi hari.
- **“Seluruh pasaran” (mati secara lalai):** Memasukkan kira-kira 460,000 item dengan harga dan tawaran ke cache dan membuatnya boleh dicari. Program bertanya perlahan-lahan dan tanpa daftar masuk anda, mengingat hingga di mana, dan boleh dijeda. Semua hadnya adalah pilihan.

### Buku catatan untuk inventori (2.4.0)
- **Setiap item mempunyai sejarah (mati secara lalai):** Sebaik sahaja diaktifkan, setiap pembacaan inventori mencatat dengan tarikh dan masa apa yang baru, hilang, bertambah, berkurang, lebih mahal, atau lebih murah. Permainan yang inventorinya tidak diberikan Steam tidak dianggap hilang. Masa sebelum ciri ini diaktifkan tidak dapat ditambah kemudian.
- **“Sejarah”:** Paparan baru menyenaraikan semua perubahan; “Apa yang ada pada suatu hari” menunjukkan apa yang anda miliki pada hari mana pun dan berapa nilainya ketika itu. Klik kanan sebuah item dan pilih “Jumlah dan harga dari semasa ke semasa” untuk diagram, senarai, dan eksport CSV-nya.
- **Anda yang memilih berapa lama:** 3, 7, 14, atau 30 hari, 3 atau 6 bulan, 1 tahun, semuanya, atau jumlah hari anda sendiri; untuk semua item atau untuk satu sahaja. Masa yang lebih pendek bertanya dahulu sebelum entri lama dipadam. Inventori boleh dibaca sendiri setiap 24 jam, jadi tiada hari yang terlepas.
- **Diagram** harga dan nilai sekarang juga menawarkan 3, 7, dan 14 hari serta 6 bulan.

### Jual seluruh inventori dengan kelajuan anda sendiri (3.2.5)

- **Anda yang menetapkan kelajuannya:** sebelum jualan dimulakan, pratonton bertanya tentang sekerap mana sebuah item ditawarkan: setiap 5, 10, 15, 30, atau 60 saat, atau angka berapa pun dari 2 saat hingga 1 jam (lalai 10). Pratonton terus menunjukkan berapa lama semuanya dan bila selesai.
- **Supaya Steam Guard boleh mengimbangi:** jika anda mahu, ambil jeda lebih panjang selepas sejumlah item, tunggu selama terlalu banyak tawaran belum disahkan, dan pilih susunannya (seperti dalam senarai, termahal atau termurah dahulu, permainan demi permainan). Mengesahkan tetap urusan anda, dalam aplikasi Steam.
- **Jeda bila-bila masa:** sebuah bar menunjukkan apa yang sudah ditawarkan, bila item berikutnya menyusul, dan berapa lama lagi. Anda boleh menjeda, meneruskan, berhenti, atau mengubah kelajuan di tengah jalan. Yang sudah ditawarkan tetap ditawarkan.
- **Android dan iPhone:** selama PC menjual, halaman utama memaparkan perkara yang sama dengan jeda, berhenti, dan kelajuan. Telefon tidak pernah memulakan jualan dan tidak pernah mengesahkannya.

## 🧩 Beli kad yang kurang (3.2.7)
Mengira berapa helai setiap kad yang masih anda perlukan hingga tahap lencana pilihan anda, kemudian membuka halaman Steam dengan jumlah yang tepat sudah terisi. Butang di sana anda tekan sendiri; program ini tidak pernah membeli apa pun.

- **Jumlah yang tepat untuk setiap kad:** untuk lencana tahap 5 anda perlu lima daripada masing-masing. Dengan 5 daripada 10 kad anda mendapat lima daripada setiap kad yang kurang dan empat daripada setiap kad yang sudah anda miliki. Salinan tambahan dan tahap yang sudah dimiliki lencana anda ditolak.
- **Satu set atau banyak sekali gus:** pilih set secara manual atau guna cadangannya, contohnya hanya set yang sudah anda mula, hanya permainan dengan jumlah jam tertentu, hanya sekian set, atau hanya hingga belanjawan tertentu. Set dengan satu kad yang sangat mahal boleh dilangkau.
- Di Steam, semak harganya kemudian tekan butang di sana. Steam memasang pesanan beli dan perlu baki yang cukup di Dompet Steam anda. Kad yang anda beli tidak dapat dijual atau ditukar selama seminggu. Pesanan beli yang masih terbuka tidak dikira di sini.
- **Di mana menemuinya:** butang “Beli kad yang kurang” dalam inventori, di antara alat percuma, dan dalam tetingkap *Inventori, lencana, dan pasaran*. “Ke troli di Steam” membuka halaman Steam dengan semuanya sudah terisi; jika tidak muat di satu halaman, halaman-halamannya menyusul satu demi satu.
- **Juga di Android dan iPhone:** “Beli kad yang kurang” di statistik dan di halaman kad dagangan. PC yang mengira, telefon membuka halaman Steam di pelayarnya, dan di sana anda perlu sudah masuk.
- **Semuanya, bukan sepuluh yang pertama sahaja:** PC kini membaca harga semua set yang sesuai sedikit demi sedikit, sama ada telefon dibuka atau tidak. PC bertanya cukup perlahan untuk Steam, jadi senarai yang panjang mengambil masa beberapa jam. Selepas dimulakan semula, PC menyambung dari tempat ia berhenti. (3.9.8)
- **Harga lama kekal kelihatan bersama tarikhnya:** dahulu harga itu hilang selepas enam jam dan kembali menjadi “harga tidak diketahui”. Troli tetap tidak pernah diisi mengikut harga lama; PC bertanya kepada Steam sekali lagi dahulu. (3.9.8)
- **Anda nampak sejauh mana kemajuannya:** PC dan telefon menunjukkan contohnya “120 daripada 507” dan memberitahu sebab sesuatu harga masih tiada. (3.9.8)
- **Siapkan dahulu yang telah dimulakan:** senarai kini hanya menunjukkan apa yang masih kurang untuk lencana seterusnya bagi setiap set, jadi 22 kad setiap set tinggal segenggam. Kiraan hingga tahap lencana yang dipilih hanya satu ketikan jauhnya. (4.0.1)
- **Susun ikut kemahuan anda:** kad kurang paling sedikit, termurah, paling banyak dimainkan atau mengikut nama, kini di telefon juga. (4.0.1)
- **Hasilnya:** halaman ini menyatakan berapa lencana, dan lebih kurang berapa wang, yang diperlukan untuk tahap Steam seterusnya, serta berapa XP yang diberi oleh semua set terbuka bersama-sama. Set yang lengkap dan kad yang masih boleh jatuh percuma dikira berasingan. (4.0.1)

## 🏅 Tahap Steam anda dan cara termurah untuk naik (3.3.5)

- **Posisi anda sekarang:** tetingkap “Tahap Steam” di tab Free Packages memaparkan tahap anda, XP anda, dan berapa yang kurang. Di sana juga tertulis dari mana XP anda berasal dan apa yang diberikan tahap lebih tinggi: lebih banyak tempat dalam senarai rakan, pameran baru setiap sepuluh tahap, dan booster pack lebih sering.
- **Cara termurah untuk naik:** pilih tahap berikutnya, kelipatan sepuluh berikutnya, atau tahap pilihan anda sendiri. Program memilih lencana yang kad kurangnya paling murah, mendahulukan yang boleh anda buat percuma dengan kad yang sudah anda miliki, dan menjumlahkan harganya.
- **Peraturan anda:** had harga untuk satu tahap lencana dan satu untuk semuanya, setinggi apa sebuah lencana boleh naik, dengan atau tanpa kad foil. Permainan yang masih memberi anda kad dilangkau kecuali anda mahu menyertakannya.
- **Tiada yang dibeli sendiri:** halaman Steam sendiri terbuka dengan kad yang kurang, dan anda yang menekan butangnya di sana. Sebelum pembelian berikutnya set itu dibaca lagi, jadi tiada yang dibeli dua kali.
- **Juga di Android dan iPhone:** halaman “Tahap Steam” di pustaka memaparkan tahap, sasaran, dan senarainya. Telefon yang boleh mengawal PC boleh menyuruhnya bertanya lagi ke Steam dan mencari set yang lebih murah. Di PC anda memilih telefon mana yang boleh melihatnya.
- Ini perlu kunci Steam Web API anda dan profil awam, dan untuk cara dengan kad juga daftar masuk anda di laman web Steam. Jika anda mahu, program menyemak secara teratur dan memberitahu anda tentang setiap tahap baru; itu mati hingga anda mengaktifkannya.
- **Tiada lagi senarai kosong tanpa sepatah kata (3.7.5):** jika jalan ke tahap berikutnya tidak menawarkan apa pun, aplikasi desktop dan aplikasi telefon kini mengatakan alasannya dan apa yang membantu, contohnya kerana lencana anda sudah selesai atau kerana permainan masih memberi kad percuma. Jika Steam merombak halamannya lagi, itu juga dikatakan.

## 🩺 Semakan Steam menyedari apabila Steam mengubah sesuatu (3.3.7)

- **Yang dilakukannya:** Steam kadang-kadang merombak halamannya tanpa mengatakan apa-apa, kemudian sebuah senarai dalam program ini tetap kosong. Tetingkap “Semakan Steam” di tab Free Packages bertanya tentang ke Steam 26 pertanyaan yang juga biasa diajukan program, dan untuk masing-masing menunjukkan sama ada jawapannya sesuai harapan dan apa yang memerlukannya.
- **Memberitahu anda apa yang sebenarnya salah:** Adakah Steam mengubah sesuatu, daftar masuk anda habis masa berlakunya, kunci Web API anda tidak diterima, profil anda peribadi, atau Steam sedang mati sebentar? Setiap baris mempunyai penjelasan dengan kata-kata mudah, dan apa yang boleh anda lakukan.
- **Laporan untuk disalin:** satu butang menyalin hasilnya sebagai teks, supaya pembaikan boleh dimulakan di tempat yang tepat. Tiada kunci, nama akaun, mahupun isi jawapan anda di dalamnya.
- **Sendiri, jika anda mahu:** program menyemak secara teratur dan memberitahu anda apabila Steam menjawab berbeza, dan sekali lagi semasa sudah berfungsi. Program baru bersuara jika semakan kedua menemui perkara yang sama, jadi tersedak pendek tetap sunyi. Ini mati hingga anda mengaktifkannya.
- **Juga di Android dan iPhone:** halaman “Semakan Steam” di pustaka memaparkan setiap baris, yang perlu diperhatikan di paling atas. Telefon yang boleh mengawal PC boleh memulakan semakan. Di PC anda memilih telefon mana yang boleh melihatnya.
- Ini hanya membaca: tiada yang dibeli, dijual, atau diubah. Pertanyaan yang perlu kunci atau daftar masuk anda dilangkau jika tiada, dan anda boleh membatalkan pilihan masing-masing.

## 💖 Senarai hajat dan alarm diskaun (0.7.5)
*Senarai hajat …* di tab Free Packages: senarai hajat anda dengan harga hari ini, diskaun, dan bila jualan murahnya berakhir. **Alarm diskaun** menyemak setiap N jam (`wishlist_check_hours`) dan menulis satu baris log apabila sebuah permainan mencapai diskaun minimum anda (`wishlist_min_discount`, lalai 50 %) atau had harga (`wishlist_max_price`). Setiap harga dilaporkan sekali.

### Harga hajat untuk senarai hajat anda (3.3.3)

- **Sebutkan harga anda:** setiap permainan dalam senarai hajat anda boleh mempunyai harganya sendiri, diskaun minimum, atau “hanya pada harga terendahnya”. Jika itu terpenuhi, anda diberitahu. Semua permainan lain mengikuti peraturan umum anda, dan permainan tertentu boleh disenyapkan.
- **Betulkah murah?** Senarainya memaparkan harga terendah di sebelah harga hari ini. Dengan kunci IsThereAnyDeal percuma anda sendiri, itu adalah harga terendah yang pernah diminta Steam; tanpa kunci, program menggunakan harga yang pernah dilihatnya sendiri.
- **Dimaklumkan sekali, dan tepat masa:** pemberitahuan di PC, di telefon, dan, jika anda mahu, di Discord dan sejenisnya, setiap tawaran sekali. Jika mahu, anda juga mendapat peringatan beberapa jam sebelum sebuah tawaran berakhir. Hingga sekarang hanya ada satu baris dalam log. Program tidak pernah membeli apa pun.
- **Juga di Android dan iPhone:** halaman “Senarai hajat dan alarm diskaun” di pustaka memaparkan harga, harga terendah, dan bila sebuah tawaran berakhir, dengan carian dan filter. Telefon yang boleh mengawal PC boleh menetapkan harga hajat di sana. Di PC anda memilih telefon mana yang melihat senarainya, dan telefon tidak menyimpan apa pun.

## 📅 Kalendar keluaran (2.8.1)
Memaparkan bila permainan dalam senarai hajat Steam anda keluaran dan memberitahu sebelum itu berlaku. Untuk beberapa permainan Steam menyebut hari yang tepat, untuk yang lain hanya bulan, suku tahun, atau tahun; yang itu ada di bawah bulan, kerana kalendar tidak pernah mengarang hari. Tidak perlu masuk, tetapi senarai hajat perlu awam atau kunci Web API dimasukkan.

- **Senarai hajat anda sebagai kalendar:** *Free Packages → Kalendar keluaran* memaparkan setiap permainan pada hari keluarannya, dengan gambarnya, bulan demi bulan atau sebagai senarai dengan kira detik. Satu klik membuka halaman gedung.
- **Memberitahu anda tepat masa:** anda mendapat pemberitahuan sehari sebelumnya, apabila sebuah permainan keluaran, semasa tarikhnya diumumkan, dan semasa tarikhnya dipindahkan. Di PC, di telefon, dan, jika anda mahu, di Discord dan sejenisnya. Permainan tertentu boleh disenyapkan.
- **Tidak pernah mengarang hari:** jika Steam hanya menyebut bulan, suku tahun, atau tahun, permainan itu diletakkan di bawah bulannya, bukan pada hari karangan.
- **Bawa serta:** semua hari yang pasti boleh disimpan sebagai fail kalendar untuk Google Calendar, Outlook, atau telefon. Tidak perlu daftar masuk, tetapi senarai hajatnya perlu awam atau kunci Web API sudah dimasukkan.

## 📰 Berita permainan anda (3.2.4)
Catatan tampalan dan berita daripada pembuat permainan anda, seperti yang diterbitkan Steam. Tidak perlu daftar masuk dan tidak perlu kunci. Steam ditanya permainan demi permainan: sering untuk yang anda mainkan, jarang untuk bakinya.

- **Satu senarai untuk semua permainan anda:** butang “Berita permainan anda” di halaman *Statistik* memaparkan catatan tampalan dan pengumuman daripada permainan yang anda miliki, terbaru dahulu. Hanya catatan tampalan, hanya yang belum dibaca, hanya permainan berbintang, atau sebuah carian. Anda membaca teksnya terus dalam aplikasi, dalam bahasa anda jika pembuatnya menterjemahkannya. Klik kanan pada permainan yang berjalan membuka beritanya sendiri.
- **Memberitahu anda apabila anda mahu:** beri bintang pada permainan kegemaran anda dan anda mendapat pemberitahuan apabila ada yang baru, di PC, di telefon, dan, jika anda mahu, di Discord dan sejenisnya. Beberapa kiriman dikumpulkan dalam satu pemberitahuan.
- **Tidak membebani Steam:** tanpa daftar masuk dan tanpa kunci. Aplikasi bertanya permainan demi permainan, paling banyak 240 kali per jam: sering untuk yang anda mainkan, jarang untuk bakinya. Dengan pustaka besar perlu satu atau dua hari hingga setiap permainan ditanya sekali. Sekerap mana dan untuk permainan mana boleh ditetapkan.
- **Android dan iPhone:** senarai yang sama terbuka daripada halaman *Pustaka* dalam aplikasi, dan setiap halaman permainan mengarah ke beritanya sendiri. Yang anda baca di satu peranti sudah terbaca di semuanya.

## 🔑 Tukarkan kunci (0.7.4)
Tampal banyak kunci Steam sekali gus; program menukarkannya satu demi satu dan mematuhi had Steam. Senarai hasil (`keys_redeemed.json`) hanya menyimpan kunci dalam bentuk **tersamar**.

## 💾 Simpanan permainan (0.7.8)
Menyenaraikan setiap permainan yang mempunyai simpanan Steam Cloud di PC ini. Sandarkan permainan yang dipilih atau semuanya sebagai ZIP, simpan N terbaru per permainan (`savegame_keep`), pulihkan sandaran mana pun. Sebelum setiap pemulihan, fail yang sekarang disandarkan dahulu. Untuk memindahkan simpanan ke PC lain: salin folder sandaran, pilih folder itu di sana, pulihkan.

**Lokasi simpanan di luar Steam Cloud (1.3.9):** dengan pangkalan data Ludusavi (manifest terbuka, dimuat turun semasa diperlukan, disimpan dalam cache, dikemas kini setiap minggu melalui ETag) tetingkap ini juga menemui simpanan di AppData, Documents, folder permainan, dan registry. Setiap lokasi disimpan secara mudah alih (`<winAppData>/…`), jadi pemulihan berfungsi di PC lain. Pilihan: permainan mana, lokasi simpanan/konfigurasi, sistem lain, Proton, registry, brek keselamatan, folder permainan tambahan – paparan dasar ditambah "Lanjutan". Lesen: Ludusavi Manifest MIT, data PCGamingWiki CC BY-NC-SA 3.0.

**Editor simpanan permainan (1.4.1):** *✏ Sunting simpanan permainan…* membuka fail simpanan daripada permainan yang dipilih dan mengubah nilai satu demi satu: JSON, INI/CFG, XML, plist, SQLite, Unity PlayerPrefs di registry, dan simpanan yang dikemas gzip/zlib dalam formatnya sendiri, selebihnya sebagai hex (cari angka dan teks, tampal byte). Hanya nilai yang diubah yang ditulis, bakinya tetap byte demi byte. Sebelum setiap penyimpanan, fail disalin ke `savegames/editor/<AppID>/` (*Buat asal* mengembalikannya); jika permainan mengubah failnya sementara itu, tiada yang ditulis. Tutup dahulu permainannya. 22 pilihan (`save_editor_*`).

**Tab utama baru *💾 Simpanan permainan* (1.4.7):** setiap permainan di pustaka anda dalam satu senarai, dengan simpanan yang dijumpai di PC ini di sebelahnya (folder Steam Cloud dan lokasi Ludusavi): sumber, fail, saiz, perubahan terakhir, dan sandaran yang sudah dibuat. Cari menurut nama atau AppID, paparkan semua permainan, hanya yang mempunyai simpanan atau hanya yang tanpa simpanan, dan susun menurut nama, perubahan terakhir, saiz, atau AppID – apa pun yang sedang idle. *✏ Sunting simpanan permainan…*, *💾 Sandarkan sekarang*, *📂 Buka folder*, dan *Paparkan lokasi* berfungsi pada permainan yang dipilih; *📄 Buka fail apa pun…* membuka simpanan yang tidak dijumpai carian. Sebelumnya editor simpanan permainan terkubur empat klik di bawah *Tetapan → Tambahan → Simpanan permainan*. *✏ Sunting simpanan permainan…* terus membuka editor untuk permainan itu, *🗂 Simpanan permainan …* membuka tetingkap sandaran dengan permainan yang sudah dipilih. Pilihannya: mencari automatik semasa tab dibuka, juga menyenaraikan simpanan daripada permainan yang tiada di pustaka, memaparkan sandaran, dan apa yang dilakukan klik dua kali (sunting, paparkan lokasi, buka folder, sandarkan). Disimpan di `config.json` (`savetab_*`).

**Simpanan permainan dengan kata-kata mudah, menu cheat, dan mod (1.5.7):**
- **Wang, bukan laluan rahsia:** wang, pengalaman, cookie, atau orb dipaparkan sebagai nilai biasa dengan butang cepat (+1 juta, ×10, Maks) dan cheat siap guna seperti “betulkan semuanya” atau “semua kemahiran”. Permainan pertama: Euro Truck Simulator 2, American Truck Simulator, Cookie Clicker, Geometry Dash, Buckshot Roulette, Farming Simulator 17.
- **🎮 Cheat & teks biasa:** butang baru di tab Simpanan permainan ini juga menyenaraikan kod, arahan konsol, dan pilihan pelancaran yang memang dimiliki permainan itu sendiri (GTA IV, Skyrim, Fallout 4, Half-Life 2 …, jumlahnya 20 permainan) dan meletakkan simpanan yang sudah tamat di tempatnya (Tomb Raider 2013, Just Cause 2).
- **Mod daripada repositori GitHub-nya sendiri:** dipasang, dikemas kini, dan dipadam dengan satu klik, yang pertama Buckshot Mod Menu. Setup hanya dimulakan jika checksum-nya sesuai dengan yang dilaporkan GitHub.
- **Hanya luar talian:** permainan dalam talian dan permainan dengan anti-cheat tetap terkunci. Setiap simpanan disandarkan sebelum diubah dan dibaca lagi selepas itu. Nilai-nilai lori sudah disemak dengan simpanan betul-betul, tetapi belum di dalam permainan yang berjalan. Pilihan: `cheats_*` di `config.json`, termasuk penerangan permainan buatan anda sendiri.

**Simpanan permainan daripada permainan yang bukan daripada Steam, simpanan registry yang lebih selamat (2.5.5):**
- **Permainan yang bukan daripada Steam:** Tab *Simpanan permainan* sekarang juga menemui simpanan daripada permainan yang anda tambah sendiri ke Steam dan daripada permainan dalam folder yang anda sebutkan. Program mencarinya dalam pangkalan data Ludusavi (kira-kira 2,700 permainan yang tiada di Steam, ditambah yang juga ada di tempat lain).
- **Permainan sendiri:** Untuk semua yang tidak dikenal senarai mana pun, masukkan nama dan pilih folder atau failnya. Menyandarkan dan memulihkan berfungsi seperti untuk permainan lain. Seluruh pemacu dan folder seperti Documents ditolak.
- **Simpanan registry dipulihkan dengan selamat:** Sebelum pemulihan, kunci registry yang ada sekarang juga disandarkan, dan pertanyaannya menyenaraikan kunci-kuncinya. Hanya kunci yang ditetapkan pangkalan data untuk permainan ini yang ditulis; semua yang lain di sandaran tetap di luar. Jika satu bahagian daripada sandaran rosak, tiada yang diubah sama sekali.
- **Tiada lagi nilai setengah-setengah:** Permainan Unity menyimpan beberapa angka dalam bentuk yang tidak biasa, yang dahulu terpotong separuh di sandaran. Sekarang disimpan byte demi byte. Pilihan baru: juga kunci untuk semua pengguna, kekalkan nilai yang lebih baru atau pulihkan tepat, had saiz. Simpanan registry daripada permainan yang berjalan melalui Proton di Linux belum dirangkumi.

### Simpanan permainan yang disandarkan sendiri (3.3.4)

- **Main, berhenti, tersimpan:** apabila anda berhenti memainkan sebuah permainan, program menyalin simpanan permainan-nya. Program membandingkannya dahulu dengan sandaran terakhir, jadi tiada yang disalin dua kali jika tiada yang berubah.
- **Mengemas sendiri:** lima sandaran automatik per permainan disimpan, atau sebanyak yang anda mahu. Anda juga boleh menetapkan umur dan had ruang yang digunakannya. Yang terbaru selalu tetap ada, dan sandaran yang anda buat manual tidak pernah dipadam olehnya.
- **Peraturan anda:** semua permainan, hanya beberapa, atau semua kecuali beberapa. Jika anda mahu, penyandaran juga berjalan apabila sebuah permainan dimulakan atau setiap beberapa minit selama anda bermain. Butang “Sandarkan yang berubah” melakukannya terus untuk semua permainan. Anda diberitahu hanya jika ada yang salah, selepas setiap sandaran, atau tidak pernah.
- **Juga di Android dan iPhone:** halaman “Simpanan permainan” di pustaka menunjukkan permainan mana yang mempunyai sandaran, daripada bila, dan sebesar mana. Telefon yang boleh mengawal PC boleh memulakan penyandaran di sana. Tiada fail yang pernah berpindah ke telefon, dan sandaran hanya dikembalikan di PC.
- Ini berfungsi selama program berjalan, untuk permainan yang anda mula melalui Steam. Di Mac, Steam tidak memberitahu permainan mana yang berjalan, jadi di sana hanya butangnya yang berfungsi. Ini mati hingga anda mengaktifkannya dalam tetapan.

## 💽 Ruang cakera & pemasangan (0.7.6)
Setiap folder pustaka Steam dengan ruang kosongnya, setiap permainan dipasang menurut saiz dan tarikh terakhir dimainkan, *Buka folder*, *Padam pemasangan di Steam*. **Baki** (cache shader, fail Workshop, muat turun terbiar daripada permainan yang sudah tiada) hanya masuk ke **recycle bin** – tidak pernah dipadam permanen, tidak pernah folder permainan.

### Permainan mana yang boleh pergi apabila sebuah pemacu penuh (3.4.0)

- **Idle bukan bermain:** Steam menulis “terakhir dimainkan: hari ini” pada setiap permainan yang di-idle. Program mengurangi idle-nya sendiri dahulu, jadi anda melihat apa yang benar-benar tidak anda sentuh selama bertahun-tahun.
- **Hanya sebanyak yang diperlukan:** anda menentukan berapa GB yang perlu kosong. Program menandakan permainan secukupnya untuk itu, mendahulukan permainan besar yang sudah lama tidak anda mainkan, dan sebelum itu mengira apa yang lupa dipadam Steam.
- **Steam yang memadam pemasangannya:** anda yang memilih, Steam bertanya sekali lagi untuk setiap permainan. Senarainya menunjukkan permainan mana yang mempunyai sandaran simpanan permainan, dan satu butang membuat yang belum ada lebih dahulu. Anda boleh meng-idle permainan tanpa memasangnya.
- **Peraturan anda:** beri amaran di bawah sekian GB atau sekian peratus pemacu; syorkan dahulu yang terbesar, yang paling lama tidak dimainkan, atau yang paling sedikit dimainkan; permainan yang baru dimainkan, baru dibeli, dan sering dimainkan tetap tinggal; permainan dan pemacu tertentu boleh dikecualikan selamanya.
- **Juga di Android dan iPhone:** halaman “Kosongkan ruang” di pustaka memaparkan setiap pemacu dan senarai yang sama. Telefon yang boleh mengawal PC boleh melindungi sebuah permainan. Tiada yang boleh dipadam pemasangannya dari telefon.
- Senarainya ada dalam tetingkap “Pemasangan dan ruang cakera” di tab “Kosongkan ruang”. Pemberitahuan tentang pemacu yang hampir penuh mati hingga anda mengaktifkannya, di bawah “Kosongkan ruang di pemacu yang penuh” dalam tetapan. Hanya idle yang dicatat program ini yang boleh ditolak.

## 🗂 Kemaskan koleksi (0.8.0, pilihan)
Membuat koleksi Steam tambahan menurut peraturan yang anda tandakan: genre, kumpulan masa bermain, dipasang, lesen percuma, pencapaian 100 %. **Secara lalai tidak berlaku apa-apa.** Koleksi anda sendiri tidak pernah disentuh – program hanya menulis koleksi dengan awalan namanya sendiri (`SIA · `). Steam perlu tertutup; sandaran dibuat dahulu, *Pulihkan sandaran* membatalkannya.

### Koleksi yang terisi sendiri menurut peraturan (1.5.3)
- **“Semua demo”, “semua dengan pencapaian 100 %”, “semua yang nilainya 90 % atau lebih”:** di *🏷 Kemaskan koleksi* setiap peraturan menjaga satu koleksi Steam tetap terisi – atau satu per genre, tag utama, nilai, jenis, tahun keluaran, atau pembangun.
- **Templat dan editor peraturan:** 16 peraturan siap guna di bawah *Daripada templat*, atau buatan anda sendiri daripada 28 syarat (jenis, genre, tag, nilai, pencapaian, masa bermain, harga, Steam Deck, koleksi sendiri …), digabungkan dengan “semua” atau “sekurang-kurangnya satu”. Saiz terkecil, “hanya 20 terbaik”, dan pengecualian ada di bawah *Lanjutan*; jumlah permainan yang sesuai dipaparkan terus.
- **Tiada apa-apa tanpa pratonton dan sandaran:** pratonton menyebutkan setiap permainan yang masuk (＋) atau keluar (−), hanya koleksi yang berubah yang ditulis, dan sandarannya dibandingkan dahulu dengan asalnya. Selama data gedung masih kurang, penulisan dikunci. Koleksi anda sendiri tidak pernah disentuh.
- **Di peraturan koleksi (1.9.0):** masa tamat, bahagian yang sudah anda mainkan, hari sejak terakhir dimainkan, dan ProtonDB adalah syarat baru, jadi “disahkan Steam Deck dan di bawah 10 jam” adalah satu peraturan. Templat baru antara lain *Dikuasai* (pencapaian 100 % dan dimainkan lebih lama daripada masa tamat) dan *Ditinggalkan* (dimulakan, tidak selesai, dan tidak disentuh berbulan-bulan). ProtonDB ditanya satu permainan setiap kali dan hanya untuk permainan yang terlepas semua syarat lain. Jawapannya disimpan. Selama sebuah nilai masih kurang, penulisan koleksi tetap terkunci, jadi tiada permainan yang terlempar keluar kerana kekeliruan. Masa tamat berasal daripada IGDB dengan kunci percuma anda sendiri atau daripada masa yang anda taip.

## 🧹 Sisa-sisa Steam
Memadam folder `shadercache` yang kosong dan kunci registry yatim daripada permainan yang sudah dipadam (aktif secara lalai, `cleanup_steam_leftovers`). Butang *Bersihkan baki Steam sekarang* dan *Mula semula Steam*.

## 👥 Akaun Steam (1.5.9)
- **Satu klik, bukan masuk semula:** *Tetapan → Akaun Steam* menyenaraikan akaun yang sudah diingat Steam di PC ini. Program menghentikan yang sedang berjalan, menutup Steam, menetapkan akaun yang lain, dan memulakan Steam lagi. Kata laluan tidak pernah dibaca, diminta, atau disimpan.
- **Setiap akaun menyimpan miliknya sendiri:** permainan yang selesai, sejarah Free Packages, tetapan masa bermain dan pencapaian, pengecualian, kunci Web API, dan daftar masuk gedung milik satu akaun dan kembali apabila anda kembali. Anda memilih apa yang diasingkan. Jika satu program bertukar, yang lain ikut.
- **Tiada yang hilang:** kedua-dua tetapan Steam disandarkan sebelum setiap pertukaran dan dikembalikan jika ada yang gagal, pertukaran yang terputus oleh ranap diselesaikan pada awal berikutnya, dan selepas itu program menyemak siapa yang benar-benar masuk.
- **Selepas bertukar** secara lalai tiada yang dimulakan; jika anda mahu, yang tadi berjalan atau yang terakhir berjalan dalam akaun itu. Di bawah *Lanjutan*: masa tunggu, jumlah sandaran, mod luar talian, mula Steam dikecilkan, paparkan nama daftar masuk (`account_*` di `config.json`).
- Tambah akaun: di Steam pilih “Tukar akaun” (bukan “Keluar”), masuk sekali, kemudian tandakan “Ingat saya”.

## 🎪 Acara Steam (1.6.2)
- **Apa yang sedang berlangsung dan apa yang masih terbuka:** *Tetapan → Acara Steam* memaparkan jualan murah Steam yang sedang berjalan, berapa item percumanya yang sudah anda miliki, apa yang dilakukan hari ini, serta tarikh jualan murah, festival, dan Next Fest berikutnya.
- **Peringatan dahulu:** secara lalai program hanya memberitahu anda, di PC ini dan di telefon, dan setiap pemberitahuan datang sekali. Jika anda membenarkannya, program menelusuri baris gilir penemuan anda setiap hari, tetapi hanya selama jualan murah memberi sesuatu untuk itu dan dengan jeda selepas setiap permainan. Program juga mengambil pelekat percuma hari itu jika jualan murahnya mempunyai.
- **Tidak pernah wang, mata, atau suara:** tiada yang dibeli, tiada mata yang digunakan, dan suara di Steam Awards tetap milik anda. Permainan daripada baris gilir selepas itu dianggap sudah dilihat. Jika Steam mengubah sesuatu, program mengatakannya dan berhenti, bukan meneka-neka.
- **Banyak pilihan** di bawah *Lanjutan*: baris gilir mana, berapa per hari, jeda, jam berapa, pemberitahuan mana, berapa hari sebelumnya (`event_*` di `config.json`). Kedua-dua program berkongsi kemajuan, jadi tiada yang dilakukan dua kali. Disemak dengan Steam simulasi; langkah yang perlu daftar masuk belum pernah berjalan dalam akaun sebenar.
- Telefon perlu aplikasi versi 1.6.2 dan memaparkan pemberitahuan dalam bahasa program PC. Pembantunya berjalan dalam tetingkap kedua-dua program, bukan dalam mod pelayan.

## 📸 Tangkapan skrin dan fail Workshop dalam satu tetingkap (1.6.3)
- **Setiap tangkapan skrin di PC ini:** disusun menurut permainan, dengan pratonton, carian, filter, dan saiz. Nama permainan berasal daripada PC anda, jadi ini juga berfungsi luar talian.
- **Memadam dengan jaring keselamatan:** Steam perlu tertutup, program bertanya dahulu, dan setiap gambar masuk ke ZIP sandaran. Satu klik mengembalikan semuanya, termasuk entrinya dalam senarai Steam.
- **Eksport dan tambah:** simpan gambar sebagai ZIP atau folder dengan nama yang mudah dibaca, atau masukkan gambar PNG dan JPG milik anda sendiri ke senarai tangkapan skrin Steam. Program tidak memuat naik atau menerbitkan apa pun, itu anda lakukan sendiri di Steam.
- **Workshop:** setiap item yang dimuat turun dengan nama, saiz, dan status: terbaru, versi lebih baru menunggu, hilang, dipadam daripada Workshop. Baki daripada permainan yang tidak dipasang lagi masuk ke recycle bin selepas bertanya.
- **Pilihan:** `shots_*` dan `workshop_*` di `config.json`. Sejauh ini hanya diuji dengan folder Steam karangan, belum dengan yang asal.

### Tangkapan skrin tersalin sendiri ke folder anda (3.3.8)

- **Tekan F12, disambung main, cari lagi:** Steam menyembunyikan tangkapan skrin dalam folder yang namanya berupa angka. Apabila anda berhenti bermain, program meletakkan salinan setiap yang baru ke folder anda, dengan nama yang mudah dibaca seperti “Half-Life 2 2026-12-28 21-04-10.jpg” dan satu folder per permainan.
- **Sekalian sandaran di cloud anda:** pilih folder yang disegerakkan Proton Pemacu, OneDrive, atau perkhidmatan lain, dan gambarnya juga hingga di sana. Program sendiri tidak memuat naik apa pun.
- **Asalnya tetap seperti asal:** folder Steam hanya dibaca, dan dalam folder anda tiada yang pernah dipadam atau ditukar. Gambar yang sudah ada di sana tidak disalin dua kali, dan salinan yang anda buang tidak kembali.
- **Peraturan anda:** semua permainan, hanya beberapa, atau semua kecuali beberapa; disusun menurut permainan, tahun, atau bulan; juga gambar yang sudah anda miliki, atau hanya yang baru. Program meninggalkan ruang di pemacu, 1000 MB kecuali anda memilih lain, dan baru bersuara jika ada yang salah.
- **Juga di Android dan iPhone:** halaman “Tangkapan skrin” di pustaka menunjukkan berapa gambar yang dimiliki setiap permainan dan berapa yang mempunyai salinan. Telefon yang boleh mengawal PC boleh menyuruh yang baru disalin. Pratonton kecil di telefon mati hingga anda membenarkannya di PC, kerana tangkapan skrin boleh memaparkan sembang atau nama.
- Ini berfungsi selama program berjalan dan mati hingga anda mengaktifkannya, di bawah “Salin tangkapan skrin secara automatik” dalam tetapan atau dalam tetingkap “Tangkapan skrin & Workshop”. Gambar daripada permainan tersembunyi dilangkau kecuali anda mahukannya.

## 🖼️ Gambar seluruh gedung Steam sejak awal (1.7.4)
- **Seluruh gedung di cakera anda:** sebuah pilihan di Tetapan memuatkan gambar semua halaman gedung Steam ke dalam satu fail. Carian gedung dan Free Packages kemudian terus memaparkan gambarnya, malah tanpa internet. Mati secara lalai.
- **Anda tahu saiznya sebelum mula:** program memuatkan beberapa gambar sebenar dan memberitahu anda berapa ruang dan masa yang diperlukan bakinya. Diukur pada Disember 2026 untuk seluruh gedung: kira-kira 12 GB dalam saiz normal, 3 GB kecil, 25 GB besar, beberapa jam di latar belakang.
- **Pilihan anda:** seluruh gedung, hanya pustaka anda, atau hanya senarai hajat anda; permainan, DLC, demo, dan lain; saiz gambar, folder, had dalam GB, kelajuan, dan jam berapa (`spic_*`). Pemuatan dijeda selama anda bermain sendiri.
- **Berhenti dan disambung:** jeda bila-bila masa, selepas mula semula pemuatan diteruskan daripada tempat berhentinya. Kedua-dua program berkongsi fail dan tidak pernah memuatkan gambar yang sama dua kali. Memadam selalu bertanya dahulu.
- **Lebih banyak memori untuk gambar:** 256 MB, bukan 64, hingga 8 GB (`qt_pic_memory_mb`).

## 🗃️ Imbas balik tahunan (1.9.8)
- **Fail pekerja PC anda:** butang *Imbas balik tahunan* di halaman statistik membuka fail dengan lima halaman: Kad tidak hadir, Giliran, Tugas, Anugerah, Rujukan. Setiap halaman boleh disimpan sebagai gambar.
- **Hanya yang terbukti:** yang dikira adalah pusingan yang tercatat dan masa pembukaan daripada Steam, tiada yang ditaksir, dan tertulis sejak hari apa datanya ada. Pada awal pertama, pusingan lama dibaca daripada log program sendiri. Jika ada beberapa akaun Steam, itu dilangkau, kerana log tidak mengatakan pusingan siapa itu.
- **Kedua-dua program mencatatnya:** permainan mana yang berjalan bila, dan bila sebuah pakej percuma dituntut, sekarang disimpan selamanya dalam satu fail kecil per tahun dalam folder data (`play_history_2026.json`). Fail itu tetap di komputer anda.
- **Enam pilihan:** contohnya jumlah permainan dalam senarai, menyembunyikan nama permainan, atau ayat biasa dan bukannya kelipan mata.

**Steam Replay (2.6.8)**

- **Halaman keenam, “Steam Replay”:** Imbas balik tahunan sekarang juga memaparkan apa yang dikira Steam sendiri: jam, permainan, pencapaian, hari berturut-turut, jam per bulan, dan permainan yang paling banyak dimainkan, di sebelah apa yang dicatat aplikasi.
- **Tiada yang ditaksir:** Steam mengira dari 1 Januari hingga 14 Disember di semua peranti anda, aplikasi hanya yang dimulakannya di PC ini. Halamannya mengatakan itu. Jika Steam tidak memberi angka, halaman memberitahu anda alasannya, dan sebuah butang membuka Replay di halaman Steam sendiri.
- **Catatan jujur:** Pembacaannya diuji dengan Replay awam betul-betul. Replay peribadi perlu daftar masuk Steam atau kunci Web API anda; itu sejauh ini hanya diuji dengan Steam simulasi.

## 🏆 Almari trofi dengan pencapaian paling jarang ditemui anda (3.4.3)

- **Yang paling jarang ditemui dahulu:** Steam hanya menunjukkan selangka apa sebuah pencapaian permainan demi permainan. “Almari trofi” meletakkan pencapaian terbuka daripada seluruh pustaka anda dalam satu senarai, dengan peratusan pemain yang mempunyai masing-masing.
- **Mata:** makin jarang ditemui, makin banyak: 1 mata untuk yang dimiliki semua orang, 100 mata di 1 %, 1000 mata di 0.1 % ke bawah. Anda juga melihat berapa yang anda miliki hingga 1 %, 5 %, 10 %, 25 %, dan 100 %.
- **Tiga senarai:** pencapaian, permainan dengan matanya dan yang paling jarang ditemui, serta yang baru ditambah. Anda boleh mencari di dalamnya dan menyimpannya sebagai jadual CSV.
- **Tanpa bantuan program ini, jika anda mahu:** suis “Hanya permainan tanpa bantuan program ini” melepasi setiap permainan tempat mod pencapaian pernah berjalan. Yang berbaki benar-benar hasil peluh anda.
- **Pemberitahuan untuk yang jarang ditemui, jika anda mahu:** anda memilih bermula daripada berapa peratus, dan sama ada untuk semua permainan atau hanya yang tanpa bantuan. Ini mati hingga anda mengaktifkannya.
- **Juga di Android dan iPhone:** halaman “Almari trofi” di pustaka memaparkan senarai yang sama dan suisnya. Telefon tidak menyimpan apa pun dari situ.
- Anda membukanya dengan butang “Almari trofi” di halaman “Statistik”. Ini perlu kunci Web API anda, dan “Butiran permainan” perlu awam di Steam. Pustaka besar ditanya sedikit demi sedikit dengan jeda; selepas itu hanya permainan dengan pencapaian baru. Permainan tertentu dan yang mempunyai ribuan pencapaian boleh dilangkau.

## 📚 Kurangkan timbunan memalukan anda (3.4.4)

- **Apa yang masih menunggu:** “Timbunan memalukan” mengisih seluruh pustaka anda ke dalam kumpulan ini: Belum disentuh, Sedang dimainkan, Terbiar, Selesai, Dikuasai, Menyerah, Tidak pernah tamat.
- **Hanya yang benar-benar anda mainkan yang dikira:** idle ditolak, dan pencapaian yang dibuka program ini tidak dikira. Permainan dengan 100 % yang tidak pernah dimainkan siapa pun tetap di timbunan.
- **Apa yang ditamatkan berikutnya:** permainan dalam susunan pilihan anda, masing-masing dengan baki masanya. Anda juga melihat berapa jam yang diperlukan seluruh timbunan dan bila habis dengan kelajuan anda sendiri.
- **Kata-kata anda yang berlaku:** anda boleh menetapkan status dan masa tamat sebuah permainan secara manual, melepasi permainan tertentu, dan menyimpan senarainya sebagai jadual CSV.
- **Pemberitahuan hanya jika anda mahu:** apabila anda menamatkan sebuah permainan, dan sekali seminggu atau sebulan tentang khabar timbunannya. Kedua-duanya mati hingga anda mengaktifkannya.
- **Juga di Android dan iPhone:** halaman “Timbunan memalukan” di pustaka memaparkan senarai yang sama. Telefon yang boleh mengawal juga boleh menetapkan status sebuah permainan. Telefon tidak menyimpan apa pun dari situ.
- Anda membukanya dengan butang “Timbunan memalukan” di halaman “Statistik”. Untuk ini tiada yang ditanya kepada Steam. Masa tamat berasal daripada IGDB dengan kunci percuma anda sendiri, atau daripada anda; tanpa itu pun senarainya tetap menunjukkan apa yang tidak pernah anda sentuh.

## 📥 Muat turun Steam dalam sekali pandang (3.4.6)

- **Apa yang sedang dimuatkan, apa yang menunggu, dan kenapa:** “Muat turun Steam” memaparkan setiap permainan yang belum terbaru dengan sejauh mana kemajuannya, kelajuannya, dan baki masanya, serta menyimpan senarai yang sudah selesai.
- **Idle tidak lagi menghalangi kemas kini anda:** kecuali anda membenarkannya di Steam, Steam tidak memuat turun selama sebuah permainan berjalan, dan bagi Steam permainan yang idle adalah permainan yang berjalan. Dengan “Idle memberi jalan untuk muat turun”, masa bermain, pencapaian, dan kad dagangan dijeda hingga semuanya dimuat turun, kemudian disambung sendiri. Ini mati hingga anda mengaktifkannya; butang “Beri jalan sekarang” melakukannya sekali.
- **PC tetap terjaga untuk itu:** PC tidak tidur sebelum Steam selesai. Apa yang berlaku selepas itu terpulang anda di bawah “Tidur PC”; jika anda mahu, muat turun sahaja juga boleh mematikannya.
- **Pemberitahuan hanya jika anda mahu:** untuk setiap permainan yang selesai atau sekali semasa semuanya ada, dan apabila Steam menahan sebuah muat turun.
- **Juga di Android dan iPhone:** halaman “Muat turun Steam” di pustaka memaparkan perkara yang sama. Telefon yang boleh mengawal boleh menyuruh idle memberi jalan atau disambung. Telefon tidak menyimpan apa pun dari situ.
- Anda membukanya dengan butang “Muat turun Steam” di halaman “Statistik”. Fail Steam hanya dibaca, tetapannya tidak pernah diubah, dan untuk ini tiada yang ditanya kepada Steam secara dalam talian. Berapa dekat paparannya mengikuti bergantung sekerap mana Steam menulis file-file itu.

## 🪦 Lihat permainan anda yang mana yang tidak dapat dibeli lagi (3.4.7)

- **Apa yang hilang daripada gedung:** “Tidak dijual lagi” menyenaraikan permainan di pustaka anda yang tidak lagi dijual Steam, dalam tiga kumpulan: Tidak dijual lagi, Halaman gedung hilang, Tidak di negara anda. Permainannya tetap milik anda dan tetap boleh anda mainkan.
- **Sejak bila:** Steam tidak mengatakan bila sebuah permainan hilang. Jadi program menyemaknya sendiri sekali sehari dan mencatat harinya. Untuk semua yang sudah hilang sebelum semakan pertama, senarainya menulis “sebelum” hari itu.
- **Tanpa alarm palsu:** sebuah permainan baru dikira jika masih hilang pada semakan kedua 12 jam kemudian. Jika gedung mengaku sebahagian besar permainan anda hilang sekali gus, tiada yang dicatat.
- **Pemberitahuan hanya jika anda mahu:** apabila sebuah permainan hilang, atau juga apabila ada yang kembali. Senarai hajat anda juga boleh dipantau, kerana yang hilang di sana tidak dapat dibeli lagi daripada Steam. Kedua-duanya mati hingga anda mengaktifkannya.
- **Juga di Android dan iPhone:** halaman “Tidak dijual lagi” di pustaka memaparkan senarai yang sama. Telefon tidak menyimpan apa pun dari situ.
- Anda membukanya dengan butang “Tidak dijual lagi” di halaman “Statistik”. Ini perlu satu pertanyaan kepada Steam untuk setiap 200 permainan, tanpa kunci atau daftar masuk. Demo, versi uji, dan alat dilangkau kecuali anda mahu melihatnya. Senarainya boleh disimpan sebagai jadual CSV.

## 🧩 Lihat DLC mana yang kurang dalam permainan anda dan berapa harganya (3.4.9)

- **Apa yang kurang:** “DLC permainan anda” menyenaraikan DLC daripada permainan anda yang tiada dalam akaun anda, dengan harga hari ini, diskaun, dan hari berakhirnya jualan murah. Anda boleh beralih antara: Semua yang kurang, Diskaun, Percuma, Baru, Permainan.
- **Selengkap apa setiap permainan:** permainan menunjukkan berapa DLC-nya yang anda miliki, dan berapa harga semua yang kurang, hari ini dan tanpa diskaun.
- **Tidak meneka-neka:** apa yang anda miliki tertulis dalam senarai lesen Steam di PC ini. Jika senarai itu tiada, halamannya mengatakan itu, bukan menyebut semuanya kurang.
- **Pemberitahuan hanya jika anda mahu:** semasa DLC baru keluaran untuk salah satu permainan anda, atau apabila ada yang diskaun, bermula dari diskaun dan hingga harga yang anda pilih. Setiap tawaran dimaklumkan sekali. Mati hingga anda mengaktifkannya.
- **Juga di Android dan iPhone:** halaman “DLC permainan anda” di pustaka memaparkan senarai yang sama. Telefon tidak menyimpan apa pun dari situ.
- Anda membukanya dengan butang “DLC permainan anda” di halaman “Statistik”. Ini perlu satu pertanyaan kepada Steam untuk setiap 200 permainan dan setiap 200 DLC, tanpa kunci atau daftar masuk. Program tidak pernah membeli apa pun: klik dua kali hanya membuka halaman gedung. Senarainya boleh disimpan sebagai jadual CSV.

## 🚀 Lihat, ubah, dan kembalikan pilihan pelancaran semua permainan anda (3.5.0)

- **Semua dalam satu senarai:** Steam menyembunyikan pilihan pelancaran seperti `-novid` di sifat setiap permainan. “Pilihan pelancaran” memaparkannya untuk seluruh pustaka anda, dengan carian dan sebagai jadual CSV.
- **Hanya diubah selama Steam tertutup:** Steam menulis failnya sendiri semasa keluar dan akan membatalkan setiap perubahan. Jadi sebuah perubahan menunggu dan ditulis sebaik sahaja Steam tertutup. Program tidak pernah menutup Steam untuk itu, dan membuat salinan failnya dahulu.
- **Tiada lagi yang hilang:** pilihan pelancaran tiada di Steam Cloud. Jika hilang di PC ini, contohnya selepas Steam dipasang semula, “Kembalikan yang hilang” meletakkannya kembali. Program mencatat setiap perubahan dengan harinya.
- **Banyak permainan sekali gus:** pilih beberapa permainan untuk menambah sesuatu, memadam sesuatu, atau menggunakan templat anda sendiri. Yang kelihatan seperti salah taip ditandakan: tanda petik yang tidak ditutup, kata yang berganda, `%command%` yang hilang.
- **Di Android dan iPhone, hanya untuk dibaca:** pilihan pelancaran boleh memulakan program apa pun, jadi tiada telefon yang boleh mengubahnya. Kata laluan dan kunci di dalamnya dihitamkan sebelum PC menghantarnya.
- Anda membukanya dengan butang “Pilihan pelancaran” di halaman “Statistik”. Tiada yang ditanya kepada Steam, semuanya berlaku dalam satu fail di PC ini.

## 👥 Berapa orang yang memainkan permainan anda sekarang (3.5.2)

- **Mengintip setiap lobi:** “Jumlah pemain” menunjukkan untuk seluruh pustaka anda berapa orang yang sedang menjalankan setiap permainan pada masa ini, dengan carian, filter, dan sebagai jadual CSV.
- **Dari sibuk hingga sepi seperti perkuburan:** setiap permainan menunjukkan berapa hidup dirinya. Permainan tanpa satu jiwa pun ditandakan, begitu juga yang seluruh komunitinya hanya PC anda yang sedang idle. Jika Steam tidak mengira sebuah permainan, itu dikatakan apa adanya, bukan dipaparkan sebagai sifar.
- **Apa yang biasa:** Steam hanya pernah memberitahu angka sekarang. Kerana itu program mencatat angka terbaik setiap hari dan, selepas tiga hari, menunjukkan sama ada lebih banyak atau lebih sedikit orang yang bermain daripada biasanya, serta angka tertinggi yang pernah dilihatnya.
- **Apabila sebuah permainan terjaga atau tertidur:** jika anda mahu, anda mendapat pemberitahuan, di PC, telefon, atau Discord. Itu baru dikira jika semakan kedua beberapa jam kemudian mengatakan perkara yang sama, kerana pukul empat pagi setiap permainan memang sepi. Mati kecuali anda mengaktifkannya.
- **Di Android dan iPhone:** senarai yang sama dengan carian dan filter, juga di demo. Permainan tersembunyi tidak ikut.
- Anda membukanya dengan butang “Jumlah pemain” di halaman “Statistik”. Tidak perlu kunci mahupun daftar masuk. Steam menjawab satu permainan per pertanyaan, jadi pustaka besar ditanya dalam bahagian kecil yang tersebar sepanjang hari; sekerap mana dan secepat mana terpulang anda.

## ☁️ Lihat simpanan permainan di Steam Cloud anda dan salin ke PC anda (3.5.3)

- **Mengintip ke dalam awan:** “Simpanan permainan di Steam Cloud” menunjukkan untuk permainan mana Steam menyimpan fail milik anda, berapa banyak dan sebesar mana, juga untuk permainan yang tidak dipasang. Dengan carian, filter, dan sebagai jadual CSV, serta senarai fail untuk setiap permainan.
- **Salinan di rumah:** satu butang meletakkan salinan ke folder di PC anda, setiap permainan dalam foldernya sendiri. Selepas itu hanya fail baru dan yang berubah yang diambil. Jika anda mahu, program melakukannya sendiri; itu mati kecuali anda mengaktifkannya.
- **Versi lama tetap ada:** apabila sebuah simpanan permainan berubah, salinan anda yang sebelumnya disimpan, secara lalai tiga daripada setiap fail. Yang hilang daripada awan tetap ada di PC anda.
- **Hanya membaca:** tiada yang diubah, dipadam, atau dimuat naik di awan. Jika pemacu terlalu penuh, penyalinan berhenti tepat masa dan memberitahu anda.
- **Di Android dan iPhone:** senarai yang sama dengan carian dan filter, juga di demo, dan butang yang menyuruh PC menyalin satu permainan atau semuanya. Salinannya selalu mendarat di PC, dan telefon tidak melihat nama fail.
- Anda membukanya dengan butang “Simpanan permainan di Steam Cloud” di halaman “Statistik”. Ini menggunakan daftar masuk web yang sudah anda siapkan untuk pakej percuma. Melihat perlu satu pertanyaan kepada Steam; menyalin perlu satu lagi untuk setiap permainan yang mempunyai sesuatu yang baru.

## 📌 Catatan, nilai, dan status milik anda sendiri untuk setiap permainan (3.5.5)

- **Tadi hingga mana, ya?** “Catatan permainan” menyimpan catatan untuk setiap permainan: di mana anda berhenti, apa berikutnya, pintu mana yang tidak boleh anda buka lagi. Dengan carian di nama dan teks, filter, permainan yang disemat di atas, dan sebagai jadual CSV.
- **Nilai anda, keputusan anda:** lima bintang dengan setengah, 1 hingga 10, atau 1 hingga 100; anda boleh menukar skalanya bila-bila masa dan tiada yang hilang. Di tempat yang sama anda menentukan sama ada sebuah permainan selesai, ditangguhkan, atau dihentikan, dan “Timbunan memalukan” terus mengetahuinya. Sebuah senarai menunjukkan apa yang anda tamatkan tetapi belum pernah anda nilai.
- **Peringatan pada masa yang tepat:** jika anda mahu, catatannya muncul apabila anda memulakan sebuah permainan, dan pada akhir anda ditanya hingga mana. Permainan yang di-idle tidak dikira. Mati kecuali anda mengaktifkannya.
- **Peribadi:** catatannya tetap dalam folder program. Steam tidak pernah melihatnya, catatan tidak ditulis ke log, dan pemberitahuan ke telefon hanya mengatakan bahawa ada catatan, bukan apa isinya.
- **Di Android dan iPhone:** baca, tulis, nilai, dan semat dari sofa, juga di demo. Jika catatannya sudah diubah di PC sementara itu, tiada yang ditulis ganti; anda diberitahu. Telefon tidak menyimpan salinan, dan anda yang memutuskan telefon mana yang boleh melihat catatannya.
- Anda membukanya dengan butang “Catatan permainan” di halaman “Statistik”, atau dengan “Catatan dan nilai” di menu sebuah permainan. Peringatan perlu tahu permainan mana yang berjalan; di tempat Steam tidak memaklumkannya, catatannya tetap berfungsi.

## 🛍️ Permainan anda daripada gedung lain, dibandingkan dengan Steam (3.5.6)

- **Saya mempunyai apa di mana?** “Permainan daripada gedung lain” menyenaraikan apa yang anda miliki di Epic, GOG, dan Amazon, dibaca daripada Epic Games Launcher, GOG Galaxy, Heroic, dan Amazon Games. Jika anda memautkan Xbox, Ubisoft, atau akaun lain di GOG Galaxy, permainannya juga ada di sana. Dengan carian, filter, jam anda, dan sebagai jadual CSV.
- **Jangan membelinya dua kali:** senarainya menandakan apa yang juga anda mempunyai di Steam dan apa yang ada dalam senarai hajat Steam anda walhal sudah anda miliki di tempat lain.
- **Jujur tentang nama:** perbandingannya menggunakan nama. Jika hanya edisinya yang berbeza, seperti “Ultimate Edition”, tertulis “mungkin”, dan remaster tetap menjadi permainan tersendiri. Jika dua permainan hanya kebetulan senama, klik kanan mengakhiri perbandingannya.
- **Pemberitahuan jika anda mahu:** apabila anda memiliki sebuah permainan dua kali, atau apabila anda sudah memiliki sebuah hajat di tempat lain. Mati kecuali anda mengaktifkannya.
- **Di Android dan iPhone:** senarai yang sama dengan carian dan filter, juga di demo. Folder tidak pernah dihantar, permainan tersembunyi tidak ikut, dan anda yang memutuskan telefon mana yang boleh melihatnya.
- Anda membukanya dengan butang “Permainan daripada gedung lain” di halaman “Statistik”. Hanya fail yang disimpan launcher di PC ini yang dibaca: tanpa daftar masuk, tanpa internet, dan tiada yang diubah di sana. Launcher yang tidak dipasang dilangkau begitu sahaja.

## 🤝 Program yang mula dan berakhir bersama permainan anda (3.5.8)

- **Para pembantu anda ikut serta:** OBS, Discord, pengurus mod, atau skrip anda sendiri mula sendiri apabila anda mula bermain, dan tertutup lagi apabila anda selesai. Selepas permainan ada penantian pendek, jadi sebuah ranap tidak menjatuhkan semuanya.
- **Rancangan tersendiri untuk setiap program:** untuk semua permainan, semua kecuali beberapa, atau hanya permainan tertentu; bersama permainan atau selepas itu (bagus untuk sandaran); dengan jeda, pilihan mula, foldernya sendiri, dan dikecilkan (Windows).
- **Menutup dengan sopan:** biarkan terbuka, minta ditutup, atau tutup dengan paksa jika perlu. Program yang sudah berjalan sebelumnya tidak pernah ditutup.
- **Hanya bermain betul-betul yang dikira:** permainan yang hanya di-idle tidak memulakan apa pun.
- **Di Android dan iPhone:** anda melihat program mana yang terbuka dan apa yang terakhir berlaku, juga di demo, dan boleh mengaktifkan atau mematikan masing-masing. Telefon tidak dapat menambah atau memulakan program, dan tidak pernah melihat fail atau folder.
- Anda membukanya dengan butang “Program untuk permainan anda” di halaman “Statistik”; “Mula bersama permainan ini” di menu sebuah permainan menetapkannya dengan cepat. Program yang meminta hak pentadbir tidak dimulakan; sejarahnya mengatakan itu.

## 🧩 Pantau dan simpan mod Workshop anda (3.5.9)

- **Lihat apa yang sedang diperbuat mod-mod anda:** “Mod Workshop” menyenaraikan setiap mod daripada Steam Workshop di PC ini: mana yang mempunyai kemas kini, mana yang berubah sejak terakhir anda main, dan mana yang hilang daripada Workshop. Dengan carian, filter, saiz, dan sebagai jadual CSV.
- **Simpan apa yang akan hilang:** semasa seorang pembuat memadam modnya, Steam cepat atau lambat juga memadamnya daripada PC anda. Jika anda mahu, program lebih dahulu menyalin mod-mod anda ke folder pilihan anda: semuanya, hanya daripada permainan tertentu, atau hanya yang baru sahaja hilang.
- **Jalan pulang selepas kemas kini yang buruk:** simpan hingga 20 versi lama daripada setiap mod, untuk hari apabila sebuah kemas kini merosakkan simpanan permainan anda.
- **Tanpa alarm palsu:** mod yang hilang baru dilaporkan selepas semakan kedua, dan jika Steam mengaku beberapa mod, sekali gus semua yang anda miliki, hilang serentak, program tidak mempercayainya. Pemberitahuan tentang mod yang hilang atau kemas kini mati kecuali anda mengaktifkannya.
- **Di Android dan iPhone:** senarai yang sama dengan carian dan filter, juga di demo. Dari sana anda boleh memulakan semakan baru atau penyalinan; failnya selalu tetap di PC, dan folder tidak pernah dihantar.
- Anda membukanya dengan butang “Mod Workshop” di halaman “Statistik”. Tidak perlu kunci dan daftar masuk. Program hanya menyalin apa yang sudah dimuat turun Steam, dan tidak mengubah apa pun dalam folder Steam.

## 📔 Buku harian tentang apa yang benar-benar anda mainkan (3.4.1)

- **Tanpa idle-nya:** Steam menjumlahkan bermain dan idle, jadi jamnya tidak banyak bermaksud di sini. Buku harian mencatat setiap permainan yang berjalan tanpa dimulakan program ini, dengan awal dan akhirnya.
- **Jam betul-betul anda, sejak hari pertama:** senarai “Jam betul-betul pustaka” menolak idle yang diketahui program ini daripada jam Steam, untuk setiap permainan dan untuk seluruh pustaka anda.
- **Empat senarai dan satu diagram:** permainan, hari, sesi, dan jam sebenar, untuk hari ini, 7 hari, 30 hari, setahun, atau semuanya, di sebelah tempoh sebelumnya yang sama panjang. Anda boleh mencari di dalamnya dan menyimpannya sebagai jadual CSV.
- **Peraturan anda:** sesi yang terlalu pendek, atau yang sebaik sahaja panjang hingga anda pasti lupa menutup permainannya, tidak dikira; jeda pendek termasuk dalam sesi; malam tadi suntuk bermain boleh dikira ke malam sebelumnya; permainan tertentu tidak ikut. Anda boleh memadam sesi, atau membiarkan yang lama dilupakan.
- **Pemberitahuan, jika anda mahu:** peringatan untuk rehat, khabar semasa had harian anda tercapai, dan ringkasan setiap minggu atau bulan. Semuanya mati hingga anda mengaktifkannya.
- **Juga di Android dan iPhone:** halaman “Buku harian bermain” di pustaka memaparkan senarai yang sama. Telefon tidak menyimpan apa pun dari situ dan tidak dapat memadam apa pun.
- Anda membukanya dengan butang “Buku harian bermain” di halaman “Statistik”; pilihannya ada di bawah “Buku harian bermain” dalam tetapan. Sesi dicatat di Windows dan Linux selama program berjalan. Di Mac, Steam tidak memberitahu permainan mana yang berjalan, jadi di sana hanya jam sebenar yang berfungsi. Idle daripada sebelum program mula mencatat tidak diketahui dan dikira sebagai bermain.

## 👥 Bandingkan dengan rakan (3.1.2)
Masa bermain anda di sebelah milik rakan-rakan Steam anda: semua jam, dua minggu terakhir, dan setiap permainan yang sama-sama anda semua miliki. Aplikasi hanya melihat apa yang dipaparkan Steam kepada semua orang; profil tertutup disenaraikan sebagai peribadi. Yang dibacanya tetap di PC ini.

- **Tiga paparan:** “Rakan” menyusun semua orang menurut jam, dengan tempat anda dan siapa yang tepat di depan dan di belakang anda. “Satu rakan” meletakkan anda di sebelah satu orang, permainan demi permainan. “Permainan demi permainan” menunjukkan tempat anda di antara semua rakan yang memiliki permainan yang sama.
- **Peraturan yang sama untuk semua orang:** jam anda sendiri ditanya dengan cara yang sama seperti milik rakan anda, jadi tiada yang mendapat keuntungan pada awal. Selama permainan berjalan, jam anda dalam senarai terus bertambah.
- **Di mana menemuinya:** butang “Bandingkan dengan rakan” di halaman *Statistik*. Aplikasi bertanya tentang rakan satu demi satu, paling banyak sekali sehari kecuali anda mahu lebih cepat. Orang tertentu boleh dilangkau, permainan tertentu juga.

## 🏅 Bandingkan pencapaian (3.2.6)
Pencapaian anda di sebelah milik rakan-rakan Steam anda: semuanya sekali gus, rakan demi rakan, dan permainan demi permainan, hingga ke setiap pencapaian. Aplikasi hanya melihat apa yang dipaparkan Steam kepada semua orang. Yang dibacanya tetap di PC ini; selain itu hanya telefon yang digandingkan yang boleh memaparkannya.

- **Tiga paparan:** “Rakan” menyusun semua orang menurut pencapaian terbuka, permainan di 100 %, atau purata kemajuan. “Satu rakan” meletakkan anda di sebelah satu orang, permainan demi permainan, dan boleh memaparkan hanya permainan tempat salah satu daripada anda semua miliki lebih banyak. “Permainan demi permainan” menunjukkan tempat anda di setiap permainan dan siapa yang mempunyai paling banyak.
- **Hingga ke setiap pencapaian:** klik dua kali sebuah permainan untuk melihat setiap pencapaian, apa yang perlu dilakukan, selangka apa di seluruh dunia, dan sejak bila masing-masing daripada anda semua miliki. Yang hanya dimiliki rakan anda ada di depan. Teks pencapaian tersembunyi tetap tersembunyi kecuali anda mahu melihatnya.
- **Tidak membebani Steam:** satu pertanyaan merangkumi hingga 100 permainan, dan selepas itu hanya permainan dengan masa bermain baru yang ditanya lagi, paling banyak setiap tiga hari kecuali anda mahu lebih cepat. Jeda, jumlah rakan, dan umur data boleh ditetapkan.
- **Di mana menemuinya:** butang “Bandingkan pencapaian” di halaman *Statistik*. Rakan dan permainan yang anda langkau di perbandingan jam juga dilangkau di sini.
- **Juga di Android dan iPhone:** “Bandingkan pencapaian” di halaman statistik aplikasi dan di halaman setiap permainan: kedudukan, satu rakan, dan setiap pencapaian sebuah permainan dengan tarikhnya. Anda memutuskan di PC telefon mana yang boleh melihatnya (`remote_friend_achievements`): seperti untuk jam, semua, yang mempunyai “Kawalan”, hanya telefon admin, atau tiada. Selama perjalanan datanya disulitkan, dan telefon tidak menyimpan apa pun dari situ.

## 🎲 Malam permainan bersama rakan-rakan Steam anda (3.6.7)

- **Apa yang boleh kita semua mainkan malam ini?** Tandakan siapa yang ikut, dan “Malam permainan” memaparkan permainan berbilang pemain seluruh kumpulan: siapa yang mempunyai, berapa jam gabungan anda semua, ulasan, dan harganya. Simpan kumpulannya, dan lain kali cukup satu klik.
- **Bukan hanya yang dimiliki semua orang:** untuk permainan dengan Remote Play Together, satu salinan cukup untuk anda semua. Permainan percuma dan permainan yang hanya belum dimiliki satu orang juga ada dalam senarai, lengkap dengan nama dan harga. Program ini tidak pernah membeli apa pun.
- **Sesuai malam anda semua:** dalam talian, co-op, saling melawan, di satu sofa, atau di rangkaian setempat; baru untuk semua atau sudah dikenal semua; menurut jam, ulasan, nama, atau harga. Jika tetap tidak sepakat, cabutan yang memutuskan, dan senarainya masuk ke sembang anda semua sebagai teks.
- **Tiada tekaan:** orang yang menyembunyikan permainannya di Steam disebutkan, tetapi tidak dikira. Gedung hanya ditanya tentang permainan, tidak pernah tentang orang. Steam tidak memberitahu berapa orang yang muat dalam satu permainan, jadi lihat halaman gedungnya sebelum anda semua memasangnya.
- **Di Android dan iPhone:** kumpulan, filter, dan cabutan yang sama, juga di demo. Di PC anda menentukan telefon mana yang boleh melihatnya (`remote_night`): sama seperti untuk jam, semua, yang mempunyai “Kawalan”, hanya telefon admin, atau tiada. Nama dihantar disulitkan, dan telefon tidak menyimpan apa pun.
- Buka dengan butang “Malam permainan” di halaman “Statistik”. Ciri ini menggunakan kunci Steam Web API percuma anda. Orang dan permainan yang anda keluarkan daripada perbandingan dengan rakan juga tidak ikut di sini.

## 🔎 Carian gedung (1.4.9)
Tab utama tersendiri selepas **📊 Statistik**: mencari di seluruh katalog Steam dalam cache (~200,000 aplikasi) secara luar talian. Tapis menurut jenis, harga, diskaun, pencapaian, skor ulasan, tarikh keluaran, platform, Steam Deck, tag, kategori, pembangun, dan penerbit – atau taip baris carian seperti `trophies>=5000 price<=2`. **Sembunyikan permainan yang dimiliki** aktif secara lalai. Preset: *5000+ pencapaian*, *permainan termurah untuk jumlah permainan* (permainan berbayar betul-betul, tanpa free-to-play, disusun menurut harga), *nilai bagus dan murah*, dan lain; simpan juga milik anda sendiri. Lajur, penyusunan, dan had hasil ada di *Pilihan paparan*; eksport sebagai CSV. Pertama kali, katalog mengambil lajur tambahannya sekali (kira-kira 25 minit di latar belakang).

**Di carian gedung (1.9.0):** dua lajur baru, *Masa tamat* dan *ProtonDB* (sebaik apa sebuah permainan berjalan di Linux dan Steam Deck). Kedua-duanya boleh disusun, ditapis di borang, dan ditaip pada baris carian, contohnya `deck:verified beat<=10` atau `proton:gold`. Butang *Muatkan masa tamat dan ProtonDB* bertanya tentang permainan daripada carian sekarang.

- **Pakej di sebelah Permainan di carian gedung:** setiap himpunan dan pakej di Steam (kira-kira 49,500) dengan jumlah permainannya, berapa yang baru untuk anda, dan harga per permainan baru. Termasuk carian siap guna seperti *Termurah per permainan* atau *Semuanya hingga 1 €*, filter, dan penyusunan. Pemuatan pertama perlu kira-kira sepuluh minit, selepas itu senarainya terus ada. (2.1.1)
- **Tandakan dan kumpulkan:** tandakan permainan dan pakej di kedua-dua senarai, contohnya semua yang harganya 49 sen, dan *Masukkan ke troli* meletakkannya bersama-sama ke troli Steam anda. Sebelumnya anda melihat senarainya dengan harga hari ini. Yang sudah anda miliki, yang sudah ada dalam troli, atau yang ada di pakej yang ditandakan akan dilangkau.
- **Program tidak pernah membayar:** program hanya mengisi troli. Anda sendiri yang menyelesaikan pembelian di halaman Steam.
- **Catatan jujur:** memuatkan pakej dan harga diuji dengan Steam yang asal. Mengisi troli akaun yang sudah masuk sejauh ini hanya diuji dengan Steam simulasi.

- **Katalog pakej:** pilihan cache mempunyai blok baru di bawah katalog Steam. *Simpan seluruh katalog pakej dalam cache* bertanya tentang setiap nombor pakej yang ada ke Steam dan menyimpan jawapannya di `steam_cache.db`: nama, harga, isi, dan diskaun daripada semua yang ada di gedung, ditambah apa yang diungkapkan Steam tentang pakej di luar gedung. Tentang banyak di antaranya Steam hanya mengatakan bahawa pakej itu ada. (2.1.9)
- **Dengan kelajuan anda:** anda memulakan, menjeda, dan menyegar semulanya berasingan daripada yang lain. Pusingan pertama perlu kira-kira lima hingga enam jam; selepas jeda atau mula semula, pusingan diteruskan di tempat yang sama. Ini mati hingga anda mengaktifkannya, dan anda memilih sebanyak mana yang dimuatkan.
- **Tetap segar sendiri:** pakej yang disebut dalam senarai perubahan Steam ditanya lagi dalam kiraan minit. Di atas itu ada pusingan pendek menurut peraturan dalam jadual cache dan satu pusingan lengkap setiap 30 hari. Penyegaran semula tidak pernah memadam apa pun.
- **Termasuk carian pakej:** selama katalog aktif, carian pakej menggunakan senarainya dan tidak lagi memuatkan senarainya sendiri.

## 🔎 Cari di setiap lajur (0.5.9)
Setiap jadual mempunyai kotak carian per lajur: teks, `!word` (tanpa), `>20`, `<5`, `5..10`, `a | b` (atau).

## Khabar ke Discord, Telegram, dan lain (2.6.0)

Semuanya mati hingga anda mengaktifkannya, dan anda menggunakan akaun anda sendiri; tiada perkhidmatan bersama di antaranya. Discord dan Telegram boleh membaca apa yang dihantar ke sana. Alamat dan token disimpan disulitkan dan tidak pernah muncul dalam log.

- **Empat tempat lagi untuk khabar anda:** Discord, Telegram, Home Assistant, dan webhook mana pun milik anda sendiri (n8n, Node-RED, Slack …). Permainan yang selesai, penghentian, pakej percuma, acara Steam, internet terputus, dan laporan pagi pergi ke sana, juga tanpa telefon.
- **Setiap orang menggunakan aksesnya sendiri:** tiada perkhidmatan bersama di tengahnya, dan semuanya mati hingga anda mengaktifkannya. Alamat dan token disimpan disulitkan dan dihitamkan dalam log.
- **Setiap tempat mempunyai peraturannya sendiri:** pemberitahuan mana, dengan atau tanpa nama permainan, senyap atau tidak. Jam tenang, pengumpulan, dan had harian berlaku untuk semuanya. Home Assistant dan alamat anda sendiri juga boleh mendapat tanda hidup secara teratur.
- **Uji dahulu, percaya kemudian:** setiap tempat mempunyai butang uji dan mengatakan dengan kata-kata mudah apa yang salah. Chat Telegram dijumpai dengan satu tekan butang. Jika satu perkhidmatan tersekat, yang lain dan permainannya tetap jalan.

### Discord

1. Di Discord: klik kanan saluran anda → Sunting Channel → Integrations → Webhooks → New Webhook.
2. Salin URL webhook dan tampal di atas.
3. Hantar percubaan, kemudian aktifkan.

### Telegram

1. Di Telegram, tulis /newbot ke @BotFather, pilih nama, dan tampal tokennya di atas.
2. Buka bot baru anda, ketik Start, dan tulis apa sahaja kepadanya.
3. Tekan “Cari chat saya”, hantar percubaan, kemudian aktifkan.

### Home Assistant

1. Di Home Assistant, buka profil anda → Security → buat token akses jangka panjang dan tampal di atas. Cara “webhook” tidak perlu token, hanya ID daripada pencetus webhooknya.
2. Hantar percubaan, kemudian aktifkan.
Sebagai peristiwa (steam_idle_message) atau webhook, automasi anda boleh bertindak balas terhadap jenis, tajuk, dan teks.

### Alamat anda sendiri (webhook)

Untuk semua yang lain yang menerima webhook, seperti n8n, Node-RED, Slack, Mattermost, atau skrip buatan anda sendiri. Di luar rangkaian rumah anda, alamatnya perlu diawali https.

## 🌐 Pelanjutan pelayar yang menunjukkan di halaman Steam sejauh mana sebuah permainan di sini (2.7.8)

- **Kotak di halaman permainan:** di gedung, di komuniti, dan di halaman kad dagangan anda melihat jam, sasaran, pencapaian, dan sama ada permainannya sedang berjalan. Satu klik memulakan atau menghentikannya. Jika permainan itu ada dalam senarai percuma anda, kotaknya mengatakan itu.
- **Tanda kecil pada gambar:** di carian, dalam senarai, dan di halaman awal, setiap permainan daripada pustaka anda membawa jamnya. ▶ = berjalan, ✓ = sasaran tercapai.
- **Harga dan harga terendah (3.2.3):** di halaman gedung sebuah permainan yang belum anda miliki, kotaknya menunjukkan harga hari ini, harga terendah sepanjang masa beserta harinya, dan sejauh mana jaraknya. Di harga terendah, kotaknya menjadi hijau. Ini perlu kunci IsThereAnyDeal percuma anda sendiri dalam tetapan harga program.
- **Tanpa kunci:** kotaknya menunjukkan harga terendah yang dilihat program sendiri, dan sejak bila program memantaunya. Program tidak mengaku bahawa itu yang terendah sepanjang masa.
- **Boleh ditetapkan:** matikan dalam program atau di pelanjutan, paparkan juga untuk permainan yang anda miliki, dan pilih berapa dekat dengan harga terendah kotaknya menjadi hijau.
- **Berapa nilai barang anda (3.6.4):** di carian pasaran dan dalam inventori anda, tanda kecil pada setiap item menunjukkan berapa yang anda terima selepas kos dan berapa banyak yang anda miliki. Nilainya diambil daripada yang sudah diketahui program, jadi halaman penuh pun tidak menambah satu permintaan pun ke Steam. "≈" bermaksud nilai anggaran daripada senarai seluruh pasaran.
- **Item yang halamannya terbuka:** harga, yang anda terima selepas kos, jumlah yang anda miliki, perubahan selama 30 hari dan setahun, julat setahun terakhir, dan jualan 24 jam terakhir.
- **Inventori anda:** halaman inventori menunjukkan berapa item yang anda miliki dan berapa hasilnya selepas kos.
- **Lencana:** di halaman lencana, satu klik mengambil kos kad yang kurang untuk tahap berikutnya dan untuk tahap tertinggi. Butang berikutnya membuka halaman pembelian milik Steam sendiri, mengandungi kad-kad itu.
- **Hanya melihat:** pelanjutan tidak pernah membeli, menjual, atau mengesahkan apa pun, itu anda lakukan sendiri di Steam. Setiap bahagian boleh dimatikan, dan anda memilih jumlah mana yang dipaparkan pada tanda dan bermula daripada jumlah berapa tanda itu muncul.
- **Ikon di pelayar:** menunjukkan berapa permainan yang sedang berjalan. Klik untuk melihatnya, menghentikannya satu demi satu, dan memulakan atau menghentikan masa bermain.
- **Cara mendapatkannya:** Tetapan → Pelanjutan pelayar → “Siapkan pelanjutan” menunjukkan ketiga langkahnya. Ini berfungsi di Chrome, Edge, Brave, Opera, Vivaldi, dan Firefox. Pelanjutannya belum ada di gedung pelayar, jadi anda memuatkannya daripada sebuah folder; selepas program dikemas kini, pelanjutan mengemas kini dirinya sendiri. Firefox melupakannya semasa ditutup.
- **Peribadi:** pelanjutan hanya bercakap dengan program di PC yang sama, dengan kuncinya sendiri. Pelanjutan tidak melihat kata laluan mahupun daftar masuk Steam anda dan tidak dapat membuka pencapaian. Jika anda mahu, pelanjutan hanya boleh melihat.

## 🔤 Pilih fon anda: 60 sudah disertakan, lebih daripada 1,800 lagi sesuai permintaan (3.6.1)

- **Setiap bahagian dengan fonnya sendiri:** di “Paparan” → “Fon” anda memilih dengan apa teks, tajuk, senarai, dan kod ditulis. Tetingkapnya terus berubah, dan satu klik mengembalikan fon yang biasa.
- **Senarai yang sanggup menghadapi ribuan:** setiap nama ditulis dengan fonnya sendiri, malah sebelum anda memuatkannya. Cari dan tapis menurut jenis, asal, dan tulisan, dan cuba ayat anda sendiri dalam saiz apa pun.
- **Muatkan hanya yang anda suka:** 60 keluarga fon datang bersama program. Lebih daripada 1,800 fon percuma daripada Google Fonts boleh dimuatkan satu demi satu dengan “Muatkan”, selalu disemak dan dengan lesennya.
- **Koleksi anda sendiri:** dengan “Folder sendiri” anda menunjukkan folder fon anda kepada program. Folder itu hanya dibaca, tiada yang diubah atau disalin di dalamnya.
- **Tiada kotak kosong:** apa yang tidak dapat ditulis sebuah fon, seperti Arab, Hindi, atau Jepun, ditulis oleh fon lain yang sesuai. Untuk 19 tulisan, fon Noto kecil ikut serta kalau-kalau sistem anda tidak mempunyai.

## 🎲 Dadu fon: fon lain setiap beberapa minit, jam, hari, minggu, atau bulan (3.6.6)

- **Kejutan dijadualkan:** dengan “Tukar fon secara rawak” di “Fon”, tetingkap mengundi fon baru setiap 20 minit, setiap 3 hari, atau sebulan sekali, terpulang anda. Awalnya ciri ini mati.
- **Peraturannya daripada anda:** pilih fon mana yang ikut (lalai, kegemaran, yang ada di PC ini, atau semua), jenisnya, dan sama ada semuanya bertukar, hanya tajuk, atau setiap bahagian sendiri-sendiri. Tiada fon yang muncul dua kali sebelum semua mendapat bahagian giliran.
- **Selalu ada jalan pulang:** “Kembalikan fon saya” di pemberitahuan, di menu tray, atau Ctrl+Shift+F terus mengembalikan fon milik anda. Butang-butang itu selalu ditulis dengan fon biasa, malah jika dadunya mendapat hieroglif.
- **Tidak mengganggu:** hanya fon yang boleh menulis bahasa anda yang ikut, tiada yang dimuat turun daripada internet, dan pertukaran menunggu selama anda menaip, menatal, atau menjawab pertanyaan. Idling sama sekali tidak terjejas.
- **Cuba fon dengan teks anda sendiri:** di “Fon”, teks uji anda boleh dipaparkan di setiap baris senarai (“Juga dalam senarai”), dengan contoh siap guna untuk huruf dan aksara yang serupa seperti 0 dan O. Beri bintang pada yang terbaik.
- **Halaman tersendiri:** tetapan sekarang diakhiri dengan “Fon” dan di bawahnya “Bahasa”. Bahasa diambil dan dipadam terus di sana, tanpa tetingkap lain, dan dialek akan mempunyai senarai sendiri.
