# Masa bermain ⏱

## Masa bermain disusun daripada bar, di halamannya sendiri (3.1.7)

Rancangan terdiri daripada blok yang berjalan satu demi satu. Setiap blok menentukan permainan mana, berapa lama, dan dengan susunan apa.

- **Permainan yang mana?** Semua permainan / Permainan berbayar / Permainan percuma
- **Berapa lama?** Tetap: hingga setiap permainan mempunyai … jam / Rawak: setiap permainan mempunyai jamnya sendiri dari … hingga … / Setiap permainan … jam, berapa pun yang sudah ada / Hingga harga per jam cukup rendah / Harga per jam, permainan tanpa harga nilainya tetap / Selama yang diperlukan untuk menamatkan permainan / Hanya beberapa minit, supaya tiada yang tetap “belum pernah dimainkan” / Hingga saya hentikan
- **Kemudian apa?** Blok berikutnya baru selepas semua selesai / Blok berikutnya terus menggunakan tempat kosong

- **Bar, bukan senarai tetapan yang panjang:** apa yang berjalan, berapa lama, dan dalam susunan apa sekarang ditetapkan di halaman Masa bermain itu sendiri. Sebuah rancangan terdiri daripada bar-bar yang berjalan satu demi satu, contohnya: permainan berbayar hingga 36 hingga 384 jam dahulu, kemudian setiap permainan percuma hingga 10 jam. Anda boleh menyimpan beberapa rancangan dan bertukar di antaranya.
- **Jam rawak yang kelihatan betul-betul:** setiap permainan mendapat sasarannya sendiri di antara dua angka pilihan anda, dari 1 minit hingga 1 juta jam. Sebuah rangkaian saraf kecil yang belajar daripada masa bermain betul-betul yang membaling dadunya: kebanyakan permainan tetap di dekat ujung bawah, beberapa menjadi kegemaran. Rangkaian itu juga mengenali masa bermain yang biasa daripada 4,623 permainan. Semuanya ada di dalam program, tiada yang ditanya ke internet.
- **Susunan baru:** kemajuan terbanyak dahulu, dikira dalam peratus daripada sasaran.
- **Tetapan anda ikut pindah dengan sendirinya:** awal pertama mengubahnya menjadi rancangan yang melakukan perkara yang sama seperti sebelumnya. Fail lamanya tetap di sebelahnya sebagai `config.before-plans.json`. Setiap akaun Steam mempunyai dadunya sendiri.
- **Android dan iPhone:** bar yang sama terbuka daripada halaman Masa bermain dalam aplikasi.

## Sembunyikan permainan tertentu di setiap senarai (3.2.2)

- **Tak kelihatan:** klik kanan sebuah permainan dan pilih “Sembunyikan permainan”. Permainan itu hilang daripada senarai, dan selama beberapa saat satu klik mengembalikannya. Sebuah baris di bawah senarai mengatakan berapa permainan yang tersembunyi dan membuka halaman tempat anda menyembunyikan atau memaparkan banyak sekali gus.
- **Terus berjalan:** permainan yang tersembunyi tetap idle dan tetap dikira di jumlah. Itulah bezanya dengan senarai pengecualian, yang menghentikan sebuah permainan tetapi tetap memaparkannya.
- **Pilihan anda:** sembunyikan hanya di beberapa tempat (masa bermain dan pencapaian; statistik, laporan, dan alat; simpanan permainan, tangkapan skrin, dan Workshop; telefon, suara, dan AI), paparkan permainan tersembunyi selama berjalan, biarkan permainan tersembunyi sepenuhnya, atau keluarkan daripada jumlah. Setiap akaun Steam mempunyai permainan tersembunyinya sendiri.
- **Android dan iPhone:** ketik sebuah permainan, kemudian “Sembunyikan permainan”. Halaman *Senarai* menunjukkan berapa yang tersembunyi dan mengembalikan satu atau semuanya.

## Cara kerjanya

Untuk setiap permainan, program memulakan sebuah proses pembantu kecil yang tidak kelihatan. Pembantu itu mengatakan kepada Steam "saya permainan 12345" melalui pustaka milik Steam sendiri – Steam memaparkan permainan itu sebagai *berjalan* dan mengira masa bermain. Permainan yang sebenarnya tidak pernah dimulakan, tiada yang dimuat turun, malah permainannya tidak perlu dipasang.

Seperti jaket di kerusi kafe: kerusinya dianggap terisi, walhal tiada yang sedang makan.

## Permainan mana yang berjalan?

Baris gilirnya mengandungi seluruh pustaka anda – permainan yang dibeli, lesen percuma, aplikasi/alat yang dipasang, dan AppID yang anda tambah manual – **dikurangi**:

- permainan yang sudah mencapai **sasaran masa bermain**,
- permainan di **senarai pengecualian** (secara lalai anti-cheat/berbilang pemain),
- permainan yang mungkin masih boleh **dikembalikan dananya** (perlindungan bayaran balik, lihat di bawah),
- permainan yang anda langkau dengan klik kanan.

- **Tab di atas senarai masa bermain:** *Semua*, *Berbaki*, *Selesai*, dan *Dilangkau*, masing-masing dengan jumlah permainannya, sama seperti Pencapaian dan Free Packages.
- **Selalu terus:** permainan yang mencapai sasarannya pindah sendiri dari *Berbaki* ke *Selesai*. Susunan yang dipilih tetap, dan Masa bermain serta Pencapaian masing-masing mengingat tabnya sendiri.

## Sasaran dan had

| Tetapan | Maksud |
|---|---|
| Sasaran masa bermain (`skip_above_hours`) | setiap permainan berjalan hingga mempunyai jam sebanyak ini (ditambah ~6 minit sandaran), kemudian berhenti. `0` = tanpa sasaran |
| Jam per permainan (`hours_per_game`) | had atas untuk satu pusingan, `0` = tanpa had |
| Permainan sekali gus (`max_parallel`) | 1–32, lalai 30 |
| Susunan (`playtime_order`) | baki jam paling sedikit dahulu (lalai), baki paling banyak, nama A–Z / Z–A, rawak |
| Mod sasaran (`target_mode`) | `hours` = satu sasaran tetap, `price` = per permainan hingga **harga per jam**-nya mencapai sasaran (sejak 0.8.3) |

**Harga per jam (0.8.3):** permainan yang harganya 0.49 € berjalan hingga 0.49 € ÷ jam dibulatkan menjadi 0.00 € → 98 jam. Had atas (`price_max_hours`) menjaga supaya permainan mahal tidak perlu ribuan jam. Sumber harga: harga Steam normal, harga sekarang, harga terendah sepanjang masa (IsThereAnyDeal, kunci percuma sendiri), atau harga anda sendiri (klik kanan › *Tetapkan harga sendiri*, atau import CSV).

**Gabungan (1.0.8):** `target_mode` = `combo` meng-idle permainan yang mempunyai harga hingga sasaran harga per jam dan semua yang tanpa harga (permainan percuma, aplikasi, alat) hingga sasaran masa bermain tetap. Dengan sasaran masa bermain 0 hanya permainan dengan harga yang berjalan.

**Idle selama yang diperlukan orang untuk menamatkan permainan (1.6.4, `target_mode` = `beat`):** Setiap permainan berjalan hingga mempunyai masa yang diperlukan orang untuk menamatkannya: cerita, cerita dengan tambahan, atau 100 %. Peratusan, jam tambahan, serta had bawah dan atas menyesuaikannya. Daripada IGDB, pangkalan data permainan milik Twitch, dengan kunci percuma anda sendiri, atau daripada anda: klik kanan sebuah permainan atau import fail CSV. Masa anda sendiri selalu menang. HowLongToBeat tidak membiarkan program membaca masanya, jadi menu klik kanan hanya membuka cariannya di pelayar.

**Perubahan terus (1.0.8):** keempat jenis sasaran (masa bermain tetap, tanpa akhir dengan kedua-dua nilai 0, harga per jam, gabungan) boleh ditukar selama Masa bermain berjalan; program bertanya dahulu kemudian hanya memulakan semula permainan berjalan yang baki masanya berubah.

## Tempat bersama (masa bermain + pencapaian) (1.6.6)

Masa bermain mengisi semua tempat. Jika permainan dengan pencapaian baru menunggu, permainan masa bermain dijeda sebanyak yang diperlukan, pencapaiannya dibuka, kemudian tempatnya dikembalikan. Kedua-dua mod perlu berjalan.

- **Mati secara lalai, semuanya boleh ditetapkan:** jumlah tempat, permainan mana yang memberi tempat (secara lalai yang paling jauh daripada sasarannya), bermula daripada berapa permainan yang menunggu, perlindungan untuk permainan yang hampir selesai, secepat mana tempatnya kembali, dan had tambahan untuk pusingan buka pencapaian yang lambat. Beberapa permainan pencapaian sekali gus meminjam tempat sebanyak itu. Permainan yang dijeda diteruskan lebih dahulu (`slot_share*` di `config.json`).
- Jika permainan yang menunggu itu sendiri sedang di-idle, permainan itu menggunakan tempatnya sendiri.
- Semua 32 tempat digunakan: permainan yang anda mula sendiri tidak mencatat masa bermain. Turunkan angkanya atau aktifkan jeda apabila anda bermain.

### Permainan yang tepat memberi tempat untuk Pencapaian (2.2.7)

- **Permainan yang hampir selesai tidak lagi menunggu:** selama Masa bermain meminjamkan tempat ke Pencapaian, sekarang selalu permainan yang paling jauh daripada sasarannya yang dijeda. Selepas mula semula, contohnya kerana kemas kini, permainan yang tinggal beberapa minit boleh menunggu sementara permainan yang masih mempunyai banyak jam terus berjalan. Sekarang kedua-duanya bertukar tempat, dan permainan yang dijeda disambung lebih dahulu sebaik sahaja ada tempat kosong. Permainan yang anda mula manual mengekalkan tempatnya.
- **Lalai untuk semua orang:** *Paling jauh daripada sasarannya* adalah lalai untuk permainan yang memberi tempat, juga untuk pemasangan baru. Jika anda memilih permainan lain atau susunan lain dalam tetapan, itu tetap seperti adanya dan tiada yang ditukar.

## Senarai main dan hanya permainan berbayar (2.0.8)

Sebuah senarai main memuatkan hingga 32 kegemaran. Satu butang memulakannya, dan semuanya berjalan hingga anda menghentikannya. Steam mengira paling banyak 32 permainan sekali gus.

- **Senarai main:** masukkan hingga 32 permainan kegemaran ke dalam senarai bernama, tekan satu butang, dan permainan itu berjalan hingga anda menghentikannya. Senarai sebanyak yang anda suka; klik kanan pada sebuah permainan menambahnya ke salah satunya.
- **Hanya permainan berbayar:** Masa bermain kemudian hanya mengambil permainan yang mempunyai harga, di Steam atau yang anda masukkan. Permainan percuma, tajuk tanpa harga, dan permainan pinjaman daripada keluarga tetap di luar.
- **Pilihan anda:** daripada berjalan hingga anda menghentikannya, sebuah senarai juga boleh berjalan hingga jumlah jam tertentu per permainan. Susunan, jumlah permainan sekali gus, dan senarai pengecualian boleh ditetapkan untuk setiap senarai. Anda boleh bertukar selama permainan berjalan.
- **Yang berjalan:** *Seluruh pustaka* / *Hanya permainan berbayar* / *Senarai main* → *Sunting senarai main …* → *Mulai ini sekarang*
- **Berapa lama:**
  - hingga anda menghentikannya
  - hingga setiap permainan mempunyai X jam
  - X jam per permainan, kemudian berhenti
  - sasaran daripada tetapan
- **Jalankan juga permainan daripada senarai pengecualian:** Hati-hati: senarai itu mengandungi permainan dalam talian dengan perlindungan daripada cheat, seperti Counter-Strike 2. Permainan itu tetap di luar kecuali anda mahukan sebaliknya.

## Permainan percuma dan berbayar di-idle satu demi satu, dan anda memilih senarai pertamanya (3.0.3)

- **Dua jadual, satu di atas yang lain:** di “Yang berjalan” sekarang ada “Permainan percuma dahulu, kemudian permainan berbayar” dan “Permainan berbayar dahulu, kemudian permainan percuma”. Setiap jenis mempunyai jadualnya sendiri, kedua-duanya tidak pernah dicampur. Yang bawah baru mulai masa yang atas selesai. Susunan yang anda pilih, contohnya yang paling dekat ke sasaran dahulu, berlaku di dalam setiap jadual.
- **Hanya satu jenis:** “Hanya permainan percuma” adalah yang baru, di sebelah “Hanya permainan berbayar”.
- **Mainkan setiap permainan beberapa minit:** tiada permainan yang tetap “belum pernah dimainkan”. Masing-masing berjalan hingga mempunyai 5 minit, kemudian yang berikutnya mula. Minitnya anda tetapkan sendiri (1 hingga 600) di Tetapan → Masa bermain, dan ini berfungsi untuk permainan percuma sahaja, permainan berbayar sahaja, atau satu jenis selepas yang lain.
- **Senarai yang terus anda inginkan:** Tetapan → Umum → “Senarai pertama di sebuah paparan” menentukan tab mana yang dipilih apabila anda beralih ke Masa bermain, Pencapaian, atau Free Packages. Awalnya “Semua”, pilih “Berbaki” dan anda tidak perlu mengklik ke sana lagi. Setiap paparan boleh berbeza, dan aplikasi telefon mengikutinya.
- **Peraturan anda sendiri:** pilih di mana tempat permainan tanpa harga dan permainan pinjaman daripada keluarga, dan sama ada jadual bawah boleh menggunakan tempat yang dibiarkan kosong oleh yang atas. Garis di antara kedua-dua jadual boleh dianjak.

## Main apa hari ini? (2.8.0)

Dadu memilih sesuatu daripada pustaka anda sendiri, supaya anda sekali-sekala bermain, bukan hanya idle. Anda yang menentukan apa yang boleh keluar.

- **Dadu yang menentukan:** butang baru di halaman Masa bermain mengundi satu hingga enam permainan secara rawak dan memaparkan gambar, jam sendiri, masa tamat, dan ulasan. Dari sana anda bermain atau memasang, membuka halaman gedung, meng-idle permainannya, atau memasukkannya ke senarai main. “Jangan lagi” menyingkirkan sebuah permainan selamanya.
- **Hanya bermain betul-betul yang dikira:** masa yang di-idle program ini ditolak. Jadi permainan dengan 100 jam idle yang tidak pernah anda lihat tetap dikira sebagai “tidak pernah sungguh dimainkan”.
- **Anda yang memperdaya dadunya:** permainan baru, yang sudah dimulakan, atau yang terlupakan, sendirian atau bersama, genre, masa tamat, ulasan, dipasang atau tidak. Di “Lanjutan” ada apa yang lebih sering muncul, berapa lama sebuah cadangan tidak diulang, dan syarat sendiri seperti di peraturan koleksi.
- **Baik untuk diketahui:** masa tamat perlu kunci IGDB percuma anda sendiri. Permainan yang butirannya tiada hanya ikut jika diminta. Hanya pusingan idle yang dicatat program ini yang boleh ditolak, bukan daripada alat lain.

## Mod pemusnahan diri (2.6.6)

- **Seluruh pustaka sekali gus, betul-betul:** *Masa bermain → Yang berjalan → Mod pemusnahan diri*, atau butang merah di halaman pertama aplikasi telefon. Amaran merah menyala menunjukkan berapa permainan untuk anda, dan “Mula” tetap terkunci sekurang-kurangnya 120 saat, di PC dan di telefon. PC mengukur masanya sendiri.
- **Log yang selamat daripada ranap:** Setiap baris terus masuk ke cakera: setiap permainan yang mula, ditambah memori, pemproses, dan handle setiap saat. Selepas ranap, aplikasi menunjukkan berapa lama PC anda bertahan, berapa permainan yang berjalan, dan mana yang terakhir.
- **Jaring keselamatannya:** Sebelum mula, aplikasi menyalin tetapan, senarai, dan pangkalan data. “Hentikan semuanya” selalu berfungsi, juga dari telefon. Mod ini tidak pernah mula atau diteruskan sendiri selepas ranap, mula semula, atau kemas kini, dan tidak membuka pencapaian.
- Ini bukan simulasi. Masa bermain anda mungkin tersimpan, tetapi PC boleh membeku atau ranap dengan skrin biru. Simpan semuanya dan tutup semua program lain SEBELUM anda mula. Steam diketahui mengira 32 permainan sekali gus. Adakah lebih daripada itu dikira, belum terbukti. Permainan yang anda kecualikan, pinjam, atau masih boleh anda kembalikan dananya tetap di luar.

### Mod pemusnahan diri: permainan dipasang betul-betul, dan tiada telefon yang boleh memulakannya (3.0.2)

- **Sekarang juga betul-betul:** di “Jenis pemusnahan diri” anda memilih apa yang dimulakan: “Seluruh pustaka idle” (seperti sebelumnya), “Semua permainan dipasang, betul-betul”, atau “Kedua-duanya: yang dipasang betul-betul, bakinya idle”. Permainan betul-betul terbuka dengan tetingkap, grafik, dan suara. Menghentikan akan menutupnya, jika perlu dengan paksa: kemajuan yang tidak disimpan akan hilang.
- **Tiada telefon yang boleh memulakannya, malah telefon admin pun tidak:** begitulah lalainya. Bukannya amaran merah, telefon memaparkan halaman hijau: “Fuh, anda beruntung! Anda tidak dapat memulakan mod ini dari jauh. PC anda tetap hidup.” Hanya PC yang boleh membenarkannya, dengan “Telefon boleh memulakan mod ini”. Menghentikan selalu berfungsi.
- **Jika anda membenarkannya, kedua-duanya memberi amaran:** amaran merah di telefon tetap seperti sebelumnya. PC juga memaparkannya, dengan nama telefonnya, pembilang masa, dan butang “Jinakkan”.
- "Betul-betul" maksudnya: Steam memulakan permainan seolah-olah anda mengklik Main. Program, alat, dan permainan yang masih perlu kemas kini tidak ikut, begitu juga semua yang ditahan oleh perlindungan. Permainan yang berjalan melalui launcher lain mungkin perlu anda tutup sendiri.

## Anda memulakan permainan ke-33 sendiri (1.9.9)

- **Anda memulakan permainan ke-33 sendiri:** Steam mengira paling banyak 32 permainan sekali gus. Jika idle menggunakan semuanya dan anda memulakan satu lagi, pemberitahuan Windows, aplikasi telefon, dan log sekarang memberitahu anda, kerana permainan anda sendiri mungkin tidak mendapat masa bermain.
- **Beri tempat (pilihan):** jika anda mahu, permainan idle yang paling jauh daripada sasarannya menyingkir. Permainan itu mengekalkan jamnya dan disambung sebaik sahaja anda menutup permainan anda. Permainan mana yang pergi, bermula daripada berapa permainan, secepat mana, dan sekerap mana anda diberitahu: semuanya boleh ditetapkan.
- Steam mengira paling banyak 32 permainan sekali gus, jadi permainan yang anda mainkan mungkin tidak mendapat masa bermain. Windows boleh menahan mesej selama permainan skrin penuh berjalan; mesejnya kemudian ada di pusat pemberitahuan.
- “Jeda semasa saya bermain permainan sendiri” aktif: semua permainan idle memang dijeda.

### Tetap 32 permainan apabila anda memulakan satu sendiri (2.1.7)

- **Tempat dengan sendirinya:** jika anda memulakan sebuah permainan selagi semua 32 tempat terisi, permainan idle yang paling jauh daripada sasarannya sekarang menyingkir sendiri, biasanya dalam beberapa saat. Permainan anda dan permainan idle bersama-sama menjadi 32 lagi, dan senarainya menunjukkannya. Apabila anda menutup permainan anda, permainan idle itu disambung dengan jamnya. Jika “Jeda selama saya bermain permainan sendiri” aktif, semua permainan idle dijeda seperti sebelumnya.
- **Tetapan anda ikut pindah:** hingga sekarang program hanya memberitahu anda, kecuali anda mengubahnya. Pada awal pertama setiap pemasangan dialihkan ke memberi tempat, satu kali. Jika anda lebih suka pemberitahuannya sahaja, pilih *Beritahu sahaja* dalam tetapan; pilihan itu kemudian tetap berlaku.
- **Tiada 33 selepas kemas kini:** selepas mula semula kerana kemas kini, Masa bermain memberikan tempat sebuah permainan pencapaian yang masih berjalan ke permainan lain, jadi 33 berjalan untuk sementara. Permainan yang terus berjalan melepasi kemas kini sekarang mengekalkan tempatnya.

## Permainan daripada Steam Family (1.6.9)

- **Lihat permainan itu milik siapa:** permainan yang dipinjamkan Steam Family anda kepada anda sekarang muncul di pustaka dengan pemiliknya. Sebuah jadual menunjukkan siapa memiliki, berkongsi, dan meminjam berapa banyak, serta permainan anda mana yang tidak dapat dimainkan keluarga dan kenapa.
- **Meng-idle permainan pinjaman mati secara lalai:** permainan pinjaman yang berjalan menempati satu salinan di keluarga. Sebaik sahaja diaktifkan, program membiarkan permainan yang dimainkan orang lain dalam 14 hari terakhir, kecuali ada salinan yang kosong. Jumlah hari, salinan, permainan sekali gus, dan ahli yang dilangkau boleh ditetapkan, dan pencapaian mempunyai suisnya sendiri (`family_*` di `config.json`).
- **Kelakuan yang berubah:** permainan pinjaman yang anda pasang dahulu ikut berjalan tanpa disedari. Sekarang permainan itu menunggu hingga anda membenarkannya. Memulakan satu permainan secara manual selalu berfungsi.
- **Hanya membaca:** program tidak menjemput siapa pun, tidak mengeluarkan siapa pun, dan tidak meluluskan apa pun. Ini perlu daftar masuk Steam, dan Steam tidak mengatakan siapa yang sedang bermain. Sejauh ini hanya diuji dengan jawapan tiruan, belum dengan keluarga betul-betul.
- Pencapaian dan masa bermain dikira untuk akaun anda, bukan untuk pemiliknya. Jangan sentuh permainan berbilang pemain dengan anti-cheat: larangan kerana menipu juga mengenai pemiliknya.
- Salinan ikut dikira: jika keluarga mempunyai lebih banyak salinan daripada jumlah orang lain yang baru sahaja bermain, ada satu yang bebas dan permainan boleh berjalan.

## Selama berjalan

- Senarainya memaparkan setiap permainan dengan *jam sekarang / sasaran*, baki masa, dan status (berjalan, menunggu, selesai).
- **Penyegaran semula automatik** (lalai setiap 3 minit) memuat semula pustaka, jadi permainan yang baru dituntut ikut automatik.
- **Siap sedia:** semasa semuanya selesai, program menunggu permainan baru, bukannya berakhir (`watch_for_new_games`).
- **Jeda selama anda bermain** (0.7.2): jika anda sendiri memulakan permainan sebenar, idle dijeda dan disambung selepas itu.
- **Bermain di peranti lain** (1.5.2): Idle dijeda apabila sebuah permainan berjalan di Steam Deck, laptop, atau PC kedua anda, dan disambung dua minit selepas anda menutupnya. Permainan yang di-idle program ini sendiri tidak pernah dikira, walaupun Steam memaparkannya juga sebagai “sedang dimainkan”.
- **Klik kanan** sebuah permainan: mula hanya yang ini, langkau, buka halaman gedung, salin AppID, tetapkan harga sendiri.

## Dawai perangkap: pantau masa bermain (1.9.4)

- **Menyedarinya sendiri:** setiap 10 minit aplikasi bertanya tentang jamnya sendiri ke Steam. Aplikasi bersuara semasa dua jam tiada yang bertambah walhal permainan berjalan, apabila ada permainan yang tertinggal, atau apabila aplikasi dan Steam berbeza lebih daripada 3 jam. Pemberitahuannya masuk ke log, PC, dan telefon, dan khabar selamat menyusul.
- **Hampir tanpa alarm palsu:** Steam sering melapor lewat. Jadi hanya masa berjalan betul-betul yang dikira, sebuah alarm perlu beberapa semakan berturut-turut, jeda, PC yang tidur, atau jawapan Steam yang tidak datang memulakan penantiannya dari awal, dan aplikasi belajar berapa lewat Steam biasanya.
- **Pilihan anda:** semua had ada dalam tetapan di bawah “Dawai perangkap”. Kunci Steam Web API diperlukan; permainan pinjaman daripada Steam Family tidak dapat disemak.

### Dawai perangkap: berapa yang kurang, kenapa, dan cara membaikinya (2.8.6)

- **Tiada lagi “ada yang salah”:** dawai perangkap menyebut setiap permainan yang terjejas, dengan jam dalam aplikasi, jam di Steam, beza di antaranya, dan sejak bila Steam tidak lagi mengira. Di bawahnya tertulis kemungkinan puncanya, contohnya gangguan internet beserta jamnya, di PC dan di telefon.
- **Betulkan dengan satu ketikan:** “Mula semula permainan” mengakhiri permainan, memulakannya lagi, dan mengejar masa yang kurang. Dengan “Betulkan secara automatik”, aplikasi melakukannya sendiri, paling banyak dua kali per permainan; selepas itu aplikasi mengatakan apa lagi yang membantu. Kedua-duanya boleh dimatikan, dan halamannya menunjukkan apa yang dibaiki dan sama ada Steam mengira lagi.
- **Alarm lebih awal:** kemas kini aplikasi tidak lagi memulakan penantiannya dari awal. Untuk permainan yang sudah berakhir, 30 minit yang kurang sudah cukup untuk alarm, bukan tiga jam. Kedua-dua had ada dalam tetapan.

## Internet terputus: terus berjalan, bandingkan selepas itu (2.5.1)

- **Tetap tenang:** Semasa internet terputus, aplikasi menyedarinya, bukannya mengeluh. Permainan dan pencapaian terus berjalan, hanya Free Packages yang menunggu. Sekali seminit (boleh ditetapkan, 1–60) aplikasi melihat sama ada internet sudah kembali.
- **Senarai semak selepas itu:** Sebaik sahaja PC dalam talian lagi, aplikasi membandingkan dengan Steam sama ada masa bermain dan pencapaian hingga, dan menambah kemudian yang kurang. Aplikasi mengukur, bukan menjanjikan: Valve mendokumentasikan bahawa pencapaian dihantar kebelakangan, tetapi tidak mengatakan apa pun tentang masa bermain.
- **Papan maklumat di telefon:** Apabila anda membuka aplikasi telefon berikutnya, sebuah papan muncul di atasnya satu kali: berapa lama PC hilang, apa yang terus berjalan, dan apa yang tiba. Sebuah pemberitahuan memberitahu anda apabila PC kembali dan bagaimana perbandingannya berakhir.
- **Alarm palsu hilang:** Selama gangguan, aplikasi menyangka sambungan ujinya sendiri adalah permainan yang anda mula (“Spacewar”) dan memulakan semula permainan lain setiap minit.

### Tandakan gangguan internet, cari lagi nanti, dan lihat semua alamat IP (2.8.5)

- **Ditandakan bermaksud hilang:** catatan tentang sebuah gangguan mempunyai butang “Tandakan sudah dibaca”. Selepas itu catatannya hilang daripada ringkasan, di PC dan di setiap telefon. Sebelumnya catatan itu bertahan seharian penuh.
- **Sejarah gangguan:** PC mencatat bila internet hilang, berapa lama, dan sama ada semuanya hingga di Steam selepas itu. PC dan telefon memaparkannya di bawah “Internet dan alamat IP”, dengan jumlah, jumlah masa, dan yang terlama. Berapa lama sejarahnya disimpan, sama ada gangguan pendek dikira, dan sama ada dicatat sama sekali terpulang anda (*Tetapan → Cache*).
- **Peranti mana mempunyai IP mana:** halaman yang sama menyenaraikan alamat PC dan telefon anda: rangkaian rumah, rangkaian mudah alih, VPN, dan alamat yang dilihat internet beserta negaranya. Satu ketikan menyalinnya. Alamat di internet berasal daripada Cloudflare; itu boleh anda matikan.

## Perlindungan

- **Perlindungan bayaran balik** (0.6.3): permainan yang dibeli kurang daripada 14 hari lalu **dan** dimainkan kurang daripada 2 jam dibiarkan, jadi idle tidak pernah meragut hak bayaran balik anda.
- **Senarai pengecualian:** permainan dengan anti-cheat tidak pernah dimulakan.
- Steam membenarkan 32 permainan sekali gus per akaun; program tidak pernah melampauinya.

## Tidur PC (2.7.9)

PC tidak tertidur sendiri selama ada yang berjalan. Jika semuanya selesai, PC boleh tidur jika anda mahu.

- **Tiada lagi yang ketiduran:** selama masa bermain, pencapaian, pakej percuma, atau kad dagangan berjalan, PC tidak tertidur sendiri. Skrin tetap boleh mati, dan sebaik sahaja pekerjaan berakhir PC boleh tidur seperti biasa. Dengan bateri, ini mati.
- **Jualan juga dikira (3.2.8):** selama inventori anda sedang dipasang di pasaran, PC juga tidak tertidur atau mematikan dirinya.
- **Kemudian lampu dimatikan, jika diminta:** semasa semuanya selesai, PC boleh tidur, hibernasi, atau mati. Mati secara lalai (*Tetapan → Tidur PC*), dan selepas satu kali fungsi ini mematikan dirinya lagi kecuali anda mahukannya setiap kali.
- **Tiada yang hilang:** pertama-tama tidak boleh ada yang menyentuh tetikus dan papan kekunci selama 10 minit, kemudian sebuah tetingkap di depan segalanya mengira detik daripada 2 minit: batal, nanti, atau sekarang. Tiada program yang pernah dipaksa tutup; jika ada yang belum disimpan, Windows bertanya dan PC tetap menyala.
- **Tahu diri:** fungsi ini menunggu selama anda bermain, selama program lain membuat PC terjaga (film, muat turun), dan, jika anda mahu, selama jam tertentu. Pusingan yang anda hentikan sendiri tidak dikira sebagai selesai. “Hentikan semuanya” di telefon juga membatalkannya.
- **Baik untuk diketahui:** menutup skrin laptop atau memilih tidur sendiri selalu berfungsi. Di Linux, mematikan PC hanya berfungsi di GNOME dan KDE, kerana desktop lain tidak bertanya dahulu ke program yang terbuka; macOS tidak mempunyai hibernasi.

## Tidak kelihatan oleh rakan (3.2.9)

- Apabila permainan di-idle, Steam memaparkan anda luar talian kepada rakan-rakan anda. Selepas itu status lama anda kembali. Ini tidak mengubah apa pun pada profil anda: jam dan permainan yang baru dimainkan tetap kelihatan di sana, sesuai tetapan privasi anda.
- **Tersembunyi sebelum permainan pertama dimulakan:** status anda berubah dahulu, permainannya menyusul. Selepas permainan terakhir, status lama anda kembali, malah jika di antaranya program ranap atau ditutup.
- **Mati hingga anda mengaktifkannya:** *Tetapan → Tidak kelihatan oleh rakan*. Anda memilih tak kelihatan atau luar talian, status selepas itu, untuk mod mana, dan di antara jam berapa. Status yang anda ubah sendiri tetap ada.
- “Seperti sebelumnya” hanya berfungsi jika Steam memberitahu program status anda. Jika tidak, tiada yang disembunyikan dan log menyebutkannya. Status tetap selalu berfungsi.
- **Juga di Android dan iPhone:** halaman masa bermain dan pencapaian menunjukkan sama ada anda tersembunyi, dan “Paparkan saya sekarang” atau “Sembunyikan saya lagi” mengubahnya untuk pusingan ini. Semua tetapannya juga ada di telefon.
- Jika tidak, permainan pertama menunggu paling lama 12 saat dan tetap mula walaupun Steam tidak ikut bermain. (*Mula permainan hanya selepas saya tersembunyi*)

## Harga yang dibayar (3.3.0)

- Membaca sejarah pembelian anda sendiri daripada Steam, jadi harga per jam dikira dengan apa yang benar-benar anda bayar. Ini perlu daftar masuk web (sessionid dan steamLoginSecure). Program hanya membaca: tidak pernah membeli atau mengembalikan apa pun, dan senarainya tetap di PC ini.
- **Harga per jam akhirnya mengira dengan wang anda:** pilih “Yang benar-benar saya bayar (sejarah pembelian)” sebagai sumber harga, dan sasaran serta statistiknya menggunakan apa yang anda bayar semasa jualan murah, bukan harga penuh. Jika program tidak mengenali sebuah nama, anda memberitahunya sekali itu permainan yang mana.
- Steam hanya memaparkan jumlah troli. Program membahagikannya dan menandakan harga seperti itu sebagai anggaran (≈).
- **Bayaran balik dalam pandangan:** Steam menerima kembali sebuah permainan dalam 14 hari dan dengan masa bermain kurang daripada 2 jam. Senarainya menunjukkan hari terakhirnya, dan program memberitahu anda sebelum melalui atau apabila permainan seperti itu menjadi jauh lebih murah. Anda sendiri yang memutuskan dan mengklik di Steam.
- **Juga di Android dan iPhone:** halaman “Harga yang dibayar” di pustaka memaparkan jumlah, pembelian, dan tarikh akhir, dengan carian dan filter. Hanya telefon admin yang melihatnya kecuali anda memilih lain di PC, dan telefon tidak menyimpan apa pun.

## Berapa kos elektrik untuk idle (3.0.9)

- **Jumlah yang jelas, bukan perasaan:** halaman statistik di PC dan halaman *Masa bermain* di telefon menunjukkan berapa kos idle hari ini, dalam 7 hari, bulan ini, tahun ini, dan jumlahnya. Jam yang sudah tercatat juga dikira. Banyak permainan sekali gus tetap satu PC, jadi dayanya hanya dikira sekali.
- **Sebuah anggaran, dan ditandakan begitu:** program tidak dapat mengukur penggunaan dayanya. Program mula dengan nilai yang lazim (60 W, 0.373 € per kWh) dan mengatakannya hingga anda memasukkan nilai anda sendiri. Jika anda mengubah sebuah nilai, masa lalunya dikira semula.
- **Jika PC memang menyala:** maka hanya beberapa watt tambahan daripada idle yang dikira, selalu atau pada jam dan hari pilihan anda. Harga kedua untuk tarif malam juga boleh, dan 30 mata wang.

## Satu butang menghentikan semuanya (1.9.7)

- **Hentikan semuanya:** mengakhiri semua pekerjaan yang berjalan dengan satu klik: permainan, pencapaian, Free Packages, kad dagangan, carian, dan muat turun. Program tetap terbuka, dan awal automatik berehat hingga anda sendiri memulakan sesuatu.
- **Hentikan semua & keluar:** mengakhiri semuanya dengan kemas, menyimpan, kemudian menutup program sepenuhnya, dengan semua yang ada di latar belakang. Berbeza dengan X, butang ini tidak pernah sekadar pindah ke sebelah jam.
- **Pilihan anda:** apa yang dihentikan, sama ada bertanya dahulu, berapa lama awal automatik berehat, dan berapa masa yang didapat permainan untuk menutup. Kedua butang juga ada di menu ikon di sebelah jam.

## 🏆 Pemburu kedudukan (1.9.5)

- **Jumlah masa bermain dengan kira detik terus:** halaman statistik menjumlahkan jam seluruh pustaka anda, luar talian, dan mengira detik hingga saat ke sasaran berikutnya: 10,000, 20,000, 50,000 … atau satu setiap 2,000 jam, sesukamu. Kira detiknya hanya bergerak selama permainan berjalan.
- **Laju sebenarnya:** program mengukur berapa jam sehari yang benar-benar terkumpul, bukan menganggap 32 permainan sepanjang masa. Jika sasaran masa bermain anda tercapai sebelum sasaran berikutnya, program mengatakannya. Sebuah gelaran kedudukan ikut serta, dari “Pendatang baru” hingga “Penguasa segala jam”.
- **Tempat anda di Steam Ladder (2.1.2):** dengan kunci Steam Ladder anda sendiri anda juga melihat kedudukan anda di dunia, kawasan, dan negara, serta siapa yang anda pintas berikutnya dan bila. Tanpa kunci, semua yang lain berfungsi sama sahaja. Kuncinya berasal daripada akaun anda di steamladder.com, disimpan disulitkan, dan tidak pergi ke tempat lain. Program bertanya sendiri setiap 10 minit (boleh ditetapkan, 3.0.0), lebih sering hanya dengan butangnya, dan memautkan ke steamladder.com di sebelah angkanya.
- **Pemburu kedudukan: setiap tempat berikutnya, juga jauh di bawah 100 besar (2.9.2):** Kemajuan setiap hari: aplikasi mengingat tempat anda di Steam Ladder setiap kali melihat. Di sebelah negara, kawasan, dan dunia anda melihat berapa tempat yang anda dapat sejak hari sebelumnya (atau seminggu, sebulan, semakan pertama sekali). Tempat-tempat berikutnya: sebuah jadual menunjukkan tempat tepat di atas anda, berapa jam yang diperlukan, dan kira-kira bila anda hingga di sana. Langkah, jumlah baris, dan perbandingannya boleh ditetapkan, hingga ke setiap tempat satu demi satu. Angka, bukan nama: Steam Ladder hanya memberitahu aplikasi nama 100 terbaik. Jam untuk tempat-tempat di bawahnya awalnya dianggarkan dan selepas kira-kira sehari mengikuti pendakian anda yang sebenarnya. Supaya tempat anda benar-benar bergerak, aplikasi meminta Steam Ladder membaca lagi profil anda sebelum melihat, paling banyak setiap 4 jam; ini boleh dimatikan.
- **Perayaan kecil semasa jumlah masa bermain anda mencapai sasaran, di PC dan di telefon (3.0.7):** 20,000 jam hanya berlaku sekali: semasa jumlah masa bermain anda mencapai sasaran, PC dan aplikasi telefon mengatakannya. Setiap sasaran diraikan tepat satu kali, juga selepas mula semula. Jika anda melepasinya hingga 7 hari sebelum kemas kini ini, perayaannya ditambah kemudian. Tidak mengganggu: sebuah catatan kecil dengan butang “Paparkan gambar”, tidak lebih. Catatan itu menunggu selama anda bermain sendiri, dan pada malam hari hingga pagi. Gambar untuk dikongsi: jam anda, hari-hari tanpa jeda, tarikh, dan jumlah permainan, melebar, segi empat, atau tegak. Di PC anda menyimpan atau menyalinnya, di telefon anda berkongsinya. Gambarnya tetap di peranti anda hingga anda melakukannya. Semua sasaran yang tercapai disimpan di Sasaran yang tercapai. Sasaran anda: 20,000 jam baru permulaan. Di Tetapan → Pemburu kedudukan → Perayaan semasa mencapai sasaran anda memasukkan sebanyak yang anda suka, juga dengan nama, atau meraikan sasaran daripada kira detiknya. Konfeti, jam tenang, warna, dan apa yang ada pada gambar juga boleh ditetapkan.
- **Tanya Steam Ladder lagi dengan satu ketikan, di telefon dan di PC (3.0.0):** Sebuah butang tepat di dekat angkanya: “Tanya Steam Ladder lagi” ada di telefon di Jumlah jam dan dalam tetingkap PC di bawah tempat-tempat anda. Telefon menyerahkannya ke PC, kuncinya tetap di sana. Negara, kawasan, dan dunia sekali gus: setiap 10 minit PC memuatkan ketiganya. Anda bertukar di antaranya di tempat-tempat berikutnya, tanpa pertanyaan baru. Jam baru pada masa tetap: pada pukul 0, 4, 8, 12, 16, dan 20 aplikasi meminta Steam Ladder membaca lagi profil anda. Jika ditolak, aplikasi mencuba lagi setiap minit. Pertama kalinya menunggu masa berikutnya daripada jadual ini. Kedua selang boleh ditetapkan. Hadnya kelihatan: di bawah anda melihat berapa daripada 1,000 permintaan per jam yang sudah digunakan aplikasi ini, dan mula bila Steam Ladder boleh membaca jam baru. Aplikasi mengira permintaannya sendiri, kerana Steam Ladder tidak memaklumkannya. Selepas “terlalu banyak permintaan” aplikasi berhenti sebentar selama satu jam.
- **Kalkulator kejar-mengejar untuk kedudukan masa bermain sebuah permainan (3.0.8):** Bila anda memintas siapa: taip jam pemain lain, beberapa sekali gus jika anda mahu. Aplikasi menunjukkan berapa lama masanya dan pada hari apa anda di depan: jika mereka berhenti, jika mereka disambung seperti sebelumnya, dan jika mereka menjalankannya 24/7. Jam anda sendiri sudah ada di sana. Pautan, bukan menaip: tampal pautan ke profil Steam awam, kemudian PC mengambil jam dan laju dua minggu terakhir daripada Steam sendiri. Untuk jam yang ditaip, aplikasi mengira lajunya sebaik sahaja anda menaipnya lagi sehari kemudian. Aplikasi juga mengatakan “tidak pernah”: sebuah permainan mengira paling banyak 24 jam sehari, jadi siapa pun yang menjalankannya sepanjang masa tidak dapat dikejar. Aplikasi juga memberi amaran kepada anda jika sasaran masa bermain anda akan menghentikan permainannya sebelum itu. Di mana menemuinya: klik kanan sebuah permainan dalam senarai masa bermain → “Kejar di kedudukan …”, atau butang “Kalkulator kejar-mengejar” di halaman statistik. Telefon memaparkan hasilnya di halaman permainan itu. Aplikasi tidak membaca kedudukan permainan satu demi satu di steamladder.com; sebuah pautan membukanya.
- **Pemburu kedudukan: tempat dan jam dalam satu senarai, dan kad angka di atas (3.0.1):** Satu senarai, bukan dua: tempat berikutnya dan sasaran dalam jam berada di satu senarai, disusun menurut jam. Setiap baris memaparkan tempat dan jam sebelah-menyebelah. Untuk sasaran seperti 20,000 jam anda juga melihat ke tempat berapa sasaran itu membawa anda (≈ = anggaran). Lebih mudah dibaca menyamping: setiap baris kedua diberi lorekan, dan baris di bawah tetikus menonjol. Tetapan → Pemburu kedudukan → Beri lorekan pada senarai tempat dan sasaran menawarkan baris, lajur, kedua-duanya, atau tidak sama sekali. Ringkasan dahulu: kad mengandungi tajuk, jumlah masa bermain, nilai akaun, dan pencapaian sekarang berada di atas pemburu kedudukan. Ini boleh dimatikan (Paparkan kad angka di atas pemburu kedudukan). Anggaran yang lebih baik: pendakian yang cepat atau lambat tidak lagi mengacaukan tempat-tempat di dekat 100 besar, dan setiap baris menggunakan laju yang dipaparkan di atas senarai.

### Bandingkan hanya permainan berbayar, jam terus di iPhone (2.4.9)

- **Dua jumlah, satu di bawah yang lain:** Pemburu kedudukan sekarang memaparkan jadual dengan seluruh pustaka anda dan dengan permainan berbayar sahaja: jam, permainan, apa yang berjalan, laju, dan sasaran berikutnya. Kedua-duanya mengira setiap saat.
- **Satu suis untuk semuanya:** Tajuk besar, kira detik, dan jadual sasaran bertukar antara *Semuanya* dan *Hanya permainan berbayar*. Adakah permainan yang tidak dijual lagi dikira sebagai berbayar, itu terpulang anda.
- **(2.7.3) Paparan baru untuk jumlahnya: “Dikira Steam”.** Paparan ini mengabaikan permainan yang masih dipelajari Steam, di PC dan dalam aplikasi telefon, dengan kira detik dan sasaran sendiri. Ketik sebuah baris di telefon untuk bertukar.
- **(2.7.6) Jumlah masa bermain dengan hingga 20 angka perpuluhan:** bermula daripada yang keempat, masanya dipecah menjadi jam, minit, saat, milisaat, dan seterusnya hingga attosaat. Mengira terus, di PC dan dalam aplikasi telefon.
- **Jujur tentang jenakanya:** Steam hanya mengira minit, programlah yang meneruskan kiraannya dari sana. Jamnya berhenti di nanosaat. Tiga tahap di bawahnya murni persembahan, dan tetapannya juga mengatakan begitu.
- **(2.8.4) Kira detik tanpa kotak:** masa hingga sasaran berikutnya sekarang ditulis seperti jumlah masa bermain, sebagai satu baris mudah: 3 hari · 21 jam · 47 min · 49 saat. Seluruh areanya jadi lebih ringkas.
- **(2.8.4) Dua sasaran sekali gus:** di sebelah sasaran berikutnya, kira detik kedua berjalan ke sasaran yang jauh, 100,000 jam selama anda tidak mengubahnya (*Tetapan → Pemburu kedudukan → Sasaran kedua di sebelahnya, dalam jam*, 0 = mati). Dalam tetingkap yang sempit, kedua-duanya berdiri atas-bawah.
- **(2.8.4) Jumlahnya dalam hari:** di bawah jumlah masa bermain anda membaca “= jumlah 730.4 hari”. Itu masa yang sama selepas diubah, bukan untuk ditambah. Jika mahu, masanya dipecah menjadi hari, jam, minit, dan saat, atau dimatikan (*Ubah jumlah masa bermain menjadi hari di bawahnya*).
- **Aplikasi iPhone:** Jumlah jam memaparkan dua angka perpuluhan dan mengira terus, dengan suis yang sama untuk permainan berbayar.

## Anggaran masa (ETA)

Program ini mempelajari secepat mana ia benar-benar berfungsi dan bila PC anda biasanya menyala. Masa selesainya adalah tarikh betul-betul. Arahkan tetikus ke kad ETA untuk melihat cara mengiranya.

**ETA jumlah (semua mod)** (1.0.7): bar di atas Ringkasan menggabungkan Free Packages, Pencapaian, dan Masa bermain. Ketiganya berjalan sebelah-menyebelah, jadi jumlahnya adalah saat mod paling lambat – si *penghalang* – selesai, bukan jumlahnya. Permainan yang dituntut dibuka pencapaiannya dahulu kemudian di-idle; Pencapaian dan Masa bermain berkongsi 32 tempat daripada Steam. Jika tiada yang berjalan, bar ini memaparkan pratonton langkah Free Packages yang anda tandakan.
